"""What becomes of a meeting at a special place when a path is moved a little (EXPECT.md, the thing that the question does not ask).
Near a place with turns K each path has as many lifts as K has turns; a meeting is a pair of lifts, and pairs that a turn takes to each other are one.
1. In the plane near the place, in fractions, for K of order 1, 2, 4 and 6.   2. With closed histories themselves: (3) against long words that come near (1, 3, 2) again and again.
python3 moved_a_little.py            --control: the moved path is not mirrored along with its place"""
import itertools, math, random, sys
from fractions import Fraction as F
BAD = "--control" in sys.argv; rnd = random.Random(5); act = lambda k, v: (k[0] * v[0] + k[1] * v[1], k[2] * v[0] + k[3] * v[1]); mul = lambda A, B: (A[0] * B[0] + A[1] * B[2], A[0] * B[1] + A[1] * B[3], A[2] * B[0] + A[3] * B[2], A[2] * B[1] + A[3] * B[3])
def closed(gens):
    G = {(1, 0, 0, 1)}
    while True:
        N = G | {mul(a, b) for a in G for b in gens}
        if N == G: return sorted(G)
        G = N
KS = [("no turn", closed([])), ("a mirror", closed([(1, 0, 0, -1)])), ("two mirrors", closed([(1, 0, 0, -1), (-1, 0, 0, 1)])), ("three mirrors", closed([(0, 1, 1, 0), (0, -1, 1, -1)]))]
def cross(P, u, Q, v): D = u[0] * v[1] - u[1] * v[0]; t = ((Q[0] - P[0]) * v[1] - (Q[1] - P[1]) * v[0]) / F(D); return (P[0] + t * u[0], P[1] + t * u[1])
on = lambda R, w, z, y: (z[0] - R[0]) * w[1] == (z[1] - R[1]) * w[0] and y[0] * w[1] == y[1] * w[0]; E1 = (1, 0, 0, 1)
for name, K in KS:
    res, square = set(), 0
    for _ in range(200):
        r = lambda: F(rnd.randint(-999, 999) * 2 + 1, 2000); u, v, P, Q = (r(), r()), (r(), r()), (r() / 99, r() / 99), (r() / 99, r() / 99)
        if any(act(k, u)[0] * v[1] == act(k, u)[1] * v[0] for k in K): continue
        if any(on(R, w, act(k, R), act(k, w)) for k in K if k != E1 for R, w in ((P, u), (Q, v))): square += 1; continue      # a path square to a mirror comes back on itself: its meetings are two by two at one place, at two moments
        at = []                                                                                       # the meetings of the moved paths, one for each pair of lifts
        for a, b in itertools.product(K, K): at.append(cross(act(a, P), act(a, u), act((1, 0, 0, 1) if BAD else b, Q), act(b, v)))
        classes = {min(act(k, z) for k in K) for z in at}; ordinary = all(act(k, z) != z for z in at for k in K if k != (1, 0, 0, 1)); res.add((len(classes), ordinary))
    print("%-14s %d turns, %d ways to compare at the place itself | moved a little: %s" % (name, len(K), len(K), ", ".join("%d meetings, each at an ordinary place: %s" % x for x in sorted(res)) + (" (%d draw left out: a path square to a mirror)" % square if square else "")))
if not BAD:
    def word(w):
        M = (1, 0, 0, 1)
        for t in w: M = mul(M, (t, 1, 1, 0))
        return M
    ends = lambda M: (lambda a, b, c, d: (lambda r: ((a - d + r) / (2 * c), (a - d - r) / (2 * c)))(math.sqrt((d - a) ** 2 + 4 * b * c)))(*M)
    def drawn(M): x, y = ends(M); return (x, y) if abs(M[2] * x + M[3]) > abs(M[2] * y + M[3]) else (y, x)       # (the end that draws, the other)
    def meet(e, f):
        m1, m2, r1, r2 = (e[0] + e[1]) / 2, (f[0] + f[1]) / 2, abs(e[0] - e[1]) / 2, abs(f[0] - f[1]) / 2
        if m1 == m2: return None
        x = (r1 ** 2 - r2 ** 2 - m1 ** 2 + m2 ** 2) / (2 * (m2 - m1)); y2 = r1 ** 2 - (x - m1) ** 2
        if y2 <= 0: return None
        y = math.sqrt(y2); way = lambda e, m: (lambda s: (s * y, -s * (x - m)))(1 if e[0] > e[1] else -1); u, v = way(e, m1), way(f, m2); return x, y, math.degrees(math.acos(max(-1, min(1, (u[0] * v[0] + u[1] * v[1]) / math.hypot(*u) / math.hypot(*v)))))
    far = lambda z, w: math.acosh(1 + ((z[0] - w[0]) ** 2 + (z[1] - w[1]) ** 2) / (2 * z[1] * w[1])); q = (-.2, .6); mob = lambda g, x: (g[0] * x + g[1]) / (g[2] * x + g[3]); g0, s = (0, 1, -1, 2), (1, 0, -1, -1)
    A = tuple(mob(g0, x) for x in drawn(word((3,)))); legs = [A, tuple(mob(s, x) for x in A)]
    print("\n(3) against (1,3,2) at the place itself: two ways, angles %s" % " and ".join("%.2f" % meet(a, drawn(word((1, 3, 2))))[2] for a in legs))
    for dep in ((1, 2), (4,), (1, 1, 2)):
        for n in (3, 5):
            w = (1, 3, 2) * n + dep; best = None
            for j in range(0, 3 * n, 3):
                B = drawn(word(w[j:] + w[:j])); ms = [meet(a, B) for a in legs]
                if None in ms: continue
                d = max(far(m, q) for m in ms)
                if best is None or d < best[0]: best = (d, ms)
            on_ = [abs((m[0] + 1) ** 2 + m[1] ** 2 - 1) < 1e-12 for m in best[1]]                      # the mirror is the circle of radius 1 about - 1
            print("(3) against (1,3,2) %d times and then %s, where it comes nearest: %s" % (n, str(dep).replace(" ", ""), "through the place itself, two ways, angles %.2f and %.2f" % (best[1][0][2], best[1][1][2]) if all(on_) else "two meetings at two ordinary places, %.1e and %.1e away, angles %.2f and %.2f" % (far(best[1][0], q), far(best[1][1], q), best[1][0][2], best[1][1][2])))
