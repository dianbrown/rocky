# Contributing

Contributions welcome. The bar is simple: **numbers real, voice recognizable, tests green.**

## The core artifact

[`skills/rocky/SKILL.md`](skills/rocky/SKILL.md) is the product. Everything else supports it.

Any change to a `SKILL.md` needs, in the PR:

1. **Before/after examples** showing the improvement on at least two prompts.
2. **Token counts** for both (tiktoken `o200k_base` or the Claude API token counter). No counts = no merge.
3. **Voice check** — someone who has read the book should recognize the output. If a change makes it more compressed but less *him*, it belongs in [caveman](https://github.com/JuliusBrussee/caveman), not here.

Voice changes also have hard constraints, enforced by tests:

- The **Persistence**, **Personality budget**, **Compression rules**, **Auto-Clarity**, and **Boundaries** sections must survive any edit.
- `skills/rocky/SKILL.md` must stay ≤1400 tokens (it's injected every turn; see [docs/HONEST-NUMBERS.md](docs/HONEST-NUMBERS.md)).

## Running the tests

```bash
pip install -r benchmarks/requirements.txt pytest
python -m pytest tests/ -v
```

The tests fail if: a skill loses a required section, the SKILL.md exceeds its token budget, the snapshot is incomplete, a code-locked prompt's primary code block differs between arms, or the README benchmark table doesn't match a recomputation from the snapshot.

## Regenerating the benchmark

Edited a SKILL.md in a way that changes output style? The snapshot and table must follow:

- **Live (preferred):** `python benchmarks/run.py` with `ANTHROPIC_API_KEY` set, then point `measure.py` at the new snapshot and run with `--update-readme`.
- **Offline table refresh only:** `python benchmarks/measure.py --update-readme`.

Never hand-edit numbers in the README — the table is generated, and a test enforces it.

## What's most useful

- **Test outputs.** Run the skill against your agent, share what felt right and what felt off, with examples. Open an issue.
- **Drift reports.** Long sessions where the voice erodes back to normal hedging — paste the transcript point where it broke.
- **Benchmark prompts.** Real-world prompts where rocky does unusually well or badly.

## Ground rules

- Benchmark and eval numbers must come from real runs. Never fabricate, never round up.
- The vendored [`benchmarks/arms/caveman.SKILL.md`](benchmarks/arms/caveman.SKILL.md) stays byte-exact to upstream — it's a comparison arm, not ours to improve.
- Sacred zones (code, commands, paths, errors) are non-negotiable in every skill.
