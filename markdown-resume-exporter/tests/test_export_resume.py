import contextlib
import io
import shutil
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import check_ats_text as ats
import export_resume as exporter


class ExportTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.source = Path(tmp.name).resolve() / "sample resume.md"
        self.source.write_text("# Example\n\nBuilt **dashboards**.\n")
        self.original = self.source.read_bytes()

    def tearDown(self):
        self.assertEqual(self.source.read_bytes(), self.original)

    def export(self, *args):
        argv = ["export_resume.py", str(self.source), *map(str, args)]
        with patch.object(sys, "argv", argv), contextlib.redirect_stdout(io.StringIO()):
            return exporter.main()

    def test_reject_source_and_aliases(self):
        symlink = self.source.with_suffix(".txt")
        symlink.symlink_to(self.source)
        hardlink = self.source.with_name("alias.txt")
        hardlink.hardlink_to(self.source)
        for path in (self.source, symlink, hardlink):
            with self.subTest(path=path), self.assertRaisesRegex(SystemExit, "differ"):
                self.export("--format", "txt", "--output", path)

    def test_format_mismatch(self):
        html = self.source.with_suffix(".html")
        with self.assertRaisesRegex(SystemExit, "must end in .docx"):
            self.export("--format", "docx", "--output", html)
        self.assertFalse(html.exists())

    def test_missing_explicit_css(self):
        with self.assertRaisesRegex(SystemExit, "CSS file"):
            self.export("--css", self.source.with_suffix(".css"))

    def test_css_precedence(self):
        self.assertEqual(exporter.default_css(self.source).parent, Path(exporter.__file__).parent)
        local = self.source.with_name("resume-pandoc.css")
        local.touch()
        self.assertEqual(exporter.default_css(self.source), local)

    @patch.object(exporter, "require_pandoc", return_value="pandoc")
    def test_css_engines_before_latex(self, _pandoc):
        def render(_binary, _source, path, css):
            self.assertEqual(css, style)
            path.write_bytes(b"%PDF-1.4")
            return True

        style = self.source.with_suffix(".css")
        style.touch()
        with patch.object(exporter, "export_pdf_with_weasyprint", return_value=False) as weasy, \
             patch.object(exporter, "export_pdf_with_chrome", side_effect=render) as chrome, \
             patch.object(exporter, "export_pdf_with_latex") as latex:
            self.assertEqual(self.export("--css", style), 0)
            weasy.assert_called_once()
            chrome.assert_called_once()
            latex.assert_not_called()

    @patch.object(exporter, "require_pandoc", return_value="pandoc")
    def test_failed_pdf_preserves_existing_files(self, _pandoc):
        pdf = self.source.with_suffix(".pdf")
        pdf.write_bytes(b"previous PDF")
        html = self.source.with_suffix(".html")

        def invalid_pdf(_binary, _source, path, _css):
            path.write_bytes(b"invalid")
            return True

        def fallback(_binary, _source, path, _fmt, _css):
            path.write_text("fallback")

        with patch.object(exporter, "export_pdf_with_chrome", side_effect=invalid_pdf), \
             patch.object(exporter, "export_pdf_with_latex") as latex, \
             patch.object(exporter, "export_non_pdf", side_effect=fallback):
            with self.assertRaisesRegex(SystemExit, "Generated HTML"):
                self.export("--engine", "chrome")
            self.assertEqual(html.read_text(), "fallback")
            html.write_text("existing")
            with self.assertRaisesRegex(SystemExit, "Preserved existing"):
                self.export("--engine", "chrome")
            self.assertEqual(html.read_text(), "existing")
            self.assertEqual(pdf.read_bytes(), b"previous PDF")
            latex.assert_not_called()

    @unittest.skipUnless(shutil.which("pandoc"), "Pandoc unavailable")
    def test_pandoc_formats(self):
        for fmt in ("html", "txt", "docx"):
            with self.subTest(fmt=fmt):
                self.assertEqual(self.export("--format", fmt), 0)
                output = self.source.with_suffix("." + fmt)
                if fmt == "docx":
                    with zipfile.ZipFile(output) as doc:
                        self.assertIn(b"dashboards", doc.read("word/document.xml"))
                elif fmt == "html":
                    self.assertIn("<strong>dashboards</strong>", output.read_text())
                else:
                    self.assertIn("Built dashboards.", output.read_text())


class AtsTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.source = Path(tmp.name) / "source.md"
        self.source.write_text("# Example\n## Experience\n2020-2024 a@example.org [Work](https://example.org/2025)")
        self.path = self.source.with_suffix(".docx")

    def docx(self, lines, header=""):
        def xml(items):
            paragraphs = "".join(f"<w:p><w:r><w:t>{line}</w:t></w:r></w:p>" for line in items)
            return f'<w:document xmlns:w="urn:word"><w:body>{paragraphs}</w:body></w:document>'

        with zipfile.ZipFile(self.path, "w") as archive:
            archive.writestr("word/document.xml", xml(lines))
            archive.writestr("word/header1.xml", xml([header]))
            archive.writestr("word/_rels/document.xml.rels",
                             '<Relationships><Relationship Type="urn:word/hyperlink" '
                             'Target="https://example.org/2025"/></Relationships>')

    def check(self, expected):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(ats.main([str(self.path), "--source", str(self.source)]), expected)
        return out.getvalue()

    def test_docx_body_and_relationship(self):
        self.docx(["Example", "Experience", "2020 - 2024 a@example.org Work"])
        original = self.path.read_bytes()
        self.assertEqual(self.check(0).count("Pass"), 6)
        self.assertEqual(self.path.read_bytes(), original)

    def test_relative_source_links_are_internal(self):
        self.source.write_text(self.source.read_text() + " See [signals](github-project-signals.md#x).")
        self.docx(["Example", "Experience", "2020 - 2024 a@example.org Work"])
        self.assertRegex(self.check(0), r"Links +Pass +1/1")

    def test_heading_order(self):
        self.docx(["Experience", "Example", "2020-2024 a@example.org"])
        self.assertRegex(self.check(1), r"Heading order +Review +out of order")

    def test_header_email_does_not_count_as_body(self):
        self.docx(["Example", "Experience"], "a@example.org")
        report = self.check(1)
        for area in ("Header/footer", "Email", "Dates"):
            self.assertRegex(report, area + " +Review")

    @patch.object(shutil, "which", return_value=None)
    def test_missing_pdftotext(self, which):
        self.path = self.path.with_suffix(".pdf")
        self.path.write_bytes(b"%PDF-1.7")
        self.assertRegex(self.check(0), "Text +Not verified +pdftotext unavailable")

    def test_pdf_repeated_contact_and_hidden_link(self):
        page = "Example\nExperience\n2020-2024 a@example.org\f"
        rows = ats.findings(self.source.read_text(), page * 2, None, ats.pdf_margins(page * 2))
        self.assertEqual([status for status, _ in rows],
                         ["Pass", "Pass", "Pass", "Review", "Review", "Pass"])

    def test_empty_body_still_checks_header(self):
        self.docx([], "Example")
        report = self.check(1)
        self.assertRegex(report, "Text +Not verified")
        self.assertRegex(report, "Header/footer +Review")

    def test_invalid_inputs(self):
        self.check(2)
        self.path.write_bytes(b"bad zip")
        self.check(2)
        self.path = self.source
        self.check(2)


if __name__ == "__main__":
    unittest.main()
