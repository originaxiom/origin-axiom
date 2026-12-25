"""own lines: three ticks, a sign on the records (the one that the half-turn about 1 keeps); three waves on each side of the split; the volume's coupling  N(K1,K2,K3) = sum e_ijk K1^i ^ K2^j ^ K3^k, integrated."""
import itertools
import numpy as np
def perm(p): return 0 if len(set(p)) < 3 else int(np.linalg.det(np.eye(3)[list(p)]).round())
un = [((i,), i) for i in range(3)]                       # dx_i along i: u, d, e
tw = [((1,), 2), ((2,), 1), ((0, 1, 2), 0)]               # dx2 along 3, dx3 along 2, the volume along 1: Q, L, the weak doublet of the five
def N(a, b, c):
    f = a[0] + b[0] + c[0]
    return 0 if len(f) != 3 else perm(f)*perm((a[1], b[1], c[1]))
T = np.array([[[N(q, u, h) for h in tw] for u in un] for q in tw]); print('N(Q_a, u_b, H_c), not nothing:', [(a, b, c, int(T[a, b, c])) for a, b, c in np.argwhere(T)])
rng = np.random.default_rng(0)
for _ in range(3):
    h = rng.normal(size=3) + 1j*rng.normal(size=3); Y = T @ h; s = np.linalg.svd(Y)[1]; print('strengths for a scalar anywhere among its three waves:', np.round(s, 4), ' the length of its first two parts:', round(float(np.linalg.norm(h[:2])), 4))
S = np.array([[[N(a, b, c) for c in un] for b in un] for a in un]); print('without the sign (the half-turn), a scalar (h1, h2, h3): matrix', (S @ np.array([1, 10, 100])).tolist())
