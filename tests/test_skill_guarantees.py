"""SKILL.md files must not promise enforcement that no code provides.

A skill is instructions. Words like "immutable", "enforced" or "cannot" claim that
something is impossible, which only code can make true. Either name the check
that does it on the same line (a path under scripts/ or tests/), or write the
sentence as an instruction ("do not ...", "must not ...").
"""
import re
import unittest

from _util import REPO

GUARANTEE = re.compile(r"(?i)\b(immutable|immutably|enforced|enforces|write-protected|guaranteed|guarantees|cannot|can't|can not)\b")
NAMED_CHECK = re.compile(r"`[^`]*\b(scripts|tests)/[^`]+`")


class SkillGuaranteeWords(unittest.TestCase):
    def test_guarantee_words_name_a_check(self):
        hits = []
        for p in sorted((REPO / "skills").rglob("SKILL.md")):
            for n, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
                m = GUARANTEE.search(line)
                if m and not NAMED_CHECK.search(line):
                    hits.append(f"{p.relative_to(REPO)}:{n}: '{m.group(0)}'")
        self.assertFalse(
            hits,
            "Guarantee words in SKILL.md with no named check. Name the script or test that "
            "enforces it on the same line, or reword as an instruction (do not / must not):\n  "
            + "\n  ".join(hits))


if __name__ == "__main__":
    unittest.main()
