"""The plate of B2086: which of the nineteen numbers a law would fix, whatever its constants are.   python3 plate_ceiling.py > ../figures/the-ceiling.svg"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ceiling as c
LIGHT = {"bg": "#ffffff", "text": "#1c1c1e", "muted": "#5b5b60", "line": "#d4d4d8", "s1": "#1f5fbf"}; DARK = {"bg": "#111114", "text": "#f2f2f5", "muted": "#a1a1aa", "line": "#3f3f46", "s1": "#6ea8ff"}
W, H, x0, cw, rh, y0 = 1080, 474, 368, 31, 51, 152
GROUPS = [('forces', 3), ('masses: u, c, t', 3), ('d, s, b', 3), ('e, \u03bc, \u03c4', 3), ('mixing', 4), ('\u03b8', 1), ('Higgs', 2)]
#  which of a group come out: relations, drawn as so many filled dots of the group.  The numbers are those of ceiling.py; how they fall on the groups is said in the page, section 1.
ROWS = [("History with a half-turn, every term", "terms at its strands and points are free", [0]*7), ("The same, strands and points left out by hand", "three free copies of matter", [2, 0, 0, 0, 0, 0, 0]), ("The same, one fixed rule for all couplings", "eleven more things put in", [2, 2, 2, 2, 4, 0, 0]),
        ("The plain theory, every term", "a field carries its split", [0]*7), ("The plain theory, the lowest terms alone", "as it is usually told", [2, 0, 3, 0, 0, 0, 0])]
text = lambda x, y, s, size=13, k="text", an="middle", w=400: '<text x="%.1f" y="%.1f" font-size="%d" fill="var(--%s)" text-anchor="%s" font-weight="%d">%s</text>' % (x, y, size, k, an, w, s)
def svg():
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="system-ui, -apple-system, \'Segoe UI\', Roboto, \'Helvetica Neue\', Arial, sans-serif" role="img" aria-label="How many of the nineteen numbers of the Standard Model each law would fix: with the half-turn and every term none; with strands and points left out by hand two; with one rule for all couplings twelve; the plain theory with every term none, with the lowest terms alone five">' % (W, H),
         '<style>svg{%s}@media (prefers-color-scheme: dark){svg{%s}}</style>' % (";".join("--%s:%s" % i for i in LIGHT.items()), ";".join("--%s:%s" % i for i in DARK.items())), '<rect width="%d" height="%d" fill="var(--bg)"/>' % (W, H),
         text(W/2, 34, "How many of the nineteen numbers could come out", 18, w=600), text(W/2, 57, "Filled: fixed by the law, whatever its constants are. Not: right. Counted at the size of the history; with running one relation of the forces goes", 13, "muted")]
    x, starts = x0, []
    for name, n in GROUPS: starts.append(x); o += [text(x + (n*cw - 14)/2 + 2, 112, name.replace('masses: ', ''), 12, "muted"), '<line x1="%.1f" y1="122" x2="%.1f" y2="122" stroke="var(--line)"/>' % (x - 6, x + n*cw - 12)]; x += n*cw + 10
    o += [text((starts[1] + starts[4] - 28)/2, 92, "masses", 12, "muted"), text(W - 28, 112, "of 19", 12, "muted", "end")]
    for i, (title, sub, got) in enumerate(ROWS):
        y = y0 + i*rh + (14 if i > 2 else 0); o += [text(x0 - 28, y + 4, title, 13, "text", "end", 600), text(x0 - 28, y + 20, sub, 11, "muted", "end")]
        for (name, n), s, g in zip(GROUPS, starts, got):
            for k in range(n): o.append('<circle cx="%.1f" cy="%.1f" r="8" fill="%s" stroke="var(--%s)" stroke-width="1.5"/>' % (s + k*cw + 3, y + 4, 'var(--s1)' if k < g else 'none', 's1' if k < g else 'line'))
        o.append(text(W - 28, y + 10, str(sum(got)), 17, "text", "end", 600))
    return o + ['<line x1="40" y1="%.1f" x2="%d" y2="%.1f" stroke="var(--line)"/>' % (y0 + 3*rh - 14, W - 30, y0 + 3*rh - 14), text(W/2, H - 34, "Of the twelve in the third row six are two numbers three times over, and four say that nothing mixes. In the last row d, s, b are like e, \u03bc, \u03c4.", 13, "text"), text(W/2, H - 12, "B2086, ceiling.py; the count is agy-002's (M152), made again; compared with no data; 0 of 19", 10, "muted"), '</svg>']
if __name__ == '__main__': print("\n".join(svg()))
