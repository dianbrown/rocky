#!/usr/bin/env python3
"""Offline measurement: count tokens in the committed benchmark snapshot.

Reads benchmarks/results/snapshot.json (three arm outputs per prompt),
counts output tokens with tiktoken, prints the markdown comparison table,
and with --update-readme rewrites the table between the README markers.

No API key needed. Tokenizer note: tiktoken o200k_base is OpenAI's BPE and
approximates Claude's tokenizer. Ratios between arms are meaningful; read
absolute numbers as approximate. run.py records exact API token counts if
you want to regenerate with a key.

Run:  python benchmarks/measure.py [--update-readme] [--snapshot PATH]
"""

from __future__ import annotations

import argparse
import json
import statistics
import sys
from pathlib import Path

import tiktoken

SCRIPT_DIR = Path(__file__).parent
REPO_DIR = SCRIPT_DIR.parent
DEFAULT_SNAPSHOT = SCRIPT_DIR / "results" / "snapshot.json"
README_PATH = REPO_DIR / "README.md"

MARKER_START = "<!-- BENCHMARK-TABLE-START -->"
MARKER_END = "<!-- BENCHMARK-TABLE-END -->"

ARMS = ("normal", "caveman", "rocky")

LABELS = {
    "react-rerender": "Explain React re-render bug",
    "jwt-expiry": "Fix JWT expiry check",
    "pg-pool": "Set up PostgreSQL connection pool",
    "rebase-vs-merge": "Explain git rebase vs merge",
    "callback-to-async": "Refactor callback to async/await",
    "monolith-split": "Architecture: split the monolith?",
    "sql-injection-review": "Review route for security issues",
    "dockerfile-multistage": "Docker multi-stage build",
    "counter-race": "Debug PostgreSQL race condition",
    "error-boundary": "Implement React error boundary",
}

_ENCODING = tiktoken.get_encoding("o200k_base")


def count(text: str) -> int:
    return len(_ENCODING.encode(text))


def load_snapshot(path: Path = DEFAULT_SNAPSHOT) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def build_rows(snapshot: dict) -> list[dict]:
    rows = []
    for entry in snapshot["prompts"]:
        tokens = {arm: count(entry["outputs"][arm]) for arm in ARMS}
        rows.append(
            {
                "id": entry["id"],
                "tokens": tokens,
                "caveman_saved": 1 - tokens["caveman"] / tokens["normal"],
                "rocky_saved": 1 - tokens["rocky"] / tokens["normal"],
            }
        )
    return rows


def summarize(rows: list[dict]) -> dict:
    return {
        "avg": {arm: round(statistics.mean(r["tokens"][arm] for r in rows)) for arm in ARMS},
        "caveman_saved": statistics.mean(r["caveman_saved"] for r in rows),
        "rocky_saved": statistics.mean(r["rocky_saved"] for r in rows),
        "rocky_min": min(r["rocky_saved"] for r in rows),
        "rocky_max": max(r["rocky_saved"] for r in rows),
    }


def format_table(rows: list[dict], summary: dict) -> str:
    lines = [
        "| Task | Normal | Caveman | Rocky | Caveman saved | Rocky saved |",
        "|------|-------:|--------:|------:|--------------:|------------:|",
    ]
    for r in rows:
        t = r["tokens"]
        lines.append(
            f"| {LABELS.get(r['id'], r['id'])} | {t['normal']} | {t['caveman']} | {t['rocky']} "
            f"| {round(r['caveman_saved'] * 100)}% | {round(r['rocky_saved'] * 100)}% |"
        )
    a = summary["avg"]
    lines.append(
        f"| **Average** | **{a['normal']}** | **{a['caveman']}** | **{a['rocky']}** "
        f"| **{round(summary['caveman_saved'] * 100)}%** | **{round(summary['rocky_saved'] * 100)}%** |"
    )
    lines.append("")
    lines.append(
        f"*Rocky range: {round(summary['rocky_min'] * 100)}%–{round(summary['rocky_max'] * 100)}% "
        "saved across prompts. Counted with tiktoken o200k_base on the committed snapshot — "
        "see [benchmarks/](benchmarks/) to reproduce.*"
    )
    return "\n".join(lines)


def update_readme(table_md: str) -> None:
    content = README_PATH.read_text(encoding="utf-8")
    start = content.find(MARKER_START)
    end = content.find(MARKER_END)
    if start == -1 or end == -1:
        print("ERROR: benchmark markers not found in README.md", file=sys.stderr)
        sys.exit(1)
    new = content[: start + len(MARKER_START)] + "\n" + table_md + "\n" + content[end:]
    README_PATH.write_text(new, encoding="utf-8")
    print("README.md updated.", file=sys.stderr)


def main() -> None:
    parser = argparse.ArgumentParser(description="Measure committed benchmark snapshot")
    parser.add_argument("--snapshot", type=Path, default=DEFAULT_SNAPSHOT)
    parser.add_argument("--update-readme", action="store_true")
    args = parser.parse_args()

    snapshot = load_snapshot(args.snapshot)
    meta = snapshot.get("metadata", {})
    rows = build_rows(snapshot)
    summary = summarize(rows)
    table = format_table(rows, summary)

    print(f"_method: {meta.get('method', '?')} · generated: {meta.get('generated_at', '?')}_")
    print(f"_generator: {meta.get('generator', meta.get('model', '?'))}_")
    print()
    print(table)

    if args.update_readme:
        update_readme(table)


if __name__ == "__main__":
    main()
