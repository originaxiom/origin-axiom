"""P-1000: every odd ring, every number of letters, every phase that the ring keeps.  What is common and what is rare?  Exact, no data, no length."""
import itertools, math
from collections import Counter
from fractions import Fraction as Q
def phases(A):
    """phases on two records kept by [[a, b], [c, d]] with det -1: the pairs (p, q) modulo one with p A = p"""
    (a, b), (c, d) = A; n = abs((a - 1) * (d - 1) - b * c); return [(Q(p, n), Q(q, n)) for p in range(n) for q in range(n) if ((a - 1) * p + c * q) % n == 0 and (b * p + (d - 1) * q) % n == 0]
def rings(tmax):
    """one ring for each closed run of adds and exchanges with det -1 and odd trace: by the runs of adds m1, ..., mk between exchanges, k odd, up to turning round and up to reading backwards"""
    seen = {}
    def grow(ms, A):
        if len(ms) % 2 == 1:
            t = A[0][0] + A[1][1]
            if t % 2 == 1 and t <= tmax:
                key = min(min(tuple(w[i:] + w[:i]) for i in range(len(w))) for w in (list(ms), list(ms)[::-1])); seen.setdefault(key, (t, A))
        for m in range(1, tmax + 1):
            B = ((A[0][1], A[0][0] + m * A[0][1]), (A[1][1], A[1][0] + m * A[1][1]))            # times [[0, 1], [1, m]]
            if B[1][1] <= tmax: grow(ms + (m,), B)
    grow((), ((1, 0), (0, 1))); return seen
def partings(N, order):
    """ways to give N letters phases k/order that multiply to one, by the sizes of the groups, and whether a plain scalar in the letters is light in one group alone"""
    out = Counter()
    for c in itertools.combinations_with_replacement(range(order), N):
        if sum(c) % order == 0:
            n = Counter(c); ways = math.factorial(N) // math.prod(math.factorial(v) for v in n.values()); out[(tuple(sorted(n.values(), reverse=True)), n.get(0, 0))] += ways
    return out
if __name__ == "__main__":
    R = rings(15); print("odd rings with an odd trace up to 15:", len(R)); by = Counter(t for t, _ in R.values()); print("   how many of each trace:", dict(sorted(by.items())))
    ok = all(len(phases(A)) == t for t, A in R.values()); cyc = Counter(max((math.lcm(p.denominator, q.denominator) for p, q in phases(A))) == t for t, A in R.values()); print("   phases kept are as many as the trace, on all:", ok, "| as one cycle:", dict(cyc))
    print("   with a cube root to give:", sum(t % 3 == 0 for t, _ in R.values()), "of", len(R), "; the shortest:", min((sum(k) + len(k), k, t) for k, (t, _) in R.items() if t % 3 == 0))
    for o in (3, 5, 7, 9, 11, 15):
        P = partings(5, o); tot = sum(P.values()); known = sum(v for (g, q), v in P.items() if g == (3, 2)); alone = {("%d with none" % q, g): v for (g, q), v in P.items() if q and len(g) == 2}
        print("five letters, phases of order %2d: %5d ways; three and two %4d (%.3f); most frequent %s; two groups, one with no phase: %s" % (o, tot, known, known / tot, max(((sum(v for (g, q), v in P.items() if g == G), G) for G in {g for g, _ in P}))[1], alone))
    print("which N letters can be parted into two groups, one with no phase, by a phase of order 3, 5, 7, 9 that the rest carry alike (sizes: rest and none):")
    for N in range(3, 10): print("   N =", N, {o: sorted({(N - q, q) for (g, q), v in partings(N, o).items() if q and len(g) == 2}) for o in (3, 5, 7, 9)})
