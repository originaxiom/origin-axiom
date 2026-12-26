"""The plate of B2118: three families in four steps, from what_mixes_them_out.txt.
    python3 plate_order.py > ../figures/in-which-order-they-mix.svg"""
import pathlib, re
HERE = pathlib.Path(__file__).resolve().parent; OUT = (HERE/'what_mixes_them_out.txt').read_text(encoding='utf-8')
def kept():
    """(mixing if the law does not hear the label; the third with the others, and the first two, if it does; the loop for one step on the three directions, in units of t; the arrow's powers)"""
    f = lambda rx: [float(x) for x in re.search(rx, OUT).groups()]
    loop = [float(x) for x in re.search(r"one step\s+in units of t[^:]*: \[([^\]]*)\]", OUT).group(1).split(',')]
    return f(r"does not hear the label: between unlike families ([\d.e+-]+)")[0], f(r"the law hears the label:.*?the third with the others ([\d.e+-]+), the first two ([\d.e+-]+)"), loop, [float(x) for x in re.findall(r"'(\d\.\d\d)'", OUT[OUT.index('6. the arrow'):])]
LIGHT = {"bg": "#ffffff", "text": "#1c1c1e", "muted": "#5b5b60", "line": "#e4e4e7", "s0": "#1f5fbf", "s1": "#c2410c", "s2": "#047857", "s3": "#71717a"}; DARK = {"bg": "#111114", "text": "#f2f2f5", "muted": "#a1a1aa", "line": "#2e2e33", "s0": "#6ea8ff", "s1": "#fb923c", "s2": "#34d399", "s3": "#a1a1aa"}
W, H = 720, 480
def text(x, y, s, size=12, c="text", an="middle", w=400): return '<text x="%.1f" y="%.1f" font-size="%g" fill="var(--%s)" text-anchor="%s" font-weight="%d">%s</text>' % (x, y, size, c, an, w, s)
def line(x, y, u, v, c="line", w=1, more=""): return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--%s)" stroke-width="%g"%s/>' % (x, y, u, v, c, w, more)
def frame(label, title, body, foot): return "\n".join(['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="system-ui, -apple-system, \'Segoe UI\', Roboto, \'Helvetica Neue\', Arial, sans-serif" role="img" aria-label="%s">' % (W, H, label),
    '<style>svg{%s}@media (prefers-color-scheme: dark){svg{%s}}</style>' % tuple(";".join("--%s:%s" % i for i in d.items()) for d in (LIGHT, DARK)), '<rect width="%d" height="%d" fill="var(--bg)"/>' % (W, H), text(W/2, 32, title, 18, w=600), *body, *[text(W/2, H - 8 - 14*(len(foot) - 1 - i), s, 9.5, "muted") for i, s in enumerate(foot)], '</svg>'])
def svg():
    none, (third, two), loop, pw = kept(); assert none == 0 and third < 1e-12 < 1 < two and loop[0] == 0 and loop[1] == -loop[2] != 0 and len(pw) == 10 and all(abs(p - 2) < .01 for p in pw)
    o = [text(W/2, 56, "What parts the force also parts the families, given one if", 13, "muted")]; X = [100, 273, 446, 619]; up = 176
    T = (("As the argument", "stands"), ("The law hears that", "a label is a direction"), ("A wave of the force", "goes once round"), ("What tells a thing", "from its opposite")); S = (("nothing", "no family ever turns", "into another"), ("two at once", "and the third stays", "alone"), ("the third, weakly", "by the first power", "of what goes round"), ("the arrow, weaker", "it begins with the", "square of that"))
    o += ['<rect x="190" y="82" width="512" height="308" rx="10" fill="none" stroke="var(--s3)" stroke-width="1" stroke-dasharray="4 4"/>', '<rect x="372" y="74" width="148" height="16" fill="var(--bg)"/>', text(446, 87, "only if the law hears it", 12, "text", w=600)]
    for i, x in enumerate(X):
        o += [text(x, 116, T[i][0], 13, w=600), text(x, 133, T[i][1], 13, w=600)]; a, b, c = (x - 42, up + 34), (x + 42, up + 34), (x, up + 112)
        if i >= 1: o.append(line(*a, *b, "s0", 7, ' stroke-linecap="round"'))
        if i >= 2: o += [line(*a, *c, "s1", 2), line(*b, *c, "s1", 2)]
        if i == 3: o.append('<path d="M%.1f %.1fA17 17 0 1 1 %.1f %.1f" fill="none" stroke="var(--s2)" stroke-width="1.6"/><path d="M%.1f %.1fl-8 -1l5 7z" fill="var(--s2)"/>' % (x - 14, up + 51, x - 6, up + 77, x - 3, up + 78))
        o += ['<circle cx="%.1f" cy="%.1f" r="12" fill="var(--text)" stroke="var(--bg)" stroke-width="3"/>' % p for p in (a, b, c)]
        o += [text(x, 334, S[i][0], 14, w=600), text(x, 354, S[i][1], 11.5, "muted"), text(x, 369, S[i][2], 11.5, "muted")]
    o += ['<rect x="%d" y="404" width="22" height="7" rx="3.5" fill="var(--s0)"/>' % 122, text(150, 412, "as strong as a mass", 11, "muted", "start"), '<rect x="296" y="407" width="22" height="2" fill="var(--s1)"/>', text(324, 412, "by the loop: 0 without the sign", 11, "muted", "start"), '<circle cx="541" cy="408" r="5.5" fill="none" stroke="var(--s2)" stroke-width="1.6"/>', text(553, 412, "power 2.00", 11, "muted", "start")]
    return frame("Three families as three dots in four steps. As the argument stands nothing joins them. If the law hears that matter's label is a direction, two are joined strongly and the third is alone. A wave of the force that goes once round the history joins the third weakly. The arrow comes with the square of that.",
                 "In which order three families mix", o, ("An order and no size; that the law hears the label is an if (section 7). Lengths alike on three ticks, and one kind of loop", "That one, two and three come one after the other is what everybody knows of our own world; it is laid beside no number", "B2118, what_mixes_them.py (sm3's results; section 3 and the square the SM seat's); compared with no data; 0 of 19"))
if __name__ == '__main__': print(svg())
