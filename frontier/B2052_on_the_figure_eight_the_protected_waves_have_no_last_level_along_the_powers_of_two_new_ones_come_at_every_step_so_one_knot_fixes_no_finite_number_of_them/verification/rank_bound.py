"""How small can a representation be that is new at level 2^k? (main; no data)
G is the figure-eight's image in SL(2, O/2^k), which holds every matrix that is 1 modulo 4 (step 1 of the count's proof). For
k >= 4 let m = the upper half of k, r = k - m = the lower half, r >= 2. The matrices 1 + 2^m Y, Y of trace 0 modulo 2^r, are an abelian
normal subgroup of G; its characters are Z in M2(O/2^r) modulo scalars, through tr(ZY). A representation that is not trivial on the
last layer holds one with Z not scalar modulo 2, hence the whole orbit of Z under G: its dimension is at least the orbit's size.
Orbits modulo 2^r map onto orbits modulo 4, so the least orbit modulo 4 bounds every level from 16 on.
    python3 rank_bound.py
"""
import numpy as np
from count_check import a_, b_, inv, mat, mm

def least_orbits(N):
    a, b = mat(a_, N), mat(b_, N); n = N ** 6; w = N ** np.arange(6, dtype=np.int64)
    v = (np.arange(n, dtype=np.int64)[:, None] // w) % N                             # Z = [[z1, z2], [z3, 0]]: scalars removed
    Z = np.zeros((n, 2, 2, 2), np.int64); Z[:, 0, 0], Z[:, 0, 1], Z[:, 1, 0] = v[:, 0:2], v[:, 2:4], v[:, 4:6]
    def act(g):
        Y = mm(mm(g, Z, N), inv(g, N), N); Y[:, 0, 0] = (Y[:, 0, 0] - Y[:, 1, 1]) % N
        return np.concatenate([Y[:, 0, 0], Y[:, 0, 1], Y[:, 1, 0]], 1) @ w
    pa, pb = act(a), act(b); lab = np.arange(n)
    while True:                                                                      # the least label along each orbit of <a, b>
        new = lab.copy()
        for p in (pa, pb): np.minimum.at(new, p, lab); new = np.minimum(new, new[p])
        if (new == lab).all(): break
        lab = new
    _, back, size = np.unique(lab, return_inverse=True, return_counts=True)
    ns = (v % 2).any(1)                                                              # not scalar modulo 2
    return sorted(set(size[back[ns]].tolist())), int(ns.sum())

if __name__ == "__main__":
    for N in (2, 4, 8):
        s, n = least_orbits(N); print("modulo %d: orbits of the Z not scalar modulo 2 (%d of them): sizes %s" % (N, n, s))
    print("so a representation new at level 16 or 32 has dimension at least the least orbit modulo 4, at level 64 or 128 the least modulo 8")
