"""The plate of B2061: the histories that bring the cube back, seen along the tick's own diagonal. Positions are read from four_paths_out.txt (the classes), nothing is drawn by hand but the labels.
    python3 plate_ring.py > ../figures/the-ring-of-three.svg"""
import ast, math, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent; T = (HERE / "four_paths_out.txt").read_text(encoding="utf-8")
corners = ast.literal_eval(re.search(r"the tick 3 times : (\[.*\])", T).group(1)); faces = ast.literal_eval(re.search(r"L four times     : (\[.*\])", T).group(1)); assert len(corners) == 8 and len(faces) == 6
LIGHT = {"bg": "#ffffff", "text": "#1c1c1e", "muted": "#5b5b60", "line": "#c9c9cf", "s1": "#1f5fbf", "s2": "#c2410c", "s3": "#047857"}
DARK = {"bg": "#111114", "text": "#f2f2f5", "muted": "#a1a1aa", "line": "#3f3f46", "s1": "#6ea8ff", "s2": "#fb923c", "s3": "#34d399"}
W, H, CX, CY, K = 720, 600, 360, 292, 100
u = (-1 / math.sqrt(2), 1 / math.sqrt(2), 0); v = (-1 / math.sqrt(6), -1 / math.sqrt(6), 2 / math.sqrt(6))          # the plane across the diagonal (1, 1, 1)
def P(d): return CX + K * sum(a * b for a, b in zip(d, u)), CY - K * sum(a * b for a, b in zip(d, v))
def line(a, b, c, w=1.5, extra=""): (x, y), (X, Y) = P(a), P(b); return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--%s)" stroke-width="%s" %s/>' % (x, y, X, Y, c, w, extra)
def text(x, y, s, size=13, c="text", anchor="middle", w=400): return '<text x="%.1f" y="%.1f" font-size="%d" fill="var(--%s)" text-anchor="%s" font-weight="%d">%s</text>' % (x, y, size, c, anchor, w, s)
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="system-ui, -apple-system, \'Segoe UI\', Roboto, \'Helvetica Neue\', Arial, sans-serif" role="img" aria-label="The cube of histories seen along the tick\'s diagonal, with three axes turned into one another by one tick">' % (W, H),
     '<style>svg{%s}@media (prefers-color-scheme: dark){svg{%s}}</style>' % (";".join("--%s:%s" % i for i in LIGHT.items()), ";".join("--%s:%s" % i for i in DARK.items())),
     '<defs>%s</defs>' % "".join('<marker id="m%s" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="var(--%s)"/></marker>' % (c, c) for c in ("s1", "s2", "s3", "muted")),
     '<rect width="%d" height="%d" fill="var(--bg)"/>' % (W, H), text(W / 2, 34, "Three ways, and one tick turns each into the next", 18, w=600), text(W / 2, 56, "The histories that bring the cube back, seen along the diagonal the tick turns about", 13, "muted")]
for a in corners:
    for b in corners:
        if a < b and sum(x != y for x, y in zip(a, b)) == 1: o.append(line(a, b, "line"))
axes = [((1, 0, 0), "s1", "a"), ((0, 1, 0), "s2", "b"), ((0, 0, 1), "s3", "c")]
for e, c, n in axes: o.append(line((0, 0, 0), tuple(1.6 * x for x in e), c, 4, 'marker-end="url(#m%s)" stroke-linecap="round"' % c))
odd = {"a": (-1, 1, 1), "b": (1, -1, 1), "c": (1, 1, -1)}
for e, c, n in axes:
    d = odd[n]; assert d in corners; x, y = P(d); o.append('<circle cx="%.1f" cy="%.1f" r="9" fill="var(--%s)" stroke="var(--bg)" stroke-width="2"/>' % (x, y, c)); m = tuple(-t for t in d); X, Y = P(m); o.append('<circle cx="%.1f" cy="%.1f" r="5" fill="var(--bg)" stroke="var(--muted)" stroke-width="2"/>' % (X, Y))
    L = math.hypot(x - CX, y - CY); o.append(text(x + 24 * (x - CX) / L, y + 24 * (y - CY) / L + 5, n, 16, c, w=600))
o.append('<circle cx="%d" cy="%d" r="11" fill="var(--text)" stroke="var(--bg)" stroke-width="3"/>' % (CX, CY))
R = 212
for (e, c, n), (e2, c2, n2) in zip(axes, axes[1:] + axes[:1]):                                       # one tick: the arcs from each odd one to the next
    x, y = P(odd[n]); X, Y = P(odd[n2]); a0 = math.atan2(y - CY, x - CX); a1 = math.atan2(Y - CY, X - CX); da = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi; s = 0.2 * (1 if da > 0 else -1); b0, b1 = a0 + s, a0 + da - s
    o.append('<path d="M%.1f %.1fA%d %d 0 0 %d %.1f %.1f" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="5 4" marker-end="url(#mmuted)"/>' % (CX + R * math.cos(b0), CY + R * math.sin(b0), R, R, da > 0, CX + R * math.cos(b1), CY + R * math.sin(b1)))
y0 = 528
cap = ["The dot in the middle is the tick done three times, seen end on. a, b and c are the same three ticks,", "begun from the cube's other positions. Each arrow is a way to lay one phase so that a whole generation", "stands on all four; its colour is that of the odd one out. There are no others but their mirror images."]
o += [text(W / 2, y0 + 17 * k, s, 12, "muted") for k, s in enumerate(cap)] + [text(W / 2, y0 + 62, "Dashed: one tick.  B2061, four_paths.py and count_three.py; exact; no data; 0 of 19", 10, "muted"), '</svg>']
print("\n".join(o))
