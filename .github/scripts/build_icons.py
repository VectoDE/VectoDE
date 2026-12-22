"""Builds the tech icons under assets/icons/ from tech.py and icons.json.

Every entry in tech.py gets two SVGs, `<slug>-dark.svg` and `<slug>-light.svg`,
on the same 24x24 grid. The icon source is the second field of each entry:

- a Simple Icons slug: the official logo path from icons.json, drawn in the
  official brand colour (colors in icons.json). Only when that colour has less
  than 3:1 contrast against a theme background is that theme's variant drawn
  in the theme foreground colour instead (documented in docs/tech-stack.md).
- `devicon:<name>` or `logos:<name>`: an official logo SVG embedded from the
  vendored collections (icons.json "embeds"), keeping its own colours.
- `glyph:<name>`: an own glyph from glyphs.py for entries without an official
  logo, drawn in the theme foreground colour.

Deterministic: same input, same files, and stale icons are removed so the
folder matches tech.py exactly.

Run: python .github/scripts/build_icons.py
"""

import json
import re
from pathlib import Path

from glyphs import GLYPHS
from tech import CATEGORIES

ROOT = Path(__file__).resolve().parents[2]
ICONS_JSON = ROOT / ".github" / "scripts" / "icons.json"
OUT = ROOT / "assets" / "icons"
BACKGROUND = {"dark": "#0C1424", "light": "#F7F9FC"}
FOREGROUND = {"dark": "#EEF3FB", "light": "#0C1424"}
MIN_CONTRAST = 3.0


def slug(name):
    """Stable file name for a technology, e.g. 'C++ (basics)' -> 'c-plus-plus-basics'."""
    text = name.replace("++", " plus plus ").replace("#", " sharp ")
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", text.lower())).strip("-")


def luminance(color):
    channels = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def contrast(first, second):
    high, low = sorted((luminance(first), luminance(second)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def svg(body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'viewBox="0 0 24 24" width="24" height="24">{body}</svg>')


def logo_icon(path, color):
    return svg(f'<path fill="{color}" d="{path}"/>')


def embed_icon(embed, color):
    view = embed["viewBox"].split()
    width, height = float(view[2]), float(view[3])
    scale = 22 / max(width, height)
    x, y = (24 - width * scale) / 2, (24 - height * scale) / 2
    content = embed["content"].replace("currentColor", color)
    return svg(f'<g transform="translate({x:.2f} {y:.2f}) scale({scale:.4f})">{content}</g>')


def glyph_icon(key, color):
    body = GLYPHS[key].replace("{c}", color)
    return svg(f'<g fill="none" stroke="{color}" stroke-width="1.6" stroke-linecap="round" '
               f'stroke-linejoin="round">{body}</g>')


def main():
    data = json.loads(ICONS_JSON.read_text(encoding="utf-8"))
    logos, colors, embeds = data["icons"], data.get("colors", {}), data.get("embeds", {})
    OUT.mkdir(parents=True, exist_ok=True)
    written, seen = set(), {}
    adapted = {theme: [] for theme in BACKGROUND}
    for _, _, items in CATEGORIES:
        for name, icon, _ in items:
            key = slug(name)
            assert seen.setdefault(key, name) == name, f"icon slug collision: {key} ({seen[key]} / {name})"
            for theme in BACKGROUND:
                if icon.startswith("glyph:"):
                    body = glyph_icon(icon.split(":", 1)[1], FOREGROUND[theme])
                elif icon.startswith(("devicon:", "logos:")):
                    body = embed_icon(embeds[icon], FOREGROUND[theme])
                elif icon:
                    brand = colors.get(icon)
                    if brand and contrast(brand, BACKGROUND[theme]) >= MIN_CONTRAST:
                        body = logo_icon(logos[icon], brand)
                    else:
                        if brand:
                            adapted[theme].append(name)
                        body = logo_icon(logos[icon], FOREGROUND[theme])
                else:
                    raise ValueError(f"{name} has no icon source")
                file = OUT / f"{key}-{theme}.svg"
                file.write_text(body + "\n", encoding="utf-8")
                written.add(file.name)
    for file in OUT.glob("*.svg"):
        if file.name not in written:
            file.unlink()
    print(f"{len(written)} icon files for {len(written) // len(BACKGROUND)} entries")
    for theme, names in adapted.items():
        print(f"adapted on {theme} (contrast < {MIN_CONTRAST}:1): {len(names)} entries")


if __name__ == "__main__":
    main()
