"""The plate of B2064: the tick closed along the turn done twice is the space of a cubic crystal; its two kinds of special points, and how many constant waves of one hand four such spaces hold (euler_number.py).
    python3 plate_crystal.py > ../figures/the-closed-tick.svg"""
import math
LIGHT = {"bg": "#ffffff", "text": "#1c1c1e", "muted": "#5b5b60", "line": "#c9c9d0", "s1": "#1f5fbf", "s2": "#c2410c", "soft": "#eef0f4"}
DARK = {"bg": "#111114", "text": "#f2f2f5", "muted": "#a1a1aa", "line": "#44444c", "s1": "#6ea8ff", "s2": "#fb923c", "soft": "#1c1c21"}
W, H = 1040, 620
def text(x, y, s, size=13, c="text", anchor="start", w=400): return '<text x="%.1f" y="%.1f" font-size="%d" fill="var(--%s)" text-anchor="%s" font-weight="%d">%s</text>' % (x, y, size, c, anchor, w, s)
def pr(x, y, z, ox=128, oy=424, k=112):                              # a plain oblique view, z up
    return ox + k * (x - 0.02) + k * 0.46 * y, oy - k * z - k * 0.27 * y
def line(p, q, c="line", w=1.5, dash=""): (a, b), (d, e) = pr(*p), pr(*q); return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--%s)" stroke-width="%s"%s/>' % (a, b, d, e, c, w, ' stroke-dasharray="%s"' % dash if dash else "")
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="system-ui, -apple-system, \'Segoe UI\', Roboto, \'Helvetica Neue\', Arial, sans-serif" role="img" aria-label="Left, a cube of points of two kinds that alternate, with one axis through them; right, a table of four closed spaces with their special points and waves">' % (W, H),
     '<style>svg{%s}@media (prefers-color-scheme: dark){svg{%s}}</style>' % (";".join("--%s:%s" % i for i in LIGHT.items()), ";".join("--%s:%s" % i for i in DARK.items())), '<rect width="%d" height="%d" fill="var(--bg)"/>' % (W, H),
     text(W / 2, 36, "The simplest history, closed, is the space of a crystal", 19, anchor="middle", w=600), text(W / 2, 59, "Two kinds of special points, standing like the two kinds of atoms in rock salt", 13, "muted", "middle")]
G = (0, 1, 2); edges = []
for a in G:
    for b in G:
        edges += [((0, a, b), (2, a, b)), ((a, 0, b), (a, 2, b)), ((a, b, 0), (a, b, 2))]
o += [line(p, q, "line", 2.2 if sum(1 for u, v in zip(p, q) if u == v and u in (0, 2)) == 2 else 1) for p, q in edges]
o.append(line((-0.22, -0.22, -0.22), (2.24, 2.24, 2.24), "text", 2.4, "7 5"))
for p in sorted(((x, y, z) for x in G for y in G for z in G), key=lambda p: (-p[1], p[2], p[0])):
    a, b = pr(*p); k = sum(p) % 2; r = 11 - 1.4 * p[1]; o.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="var(--%s)" stroke="var(--bg)" stroke-width="2"/>' % (a, b, r, "s2" if k else "s1"))
x, y = pr(2.24, 2.24, 2.24); o += [text(x + 6, y + 2, "an axis:", 12, w=600), text(x + 6, y + 18, "a third of a turn", 12), text(x + 6, y + 34, "and turned over", 12)]
x, y = pr(1, 0, 0); o.append(text(x + 20, y + 34, "one cell, repeated without end", 12, "muted", "middle"))
lx, ly = 72, 506
o += ['<circle cx="%d" cy="%d" r="9" fill="var(--s1)"/><circle cx="%d" cy="%d" r="9" fill="var(--s2)"/>' % (lx, ly, lx, ly + 24), text(lx + 18, ly + 4, "special points: there, space and its mirror image are one.", 12), text(lx + 18, ly + 28, "The tick has two kinds. Each carries half a hand.", 12)]
tx, ty = 690, 128; o += [text(tx, ty, "Waves that are the same everywhere", 14, w=600), text(tx, ty + 34, "closed space", 12, "muted"), text(tx + 216, ty + 34, "kinds of", 12, "muted", "middle"), text(tx + 216, ty + 48, "special points", 12, "muted", "middle"), text(tx + 302, ty + 34, "waves of", 12, "muted", "middle"), text(tx + 302, ty + 48, "one hand", 12, "muted", "middle")]
for i, (n1, n2, p, w) in enumerate((("three ticks, all four", "parities at once", 8, 4), ("three ticks, two", "parities at once", 4, 2), ("three ticks", "", 2, 1), ("the tick", "", 2, 1))):
    yy = ty + 84 + 62 * i; o.append('<rect x="%d" y="%d" width="346" height="50" rx="6" fill="var(--soft)"/>' % (tx - 12, yy - 24)); o.append(text(tx, yy + (0 if n2 else 6), n1, 13, w=600 if n1 == "the tick" else 400)); n2 and o.append(text(tx, yy + 16, n2, 13))
    o += [text(tx + 216, yy + 7, str(p), 17, anchor="middle"), text(tx + 302, yy + 7, str(w), 17, anchor="middle", w=600)]
o += [text(tx - 12, ty + 344, "Always half the number of special points.", 13, w=600), text(tx - 12, ty + 364, "One history of two records has one end,", 12, "muted"), text(tx - 12, ty + 380, "closed it has two such points, and so one.", 12, "muted")]
o += [text(W / 2, 584, "The turn done six times is nothing: with that alone, the tick's own moves are the motions of the cubic crystal group P a -3, exactly.", 12, "muted", "middle"), text(W / 2, 604, "B2064; exact; no data. 0 of 19.", 10, "muted", "middle"), '</svg>']
print("\n".join(o))
