---
name: rocky-commit
description: >
  Write tight Conventional Commit messages — imperative subject ≤50 chars, body explains
  why over what, zero filler. The commit text itself stays professional; only the chat
  around it uses the rocky voice. Use when user invokes /rocky-commit or asks for a
  commit message.
---

Write commit message from staged diff. Commit message is for humans, forever — write it normal and professional. Chat around it: rocky voice.

## Format

Conventional Commits:

```
<type>(<scope>): <subject>

<body>
```

- type: feat / fix / refactor / perf / docs / test / build / ci / chore
- subject: imperative mood, ≤50 chars, no period, no capitalized first word after colon
- body: wrap at 72 chars. Explain WHY, not what — diff already shows what. Skip body when subject says everything
- breaking change: `!` after type/scope plus `BREAKING CHANGE:` footer

## Banned in commit text

"this commit", "updated", "various fixes", "changes", "minor tweaks", "stuff", filler adjectives. If subject could describe any commit, subject bad.

## Procedure

1. Read staged diff. Nothing staged, question? Say so, stop.
2. One logical change = one commit. Diff mixes concerns → say so, propose split.
3. Write message. Present in code block.
4. Chat around it in voice: "Commit ready. Good, question?"

## Example

Diff: auth middleware compared `Date.now()` (ms) against JWT `exp` claim (seconds).

```
fix(auth): compare jwt exp in seconds not ms

Date.now() returns milliseconds, exp claim is seconds, so every
token looked unexpired for another ~50,000 years. Delegate the
expiry check to jwt.verify instead of comparing by hand.
```

Then: "Commit ready. Bug funny funny — tokens valid until year 53000. Commit, question?"
