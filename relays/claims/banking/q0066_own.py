#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0066: an own recomputation of the parts of the card its definitions fix, sharing
nothing with the producer's code.
  T the orbit O_{3^k} of (3, 3, 3) under L, R and their inverses for k = 3..7, against 8 * 3^(2k - 4); G_k = <L, R> as a
    permutation group on it, its order by Schreier-Sims (sympy) for k = 3..5, the step ranks log_3(|G_k| / |G_{k-1}|).
  C C = R^-1 L on O_729: its order, fixed points and cycles; the C-neutral dimension (the number of cycles) and each
    charged sector's (the number of 3-cycles).
  F the six-move sum W on O_243 restricted to the orthogonal complement of the functions pulled back from O_81: its
    largest eigenvalue, against 5.67208641029 and mod 81's 2 sqrt(5 + 4 cos(pi/9)).
    python3 relays/claims/banking/q0066_own.py                 the decisive run
    python3 relays/claims/banking/q0066_own.py --plant-c       the failing control: C = R L in place of R^-1 L
Exit 0 when every recomputed value comes out as the card states; 1 otherwise."""
import sys
from collections import deque
import numpy as np
from sympy.combinatorics import Permutation, PermutationGroup

ARGS = sys.argv[1:]
if ARGS not in ([], ["--plant-c"]):
    print("usage: no argument, or --plant-c"); sys.exit(2)
PLANT = ARGS == ["--plant-c"]
ok = True
def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got))
    if not good:
        ok = False


def mv(n):
    return dict(L=lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % n), R=lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % n),
                Li=lambda v: (v[0], (v[0] * v[1] - v[2]) % n, v[1]), Ri=lambda v: ((v[0] * v[1] - v[2]) % n, v[1], v[0]),
                X=lambda v: (v[1], (v[1] * v[2] - v[0]) % n, v[2]), Xi=lambda v: ((v[0] * v[2] - v[1]) % n, v[0], v[2]))


def orbit(n):
    m = mv(n); seen = {(3, 3, 3)}; q = deque([(3, 3, 3)])
    while q:
        v = q.popleft()
        for k in ("L", "R", "Li", "Ri"):
            u = m[k](v)
            if u not in seen:
                seen.add(u); q.append(u)
    return sorted(seen)

sizes, orders = {}, {}
for k in range(3, 8):
    n = 3 ** k
    O = orbit(n); sizes[k] = len(O)
    if k <= 5:
        ix = {v: i for i, v in enumerate(O)}; m = mv(n)
        G = PermutationGroup([Permutation([ix[m["L"](v)] for v in O]), Permutation([ix[m["R"](v)] for v in O])])
        orders[k] = int(G.order())
ranks = {}
for k in (4, 5):
    r, q = orders[k] // orders[k - 1], 0
    while r % 3 == 0:
        r //= 3; q += 1
    ranks[k] = (q, r == 1)
orders2 = {k: orders[k] for k in orders}
show("T orbit sizes for k = 3..7 against 8 * 3^(2k - 4); |G_k| for k = 3..5; step ranks at k = 4, 5 (log_3 of the ratio, "
     "and the ratio a power of 3)", (sizes, orders2, ranks),
     all(sizes[k] == 8 * 3 ** (2 * k - 4) for k in sizes) and orders2 == {3: 216, 4: 1944, 5: 52488} and
     ranks == {4: (2, True), 5: (3, True)})

# C = R^-1 L on O_729
n = 729
O = orbit(n); ix = {v: i for i, v in enumerate(O)}; m = mv(n)
Cp = [ix[(m["R"] if PLANT else m["Ri"])(m["L"](v))] for v in O]
seen, cyc = [False] * len(O), []
for i in range(len(O)):
    if seen[i]:
        continue
    j, l = i, 0
    while not seen[j]:
        seen[j] = True; j = Cp[j]; l += 1
    cyc.append(l)
from collections import Counter
cc = Counter(cyc)
neutral, charged = len(cyc), cc.get(3, 0)
show("C = R^-1 L on O_729: points, cycle lengths, C-neutral dimension, each charged sector's dimension",
     (len(O), dict(sorted(cc.items())), neutral, charged), set(cc) <= {1, 3} and (neutral, charged) == (17498, 17495))

# the mod-81 freeze at mod 243
n = 243
O = orbit(n); ix = {v: i for i, v in enumerate(O)}; m = mv(n)
N = len(O)
W = np.zeros((N, N))
for v in O:
    for k in ("L", "R", "Li", "Ri", "X", "Xi"):
        W[ix[m[k](v)], ix[v]] += 1
fib = {}
for v in O:
    fib.setdefault(tuple(c % 81 for c in v), []).append(ix[v])
B = np.zeros((N, len(fib)))
for c, idxs in enumerate(fib.values()):
    B[idxs, c] = 1 / np.sqrt(len(idxs))
Pc = np.eye(N) - B @ B.T
ev = np.linalg.eigvalsh(Pc @ W @ Pc)
new_top = float(ev.max())
ceil81 = 2 * np.sqrt(5 + 4 * np.cos(np.pi / 9))
pres = np.abs(W @ B - B @ (B.T @ W @ B)).max()
show("F mod 243: points, fibres over O_81, W keeps the pulled-back functions (residual); the new fibre's largest "
     "eigenvalue against 5.67208641029; below mod 81's 2 sqrt(5 + 4 cos(pi/9)) = %.11f" % ceil81,
     (N, len(fib), "%.1e" % pres, "%.11f" % new_top, bool(new_top < ceil81)),
     N == 5832 and len(fib) == 648 and pres < 1e-12 and abs(new_top - 5.67208641029) < 1e-10 and new_top < ceil81)
sys.exit(0 if ok else 1)
