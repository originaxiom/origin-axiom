"""The plate of B2104, section 3: every third place taken, ten on thirty, and eleven on thirty; the rings are keep_away.py's own.
    python3 plate_one_more.py > ../figures/one-more-comes-apart.svg"""
import math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import keep_away as k
LIGHT = {"bg": "#ffffff", "text": "#1c1c1e", "muted": "#5b5b60", "line": "#c7c7cc", "s1": "#1f5fbf", "s2": "#c2410c"}; DARK = {"bg": "#111114", "text": "#f2f2f5", "muted": "#a1a1aa", "line": "#48484d", "s1": "#6ea8ff", "s2": "#fb923c"}
W, H, R, CY = 720, 480, 128, 240
def text(x, y, s, size=13, c="text", an="middle", w=400): return '<text x="%.1f" y="%.1f" font-size="%d" fill="var(--%s)" text-anchor="%s" font-weight="%d">%s</text>' % (x, y, size, c, an, w, s)
def near(w):
    """the pairs of taken places that stand nearer than the widest step"""
    P = [i for i, c in enumerate(w) if c == 'b']; g = [((b - a) % len(w), a) for a, b in zip(P, P[1:] + P[:1])]; m = max(d for d, a in g); return [(a, d) for d, a in g if d < m]
def ring(cx, w, head, foot):
    n = len(w); at = lambda i, r: (cx + r*math.sin(2*math.pi*i/n), CY - r*math.cos(2*math.pi*i/n)); o = ['<circle cx="%d" cy="%d" r="%d" fill="none" stroke="var(--line)" stroke-width="1.5"/>' % (cx, CY, R)]; close = near(w); hot = {j % n for a, d in close for j in (a, a + d)}
    for a, d in close:
        (x, y), (u, v), (p, q) = at(a, R + 17), at(a + d, R + 17), at(a + d/2, R + 36)
        o += ['<path d="M%.1f %.1f A%d %d 0 0 1 %.1f %.1f" fill="none" stroke="var(--s2)" stroke-width="3" stroke-linecap="round"/>' % (x, y, R + 17, R + 17, u, v), text(p, q + 5, "&#8531;" if len(close) == 3 else "1/%d" % len(close), 17, "s2", w=600)]
    for i, c in enumerate(w): x, y = at(i, R); o.append('<circle cx="%.1f" cy="%.1f" r="%s" fill="var(--%s)" stroke="var(--%s)" stroke-width="%s"/>' % ((x, y, '8', 's2' if i in hot else 's1', 'bg', '2') if c == 'b' else (x, y, '3.5', 'bg', 'muted', '1.5')))
    return o + [text(cx, CY - 6, head, 16, w=600), text(cx, CY + 16, foot, 13, "muted")]
def svg():
    a, b = k.even(30, 10), k.even(30, 11)
    return "\n".join(['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="system-ui, -apple-system, \'Segoe UI\', Roboto, \'Helvetica Neue\', Arial, sans-serif" role="img" aria-label="Two rings of thirty places. On the left ten are taken, every third. On the right eleven are taken, and there are three places where two stand nearer than the others: the one more has come apart into three equal parts.">' % (W, H),
        '<style>svg{%s}@media (prefers-color-scheme: dark){svg{%s}}</style>' % (";".join("--%s:%s" % i for i in LIGHT.items()), ";".join("--%s:%s" % i for i in DARK.items())), '<rect width="%d" height="%d" fill="var(--bg)"/>' % (W, H),
        text(W/2, 32, "One more is put in, and it is nowhere", 18, w=600), text(W/2, 54, "Thirty places on a ring. Each taken place keeps away from every other", 13, "muted")]
        + ring(180, a, "ten taken", "every third place") + ring(540, b, "eleven taken", "three near pairs")
        + ['<circle cx="98" cy="436" r="7" fill="var(--s1)"/>', text(112, 440, "taken", 12, "muted", "start"), '<circle cx="176" cy="436" r="3.5" fill="var(--bg)" stroke="var(--muted)" stroke-width="1.5"/>', text(188, 440, "free", 12, "muted", "start"), '<circle cx="246" cy="436" r="7" fill="var(--s2)"/>', text(260, 440, "two that stand nearer: each such pair is a third of the new one", 12, "muted", "start"),
           text(W/2, H - 8, "B2104, keep_away.py; known mathematics (Hubbard 1978); compared with no data; 0 of 19", 10, "muted"), '</svg>'])
if __name__ == '__main__': print(svg())
