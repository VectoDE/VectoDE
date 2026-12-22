"""Builds the tech icons under assets/icons/ from tech.py and icons.json.

Every entry in tech.py gets two SVGs, `<slug>-dark.svg` and `<slug>-light.svg`,
on the same 24x24 grid. Real brand logos (Simple Icons path data, CC0) are
drawn in their official brand colour. Only when that colour would not be
recognisable on one of the two themes (contrast below 3:1 against the theme
background) is that theme's variant adapted: the logo is drawn in the theme's
foreground colour instead. The adaptation is documented in
docs/tech-stack.md. Entries without a logo get a uniform monogram badge in the
theme foreground colour.

Deterministic: same input, same files, and stale icons are removed so the
folder matches tech.py exactly.

Run: python .github/scripts/build_icons.py
"""

import json
import re
from pathlib import Path

from tech import CATEGORIES

ROOT = Path(__file__).resolve().parents[2]
ICONS_JSON = ROOT / ".github" / "scripts" / "icons.json"
OUT = ROOT / "assets" / "icons"
BACKGROUND = {"dark": "#0C1424", "light": "#F7F9FC"}
FOREGROUND = {"dark": "#EEF3FB", "light": "#0C1424"}
MIN_CONTRAST = 3.0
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


def luminance(color):
    channels = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def contrast(first, second):
    high, low = sorted((luminance(first), luminance(second)), reverse=True)
    return (high + 0.05) / (low + 0.05)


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
    data = json.loads(ICONS_JSON.read_text(encoding="utf-8"))
    logos, colors = data["icons"], data.get("colors", {})
    OUT.mkdir(parents=True, exist_ok=True)
    written, seen = set(), {}
    adapted = {theme: [] for theme in BACKGROUND}
    uncoloured = []
    for _, _, items in CATEGORIES:
        for name, logo, _ in items:
            key = slug(name)
            assert seen.setdefault(key, name) == name, f"icon slug collision: {key} ({seen[key]} / {name})"
            path = logos.get(logo) if logo else None
            brand = colors.get(logo) if logo else None
            if path and not brand:
                uncoloured.append(name)
            for theme in BACKGROUND:
                if not path:
                    body = monogram_icon(monogram(name), FOREGROUND[theme])
                elif brand and contrast(brand, BACKGROUND[theme]) >= MIN_CONTRAST:
                    body = logo_icon(path, brand)
                else:
                    if brand:
                        adapted[theme].append(name)
                    body = logo_icon(path, FOREGROUND[theme])
                file = OUT / f"{key}-{theme}.svg"
                file.write_text(body + "\n", encoding="utf-8")
                written.add(file.name)
    for file in OUT.glob("*.svg"):
        if file.name not in written:
            file.unlink()
    print(f"{len(written)} icon files for {len(written) // len(BACKGROUND)} entries")
    print(f"without brand colour (foreground used): {', '.join(uncoloured) or 'none'}")
    for theme, names in adapted.items():
        print(f"adapted on {theme} (contrast < {MIN_CONTRAST}:1): {', '.join(names) or 'none'}")


if __name__ == "__main__":
    main()
