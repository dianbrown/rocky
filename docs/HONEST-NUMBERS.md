# Honest Numbers

Rocky saves tokens sometimes. Rocky costs tokens sometimes. This page says which is which, with real numbers. If rocky loses for your workload, this page tells you to turn it off.

## What rocky actually does

Rocky is a system-prompt skill. It makes the model **write shorter output, in character**. That is the whole mechanism. It does not compress your input, your context, your files, or the model's thinking tokens.

## The measured numbers

| What | Number | How measured | Source |
|---|---|---|---|
| Output reduction vs the normal arm | **41% average** (range 32–58%) | tiktoken `o200k_base` counts on the committed three-arm snapshot, 10 prompts | [`benchmarks/`](../benchmarks/) |
| Caveman on the identical prompts | 46% average | same snapshot, same tokenizer | [`benchmarks/arms/`](../benchmarks/arms/) |
| The voice tax vs caveman | **~7% more output tokens** (185 → 199 avg) | same snapshot | [README table](../README.md#benchmarks) |
| Input reduction from the skill | **0%** | it's an output-style instruction | — |
| Input cost the skill *adds* | **~1246 tokens per turn** | tiktoken count of `SKILL.md` injected into context | [`skills/rocky/SKILL.md`](../skills/rocky/SKILL.md) |

Notes on methodology, in plain terms:

- The committed snapshot's outputs were written by a Claude model (claude-fable-5) under each committed arm system prompt, one response per (prompt, arm). Counted offline with `benchmarks/measure.py`. The README table is regenerated from the snapshot and a test fails if it drifts.
- tiktoken `o200k_base` is OpenAI's tokenizer and approximates Claude's. The **ratios between arms** are the meaningful numbers; read absolutes as approximate.
- The snapshot's normal-arm answers are moderately verbose (~340 tokens average). A default live model frequently rambles to 700–1200+ tokens on the same prompts, which is why live A/B runs (like caveman's own benchmarks) show bigger headline percentages. Our number is the conservative one.
- Want live numbers? `python benchmarks/run.py` reruns all three arms against the Claude API with your key and records exact `usage.output_tokens`.

## When rocky wins

- **Long chatty outputs.** Explanations, architecture discussions, reviews, debugging walkthroughs — anywhere the model writes many hundreds of output tokens per reply.
- **Long sessions.** Per-reply savings compound; the fixed ~1.2k/turn rule cost stays flat.
- **Reading speed and morale.** Shorter replies read faster, and "Happy happy happy! 47 tests green." lands better than a paragraph. For many users this, not cost, is the real win.

## When rocky loses (net-negative)

Plainly: **the skill costs ~1.2k input tokens every turn. If it saves less output than that, you are paying to use it.**

- **Terse Q&A workloads.** If your normal replies are ~150 output tokens, rocky saves maybe 60 of them and costs ~1.2k of input overhead. Net loss. Turn it off.
- **Per-request billing.** Agents that charge per message or credit (not per token) gain zero from shorter replies.
- **Session-level totals** are always smaller than the output-reduction headline, because input tokens dominate agentic coding sessions.
- **Maximum-compression needs.** If every output token matters and character matters zero, use [caveman](https://github.com/JuliusBrussee/caveman) — it beats rocky by ~5 points on identical tasks, on purpose. Rocky spends those points on soul.

## Measure it yourself

1. **The only fully honest test is an A/B**: run the same task with and without rocky and compare your provider's own usage page. That number outranks anything this repo prints.
2. **Reproduce our numbers offline**: `pip install -r benchmarks/requirements.txt`, then `python benchmarks/measure.py`. No key needed.
3. **Regenerate against the live API**: `python benchmarks/run.py` with `ANTHROPIC_API_KEY` set.

## Rule of thumb

> Normal reply longer than ~1.5–2k output tokens → rocky probably saves you money.
> Normal reply shorter than that, or you pay per request → rocky probably costs you money.
> Either way, replies read faster and have a pulse. That part is free.

Found a workload where our numbers are wrong? Open an issue with the A/B. It goes on this page.
