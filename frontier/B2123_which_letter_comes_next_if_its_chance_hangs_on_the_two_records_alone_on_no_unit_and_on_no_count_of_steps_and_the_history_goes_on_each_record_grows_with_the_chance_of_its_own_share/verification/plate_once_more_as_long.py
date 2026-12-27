"""The plate of B2123, sections 1 and 2: whoever has done the same for k steps, how likely does it do so for k steps more? By the share, by a coin, and by a rule with s = 2; from next_letter.py.
    python3 plate_once_more_as_long.py > ../figures/once-more-as-long.svg"""
import functools, math, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); import next_letter as nl
KS = (1, 2, 4, 8, 16, 32, 64)
@functools.lru_cache(None)
def weight(p): return nl.weight(2.0, p, 1.0)
def by_the_share(k, x): return (k + x)/(2*k + x)                      # after k steps the records are k + x and 1, x being the one that has grown over the other, just before; a product before over one after
def by_a_coin(k): return .5**k
def by_the_rule(k, x): return weight(2*k + x)/weight(k + x)
LIGHT = {"bg": "#ffffff", "text": "#1c1c1e", "muted": "#5b5b60", "line": "#e4e4e7", "s0": "#1f5fbf", "s1": "#c2410c", "s2": "#047857", "s3": "#71717a"}; DARK = {"bg": "#111114", "text": "#f2f2f5", "muted": "#a1a1aa", "line": "#2e2e33", "s0": "#6ea8ff", "s1": "#fb923c", "s2": "#34d399", "s3": "#a1a1aa"}
W, H = 720, 480
def text(x, y, s, size=12, c="text", an="middle", w=400): return '<text x="%.1f" y="%.1f" font-size="%g" fill="var(--%s)" text-anchor="%s" font-weight="%d">%s</text>' % (x, y, size, c, an, w, s)
def line(x, y, u, v, c="line", w=1, more=""): return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--%s)" stroke-width="%g"%s/>' % (x, y, u, v, c, w, more)
def frame(label, title, body, foot): return "\n".join(['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="system-ui, -apple-system, \'Segoe UI\', Roboto, \'Helvetica Neue\', Arial, sans-serif" role="img" aria-label="%s">' % (W, H, label),
    '<style>svg{%s}@media (prefers-color-scheme: dark){svg{%s}}</style>' % tuple(";".join("--%s:%s" % i for i in d.items()) for d in (LIGHT, DARK)), '<rect width="%d" height="%d" fill="var(--bg)"/>' % (W, H), text(W/2, 32, title, 18, w=600), *body, *[text(W/2, H - 8 - 14*(len(foot) - 1 - i), s, 9.5, "muted") for i, s in enumerate(foot)], '</svg>'])
TOP, LOW, X0, X1 = 84, 384, 72, 560
X = lambda k: X0 + 14 + (X1 - X0 - 28)*math.log2(k)/6; Y = lambda v: LOW - (LOW - TOP)*v
def svg():
    o = [line(X0, Y(v), X1, Y(v)) for v in (.25, .5, .75, 1)] + [line(X0, Y(0), X1, Y(0), "muted")]
    for v, w in ((0, "never"), (.25, "1/4"), (.5, "1/2"), (.75, "3/4"), (1, "sure")): o.append(text(X0 - 10, Y(v) + 4, w, 11, "muted", "end"))
    fine = [2**(i/8) for i in range(49)]; path = lambda f: " ".join("%.1f,%.1f" % (X(k), Y(f(k))) for k in fine); back = lambda f: " ".join("%.1f,%.1f" % (X(k), Y(f(k))) for k in reversed(fine))
    for f, c in ((by_the_rule, "s1"), (by_the_share, "s0")): o.append('<polygon points="%s %s" fill="var(--%s)" fill-opacity=".22" stroke="none"/>' % (path(lambda k: f(k, 0)), back(lambda k: f(k, 1)), c))
    for f, c in ((lambda k: by_the_rule(k, 1), "s1"), (lambda k: by_the_share(k, 1), "s0"), (by_a_coin, "s3")):
        o.append('<polyline points="%s" fill="none" stroke="var(--%s)" stroke-width="2.5"/>' % (path(f), c)); o += ['<circle cx="%.1f" cy="%.1f" r="4.5" fill="var(--%s)" stroke="var(--bg)" stroke-width="1.5"/>' % (X(k), Y(f(k)), c) for k in KS]
    for y, c, a, b, d in ((Y(by_the_rule(64, 1)), "s1", "another rule, s = 2", "doing the same becomes", "a habit, and then for ever"), (Y(by_the_share(64, 1)), "s0", "by the share", "even odds, however long", "it has gone on already"), (Y(by_a_coin(64)) - 24, "s3", "by a coin", "the longer, the surer", "that it will not last as long")):
        o += ['<rect x="%d" y="%.1f" width="9" height="9" rx="2" fill="var(--%s)"/>' % (X1 + 10, y - 9, c), text(X1 + 24, y, a, 13, "text", "start", 700), text(X1 + 10, y + 16, b, 11, "muted", "start"), text(X1 + 10, y + 30, d, 11, "muted", "start")]
    for k in KS: o.append(text(X(k), LOW + 18, k, 11, "muted"))
    o += [text((X0 + X1)/2, LOW + 36, "steps for which it has done the same", 12, "text"), text(X0, 66, "the chance that it does the same for as many steps again", 12, "text", "start")]
    return frame("Three rules for the next step. Having done the same for k steps, k from one to sixty-four, how likely is it to do so for k steps more? By a coin the chance falls to nothing; by the share of the records it stays at a half, at most two thirds at the start; by a rule with s equal to two it rises to certainty.",
                 "It has gone on so long. Will it go on as long again?", o, ("Shaded: between the least and the greatest that the other record may have been; the line is from 1 and 1.", "The share is the one rule that hangs on the two records alone, knows no unit, and never ends in one thing for ever.", "That there is a chance at all is put in. No history is picked. B2123, next_letter.py; not read hostilely yet; no data; 0 of 19."))
if __name__ == '__main__': print(svg())
