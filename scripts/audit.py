#!/usr/bin/env python3
"""Validate the portable skill repository without external dependencies."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
SKILLS_ROOT = REPO_ROOT / "skills"
MANIFEST = REPO_ROOT / "manifest.json"
NAME_RE = re.compile(r"^[a-z0-9-]{1,63}$")
SECRET_PATTERNS = {
    "private key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    "OpenAI-style API key": re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b"),
    "GitHub token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b"),
}


def frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}
    values: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        values[key.strip()] = value.strip().strip('"').strip("'")
    return values


def main() -> int:
    errors: list[str] = []
    try:
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Invalid manifest: {exc}", file=sys.stderr)
        return 2

    expected = manifest.get("skills")
    if not isinstance(expected, list) or not all(isinstance(x, str) for x in expected):
        errors.append("manifest.json: 'skills' must be a list of strings")
        expected = []

    actual = sorted(path.name for path in SKILLS_ROOT.iterdir() if path.is_dir())
    if sorted(expected) != actual:
        errors.append(f"manifest mismatch: expected {sorted(expected)}, found {actual}")

    for name in actual:
        directory = SKILLS_ROOT / name
        skill_file = directory / "SKILL.md"
        if not NAME_RE.fullmatch(name):
            errors.append(f"{name}: invalid directory name")
        if not skill_file.is_file():
            errors.append(f"{name}: missing SKILL.md")
            continue

        text = skill_file.read_text(encoding="utf-8")
        metadata = frontmatter(text)
        if metadata.get("name") != name:
            errors.append(f"{name}: frontmatter name does not match directory")
        if not metadata.get("description"):
            errors.append(f"{name}: missing frontmatter description")
        if "[TODO" in text or "TODO:" in text:
            errors.append(f"{name}: unfinished TODO marker in SKILL.md")

        for path in directory.rglob("*"):
            if path.is_symlink() and not path.exists():
                errors.append(f"{path.relative_to(REPO_ROOT)}: broken symlink")
            if not path.is_file() or path.suffix not in {".md", ".py", ".sh", ".yaml", ".yml", ".json"}:
                continue
            try:
                content = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            for label, pattern in SECRET_PATTERNS.items():
                if pattern.search(content):
                    errors.append(f"{path.relative_to(REPO_ROOT)}: possible {label}")
            if path.suffix == ".py":
                try:
                    compile(content, str(path), "exec")
                except SyntaxError as exc:
                    errors.append(f"{path.relative_to(REPO_ROOT)}: {exc}")

    if errors:
        print("Audit failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print(f"Audit passed: {len(actual)} skills are portable and structurally valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
