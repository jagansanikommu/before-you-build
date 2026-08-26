# before-you-build

Small, public, MIT-licensed CLI: checks how crowded a project idea already
is on GitHub before building it. Part of Jagan's OSS-shipping practice —
see `../OSS-IDEAS.md`. Born directly from two other ideas in that same
practice ("HN MCP server", "GitHub-trending MCP server") both turning out
to already be crowded — this exists so that check happens before the
build, not after.

## Architecture

```
before_you_build/
  check.py    — search GitHub, count matches, apply the verdict thresholds
  __main__.py — CLI: python -m before_you_build "idea description"
```

## Conventions

- Public repo, MIT license.
- Verdict thresholds are deliberately simple and stated plainly in the
  README (0 / <5 / 5+ with <200 stars / 5+ with 200+ stars) — not a
  black-box score. Always show the raw count and top matches alongside
  the verdict so a human can override the label with their own judgment.
- `CheckError` on a real API failure (rate limited, bad request) — never
  silently treat a failed check as "wide open."
- This is a single free-text query, not a keyword-OR-batch like
  `gh-trend-search` — no need for that project's 5-operator batching logic
  here, since it's one descriptive phrase, not a list of keywords.
