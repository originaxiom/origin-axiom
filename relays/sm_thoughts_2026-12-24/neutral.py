"""Which mass terms (or walls, their limit) do the moves allow, for a field with spin in seven dimensions in the common point's doublet? Explicit matrices. No value is compared with a measured one. python3 neutral.py"""
import itertools
import numpy as np
s0, s1, s2, s3 = np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]); kr = lambda a, b, c: np.kron(a, np.kron(b, c))
G = [kr(s1, s0, s0), kr(s2, s0, s0), kr(s3, s1, s0), kr(s3, s2, s0), kr(s3, s3, s1), kr(s3, s3, s2), kr(s3, s3, s3)]                                                     # seven matrices that square to 1 and anticommute
assert all(np.allclose(G[a] @ G[b] + G[b] @ G[a], 2 * (a == b) * np.eye(8)) for a in range(7) for b in range(7))
spin = [G[a] @ G[b] / 2 for a in range(7) for b in range(a)]                                                                                                            # the rotations


def invariant(rep, form):
    """matrices X with rep^T X + X rep = 0 (form "T") or [rep, X] = 0 (form "1") for all rotations"""
    I = np.eye(8); rows = [np.kron(g.T, I) + np.kron(I, g.T) if form == "T" else np.kron(I, g) - np.kron(g.T, I) for g in rep]; _, s, vh = np.linalg.svd(np.vstack(rows)); return [v.conj().reshape(8, 8).T for v in vh[s < 1e-9]]


CC, ONE = invariant(spin, "T"), invariant(spin, "1"); C = CC[0] / np.abs(CC[0]).max(); print("rotations leave alone: psi^T C psi, forms %d, C^T = %+d C; psi-bar psi, forms %d" % (len(CC), 1 if np.allclose(C.T, C) else -1 if np.allclose(C.T, -C) else 0, len(ONE)))
eps = np.array([[0, 1], [-1, 0]]); print("in the doublet, with eps:  C x eps is antisymmetric, so the term is not 0 for a field with spin:", np.allclose(np.kron(C, eps).T, -np.kron(C, eps)))
rng = np.random.default_rng(902)
def su2(): q = rng.normal(size=4); q /= np.linalg.norm(q); return q[0] * s0 + 1j * (q[1] * s1 + q[2] * s2 + q[3] * s3)
for eta, nm in ((1j, "with the quarter (swap twice = 1)"), (1, "without it (swap twice = -1)")):
    maj = set()
    for _ in range(200):
        for g in G: T = np.kron(g, eta * su2()); M = np.kron(C, eps); x = T.T @ M @ T; maj.add(1 if np.allclose(x, M) else -1 if np.allclose(x, -M) else 0)
    print("%s: a turn of orientation takes psi^T C eps psi to %s times itself" % (nm, sorted(maj)))
# a term psi-bar A psi, A on the doublet: a mirror takes psi-bar psi to minus itself whatever the phase (odd dimension), so A must go to -A under u; which A are left alone by the fibre's quaternions as well?
Q8 = [1j * s1, 1j * s2]; rows = [np.kron(s0, u) - np.kron(u.T, s0) for u in Q8]; _, s, vh = np.linalg.svd(np.vstack(rows)); print("terms psi-bar A psi that the fibre keeps: A in a space of dimension %d (the multiples of 1), and 1 cannot go to -1: none is left" % int(np.sum(s < 1e-9)))
# SU(5): which pairs of the one, the five-bar and the ten hold a singlet? By the centre and by counting: the singlets in r x r'
wt = {"one": [(0,) * 5], "five-bar": [tuple(-int(i == k) for i in range(5)) for k in range(5)], "ten": [tuple(int(i in c) for i in range(5)) for c in itertools.combinations(range(5), 2)]}
def singlets(a, b):
    """Weyl's integration with exact characters on the torus: constant term of chi_a chi_b prod (1 - z_i / z_j), i < j, weights modulo (1,1,1,1,1)"""
    poly = {(0,) * 5: 1}
    for i, k in itertools.combinations(range(5), 2):
        new = dict(poly)
        for w, c in poly.items(): v = list(w); v[i] += 1; v[k] -= 1; v = tuple(v); new[v] = new.get(v, 0) - c
        poly = new
    t = 0
    for x, y in itertools.product(wt[a], wt[b]):
        w = [-(p + q) for p, q in zip(x, y)]
        if sum(w) % 5 == 0: m = sum(w) // 5; t += poly.get(tuple(z - m for z in w), 0)
    return t
print("SU(5) singlets in pairs (so a term psi^T C psi without breaking the group):", {a + " x " + b: singlets(a, b) for a, b in itertools.combinations_with_replacement(wt, 2)})
