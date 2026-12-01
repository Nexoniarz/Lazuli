#!/usr/bin/env python3
"""Draws the Lazuli logo files (see BRAND.md).

    python3 assets/make_logo.py          the SVG files
    python3 assets/make_logo.py --png    also the PNG files (needs rsvg-convert)
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# lapis lazuli: deep blues, with flecks of gold (pyrite); light comes from the top left
TABLE = "#A9C1FA"
STAR_L = "#86A8F6"
STAR_R = "#5D86EB"
CROWN_L = "#7097F0"
CROWN_C = "#4F7BE7"
CROWN_R = "#335FD3"
PAV_1 = "#3463D6"
PAV_2 = "#2A55C8"
PAV_3 = "#1E3F9F"
PAV_4 = "#142B76"
GOLD = "#F0C23B"
INK = "#121831"
INK_2 = "#1A2244"
CLOUD = "#EEF2FF"
MUTED = "#8C98C4"
MOTTO = "Low-level programming doesn't have to look low-level."
FONT = "Inter, 'Segoe UI', 'Helvetica Neue', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Fira Code', 'DejaVu Sans Mono', Menlo, Consolas, monospace"


def gem(x=0, y=0, s=1.0):
    """The mark: a brilliant-cut stone seen from the side, on a 64x64 grid."""
    def pts(*p):
        return " ".join(f"{x + a * s:.2f},{y + b * s:.2f}" for a, b in p)
    faces = [
        # crown
        (CROWN_L, ((8, 24), (18, 10), (27, 17), (20, 24))),
        (STAR_L, ((18, 10), (24, 10), (27, 17))),
        (TABLE, ((24, 10), (40, 10), (37, 17), (27, 17))),
        (STAR_R, ((40, 10), (46, 10), (37, 17))),
        (CROWN_C, ((27, 17), (37, 17), (44, 24), (20, 24))),
        (CROWN_R, ((37, 17), (46, 10), (56, 24), (44, 24))),
        # pavilion
        (PAV_1, ((8, 24), (20, 24), (32, 58))),
        (PAV_2, ((20, 24), (32, 24), (32, 58))),
        (PAV_3, ((32, 24), (44, 24), (32, 58))),
        (PAV_4, ((44, 24), (56, 24), (32, 58))),
    ]
    out = [f'<polygon points="{pts(*p)}" fill="{c}"/>' for c, p in faces]
    for cx, cy, r in ((26, 33, 1.7), (35, 41, 1.2), (29, 46, 0.9)):
        out.append(f'<circle cx="{x + cx * s:.2f}" cy="{y + cy * s:.2f}" r="{r * s:.2f}" fill="{GOLD}"/>')
    return "\n  ".join(out)


def svg(w, h, body, bg=None, radius=0, defs=""):
    back = f'<rect width="{w}" height="{h}" rx="{radius}" fill="{bg}"/>\n  ' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">\n'
            f'  {defs}{back}{body}\n</svg>\n')


def logo(text_color):
    return svg(340, 84, gem(0, -1, 1.4) + "\n  " +
               f'<text x="94" y="60" font-family="{FONT}" font-weight="700" font-size="50" '
               f'letter-spacing="-0.5" fill="{text_color}">Lazuli</text>')


def file_icon(paper, fold):
    body = (f'<path d="M6 2h14l6 6v22H6z" fill="{paper}"/>\n  '
            f'<path d="M20 2v6h6" fill="{fold}"/>\n  ' + gem(4, 7, 0.38))
    return svg(32, 32, body)


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("'", "&#8217;")


def code_line(x, y, parts):
    spans = "".join(f'<tspan fill="{c}">{esc(t)}</tspan>' for t, c in parts)
    return f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="21" xml:space="preserve">{spans}</text>'


def banner():
    kw, st, cm, tx, num = "#86A8F6", GOLD, "#6B769F", CLOUD, "#F29E74"
    code = [
        [("fn ", kw), ("main", tx), ("() {", tx)],
        [("    name := ", tx), ('"Lazuli"', st)],
        [("    print(", tx), ('"Hello from"', st), (", name)", tx)],
        [],
        [("    // eight numbers at once (SIMD)", cm)],
        [("    v := f32x8(", tx), ("1.5", num), (") * ", tx), ("2.0", num)],
        [("    print(v.sum())", tx)],
        [("}", tx)],
    ]
    lines = [code_line(722, 262 + 33 * i, parts) for i, parts in enumerate(code) if parts]
    defs = ('<defs><radialGradient id="glow" cx="0.5" cy="0.5" r="0.5">'
            '<stop offset="0" stop-color="#2F5BD8" stop-opacity="0.45"/>'
            '<stop offset="1" stop-color="#2F5BD8" stop-opacity="0"/></radialGradient></defs>\n  ')
    body = "\n  ".join([
        '<circle cx="190" cy="238" r="190" fill="url(#glow)"/>',
        gem(108, 150, 2.6),
        f'<text x="290" y="282" font-family="{FONT}" font-weight="800" font-size="104" letter-spacing="-2" fill="{CLOUD}">Lazuli</text>',
        f'<text x="80" y="392" font-family="{FONT}" font-weight="600" font-size="31" fill="{CLOUD}">Low-level programming doesn&#8217;t</text>',
        f'<text x="80" y="434" font-family="{FONT}" font-weight="600" font-size="31" fill="{CLOUD}">have to look low-level.</text>',
        f'<text x="80" y="498" font-family="{FONT}" font-size="21" fill="{MUTED}">Native code  ·  SIMD and asm  ·  C, C++ and Rust libraries</text>',
        f'<rect x="690" y="190" width="510" height="320" rx="18" fill="{INK_2}" stroke="#2A3566" stroke-width="2"/>',
        '<circle cx="720" cy="218" r="6" fill="#F26D6D"/>',
        '<circle cx="742" cy="218" r="6" fill="#F0C23B"/>',
        '<circle cx="764" cy="218" r="6" fill="#5FD38D"/>',
        f'<text x="1180" y="224" text-anchor="end" font-family="{MONO}" font-size="16" fill="{MUTED}">hello.lzu</text>',
        *lines,
    ])
    return svg(1280, 640, body, bg=INK, defs=defs)


FILES = {
    "logo.svg": logo(INK),
    "logo-dark.svg": logo(CLOUD),
    "logo-mark.svg": svg(64, 64, gem()),
    "icon.svg": svg(64, 64, gem(4.5, 4, 0.86), bg=INK, radius=14),
    "social-preview.svg": banner(),
}

PNGS = [  # (svg, png, width)
    ("icon.svg", "icon.png", 512),
    ("icon.svg", "icon-256.png", 256),
    ("icon.svg", "favicon-64.png", 64),
    ("logo.svg", "logo.png", 1020),
    ("logo-dark.svg", "logo-dark.png", 1020),
    ("social-preview.svg", "social-preview.png", 1280),
]


def main():
    for name, text in FILES.items():
        with open(os.path.join(HERE, name), "w") as f:
            f.write(text)
    old = os.path.join(HERE, "logo-mark-dark.svg")      # the mark is the same on light and dark backgrounds
    if os.path.exists(old):
        os.remove(old)
    editor = os.path.join(HERE, "..", "editors", "vscode", "images")
    with open(os.path.join(editor, "file-light.svg"), "w") as f:
        f.write(file_icon("#FFFFFF", "#C9D3EE"))
    with open(os.path.join(editor, "file-dark.svg"), "w") as f:
        f.write(file_icon("#2B3352", "#46507A"))
    if "--png" in sys.argv:
        for src, dst, width in PNGS:
            subprocess.run(["rsvg-convert", "-w", str(width), os.path.join(HERE, src), "-o", os.path.join(HERE, dst)], check=True)
        subprocess.run(["rsvg-convert", "-w", "128", os.path.join(HERE, "icon.svg"), "-o", os.path.join(editor, "icon.png")], check=True)
    print("wrote the logo files")


if __name__ == "__main__":
    main()
