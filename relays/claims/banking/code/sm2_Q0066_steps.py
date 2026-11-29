#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0066's checkable parts: d_3..d_5, the top non-trivial W_6 eigenvalue against 2 sqrt(5 + 4 cos(pi/M))
at M = 3, 9, 5, 25, 7, and the k = 6 neutral and charged dimensions. numpy, sympy and the standard library.

    python3 relays/claims/banking/code/sm2_Q0066_steps.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0066_steps.py --control  # cos(pi/(M+1)) in place of cos(pi/M): the eigenvalues must miss
"""
import math, sys
import numpy as np
from sympy.combinatorics import Permutation, PermutationGroup
CONTROL = "--control" in sys.argv
def mv(N):
    return [lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N), lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N),
            lambda v: (v[0], (v[0] * v[1] - v[2]) % N, v[1]), lambda v: ((v[0] * v[1] - v[2]) % N, v[1], v[0]),
            lambda v: (v[1], (v[1] * v[2] - v[0]) % N, v[2]), lambda v: ((v[0] * v[2] - v[1]) % N, v[0], v[2])]
def orbit(N, s, moves):
    O = {s}; st = [s]
    while st:
        v = st.pop()
        for m in moves:
            u = m(v)
            if u not in O: O.add(u); st.append(u)
    return sorted(O)
ords = {}
for k in (3, 4, 5):
    N = 3 ** k; M4 = mv(N)[:4]; O = orbit(N, (3, 3, 3), M4); ix = {v: i for i, v in enumerate(O)}
    ords[k] = PermutationGroup([Permutation([ix[M4[0](v)] for v in O]), Permutation([ix[M4[1](v)] for v in O])]).order()
d = [round(math.log(ords[3] / 24, 3)), round(math.log(ords[4] / ords[3], 3)), round(math.log(ords[5] / ords[4], 3))]
print("DECISIVE: d_3, d_4, d_5 = %s" % d)
worst = 0.0
for p, k, M in ((3, 3, 3), (3, 4, 9), (5, 3, 5), (5, 4, 25), (7, 3, 7)):
    N = p ** k
    import itertools
    a = range(0, N, p)
    pts = {v for v in itertools.product(a, repeat=3) if (v[0] ** 2 + v[1] ** 2 + v[2] ** 2 - v[0] * v[1] * v[2]) % N == 0}
    best, rest = None, set(pts)
    while rest:
        s = rest.pop(); O = set(orbit(N, s, mv(N)[:4])); rest -= O
        if best is None or len(O) > len(best): best = O
    O = sorted(best); ix = {v: i for i, v in enumerate(O)}; n = len(O)
    A = np.zeros((n, n))
    for v in O:
        for m in mv(N): A[ix[m(v)], ix[v]] += 1
    r = max(x for x in np.linalg.eigvalsh(A) if x < 6 - 1e-9)
    worst = max(worst, abs(r - 2 * math.sqrt(5 + 4 * math.cos(math.pi / ((M + 1) if CONTROL else M)))))
print("DECISIVE: top non-trivial W_6 eigenvalue against 2 sqrt(5 + 4 cos(pi/M)), M = 3, 9, 5, 25, 7: worst difference %.1e" % worst)
O6 = orbit(729, (3, 3, 3), mv(729)[:4]); fix = sum(1 for v in O6 if (v[1], v[2], v[0]) == v)
dims = [(len(O6) + 2 * fix) // 3, (len(O6) - fix) // 3]
print("DECISIVE: k = 6: orbit %d, fixed points of C %d, C-neutral and C-charged (each) dimensions %s" % (len(O6), fix, dims))
print("NOT COMPUTED: d_6..d_9, the Clifford commutators, X_omega's norms and quartics, the overlap ceilings")
ok = d == [2, 2, 3] and worst < 1e-9 and dims == [17498, 17495]
print("RESULT: the checkable parts %s; the card is not decidable as filed" % ("hold" if ok and not CONTROL else "do not come out"))
sys.exit(0 if ok and not CONTROL else 1)
