"""The plate of B2124, section 1: every closed history with a trace up to 1,500, each with the root of its chance and turned by its size, all added; the odd ones with a plus, and with a minus. From what_cannot_cancel.py.
    python3 plate_two_sides.py > ../figures/what-does-not-cancel.svg"""
import pathlib, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); import what_cannot_cancel as w
ZEROS = (14.1347, 21.0220, 25.0109, 30.4249, 32.9351, 37.5862)                    # of Riemann's zeta, from books; half of each is a hill of the opening
R = np.arange(5, 19.801, .04)
def curves(): E, O = w.count(1500); return w.sides(E, O, R)[:2] + (int(round(E.sum() + O.sum())),)
LIGHT = {"bg": "#ffffff", "text": "#1c1c1e", "muted": "#5b5b60", "line": "#e4e4e7", "s0": "#1f5fbf", "s1": "#c2410c", "s2": "#047857", "s3": "#71717a"}; DARK = {"bg": "#111114", "text": "#f2f2f5", "muted": "#a1a1aa", "line": "#2e2e33", "s0": "#6ea8ff", "s1": "#fb923c", "s2": "#34d399", "s3": "#a1a1aa"}
W, H = 720, 480
def text(x, y, s, size=12, c="text", an="middle", w=400): return '<text x="%.1f" y="%.1f" font-size="%g" fill="var(--%s)" text-anchor="%s" font-weight="%d">%s</text>' % (x, y, size, c, an, w, s)
def line(x, y, u, v, c="line", w=1, more=""): return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--%s)" stroke-width="%g"%s/>' % (x, y, u, v, c, w, more)
def frame(label, title, body, foot): return "\n".join(['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="system-ui, -apple-system, \'Segoe UI\', Roboto, \'Helvetica Neue\', Arial, sans-serif" role="img" aria-label="%s">' % (W, H, label),
    '<style>svg{%s}@media (prefers-color-scheme: dark){svg{%s}}</style>' % tuple(";".join("--%s:%s" % i for i in d.items()) for d in (LIGHT, DARK)), '<rect width="%d" height="%d" fill="var(--bg)"/>' % (W, H), text(W/2, 32, title, 18, w=600), *body, *[text(W/2, H - 8 - 14*(len(foot) - 1 - i), s, 9.5, "muted") for i, s in enumerate(foot)], '</svg>'])
X0, X1 = 58, 690; X = lambda r: X0 + (X1 - X0)*(r - 5)/14.8
def panel(top, y, c, tones, hills):
    """one side: nought is the line; the tones as thin marks behind it, the hills of the opening shaded"""
    zero, up = top + 104, 14.5; Y = lambda v: zero - up*v; o = [line(X0, zero, X1, zero, "muted")]
    for z in hills: o.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="3" fill="var(--s3)" fill-opacity=".18"/>' % (X(z/2) - 13, zero - 52, 26, 52))
    for i, t in enumerate(tones):
        near = i and t - tones[i - 1] < .7; o += [line(X(t), top + 2, X(t), zero, c, 1.2, ' stroke-dasharray="2 3"'), text(X(t) + (14 if near else -6 if i + 1 < len(tones) and tones[i + 1] - t < .7 else 0), top - 4, "%.2f" % t, 11, c, "middle", 600)]
    return o + ['<polyline points="%s" fill="none" stroke="var(--%s)" stroke-width="2" stroke-linejoin="round"/>' % (" ".join("%.1f,%.1f" % (X(r), Y(v)) for r, v in zip(R, y)), c)]
def svg():
    P, M, n = curves(); a, b = 98, 270; o = [text(X0, a - 26, "the odd ones count with a plus", 13, "text", "start", 700), text(X0, b - 26, "the odd ones count with a minus", 13, "text", "start", 700)]
    o += panel(a, P, "s0", w.TONES["plus"], ZEROS) + panel(b, M, "s1", w.TONES["minus"], ()); o += [text(X(5.2), a + 30, "shaded: heard from", 11, "muted", "start"), text(X(5.2), a + 44, "the open end", 11, "muted", "start"), text(X(5.2), b + 44, "here the open end is silent", 11, "muted", "start")]
    for r in range(6, 20, 2): o.append(text(X(r), 427, r, 11, "muted"))
    o.append(text((X0 + X1)/2, 442, "the pitch with which they turn", 12, "text"))
    return frame("Two curves over the pitch from five to twenty. All closed histories are added, each with the root of its chance and turned by its size. If the odd ones count with a plus three sharp peaks stand out, at 13.78, 17.74 and 19.42, and broad hills that come from the open end of the surface. If they count with a minus seven sharp peaks stand out, at 9.53, 12.17, 14.36, 16.14, 16.64, 18.18 and 19.48, and no hills.",
                 "Everything happens. What does not cancel?", o, ("All %s closed histories with a trace up to 1,500, each with the root of its chance, none picked. Dashed: the tones of the surface, from books." % format(n, ","), "Known (Selberg, 1956), counted again. The reading is new and not attacked yet; what a pitch would be is not said. B2124; no data; 0 of 19."))
if __name__ == '__main__': print(svg())
