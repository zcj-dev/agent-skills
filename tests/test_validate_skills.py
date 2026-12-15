"""Unit tests for scripts/validate_skills.py (stdlib unittest, offline)."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from validate_skills import parse_frontmatter, validate_skill  # noqa: E402

GOOD = """---
name: demo-skill
description: A one-line description of what the skill does.
whenToUse: when something is demoed
---

# Demo

Body text.
"""


def write_skill(root: Path, dirname: str, content: str) -> Path:
    d = root / dirname
    d.mkdir(parents=True, exist_ok=True)
    (d / "SKILL.md").write_text(content, encoding="utf-8")
    return d


class TestParseFrontmatter(unittest.TestCase):
    def test_parses_fields_and_body(self):
        fields, body = parse_frontmatter(GOOD)
        self.assertEqual(fields["name"], "demo-skill")
        self.assertEqual(fields["description"], "A one-line description of what the skill does.")
        self.assertTrue(body.startswith("# Demo"))

    def test_missing_opening_fence(self):
        with self.assertRaises(ValueError):
            parse_frontmatter("no frontmatter here")

    def test_missing_closing_fence(self):
        with self.assertRaises(ValueError):
            parse_frontmatter("---\nname: x\ndescription: y\n")

    def test_non_pair_line_is_rejected(self):
        with self.assertRaises(ValueError):
            parse_frontmatter("---\nname: x\njust text\n---\nbody")


class TestValidateSkill(unittest.TestCase):
    def test_good_skill_has_no_problems(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = write_skill(Path(tmp), "demo-skill", GOOD)
            self.assertEqual(validate_skill(d), [])

    def test_name_must_match_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = write_skill(Path(tmp), "other-name", GOOD)
            problems = validate_skill(d)
            self.assertTrue(any("does not match directory" in p for p in problems))

    def test_missing_description(self):
        text = "---\nname: demo-skill\n---\n\nbody"
        with tempfile.TemporaryDirectory() as tmp:
            d = write_skill(Path(tmp), "demo-skill", text)
            problems = validate_skill(d)
            self.assertTrue(any("description" in p for p in problems))

    def test_bad_name_characters(self):
        text = GOOD.replace("name: demo-skill", "name: Demo_Skill")
        with tempfile.TemporaryDirectory() as tmp:
            d = write_skill(Path(tmp), "Demo_Skill", text)
            problems = validate_skill(d)
            self.assertTrue(any("lowercase letters" in p for p in problems))

    def test_empty_body(self):
        text = "---\nname: demo-skill\ndescription: d\n---\n\n"
        with tempfile.TemporaryDirectory() as tmp:
            d = write_skill(Path(tmp), "demo-skill", text)
            problems = validate_skill(d)
            self.assertTrue(any("body is empty" in p for p in problems))

    def test_missing_skill_md(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp) / "empty-skill"
            d.mkdir()
            self.assertEqual(validate_skill(d), ["SKILL.md is missing"])


if __name__ == "__main__":
    unittest.main()
