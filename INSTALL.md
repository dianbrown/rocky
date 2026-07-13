# Install

Rocky is a prompt skill — a Markdown file your agent loads as rules. No binaries, no network calls after install, nothing to run.

> Replace `dianbrown` with the actual GitHub owner if you forked this repo.

## Skills CLI (recommended, 30+ agents)

```bash
npx skills add dianbrown/rocky
```

Install a single skill:

```bash
npx skills add dianbrown/rocky --skill rocky
npx skills add dianbrown/rocky --skill rocky-commit
npx skills add dianbrown/rocky --skill rocky-review
npx skills add dianbrown/rocky --skill rocky-help
```

Target a specific agent:

```bash
npx skills add dianbrown/rocky -a cursor
npx skills add dianbrown/rocky -a windsurf
npx skills add dianbrown/rocky -a cline
```

## Claude Code plugin

```bash
claude plugin marketplace add dianbrown/rocky
claude plugin install rocky@rocky
```

Then `/rocky` in any session.

## Manual install (any agent)

Paste the contents of [`skills/rocky/SKILL.md`](skills/rocky/SKILL.md) into your agent's rules file:

| Agent | File |
|-------|------|
| Claude Code | `CLAUDE.md` (project) or `~/.claude/CLAUDE.md` (global) |
| Codex | `AGENTS.md` |
| Gemini CLI | `GEMINI.md` |
| Cursor | `.cursor/rules/rocky.mdc` |
| Windsurf | `.windsurf/rules/rocky.md` |
| Cline | `.clinerules/rocky.md` |
| Copilot | `.github/copilot-instructions.md` |
| Anything else | its system prompt or rules file |

Rules-file installs are always-on from message one — no activation command needed.

## Activation

| Say | Result |
|-----|--------|
| `/rocky` or "talk like rocky" | full mode (default) |
| `/rocky lite` | full sentences, no filler, light voice |
| `/rocky ultra` | maximum compression, voice fingerprint only |
| "stop rocky" / "normal mode" | back to normal prose |

## Uninstall

- Skills CLI: remove via your agent's skill manager, or delete the installed skill directory.
- Claude Code plugin: `claude plugin uninstall rocky@rocky`.
- Manual: delete the pasted block from your rules file.

## Verify it worked

Ask your agent: *"Did the tests pass?"*-style question. If the reply comes back shaped like "Tests pass, question? Show output." — rocky is on. Amaze.
