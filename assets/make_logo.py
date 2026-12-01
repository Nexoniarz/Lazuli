#!/usr/bin/env python3
"""Draws the Lazuli logo files (see BRAND.md).

    python3 assets/make_logo.py          the SVG files
    python3 assets/make_logo.py --png    also the PNG files (needs rsvg-convert)
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# three blues, lit from the top left, a white L, and one gold dot (the gold in real lapis lazuli)
LIGHT = "#6E95EE"
BLUE = "#2A55C8"
DEEP = "#173584"
GOLD = "#F0C23B"
WHITE = "#FFFFFF"
INK = "#121831"
INK_2 = "#1A2244"
CLOUD = "#EEF2FF"
MUTED = "#8C98C4"
MOTTO = "Low-level programming doesn't have to look low-level."
FONT = "Inter, 'Segoe UI', 'Helvetica Neue', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Fira Code', 'DejaVu Sans Mono', Menlo, Consolas, monospace"

_clips = [0]


def mark(x=0, y=0, s=1.0):
    """The mark, on a 64x64 grid: a hexagon with rounded corners in three faces, and a white L."""
    import math
    def P(a, b):
        return x + a * s, y + b * s
    hexa = [(32 + 30 * math.cos(math.radians(a)), 32 + 30 * math.sin(math.radians(a))) for a in range(0, 360, 60)]
    # rounded hexagon: cut each corner and bend through it
    d = []
    for i, v in enumerate(hexa):
        prev, nxt = hexa[i - 1], hexa[(i + 1) % 6]
        a = [v[k] + (prev[k] - v[k]) * 0.2 for k in (0, 1)]
        b = [v[k] + (nxt[k] - v[k]) * 0.2 for k in (0, 1)]
        d.append(("M" if i == 0 else "L") + "%.2f,%.2f Q%.2f,%.2f %.2f,%.2f" % (*P(*a), *P(*v), *P(*b)))
    path = " ".join(d) + " Z"
    _clips[0] += 1
    cid = f"hex{_clips[0]}"
    c = P(32, 32)
    def poly(color, *pts):
        return f'<polygon points="{" ".join("%.2f,%.2f" % P(*q) for q in ((32, 32),) + pts)}" fill="{color}"/>'
    V = hexa      # 0 right, 1 bottom right, 2 bottom left, 3 left, 4 top left, 5 top right
    faces = [
        poly(LIGHT, V[3], V[4], V[5]),
        poly(BLUE, V[5], V[0], V[1]),
        poly(DEEP, V[1], V[2], V[3]),
    ]
    L = " ".join("%.2f,%.2f" % P(*q) for q in ((26, 19), (26, 43), (41, 43)))
    gx, gy = P(41.5, 22)
    return (f'<clipPath id="{cid}"><path d="{path}"/></clipPath>\n  '
            f'<g clip-path="url(#{cid})"><path d="{path}" fill="{BLUE}"/>' + "".join(faces) + "</g>\n  "
            f'<polyline points="{L}" fill="none" stroke="{WHITE}" stroke-width="{9 * s:.2f}" '
            f'stroke-linecap="round" stroke-linejoin="round"/>\n  '
            f'<circle cx="{gx:.2f}" cy="{gy:.2f}" r="{4 * s:.2f}" fill="{GOLD}"/>')


def svg(w, h, body, bg=None, radius=0, defs=""):
    back = f'<rect width="{w}" height="{h}" rx="{radius}" fill="{bg}"/>\n  ' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">\n'
            f'  {defs}{back}{body}\n</svg>\n')


def logo(text_color):
    return svg(330, 84, mark(0, 4, 1.18) + "\n  " +
               f'<text x="88" y="60" font-family="{FONT}" font-weight="700" font-size="50" '
               f'letter-spacing="-0.5" fill="{text_color}">Lazuli</text>')


def file_icon(paper, fold):
    body = (f'<path d="M6 2h14l6 6v22H6z" fill="{paper}"/>\n  '
            f'<path d="M20 2v6h6" fill="{fold}"/>\n  ' + mark(5, 8, 0.36))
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
        '<circle cx="192" cy="222" r="190" fill="url(#glow)"/>',
        mark(110, 140, 2.55),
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
    "logo-mark.svg": svg(64, 64, mark()),
    "icon.svg": svg(64, 64, mark()),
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
