"""M137 (sm3): cube turned by a quarter, the common point, axis n = 2, 6, 10. Every pair of turns of E8 at the two points that leaves the
three known forces and closes: is any net matter free of anomalies along the whole torus of E8? Roots of E8 under SU(5) x SU(5)."""
import numpy as np
from itertools import combinations, combinations_with_replacement as cwr, product
rng = np.random.default_rng(137)
W = []                                             # half of the 240 roots, as weights (A_1..5 ; B_1..5)
def w(a, b):
    v = np.zeros(10, int)
    for i, s in a: v[i] += s
    for i, s in b: v[5 + i] += s
    W.append(v)
for i, j in combinations(range(5), 2):
    for k in range(5): w([(i, 1), (j, 1)], [(k, 1)])
for i in range(5):
    for j, k in combinations(range(5), 2): w([(i, -1)], [(j, 1), (k, 1)])
for i, j in combinations(range(5), 2): w([(i, 1), (j, -1)], []); w([], [(i, 1), (j, -1)])
W = np.array(W); assert len(W) == 120
C = rng.integers(-9, 10, (6, 10)); C[:, 4] = -C[:, :4].sum(1); C[:, 9] = -C[:, 5:9].sum(1)
X = W @ C.T; lin, cub = X, X ** 3
Yw = np.array([-2, -2, -2, 3, 3])
for n in (2, 6, 10):
    d = 2 * n; D = 5 * d                            # phases in 1/D; hypercharge asks for fifths of 1/d
    g = np.arange(D) / D
    f = np.where((g > 1/8) & (g < 3/8), 1, 0) - np.where((g > 5/8) & (g < 7/8), 1, 0)
    tot = free = 0; ex = None; N3 = 0; halves = list(product((0, n), repeat=5))
    for u in cwr(range(n), 5):
        rows = []
        for h in halves:
            v = np.array([a + c for a, c in zip(u, h)]); s = (-v.sum())
            t = np.concatenate([Yw * (-s), 5 * v + s])         # phi = -s/5 in 1/d; Q = v
            assert t[5:].sum() == 0
            rows.append(f[(W @ t) % D])
        R = np.array(rows); L, K = R @ lin, R @ cub
        # pairs whose sums add to nothing on all six circles
        for i in range(32):
            S = np.abs(L + L[i]).sum(1) + np.abs(K + K[i]).sum(1); M = np.abs(R + R[i]).sum(1) > 0
            tot += M.sum(); ok = (S == 0) & M; free += ok.sum()
            if ok.any() and ex is None: j = int(np.where(ok)[0][0]); ex = (u, halves[i], halves[j], R[i] + R[j])
    print(f"axis {n}: pairs of turns with net matter {tot}, free of anomalies {free}", "" if ex is None else ex[:3])
# the test can say yes: one ten and one fivebar, on circles of the force alone
R = np.zeros(120, int)
for r, v in enumerate(W):
    if v[:5].sum() == 2 and v[5] == 1: R[r] = 1
    if v[:5].sum() == -1 and v[5] == v[6] == 1: R[r] = 1
X = W[:, :5] @ C[:, :5].T
print("the same sums for one ten and one fivebar, the force alone:", R.sum(), "states,", (R @ X).tolist(), (R @ X ** 3).tolist())
