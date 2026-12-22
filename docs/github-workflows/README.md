# GitHub workflows

This folder documents the CI setup of this repository. The workflow list
mirrors `gh api repos/VectoDE/VectoDE/actions/workflows`.

## Active workflows

### `stats.yml` - Update profile stats

Runs daily (04:17 UTC), on push to `main` when `.github/scripts/**` or the
workflow itself changes, and manually. Regenerates the card, hero and stats
SVGs in `assets/` with the Python scripts (font tooling pinned), regenerates
the READMEs (the open-source contributions are fetched from the GitHub API
and cached in `.github/scripts/oss-sentry.json`), and opens or updates the
pull request on the long-lived `automation/profile-stats` branch as
`github-actions[bot]`. It never pushes to `main`: the branch is protected.

Pull requests created with `GITHUB_TOKEN` do not start workflows on their own,
so the job also dispatches CodeQL and Checks for the branch and enables
auto-merge. If a dispatch fails, the pull request can still be merged by the
owner (admin bypass on pull requests).

### `checks.yml` - Checks

Runs on push to `main`, on pull requests against `main` and manually. Two
jobs:

- **Tech check**: verifies the generated icon set in `assets/icons/` against
  `tech.py` and `icons.json` with `check_tech.py` (offline: completeness,
  orphaned files, logo mapping).
- **Link check**: verifies every external URL and local reference in the
  Markdown documentation with `check_links.py`. Dead links fail, servers that
  block bots are warnings.

### `codeql.yml` - CodeQL

Runs on push to `main`, on pull requests against `main`, weekly (Wednesday
12:45 UTC) and manually (used by `stats.yml`). Analyzes the workflow files
(`actions`) and the Python scripts (`python`) with the `security-extended`
query suite and uploads the results to code scanning.

### `branch-cleanup.yml` - Branch Cleanup

Runs when a pull request closes, weekly (Monday 05:43 UTC) and manually.
Deletes a branch only with proof that it was merged: a merged pull request
from that branch in this repo whose head SHA still equals the branch tip.
It never deletes `main`, the default branch, protected branches, branches
with an open pull request, or unmerged branches. The manual run defaults to
`dry_run: true`.

### `closed-issue-checkbox-guard.yml` - Closed issue checkbox guard

Runs when an issue is closed or edited, daily and manually. Rule: a closed
issue must not contain unchecked task-list items. If it does, the guard
reopens it and comments with the remaining items. Pull requests and
checkboxes inside fenced code blocks are ignored.

## Branch ruleset `main`

`main` is protected: no deletion, no force-push, linear history, pull
requests required, and the checks `Tech check`, `Link check`,
`Analyze (actions)` and `Analyze (python)` must pass. The owner role may
bypass the rules for pull requests only (needed for automated stats pull
requests), never for direct pushes.

## Discussions and wiki

- Discussions are enabled with the default categories (Announcements,
  General, Ideas, Polls, Q&A, Show and tell).
- The wiki is enabled. GitHub creates the wiki repository only after the
  first page was created in the web UI; the prepared pages are in
  [`docs/wiki`](../wiki).

## Security settings

- Secret scanning and push protection are enabled (free for public
  repositories).
- Validity checks and non-provider patterns are not enabled: they need the
  paid GitHub Secret Protection plan.

## Dependabot

`.github/dependabot.yml` updates GitHub Actions weekly (grouped into one
pull request). That is the only ecosystem here: there is no npm, pip or
Docker manifest in this repository.

## GitHub Pages

No Pages site is configured (`gh api repos/VectoDE/VectoDE/pages` returns
404) and none is planned for now. The profile is rendered by GitHub from
`README.md`/`README.de.md`, and the documentation lives in the repository.
Revisit when standalone documentation content exists.
