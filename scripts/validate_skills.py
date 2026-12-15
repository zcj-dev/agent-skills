#!/usr/bin/env python3
"""Validate every skill under skills/.

Each skill is a directory skills/<name>/ containing SKILL.md with YAML-style
frontmatter (--- ... ---). Rules:

  * the directory name equals the `name:` field
  * `name` is lowercase letters, digits and hyphens
  * `description` is a single non-empty line
  * the body is non-empty and under 8 KB

No third-party dependencies — a 40-line parser is enough for this frontmatter.
Exit code 0 when everything is valid, 1 otherwise.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

SKILLS_DIR = Path(__file__).resolve().parent.parent / "skills"
NAME_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
MAX_BODY_BYTES = 8 * 1024

REQUIRED_KEYS = ("name", "description")


def parse_frontmatter(text: str):
    """Return (fields, body). Raises ValueError when the file is malformed."""
    if not text.startswith("---"):
        raise ValueError("missing opening '---' frontmatter fence")
    parts = text.split("\n---", 1)
    if len(parts) != 2:
        raise ValueError("missing closing '---' frontmatter fence")
    head = parts[0].splitlines()[1:]  # drop the opening fence line
    fields = {}
    for line in head:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if ":" not in line:
            raise ValueError(f"frontmatter line is not a key: value pair: {line!r}")
        key, value = line.split(":", 1)
        fields[key.strip()] = value.strip()
    return fields, parts[1].strip()


def validate_skill(skill_dir: Path):
    """Return a list of problem strings (empty means valid)."""
    problems = []
    md = skill_dir / "SKILL.md"
    if not md.is_file():
        return ["SKILL.md is missing"]

    try:
        text = md.read_text(encoding="utf-8")
    except Exception as exc:  # noqa: BLE001
        return [f"cannot read SKILL.md: {exc}"]

    try:
        fields, body = parse_frontmatter(text)
    except ValueError as exc:
        return [str(exc)]

    for key in REQUIRED_KEYS:
        if not fields.get(key):
            problems.append(f"frontmatter is missing `{key}`")

    name = fields.get("name", "")
    if name and not NAME_RE.match(name):
        problems.append(f"name {name!r} must be lowercase letters, digits and hyphens")
    if name and name != skill_dir.name:
        problems.append(f"name {name!r} does not match directory name {skill_dir.name!r}")

    if "\n" in fields.get("description", ""):
        problems.append("description must be a single line")
    if not body:
        problems.append("body is empty")
    if len(body.encode("utf-8")) > MAX_BODY_BYTES:
        problems.append(f"body is larger than {MAX_BODY_BYTES} bytes")

    return problems


def main() -> int:
    if not SKILLS_DIR.is_dir():
        print(f"skills directory not found: {SKILLS_DIR}")
        return 1

    skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
    if not skill_dirs:
        print("no skill directories found")
        return 1

    failed = 0
    for skill_dir in skill_dirs:
        problems = validate_skill(skill_dir)
        if problems:
            failed += 1
            print(f"FAIL {skill_dir.name}")
            for p in problems:
                print(f"  - {p}")
        else:
            print(f"ok   {skill_dir.name}")

    print(f"\n{len(skill_dirs) - failed}/{len(skill_dirs)} skills valid")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
