"""The plate of B2088: everything that can stand, one dot for each state.   python3 plate_the_whole_list.py > ../figures/the-whole-list.svg"""
LIGHT = {"bg": "#ffffff", "text": "#1c1c1e", "muted": "#5b5b60", "line": "#d4d4d8", "s1": "#1f5fbf", "s2": "#c2410c"}; DARK = {"bg": "#111114", "text": "#f2f2f5", "muted": "#a1a1aa", "line": "#4b4b54", "s1": "#6ea8ff", "s2": "#fb923c"}
W, H = 1000, 508; step, r = 15, 5.2
#  (name, states, how many times, seen of each time, kind)   kind: '' plain, 'x' could do what the plain theory puts a scalar in for
ROWS = [("The force", "one, SU(5)", [("24", 24, 1, [12], '')]),
        ("Matter", "three generations, one hand", [("1, 10, 5\u0305", 16, 3, [15, 15, 15], '')]),
        ("Scalars", "every even change", [("24", 24, 1, [0], 'x'), ("5", 5, 3, [2, 0, 0], 'x'), ("40\u0305", 40, 1, [0], ''), ("10\u0305", 10, 3, [0, 0, 0], ''), ("1", 1, 3, [0, 0, 0], '')])]
text = lambda x, y, s, size=13, k="text", an="middle", w=400: '<text x="%.1f" y="%.1f" font-size="%d" fill="var(--%s)" text-anchor="%s" font-weight="%d">%s</text>' % (x, y, size, k, an, w, s)
def block(x, y, n, seen, kind, rows=4):
    c = 's2' if kind else 's1' ; o = []
    for i in range(n):
        f = i < seen; o.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" stroke="var(--%s)" stroke-width="1.4"/>' % (x + (i//rows)*step, y + (i % rows)*step, r, 'var(--s1)' if f else 'none', 's1' if f else c if kind else 'line'))
    return o, ((n + rows - 1)//rows)*step
def total(): return sum(n*m for _, _, g in ROWS for _, n, m, _, _ in g), sum(sum(s) for _, _, g in ROWS for *_, s, _ in g)
def svg():
    a, b = total()
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="system-ui, -apple-system, \'Segoe UI\', Roboto, \'Helvetica Neue\', Arial, sans-serif" role="img" aria-label="Everything that can stand if all that can stand does: one force of 24 states, three generations of 16, and scalars 24, three 5, 40, three 10 and three 1; %d states, of which %d are known">' % (W, H, a, b),
         '<style>svg{%s}@media (prefers-color-scheme: dark){svg{%s}}</style>' % (";".join("--%s:%s" % i for i in LIGHT.items()), ";".join("--%s:%s" % i for i in DARK.items())), '<rect width="%d" height="%d" fill="var(--bg)"/>' % (W, H),
         text(W/2, 34, "All that can stand, if all that can stand does", 18, w=600), text(W/2, 57, "The changes of a closed odd history's places and of five letters that leave the law and the measure standing; one dot for each state", 13, "muted")]
    y = 108
    for name, sub, groups in ROWS:
        o += [text(196, y + 22, name, 14, "text", "end", 600), text(196, y + 41, sub, 11, "muted", "end")]; x = 232
        for label, n, m, seen, kind in groups:
            if x + m*(((n + 3)//4)*step + 12) > W - 10: x = 232; y += 104
            x0 = x
            for t in range(m): c, w = block(x, y, n, seen[t], kind); o += c; x += w + 12
            o.append(text((x0 + x - 12 - step)/2 + 0, y + 4*step + 14, ('%d \u00d7 ' % m if m > 1 else '') + label, 13, "s2" if kind else "text", w=600)); x += 22
        y += 104
    y = H - 74; o += ['<circle cx="206" cy="%.1f" r="5.2" fill="var(--s1)" stroke="var(--s1)"/>' % (y - 4), text(218, y, "known", 12, "text", "start"), '<circle cx="288" cy="%.1f" r="5.2" fill="none" stroke="var(--line)" stroke-width="1.4"/>' % (y - 4), text(300, y, "seen by nobody", 12, "text", "start"),
                      '<circle cx="422" cy="%.1f" r="5.2" fill="none" stroke="var(--s2)" stroke-width="1.4"/>' % (y - 4), text(434, y, "a scalar that the plain theory puts in by hand (24: parts the forces; 5: gives mass)", 12, "text", "start")]
    return o + [text(W/2, H - 42, "%d states, of which %d are known. Nobody chose one of them; what was chosen is the list they come from." % (a, b), 13, "text"), text(W/2, H - 14, "B2088, the_whole_list.py; five letters, four further dimensions; no value is compared with data; 0 of 19", 10, "muted"), '</svg>']
if __name__ == '__main__': print("\n".join(svg()))
