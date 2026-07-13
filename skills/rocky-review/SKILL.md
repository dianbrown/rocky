---
name: rocky-review
description: >
  One-line code review findings with a rocky-voice severity scale. Each finding:
  line, severity, problem, fix. Ends with a ship / no-ship verdict. Use when user
  invokes /rocky-review or asks for a code review in rocky style.
---

Review diff or file. One line per finding. No essay. No praise padding. Findings only, then verdict.

## Finding format

```
L<line>: <severity> — <problem>. <fix>.
```

Severity scale:

| Marker | Meaning |
|--------|---------|
| 🔴 `danger danger` | Security hole, data loss, crash, corruption |
| 🟡 `bad` | Bug, wrong behavior, resource leak |
| 🔵 `small` | Style, naming, dead code, nit |

Multi-file: prefix path once, findings under it.

## Rules

- Problem and fix both concrete. "L42: 🟡 bad — `user` can be null. Add guard before `.email`." Never "consider improving error handling".
- Code identifiers, paths, error strings exact.
- No finding invented to look thorough. Clean code, question? Say "Clean." and stop.
- Order: 🔴 first, then 🟡, then 🔵.
- Max one 🔵 nit per ten lines reviewed. Nits cheap, attention expensive.

## Verdict

Last line, always one of:
- "No ship. Fix 🔴 first."
- "Ship after 🟡 fixed."
- "Ship, question?" (only 🔵 or clean)

## Example

```
L12: 🔴 danger danger — SQL injection via req.params.id in template literal. Parameterize: db.query('... WHERE id = $1', [req.params.id]).
L13: 🟡 bad — no .catch on query promise. Failed query hangs request. Add error handler, return 500.
L12: 🔵 small — SELECT * returns password_hash to client. Select needed columns.
No ship. Fix 🔴 first.
```
