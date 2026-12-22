"""Open-source contributions to getsentry/sentry-dart, kept up to date from the GitHub API.

The README section is generated from this data. The last successful result is
cached in oss-sentry.json so the README can be rebuilt offline or when the API
is not reachable (fallback: last known state).

Run through build_readme.py, or directly:
  GH_TOKEN=$(gh auth token) python .github/scripts/oss.py
"""

import json
import os
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

REPO = "getsentry/sentry-dart"
AUTHOR = "VectoDE"
API = "https://api.github.com"
CACHE = Path(__file__).with_name("oss-sentry.json")


def _get(path):
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if not token:
        raise RuntimeError("GH_TOKEN is not set")
    request = urllib.request.Request(
        f"{API}{path}",
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "VectoDE-profile-build",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def _search():
    items, page = [], 1
    query = urllib.parse.quote(f"repo:{REPO} is:pr author:{AUTHOR}")
    while True:
        data = _get(f"/search/issues?q={query}&per_page=100&page={page}")
        items += data.get("items", [])
        if not data.get("items") or len(items) >= data.get("total_count", 0):
            return items
        page += 1


def _releases():
    releases = [r for r in _get(f"/repos/{REPO}/releases?per_page=100") if not r.get("draft")]
    return sorted(releases, key=lambda r: r.get("published_at") or "")


def fetch():
    """Current contributions, sorted by PR number; releases only where the release notes name the PR."""
    items = _search()
    if not items:
        raise RuntimeError("the search returned no pull requests")
    releases = _releases()
    contributions = []
    for item in items:
        number = item["number"]
        merged = bool((item.get("pull_request") or {}).get("merged_at"))
        release = None
        if merged:
            matches = [r for r in releases if re.search(rf"#{number}\b", r.get("body") or "")]
            stable = [r for r in matches if "-" not in r["tag_name"]]
            chosen = (stable or matches or [None])[0]
            if chosen:
                release = {"tag": chosen["tag_name"], "url": chosen["html_url"]}
        contributions.append(
            {
                "number": number,
                "title": item["title"],
                "url": item["html_url"],
                "state": "merged" if merged else "open",
                "release": release,
            }
        )
    return {"repository": REPO, "contributions": sorted(contributions, key=lambda c: c["number"])}


def load():
    """Fetch from the API and update the cache; fall back to the last known state."""
    try:
        data = fetch()
        CACHE.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        return data["contributions"]
    except Exception as error:  # noqa: BLE001 - any API/network problem falls back to the cache
        print(f"oss: falling back to {CACHE.name}: {error}", file=sys.stderr)
        if CACHE.exists():
            return json.loads(CACHE.read_text(encoding="utf-8"))["contributions"]
        return []


if __name__ == "__main__":
    for contribution in load():
        print(contribution["number"], contribution["state"], contribution["release"], contribution["title"])
