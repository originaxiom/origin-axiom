"""The plate of B2079: the three lengths of the three parities on the closed histories, from the committed output.   python3 plate_lengths.py > ../figures/three-lengths.svg"""
import pathlib, re
from parity_rule import alike
R = []
for l in (pathlib.Path(__file__).parent/'three_lengths_out.txt').read_text().splitlines():
    m = re.match(r'(\w+)\s+volume ([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)$', l)
    if m: R.append((m.group(1), [float(v) for v in m.groups()[2:]]))
R = [r for r in R if r[0] != 'FFFLLFLLLFL']; G = [[r for r in R if alike(r[0]) == k] for k in ('all three', 'two', 'none')]; assert [len(g) for g in G] == [2, 6, 3], [len(g) for g in G]
LIGHT = {"bg": "#ffffff", "text": "#1c1c1e", "muted": "#5b5b60", "line": "#e4e4e7", "s1": "#1f5fbf", "s2": "#c2410c"}; DARK = {"bg": "#111114", "text": "#f2f2f5", "muted": "#a1a1aa", "line": "#2e2e33", "s1": "#6ea8ff", "s2": "#fb923c"}
W, H, x0, x1, top, step = 720, 548, 190, 690, 104, 27; X = lambda v: x0 + (x1 - x0)*v/1.75
text = lambda x, y, s, size=13, c="text", an="middle", w=400, f='': '<text x="%.1f" y="%.1f" font-size="%d" fill="var(--%s)" text-anchor="%s" font-weight="%d"%s>%s</text>' % (x, y, size, c, an, w, f, s)
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="system-ui, -apple-system, \'Segoe UI\', Roboto, \'Helvetica Neue\', Arial, sans-serif" role="img" aria-label="The three lengths of the three parities on eleven closed histories: equal on two, two of them equal on six, all different on three">' % (W, H),
     '<style>svg{%s}@media (prefers-color-scheme: dark){svg{%s}}</style>' % (";".join("--%s:%s" % i for i in LIGHT.items()), ";".join("--%s:%s" % i for i in DARK.items())), '<rect width="%d" height="%d" fill="var(--bg)"/>' % (W, H),
     text(W/2, 32, "Three parities, three fixed lengths", 18, w=600), text(W/2, 54, "Shortest closed curve of each parity on curved closed histories; a dot with a number stands for so many parities", 13, "muted")]
for v in (0, .5, 1, 1.5): o += ['<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="var(--line)" stroke-width="1"/>' % (X(v), 74, X(v), H - 58), text(X(v), H - 40, '%g' % v, 12, "muted")]
y = top
for g, name in zip(G, ("a power of a run that turns the cube by a third", "its own reverse", "neither")):
    o.append(text(24, y - 8, name, 12, "muted", "start", 600)); y += 14
    for run, L in g:
        o += [text(x0 - 16, y + 4, ' '.join(run), 11, "text", "end"), '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--muted)" stroke-width="1.5"/>' % (X(min(L)), y, X(max(L)), y)]
        for v in sorted(set(L)): n = L.count(v); o.append('<circle cx="%.1f" cy="%.1f" r="8" fill="var(--%s)" stroke="var(--bg)" stroke-width="2"/>' % (X(v), y, "s1")); n > 1 and o.append('<text x="%.1f" y="%.1f" font-size="11" fill="var(--bg)" text-anchor="middle" font-weight="700">%d</text>' % (X(v), y + 4, n))
        y += step
    y += 18
o += [text((x0 + x1)/2, H - 24, "length, where the curvature is -1", 12, "muted"), text(W/2, H - 8, "B2079, three_lengths.py; floating point; F the tick; compared with no data; 0 of 19", 10, "muted"), '</svg>']; assert y < H - 40, y; print("\n".join(o))
