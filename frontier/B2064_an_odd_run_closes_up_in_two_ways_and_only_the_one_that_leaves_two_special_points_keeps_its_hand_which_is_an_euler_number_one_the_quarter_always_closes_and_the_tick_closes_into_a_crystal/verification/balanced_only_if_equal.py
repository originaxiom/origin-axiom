"""The SM seat's statement (WHAT_THE_CUSP_CARRIES_OFF, harvest row 2192) by main's own few lines, exact; no data. Hands s on the ten and the five-bar of SU(5), whatever field of the group lies along the run: the four commuting charges are always left, and the sum of s x charge^3 vanishes for all of them only if all fifteen hands are equal."""
import itertools
from fractions import Fraction as Q
S = [tuple(int(k in c) for k in range(5)) for c in itertools.combinations(range(5), 2)] + [tuple(-int(k == i) for k in range(5)) for i in range(5)]           # weights on five angles with sum 0
def cubic(w):                                                        # w(q)^3 as a polynomial in q1..q4, q5 = -(q1 + .. + q4)
    v = [w[i] - w[4] for i in range(4)]; return [v[i]*v[j]*v[k] for i, j, k in itertools.product(range(4), repeat=3)]
rows = [list(r) for r in zip(*[cubic(w) for w in S])]
def nullity(M):
    M = [[Q(x) for x in r] for r in M]; r = 0; piv = []
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; M[r] = [x / M[r][c] for x in M[r]]; piv.append(c)
        for i in range(len(M)):
            if i != r and M[i][c]: f = M[i][c]; M[i] = [x - f*y for x, y in zip(M[i], M[r])]
        r += 1
    free = [c for c in range(len(M[0])) if c not in piv]; return r, [[-M[piv.index(c)][f] if c in piv else Q(int(c == f)) for c in range(len(M[0]))] for f in free]
r, N = nullity(rows); print('fifteen states: rank %d, hands without an anomaly: %s' % (r, [[int(x) for x in v] for v in N])); print('and then the condition with gravity holds too:', all(sum(sum(w[i] - w[4] for w in S if True) for _ in (0,)) == 0 for i in range(4)))
