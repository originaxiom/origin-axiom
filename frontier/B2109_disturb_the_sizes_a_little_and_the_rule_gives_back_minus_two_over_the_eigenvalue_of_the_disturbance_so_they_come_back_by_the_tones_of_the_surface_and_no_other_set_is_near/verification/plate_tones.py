"""The plate of B2109, section 4: how much of a disturbance comes back, for longer and longer runs, from come_back_out.txt; and what comes back along nine rings beside the forms of weight 12 and 16, from along_the_rings_out.txt.
    python3 plate_tones.py > ../figures/the-sizes-ring.svg"""
import pathlib, re
HERE = pathlib.Path(__file__).resolve().parent; read = lambda f: (HERE/f).read_text(encoding='utf-8')
def tones():
    """longest run -> the parts that come back with the same sign, for what tells l from r"""
    return {int(m): [float(x) for x in v.split()] for m, v in re.findall(r'runs of up to\s+(\d+), what tells l from r: given back with the same sign ([\d. ]+?) ;', read('come_back_out.txt'))}
def rings():
    """the names of the rings, and for the weights 12 and 16 the form along each and what comes back, runs of up to seventeen"""
    t = read('along_the_rings_out.txt'); t = t[t.index('runs of up to seventeen'):].splitlines(); num = lambda l: [float(x) for x in l.split()[-9:]]
    out = {w: (num(next(l for l in t if l.startswith('the form of weight %d,' % w))), num(t[next(i for i, l in enumerate(t) if l.startswith('the form of weight %d,' % w)) + 1])) for w in (12, 16)}; return t[1].split(), out
GOES = ((15, 1), (28, 1), (45, 1), (66, 2))
LIGHT = {"bg": "#ffffff", "text": "#1c1c1e", "muted": "#5b5b60", "line": "#e4e4e7", "s1": "#1f5fbf", "s2": "#c2410c", "s3": "#047857", "s4": "#7c3aed"}; DARK = {"bg": "#111114", "text": "#f2f2f5", "muted": "#a1a1aa", "line": "#2e2e33", "s1": "#6ea8ff", "s2": "#fb923c", "s3": "#34d399", "s4": "#c4b5fd"}
W, H, TOP, LOW = 720, 480, 110, 392
def text(x, y, s, size=12, c="text", an="middle", w=400): return '<text x="%.1f" y="%.1f" font-size="%d" fill="var(--%s)" text-anchor="%s" font-weight="%d">%s</text>' % (x, y, size, c, an, w, s)
def line(x, y, u, v, c="line", w=1, dash=""): return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--%s)" stroke-width="%s"%s/>' % (x, y, u, v, c, w, ' stroke-dasharray="%s"' % dash if dash else '')
def svg():
    T = tones(); names, F = rings(); ms = sorted(T); X = lambda m: 62 + 218*(m - ms[0])/(ms[-1] - ms[0]); Y = lambda v: LOW - (LOW - TOP)*v/.08; U = lambda v: 556 + 120*v/2; col = ['s1', 's2', 's3', 's4', 's4']
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="system-ui, -apple-system, \'Segoe UI\', Roboto, \'Helvetica Neue\', Arial, sans-serif" role="img" aria-label="Left: five parts of a disturbance that come back; as longer runs are let in they go to one fifteenth, one twenty-eighth, one forty-fifth and one sixty-sixth twice. Right: for nine rings what comes back as the first and as the second tone lies on the sums of the forms of weight twelve and sixteen along the ring.">' % (W, H),
         '<style>svg{%s}@media (prefers-color-scheme: dark){svg{%s}}</style>' % (";".join("--%s:%s" % i for i in LIGHT.items()), ";".join("--%s:%s" % i for i in DARK.items())), '<rect width="%d" height="%d" fill="var(--bg)"/>' % (W, H),
         text(W/2, 32, "Push the sizes, and they ring", 18, w=600), text(180, 66, "Five tones, five fractions", 14, w=600), text(180, 86, "how much of a disturbance comes back", 12, "muted"), text(548, 66, "And they are known forms", 14, w=600), text(548, 86, "along nine rings, the first ring set to one", 12, "muted")]
    for v in (0, .02, .04, .06, .08): o += [line(62, Y(v), 280, Y(v)), text(54, Y(v) + 4, '%g' % v, 11, "muted", "end")]
    for m in ms: o.append(text(X(m), LOW + 18, m, 11, "muted"))
    o.append(text(171, LOW + 38, "longest run of one letter that is let in", 12, "muted")); k = 0
    for q, n in GOES:
        o += [line(62, Y(1/q), 292, Y(1/q), col[k], 1.5, "3 4"), text(298, Y(1/q) + 4, '1/%d%s' % (q, ', twice' if n == 2 else ''), 13, "text", "start", 600)]; k += n
    for j in range(4, -1, -1):
        P = [(X(m), Y(T[m][j])) for m in ms if len(T[m]) > j]; o.append('<polyline points="%s" fill="none" stroke="var(--%s)" stroke-width="2"/>' % (' '.join('%.1f,%.1f' % p for p in P), col[j])); o += ['<circle cx="%.1f" cy="%.1f" r="4" fill="var(--%s)" stroke="var(--bg)" stroke-width="1.5"/>' % (x, y, col[j]) for x, y in P]
    for v in (-1, 0, 1, 2): o += [line(U(v), TOP - 6, U(v), LOW, "muted" if v == 0 else "line"), text(U(v), LOW + 18, v, 11, "muted")]
    for i, r in enumerate(names):
        y = TOP + 12 + 31*i; o.append(text(U(-1.75) + 6, y + 5, ' '.join(r), 11, "text", "end"))
        for w, c, dy in ((12, 's1', -5), (16, 's2', 6)): a, b = F[w][0][i], F[w][1][i]; o += ['<circle cx="%.1f" cy="%.1f" r="6" fill="none" stroke="var(--%s)" stroke-width="1.5"/>' % (U(a), y + dy, c), '<circle cx="%.1f" cy="%.1f" r="2.6" fill="var(--%s)"/>' % (U(b), y + dy, c)]
    o += ['<circle cx="418" cy="%d" r="6" fill="none" stroke="var(--muted)" stroke-width="1.5"/>' % (LOW + 34), text(430, LOW + 38, "the form", 11, "muted", "start"), '<circle cx="494" cy="%d" r="2.6" fill="var(--muted)"/>' % (LOW + 34), text(503, LOW + 38, "what comes back", 11, "muted", "start"), '<rect x="602" y="%d" width="10" height="10" rx="2" fill="var(--s1)"/>' % (LOW + 29), text(616, LOW + 38, "tone 1", 11, "muted", "start"), '<rect x="654" y="%d" width="10" height="10" rx="2" fill="var(--s2)"/>' % (LOW + 29), text(668, LOW + 38, "tone 2", 11, "muted", "start")]
    return "\n".join(o + [text(W/2, H - 20, "To first order. Not shown: what comes back with the other sign, and what l and r have in common. The fractions are proved for closed surfaces, computed here", 9, "muted"), text(W/2, H - 6, "B2109, come_back.py and along_the_rings.py (runs of up to %d and of up to 17 letters); compared with no data; 0 of 19" % ms[-1], 10, "muted"), '</svg>'])
if __name__ == '__main__': print(svg())
