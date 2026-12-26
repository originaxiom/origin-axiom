"""The plate of B2089: how many numbers stay free, by what is written and in which language.   python3 plate_the_numbers.py > ../figures/how-many-numbers.svg"""
import math
LIGHT = {"bg": "#ffffff", "text": "#1c1c1e", "muted": "#5b5b60", "line": "#d4d4d8", "s1": "#1f5fbf", "s2": "#c2410c"}; DARK = {"bg": "#111114", "text": "#f2f2f5", "muted": "#a1a1aa", "line": "#4b4b54", "s1": "#6ea8ff", "s2": "#fb923c"}
W, H, X0, X1 = 1000, 548, 452, 930
#  (group, row, [(value, label)], colour)
ROWS = [("Written the way textbooks write a theory", "the Standard Model", [(19, "19")], 's1'), ("", "a textbook theory with one force", [(23, "23")], 's1'), ("", "our full list, everything that can be there", [(1693, "1,693"), (2546, "2,546")], 's2'),
        ("", "our full list, read a second way", [(2618, "2,618"), (3726, "3,726")], 's2'), ("", "our list without the Higgs-like particles", [(4, "4")], 's2'),
        ("In the history\u2019s own words", "its law", [(0, "none")], 's2'), ("", "the laws closest to it, at the most", [(2, "2"), (3, "3")], 's2')]
x = lambda v: X0 + 36 + (X1 - X0 - 36)*math.log10(v)/4 if v else X0
text = lambda a, b, s, size=13, k="text", an="start", w=400: '<text x="%.1f" y="%.1f" font-size="%d" fill="var(--%s)" text-anchor="%s" font-weight="%d">%s</text>' % (a, b, size, k, an, w, s)
def values(): return [v for _, _, p, _ in ROWS for v, _ in p]
def svg():
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="system-ui, -apple-system, \'Segoe UI\', Roboto, \'Helvetica Neue\', Arial, sans-serif" role="img" aria-label="How many numbers stay free: as books write a theory 19 for the Standard Model, 23 for one force with two scalars, 1693 or 2546 for the list of all that can stand, 2618 or 3726 if its scalars are read the other way, 4 without its scalars; in the history\'s own language none at the law itself and two or three beside it at the most">' % (W, H),
         '<style>svg{%s}@media (prefers-color-scheme: dark){svg{%s}}</style>' % (";".join("--%s:%s" % i for i in LIGHT.items()), ";".join("--%s:%s" % i for i in DARK.items())), '<rect width="%d" height="%d" fill="var(--bg)"/>' % (W, H),
         text(W/2, 34, "How many numbers would have to be put in by hand?", 18, "text", "middle", 600), text(W/2, 57, "Further right means more numbers that the theory cannot tell you. Each line is ten times the one before.", 13, "muted", "middle")]
    top, step, y, ys = 100, 38, 100, []
    for g, r, p, c in ROWS:
        if g and ys: y += 34
        if g: o.append(text(40, y, g, 13, "text", "start", 600)); y += 28
        ys.append(y); y += step
    bottom = ys[-1] + 22
    for v in (1, 10, 100, 1000, 10000): o += ['<line x1="%.1f" y1="%d" x2="%.1f" y2="%.1f" stroke="var(--line)" stroke-width="1"/>' % (x(v), top - 14, x(v), bottom), text(x(v), bottom + 18, format(v, ','), 11, "muted", "middle")]
    for (g, r, p, c), y in zip(ROWS, ys):
        o.append(text(X0 - 24, y + 4, r, 13, "text", "end"))
        if len(p) == 2: o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--%s)" stroke-width="2"/>' % (x(p[0][0]), y, x(p[1][0]), y, c))
        for i, (v, l) in enumerate(p):
            o.append('<circle cx="%.1f" cy="%.1f" r="5.5" fill="%s" stroke="var(--%s)" stroke-width="2"/>' % (x(v), y, 'var(--%s)' % c if v else 'var(--bg)', c)); left = len(p) == 2 and i == 0
            o.append(text(x(v) + (-11 if left else 11), y + 4, l, 13, "text", "end" if left else "start", 600))
    o += ['<circle cx="46" cy="%.1f" r="5.5" fill="var(--s1)" stroke="var(--s1)"/>' % (H - 40), text(58, H - 36, "without the history", 12), '<circle cx="190" cy="%.1f" r="5.5" fill="var(--s2)" stroke="var(--s2)"/>' % (H - 40), text(202, H - 36, "with it. Two dots joined: the same thing counted by two rules", 12),
          text(W/2, H - 12, "B2089, numbers_in_books.py and laws_beside_d.py; no value is compared with data; 0 of 19", 10, "muted", "middle"), '</svg>']
    return o
if __name__ == '__main__': print("\n".join(svg()))
