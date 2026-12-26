"""The plate of B2107, sections 1 and 3: how fast a ring grows against how often it is crossed, from inside_outside_out.txt; and the sizes on their way, from sizes.py with runs of up to 14 letters.
    python3 plate_met.py > ../figures/how-often-one-is-met.svg"""
import math, pathlib, re, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import sizes as z
M, STEPS = 14, 12
def table():
    """ring, twice the logarithm of its growth, how often it is crossed"""
    return [(a, 2*math.log(float(b)), int(c)) for a, b, c in re.findall(r'^(\w+)\s+inside: one round makes the records\s+([\d.]+) times as many ; outside: crossed\s+(\d+) times', (HERE/'inside_outside_out.txt').read_text(encoding='utf-8'), re.M)]
def way(): return z.find(M, np.ones(1 << (M + 1)), STEPS)
LIGHT = {"bg": "#ffffff", "text": "#1c1c1e", "muted": "#5b5b60", "line": "#e4e4e7", "s0": "#a1a1aa", "s1": "#1f5fbf", "s2": "#c2410c"}; DARK = {"bg": "#111114", "text": "#f2f2f5", "muted": "#a1a1aa", "line": "#2e2e33", "s0": "#71717a", "s1": "#6ea8ff", "s2": "#fb923c"}
W, H, TOP, LOW = 720, 480, 110, 400
def text(x, y, s, size=12, c="text", an="middle", w=400): return '<text x="%.1f" y="%.1f" font-size="%d" fill="var(--%s)" text-anchor="%s" font-weight="%d">%s</text>' % (x, y, size, c, an, w, s)
def line(x, y, u, v, c="line", w=1, dash=""): return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--%s)" stroke-width="%s"%s/>' % (x, y, u, v, c, w, ' stroke-dasharray="%s"' % dash if dash else '')
def dot(x, y, c, r=5): return '<circle cx="%.1f" cy="%.1f" r="%s" fill="var(--%s)" stroke="var(--bg)" stroke-width="2"/>' % (x, y, r, c)
PAIR = {'llrr': 's1', 'llllr': 's2'}
def svg(H_=None):
    R, P = table(), way() if H_ is None else H_; k = R[0][2]/R[0][1]
    X = lambda v: 66 + 262*v/5; Y = lambda n: LOW - (LOW - TOP)*n/6000; U = lambda i: 414 + 214*i/STEPS; V = lambda s: LOW - (LOW - TOP)*(s - 1)/4
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="system-ui, -apple-system, \'Segoe UI\', Roboto, \'Helvetica Neue\', Arial, sans-serif" role="img" aria-label="Left: seven histories; how fast each grows by itself against how often the 291 others up to one such size cross it; all seven lie on one straight line through nothing. Right: six sizes that begin at the number of letters and find themselves; two that begin apart, with four letters and with five, come together.">' % (W, H),
         '<style>svg{%s}@media (prefers-color-scheme: dark){svg{%s}}</style>' % (";".join("--%s:%s" % i for i in LIGHT.items()), ";".join("--%s:%s" % i for i in DARK.items())), '<rect width="%d" height="%d" fill="var(--bg)"/>' % (W, H),
         text(W/2, 32, "A size is how often one is met", 18, w=600), text(197, 66, "Two countings, one number", 14, w=600), text(197, 86, "how often others cross it: the 291 up to one such size", 12, "muted"), text(521, 66, "The sizes find themselves", 14, w=600), text(521, 86, "size, step by step, from the number of letters", 12, "muted")]
    for n in range(0, 6001, 2000): o += [line(66, Y(n), 328, Y(n)), text(58, Y(n) + 4, '{:,}'.format(n), 11, "muted", "end")]
    for v in range(6): o.append(text(X(v), LOW + 18, v, 11, "muted"))
    o += [text(197, LOW + 38, "how fast it grows by itself (twice the logarithm)", 12, "muted"), line(X(0), Y(0), X(4.9), Y(4.9*k), "muted", 1.5)]
    same = {}
    for a, s, n in R: same.setdefault(round(s, 3), []).append((a, s, n))
    for g in same.values():
        a, s, n = g[0]; both = len(g) > 1; x, y = X(s), Y(sum(i[2] for i in g)/len(g))
        o += [dot(x - 3, y, PAIR[g[0][0]]), dot(x + 3, y, PAIR[g[1][0]])] if both else [dot(x, y, 's0')]
        o.append(text(x + 12, y + 14, ' and '.join(' '.join(i[0]) for i in g) if both else ' '.join(a), 12, "text" if both else "muted", "start", 600 if both else 400) if not both or x < 215 else text(x - 12, y - 6, ' and '.join(' '.join(i[0]) for i in g), 12, "text", "end", 600))
    for s in range(1, 6): o += [line(414, V(s), 628, V(s)), text(406, V(s) + 4, s, 11, "muted", "end")]
    for i in range(0, STEPS + 1, 4): o.append(text(U(i), LOW + 18, i, 11, "muted"))
    o.append(text(521, LOW + 38, "steps", 12, "muted")); order = sorted(range(len(z.RINGS)), key=lambda j: z.RINGS[j] in PAIR)
    for j in order: c = PAIR.get(z.RINGS[j], 's0'); o.append('<polyline points="%s" fill="none" stroke="var(--%s)" stroke-width="%s" stroke-linejoin="round"/>' % (' '.join('%.1f,%.1f' % (U(i), V(P[i][j])) for i in range(STEPS + 1)), c, 3 if z.RINGS[j] in PAIR else 2))
    for j in order: c = PAIR.get(z.RINGS[j], 's0'); o += [dot(U(0), V(P[0][j]), c, 4), dot(U(STEPS), V(P[STEPS][j]), c, 4)]
    place = {r: V(P[STEPS][j]) + 4 for j, r in enumerate(z.RINGS)}; place['llrr'] -= 6; place['llllr'] += 7
    o += [text(527, V(1.36), "l l r r has four letters and l l l l r five:", 11, "muted"), text(527, V(1.36) + 15, "they end together with runs of any length", 11, "muted")]
    for r, y in place.items(): o.append(text(U(STEPS) + 10, y + (6 if r == 'lllr' else 0), ' '.join(r), 12, "text" if r in PAIR else "muted", "start", 600 if r in PAIR else 400))
    return "\n".join(o + [text(W/2, H - 20, "Put in: what a meeting is, and with it the surface; that a ring is known to the others by its size alone; that the large are rare", 10, "muted"), text(W/2, H - 6, "B2107, inside_outside.py and sizes.py (runs of up to 14 letters); compared with no data; 0 of 19", 10, "muted"), '</svg>'])
if __name__ == '__main__': print(svg())
