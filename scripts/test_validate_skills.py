"""Regression checks using a disposable repository with no candidate data."""

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import validate_skills as validator


class ValidationTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.shared = self.root / "references"
        self.shared.mkdir()
        (self.shared / "facts.md").touch()
        self.source = self.skill("source", "`references/facts.md`")
        self.link = self.source.parent / "references"
        self.link.symlink_to("../references")
        self.reader = self.skill("reader", "`../source/references/facts.md`")
        self.metadata = self.reader.parent / "agents/openai.yaml"
        self.metadata.parent.mkdir()
        self.metadata.write_text('interface:\n  default_prompt: "Use $reader"\n')
        config = patch.object(validator, "SHARED_REFERENCE_SKILLS", ("source",))
        config.start()
        self.addCleanup(config.stop)

    def skill(self, name, body):
        file = self.root / name / "SKILL.md"
        file.parent.mkdir()
        file.write_text(f"---\nname: {name}\ndescription: Test\n---\n{body}\n")
        return file

    def test_valid_repo(self):
        self.assertEqual(validator.validate(self.root), [])

    def test_frontmatter(self):
        for text, reason in [
            ("missing", "delimiters"),
            ("---\nname: [\n---", "SKILL.md"),
            ("---\nname: wrong\n---", "name must match"),
            ("---\nname: reader\ndescription: ' '\n---", "missing description"),
        ]:
            with self.subTest(reason=reason):
                self.reader.write_text(text)
                self.assertIn(reason, "\n".join(validator.validate(self.root)))

    def test_wrong_reference_link(self):
        self.link.unlink()
        self.link.symlink_to("../reader")
        self.assertIn("expected symlink", "\n".join(validator.validate(self.root)))

    def test_missing_notes(self):
        (self.shared / "facts.md").write_text("`missing.md`")
        self.assertIn("missing.md", "\n".join(validator.validate(self.root)))
        (self.shared / "facts.md").unlink()
        errors = "\n".join(validator.validate(self.root))
        self.assertIn("missing references/facts.md", errors)
        self.assertIn("missing ../source/references/facts.md", errors)

    def test_metadata_and_dependencies(self):
        self.metadata.write_text('interface:\n  default_prompt: "Use $source"\n')
        self.reader.write_text(self.reader.read_text() + "\nUse $missing at /Users/test/.agents/skills/reader")
        errors = "\n".join(validator.validate(self.root))
        for reason in ("expected $reader", "unknown skill $missing", "hardcoded"):
            self.assertIn(reason, errors)
