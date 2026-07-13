"""Benchmark integrity tests.

Three guarantees:
1. The committed snapshot is complete — every prompt has all three arms.
2. Sacred zones hold empirically — on code-locked prompts the primary code
   block is byte-identical across normal, caveman, and rocky outputs.
3. The README table is generated from the snapshot, never hand-edited —
   recomputing it must reproduce the committed table exactly, and the
   average savings must clear the floor the README claims.

Run: python -m pytest tests/ -v
"""

import hashlib
import json
import re
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).parent.parent
sys.path.insert(0, str(REPO / "benchmarks"))

pytest.importorskip("tiktoken")
import measure  # noqa: E402

ARMS = ("normal", "caveman", "rocky")
FENCE_RE = re.compile(r"```[a-z]*\n.*?```", re.S)


@pytest.fixture(scope="module")
def snapshot():
    return measure.load_snapshot()


@pytest.fixture(scope="module")
def prompts_json():
    return json.loads((REPO / "benchmarks" / "prompts.json").read_text(encoding="utf-8"))["prompts"]


def test_snapshot_complete(snapshot, prompts_json):
    snap_ids = [e["id"] for e in snapshot["prompts"]]
    assert snap_ids == [p["id"] for p in prompts_json], "snapshot and prompts.json out of sync"
    for entry in snapshot["prompts"]:
        for arm in ARMS:
            assert entry["outputs"].get(arm, "").strip(), f"{entry['id']}: empty {arm} output"


def test_snapshot_matches_skill_prompts(snapshot):
    """The benchmark must identify the exact prompts used to create it."""
    prompt_files = {
        "rocky_skill_sha256": REPO / "skills" / "rocky" / "SKILL.md",
        "caveman_skill_sha256": REPO / "benchmarks" / "arms" / "caveman.SKILL.md",
    }
    for metadata_key, path in prompt_files.items():
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        assert snapshot["metadata"].get(metadata_key) == actual, (
            f"{path.relative_to(REPO)} changed after the benchmark snapshot; "
            "regenerate the snapshot before publishing new benchmark claims"
        )


def test_compressed_arms_are_shorter(snapshot):
    for entry in snapshot["prompts"]:
        n = measure.count(entry["outputs"]["normal"])
        for arm in ("caveman", "rocky"):
            a = measure.count(entry["outputs"][arm])
            assert a < n, f"{entry['id']}: {arm} ({a} tokens) not shorter than normal ({n})"


def test_code_locked_blocks_identical(snapshot):
    locked = [e for e in snapshot["prompts"] if e.get("code_locked")]
    assert locked, "snapshot should flag at least one code_locked prompt"
    for entry in locked:
        primary = {}
        for arm in ARMS:
            blocks = FENCE_RE.findall(entry["outputs"][arm])
            assert blocks, f"{entry['id']}: {arm} output has no code block"
            primary[arm] = max(blocks, key=len)
        assert primary["normal"] == primary["caveman"] == primary["rocky"], (
            f"{entry['id']}: primary code block differs between arms — sacred zone violated"
        )


def test_average_savings_clear_floor(snapshot):
    rows = measure.build_rows(snapshot)
    summary = measure.summarize(rows)
    assert summary["rocky_saved"] >= 0.35, f"rocky average savings {summary['rocky_saved']:.0%} below 35% floor"
    assert summary["caveman_saved"] >= 0.35, f"caveman average savings {summary['caveman_saved']:.0%} below 35% floor"


def test_readme_table_matches_snapshot(snapshot):
    """README numbers must be generated, not typed. Recompute and compare."""
    readme = (REPO / "README.md").read_text(encoding="utf-8")
    start = readme.find(measure.MARKER_START)
    end = readme.find(measure.MARKER_END)
    assert start != -1 and end != -1, "README missing benchmark table markers"
    committed = readme[start + len(measure.MARKER_START):end].strip()

    rows = measure.build_rows(snapshot)
    expected = measure.format_table(rows, measure.summarize(rows)).strip()
    assert committed == expected, (
        "README benchmark table drifted from snapshot — run "
        "`python benchmarks/measure.py --update-readme`"
    )
