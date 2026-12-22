# How to contribute

Corrections and improvements to the profile are welcome: broken links, typos,
outdated project descriptions and the generator scripts under
`.github/scripts/`. The full text is in
[CONTRIBUTING.md](https://github.com/VectoDE/VectoDE/blob/main/CONTRIBUTING.md).

## Rules

- Only link repositories and sites that really exist and are public.
- No invented numbers, follower counts or statistics. Stats come from the
  GitHub API workflow in this repository.
- UplyTech is a community on its way to becoming a company. It is not a
  registered company and must not be described as one.
- Do not add personal data (addresses, phone numbers, private e-mail addresses)
  beyond what is already published in the profile.
- Keep English and German content in sync in the same pull request.

## Workflow

1. Open an issue with a task list, one box per step.
2. Edit only the sources: `.github/scripts/content.py`, `tech.py` or the
   generator scripts. `README.md`, `README.de.md` and `assets/` are generated.
3. Regenerate the READMEs and check the result:
   ```bash
   python .github/scripts/build_readme.py
   python .github/scripts/check_tech.py
   python .github/scripts/check_links.py
   ```
   Assets (only when their sources changed):
   ```bash
   uv run --with fonttools==4.69.1 --with brotli==1.2.1 python .github/scripts/build_assets.py
   ```
4. Open a pull request. CI must be green: Tech check, Link check and CodeQL.
