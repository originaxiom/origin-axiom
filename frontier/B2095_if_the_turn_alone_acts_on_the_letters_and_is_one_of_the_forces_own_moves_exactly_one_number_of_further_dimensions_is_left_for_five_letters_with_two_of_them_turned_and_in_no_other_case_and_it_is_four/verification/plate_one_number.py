"""The plate of B2095: for each number of letters and each turn, how many numbers of further dimensions are left.   python3 plate_one_number.py > ../figures/exactly-one.svg"""
from one_number import claim
LIGHT = {"bg": "#ffffff", "text": "#1c1c1e", "muted": "#6b6b70", "line": "#d4d4d8", "s1": "#1f5fbf", "s2": "#c2410c"}; DARK = {"bg": "#111114", "text": "#f2f2f5", "muted": "#a1a1aa", "line": "#4b4b54", "s1": "#6ea8ff", "s2": "#fb923c"}
W, H, X0, DX, Y0, DY, ROWS, COLS = 1000, 590, 236, 74, 146, 40, range(3, 10), range(10)
text = lambda a, b, s, size=13, k="text", an="middle", w=400: '<text x="%.1f" y="%.1f" font-size="%d" fill="var(--%s)" text-anchor="%s" font-weight="%d">%s</text>' % (a, b, size, k, an, w, s)
def cell(N, m): return None if m > N else "no end" if claim(N, m) is None else str(claim(N, m))
def svg():
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="system-ui, -apple-system, \'Segoe UI\', Roboto, \'Helvetica Neue\', Arial, sans-serif" role="img" aria-label="For each number of letters and each number of letters that the turn takes to their opposites: how many numbers of further dimensions are left. Exactly one is left in four places: five letters with none or two turned, which is four dimensions, and four letters with one or three turned, which is two dimensions. If the turn is one of the force\'s own moves and does something, only five letters with two turned is left. Nothing else acts on the letters along the history.">' % (W, H),
         '<style>svg{%s}@media (prefers-color-scheme: dark){svg{%s}}</style>' % (";".join("--%s:%s" % i for i in LIGHT.items()), ";".join("--%s:%s" % i for i in DARK.items())), '<rect width="%d" height="%d" fill="var(--bg)"/>' % (W, H),
         text(W/2, 34, "How many numbers of dimensions are left?", 18, "text", "middle", 600), text(W/2, 57, "Asked for each number of letters, and for each number of them that the turn takes to their opposites. Wanted: exactly one.", 13, "muted"),
         text(X0 + 4.5*DX, 94, "letters that the turn takes over", 13, "text", "middle", 600), text(150, 122, "letters", 13, "text", "end", 600)]
    for m in COLS: o.append(text(X0 + m*DX, 122, "none" if not m else str(m), 13, "text", "middle", 600))
    for i, N in enumerate(ROWS):
        y = Y0 + i*DY; o += ['<line x1="96" y1="%.1f" x2="940" y2="%.1f" stroke="var(--line)" stroke-width="1"/>' % (y - 14, y - 14), text(150, y + 11, str(N), 14, "text", "end", 600)]
        for m in COLS:
            c = cell(N, m); x = X0 + m*DX
            if c is None: continue
            if (N, m) == (5, 2): o += ['<rect x="%.1f" y="%.1f" width="54" height="32" rx="8" fill="var(--s2)"/>' % (x - 27, y - 10), text(x, y + 11, c, 16, "bg", "middle", 700)]
            elif c == "1": o += ['<rect x="%.1f" y="%.1f" width="54" height="32" rx="8" fill="none" stroke="var(--s1)" stroke-width="2"/>' % (x - 27, y - 10), text(x, y + 11, c, 15, "text", "middle", 600)]
            else: o.append(text(x, y + 11, c, 11 if c == "no end" else 14, "muted"))
    y = Y0 + 7*DY + 22
    return o + [text(W/2, y, "Exactly one is left in four places.", 15, "text", "middle", 600), text(W/2, y + 25, "Five letters, with none or two turned: the one number is four. Four letters, with one or three turned: it is two.", 13),
                text(W/2, y + 53, "A turn that is one of the force\'s own moves takes an even number over. If it also does something, only the filled place remains.", 13),
                text(W/2, y + 76, "What there is then is the force of the Standard Model, and three families of matter.", 13), text(W/2, H - 14, "B2095, one_number.py; nothing but the turn acts on the letters; no end: free of anomalies in endlessly many dimensions; no value is compared with data; 0 of 19", 10, "muted"), '</svg>']
if __name__ == '__main__': print("\n".join(svg()))
