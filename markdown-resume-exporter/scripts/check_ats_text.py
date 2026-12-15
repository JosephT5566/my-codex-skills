"""Compare locally extracted resume text with optional Markdown evidence."""

import argparse
import re
import shutil
import subprocess
import zipfile
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET

YEAR = r"(?:19|20)\d{2}"
MONTH = r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?"
DATE = rf"(?:(?:{MONTH}\s+|\d{{1,2}}/)?{YEAR}(?:[-/]\d{{1,2}}(?!\d)){{0,2}})"
DATES = re.compile(rf"\b{DATE}(?:\s*(?:-|to)\s*(?:{DATE}|present|current|now))?\b", re.I)
EMAIL = re.compile(r"[\w.+-]+@[\w.-]+\.\w+")
URL = re.compile(r"(?<![\w@])(?:https?://|(?:[\w-]+\.)+[a-z]{2,}/)[^\s<>)]*", re.I)
AREAS = ("Text", "Heading order", "Dates", "Links", "Header/footer", "Email")


def normalize(text):
    return " ".join(text.casefold().replace("\u2013", "-").replace("\u2014", "-").split())


def word_text(data):
    return "\n".join(
        "".join((node.text or "") if node.tag.endswith("}t") else " "
                for node in paragraph.iter()
                if node.tag.endswith(("}t", "}tab", "}br")))
        for paragraph in ET.fromstring(data).iterfind(".//{*}p")
    )


def read_docx(path):
    with zipfile.ZipFile(path) as archive:
        body = word_text(archive.read("word/document.xml"))
        parts = []
        targets = []
        for name in archive.namelist():
            if re.fullmatch(r"word/(header|footer).*\.xml", name):
                content = word_text(archive.read(name)).strip()
                if content and not re.fullmatch(r"(?:page\s*)?\d+(?:\s*of\s*\d+)?", content, re.I):
                    parts.append(name)
            elif name == "word/_rels/document.xml.rels":
                targets = [rel.get("Target", "") for rel in ET.fromstring(archive.read(name))
                           if rel.get("Type", "").endswith("/hyperlink")]
        margin = ("Review", ", ".join(parts)) if parts else ("Pass", "empty or page numbers only")
        return body, targets, margin


def pdf_margins(text):
    pages = [set(normalize(line) for line in page.splitlines() if any(c.isalnum() for c in line))
             for page in text.split("\f") if page.strip()]
    if len(pages) > 1:
        repeated = set.intersection(*pages)
        if repeated:
            kind = "email" if any(EMAIL.search(line) for line in repeated) else "text"
            return "Review", f"possible header/footer {kind} on all {len(pages)} pages"
    return "Not verified", "plain text cannot identify PDF margins"


def compare(expected, observed, label):
    if not expected:
        return "Not verified", f"no source {label}"
    missing = expected - observed
    return ("Review" if missing else "Pass",
            f"{sum(expected.values()) - sum(missing.values())}/{sum(expected.values())} {label} found")


def headings(source, body):
    titles = re.findall(r"^#{1,2}[ \t]+(.+)$", source, re.M)
    if not titles:
        typical = {"experience", "professional experience", "education", "skills", "projects", "summary"}
        found = typical.intersection(normalize(line) for line in body.splitlines())
        return "Not verified", f"{len(found)} common headings, no source order"
    lines = [normalize(line) for line in body.splitlines()]
    start = 0
    for title in titles:
        title = normalize(re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", title).strip("*# "))
        if title not in lines[start:]:
            reason = "out of order" if title in lines else "missing"
            return "Review", f"{reason}: {title}"
        start = lines.index(title, start) + 1
    return "Pass", f"{len(titles)} headings in order"


def findings(source, body, targets, margin):
    if not body.strip():
        rows = [("Not verified", "no extractable text")] * len(AREAS)
        rows[AREAS.index("Header/footer")] = margin
        return rows

    def dates(text):
        return Counter(re.sub(r"\s*-\s*", "-", date) for date in DATES.findall(normalize(text)))

    def links(text):
        return {url.rstrip(".,;") for url in URL.findall(text)}

    target = re.compile(r"\]\(<?([^\s>)]+)[^)]*\)")
    visible_source = target.sub("]", source)
    external = {t for t in target.findall(source) if re.match(r"(?:https?://|mailto:)", t, re.I)}
    expected = links(visible_source) | external
    visible = links(body) | set(targets or [])
    visible.update(link for link in expected if link in body and not URL.match(link))
    link_result = compare(Counter(expected), Counter(visible), "links")
    if targets is None:
        link_result = link_result[0], link_result[1] + " (visible text only)"
    return [
        ("Pass", f"{len(body.strip())} characters"),
        headings(source, body),
        compare(dates(visible_source), dates(body), "dates/ranges"),
        link_result,
        margin,
        compare(Counter(set(EMAIL.findall(visible_source.casefold()))),
                Counter(set(EMAIL.findall(body.casefold()))), "body emails"),
    ]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("exported_file", type=Path)
    parser.add_argument("--source", type=Path)
    args = parser.parse_args(argv)
    path = args.exported_file
    print("Local approximation, not a vendor ATS score.")
    code = 0
    try:
        source = args.source.read_text(encoding="utf-8-sig") if args.source else ""
        if path.suffix.lower() == ".docx":
            rows = findings(source, *read_docx(path))
        elif path.suffix.lower() == ".pdf":
            with path.open("rb") as file:
                if b"%PDF-" not in file.read(1024):
                    raise ValueError("invalid PDF header")
            tool = shutil.which("pdftotext")
            if tool:
                result = subprocess.run([tool, "-enc", "UTF-8", str(path.resolve()), "-"],
                                        capture_output=True, encoding="utf-8", errors="replace")
                if result.returncode:
                    raise ValueError(result.stderr.strip() or "pdftotext failed")
                rows = findings(source, result.stdout, None, pdf_margins(result.stdout))
            else:
                rows = [("Not verified", "pdftotext unavailable")] * len(AREAS)
        else:
            raise ValueError("expected .pdf or .docx")
    except (OSError, ValueError, KeyError, RuntimeError, zipfile.BadZipFile, ET.ParseError) as exc:
        rows = [("Not verified", str(exc).splitlines()[0])] * len(AREAS)
        code = 2
    for area, (status, evidence) in zip(AREAS, rows):
        print(f"{area:14} {status:13} {evidence}")
    return code or int(any(status == "Review" for status, _ in rows))


if __name__ == "__main__":
    raise SystemExit(main())
