"""Builds the monochrome tech icons under assets/icons/ from tech.py and icons.json.

Every entry in tech.py gets two SVGs, `<slug>-dark.svg` and `<slug>-light.svg`,
on the same 24x24 grid: a real brand logo (Simple Icons path, CC0) where one
exists, otherwise a uniform monogram badge. Deterministic: same input, same
files, and stale icons are removed so the folder matches tech.py exactly.

Run: python .github/scripts/build_icons.py
"""

import json
import re
from pathlib import Path

from tech import CATEGORIES

ROOT = Path(__file__).resolve().parents[2]
ICONS_JSON = ROOT / ".github" / "scripts" / "icons.json"
OUT = ROOT / "assets" / "icons"
COLORS = {"dark": "#EEF3FB", "light": "#0C1424"}
FONT = "'Segoe UI', Helvetica, Arial, sans-serif"


def slug(name):
    """Stable file name for a technology, e.g. 'C++ (basics)' -> 'c-plus-plus-basics'."""
    text = name.replace("++", " plus plus ").replace("#", " sharp ")
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", text.lower())).strip("-")


def monogram(name):
    symbol = re.match(r"[A-Za-z][+#]{1,2}", name)
    if symbol:
        return symbol.group(0).upper()
    words = re.findall(r"[A-Za-z0-9]+", name)
    return ("".join(word[0] for word in words)[:2] or "?").upper()


def svg(body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24">{body}</svg>'


def logo_icon(path, color):
    return svg(f'<path fill="{color}" d="{path}"/>')


def monogram_icon(text, color):
    size = 10.5 if len(text) == 1 else 9
    return svg(
        f'<circle cx="12" cy="12" r="10.25" fill="none" stroke="{color}" stroke-width="1.5"/>'
        f'<text x="12" y="12.5" text-anchor="middle" font-family="{FONT}" font-size="{size}" '
        f'font-weight="600" fill="{color}">{text}</text>'
    )


def main():
    logos = json.loads(ICONS_JSON.read_text(encoding="utf-8"))["icons"]
    OUT.mkdir(parents=True, exist_ok=True)
    written, seen = set(), {}
    for _, _, items in CATEGORIES:
        for name, logo, _ in items:
            key = slug(name)
            assert seen.setdefault(key, name) == name, f"icon slug collision: {key} ({seen[key]} / {name})"
            for theme, color in COLORS.items():
                path = logos.get(logo) if logo else None
                body = logo_icon(path, color) if path else monogram_icon(monogram(name), color)
                file = OUT / f"{key}-{theme}.svg"
                file.write_text(body + "\n", encoding="utf-8")
                written.add(file.name)
    for file in OUT.glob("*.svg"):
        if file.name not in written:
            file.unlink()
    print(f"{len(written)} icon files for {len(written) // len(COLORS)} entries")


if __name__ == "__main__":
    main()
