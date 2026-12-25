"""The plate of B2073: the closed histories by the length of their closing curve, axis included, against their volume.   python3 plate_no_dial.py > ../figures/no-dial-left.svg"""
import csv, pathlib
R = [r for r in csv.DictReader((pathlib.Path(__file__).resolve().parent / 'session/closings_table.tsv').open(), delimiter='\t') if r['closed_volume'] not in ('-', '')]
P = sorted({(float(r['n_times_length']), float(r['closed_volume']), r['n'], r['run'], r['geometry']) for r in R}); assert len([r for r in R]) == 28
LIGHT = {"bg": "#ffffff", "text": "#1c1c1e", "muted": "#5b5b60", "line": "#e4e4e7", "s1": "#1f5fbf", "s2": "#c2410c", "band": "#fdf3ec"}; DARK = {"bg": "#111114", "text": "#f2f2f5", "muted": "#a1a1aa", "line": "#2e2e33", "s1": "#6ea8ff", "s2": "#fb923c", "band": "#231a14"}
W, H, x0, x1, y0, y1 = 720, 520, 70, 690, 400, 92; X = lambda v: x0 + (x1 - x0)*v/22; Y = lambda v: y0 + (y1 - y0)*v/15
text = lambda x, y, s, size=13, c="text", an="start", w=400: '<text x="%.1f" y="%.1f" font-size="%d" fill="var(--%s)" text-anchor="%s" font-weight="%d">%s</text>' % (x, y, size, c, an, w, s)
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="system-ui, -apple-system, \'Segoe UI\', Roboto, \'Helvetica Neue\', Arial, sans-serif" role="img" aria-label="Volume of the two-sided double of the closed space of each of 28 short histories against the length of its closing curve times the order of its axis; the five below length six have no volume, all others have one">' % (W, H),
     '<style>svg{%s}@media (prefers-color-scheme: dark){svg{%s}}</style>' % (";".join("--%s:%s" % i for i in LIGHT.items()), ";".join("--%s:%s" % i for i in DARK.items())), '<rect width="%d" height="%d" fill="var(--bg)"/>' % (W, H),
     text(W/2, 34, "Twenty-three of the 28 shortest closed histories have no free shape", 18, an="middle", w=600), text(W/2, 56, "The five whose closing curve is short are not hyperbolic, and three of them keep a free length", 13, "muted", "middle"),
     '<rect x="%.1f" y="%d" width="%.1f" height="%d" fill="var(--band)"/>' % (X(0), y1, X(6) - X(0), y0 - y1)]
for v in (5, 10, 15): o += ['<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="var(--line)" stroke-width="1"/>' % (x0, Y(v), x1, Y(v)), text(x0 - 10, Y(v) + 4, str(v), 12, "muted", "end")]
o += ['<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="var(--text)" stroke-width="1.5"/>' % (x0, y0, x1, y0), text(x0 - 10, y0 + 4, "0", 12, "muted", "end"), '<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="var(--s2)" stroke-width="1.5" stroke-dasharray="5 4"/>' % (X(6), y0, X(6), y1), text(X(6) + 10, Y(1.35), "beyond 6 every closing is hyperbolic", 12, "muted"), text(X(6) + 10, Y(0.75), "(a known theorem)", 12, "muted")]
for v in (0, 5, 10, 15, 20): o.append(text(X(v), y0 + 21, str(v), 12, "muted", "middle"))
o += [text((x0 + x1)/2, y0 + 44, "length of the turn done twice, times the order of the axis", 13, "muted", "middle"), text(x0, y1 - 12, "volume of the two-sided double", 12, "muted")]
for l, v, n, r, g in P:
    if v > 0: o.append('<circle cx="%.1f" cy="%.1f" r="5" fill="var(--s1)" stroke="var(--bg)" stroke-width="1.5"><title>%s, axis %s: volume of the double %.4f</title></circle>' % (X(l), Y(v), r, n, v))
    else: o.append('<rect x="%.1f" y="%.1f" width="10" height="10" fill="var(--s2)" stroke="var(--bg)" stroke-width="1.5"><title>%s, axis %s: %s</title></rect>' % (X(l) - 5, Y(0) - 5, r, n, g))
o += [text(X(0.45), Y(2.6), "the tick and three ticks", 12, w=600), text(X(0.45), Y(1.95), "(flat, both at 3), and", 12), text(X(0.45), Y(1.3), "three more", 12), text(X(6.45), Y(2.9), "L L L P", 12, "muted"),
      text(W/2, 474, "F = L P is the tick. Where the space is hyperbolic nothing in its shape can be changed but the unit of length.", 12, "muted", "middle"), text(W/2, 498, "B2073, plate_no_dial.py; the volumes are the session's of 2026-12-25, found again by main; compared with no data; 0 of 19", 10, "muted", "middle"), '</svg>']
print("\n".join(o))
