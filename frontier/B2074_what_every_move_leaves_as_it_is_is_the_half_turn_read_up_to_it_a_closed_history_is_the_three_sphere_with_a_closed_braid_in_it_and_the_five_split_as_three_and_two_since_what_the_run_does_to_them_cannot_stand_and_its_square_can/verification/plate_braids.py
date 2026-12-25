"""The plate of B2074: k ticks done twice, read up to the half-turn, as closed braids of three strands, (s1 / s2)^k. The three points of the page move on a figure of eight, one third of a period apart; while the angle goes
once round the axis they go k thirds of a period, so after one round the strands have changed places k times. Distance from the axis: R + A cos t; height: sin 2t, which says who passes over whom.   python3 plate_braids.py > ../figures/ticks-as-braids.svg"""
import math
LIGHT = {"bg": "#ffffff", "text": "#1c1c1e", "muted": "#5b5b60", "line": "#e4e4e7", "s1": "#1f5fbf", "s2": "#c2410c", "s3": "#047857"}; DARK = {"bg": "#111114", "text": "#f2f2f5", "muted": "#a1a1aa", "line": "#2e2e33", "s1": "#6ea8ff", "s2": "#fb923c", "s3": "#34d399"}
R0, A0, GAP = 49, 24, 7.4
def at(j, k, p): t = k*p/3 + 2*math.pi*j/3; r = R0 + A0*math.cos(t); return r*math.sin(p), -r*math.cos(p), math.sin(2*t)
def crossings(k):
    """(angle, strand, strand) wherever two strands are at the same distance from the axis, found exactly: cos t = cos t' with t' = t + d gives t = -d/2 modulo pi"""
    out = []
    for i, j in ((0, 1), (0, 2), (1, 2)):
        d = 2*math.pi*(j - i)/3; m = -20
        while m < 60:
            t = -d/2 + m*math.pi; p = 3*(t - 2*math.pi*i/3)/k; m += 1
            if -1e-9 <= p < 2*math.pi - 1e-9: out.append((p, i, j))
    return sorted(out)
def pieces(k):
    """which strands make one closed curve: going round once takes strand j to j + k modulo 3"""
    col, n = {}, 0
    for j in range(3):
        if j in col: continue
        x = j
        while x not in col: col[x] = n; x = (x + k) % 3
        n += 1
    return col, n
def curves(k, cx, cy, step=0.006):
    """each closed curve as arcs, cut where it passes under another strand: from where the two are GAP apart to where they are again"""
    col, n = pieces(k); turn = 2*math.pi; out = []
    for c in range(n):
        first = min(j for j in col if col[j] == c); order = [first]
        while (order[-1] + k) % 3 != first: order.append((order[-1] + k) % 3)
        L = len(order); pos = lambda P: at(order[int(P // turn) % L], k, P % turn); cuts = []
        for p, i, j in crossings(k):
            u = j if at(i, k, p)[2] > at(j, k, p)[2] else i; o = i + j - u
            if col[u] != c: continue
            P = order.index(u)*turn + p; far = lambda q: abs(math.hypot(*at(u, k, q)[:2]) - math.hypot(*at(o, k, q)[:2])); a = b = 0
            while far(p - a) < GAP: a += step
            while far(p + b) < GAP: b += step
            cuts.append((P - a, P + b))
        cuts.sort(); T = L*turn; arcs = [(cuts[m][1], cuts[m + 1][0]) for m in range(len(cuts) - 1)] + [(cuts[-1][1], cuts[0][0] + T)]
        for a, b in arcs: m = max(4, int((b - a)/0.02)); out.append((c, "M" + "L".join("%.2f %.2f" % (cx + x, cy + y) for x, y, z in (pos((a + (b - a)*q/m) % T) for q in range(m + 1)))))
    return out
def word(k):
    """the braid word read off the picture, 1 for the inner exchange and 2 for the outer, with the sign of who passes over whom: a check of the drawing"""
    w = []
    for p, i, j in crossings(k):
        r = [R0 + A0*math.cos(k*p/3 + 2*math.pi*x/3) for x in range(3)]; other = ({0, 1, 2} - {i, j}).pop(); inner = r[other] > r[i]; e = 1e-4; before = at(i, k, p - e), at(j, k, p - e); ri = [math.hypot(x, y) for x, y, z in before]; out_strand = 0 if ri[0] > ri[1] else 1; over = 0 if at(i, k, p)[2] > at(j, k, p)[2] else 1
        w.append((1 if inner else 2)*(1 if over == out_strand else -1))
    return w
if __name__ == '__main__':
    W, H = 860, 400; NAME = {1: ("one tick", "a single loop"), 2: ("two ticks", "the figure-eight knot"), 3: ("three ticks", "the Borromean rings"), 4: ("four ticks", "one knot again"), 5: ("five ticks", "and again one knot")}
    text = lambda x, y, s, size=13, c="text", an="middle", w=400: '<text x="%.1f" y="%.1f" font-size="%d" fill="var(--%s)" text-anchor="%s" font-weight="%d">%s</text>' % (x, y, size, c, an, w, s)
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="system-ui, -apple-system, \'Segoe UI\', Roboto, \'Helvetica Neue\', Arial, sans-serif" role="img" aria-label="Five closed braids of three strands round an axis, for one to five ticks: a single loop, the figure-eight knot, the Borromean rings in three colours, and two larger knots">' % (W, H),
         '<style>svg{%s}@media (prefers-color-scheme: dark){svg{%s}}</style>' % (";".join("--%s:%s" % i for i in LIGHT.items()), ";".join("--%s:%s" % i for i in DARK.items())), '<rect width="%d" height="%d" fill="var(--bg)"/>' % (W, H),
         text(W/2, 34, "The ticks as closed braids of three strands", 18, w=600), text(W/2, 56, "Each is so many ticks done twice, if one does not tell a place from the place where the half-turn takes it", 13, "muted")]
    for k in range(1, 6):
        cx, cy = 86 + 172*(k - 1), 182
        o.append('<circle cx="%.1f" cy="%.1f" r="2.6" fill="var(--muted)"/>' % (cx, cy))
        for c, d in curves(k, cx, cy): o.append('<path d="%s" fill="none" stroke="var(--s%d)" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>' % (d, c + 1))
        o += [text(cx, 310, NAME[k][0], 14, w=600), text(cx, 329, NAME[k][1], 12, "muted"), text(cx, 347, "one hand" if k % 2 else "both hands alike", 12, "s1" if k % 2 else "muted", w=600 if k % 2 else 400)]
    o += [text(W/2, 383, "The dot is the braid's axis. Known to sailors as Turk's heads. B2074, plate_braids.py; compared with no data; 0 of 19", 10, "muted"), '</svg>']; print("\n".join(o))
