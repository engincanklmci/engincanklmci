#!/usr/bin/env python3
"""Render the static Upstate Interactive badge chips used by the profile README.

No network, no dependencies, no third-party badge endpoint: every chip is a small
SVG committed into assets/badges/ so the README only ever points at
raw.githubusercontent.com files inside this repository.

Corner radius is deliberately 0. The studio mark is octagonal and angular; rounded
chips would fight the brand.
"""
from __future__ import annotations
import os

BG = "#151514"
PANEL = "#1e1a16"
CREAM = "#e5e1d8"
AMBER = "#e8b04b"
RED = "#dd4a4a"
GREEN = "#7fb069"
BLUE = "#4a6b8a"

# label, value, accent
CHIPS = [
    ("license", "MIT", AMBER),
    ("dependencies", "0", GREEN),
    ("build-step", "none", GREEN),
    ("network", "offline-first", BLUE),
    ("languages", "EN / TR", RED),
    ("location", "Istanbul, TR", AMBER),
    ("releases", "shipped", GREEN),
    ("ci", "every push", BLUE),
]

# name, accent, tiny glyph kind
TECH = [
    ("Godot", RED, "cube"),
    ("Unity", CREAM, "cube"),
    ("HTML5 Canvas", AMBER, "canvas"),
    ("WebAudio", GREEN, "wave"),
    ("JavaScript", AMBER, "brace"),
    ("TypeScript", BLUE, "brace"),
    ("React", BLUE, "orbit"),
    ("Node.js", GREEN, "hex"),
    ("Python", AMBER, "hex"),
    ("Supabase", GREEN, "bolt"),
    ("Vercel", CREAM, "tri"),
    ("Blender", AMBER, "cube"),
    ("GitHub Actions", CREAM, "gear"),
    ("Capacitor", BLUE, "hex"),
]

HEIGHT = 34
FONT = 12.5
# Menlo/Consolas advance width at 12.5px is ~7.5px; the estimate keeps the
# border tight without clipping the text in any of the common monospace stacks.
ADVANCE = 7.5
PAD = 10


def esc(text: str) -> str:
    return (text.replace("&", "&amp;").replace("<", "&lt;")
                .replace(">", "&gt;").replace('"', "&quot;"))


def chip(label: str, value: str, accent: str) -> str:
    lw = round(len(label) * ADVANCE)
    vw = round(len(value) * ADVANCE)
    x_label = 11
    seam = x_label + lw + 9
    dot = seam + 9
    x_value = seam + 17
    width = x_value + vw + 11
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{HEIGHT}" viewBox="0 0 {width} {HEIGHT}" role="img" aria-label="{esc(label)}: {esc(value)}">
<title>{esc(label)}: {esc(value)}</title>
<rect width="{width}" height="{HEIGHT}" fill="{BG}"/>
<rect x="0" y="0" width="{width}" height="{HEIGHT}" fill="none" stroke="{CREAM}" stroke-opacity=".2"/>
<rect x="0" y="0" width="3" height="{HEIGHT}" fill="{accent}"/>
<rect x="{seam}" y="0" width="1" height="{HEIGHT}" fill="{CREAM}" fill-opacity=".18"/>
<g font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="{FONT}">
<text x="{x_label}" y="{HEIGHT / 2 + 4.5}" fill="{CREAM}" fill-opacity=".62">{esc(label)}</text>
<circle cx="{dot}" cy="{HEIGHT / 2}" r="3.2" fill="{accent}"/>
<text x="{x_value}" y="{HEIGHT / 2 + 4.5}" fill="{accent}">{esc(value)}</text>
</g>
</svg>
"""


GLYPHS = {
    "cube": '<path d="M6 2 10 4v6L6 12 2 10V4z M6 2v4m4-2-4 2-4-2m4 6V6" fill="none" stroke="{a}" stroke-width="1.2"/>',
    "canvas": '<path d="M2 3h8v6H2z M4 7l2-2 2 2" fill="none" stroke="{a}" stroke-width="1.2"/>',
    "wave": '<path d="M2 6h1l1-3 1.5 6L8 4l1 2h1" fill="none" stroke="{a}" stroke-width="1.2"/>',
    "brace": '<path d="M4 2 2 6l2 4M8 2l2 4-2 4" fill="none" stroke="{a}" stroke-width="1.2"/>',
    "orbit": '<g fill="none" stroke="{a}" stroke-width="1.1"><ellipse cx="6" cy="6" rx="5.2" ry="2.1"/><ellipse cx="6" cy="6" rx="5.2" ry="2.1" transform="rotate(60 6 6)"/><ellipse cx="6" cy="6" rx="5.2" ry="2.1" transform="rotate(120 6 6)"/></g><circle cx="6" cy="6" r="1.2" fill="{a}"/>',
    "hex": '<path d="M6 1.5 10.2 4v5L6 11.5 1.8 9V4z" fill="none" stroke="{a}" stroke-width="1.2"/>',
    "bolt": '<path d="M7 1.5 3.5 7H6l-1 4.5L9.5 6H7z" fill="{a}"/>',
    "tri": '<path d="M6 2 10.5 10h-9z" fill="none" stroke="{a}" stroke-width="1.2"/>',
    "gear": '<g fill="none" stroke="{a}" stroke-width="1.2"><circle cx="6" cy="6" r="2.4"/><path d="M6 1.4v1.8M6 8.8v1.8M1.4 6h1.8M8.8 6h1.8M2.8 2.8l1.3 1.3M7.9 7.9l1.3 1.3M9.2 2.8 7.9 4.1M4.1 7.9l-1.3 1.3"/></g>',
}


def tech_tile(name: str, accent: str, kind: str) -> str:
    tw = round(len(name) * 7.9)
    width = 34 + tw + 13
    height = 30
    glyph = GLYPHS[kind].format(a=accent)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{esc(name)}">
<title>{esc(name)}</title>
<rect width="{width}" height="{height}" fill="{PANEL}"/>
<rect x=".5" y=".5" width="{width - 1}" height="{height - 1}" fill="none" stroke="{CREAM}" stroke-opacity=".16"/>
<g transform="translate(12 9) scale(1)">{glyph}</g>
<text x="34" y="{height / 2 + 4.5}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="13" fill="{CREAM}" fill-opacity=".88">{esc(name)}</text>
</svg>
"""


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.join(here, os.pardir, "assets")
    for sub in ("badges", "tech"):
        os.makedirs(os.path.join(root, sub), exist_ok=True)
    made = 0
    for label, value, accent in CHIPS:
        slug = f"{label}-{value}".lower().replace(" ", "").replace("/", "-")
        slug = "".join(c if c.isalnum() or c in "-_" else "-" for c in slug)
        with open(os.path.join(root, "badges", f"{slug}.svg"), "w", encoding="utf-8") as fh:
            fh.write(chip(label, value, accent))
        made += 1
    for name, accent, kind in TECH:
        slug = name.lower().replace(".", "").replace(" ", "-")
        with open(os.path.join(root, "tech", f"{slug}.svg"), "w", encoding="utf-8") as fh:
            fh.write(tech_tile(name, accent, kind))
        made += 1
    print(f"badges: wrote {made} svg files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
