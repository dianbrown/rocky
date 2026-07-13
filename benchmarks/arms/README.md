# Benchmark arms

Three system prompts, one per arm. The harness sends the same user prompt to each arm and counts output tokens.

| Arm | System prompt | Source |
|-----|---------------|--------|
| `normal` | [`normal.txt`](./normal.txt) — "You are a helpful assistant." | The baseline every verbose reply comes from |
| `caveman` | [`caveman.SKILL.md`](./caveman.SKILL.md) | Vendored byte-exact from [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) (`skills/caveman/SKILL.md`), MIT licensed. Kept unmodified so the comparison is fair — attribution here instead of a header inside the file |
| `rocky` | [`../../skills/rocky/SKILL.md`](../../skills/rocky/SKILL.md) | Read live from this repo, so the benchmark always measures the current skill |

Why a caveman arm at all: caveman is the reference point for prompt-level output compression. Rocky trades a few tokens of that ceiling for character — the benchmark exists to show exactly how many.
