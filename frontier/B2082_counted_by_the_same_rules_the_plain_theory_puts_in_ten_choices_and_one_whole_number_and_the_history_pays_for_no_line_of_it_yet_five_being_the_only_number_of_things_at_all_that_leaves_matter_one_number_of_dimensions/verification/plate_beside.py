"""The plate of B2082: choices across, whole numbers up, for the closed histories from the first count on, for the plain theory, and for the Standard Model as it stands.
    python3 plate_beside.py > ../figures/beside-what.svg"""
OURS = [(17, 3), (16, 2), (14, 2), (15, 2), (15, 1), (16, 1)]              # the board's course (docs/TOTAL_INPUTS_SCOREBOARD.md), until this page
PLAIN = (10, 1)                                                                     # main under seal, agy-002, sm3
OTHERS = [((8, 3), "with five and four put in (agy-002)", "b"), ((7, 3), "SU(5) by its least set (sm3)", "a"), ((11, 4), "sm3", "l"), ((12.5, 3), "agy-002", "r"), ((12, 9), "sm3", "r"), ((10.5, 8), "agy-002", "l")]
LIGHT = {"bg": "#ffffff", "text": "#1c1c1e", "muted": "#5b5b60", "line": "#e4e4e7", "s1": "#1f5fbf", "s2": "#c2410c"}; DARK = {"bg": "#111114", "text": "#f2f2f5", "muted": "#a1a1aa", "line": "#2e2e33", "s1": "#6ea8ff", "s2": "#fb923c"}
W, H, x0, x1, y0, y1 = 720, 500, 70, 690, 420, 86; X = lambda v: x0 + (x1 - x0)*(v - 5)/13.5; Y = lambda v: y0 - (y0 - y1)*v/9.6
text = lambda x, y, s, size=13, c="text", an="middle", w=400: '<text x="%.1f" y="%.1f" font-size="%d" fill="var(--%s)" text-anchor="%s" font-weight="%d">%s</text>' % (x, y, size, c, an, w, s)
dot = lambda p, c, r=5: '<circle cx="%.1f" cy="%.1f" r="%g" fill="var(--%s)" stroke="var(--bg)" stroke-width="2"/>' % (X(p[0]), Y(p[1]), r, c)
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="system-ui, -apple-system, \'Segoe UI\', Roboto, \'Helvetica Neue\', Arial, sans-serif" role="img" aria-label="What each road puts in by hand. The closed histories went from 17 choices and 3 whole numbers to 16 and 1. The plain theory needs 10 and 1.">' % (W, H),
     '<style>svg{%s}@media (prefers-color-scheme: dark){svg{%s}}</style>' % (";".join("--%s:%s" % i for i in LIGHT.items()), ";".join("--%s:%s" % i for i in DARK.items())), '<rect width="%d" height="%d" fill="var(--bg)"/>' % (W, H),
     text(W/2, 32, "The textbook puts in less than we do", 18, w=600), text(W/2, 54, "What each road puts in by hand, for the same end, counted by the same rules", 13, "muted")]
for v in range(6, 19, 2): o += ['<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="var(--line)"/>' % (X(v), y1, X(v), y0), text(X(v), y0 + 18, str(v), 12, "muted")]
for v in range(0, 10, 3): o += ['<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="var(--line)"/>' % (x0, Y(v), x1, Y(v)), text(x0 - 10, Y(v) + 4, str(v), 12, "muted", "end")]
o += [text((x0 + x1)/2, y0 + 38, "plain choices", 12, "muted"), '<text x="%d" y="%.1f" font-size="12" fill="var(--muted)" text-anchor="middle" transform="rotate(-90 %d %.1f)">whole numbers</text>' % (x0 - 36, (y0 + y1)/2, x0 - 36, (y0 + y1)/2)]
o.append('<polyline points="%s" fill="none" stroke="var(--s1)" stroke-width="2" stroke-linejoin="round" stroke-opacity=".55"/>' % ' '.join('%.1f,%.1f' % (X(a), Y(b)) for a, b in OURS))
o += [dot(p, "s1", 4) for p in OURS[:-1]] + [dot(OURS[-1], "s1", 8), dot(PLAIN, "s2", 8)]
o += [text(X(17) + 9, Y(3) - 9, "first count", 12, "text", "start"), text(X(16), Y(1) + 24, "the closed histories: 16 and 1", 13, "text", w=600), text(X(10), Y(1) + 24, "the plain theory: 10 and 1", 13, "text", w=600)]
for p, s, side in OTHERS:
    x, y = X(p[0]), Y(p[1]); o += ['<circle cx="%.1f" cy="%.1f" r="4.5" fill="var(--bg)" stroke="var(--muted)" stroke-width="2"/>' % (x, y)]
    o.append({"b": text(x - 6, y + 20, s, 11, "muted", "middle"), "a": text(x, y - 11, s, 11, "muted", "middle"), "l": text(x - 10, y + 4, s, 11, "muted", "end"), "r": text(x + 10, y + 4, s, 11, "muted", "start")}[side])
o += [text(X(12), Y(4) - 18, "the Standard Model, its sums used", 12), text(X(11.25), Y(9) - 16, "the Standard Model, its table put in", 12)]
o += [text(W/2, H - 8, "B2082; three counts, none seeing another's; where two differ both are shown; compared with no data; 0 of 19", 10, "muted"), '</svg>']; print("\n".join(o))
