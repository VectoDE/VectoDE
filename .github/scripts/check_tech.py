"""Checks the tech icon set against tech.py and icons.json.

Every entry needs `<slug>-dark.svg` and `<slug>-light.svg` under
assets/icons/, every referenced brand logo must exist in icons.json, and
assets/icons/ must not contain orphaned files. Everything is checked
locally, no network access.

Run: python .github/scripts/check_tech.py
Exit code 1 if anything is wrong.
"""

import json
import sys
from pathlib import Path

from build_icons import OUT, slug
from glyphs import GLYPHS
from tech import CATEGORIES

ICONS_JSON = Path(__file__).with_name("icons.json")


def main():
    data = json.loads(ICONS_JSON.read_text(encoding="utf-8"))
    logos, embeds = data["icons"], data.get("embeds", {})
    problems, expected, entries = [], set(), 0
    for _, _, items in CATEGORIES:
        for name, icon, _ in items:
            entries += 1
            key = slug(name)
            expected |= {f"{key}-dark.svg", f"{key}-light.svg"}
            if icon.startswith("glyph:"):
                if icon.split(":", 1)[1] not in GLYPHS:
                    problems.append(f"{name}: glyph '{icon}' is not defined in glyphs.py")
            elif icon.startswith(("devicon:", "logos:")):
                if icon not in embeds:
                    problems.append(f"{name}: embedded logo '{icon}' is missing in icons.json")
            elif icon:
                if icon not in logos:
                    problems.append(f"{name}: logo '{icon}' is missing in icons.json")
            else:
                problems.append(f"{name}: no icon source")
    present = {path.name for path in OUT.glob("*.svg")}
    problems += [f"missing icon: {name}" for name in sorted(expected - present)]
    problems += [f"orphaned icon: {name}" for name in sorted(present - expected)]
    print(f"tech entries: {entries}, icon files expected: {len(expected)}, found: {len(present)}, problems: {len(problems)}")
    for problem in problems:
        print(f"  {problem}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
