"""Structural lint for the skill files.

Guards the promises the README makes: every skill has valid frontmatter,
the core skill keeps its safety and budget sections, and the injected
prompt stays within its token budget.

Run: python -m pytest tests/ -v
"""

import json
import re
from pathlib import Path

import pytest

REPO = Path(__file__).parent.parent
SKILLS_DIR = REPO / "skills"
SKILL_NAMES = ["rocky", "rocky-commit", "rocky-review", "rocky-help"]

FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def read_skill(name: str) -> str:
    return (SKILLS_DIR / name / "SKILL.md").read_text(encoding="utf-8")


@pytest.mark.parametrize("name", SKILL_NAMES)
def test_skill_exists_with_readme(name):
    assert (SKILLS_DIR / name / "SKILL.md").is_file()
    assert (SKILLS_DIR / name / "README.md").is_file(), "each skill ships a human-facing README"


@pytest.mark.parametrize("name", SKILL_NAMES)
def test_frontmatter_valid(name):
    text = read_skill(name)
    m = FRONTMATTER_RE.match(text)
    assert m, f"{name}/SKILL.md missing YAML frontmatter"
    fm = m.group(1)
    name_match = re.search(r"^name:\s*(\S+)", fm, re.M)
    assert name_match, "frontmatter needs a name"
    assert name_match.group(1) == name, "frontmatter name must match directory"
    assert re.search(r"^description:", fm, re.M), "frontmatter needs a description"


def test_core_skill_keeps_required_sections():
    text = read_skill("rocky")
    for section in ["## Persistence", "## Voice", "## Personality budget", "## Compression rules", "## Intensity", "## Auto-Clarity", "## Boundaries"]:
        assert section in text, f"core skill lost required section: {section}"


def test_core_skill_keeps_sacred_zones():
    text = read_skill("rocky")
    assert "Sacred, byte-exact, always:" in text
    for zone in ["code blocks", "inline code", "CLI commands", "file paths", "URLs", "version numbers", "error messages", "stack traces"]:
        assert zone in text, f"sacred zone missing: {zone}"


def test_core_skill_has_personality_budget():
    text = read_skill("rocky")
    assert "max one exclamation, one repetition" in text, "personality budget is what keeps the voice cheap — don't drop it"


def test_skill_token_budget():
    tiktoken = pytest.importorskip("tiktoken")
    enc = tiktoken.get_encoding("o200k_base")
    tokens = len(enc.encode(read_skill("rocky")))
    # caveman's SKILL.md is ~1245 tokens; staying in that neighborhood keeps
    # the per-turn input cost story honest (see docs/HONEST-NUMBERS.md)
    assert tokens <= 1400, f"skills/rocky/SKILL.md grew to {tokens} tokens — trim or update docs/HONEST-NUMBERS.md"


def test_skills_json_lists_all_skills():
    data = json.loads((REPO / "skills.json").read_text(encoding="utf-8"))
    listed = {entry.rstrip("/").split("/")[-1] for entry in data["skills"]}
    assert listed == set(SKILL_NAMES)
