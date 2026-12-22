"""Checks every external link and local asset reference in the documentation.

Scans the Markdown files in the repository root and under docs/ for
http(s) URLs and relative links (Markdown links and href/src attributes).
A local target must exist on disk. An external URL is

  ok       when it answers with a 2xx/3xx status,
  blocked  when the server refuses bots (401, 403, 405, 406, 429, 451, 999, 5xx),
  dead     when it answers 404/410 or the domain does not resolve,
  unreachable on timeouts, TLS or connection errors.

Blocked and unreachable URLs are reported as warnings (they depend on the
server or the network, not on the repository). Dead URLs and missing local
files fail the check.

Run: python .github/scripts/check_links.py
Exit code 1 if a link is dead or a local file is missing.
"""

import concurrent.futures
import re
import socket
import ssl
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOCS = [
    "README.md",
    "README.de.md",
    "CONTRIBUTING.md",
    "SECURITY.md",
    "CODE_OF_CONDUCT.md",
    "CHANGELOG.md",
    "PROJECT-IDEAS.md",
    "PROJECT-IDEAS.de.md",
]
USER_AGENT = "Mozilla/5.0 (compatible; VectoDE-profile-link-check)"
TIMEOUT = 15
BLOCKED_STATUS = {401, 403, 405, 406, 429, 451, 999}
URL_RE = re.compile(r"https?://[^\s\"'()<>\[\]]+")
LOCAL_RE = re.compile(r"""(?:href|src)=["']([^"'#][^"']*)["']|\]\(([^)#\s][^)\s]*)\)""")


def markdown_files():
    files = [ROOT / name for name in DOCS if (ROOT / name).exists()]
    files += sorted((ROOT / "docs").rglob("*.md")) if (ROOT / "docs").exists() else []
    return files


def collect():
    urls, local = set(), {}
    for path in markdown_files():
        text = path.read_text(encoding="utf-8", errors="replace")
        urls.update(u.rstrip(".,;:") for u in URL_RE.findall(text))
        for match in LOCAL_RE.finditer(text):
            target = urllib.parse.unquote((match.group(1) or match.group(2) or "").split("?")[0].split("#")[0])
            if not target or target.startswith(("http://", "https://", "mailto:", "#", "tel:")):
                continue
            local.setdefault(target, set()).add(path.relative_to(ROOT).as_posix())
    return sorted(urls), local


def check_url(url):
    context = ssl.create_default_context()
    for method in ("HEAD", "GET"):
        request = urllib.request.Request(url, method=method, headers={"User-Agent": USER_AGENT})
        try:
            with urllib.request.urlopen(request, timeout=TIMEOUT, context=context) as response:
                return url, response.status, "ok"
        except urllib.error.HTTPError as error:
            if method == "HEAD" and error.code in BLOCKED_STATUS | {400, 500, 501}:
                continue
            if error.code in (404, 410):
                return url, error.code, "dead"
            return url, error.code, "blocked"
        except urllib.error.URLError as error:
            if isinstance(error.reason, socket.gaierror):
                return url, "-", "dead"
            if method == "HEAD":
                continue
            return url, "-", "unreachable"
        except (TimeoutError, ssl.SSLError, ConnectionError, OSError):
            if method == "HEAD":
                continue
            return url, "-", "unreachable"
    return url, "-", "unreachable"


def main():
    urls, local = collect()
    missing = {}
    for target, sources in local.items():
        broken = {s for s in sources if not (ROOT / Path(s).parent / target).exists()}
        if broken:
            missing[target] = broken

    with concurrent.futures.ThreadPoolExecutor(max_workers=16) as pool:
        results = list(pool.map(check_url, urls))
    dead = [r for r in results if r[2] == "dead"]
    blocked = [r for r in results if r[2] == "blocked"]
    unreachable = [r for r in results if r[2] == "unreachable"]
    ok = sum(1 for r in results if r[2] == "ok")

    print(f"External URLs: {len(urls)} checked, {ok} ok, {len(dead)} dead, "
          f"{len(blocked)} blocked by the server, {len(unreachable)} unreachable")
    print(f"Local references: {len(local)} checked, {len(missing)} missing")
    for url, code, _ in dead:
        print(f"  DEAD {code} {url}")
    for target, sources in missing.items():
        print(f"  MISSING {target} (referenced in {', '.join(sorted(sources))})")
    for url, code, _ in blocked:
        print(f"  warning: blocked {code} {url}")
    for url, code, _ in unreachable:
        print(f"  warning: unreachable {code} {url}")
    return 1 if dead or missing else 0


if __name__ == "__main__":
    sys.exit(main())
