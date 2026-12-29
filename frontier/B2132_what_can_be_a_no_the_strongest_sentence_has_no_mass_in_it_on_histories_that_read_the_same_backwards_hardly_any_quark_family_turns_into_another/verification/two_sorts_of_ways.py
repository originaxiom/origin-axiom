"""B2132: the middle pair for every history.  What makes its two weights is one exchange of the force; sm2 (row 2563) has nine tenths of it on one leg, that of the constant wave, by the ways round.
Here: how strongly a way that carries no sign, and one that does, counts there for d and for e, from SU(5)'s own matrices, exactly.   python3 two_sorts_of_ways.py"""
import itertools
from fractions import Fraction as Q
N, SIGN = 5, (1, 1, 1, -1, -1)
def act_ten(E):
    """a matrix on five letters, on pairs of letters"""
    P = list(itertools.combinations(range(N), 2)); at = {p: i for i, p in enumerate(P)}; M = [[Q(0)] * 10 for _ in range(10)]
    for (a, b), j in at.items():
        for c in range(N):
            for x, y, v in ((c, b, E[c][a]), (a, c, E[c][b])):
                if v and x != y: M[at[tuple(sorted((x, y)))]][j] += v if x < y else -v
    return M
def unit(i, j, v=Q(1)): return [[v if (r, c) == (i, j) else Q(0) for c in range(N)] for r in range(N)]
def mul(A, B): n = len(A); return [[sum((A[i][k] * B[k][j] for k in range(n) if A[i][k]), Q(0)) for j in range(n)] for i in range(n)]
def strength(rep, state, carries):
    """the sum of T T over the force's fields that carry the sign or do not, on one state; trace 1/2: E_ij E_ji / 2 for i unlike j, and the diagonal ones"""
    tot = Q(0)
    for i in range(N):
        for j in range(N):
            if i != j and (SIGN[i] != SIGN[j]) == carries: tot += mul(rep(unit(i, j)), rep(unit(j, i)))[state][state] / 2
    if not carries:                                                                     # four diagonal ones: H = sum over i of e_i e_i / 2 less the trace part / 10
        d = [rep(unit(i, i))[state][state] for i in range(N)]; tot += sum(x * x for x in d) / 2 - sum(d)**2 / 10
    return tot
bar = lambda E: [[-E[j][i] for j in range(N)] for i in range(N)]
TEN = list(itertools.combinations(range(N), 2))
def ratio(x, d, e): return (d[0] + d[1] * x) / (e[0] + e[1] * x)
if __name__ == "__main__":
    d0, d1 = strength(bar, 0, False), strength(bar, 0, True); e0, e1 = strength(act_ten, TEN.index((3, 4)), False), strength(act_ten, TEN.index((3, 4)), True)
    print("on the leg of the constant wave, fields without the sign and with it: d %s, %s; e %s, %s" % (d0, d1, e0, e1))
    d, e = (d0 + d1, d0 - d1), (e0 + e1, e0 - e1)
    print("so a way without the sign counts %s for d and %s for e, the whole strength of each; a way with it %s and %s" % (d[0], e[0], d[1], e[1]))
    print("the middle d-kind over the middle e-kind, on this leg: (%s + %s x) / (%s + %s x), x = what the ways with the sign bring over what the others bring" % (d[0], d[1], e[0], e[1]))
    print("   no way with the sign: %s;  x from nought down to without end: from %s through nought to %s" % (ratio(Q(0), d, e), ratio(Q(0), d, e), d[1] / e[1]))
    print("   alike at x = %s, and alike but for the sign at x = %s; between the two d is the heavier" % ((e[0] - d[0]) / (d[1] - e[1]), -(e[0] + d[0]) / (d[1] + e[1])))
    for name, cd, ce in (("L F L F L F F F, 01", 6.0, 12.9), ("F F F F F L, 11", 3.4, 10.0), ("L F L F F F F, 01", 1.8, 6.5)):
        r = cd / ce; x = [(float(e[0]) * s * r - float(d[0])) / (float(d[1]) - float(e[1]) * s * r) for s in (1, -1)]; print("   %-20s whole number %.2f; if this leg were all: x = %.2f (or %.1f)" % (name, r, *x))
