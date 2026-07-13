# Benchmarks

Three-arm comparison: **normal** vs **caveman** vs **rocky**, same 10 coding prompts, output tokens counted. The README table is generated from here and a test fails if it drifts.

## Layout

| File | What |
|---|---|
| [`prompts.json`](./prompts.json) | The 10 prompts — debugging, bugfix, setup, explanation, refactor, architecture, review, devops, implementation |
| [`arms/`](./arms/) | The three system prompts (see its README for sources and attribution) |
| [`results/snapshot.json`](./results/snapshot.json) | Committed transcript: one output per (prompt, arm), plus metadata describing exactly how it was generated |
| [`run.py`](./run.py) | Live harness — reruns all arms against the Claude API, records exact `usage.output_tokens`, writes a fresh snapshot |
| [`measure.py`](./measure.py) | Offline — counts the committed snapshot with tiktoken `o200k_base`, prints the table, `--update-readme` rewrites the README between markers |

## Reproduce offline (no key)

```bash
pip install -r benchmarks/requirements.txt
python benchmarks/measure.py
```

## Regenerate live (needs a key)

```bash
export ANTHROPIC_API_KEY=sk-ant-...   # or put it in .env.local
python benchmarks/run.py --trials 3
python benchmarks/measure.py --snapshot benchmarks/results/benchmark_<ts>.json --update-readme
```

## Methodology notes

- **Where the committed outputs come from** is stated in the snapshot's own `metadata`: each was written by a Claude model under the committed arm system prompt, one response per (prompt, arm). `run.py` exists so anyone can regenerate the whole thing against the live API and check we're not flattering ourselves.
- **Tokenizer:** tiktoken `o200k_base` approximates Claude's BPE. Ratios between arms are the meaningful numbers; absolutes are approximate. `run.py` records exact API counts.
- **Sacred zones are tested, not just claimed:** prompts flagged `code_locked` keep their primary code block byte-identical across all three arms — `tests/test_benchmark_snapshot.py` enforces it. Compression happens in prose only.
- **Why a caveman arm:** [caveman](https://github.com/JuliusBrussee/caveman) is the reference for prompt-level output compression. Rocky deliberately trades a few points of that ceiling for character; the benchmark exists to show exactly how many (currently ~5 points, or ~7% more output tokens than caveman).
- **Conservative baseline:** the snapshot's normal-arm answers are moderately verbose (~340 tokens avg). Live default replies often run 2–3× longer, so live runs typically show bigger savings than the committed table.
