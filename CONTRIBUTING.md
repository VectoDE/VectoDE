# Contributing

This repository is Tim Hauke's (VectoDE) GitHub profile. It is not a product
codebase, so contributions are limited to corrections and improvements to the
profile itself: broken links, typos, outdated project descriptions and the
generator scripts under `.github/scripts/`.

## How the profile is built

One source of truth: text lives in `.github/scripts/content.py` (English and
German, always both), the tech stack in `.github/scripts/tech.py`, and the SVG
assets are drawn by `.github/scripts/build_assets.py`. `README.md`,
`README.de.md` and everything in `assets/` are generated - never edit them by
hand.

- Regenerate the READMEs: `python .github/scripts/build_readme.py`
- Regenerate the tech icons: `python .github/scripts/build_icons.py`
- Regenerate the assets (pinned versions, same as `stats.yml`):
  `uv run --with fonttools==4.69.1 --with brotli==1.2.1 python .github/scripts/build_assets.py`
- Check before opening a pull request:
  `python .github/scripts/check_tech.py` (tech icons: completeness and logo
  mapping) and `python .github/scripts/check_links.py` (external links and
  local references in the documentation). Sources and rules for the stack are
  in `docs/tech-stack.md`.
- The open-source contributions in the README come from
  `.github/scripts/oss.py`: it fetches your pull requests and releases of
  `getsentry/sentry-dart` from the GitHub API and caches the result in
  `oss-sentry.json`. The stats workflow refreshes it daily; without `GH_TOKEN`
  the script falls back to the cache.

The output is reproducible: the READMEs are pure text generation, and the
assets are byte-identical between runs because the font subset uses a fixed
timestamp and the font tooling is pinned. The daily `stats.yml` workflow
regenerates the stats SVGs from the GitHub API and pushes the result directly
to `main` with a deploy key (a ruleset bypass actor for this automation only).

## Rules

- Only link repositories and sites that really exist and are public.
- No invented numbers, follower counts or statistics. Stats come from the
  GitHub API workflow in this repository.
- UplyTech is a community on its way to becoming a company. It is not a
  registered company and must not be described as one.
- Do not add personal data (addresses, phone numbers, private e-mail
  addresses) beyond what is already published in the profile.
- Keep English and German content in sync in the same pull request.

## Pull requests

Open an issue first for anything beyond a typo, describe the change and how
you verified it (generator run, link check), and keep the diff focused.

## Issues

Issues are enabled and tracked in the [VectoDE project](https://github.com/users/VectoDE/projects/25).
Work items carry a task list, and an issue is only closed when all boxes
are checked: a workflow (`closed-issue-checkbox-guard.yml`) reopens closed
issues that still contain unchecked tasks.
