#!/usr/bin/env python3
"""Live benchmark: normal vs caveman vs rocky output token counts.

Sends every prompt in prompts.json to the Claude API three times over,
once per arm (see arms/README.md), records real output token counts from
the API usage field, and writes a snapshot compatible with measure.py.

Needs ANTHROPIC_API_KEY (env var or repo-root .env.local — only that key
is ever read from the file). Offline analysis of the committed snapshot
needs no key: use measure.py.
"""

import argparse
import hashlib
import json
import os
import statistics
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

_API_KEY_VAR = "ANTHROPIC_API_KEY"

SCRIPT_DIR = Path(__file__).parent
REPO_DIR = SCRIPT_DIR.parent
PROMPTS_PATH = SCRIPT_DIR / "prompts.json"
RESULTS_DIR = SCRIPT_DIR / "results"

ARM_SOURCES = {
    "normal": SCRIPT_DIR / "arms" / "normal.txt",
    "caveman": SCRIPT_DIR / "arms" / "caveman.SKILL.md",
    "rocky": REPO_DIR / "skills" / "rocky" / "SKILL.md",
}

# Read ANTHROPIC_API_KEY — and only it — from repo-root .env.local.
_env_file = REPO_DIR / ".env.local"
if _API_KEY_VAR not in os.environ and _env_file.exists():
    for line in _env_file.read_text().splitlines():
        key, _, value = line.strip().partition("=")
        if key.strip() == _API_KEY_VAR and value:
            os.environ.setdefault(_API_KEY_VAR, value.strip())
            break


def load_prompts():
    with open(PROMPTS_PATH, encoding="utf-8") as f:
        return json.load(f)["prompts"]


def load_arms():
    return {name: path.read_text(encoding="utf-8") for name, path in ARM_SOURCES.items()}


def call_api(client, model, system, prompt, max_retries=3):
    import anthropic

    delays = [5, 10, 20]
    for attempt in range(max_retries + 1):
        try:
            response = client.messages.create(
                model=model,
                max_tokens=4096,
                temperature=0,
                system=system,
                messages=[{"role": "user", "content": prompt}],
            )
            return {
                "output_tokens": response.usage.output_tokens,
                "text": response.content[0].text,
                "stop_reason": response.stop_reason,
            }
        except anthropic.RateLimitError:
            if attempt < max_retries:
                delay = delays[min(attempt, len(delays) - 1)]
                print(f"  rate limited, retry in {delay}s", file=sys.stderr)
                time.sleep(delay)
            else:
                raise


def run(client, model, prompts, arms, trials):
    entries = []
    for i, p in enumerate(prompts, 1):
        entry = {"id": p["id"], "category": p["category"], "prompt": p["prompt"], "outputs": {}, "api_tokens": {}}
        for arm, system in arms.items():
            samples = []
            for t in range(1, trials + 1):
                print(f"[{i}/{len(prompts)}] {p['id']} | {arm} | trial {t}/{trials}", file=sys.stderr)
                samples.append(call_api(client, model, system, p["prompt"]))
                time.sleep(0.5)
            median_sample = sorted(samples, key=lambda s: s["output_tokens"])[len(samples) // 2]
            entry["outputs"][arm] = median_sample["text"]
            entry["api_tokens"][arm] = int(statistics.median(s["output_tokens"] for s in samples))
        entries.append(entry)
    return entries


def main():
    parser = argparse.ArgumentParser(description="Benchmark normal vs caveman vs rocky")
    parser.add_argument("--trials", type=int, default=3, help="trials per prompt per arm (default: 3)")
    parser.add_argument("--model", default="claude-sonnet-5", help="model id")
    parser.add_argument("--dry-run", action="store_true", help="print plan, no API calls")
    args = parser.parse_args()

    prompts = load_prompts()
    arms = load_arms()

    if args.dry_run:
        print(f"model:  {args.model}")
        print(f"trials: {args.trials}")
        print(f"arms:   {', '.join(arms)}")
        print(f"prompts: {len(prompts)}")
        print(f"total API calls: {len(prompts) * len(arms) * args.trials}")
        return

    import anthropic

    client = anthropic.Anthropic()
    entries = run(client, args.model, prompts, arms, args.trials)

    snapshot = {
        "metadata": {
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "method": "live-api",
            "model": args.model,
            "trials": args.trials,
            "token_source": "api usage.output_tokens (median of trials)",
            "rocky_skill_sha256": hashlib.sha256(ARM_SOURCES["rocky"].read_bytes()).hexdigest(),
            "caveman_skill_sha256": hashlib.sha256(ARM_SOURCES["caveman"].read_bytes()).hexdigest(),
        },
        "prompts": entries,
    }

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    out = RESULTS_DIR / f"benchmark_{ts}.json"
    out.write_text(json.dumps(snapshot, indent=2), encoding="utf-8")
    print(f"snapshot written: {out}", file=sys.stderr)
    print("run `python benchmarks/measure.py --snapshot " + str(out) + " --update-readme` to refresh the README table", file=sys.stderr)


if __name__ == "__main__":
    main()
