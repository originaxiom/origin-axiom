"""The plate of B2063: on the circle of the phase, where a wave of one hand stands for each turn of the cube (B2053's rule, computed here), and the four phases the moves can have.
    python3 plate_quarter.py > ../figures/the-quarter.svg"""
import math
from fractions import Fraction as Q
sg = lambda t: 0 if t % 1 in (0, Q(1, 2)) else 1 if t % 1 < Q(1, 2) else -1
S = lambda th, b: (sg(th + b) + sg(th - b)) // 2
LIGHT = {"bg": "#ffffff", "text": "#1c1c1e", "muted": "#5b5b60", "line": "#dcdce1", "s1": "#1f5fbf", "s2": "#c2410c"}
DARK = {"bg": "#111114", "text": "#f2f2f5", "muted": "#a1a1aa", "line": "#34343a", "s1": "#6ea8ff", "s2": "#fb923c"}
W, H, CX, CY = 720, 652, 300, 324; RINGS = [("not at all", Q(0), 208), ("by a quarter", Q(1, 8), 172), ("by a third", Q(1, 6), 136), ("by a half", Q(1, 4), 100)]
def P(r, t): a = 2 * math.pi * float(t); return CX + r * math.cos(a), CY - r * math.sin(a)                 # phase 0 to the right, a quarter at the top
def text(x, y, s, size=13, c="text", anchor="start", w=400): return '<text x="%.1f" y="%.1f" font-size="%d" fill="var(--%s)" text-anchor="%s" font-weight="%d">%s</text>' % (x, y, size, c, anchor, w, s)
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="system-ui, -apple-system, \'Segoe UI\', Roboto, \'Helvetica Neue\', Arial, sans-serif" role="img" aria-label="Rings of the phase circle, one for each turn of the cube, with the arcs on which a wave of one hand stands; the moves\' own phase, a quarter, is in the middle of every arc">' % (W, H),
     '<style>svg{%s}@media (prefers-color-scheme: dark){svg{%s}}</style>' % (";".join("--%s:%s" % i for i in LIGHT.items()), ";".join("--%s:%s" % i for i in DARK.items())), '<rect width="%d" height="%d" fill="var(--bg)"/>' % (W, H),
     text(W / 2, 34, "The moves' own phase sits in the middle of every range", 18, anchor="middle", w=600), text(W / 2, 56, "Where a wave of one hand stands, for each turn a history gives the cube", 13, "muted", "middle")]
for name, b, r in RINGS:
    o.append('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="var(--line)" stroke-width="16"/>' % (CX, CY, r)); br = sorted({x % 1 for x in (b, -b, Q(1, 2) + b, Q(1, 2) - b)}); br.append(br[0] + 1)
    for a, z in zip(br, br[1:]):
        h = S((a + z) / 2, b)
        if h:
            (x, y), (X, Y) = P(r, a), P(r, z); o.append('<path d="M%.1f %.1fA%d %d 0 %d 0 %.1f %.1f" fill="none" stroke="var(--%s)" stroke-width="16"/>' % (x, y, r, r, z - a > Q(1, 2), X, Y, "s1" if h > 0 else "s2"))
for t, lab in ((Q(1, 4), "a quarter"), (Q(3, 4), "three quarters")):
    (x, y), (X, Y) = P(80, t), P(226, t); o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--text)" stroke-width="2.5"/>' % (x, y, X, Y)); x, y = P(240, t); o.append(text(x, y + (0 if t == Q(1, 4) else 8), lab, 13, anchor="middle", w=600))
for t, lab, an in ((Q(0), "0", "start"), (Q(1, 2), "a half", "end")):
    (x, y), (X, Y) = P(80, t), P(226, t); o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--muted)" stroke-width="1.5" stroke-dasharray="4 4"/>' % (x, y, X, Y)); x, y = P(232, t); o.append(text(x, y + 4, lab, 13, "muted", an))
lx = 566; o.append(text(lx, 196, "The cube is turned", 12, "muted"))
for k, (name, b, r) in enumerate(RINGS): o.append(text(lx, 218 + 19 * k, ("outer ring: " if k == 0 else "inner ring: " if k == 3 else "") + name, 12))
for k, (c, s) in enumerate((("s1", "one hand"), ("s2", "the other hand"), ("line", "no wave"))): o += ['<rect x="%d" y="%d" width="22" height="12" rx="2" fill="var(--%s)"/>' % (lx, 320 + 22 * k, c), text(lx + 30, 331 + 22 * k, s, 12)]
cap = ["Solid line: the phase if the states carry the moves exactly, so that swapping twice is nothing. There is no other choice in it.", "Dashed: the phase if swapping twice is minus one. It meets no wave on any ring.", "B2063, from B2053's rule; exact; no data; 0 of 19"]
o += [text(W / 2, 604, cap[0], 12, "muted", "middle"), text(W / 2, 621, cap[1], 12, "muted", "middle"), text(W / 2, 641, cap[2], 10, "muted", "middle"), '</svg>']
print("\n".join(o))
