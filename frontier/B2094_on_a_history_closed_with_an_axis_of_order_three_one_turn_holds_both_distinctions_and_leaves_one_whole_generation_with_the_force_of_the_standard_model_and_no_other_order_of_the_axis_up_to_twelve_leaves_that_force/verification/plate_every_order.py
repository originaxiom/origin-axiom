"""The plate of B2094: how often the turn must be done until all is as it was, and what is left.   python3 plate_every_order.py > ../figures/two-times-and-six.svg"""
LIGHT = {"bg": "#ffffff", "text": "#1c1c1e", "muted": "#5b5b60", "line": "#d4d4d8", "s1": "#1f5fbf", "s2": "#c2410c"}; DARK = {"bg": "#111114", "text": "#f2f2f5", "muted": "#a1a1aa", "line": "#4b4b54", "s1": "#6ea8ff", "s2": "#fb923c"}
W, H = 1000, 474
COL = [(330, "two times", 1, 0, ["one force"], 3, "three families", "three ticks close flat so"), (580, "six times", 3, 3, ["the three known ones"], 1, "one family", "the single tick closes flat so"), (830, "any other number", 0, 0, ["one force, or strong force", "and two charges"], 1, "one family", "")]
text = lambda a, b, s, size=13, k="text", an="middle", w=400: '<text x="%.1f" y="%.1f" font-size="%d" fill="var(--%s)" text-anchor="%s" font-weight="%d">%s</text>' % (a, b, size, k, an, w, s)
def svg():
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="system-ui, -apple-system, \'Segoe UI\', Roboto, \'Helvetica Neue\', Arial, sans-serif" role="img" aria-label="How often must the turn be done until all is as it was? Two times: one force and three families. Six times: the three known forces and one family; three letters carry the threefold part and two do not. Any other number: one force, or the strong force and two charges, and one family.">' % (W, H),
         '<style>svg{%s}@media (prefers-color-scheme: dark){svg{%s}}</style>' % (";".join("--%s:%s" % i for i in LIGHT.items()), ";".join("--%s:%s" % i for i in DARK.items())), '<rect width="%d" height="%d" fill="var(--bg)"/>' % (W, H),
         text(W/2, 34, "How often must the turn be done until all is as it was?", 18, "text", "middle", 600), text(W/2, 57, "What is left of force and matter, if the whole adds up. Proved for every number; every way tried up to 24.", 13, "muted")]
    for y, s in ((104, "the turn done"), (164, "the five letters"), (244, "the force that is left"), (324, "families of matter")): o.append(text(190, y + 4, s, 13, "text", "end", 600))
    o.append('<rect x="%d" y="78" width="236" height="308" rx="10" fill="none" stroke="var(--s2)" stroke-width="2"/>' % (580 - 118))
    for x, t, n, three, force, fam, fs, flat in COL:
        o.append(text(x, 108, t, 14, "text", w=600))
        for i in range(5): o.append('<circle cx="%.1f" cy="160" r="8" fill="var(--%s)"/>' % (x + (i - 2)*23, 's2' if i < three else 's1'))
        o.append(text(x, 192, "all alike" if not three and n else "three are threefold, two not" if three else "all alike, or three and one and one", 12, "muted"))
        for i, l in enumerate(force): o.append(text(x, 248 + 17*i, l, 13))
        for i in range(fam): o.append('<rect x="%.1f" y="312" width="30" height="16" rx="4" fill="var(--s1)"/>' % (x - (fam*38 - 8)/2 + 38*i))
        o += [text(x, 350, fs, 13), text(x, 374, flat, 12, "muted")]
    return o + [text(W/2, H - 60, "Six times also allows all five alike, and ways in which letters carry the threefold part in two senses. If some carry it and the others not, it is three and two.", 12, "muted"), text(W/2, H - 36, "An axis parts the three directions of a space. Then one family is left, whatever the letters do.", 14, "text", "middle", 600), text(W/2, H - 14, "B2094, every_order.py; the odd changes of places are taken as matter; four further dimensions; no value is compared with data; 0 of 19", 10, "muted"), '</svg>']
if __name__ == '__main__': print("\n".join(svg()))
