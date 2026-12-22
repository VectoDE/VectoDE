# GitHub workflows

This folder documents the CI setup of this repository. The workflow list
mirrors `gh api repos/VectoDE/VectoDE/actions/workflows`.

## Active workflows

### `stats.yml` - Update profile stats

Runs daily (04:17 UTC), on push to `main` when `.github/scripts/**` or the
workflow itself changes, and manually. Regenerates the card, hero and stats
SVGs in `assets/` with the Python scripts and commits the result directly to
`main` as `github-actions[bot]`. Because of that direct commit, the `main`
ruleset only protects against deletion and force-pushes (plus linear
history); it does not require pull requests yet (see issue #12).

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

### `codeql.yml` - CodeQL

Runs on push to `main`, on pull requests against `main` and weekly
(Wednesday 12:45 UTC). Analyzes the workflow files (`actions`) and the
Python scripts (`python`) with the `security-extended` query suite and
uploads the results to code scanning.

## Dependabot

`.github/dependabot.yml` updates GitHub Actions weekly (grouped into one
pull request). That is the only ecosystem here: there is no npm, pip or
Docker manifest in this repository.

## GitHub Pages

No Pages site is configured (`gh api repos/VectoDE/VectoDE/pages` returns
404) and none is planned for now. The profile is rendered by GitHub from
`README.md`/`README.de.md`, and the documentation lives in the repository.
Revisit when standalone documentation content exists.
