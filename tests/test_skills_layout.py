"""Skills layout: three entry skills at the top of skills/, helper skills under skills/pack/,
frontmatter names match folders, every relative link or skills/ path in a skill resolves,
and no skill file carries merge scaffolding."""
import re
import unittest
from pathlib import Path

from _util import REPO

SKILLS = REPO / "skills"
ENTRY = {"one-front-door", "source-check", "virgil-gate"}
PACK = {"check-then-ask", "claim-before-build", "k2-prove-it-before-you-say-it",
        "k5-do-it-yourself-then-finish-it", "pstack-gate", "red-x", "show-your-work"}
LINK = re.compile(r"\]\(([^)#\s]+)(#[^)]*)?\)")
TICK = re.compile(r"`(skills/[^`\s]+)`")
# Document shape left behind when skills are pasted together. Matched as a line
# prefix or as a whole heading title, not as words inside skill prose.
SCAFFOLD_PREFIX = "merges:"
SCAFFOLD_HEADINGS = frozenset({
    "which part to use",
    "old name map",
    "decided in the merge",
})


def merge_scaffold(line):
    """'merges-line' or 'scaffold-heading' when the line is merge bookkeeping."""
    stripped = line.strip()
    if stripped.casefold().startswith(SCAFFOLD_PREFIX):
        return "merges-line"
    if not stripped.startswith("#"):
        return None
    title = stripped.lstrip("#").strip().casefold().rstrip(":")
    if title in SCAFFOLD_HEADINGS:
        return "scaffold-heading"
    return None


def name_of(p):
    m = re.search(r"(?m)^name:\s*(\S+)", p.read_text(encoding="utf-8"))
    return m.group(1) if m else None


class SkillsLayoutTests(unittest.TestCase):
    def test_entry_and_pack_layout(self):
        top = {p.name for p in SKILLS.iterdir() if p.is_dir()}
        self.assertEqual(top, ENTRY | {"pack"})
        self.assertEqual({p.name for p in (SKILLS / "pack").iterdir() if p.is_dir()}, PACK)
        self.assertFalse((REPO / "SKILL.md").exists(), "the checklist lives in skills/source-check/")

    def test_names_match_folders(self):
        for p in SKILLS.rglob("SKILL.md"):
            with self.subTest(str(p.relative_to(REPO))):
                self.assertEqual(name_of(p), p.parent.name)

    def test_links_resolve(self):
        for p in SKILLS.rglob("SKILL.md"):
            t = p.read_text(encoding="utf-8")
            for m in LINK.finditer(t):
                target = m.group(1)
                if "://" in target:
                    continue
                with self.subTest(f"{p.relative_to(REPO)} -> {target}"):
                    self.assertTrue((p.parent / target).exists())
            for m in TICK.finditer(t):
                with self.subTest(f"{p.relative_to(REPO)} -> {m.group(1)}"):
                    self.assertTrue((REPO / m.group(1)).exists())

    def test_entry_skills_route_to_real_tools(self):
        front = (SKILLS / "one-front-door/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("skills/source-check/SKILL.md", front)
        self.assertIn("skills/virgil-gate/SKILL.md", front)
        self.assertTrue((REPO / "scripts/contract_validate.py").exists())

    def test_skills_have_no_merge_scaffold(self):
        problems = []
        for p in sorted(SKILLS.rglob("SKILL.md")):
            for n, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
                kind = merge_scaffold(line)
                if kind:
                    problems.append(f"{p.relative_to(REPO)}:{n}: {kind}")
        self.assertFalse(
            problems,
            "Merge scaffolding in SKILL.md (a Merges: line or a scaffold heading):\n  "
            + "\n  ".join(problems))


if __name__ == "__main__":
    unittest.main()
