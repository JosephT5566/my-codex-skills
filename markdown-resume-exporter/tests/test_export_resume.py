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


if __name__ == "__main__":
    unittest.main()
