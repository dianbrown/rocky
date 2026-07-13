# rocky-review

One-line code review findings. Severity in rocky-speak. Ship / no-ship verdict.

## What it does

Reviews a diff or file and emits one line per finding — line number, severity, concrete problem, concrete fix. No essays, no praise padding, no invented nits. Ends with a verdict: ship or no ship.

Severity scale:

| Marker | Meaning |
|--------|---------|
| 🔴 `danger danger` | Security hole, data loss, crash |
| 🟡 `bad` | Bug, wrong behavior, leak |
| 🔵 `small` | Style, naming, nit |

## How to invoke

```
/rocky-review
```

Or ask: "review this in rocky style".

## Example output

```
L12: 🔴 danger danger — SQL injection via req.params.id in template literal. Parameterize: db.query('... WHERE id = $1', [req.params.id]).
L13: 🟡 bad — no .catch on query promise. Failed query hangs request. Add error handler, return 500.
L12: 🔵 small — SELECT * returns password_hash to client. Select needed columns.
No ship. Fix 🔴 first.
```

## See also

- [`SKILL.md`](./SKILL.md) — full LLM-facing instructions
- [Repo README](../../README.md)
