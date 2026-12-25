"""The plate of B2066: what each way of splitting SU(5) costs on the closed space of three ticks, for crystals from flat to long, all of one volume.   python3 plate_split.py > ../figures/the-split-costs.svg"""
import math
from energy_of_the_split import table, NAME
LIGHT = {"bg": "#ffffff", "text": "#1c1c1e", "muted": "#5b5b60", "line": "#e4e4e7", "s1": "#1f5fbf", "s2": "#c2410c", "s3": "#047857", "s4": "#7c3aed", "s5": "#a16207"}
DARK = {"bg": "#111114", "text": "#f2f2f5", "muted": "#a1a1aa", "line": "#2e2e33", "s1": "#6ea8ff", "s2": "#fb923c", "s3": "#34d399", "s4": "#c4b5fd", "s5": "#facc15"}
W, H, x0, x1, y0, y1 = 720, 530, 70, 520, 412, 92; rs = [2**(-1 + 2*n/40) for n in range(41)]; unit = table((1, 1, 1))[0]['x']; top = 80.0
def shape(r): f = r**(-1/3); return f, f, f*r                                                      # third length r times the other two, volume 1
data = [table(shape(r))[1] for r in rs]; X = lambda r: x0 + (x1 - x0)*(math.log2(r) + 1)/2; Y = lambda e: y0 + (y1 - y0)*e/top
assert max(max(d.values()) for d in data)/unit < top
text = lambda x, y, s, size=13, c="text", an="start", w=400: '<text x="%.1f" y="%.1f" font-size="%d" fill="var(--%s)" text-anchor="%s" font-weight="%d">%s</text>' % (x, y, size, c, an, w, s)
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="system-ui, -apple-system, \'Segoe UI\', Roboto, \'Helvetica Neue\', Arial, sans-serif" role="img" aria-label="Energy above SU(5) whole for five ways of splitting it, against the shape of the crystal; every curve lies above the line of SU(5) whole">' % (W, H),
     '<style>svg{%s}@media (prefers-color-scheme: dark){svg{%s}}</style>' % (";".join("--%s:%s" % i for i in LIGHT.items()), ";".join("--%s:%s" % i for i in DARK.items())), '<rect width="%d" height="%d" fill="var(--bg)"/>' % (W, H),
     text(W/2, 34, "Every way of splitting SU(5) costs energy, whatever the crystal's shape", 18, an="middle", w=600), text(W/2, 56, "Closed space of three ticks, one volume; in units of what one boson with a sign costs at the cube", 13, "muted", "middle")]
for e in (20, 40, 60, 80): o += ['<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="var(--line)" stroke-width="1"/>' % (x0, Y(e), x1, Y(e)), text(x0 - 10, Y(e) + 4, str(e), 12, "muted", "end")]
o += ['<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="var(--text)" stroke-width="3"/>' % (x0, y0, x1, y0), text(x0 - 10, y0 + 4, "0", 12, "muted", "end"), text(x1 + 24, y0 + 4, "SU(5) whole", 12, w=600), '<rect x="%d" y="%d" width="10" height="3" fill="var(--text)"/>' % (x1 + 9, y0 - 1)]
for r, s, an in ((.5, "half as long", "start"), (1, "a cube", "middle"), (2, "twice as long", "end")): o += ['<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="var(--line)" stroke-width="1"/>' % (X(r), y0, X(r), y1), text(X(r), y0 + 21, s, 12, "muted", an)]
o.append(text((x0 + x1)/2, y0 + 44, "third length of the crystal, against the other two", 13, "muted", "middle"))
order = [(1, 4, 0, 0), (3, 2, 0, 0), (0, 3, 1, 1), (1, 2, 2, 0), (2, 1, 1, 1)]; ends = sorted((Y(data[-1][k]/unit), n) for n, k in enumerate(order)); at, last = {}, -99
for y, n in ends: last = max(y, last + 18); at[n] = last
for n, k in enumerate(order):
    pts = ["%.1f,%.1f" % (X(r), Y(d[k]/unit)) for r, d in zip(rs, data)]; o.append('<polyline points="%s" fill="none" stroke="var(--s%d)" stroke-width="%s" stroke-linejoin="round"/>' % (" ".join(pts), n + 1, 3 if k == (3, 2, 0, 0) else 2))
    o += ['<circle cx="%d" cy="%.1f" r="4" fill="var(--s%d)"/>' % (x1 + 14, at[n], n + 1), text(x1 + 24, at[n] + 4, NAME[k] + (" (Standard Model)" if k == (3, 2, 0, 0) else ""), 12, w=600 if k == (3, 2, 0, 0) else 400)]
o += [text(W/2, 486, "At one loop no free fermion can feel the split there; SU(5)'s own forces can, and each of their terms is against it.", 12, "muted", "middle"), text(W/2, 510, "B2066, energy_of_the_split.py; one loop; the least arrangement of each kind; compared with no data; 0 of 19", 10, "muted", "middle"), '</svg>']
print("\n".join(o))
