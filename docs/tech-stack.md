# Tech stack and icons

`README.md` and `README.de.md` show the tech stack from `tech.py`, and every
icon comes from the generated collection in `assets/icons/`. This page
describes the sources, the rules and how the files are (re)built.

## Sources

- **GitHub language statistics**: `gh api repos/<owner>/<repo>/languages` for
  every repository of VectoDE, UplyTech, PlayGS-Netzwerk, ServerwerkNET,
  Mitfits-Gaming and bryx-dev (checked 2026-12-22). bryx-dev has no
  repositories reachable with the owner's access.
- **Brain notes** (read-only): `20-wissen/uplytech-projektkatalog.md`,
  `20-wissen/uplytech-entwicklungsumgebung.md` and
  `20-wissen/projekte-produkte.md`.
- **The repositories themselves** and the earlier `tech.py`.

## Selection rules

- Only technologies that are actually used in code or confirmed by the owner.
- Each entry is `(name, logo, evidence)`:
  - `logo` is a Simple Icons slug (or empty when there is no logo).
  - `evidence` names the public repository where the use is visible,
    `private` when only private repositories use it, and is empty when there
    is no public code to point to.
- One entry per technology. A technology may appear in several categories
  when it genuinely belongs there (for example TypeScript as a language and
  in the build tools), but the prose does not repeat it.
- Languages that were never used do not belong in the stack; project ideas
  live in `PROJECT-IDEAS.md`.

## Icons

- The collection is entirely in this repository: `assets/icons/`, generated
  by `build_icons.py` - no hotlinks to skillicons.dev or shields.io.
- Base is the CC0 path data of Simple Icons, vendored in
  `.github/scripts/icons.json` together with the official brand colours
  (`colors`). There is no network access at build time.
- Icons are drawn in their official brand colour. Only where that colour has
  less than 3:1 contrast against a theme background (`#0C1424` dark,
  `#F7F9FC` light) is that theme's variant adapted: the logo is drawn in the
  theme foreground colour (`#EEF3FB` dark, `#0C1424` light) instead - for
  example GitHub's black logo on the dark theme. `build_icons.py` prints the
  complete adapted lists; on 2026-12-22 that was 104 entries on the dark
  theme and 95 on the light theme.
- Where no logo exists, a uniform monogram badge is drawn in the theme
  foreground colour.
- Uniform grid: 24x24 viewBox, same size for every icon.
- Naming convention: `assets/icons/<slug>-dark.svg` and
  `<slug>-light.svg`, where the slug is the kebab-case technology name
  (`C++ (basics)` becomes `c-plus-plus-basics`, see `slug()` in
  `build_icons.py`).

## Rebuilding and checking

```bash
python .github/scripts/build_icons.py     # assets/icons/ from tech.py + icons.json
python .github/scripts/check_tech.py      # completeness, orphans and logo mapping (offline)
python .github/scripts/build_readme.py    # README.md and README.de.md
```

The output is deterministic: the same sources produce byte-identical icons
and READMEs, and the CI checks (`checks.yml`) enforce it.
