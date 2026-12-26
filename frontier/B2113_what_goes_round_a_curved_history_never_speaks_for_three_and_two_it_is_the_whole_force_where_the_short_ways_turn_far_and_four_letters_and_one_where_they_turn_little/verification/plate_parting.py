"""The plate of B2113, section 2: which parting of the five letters one way round with a minus speaks for, by its length and its turn, from the closed form in cheapest.py; and the shortest such way of each of the eight
histories, in the colour of what is cheapest when all its ways are added.    python3 plate_parting.py > ../figures/what-a-way-round-speaks-for.svg"""
import pathlib, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); import cheapest as c
KIND = ("the whole", "four and one", "THREE AND TWO"); LMAX = 2.4
def speaks(l, deg):
    """0 the whole, 1 four and one, 2 three and two: the greatest of 24 f - 64 m, 8 f and nought"""
    x = np.radians(deg); f = c.f(l, x); return np.argmax(np.stack([24*f - 64*c.m(l, x), 8*f, 0*f]), 0)
def bands(l, n=7201):
    """the turns from 0 to 180 degrees at which the country changes, and the countries"""
    d = np.linspace(0, 180, n); w = speaks(l, d); k = np.flatnonzero(np.diff(w)); return [0.] + [float(d[i] + d[i + 1])/2 for i in k] + [180.], [int(w[0])] + [int(w[i + 1]) for i in k]
def dots():
    """run -> length and turn of its shortest way with a minus, and what is cheapest with all ways; the same for each of its signs"""
    out = {}
    for r in c.table():
        v = (round(float(r[2]), 3), round(float(r[3])), KIND.index(r[8])); assert out.setdefault(r[0], v) == v, r
    return out
LIGHT = {"bg": "#ffffff", "text": "#1c1c1e", "muted": "#5b5b60", "line": "#e4e4e7", "s0": "#1f5fbf", "s1": "#c2410c", "s2": "#047857"}; DARK = {"bg": "#111114", "text": "#f2f2f5", "muted": "#a1a1aa", "line": "#2e2e33", "s0": "#6ea8ff", "s1": "#fb923c", "s2": "#34d399"}
W, H, TOP, LOW, LEFT, RIGHT = 720, 480, 84, 396, 62, 690
X = lambda l: LEFT + (RIGHT - LEFT)*l/LMAX; Y = lambda d: LOW - (LOW - TOP)*d/180
def text(x, y, s, size=12, c="text", an="middle", w=400): return '<text x="%.1f" y="%.1f" font-size="%d" fill="var(--%s)" text-anchor="%s" font-weight="%d">%s</text>' % (x, y, size, c, an, w, s)
NAMES = {"FLFLFLLL": (-8, 18, "start"), "LLFFLFFF": (12, 1, "start"), "LLFLLFLF": (12, 5, "start"), "FFFFFL": (-11, 7, "end"), "LFLFFFF": (-10, -5, "end"), "LLFLFFFF": (12, 6, "start"), "LFLFLF": (12, 1, "start"), "LFLFLFFF": (12, 0, "start")}
def svg():
    ls = np.linspace(.004, LMAX, 300); B = [bands(l) for l in ls]; step = float(ls[1] - ls[0]); P = {0: [], 1: [], 2: []}
    for l, (e, w) in zip(ls, B):                                          # each country as thin upright strips in one path
        for a, b, k in zip(e, e[1:], w): x0, x1 = X(max(l - step/2, 0)), X(min(l + step/2, LMAX)); P[k].append('M%.2f %.2fH%.2fV%.2fH%.2fZ' % (x0, Y(a), x1, Y(b), x0))
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="system-ui, -apple-system, \'Segoe UI\', Roboto, \'Helvetica Neue\', Arial, sans-serif" role="img" aria-label="A map of ways round by their length and their turn. Short ways that turn little speak for four letters and one, short ways that turn far for the whole force, and only ways longer than 1.7 that turn by nearly half a round for three letters and two. The shortest ways of eight histories lie in the first two countries.">' % (W, H),
         '<style>svg{%s}@media (prefers-color-scheme: dark){svg{%s}}</style>' % (";".join("--%s:%s" % i for i in LIGHT.items()), ";".join("--%s:%s" % i for i in DARK.items())), '<rect width="%d" height="%d" fill="var(--bg)"/>' % (W, H),
         text(W/2, 32, "What one way round speaks for", 18, w=600), text(W/2, 56, "by its length and by how far it turns; the dots are the shortest such ways of eight histories", 12, "muted")]
    o += ['<path d="%s" fill="var(--s%d)" fill-opacity=".17"/>' % (''.join(P[k]), k) for k in P]
    for d in (0, 45, 90, 135, 180): o += ['<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="var(--bg)" stroke-width="1" stroke-opacity=".6"/>' % (LEFT, Y(d), RIGHT, Y(d)), text(LEFT - 8, Y(d) + 4, '%d&#176;' % d, 11, "muted", "end")]
    for l in (0, .5, 1, 1.5, 2): o.append(text(X(l), LOW + 18, '%g' % l, 11, "muted"))
    o += [text(X(1.5), Y(118), "the whole force", 15, w=600), text(X(1.5), Y(32), "four letters and one", 15, w=600), text(X(1.4), Y(168), "four and one", 11, w=600), text(X(2.17), Y(168), "three and two", 13, w=600)]
    for r, (l, d, k) in dots().items(): dx, dy, an = NAMES[r]; o += ['<circle cx="%.1f" cy="%.1f" r="5.5" fill="var(--s%d)" stroke="var(--bg)" stroke-width="1.5"/>' % (X(l), Y(d), k), text(X(l) + dx, Y(d) + dy + 4, ' '.join(r), 10, "text", an)]
    y = LOW + 38; o += [text((LEFT + RIGHT)/2, y, "length of the way", 12, "muted"), text(LEFT, TOP - 10, "how far it turns", 11, "muted", "start")]
    return "\n".join(o + [text(W/2, H - 24, "A dot has the colour of what is cheapest when all ways of its history are added: blue the whole, orange four and one. F F F F F L is the whole by a little", 9, "muted"), text(W/2, H - 8, "One loop, with the list of the argument; ways with a minus on the records. B2113, cheapest.py; compared with no data; 0 of 19", 10, "muted"), '</svg>'])
if __name__ == '__main__': print(svg())
