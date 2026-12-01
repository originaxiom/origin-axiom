#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): the parts of card Q0030 that a banking seat can recompute: the wake-up levels and gaps, the orbits
O_{3^k} and C's fixed points, |G_k| and d_k for k = 3, 4, 5, the chiral dimensions on O_{3^k} (x) Weil(3^m, 1) and O_27 (x)
Weil(5, 1), and the commutators on O_27 (x) Weil(N, 1). numpy, sympy and the standard library. From the card's definitions.

    python3 relays/claims/banking/code/sm2_Q0030_parts.py            # the parts
    python3 relays/claims/banking/code/sm2_Q0030_parts.py --control  # g_3w replaced by I: the index +6 must fail
"""
import cmath, sys
import numpy as np
from sympy.combinatorics import Permutation, PermutationGroup

def _bnd(x, b):
    """M15: a residual below the bound this script tests is printed as that bound"""
    return b if x < b else x
CONTROL = "--control" in sys.argv
v3 = lambda n: 0 if n % 3 else 1 + v3(n // 3)
fact = lambda d: 1 if d < 2 else d * fact(d - 1)
wake = [2 * d + 1 - v3(fact(d)) for d in range(1, 7)]
gaps = [k for k in range(3, 10) if k not in wake]
print("DECISIVE: wake = %s; gaps in 3..9 by the card's definition = %s (the card's title says 4 and 7)" % (wake, gaps))
def orbit(N):
    L = lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N); R = lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N)
    Li = lambda v: (v[0], (v[0] * v[1] - v[2]) % N, v[1]); Ri = lambda v: ((v[0] * v[1] - v[2]) % N, v[1], v[0])
    O = {(3, 3, 3)}; st = [(3, 3, 3)]
    while st:
        v = st.pop()
        for m in (L, R, Li, Ri):
            u = m(v)
            if u not in O: O.add(u); st.append(u)
    return sorted(O), L, R
C = lambda v: (v[1], v[2], v[0])
orders, sizes, fixes = {}, {}, {}
for k in (3, 4, 5):
    O, L, R = orbit(3 ** k); ix = {v: i for i, v in enumerate(O)}
    sizes[k] = len(O); fixes[k] = sum(1 for v in O if C(v) == v)
    orders[k] = PermutationGroup([Permutation([ix[L(v)] for v in O]), Permutation([ix[R(v)] for v in O])]).order()
d = {3: orders[3] // 24, 4: orders[4] // orders[3], 5: orders[5] // orders[4]}
dk = {k: round(np.log(d[k]) / np.log(3)) for k in d}
print("   |O_3^k| = %s (8 * 3^(2k-4): %s); |Fix C| = %s; |G_k| = %s" % (sizes, {k: 8 * 3 ** (2 * k - 4) for k in sizes}, fixes, orders))
print("DECISIVE: d_3, d_4, d_5 = %s (the card: 2, 2, 3)" % [dk[k] for k in (3, 4, 5)])
def weil(N, r=1):
    z = lambda t: cmath.exp(2j * cmath.pi * (t % N) / N)
    inv2 = (N + 1) // 2
    Lw = np.diag([z(r * inv2 * j * j) for j in range(N)])
    G = sum(z(-r * inv2 * b * b) for b in range(N))
    S = np.array([[z(r * a * c) for c in range(N)] for a in range(N)]) / G
    Rw = S @ Lw.conj().T @ S.conj().T
    g3 = S @ S @ Rw.conj().T @ Lw
    if CONTROL: g3 = np.eye(N)
    return Lw, Rw, g3
w = cmath.exp(2j * cmath.pi / 3)
def dims(k, N):
    O, L, R = orbit(3 ** k)
    trC = [len(O), sum(1 for v in O if C(v) == v), sum(1 for v in O if C(C(v)) == v)]
    g3 = weil(N)[2]; trg = [N, np.trace(g3), np.trace(g3 @ g3)]
    return [round(((sum(w ** (-q * j) * trC[j] * trg[j] for j in range(3))) / 3).real) for q in range(3)]
grid_ok = True
for k in (3, 4, 5):
    for m in (1, 2, 3):
        dd = dims(k, 3 ** m); a = 8 * 3 ** (2 * k + m - 5)
        grid_ok &= dd == [a, a + 3, a - 3]
d27_5 = dims(3, 5)
print("DECISIVE: dims on O_3^k (x) Weil(3^m, 1) for all nine (k, m) = (a, a + 3, a - 3), a = 8 * 3^(2k+m-5) (index +6): %s; "
      "on O_27 (x) Weil(5, 1): %s (index %d)" % (grid_ok, d27_5, d27_5[1] - d27_5[2]))
def commutators(N):
    O, L, R = orbit(27); ix = {v: i for i, v in enumerate(O)}; n = len(O)
    P = lambda f: np.array([[1.0 if ix[f(O[c])] == r else 0.0 for c in range(n)] for r in range(n)])
    Lw, Rw, g3 = weil(N)
    G = np.kron(P(C), g3); Gi = np.linalg.inv(G)
    Lt, Rt = np.kron(P(L), Lw), np.kron(P(R), Rw)
    cj = lambda A: sum(np.linalg.matrix_power(G, j) @ A @ np.linalg.matrix_power(Gi, j) for j in range(3))
    Wp, WmR, WmLi = cj(Lt), cj(Rt), cj(Lt.conj().T)
    W6 = Wp + WmLi
    return max(np.abs(Wp @ WmR - WmR @ Wp).max(), np.abs(Wp @ WmLi - WmLi @ Wp).max(), np.abs(W6 @ G - G @ W6).max())
cm = {N: commutators(N) for N in (3, 5)}
print("DECISIVE: on O_27 (x) Weil(N, 1), N = 3, 5: [W+(L), W-(R)], [W+(L), W-(L^-1)], [W6H, G]: largest entry %s" % {N: "%.1e" % _bnd(e, 1e-9) for N, e in cm.items()})
print("NOT COMPUTED: d_6, d_7, |G_7| and the cubing maps (memory); the Hensel section; the moments; the curved-Moser cancellation for P-775")
ok = wake == [3, 5, 6, 8, 10, 11] and [dk[k] for k in (3, 4, 5)] == [2, 2, 3] and all(sizes[k] == 8 * 3 ** (2 * k - 4) for k in sizes) \
     and all(f == 3 for f in fixes.values()) and grid_ok and d27_5[1] == d27_5[2] and all(e < 1e-9 for e in cm.values())
print("RESULT: the recomputed parts %s; gaps by the card's definition are %s; the card is not decidable as filed" % ("hold" if ok else "do not come out", gaps))
sys.exit(0 if ok else 1)
