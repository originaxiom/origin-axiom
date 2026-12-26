"""The plate of B2091: what the turn may do to the five letters, and what is left.   python3 plate_the_turn.py > ../figures/what-the-turn-does.svg"""
LIGHT = {"bg": "#ffffff", "text": "#1c1c1e", "muted": "#5b5b60", "line": "#d4d4d8", "s1": "#1f5fbf", "s2": "#c2410c"}; DARK = {"bg": "#111114", "text": "#f2f2f5", "muted": "#a1a1aa", "line": "#4b4b54", "s1": "#6ea8ff", "s2": "#fb923c"}
W, H, X0, DX = 1000, 472, 262, 122
#  letters turned: (further dimensions with one hand and no anomaly, the measure stands, the force left, families)
COL = [(0, "four", False, ["one force"], ["three,", "with a clause"]), (1, "none", True, [""], [""]), (2, "four", False, ["the three", "known ones"], ["three,", "with a clause"]), (3, "none", True, [""], [""]), (4, "two or four", False, ["SU(4) and", "a charge"], ["more than", "three"]), (5, "four", True, ["one force"], ["three,", "nothing else"])]
text = lambda a, b, s, size=13, k="text", an="middle", w=400: '<text x="%.1f" y="%.1f" font-size="%d" fill="var(--%s)" text-anchor="%s" font-weight="%d">%s</text>' % (a, b, size, k, an, w, s)
def svg():
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="system-ui, -apple-system, \'Segoe UI\', Roboto, \'Helvetica Neue\', Arial, sans-serif" role="img" aria-label="What the turn may do to five letters. None turned: four further dimensions, one force, three families with a clause, the measure only up to a sign. Two turned: four, the three known forces, three families with a clause, the measure only up to a sign. Four turned: SU(4) and a charge, more than three. One or three turned: nothing. All five turned: four further dimensions, one force, three families and nothing else, and the measure stands.">' % (W, H),
         '<style>svg{%s}@media (prefers-color-scheme: dark){svg{%s}}</style>' % (";".join("--%s:%s" % i for i in LIGHT.items()), ";".join("--%s:%s" % i for i in DARK.items())), '<rect width="%d" height="%d" fill="var(--bg)"/>' % (W, H),
         text(W/2, 34, "What does the turn do to the five letters?", 18, "text", "middle", 600), text(W/2, 57, "A filled dot is a letter that the turn takes to its opposite. All five is the only way in which the whole adds up and something is left.", 13, "muted")]
    rows = ((112, "letters turned"), (180, "does the whole add up?"), (232, "further dimensions"), (284, "the force that is left"), (352, "families of matter"))
    o.append('<rect x="%.1f" y="82" width="%d" height="312" rx="10" fill="none" stroke="var(--s2)" stroke-width="2"/>' % (X0 + 5*DX - 58, 116))
    for y, s in rows: o.append(text(X0 - 72, y + 4, s, 13, "text", "end", 600))
    for m, D, ok, force, fam in COL:
        x = X0 + m*DX; dead = D == "none"; k = "muted" if dead else "text"
        for i in range(5): o.append('<circle cx="%.1f" cy="%.1f" r="6" fill="%s" stroke="var(--%s)" stroke-width="1.8"/>' % (x + (i - 2)*17, 112, 'var(--s1)' if i < m else 'none', 's1'))
        o += [text(x, 142, str(m) if m else "none", 12, "muted"), text(x, 184, "yes" if ok else "up to a sign", 13, k), text(x, 236, D, 13, k)]
        for y, ls in ((288, force), (356, fam)): o += [text(x, y + 17*i, l, 13, k) for i, l in enumerate(ls) if l]
    return o + [text(W/2, H - 56, "Two of five gives the known forces at once, but then the whole adds up only up to a sign. The turn can do one or the other, not both.", 13, "text"), text(W/2, H - 54 + 20, "Three with all five turned, and not six, if a wave and its opposite are one thing.", 13, "muted"), text(W/2, H - 12, "B2091, one_turn.py; the odd changes of places that stand are taken as matter; no value is compared with data; 0 of 19", 10, "muted"), '</svg>']
if __name__ == '__main__': print("\n".join(svg()))
