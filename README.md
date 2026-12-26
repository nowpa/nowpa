# nowpa

**Building small, sharp developer tools — deterministic checks you can
trust, and artifacts worth sharing.**

Five open-source tools, built on two tracks. Everything is MIT-licensed,
runs offline where it counts, and is dogfooded on its own repository.

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

![Dogfood poster: CapOrClean's git history, painted by RepoFresco](assets/dogfood-poster.svg)

*The poster above is real dogfood, not a mockup: [RepoFresco](https://github.com/nowpa/repofresco)
painted [CapOrClean](https://github.com/nowpa/cap-or-clean)'s own local git
history into this SVG — one zero-dependency Python file, no network.*

## Track 1 — Deterministic verification

AI agents (and tired humans) are great at making things *look* done.
These tools check the work itself, with rules you can read, exit codes
you can gate CI on, and zero network calls.

### [CapOrClean](https://github.com/nowpa/cap-or-clean)

[![CI](https://github.com/nowpa/cap-or-clean/actions/workflows/ci.yml/badge.svg)](https://github.com/nowpa/cap-or-clean/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/nowpa/cap-or-clean)](https://github.com/nowpa/cap-or-clean/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](https://github.com/nowpa/cap-or-clean/blob/main/LICENSE)

Checks the checks: catches AI agents (and tired humans) making CI green
by weakening tests instead of fixing code — deleted assertions, skipped
tests, loosened thresholds, swallowed errors. One Python file, zero
dependencies, zero network calls. Its own CI dogfoods it on every change.

### [TriggerKiln](https://github.com/nowpa/triggerkiln)

[![CI](https://github.com/nowpa/triggerkiln/actions/workflows/ci.yml/badge.svg)](https://github.com/nowpa/triggerkiln/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/nowpa/triggerkiln)](https://github.com/nowpa/triggerkiln/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](https://github.com/nowpa/triggerkiln/blob/main/LICENSE)

Forge agent skills that actually trigger: scaffold and lint `SKILL.md`
folders for vague trigger descriptions, dead links, missing scripts, and
placeholders — before your agent silently never loads them. Zero
dependencies, Python 3.9+. Its CI lints its own bundled skill.

### [GridGumshoe](https://github.com/nowpa/gridgumshoe)

[![CI](https://github.com/nowpa/gridgumshoe/actions/workflows/ci.yml/badge.svg)](https://github.com/nowpa/gridgumshoe/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/nowpa/gridgumshoe)](https://github.com/nowpa/gridgumshoe/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](https://github.com/nowpa/gridgumshoe/blob/main/LICENSE)

The same verification idea, pointed at spreadsheets: a detective for
CSV/XLSX/XLSM files that catches totals that don't add up, formula
errors, circular/broken references, magic numbers, and hidden rows
inside SUMs. One Python file, zero dependencies, no network — your
numbers never leave the machine.

## Track 2 — Made to be shared

Verification keeps work honest; these two turn repositories into
artifacts people actually pass around.

### [RepoFresco](https://github.com/nowpa/repofresco)

[![CI](https://github.com/nowpa/repofresco/actions/workflows/ci.yml/badge.svg)](https://github.com/nowpa/repofresco/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/nowpa/repofresco)](https://github.com/nowpa/repofresco/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](https://github.com/nowpa/repofresco/blob/main/LICENSE)

Your repo's history, painted as a poster: one zero-dependency Python
file turns a local git history into a shareable 1200×630 SVG — rhythm,
authors, hotspots, milestones. No network, works on private repos.
(The poster at the top of this page is its work.)

### [GitGauntlet](https://github.com/nowpa/gitgauntlet)

[![CI](https://github.com/nowpa/gitgauntlet/actions/workflows/ci.yml/badge.svg)](https://github.com/nowpa/gitgauntlet/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/nowpa/gitgauntlet)](https://github.com/nowpa/gitgauntlet/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](https://github.com/nowpa/gitgauntlet/blob/main/LICENSE)

Turn any public GitHub repository into a playable dungeon — files are
artifacts, open issues are enemies, commits are your power. One HTML
file, no build step. [Play it in your browser](https://nowpa.github.io/gitgauntlet/).

## Tool matrix

| Tool | Track | Input | Output | Runtime | Network |
| --- | --- | --- | --- | --- | --- |
| [CapOrClean](https://github.com/nowpa/cap-or-clean) | Verification | A git diff / change under review | Verdict + findings, CI-ready exit code | 1 Python file, zero deps | None |
| [TriggerKiln](https://github.com/nowpa/triggerkiln) | Verification | A `SKILL.md` skill folder | Scaffolded skill / lint report, CI-ready exit code | Python 3.9+, zero deps | None |
| [GridGumshoe](https://github.com/nowpa/gridgumshoe) | Verification | CSV / XLSX / XLSM spreadsheet | Findings report (Markdown/JSON), CI-ready exit code | 1 Python file, zero deps | None |
| [RepoFresco](https://github.com/nowpa/repofresco) | Shareable | A local git repository | 1200×630 SVG poster | 1 Python file, zero deps | None |
| [GitGauntlet](https://github.com/nowpa/gitgauntlet) | Shareable | A public GitHub `owner/repo` | Playable dungeon in the browser | 1 HTML file, no build step | GitHub public API |

## How these are built

- **Deterministic first.** Same input, same verdict — no model calls in
  the checking path, so results are reproducible in CI.
- **Small on purpose.** Single-file tools, zero dependencies, no install
  ceremony: clone it, read it, run it.
- **Dogfooded.** CapOrClean gates its own changes, TriggerKiln lints its
  own bundled skill, and RepoFresco painted the poster above from a
  sibling repo's real history.
- **Honest limits.** Each README states what the tool does *not* catch.

All five are MIT-licensed. Issues and pull requests welcome — a failing
example beats a feature request.
