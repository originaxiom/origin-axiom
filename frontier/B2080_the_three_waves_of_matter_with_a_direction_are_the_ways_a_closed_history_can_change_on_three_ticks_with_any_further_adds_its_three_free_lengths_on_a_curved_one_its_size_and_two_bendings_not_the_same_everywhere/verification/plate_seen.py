"""The plate of B2080: how far the two waves together are from being the same everywhere, on ten curved closed histories, from the committed output.
    python3 plate_seen.py > ../figures/seen-in-the-light.svg"""
import pathlib, re
R = {}
for l in (pathlib.Path(__file__).parent/'two_waves_out.txt').read_text().splitlines():
    m = re.match(r'\s+(\w+) \| one wave ([\d.]+) to ([\d.]+) \| both together ([\d.]+) \| both, least and greatest against the mean ([\d.]+) to ([\d.]+)', l)
    if m: R[m.group(1)] = [float(v) for v in m.groups()[1:]]
assert len(R) == 10; R = sorted(R.items(), key=lambda r: r[1][2])
LIGHT = {"bg": "#ffffff", "text": "#1c1c1e", "muted": "#5b5b60", "line": "#e4e4e7", "s1": "#1f5fbf", "s2": "#c2410c"}; DARK = {"bg": "#111114", "text": "#f2f2f5", "muted": "#a1a1aa", "line": "#2e2e33", "s1": "#6ea8ff", "s2": "#fb923c"}
W, H, x0, x1, top, step = 720, 480, 176, 590, 118, 29; X = lambda v: x0 + (x1 - x0)*(v - .5)/2.2
text = lambda x, y, s, size=13, c="text", an="middle", w=400: '<text x="%.1f" y="%.1f" font-size="%d" fill="var(--%s)" text-anchor="%s" font-weight="%d">%s</text>' % (x, y, size, c, an, w, s)
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="system-ui, -apple-system, \'Segoe UI\', Roboto, \'Helvetica Neue\', Arial, sans-serif" role="img" aria-label="The size of the two light waves together from place to place on ten closed histories, from 0.58 to 2.55 of the mean, where a wave that is the same everywhere has 1">' % (W, H),
     '<style>svg{%s}@media (prefers-color-scheme: dark){svg{%s}}</style>' % (";".join("--%s:%s" % i for i in LIGHT.items()), ";".join("--%s:%s" % i for i in DARK.items())), '<rect width="%d" height="%d" fill="var(--bg)"/>' % (W, H),
     text(W/2, 32, "Two of the three light waves can see their history", 18, w=600), text(W/2, 54, "Size of the two together, from the least place to the greatest, as a part of the mean", 13, "muted"), text(680, 92, "V int / int", 11, "muted", "end")]
o.pop(); o.append(text(690, 92, "its number", 12, "muted", "end"))
for v in (.5, 1, 1.5, 2, 2.5): o += ['<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="var(--%s)" stroke-width="%s"/>' % (X(v), 100, X(v), H - 56, "muted" if v == 1 else "line", "1.5" if v == 1 else "1"), text(X(v), H - 38, '%g' % v, 12, "muted")]
o.append(text(X(1), 92, "the same everywhere", 12, "muted"))
for i, (run, r) in enumerate(R):
    y = top + step*i; o += [text(x0 - 22, y + 4, ' '.join(run), 12, "text", "end"), '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--s1)" stroke-width="4" stroke-linecap="round"/>' % (X(r[3]), y, X(r[4]), y), text(690, y + 4, '%.4f' % r[2], 12, "text", "end")]
    o += ['<circle cx="%.1f" cy="%.1f" r="5" fill="var(--s1)" stroke="var(--bg)" stroke-width="2"/>' % (X(v), y) for v in (r[3], r[4])]
o += [text((x0 + x1)/2, H - 22, "size at a place against the mean", 12, "muted"), text(W/2, H - 6, "B2080, two_waves.py; floating point; F the tick; compared with no data; 0 of 19", 10, "muted"), '</svg>']; print("\n".join(o))
