"""The plate of B2121, sections 2 to 4: half the trace of "undo the one, then do the other", for a turn between the two and for a length; the twenty-four turns from how_two_stand_out.txt.
    python3 plate_half_trace.py > ../figures/one-number-asked-of-two.svg"""
import math, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent; OUT = (HERE/'how_two_stand_out.txt').read_text(encoding='utf-8')
def turns():
    """the chance to be still a pair -> how many of the twenty-four turns have it, from the kept run"""
    return {float(a): int(b) for a, b in re.findall(r"([\d.]+): (\d+)", re.search(r"how many turns have it: \{([^}]*)\}", OUT).group(1))}
def l_r(): return float(re.search(r"for l r ([\d.]+)", OUT).group(1))
share = lambda deg: math.cos(math.radians(deg)/2); size = lambda L: math.cosh(L/2)
LIGHT = {"bg": "#ffffff", "text": "#1c1c1e", "muted": "#5b5b60", "line": "#e4e4e7", "s0": "#1f5fbf", "s1": "#c2410c", "s2": "#047857", "s3": "#71717a"}; DARK = {"bg": "#111114", "text": "#f2f2f5", "muted": "#a1a1aa", "line": "#2e2e33", "s0": "#6ea8ff", "s1": "#fb923c", "s2": "#34d399", "s3": "#a1a1aa"}
W, H = 720, 480
def text(x, y, s, size=12, c="text", an="middle", w=400): return '<text x="%.1f" y="%.1f" font-size="%g" fill="var(--%s)" text-anchor="%s" font-weight="%d">%s</text>' % (x, y, size, c, an, w, s)
def line(x, y, u, v, c="line", w=1, more=""): return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--%s)" stroke-width="%g"%s/>' % (x, y, u, v, c, w, more)
def frame(label, title, body, foot): return "\n".join(['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="system-ui, -apple-system, \'Segoe UI\', Roboto, \'Helvetica Neue\', Arial, sans-serif" role="img" aria-label="%s">' % (W, H, label),
    '<style>svg{%s}@media (prefers-color-scheme: dark){svg{%s}}</style>' % tuple(";".join("--%s:%s" % i for i in d.items()) for d in (LIGHT, DARK)), '<rect width="%d" height="%d" fill="var(--bg)"/>' % (W, H), text(W/2, 32, title, 18, w=600), *body, *[text(W/2, H - 8 - 14*(len(foot) - 1 - i), s, 9.5, "muted") for i, s in enumerate(foot)], '</svg>'])
TOP, LOW, X0, XM, X1 = 96, 384, 70, 420, 684; LMAX = 3.0; YHI, YLO = 2.45, -1.12
XA = lambda d: XM - (XM - X0)*d/360; XL = lambda L: XM + (X1 - XM)*L/LMAX; Y = lambda v: TOP + (LOW - TOP)*(YHI - v)/(YHI - YLO)
def svg():
    o = ['<rect x="%d" y="%.1f" width="%d" height="%.1f" fill="var(--s0)" fill-opacity=".10"/>' % (X0, Y(1), X1 - X0, Y(-1) - Y(1)), line(X0, Y(0), X1, Y(0), "muted"), line(XM, TOP - 6, XM, LOW, "muted", 1, ' stroke-dasharray="3 4"')]
    for v in (-1, 0, 1, 2): o.append(text(X0 - 10, Y(v) + 4, v, 11, "muted", "end"))
    o += [text((X0 + XM)/2, 66, "a turn between them", 14, w=600), text((XM + X1)/2, 66, "a length between them", 14, w=600), text((X0 + XM)/2, 84, "at the common point", 12, "muted"), text((XM + X1)/2, 84, "on the two records", 12, "muted")]
    P = [(XA(d), Y(share(d))) for d in range(360, -1, -4)]; Q = [(XL(L/50), Y(size(L/50))) for L in range(0, int(LMAX*50) + 1, 3)]
    for p, c in ((P, "s0"), (Q, "s1")): o.append('<polyline points="%s" fill="none" stroke="var(--%s)" stroke-width="2.5"/>' % (' '.join('%.1f,%.1f' % q for q in p), c))
    T = turns(); W4 = {0: ("no turn", 1.0), 90: ("a quarter", .5), 120: ("a third", .25), 180: ("a half", 0.0)}; F = {1.0: "1", .5: "1/2", .25: "1/4", 0.0: "0"}
    for d, (w, ch) in W4.items():
        assert abs(share(d)**2 - ch) < 1e-12 and ch in T; x, y = XA(d), Y(share(d)); o.append('<circle cx="%.1f" cy="%.1f" r="5" fill="var(--s0)" stroke="var(--bg)" stroke-width="1.5"/>' % (x, y))
        dx, dy, an = {0: (-10, -26, "end"), 90: (-9, -22, "end"), 120: (0, 0, "end"), 180: (-9, -22, "end")}[d]; o += [text(x + dx, y + dy, "%s: chance %s" % (w, F[ch]), 12, "text", an, 600), text(x + dx, y + dy + 14, "%d of the 24 turns" % T[ch], 10.5, "muted", an)] if d != 120 else [text(x + 4, y + 20, "%s: chance %s" % (w, F[ch]), 12, "text", "start", 600), text(x + 4, y + 34, "%d of the 24 turns" % T[ch], 10.5, "muted", "start")]
    for d in (240, 270): o.append('<circle cx="%.1f" cy="%.1f" r="4.5" fill="var(--bg)" stroke="var(--s0)" stroke-width="1.8"/>' % (XA(d), Y(share(d))))
    o += [text(XA(312), Y(-.36), "below nought:", 12, "text", "middle", 600), text(XA(312), Y(-.36) + 14, "the other hand", 11, "muted")]
    v = l_r(); L = 2*math.acosh(v); o += ['<circle cx="%.1f" cy="%.1f" r="5" fill="var(--s1)" stroke="var(--bg)" stroke-width="1.5"/>' % (XL(L), Y(v)), text(XL(L) - 10, Y(v) - 6, "the ring l r: %g" % v, 12, "text", "end", 600)]
    o += [text(XL(1.6), Y(.42), "up to one,", 12, "text", "start", 600), text(XL(1.6), Y(.42) + 15, "its square is a chance", 11, "muted", "start"), text(XM + 12, Y(2.18), "above one it is a size", 12, "text", "start", 600)]
    for d in (360, 270, 180, 90): o.append(text(XA(d), LOW + 18, "%d&#176;" % d, 11, "muted"))
    for L in (0, 1, 2, 3): o.append(text(XL(L), LOW + 18, L, 11, "muted"))
    return frame("One curve in two halves. Left, for a turn between two, half the trace falls from one at no turn through nought at a half turn to minus one; its square is the chance that they are still found a pair, its sign the hand. Right, for a length between them, it rises from one, and is the size of a ring; for l r it is three halves.",
                 "One number: undo the one, then do the other", o, ("Half the trace of a two-by-two matrix. The hand is read off in this way for odd runs, with matter as the undisturbed state", "Textbook in all its parts; what is new is the use", "B2121, how_two_stand.py; compared with no data; 0 of 19"))
if __name__ == '__main__': print(svg())
