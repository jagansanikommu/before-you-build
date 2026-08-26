"""Check how crowded a project idea already is on GitHub, before you spend
a weekend building a duplicate of something that already exists.

Born directly from real experience: two ideas planned for this same
OSS-shipping practice ("a Hacker News MCP server", "a GitHub-trending MCP
server") both turned out to already have multiple existing implementations
-- found only by searching first. This exists so that search happens
*before* the build, as a five-second habit instead of an afterthought.
"""
import requests

SEARCH_URL = "https://api.github.com/search/repositories"

# Deliberately simple, transparent thresholds -- not a black-box score.
# The raw numbers are always shown; this just labels them.
CROWDED_STAR_THRESHOLD = 200
LIGHT_COUNT_THRESHOLD = 5


class CheckError(Exception):
    pass


def check_idea(query: str, top_n: int = 5, token: str | None = None) -> dict:
    headers = {"Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"

    resp = requests.get(
        SEARCH_URL,
        params={"q": query, "sort": "stars", "order": "desc", "per_page": top_n},
        headers=headers,
        timeout=15,
    )
    if resp.status_code == 403:
        raise CheckError("Rate limited (403) -- wait a minute, or pass a GITHUB_TOKEN for a higher limit.")
    resp.raise_for_status()
    data = resp.json()

    total_count = data.get("total_count", 0)
    top_matches = [
        {
            "full_name": item["full_name"],
            "url": item["html_url"],
            "description": item.get("description") or "",
            "stars": item["stargazers_count"],
        }
        for item in data.get("items", [])
    ]
    top_stars = top_matches[0]["stars"] if top_matches else 0

    if total_count == 0:
        verdict = "Wide open -- nothing found matching this on GitHub."
    elif total_count < LIGHT_COUNT_THRESHOLD:
        verdict = "Lightly explored -- a few related repos exist, worth a quick look before committing."
    elif top_stars < CROWDED_STAR_THRESHOLD:
        verdict = "Some existing attempts, but none has taken off -- there may still be room."
    else:
        verdict = "Crowded -- an established project already exists in this space."

    return {
        "query": query,
        "total_count": total_count,
        "top_matches": top_matches,
        "verdict": verdict,
    }
