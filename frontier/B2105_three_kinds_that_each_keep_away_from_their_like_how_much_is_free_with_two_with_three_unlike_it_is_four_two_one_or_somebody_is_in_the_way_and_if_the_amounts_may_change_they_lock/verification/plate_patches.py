"""The plate of B2105, section 4: three kinds, a pull for each, and the amounts that stand; the rule 1/d^2.  The costs are they_lock.py's; a patch is the set of pulls for which one set of amounts costs least, a polygon, cut out here with straight cuts and no grid.
    python3 plate_patches.py > ../figures/where-sizes-lock.svg"""
import itertools, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import they_lock as t
RULE, HALF = '1/d^2', 2.7
def cut(poly, a, b, c):
    """what is left of a polygon where a x + b y <= c"""
    out = []
    for (x, y), (u, v) in zip(poly, poly[1:] + poly[:1]):
        p, q = a*x + b*y - c, a*u + b*v - c
        if p <= 0: out.append((x, y))
        if p*q < 0: s = p/(p - q); out.append((x + s*(u - x), y + s*(v - y)))
    return out
def area(p): return abs(sum(x*v - u*y for (x, y), (u, v) in zip(p, p[1:] + p[:1])))/2 if len(p) > 2 else 0.0
def patches(rule=RULE, half=HALF):
    """{amounts in the order first, second, third: its polygon in the square of pulls}, the axes as in they_lock.patches"""
    e = t.table(t.RULES[rule]); E = {q: e[p] for p in e for q in itertools.permutations(p)}; out = {}
    ax = lambda q: (float(q[0] - q[1])/2**.5, float(q[0] + q[1] - 2*q[2])/6**.5)
    for q in E:
        poly = [(-half, -half), (half, -half), (half, half), (-half, half)]
        for r in E:
            if r != q and poly: poly = cut(poly, ax(r)[0] - ax(q)[0], ax(r)[1] - ax(q)[1], E[r] - E[q])
        if area(poly) > 1e-9: out[q] = poly
    return out
def shares(P):
    s = {}
    for q, p in P.items():
        if min(q) > 0: k = tuple(sorted(q, reverse=True)); s[k] = s.get(k, 0) + area(p)
    w = sum(s.values()); return {t.name(k): v/w for k, v in sorted(s.items(), key=lambda i: -i[1])}
LIGHT = {"bg": "#ffffff", "text": "#1c1c1e", "muted": "#5b5b60", "line": "#e4e4e7", "s1": "#1f5fbf", "s2": "#c2410c", "s3": "#047857", "s4": "#7c3aed"}; DARK = {"bg": "#111114", "text": "#f2f2f5", "muted": "#a1a1aa", "line": "#2e2e33", "s1": "#6ea8ff", "s2": "#fb923c", "s3": "#34d399", "s4": "#c4b5fd"}
COLOUR = {'2:1:1': 's1', '3:2:1': 's2', '4:2:1': 's3', '1:1:1': 's4'}
W, H, X0, Y0, SIDE = 720, 480, 30, 76, 360
LEFT, LOW, WIDE = -2.3, -2.72, 4.6                    # the window that is drawn; the shares are counted on the whole square
def text(x, y, s, size=13, c="text", an="middle", w=400): return '<text x="%.1f" y="%.1f" font-size="%d" fill="var(--%s)" text-anchor="%s" font-weight="%d">%s</text>' % (x, y, size, c, an, w, s)
def svg():
    P = patches(); S = shares(P); X = lambda x: X0 + SIDE*(x - LEFT)/WIDE; Y = lambda y: Y0 + SIDE - SIDE*(y - LOW)/WIDE; labels = []
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="system-ui, -apple-system, \'Segoe UI\', Roboto, \'Helvetica Neue\', Arial, sans-serif" role="img" aria-label="A map of pulls on three kinds that each keep away from their like. For whole patches of pulls the amounts do not change: 2 to 1 to 1 holds %.0f percent of the map, 3 to 2 to 1 %.0f, 4 to 2 to 1 %.0f and 1 to 1 to 1 %.0f.">' % (W, H, *(100*S[k] for k in COLOUR)),
         '<style>svg{%s}@media (prefers-color-scheme: dark){svg{%s}}</style>' % (";".join("--%s:%s" % i for i in LIGHT.items()), ";".join("--%s:%s" % i for i in DARK.items())), '<rect width="%d" height="%d" fill="var(--bg)"/>' % (W, H),
         text(24, 32, "Where a size locks", 18, an="start", w=600), text(24, 54, "Three kinds, each pulled for with its own strength. Inside a patch the pulls change and the amounts do not", 13, "muted", "start")]
    for q, p in sorted(P.items(), key=lambda i: (min(i[0]) > 0, i[0])):
        for a, b, c in ((-1, 0, -LEFT), (1, 0, LEFT + WIDE), (0, -1, -LOW), (0, 1, LOW + WIDE)): p = cut(p, a, b, c) if p else p
        if area(p) < 1e-4: continue
        n = t.name(tuple(sorted(q, reverse=True))); three = min(q) > 0; c = COLOUR.get(n) if three else None
        o.append('<polygon points="%s" fill="var(--%s)" fill-opacity="%s" stroke="var(--bg)" stroke-width="1"/>' % (' '.join('%.1f,%.1f' % (X(x), Y(y)) for x, y in p), c or ('muted' if three else 'line'), '0.9' if c else ('0.45' if three else '0.55')))
        if c and area(p) > .28: labels.append(text(sum(X(x) for x, y in p)/len(p), sum(Y(y) for x, y in p)/len(p) + 4, t.name(q), 11, "bg", w=600))
    o += labels; L = X0 + SIDE + 36; o.append(text(L, 96, "amounts", 12, "muted", "start")); o.append(text(W - 24, 96, "part of the pulls", 12, "muted", "end"))
    say = {'2:1:1': "wanted unequally, and yet two are equal", '3:2:1': "", '4:2:1': "nobody in anybody's way", '1:1:1': "no pull, or the same for all"}
    y = 122
    for k in sorted(COLOUR, key=lambda k: -S[k]):
        o += ['<rect x="%d" y="%.1f" width="14" height="14" rx="3" fill="var(--%s)" fill-opacity="0.9"/>' % (L, y - 12, COLOUR[k]), text(L + 24, y, k.replace(':', ' : '), 14, an="start", w=600), text(W - 24, y, '%.0f %%' % (100*S[k]), 14, an="end")]
        if say[k]: o.append(text(L + 24, y + 17, say[k], 12, "muted", "start"))
        y += 46 if say[k] else 30
    rest = 1 - sum(S[k] for k in COLOUR); o += ['<rect x="%d" y="%.1f" width="14" height="14" rx="3" fill="var(--muted)" fill-opacity="0.45"/>' % (L, y - 12), text(L + 24, y, "all others", 14, an="start"), text(W - 24, y, '%.0f %%' % (100*rest), 14, an="end")]; y += 30
    o += ['<rect x="%d" y="%.1f" width="14" height="14" rx="3" fill="var(--line)" stroke="var(--muted)" stroke-width="0.5"/>' % (L, y - 12), text(L + 24, y, "one kind or two are gone", 14, an="start")]
    o += [text(X0 + SIDE/2, Y0 + SIDE + 18, "pull for the first against the second", 12, "muted"), '<g transform="translate(%d %d) rotate(-90)">%s</g>' % (16, Y0 + SIDE/2, text(0, 0, "pull for these two against the third", 12, "muted")),
          text(W/2, H - 6, "B2105, they_lock.py; the rule 1/d^2, rings of up to twelve places; parts are of all pulls with three kinds left; compared with no data; 0 of 19", 10, "muted"), '</svg>']
    return "\n".join(o)
if __name__ == '__main__': print(svg())
