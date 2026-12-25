"""The plate of B2075: in which dimensions one-handed matter made of N things is free of anomalies.   python3 plate_four.py > ../figures/only-five-picks-one.svg"""
from the_four import vanishes
LIGHT = {"bg": "#ffffff", "text": "#1c1c1e", "muted": "#5b5b60", "line": "#e4e4e7", "s1": "#1f5fbf", "s2": "#c2410c", "band": "#eef4fd"}; DARK = {"bg": "#111114", "text": "#f2f2f5", "muted": "#a1a1aa", "line": "#2e2e33", "s1": "#6ea8ff", "s2": "#fb923c", "band": "#161d2b"}
NS, DS = (3, 5, 7, 9, 11, 13), tuple(range(2, 25, 2)); W, H, x0, y0, dx, dy = 720, 400, 150, 118, 44, 34
open_ = {(n, d): vanishes(n, d//2 + 1) for n in NS for d in DS}; assert [d for d in DS if open_[5, d]] == [4] and not any(open_[3, d] for d in DS)
text = lambda x, y, s, size=13, c="text", an="middle", w=400: '<text x="%.1f" y="%.1f" font-size="%d" fill="var(--%s)" text-anchor="%s" font-weight="%d">%s</text>' % (x, y, size, c, an, w, s)
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="system-ui, -apple-system, \'Segoe UI\', Roboto, \'Helvetica Neue\', Arial, sans-serif" role="img" aria-label="Table of dots: for matter made of 3, 5, 7, 9, 11 and 13 things, the dimensions in which it is free of anomalies. Three things have none, five only four, seven have 4 and 8, and so on">' % (W, H),
     '<style>svg{%s}@media (prefers-color-scheme: dark){svg{%s}}</style>' % (";".join("--%s:%s" % i for i in LIGHT.items()), ";".join("--%s:%s" % i for i in DARK.items())), '<rect width="%d" height="%d" fill="var(--bg)"/>' % (W, H),
     text(W/2, 34, "Matter made of five things fits one number of dimensions, and it is four", 18, w=600), text(W/2, 56, "Dots: numbers of dimensions in which matter with a single hand, made of so many things, is free of anomalies", 13, "muted"),
     '<rect x="24" y="%.1f" width="%d" height="%d" rx="6" fill="var(--band)"/>' % (y0 + dy - dy/2, W - 48, dy)]
for j, d in enumerate(DS): o.append(text(x0 + dx*j, y0 - 24, str(d), 12, "text" if d == 4 else "muted", w=600 if d == 4 else 400))
o.append(text(x0 - 30, y0 - 24, "dimensions", 12, "muted", "end"))
for i, n in enumerate(NS):
    y = y0 + dy*i; o.append(text(x0 - 30, y + 4, "%d things" % n, 13, "text" if n == 5 else "muted", "end", 600 if n == 5 else 400))
    for j, d in enumerate(DS):
        x = x0 + dx*j; o.append('<circle cx="%.1f" cy="%.1f" r="7" fill="var(--s%d)"/>' % (x, y, 2 if n == 5 else 1) if open_[n, d] else '<circle cx="%.1f" cy="%.1f" r="1.8" fill="var(--muted)"/>' % (x, y))
o += [text(W/2, y0 + dy*len(NS) + 16, "Three things fit nowhere. From seven on there is always a choice.", 12, "muted"), text(W/2, y0 + dy*len(NS) + 34, "An even number of things is its own mirror picture: free in 4, 8, 12 and so on, and left out here.", 12, "muted"), text(W/2, H - 16, "B2075, plate_four.py; exact; no further field; compared with no data; 0 of 19", 10, "muted"), '</svg>']; print("\n".join(o))
