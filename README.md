# before-you-build

Check how crowded a project idea already is on GitHub, before you spend a weekend building a duplicate of something that already exists.

## Why this exists

Built directly from real experience: two ideas planned for the same shipping session — "a Hacker News MCP server" and "a GitHub-trending MCP server" — both turned out to already have several existing implementations, found only by actually searching first. This turns that search into a five-second habit instead of an afterthought.

## Install

```bash
pip install -r requirements.txt
```

## Usage

```bash
python -m before_you_build "reddit mcp server"
```

```
"reddit mcp server" -- 23 matching repos on GitHub

Some existing attempts, but none has taken off -- there may still be room.

Top matches:
      142  someuser/reddit-mcp
           An MCP server for browsing Reddit
           https://github.com/someuser/reddit-mcp
      ...
```

Set `GITHUB_TOKEN` to raise the rate limit.

## Verdict thresholds

Deliberately simple and transparent — not a black-box score. The raw count and top matches are always shown; the verdict is just a plain-language label over them:

- **0 matches** — wide open
- **fewer than 5 matches** — lightly explored
- **5+ matches, but the top one has fewer than 200 stars** — some attempts, but nothing has taken off
- **5+ matches, top one has 200+ stars** — crowded

## License

MIT
