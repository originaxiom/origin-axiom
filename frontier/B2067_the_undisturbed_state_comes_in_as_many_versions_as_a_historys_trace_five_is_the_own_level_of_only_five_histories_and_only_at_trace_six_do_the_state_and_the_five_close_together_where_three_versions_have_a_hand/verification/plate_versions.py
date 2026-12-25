"""The plate of B2067: how many versions of the undisturbed state a closed history keeps with a hand, against its trace.   python3 plate_versions.py > ../figures/versions-by-trace.svg"""
from versions import table
LIGHT = {"bg": "#ffffff", "text": "#1c1c1e", "muted": "#5b5b60", "line": "#e4e4e7", "dash": "#8e8e93", "s1": "#1f5fbf", "s2": "#c2410c"}
DARK = {"bg": "#111114", "text": "#f2f2f5", "muted": "#a1a1aa", "line": "#2a2a2f", "dash": "#71717a", "s1": "#6ea8ff", "s2": "#fb923c"}
W, H, x0, x1, y0, y1, TM = 720, 540, 62, 640, 420, 96, 18; X = lambda t: x0 + (x1 - x0)*t/TM; Y = lambda n: y0 + (y1 - y0)*n/TM
text = lambda x, y, s, size=13, c="text", an="start", w=400: '<text x="%.1f" y="%.1f" font-size="%d" fill="var(--%s)" text-anchor="%s" font-weight="%d">%s</text>' % (x, y, size, c, an, w, s)
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="system-ui, -apple-system, \'Segoe UI\', Roboto, \'Helvetica Neue\', Arial, sans-serif" role="img" aria-label="Versions of the undisturbed state with a hand against the trace of the history; the five histories with five for their level are marked, and three versions stand only at trace six among them">' % (W, H),
     '<style>svg{%s}@media (prefers-color-scheme: dark){svg{%s}}</style>' % (";".join("--%s:%s" % i for i in LIGHT.items()), ";".join("--%s:%s" % i for i in DARK.items())), '<rect width="%d" height="%d" fill="var(--bg)"/>' % (W, H),
     text(W/2, 34, "With five for its level a history keeps at most three such states", 18, an="middle", w=600), text(W/2, 56, "Versions of the undisturbed state that have a hand, for each closed history with an odd number of swaps", 13, "muted", "middle")]
for n in (0, 3, 6, 9, 12, 15, 18): o += ['<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="var(--line)" stroke-width="%s"/>' % (x0, Y(n), x1, Y(n), 1 if n else 1.5), text(x0 - 10, Y(n) + 4, str(n), 12, "muted", "end"), text(X(n), y0 + 20, str(n), 12, "muted", "middle")]
o.append(text((x0 + x1)/2, y0 + 42, "trace of the history", 13, "muted", "middle"))
for k, s in ((1, "all"), (2, "a half"), (4, "a quarter")): o += ['<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--dash)" stroke-width="1.5" stroke-dasharray="5 5"/>' % (X(0), Y(0), X(TM), Y(TM/k)), text(X(TM) + 8, Y(TM/k) + 4, s, 12, "muted")]
pts = {}
for r in table(8): (r['t'] <= TM) and pts.setdefault((r['t'], r['hand']), []).append(r)
for (t, n), rs in sorted(pts.items()): five = rs[0]['level'] == 5; o.append('<circle cx="%.1f" cy="%.1f" r="%d" fill="var(--%s)" stroke="var(--bg)" stroke-width="2"/>' % (X(t), Y(n), 8 if five else 5, "s2" if five else "s1"))
def lab(t, n, dx, dy, s, an="start"): return text(X(t) + dx, Y(n) + dy, s, 12, "text", an, 600)
o += [lab(1, 1, -2, -14, "the tick", "middle"), lab(4, 1, 13, 5, "three ticks"), lab(6, 3, 13, 5, "trace six: three")]
for k, (c, s) in enumerate((("s2", "five is the history's own level: five histories, at traces 1, 4 and 6, and no more"), ("s1", "any other level"))): o += ['<circle cx="%d" cy="%d" r="%d" fill="var(--%s)"/>' % (x0 + 14, 112 + 21*k, 8 if c == "s2" else 5, c), text(x0 + 30, 116 + 21*k, s, 12)]
o += [text(W/2, 496, "Dashed: every version kept, half of them, a quarter of them. Which of the three holds is told by the history.", 12, "muted", "middle"), text(W/2, 520, "B2067, versions.py; exact; histories up to eight adds; compared with no data; 0 of 19", 10, "muted", "middle"), '</svg>']
print("\n".join(o))
