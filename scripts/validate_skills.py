#!/usr/bin/env python3
"""Read-only checks for skill configuration and repository-local dependencies."""

from __future__ import annotations

import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    raise SystemExit("Install PyYAML with python3 -m pip install PyYAML") from None

from symlink_skills import SHARED_REFERENCE_SKILLS, find_skills, repo_root


INSTALL_PATH = re.compile(r"(?:/(?:Users|home)/[^/\s]+|~|\$HOME)/\.(?:agents|codex)/skills/")
PATH = re.compile(r"(?:`|\]\()((?:\.\./[\w-]+/)?(?:references|scripts)/[\w./-]+\.[\w-]+)(?=[`#)])")
MENTION = re.compile(r"\$([a-z][a-z0-9-]*)\b")


def mapping(text: str) -> dict:
    value = yaml.safe_load(text)
    if not isinstance(value, dict):
        raise ValueError("expected a YAML mapping")
    return value


def validate(root: Path) -> list[str]:
    errors = []
    skills = {p.name: p for p in find_skills(root)}
    shared = root / "references"
    if not skills:
        errors.append("No skills found")
    if not shared.is_dir():
        errors.append("Missing references directory")

    for name in SHARED_REFERENCE_SKILLS:
        link = root / name / "references"
        if name not in skills:
            errors.append(f"{name}: missing configured skill")
        if not shared.is_dir() or not link.is_symlink() or not link.is_dir() or not link.samefile(shared):
            errors.append(f"{name}/references: expected symlink to repository references")

    for name, folder in skills.items():
        file = folder / "SKILL.md"
        text = file.read_text(encoding="utf-8")
        try:
            lines = text.splitlines()
            if not lines or lines[0] != "---" or "---" not in lines[1:]:
                raise ValueError("missing YAML frontmatter delimiters")
            data = mapping("\n".join(lines[1:lines.index("---", 1)]))
            if data.get("name") != name:
                errors.append(f"{name}: frontmatter name must match directory")
            if not isinstance(data.get("description"), str) or not data["description"].strip():
                errors.append(f"{name}: missing description")
        except (yaml.YAMLError, ValueError) as exc:
            errors.append(f"{name}/SKILL.md: {exc}")

        metadata = folder / "agents/openai.yaml"
        documents = {file: text}
        if metadata.is_file():
            documents[metadata] = metadata.read_text(encoding="utf-8")
            try:
                interface = mapping(documents[metadata]).get("interface")
                prompt = interface.get("default_prompt") if isinstance(interface, dict) else None
                if not isinstance(prompt, str) or name not in MENTION.findall(prompt):
                    errors.append(f"{name}/agents/openai.yaml: expected ${name} in default_prompt")
            except (yaml.YAMLError, ValueError) as exc:
                errors.append(f"{name}/agents/openai.yaml: {exc}")

        for doc, content in documents.items():
            for number, line in enumerate(content.splitlines(), 1):
                where = f"{doc.relative_to(root)}:{number}"
                if INSTALL_PATH.search(line):
                    errors.append(f"{where}: hardcoded skill installation path")
                for dependency in MENTION.findall(line):
                    if dependency not in skills:
                        errors.append(f"{where}: unknown skill ${dependency}")
                for path in PATH.findall(line):
                    # The reference manager works at the repository root.
                    base = root if name == "managing-shared-references" else folder
                    if path.startswith("../") and path.split("/")[1] not in skills:
                        errors.append(f"{where}: unknown sibling in {path}")
                    elif not (base / path).is_file():
                        errors.append(f"{where}: missing {path}")
                    elif path.startswith("references/") and base == folder and name not in SHARED_REFERENCE_SKILLS:
                        errors.append(f"{where}: register {name} in SHARED_REFERENCE_SKILLS")
    # Shared notes also cite files in other repositories. Limit checks to
    # the local reference naming conventions, including nested drill links.
    for note in sorted(shared.rglob("*.md")):
        for number, line in enumerate(note.read_text(encoding="utf-8").splitlines(), 1):
            for path in re.findall(r"`((?:(?:engineering-interview-drills|engineering-lifecycle|references)/)?[a-z][a-z0-9-]*\.md)`", line):
                bases = (root,) if path.startswith("references/") else (note.parent, shared)
                if not any((base / path).is_file() for base in bases):
                    errors.append(f"{note.relative_to(root)}:{number}: missing {path}")
    return errors


def main() -> int:
    root = repo_root()
    errors = validate(root)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Validated {len(find_skills(root))} skills.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
