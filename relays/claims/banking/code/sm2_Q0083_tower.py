#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0083's checkable parts (the refiling of Q0066): the step ranks at k = 3, 4, 5 from the group orders;
the mod-729 neutral and charged dimensions; the W_6 law 2 sqrt(5 + 4 cos(pi/M)) at the card's seeds; the top W_6 eigenvalue on O_243
orthogonal to the O_81 pullbacks; and the arithmetic of the ceilings. numpy, sympy, the standard library.

    python3 relays/claims/banking/code/sm2_Q0083_tower.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0083_tower.py --control  # cos(pi/(M+1)) in place of cos(pi/M): the law must miss
"""
import math, sys
import numpy as np
from sympy.combinatorics import Permutation, PermutationGroup
CONTROL = "--control" in sys.argv
def moves(N):
    L = lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N); R = lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N)
    Li = lambda v: (v[0], (v[0] * v[1] - v[2]) % N, v[1]); Ri = lambda v: ((v[0] * v[1] - v[2]) % N, v[1], v[0])
    X = lambda v: (v[1], (v[1] * v[2] - v[0]) % N, v[2]); Xi = lambda v: ((v[0] * v[2] - v[1]) % N, v[0], v[2])   # X = C L C^-1
    C = lambda v: (v[1], v[2], v[0])
    return [L, R, Li, Ri, X, Xi], C
def orbit(N, s, withC=False):
    six, C = moves(N); gens = six[:4] + ([C] if withC else [])
    O = {s}; st = [s]
    while st:
        v = st.pop()
        for g in gens:
            u = g(v)
            if u not in O: O.add(u); st.append(u)
    return sorted(O)
def W6(N, O):
    six, _ = moves(N); ix = {v: i for i, v in enumerate(O)}
    A = np.zeros((len(O), len(O)))
    for v in O:
        for g in six: A[ix[g(v)], ix[v]] += 1
    return A
# step ranks
orders = {}
for k in (2, 3, 4, 5):
    N = 3 ** k; O = orbit(N, (3, 3, 3)); ix = {v: i for i, v in enumerate(O)}; six, _ = moves(N)
    orders[k] = PermutationGroup([Permutation([ix[six[0](v)] for v in O]), Permutation([ix[six[1](v)] for v in O])]).order()
steps = [round(math.log(orders[k] / orders[k - 1], 3)) for k in (3, 4, 5)]
print("DECISIVE: |G_k| = %s for k = 2..5; step F_3-ranks at k = 3, 4, 5: %s; |G_5| = 24 * 3^%d" % ([orders[k] for k in (2, 3, 4, 5)], steps,
      round(math.log(orders[5] / 24, 3))))
ok = steps == [2, 2, 3] and orders[2] == 24
O6 = orbit(729, (3, 3, 3)); fix = sum(1 for v in O6 if v[0] == v[1] == v[2])
dims = [(len(O6) + 2 * fix) // 3, (len(O6) - fix) // 3]
print("DECISIVE: mod 729: orbit %d = 8 * 3^8: %s, fixed points of C %d, neutral and charged dimensions %s" % (len(O6), len(O6) == 8 * 3 ** 8, fix, dims))
ok &= dims == [17498, 17495]
# the W_6 law at the card's seeds
r5 = next(r for r in range(25) if (r * r + 1) % 25 == 0); r5b = next(r for r in range(125) if (r * r + 1) % 125 == 0 and r % 25 == r5)
r7 = next(r for r in range(49) if (r * r - 14 * r + 5) % 49 == 0)
seeds = [(27, (3, 3, 3), 3), (81, (3, 3, 3), 9), (125, (0, 5, 5 * r5), 5), (625, (0, 5, 5 * r5b), 25), (343, (7, 14, 7 * r7), 7)]
worst = 0.0; rows = []
for N, s, M in seeds:
    O = orbit(N, s, withC=True)
    assert all((v[0] ** 2 + v[1] ** 2 + v[2] ** 2 - v[0] * v[1] * v[2]) % N == 0 for v in O[:50])
    ev = np.linalg.eigvalsh(W6(N, O))
    top = max(e for e in ev if e < 6 - 1e-9)
    want = 2 * math.sqrt(5 + 4 * math.cos(math.pi / ((M + 1) if CONTROL else M)))
    worst = max(worst, abs(top - want)); rows.append((N, s, len(O), round(top, 9)))
print("DECISIVE: W_6 top non-trivial eigenvalue against 2 sqrt(5 + 4 cos(pi/M)) at (N, seed, orbit, value) %s: worst difference %.1e"
      % (rows, worst))
ok &= worst < 1e-8
# O_243 orthogonal to the O_81 pullbacks
O5 = orbit(243, (3, 3, 3)); O4 = orbit(81, (3, 3, 3)); i4 = {v: i for i, v in enumerate(O4)}
red = np.array([i4[tuple(t % 81 for t in v)] for v in O5])
Pb = np.zeros((len(O5), len(O4)))
Pb[np.arange(len(O5)), red] = 1
Pb /= np.sqrt(Pb.sum(axis=0))
A = W6(243, O5)
Pi = np.eye(len(O5)) - Pb @ Pb.T
ev = np.linalg.eigvalsh(Pi @ A @ Pi)
new_top = max(ev)
old = np.linalg.eigvalsh(W6(81, O4)); old_top = max(e for e in old if e < 6 - 1e-9)
print("DECISIVE: top W_6 eigenvalue on O_243 orthogonal to the O_81 pullbacks %.11f; top non-trivial on O_81 %.11f; below: %s"
      % (new_top, old_top, new_top < old_top))
ok &= abs(new_top - 5.67208641029) < 1e-9 and abs(old_top - 5.91904400495) < 1e-9
g4 = [8.08975049689, 50.2550205917, 55.1418456777]
collar = math.exp(math.pi * (math.sqrt(13) - 1) / math.sqrt(3))
print("DECISIVE: arithmetic against the card's printed values: g_4,+(2)/g_4,+(0) = %.11f (card 6.81626033638), exp(pi (sqrt 13 - 1)/sqrt 3) "
      "= %.9f (card 112.837333528), 8 pi^2/sqrt 3 = %.10f (card 45.5857500686); the ceilings 10 and 150 hold either way: %s"
      % (g4[2] / g4[0], collar, 8 * math.pi ** 2 / math.sqrt(3), g4[2] / g4[0] < 10 and collar < 150))
print("NOT COMPUTED: the step ranks 7, 7, 7, 12 at k = 6..9 and the Hensel-jet recipe, the Clifford spans for m = 4..9, the 2I leaf "
      "counts [4920, 4920, 4560], and the X_omega Dolbeault integrals (8 pi^2/sqrt 3, the g_4 values, ||Psi_0||/||Psi_1||)")
print("RESULT: the checkable parts %s; the card is not decidable by me in full" % ("hold" if ok and not CONTROL else "do not come out"))
sys.exit(0 if ok and not CONTROL else 1)
