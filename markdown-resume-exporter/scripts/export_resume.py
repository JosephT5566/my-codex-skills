#!/usr/bin/env python3
"""Export Markdown resumes using Pandoc with practical PDF fallbacks."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


LATEX_ENGINES = ("pdflatex", "xelatex", "lualatex", "tectonic")
CHROME_PATHS = (
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
)
DEFAULT_CSS_NAME = "resume-pandoc.css"


def run(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, text=True, capture_output=True, check=False)


def require_pandoc() -> str:
    pandoc = shutil.which("pandoc")
    if not pandoc:
        raise SystemExit("pandoc is not installed or not on PATH.")
    return pandoc


def default_css(source: Path) -> Path | None:
    candidates = (
        source.parent / DEFAULT_CSS_NAME,
        Path(__file__).resolve().parent / DEFAULT_CSS_NAME,
    )
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    return None


def output_path(source: Path, fmt: str, explicit: str | None) -> Path:
    output = Path(explicit).expanduser().absolute() if explicit else source.with_suffix(f".{fmt}")
    if output == source or (output.exists() and output.samefile(source)):
        raise SystemExit("Output must differ from the source Markdown file.")
    if output.suffix.lower() != f".{fmt}":
        raise SystemExit(f"Output must end in .{fmt} for --format {fmt}.")
    if output.is_symlink() or (output.exists() and not output.is_file()):
        raise SystemExit(f"Output must be a regular file: {output}")
    if not output.parent.is_dir():
        raise SystemExit(f"Output directory does not exist: {output.parent}")
    return output


def pandoc_base(pandoc: str, source: Path, output: Path) -> list[str]:
    return [pandoc, str(source), "-o", str(output)]


def export_non_pdf(pandoc: str, source: Path, output: Path, fmt: str, css: Path | None) -> None:
    cmd = pandoc_base(pandoc, source, output)
    if fmt == "html":
        cmd.extend(["--standalone"])
        if css:
            cmd.extend(["--css", str(css)])
    elif fmt == "txt":
        cmd.extend(["-t", "plain"])

    result = run(cmd)
    if result.returncode != 0:
        raise SystemExit(result.stderr.strip() or f"pandoc failed exporting {fmt}.")


def export_pdf_with_latex(pandoc: str, source: Path, output: Path, engine: str) -> bool:
    result = run([pandoc, str(source), "-o", str(output), "--pdf-engine", engine])
    if result.returncode == 0:
        return True
    sys.stderr.write(f"{engine} failed:\n{result.stderr.strip()}\n")
    return False


def export_pdf_with_weasyprint(pandoc: str, source: Path, output: Path, css: Path | None) -> bool:
    weasyprint = shutil.which("weasyprint")
    if not weasyprint:
        return False

    with tempfile.TemporaryDirectory() as tmp:
        html = Path(tmp) / f"{source.stem}.html"
        cmd = [pandoc, str(source), "-o", str(html), "--standalone"]
        if css:
            cmd.extend(["--css", str(css)])
        html_result = run(cmd)
        if html_result.returncode != 0:
            sys.stderr.write(html_result.stderr.strip() + "\n")
            return False

        pdf_cmd = [weasyprint, str(html), str(output)]
        pdf_result = run(pdf_cmd)
        if pdf_result.returncode == 0:
            return True
        sys.stderr.write(pdf_result.stderr.strip() + "\n")
        return False


def find_chrome() -> str | None:
    for name in ("google-chrome", "chrome", "chromium"):
        path = shutil.which(name)
        if path:
            return path
    for path in CHROME_PATHS:
        if Path(path).exists():
            return path
    return None


def export_pdf_with_chrome(pandoc: str, source: Path, output: Path, css: Path | None) -> bool:
    chrome = find_chrome()
    if not chrome:
        return False

    html = output.with_suffix(".html")
    export_non_pdf(pandoc, source, html, "html", css)
    result = run(
        [
            chrome,
            "--headless",
            f"--user-data-dir={output.parent / 'chrome-profile'}",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--print-to-pdf={output}",
            html.resolve().as_uri(),
        ]
    )
    if result.returncode == 0 and output.exists() and output.stat().st_size > 0:
        return True
    sys.stderr.write(result.stderr.strip() + "\n")
    return False


def export_pdf(pandoc: str, source: Path, output: Path, css: Path | None, engine: str) -> bool:
    html_engines = ("weasyprint", "chrome")
    engines = html_engines + LATEX_ENGINES if css else LATEX_ENGINES + html_engines
    if engine != "auto":
        engines = (engine,)
    for candidate in engines:
        output.unlink(missing_ok=True)  # Only the staged PDF from a failed attempt.
        if candidate == "weasyprint":
            success = export_pdf_with_weasyprint(pandoc, source, output, css)
        elif candidate == "chrome":
            success = export_pdf_with_chrome(pandoc, source, output, css)
        elif shutil.which(candidate):
            success = export_pdf_with_latex(pandoc, source, output, candidate)
        else:
            continue
        if success and output.is_file():
            with output.open("rb") as pdf:
                if pdf.read(5) == b"%PDF-":
                    if css and candidate in LATEX_ENGINES:
                        sys.stderr.write(f"{candidate} produced the PDF without CSS.\n")
                    return True
    return False


def write_fallback(pandoc: str, source: Path, staged: Path, output: Path, css: Path | None) -> None:
    html = staged.with_suffix(".html")
    export_non_pdf(pandoc, source, html, "html", css)
    fallback = output.with_suffix(".html")
    try:
        fallback.hardlink_to(html)
    except FileExistsError:
        raise SystemExit(f"PDF export failed. Preserved existing HTML: {fallback}") from None
    raise SystemExit(f"PDF export failed. Generated HTML fallback: {fallback}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Export a Markdown resume.")
    parser.add_argument("source", help="Source Markdown file.")
    parser.add_argument(
        "--format",
        choices=("pdf", "docx", "html", "txt"),
        default="pdf",
        help="Output format. Default: pdf.",
    )
    parser.add_argument("--output", help="Output file path.")
    parser.add_argument("--css", help="CSS file for HTML, WeasyPrint or Chrome.")
    parser.add_argument(
        "--engine",
        default="auto",
        choices=("auto", "pdflatex", "xelatex", "lualatex", "tectonic", "weasyprint", "chrome"),
        help="PDF engine. Default: auto.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    source = Path(args.source).expanduser().resolve()
    if not source.is_file():
        raise SystemExit(f"Source file does not exist: {source}")
    if source.suffix.lower() not in {".md", ".markdown"}:
        raise SystemExit(f"Source must be Markdown: {source}")

    output = output_path(source, args.format, args.output)
    css = Path(args.css).expanduser().resolve() if args.css else default_css(source)
    if css and not css.is_file():
        raise SystemExit(f"CSS file does not exist: {css}")
    pandoc = require_pandoc()

    # A failed export must leave any previous output untouched.
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        staged = Path(tmp) / output.name
        if args.format == "pdf":
            if not export_pdf(pandoc, source, staged, css, args.engine):
                write_fallback(pandoc, source, staged, output, css)
        else:
            export_non_pdf(pandoc, source, staged, args.format, css)
        if not staged.is_file() or staged.stat().st_size == 0:
            raise SystemExit(f"Export did not produce a valid file: {output}")
        staged.replace(output)

    print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
