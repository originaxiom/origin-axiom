"""The plate of B2085: everything that can change in the one algebra of a closed history's forms and five letters while its law and its measure stand, and what of it can stand as matter in four dimensions.
    python3 plate_everything.py > ../figures/everything-that-can-change.svg"""
PLACES = ["1", "5", "10", "10*", "5*", "1"]                                     # by the number of letters in a place's change, 0 ... 5; three waves of each on a history with no axis
LETTERS = ["5*", "24", "45", "40*", "15*", None]                                # a letter goes to so many letters, the part without a divergence; one wave of each
LIGHT = {"bg": "#ffffff", "text": "#1c1c1e", "muted": "#5b5b60", "line": "#e4e4e7", "cell": "#f4f4f5", "s1": "#1f5fbf", "s2": "#c2410c", "on": "#ffffff"}; DARK = {"bg": "#111114", "text": "#f2f2f5", "muted": "#a1a1aa", "line": "#2e2e33", "cell": "#1d1d21", "s1": "#2f6fd0", "s2": "#c65a1e", "on": "#ffffff"}
W, H, x0, cw, gap, ch = 760, 452, 176, 86, 8, 78; X = lambda k: x0 + k*(cw + gap); ROW = {'places': 132, 'letters': 252}
text = lambda x, y, s, size=13, c="text", an="middle", w=400: '<text x="%.1f" y="%.1f" font-size="%d" fill="var(--%s)" text-anchor="%s" font-weight="%d">%s</text>' % (x, y, size, c, an, w, s)
bar = lambda s: '<tspan text-decoration="overline">%s</tspan>' % s[:-1] if s.endswith('*') else s          # the opposite, with a bar over it
def cell(x, y, name, kind, times):
    fill, ink, sub = {'matter': ('s1', 'on', 'matter'), 'force': ('s2', 'on', 'the forces'), 'odd': ('cell', 'muted', 'cannot stand'), 'even': ('cell', 'text', 'not asked for')}[kind]
    o = ['<rect x="%.1f" y="%.1f" width="%d" height="%d" rx="6" fill="var(--%s)" stroke="var(--line)"/>' % (x, y, cw, ch, fill), text(x + cw/2, y + 34, (times + name), 20, ink, w=600), text(x + cw/2, y + 58, sub, 11, ink)]
    return o + (['<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--muted)" stroke-width="1.5"/>' % (x + 10, y + ch - 10, x + cw - 10, y + 10)] if kind == 'odd' else [])
def svg():
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="system-ui, -apple-system, \'Segoe UI\', Roboto, \'Helvetica Neue\', Arial, sans-serif" role="img" aria-label="Everything that can change: a place of the history can go to none, two or four letters, which is matter, three times over; or to one, three or five. A letter turned into another letter is a force. The other odd changes of the letters cannot stand.">' % (W, H),
         '<style>svg{%s}@media (prefers-color-scheme: dark){svg{%s}}</style>' % (";".join("--%s:%s" % i for i in LIGHT.items()), ";".join("--%s:%s" % i for i in DARK.items())), '<rect width="%d" height="%d" fill="var(--bg)"/>' % (W, H),
         text(W/2, 32, "Everything that can change while the law and the measure stand", 18, w=600), text(W/2, 54, "A closed history's forms and five letters as one algebra; nothing chosen but the five", 13, "muted"), text(x0 + 3*cw + 2.5*gap, 92, "how many letters it goes to", 12, "muted")]
    o += [text(X(k) + cw/2, 116, str(k), 13, "muted") for k in range(6)]
    for row, names, times, title, sub in (('places', PLACES, '3 \u00d7 ', "a place of the history", "three directions"), ('letters', LETTERS, '', "a letter", "once, other hand")):
        y = ROW[row]; o += [text(x0 - 16, y + 34, title, 13, "text", "end", 600), text(x0 - 16, y + 54, sub, 11, "muted", "end")]
        for k, n in enumerate(names):
            if n is None: o.append(text(X(k) + cw/2, y + 44, "nothing", 11, "muted")); continue
            o += cell(X(k), y, bar(n), ('matter' if k % 2 == 0 else 'even') if row == 'places' else ('force' if k == 1 else 'odd' if k % 2 == 0 else 'even'), times)
    return o + [text(W/2, 366, "Three generations: what the history's three directions can do with an even number of letters.", 13, "text", w=600), text(W/2, 388, "In four dimensions, taken whole, the odd changes of the letters have an anomaly, and those of the places have none.", 12, "muted"),
                text(W/2, H - 12, "B2085, which_can_stand.py; on closed histories with no axis; compared with no data; 0 of 19", 10, "muted"), '</svg>']
if __name__ == '__main__': print("\n".join(svg()))
