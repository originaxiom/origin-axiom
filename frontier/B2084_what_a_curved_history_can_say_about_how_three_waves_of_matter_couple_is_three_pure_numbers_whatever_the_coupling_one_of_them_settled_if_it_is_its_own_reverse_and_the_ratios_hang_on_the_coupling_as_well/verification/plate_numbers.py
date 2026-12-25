"""The plate of B2084: the two sizes |a| and |b| of what a closed history says of how three waves couple, for fifteen curved shapes and for three ticks, from the kept output; the third number, the angle, told by the mark.
    python3 plate_numbers.py > ../figures/three-pure-numbers.svg"""
from returning import table
T = {k: v for k, v in table().items() if k != 'FFFFLFLL'}                       # the reverse of L L F L F F F F closes to the same space
LIGHT = {"bg": "#ffffff", "text": "#1c1c1e", "muted": "#5b5b60", "line": "#e4e4e7", "s1": "#1f5fbf", "s2": "#c2410c"}; DARK = {"bg": "#111114", "text": "#f2f2f5", "muted": "#a1a1aa", "line": "#2e2e33", "s1": "#6ea8ff", "s2": "#fb923c"}
W, H, x0, x1, y0, y1 = 760, 560, 74, 720, 470, 104; X = lambda v: x0 + (x1 - x0)*v/.15; Y = lambda v: y0 - (y0 - y1)*v/.15
PLACE = {'LFLFLF': (12, 4, 'start'), 'LLFLFLF': (0, -13, 'middle'), 'LLFFFFF': (12, 4, 'start'), 'LLLLFLFLF': (4, 22, 'middle'), 'LFFLFFF': (0, 21, 'middle'), 'LLFLLFLF': (10, -8, 'start'), 'LLFFLFFF': (0, -13, 'middle'), 'LFLLFLLLF': (12, 4, 'start'),
         'LFLFFFF': (-12, 12, 'end'), 'LLFLFFFF': (-13, 3, 'end'), 'LLLFLFFFF': (13, 4, 'start'), 'LFLFLFFF': (0, 40, 'middle'), 'LFFFFFFF': (12, 4, 'start')}
text = lambda x, y, s, size=13, c="text", an="middle", w=400: '<text x="%.1f" y="%.1f" font-size="%d" fill="var(--%s)" text-anchor="%s" font-weight="%d">%s</text>' % (x, y, size, c, an, w, s)
def svg():
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="system-ui, -apple-system, \'Segoe UI\', Roboto, \'Helvetica Neue\', Arial, sans-serif" role="img" aria-label="What fifteen curved closed histories say of how three waves couple: the sizes of the part that goes round three times and of the part that goes round once. Five ticks and seven ticks say nothing.">' % (W, H),
         '<style>svg{%s}@media (prefers-color-scheme: dark){svg{%s}}</style>' % (";".join("--%s:%s" % i for i in LIGHT.items()), ";".join("--%s:%s" % i for i in DARK.items())), '<rect width="%d" height="%d" fill="var(--bg)"/>' % (W, H),
         text(W/2, 32, "Each closed history has its own say, and it is three pure numbers", 18, w=600), text(W/2, 54, "Two of them as a place on the plane, the third by the mark; F is the tick, L an add", 13, "muted")]
    for v in (0, .05, .1, .15): o += ['<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="var(--line)"/>' % (X(v), y1, X(v), y0), text(X(v), y0 + 18, '%g' % v, 12, "muted"), '<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="var(--line)"/>' % (x0, Y(v), x1, Y(v)), text(x0 - 8, Y(v) + 4, '%g' % v, 12, "muted", "end")]
    o += [text((x0 + x1)/2, y0 + 38, "the part that goes round once, |b|", 12, "muted"), '<text x="%d" y="%.1f" font-size="12" fill="var(--muted)" text-anchor="middle" transform="rotate(-90 %d %.1f)">the part that goes round three times, |a|</text>' % (24, (y0 + y1)/2, 24, (y0 + y1)/2)]
    mark = lambda x, y, k: '<circle cx="%.1f" cy="%.1f" r="6" fill="var(--%s)" stroke="var(--bg)" stroke-width="2"/>' % (x, y, k) if k != 'none' else '<circle cx="%.1f" cy="%.1f" r="5.5" fill="var(--bg)" stroke="var(--text)" stroke-width="2"/>' % (x, y)
    kind = lambda a, b, g: 's1' if g < .01 else 's2' if g > .49 else 'none'
    for run, (a, b, g) in T.items():
        if a == b == 0: continue
        dx, dy, an = PLACE[run]; o += [mark(X(b), Y(a), kind(a, b, g)), text(X(b) + dx, Y(a) + dy, ' '.join(run) + (', %.2f' % g if kind(a, b, g) == 'none' else ''), 11, "text", an)]
    o += [mark(X(0), Y(0), 's1'), text(X(0) + 12, Y(0) - 8, "five ticks and seven ticks: nothing", 11, "text", "start"), '<path d="M%.1f %.1f l7 7 l-7 7 l-7 -7 z" fill="var(--muted)" stroke="var(--bg)" stroke-width="2"/>' % (X(0), Y(1/(3*6**.5)) - 7), text(X(0) + 12, Y(1/(3*6**.5)) + 4, "three ticks, which are flat", 11, "text", "start")]
    for i, (k, s) in enumerate((('s1', "its own reverse, angle 0"), ('s2', "its own reverse, half a turn"), ('none', "not its own reverse, the angle beside it"))): x = (92, 280, 476)[i]; o += [mark(x + 6, 80, k), text(x + 18, 84, s, 11, "muted", "start")]
    return o + [text(W/2, H - 12, "B2084, the_volume_answers.py; floating point, the same by five programs where they meet; compared with no data; 0 of 19", 10, "muted"), '</svg>']
if __name__ == '__main__': print("\n".join(svg()))
