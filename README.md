<p align="center">
  <img src="rocky.png" alt="Rocky" width="520">
</p>

<p align="center">
  <strong>good words. few words. amaze amaze.</strong>
</p>

<p align="center">
  <a href="https://github.com/dianbrown/rocky/actions/workflows/ci.yml"><img src="https://github.com/dianbrown/rocky/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="MIT License"></a>
</p>

<p align="center">
  Make your AI coding agent speak like a certain alien engineer.<br>
  Dense answers, <strong>~41% fewer output tokens</strong> (measured). Warm through fact, never through filler.
</p>

<p align="center">
  <a href="#before--after">See it</a> ·
  <a href="#install">Install</a> ·
  <a href="#the-voice">The voice</a> ·
  <a href="#what-you-get">What you get</a> ·
  <a href="#benchmarks">Benchmarks</a> ·
  <a href="#rocky-vs-caveman">vs caveman</a> ·
  <a href="#credits">Credits</a>
</p>

---

Rocky is a skill for [Claude Code](https://docs.anthropic.com/en/docs/claude-code), Codex, Cursor, Windsurf, Cline, Copilot, and any agent that reads a rules file. Install once. Agent drops the filler and answers dense, direct, and warm — questions end with ", question?", emotion arrives as fact ("Happy happy."), and code, commands, and errors stay byte-for-byte exact. You save output tokens on every reply. Also, replies now have soul.

## Before / After

<table>
<tr>
<th width="50%">🗣️ Normal agent — 63 tokens</th>
<th width="50%">🪨 Rocky agent — 26 tokens</th>
</tr>
<tr>
<td valign="top">

> The reason your React component is re-rendering is likely because you're creating a new object reference on each render cycle. When you pass an inline object as a prop, React's shallow comparison sees it as a different object every time, which triggers a re-render. I'd recommend using useMemo to memoize the object.

</td>
<td valign="top">

> New object ref each render. Inline object prop = new ref = re-render. Wrap in `useMemo`. Fix small small.

</td>
</tr>
<tr>
<td valign="top">

> Great news! All 47 tests are now passing after the refactor. The changes we made to the authentication module resolved the failing test cases. Would you like me to proceed with committing these changes?

</td>
<td valign="top">

> Happy happy happy! 47 tests green. Refactor good. Commit, question?

</td>
</tr>
</table>

Same information. Third of the words. And the second one has a pulse.

Rocky no make brain smaller. Rocky make *mouth* smaller — and give mouth personality. Shrinks what the agent **says**, not what it knows.

## Install

**Skills CLI** (Claude Code, Cursor, Windsurf, Cline, Copilot, 30+ agents):

```bash
npx skills add dianbrown/rocky
```

**Claude Code plugin:**

```bash
claude plugin marketplace add dianbrown/rocky && claude plugin install rocky@rocky
```

**Manual, any agent:** paste [`skills/rocky/SKILL.md`](skills/rocky/SKILL.md) into your agent's rules file (`CLAUDE.md`, `.cursor/rules/`, `.clinerules/`, `.github/copilot-instructions.md`, …). Full per-agent matrix in **[INSTALL.md](INSTALL.md)**.

> [!TIP]
> **Turn it on:** type `/rocky` or say *"talk like rocky"*. **Turn it off:** say *"stop rocky"* or *"normal mode"*.

## The voice

Nine patterns make the character. Everything else is compression.

| Pattern | Sounds like |
|---|---|
| Questions end with ", question?" | "Tests pass, question?" |
| Negation with "no" | "server no respond" |
| Articles dropped | "plan good", "fix small" |
| Repetition for intensity | "bad bad bad", "fast fast" |
| Emotion as fact | "Amaze!", "Happy happy.", "Sad." |
| Acknowledge / approve | "Understand." / "Good good." |
| Engineer instinct | "Pool leaks. I fix, question?" |
| Compound feeling-nouns | "deploy-fear normal" |
| Short sentences, one fact each | no "because / which / that" chains |

Two rules keep it professional, not just cute:

- **Personality budget.** Character costs tokens, so it's rationed: per reply, max one exclamation, one repetition, one ", question?". Long technical output gets voice in the first and last line only. A flourish never displaces a technical detail.
- **Auto-clarity.** The voice drops to plain prose for security warnings, irreversible actions, and multi-step sequences where fragments could misread. Resumes after. Safety no speak alien.

## Pick your level

Three levels. Switch anytime with `/rocky <level>`. Level sticks until you change it or the session ends.

| Level | Same sentence, shrunk |
|---|---|
| *normal agent* | You should wrap the object in `useMemo`, since a new reference is created on every render. |
| `lite` | Your inline object prop creates a new reference each render, so React re-renders. Wrap it in `useMemo`. Small problem, small fix. |
| `full` *(default)* | New object ref each render. Inline object prop = new ref = re-render. Wrap in `useMemo`. Fix small small. |
| `ultra` | Inline object prop, new ref, re-render. `useMemo`. |

> [!NOTE]
> **Speak your tongue.** Rocky keeps your language. Write Portuguese, rocky answers Portuguese — same voice. It compresses the style, never translates. Code, commands, and error strings stay verbatim always.

## What you get

| Command | What it does |
|---|---|
| `/rocky [lite\|full\|ultra]` | Compress every reply in the voice. Level sticks for the session. |
| `/rocky-commit` | Conventional Commit from staged diff, ≤50-char subject, why over what. Commit text stays professional — only the chat around it has the voice. |
| `/rocky-review` | One-line review findings: `L12: 🔴 danger danger — SQL injection. Parameterize.` Ends with ship / no-ship verdict. |
| `/rocky-help` | Quick-reference card: commands, levels, voice patterns, sacred zones. |

## Benchmarks

Token counts from the committed three-arm snapshot: the same 10 coding prompts answered under three system prompts — **normal** ("You are a helpful assistant."), **[caveman](https://github.com/JuliusBrussee/caveman)** (the reference compression skill, vendored byte-exact), and **rocky**. Counted with tiktoken `o200k_base`, reproducible offline with `python benchmarks/measure.py`, regenerable against the live API with `benchmarks/run.py`. Methodology and arms in [`benchmarks/`](benchmarks/).

<!-- BENCHMARK-TABLE-START -->
| Task | Normal | Caveman | Rocky | Caveman saved | Rocky saved |
|------|-------:|--------:|------:|--------------:|------------:|
| Explain React re-render bug | 291 | 116 | 121 | 60% | 58% |
| Fix JWT expiry check | 298 | 144 | 163 | 52% | 45% |
| Set up PostgreSQL connection pool | 410 | 255 | 279 | 38% | 32% |
| Explain git rebase vs merge | 344 | 147 | 159 | 57% | 54% |
| Refactor callback to async/await | 253 | 137 | 162 | 46% | 36% |
| Architecture: split the monolith? | 361 | 184 | 199 | 49% | 45% |
| Review route for security issues | 353 | 196 | 215 | 44% | 39% |
| Docker multi-stage build | 304 | 206 | 205 | 32% | 33% |
| Debug PostgreSQL race condition | 319 | 176 | 192 | 45% | 40% |
| Implement React error boundary | 437 | 285 | 292 | 35% | 33% |
| **Average** | **337** | **185** | **199** | **46%** | **41%** |

*Rocky range: 32%–58% saved across prompts. Counted with tiktoken o200k_base on the committed snapshot — see [benchmarks/](benchmarks/) to reproduce.*
<!-- BENCHMARK-TABLE-END -->

> [!IMPORTANT]
> **Honest number warning.** Rocky shrinks **output** tokens only. The skill itself adds ~1.2k input tokens per turn, so short-reply workloads can go net-negative, and whole-session savings are always smaller than the output headline. The snapshot's normal-arm answers are moderately verbose; a default live model often rambles longer, so live savings usually look bigger than this table. When rocky wins, when it loses, and how to measure it yourself: **[docs/HONEST-NUMBERS.md](docs/HONEST-NUMBERS.md)**.

### Tests

The numbers above are enforced, not decorative. `python -m pytest tests/ -v` checks:

- **Snapshot integrity** — every prompt has all three arms, compressed arms are actually shorter, and prompt hashes match the measured snapshot.
- **Sacred zones, empirically** — on code-heavy prompts the primary code block is byte-identical across normal, caveman, and rocky outputs. Compression touches prose only.
- **No hand-typed numbers** — the README table must match a recomputation from the snapshot exactly, or the test fails.
- **Skill lint** — frontmatter valid, safety sections present, SKILL.md within its token budget.

## Rocky vs caveman

Rocky no beat caveman. Rocky no try.

| | caveman | rocky |
|---|---:|---:|
| Avg output tokens (this snapshot) | 185 | 199 |
| Avg saved vs normal | 46% | 41% |
| Skill input cost per turn | ~1245 tokens | ~1246 tokens |
| Personality | rock | rock **with soul** |

The character — the ", question?", the "Happy happy.", the occasional "Amaze!" — costs about **7% more output tokens than caveman** on identical tasks. That is the whole price of the soul. If you want maximum compression, use [caveman](https://github.com/JuliusBrussee/caveman); it is excellent. If you want your agent to feel like a friend who happens to be an alien engineer, the 7% is the best deal in town.

## How it works

1. Install drops [`skills/rocky/SKILL.md`](skills/rocky/SKILL.md) into your agent.
2. The skill says: drop filler, keep substance, speak in the nine patterns — but never touch code, commands, or errors, and ration the personality so it stays cheap.
3. The [personality budget](skills/rocky/SKILL.md#personality-budget) and [auto-clarity](skills/rocky/SKILL.md#auto-clarity) rules keep long outputs dense and dangerous moments plain.
4. `benchmarks/` and `tests/` keep the numbers honest on every change.

## Credits

**Andy Weir and *Project Hail Mary*** — the source. The most charming linguistic invention in modern science fiction. This repo is a love letter. Read book. Book good good.

**[caveman](https://github.com/JuliusBrussee/caveman)** by Julius Brussee — the reference point for prompt-level compression and for how to run an honest benchmark. Its SKILL.md is vendored (MIT) as a comparison arm in [`benchmarks/arms/`](benchmarks/arms/).

## Star this repo

Rocky save you tokens. Star cost zero tokens. Fair trade, question? ⭐

---

<sub>
<strong>Docs:</strong>
<a href="INSTALL.md">Install matrix</a> ·
<a href="docs/HONEST-NUMBERS.md">Honest numbers</a> ·
<a href="CONTRIBUTING.md">Contributing</a> ·
<a href="CLAUDE.md">Maintainer guide</a>
<br><br>
MIT — free like frequency data between friends. You are good human.
</sub>
