# rocky-commit

Tight Conventional Commit messages. Why over what. Zero filler.

## What it does

Reads your staged diff and writes a Conventional Commit message: imperative subject ≤50 chars, body wrapped at 72 explaining *why* the change exists (the diff already shows *what*). Bans filler subjects like "updated" and "various fixes". If the diff mixes unrelated concerns, it says so and proposes a split.

The commit text itself is written in normal professional English — commits outlive sessions and belong to future humans. Only the chat around it is in the rocky voice.

## How to invoke

```
/rocky-commit
```

Or ask: "write the commit message".

## Example

```
fix(auth): compare jwt exp in seconds not ms

Date.now() returns milliseconds, exp claim is seconds, so every
token looked unexpired for another ~50,000 years. Delegate the
expiry check to jwt.verify instead of comparing by hand.
```

> Commit ready. Bug funny funny — tokens valid until year 53000. Commit, question?

## See also

- [`SKILL.md`](./SKILL.md) — full LLM-facing instructions
- [Repo README](../../README.md)
