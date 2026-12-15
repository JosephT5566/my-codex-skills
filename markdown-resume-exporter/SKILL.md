---
name: markdown-resume-exporter
description: Export a Markdown resume, cover letter, or application document to PDF, DOCX, HTML, or plain text with Pandoc. Use for conversion, CSS styling, PDF fallback, and file verification.
---

# Markdown Resume Exporter

Preserve the supplied content. For requested writing changes, finish drafting with `$tailored-resume-generator` before exporting.

## Run the helper

Resolve `scripts/export_resume.py` relative to the directory containing this SKILL.md, following the installed skill link. Set `SKILL_DIR` to that directory and use absolute source and output paths when working outside the document folder.

```bash
python3 "$SKILL_DIR/scripts/export_resume.py" "$SOURCE" --format pdf
python3 "$SKILL_DIR/scripts/export_resume.py" "$SOURCE" --format pdf --css "$STYLE" --output "$PDF"
python3 "$SKILL_DIR/scripts/export_resume.py" "$SOURCE" --format docx
```

- Use `--format pdf`, `docx`, `html`, or `txt`. Pandoc is required for all formats.
- The default destination replaces the Markdown extension. An explicit output needs the matching extension and an existing parent directory. Avoid replacing unrelated files. The helper rejects symlink destinations and aliases of the source.
- HTML and CSS-capable PDF engines use `--css`, then `resume-pandoc.css` beside the source, then the bundled stylesheet. HTML links to the stylesheet, so keep it accessible.
- With CSS, automatic PDF export tries WeasyPrint and headless Chrome before pdflatex, xelatex, lualatex, and tectonic. Without CSS, LaTeX engines run first. For strict styling, select `--engine chrome` or `--engine weasyprint`. An explicit engine disables other PDF engines.
- Headless Chrome uses a temporary profile and may need sandbox approval on macOS.

## Verify and report

Check the exit status and the printed path. Verify that the new file opens in the requested format. For PDF, check page count, clipping, and page breaks when possible. Report any CSS fallback warning and the exact output path.

On PDF failure, check stderr for the generated HTML path. The helper preserves an existing HTML file. If needed, export to a fresh HTML or DOCX path. Report the specific failure and any usable alternative. Never report a pre-existing PDF as a successful export.

## Check ATS text extraction (optional)

After PDF or DOCX export, run:

```bash
python3 "$SKILL_DIR/scripts/check_ats_text.py" "$EXPORTED_FILE" --source "$SOURCE"
```

Pass means the local check found the expected evidence. Compare Review items visually with the rendered pages. Not verified means evidence was unavailable, including source comparisons when you omit `--source`. PDF checks use Poppler's `pdftotext` and see only visible URLs. This check cannot predict a vendor ATS score.

Review checks inspired by HireReady (MIT, https://github.com/Charliecl-Lau/HireReady).
