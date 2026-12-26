#!/usr/bin/env python3
"""Validate links in README.md.

Offline (default, used in CI): every relative link/image target must
exist on disk; every absolute URL must be https and well-formed; every
github.com/nowpa/<repo> link must name a known project repo; badge
image URLs must follow the GitHub Actions / shields.io shapes used
here. Deterministic: no network, same input -> same verdict.

--online: additionally fetch each unique https URL and require a
2xx/3xx response (for local/manual runs; not a CI gate, since third
parties can flake).

Exit codes: 0 = all checks pass, 1 = link problems found,
2 = usage / IO error.
"""

import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"

KNOWN_REPOS = {
    "nowpa",
    "cap-or-clean",
    "triggerkiln",
    "gitgauntlet",
    "repofresco",
    "gridgumshoe",
}

# Markdown links/images: [text](target) and ![alt](target)
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)\)")
# Bare URLs in prose
BARE_RE = re.compile(r"https?://[^\s)\"'<>]+")


def collect(text):
    targets = LINK_RE.findall(text)
    # Bare URLs that are not already link targets (e.g. in code spans
    # or prose) still get validated.
    for url in BARE_RE.findall(text):
        if url not in targets:
            targets.append(url.rstrip(".,;"))
    return targets


def check_offline(targets):
    problems = []
    for target in targets:
        if target.startswith("#"):
            continue
        if target.startswith(("http://", "https://")):
            parsed = urlparse(target)
            if parsed.scheme != "https":
                problems.append(f"not https: {target}")
            if not parsed.netloc or "." not in parsed.netloc:
                problems.append(f"malformed URL: {target}")
            if parsed.netloc == "github.com":
                parts = [p for p in parsed.path.split("/") if p]
                if len(parts) >= 2 and parts[0] == "nowpa":
                    if parts[1] not in KNOWN_REPOS:
                        problems.append(f"unknown nowpa repo: {target}")
                if target.endswith("badge.svg") and "/actions/workflows/" not in target:
                    problems.append(f"unexpected badge URL shape: {target}")
            if parsed.netloc == "img.shields.io" and not (
                parsed.path.startswith("/badge/")
                or parsed.path.startswith("/github/v/release/nowpa/")
            ):
                problems.append(f"unexpected shields.io URL shape: {target}")
        elif target.startswith("mailto:"):
            continue
        else:
            local = (ROOT / target.split("#")[0]).resolve()
            if not str(local).startswith(str(ROOT)):
                problems.append(f"relative link escapes repo: {target}")
            elif not local.exists():
                problems.append(f"missing local target: {target}")
    return problems


def check_online(targets):
    import urllib.error
    import urllib.request

    problems = []
    urls = sorted({t for t in targets if t.startswith("https://")})
    for url in urls:
        req = urllib.request.Request(
            url, headers={"User-Agent": "nowpa-profile-link-check"}
        )
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                status = resp.status
        except urllib.error.HTTPError as exc:
            status = exc.code
        except Exception as exc:  # DNS, TLS, timeout, ...
            problems.append(f"fetch failed: {url} ({exc})")
            continue
        print(f"{status} {url}")
        if not (200 <= status < 400):
            problems.append(f"HTTP {status}: {url}")
    return problems


def main(argv):
    args = argv[1:]
    online = "--online" in args
    unknown = [a for a in args if a != "--online"]
    if unknown:
        print(f"usage: {argv[0]} [--online]", file=sys.stderr)
        return 2
    try:
        text = README.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"cannot read {README}: {exc}", file=sys.stderr)
        return 2
    targets = collect(text)
    if not targets:
        print("no links found in README.md", file=sys.stderr)
        return 1
    problems = check_offline(targets)
    if online:
        problems += check_online(targets)
    if problems:
        for problem in problems:
            print(f"FAIL {problem}")
        print(f"{len(problems)} problem(s) across {len(targets)} link(s)")
        return 1
    mode = "offline+online" if online else "offline"
    print(f"OK {len(targets)} link(s) validated ({mode})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
