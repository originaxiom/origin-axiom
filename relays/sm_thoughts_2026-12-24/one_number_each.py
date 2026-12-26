"""WHAT_GIVES_MASS_ON_ONE_PAGE.md, theorem C: in evenly curved space a light wave belongs to one sort of waves: the size to the sort that nothing moves, the closed step to the sort with least spin 1, a bending to the one with least spin 2, and so on. A term of any law, with any number of differences, joins three sorts in a way that no motion changes. How many such ways are there, and what do they do when two waves change places? From the matrices of the motions, by exact recursion on whole spins. No data. python3 one_number_each.py"""
import itertools
import numpy as np
from functools import lru_cache
def sort(j0, top):
    """the sort of waves with least spin j0 (and second number 0): turns J3, J+ and shifts N3, N+, N- on the spins j0 ... top"""
    st = [(j, m) for j in range(j0, top + 1) for m in range(-j, j + 1)]; ix = {s: i for i, s in enumerate(st)}; n = len(st); C = lambda j: 1j * np.sqrt((j * j - j0 * j0) / (4 * j * j - 1)) if j > j0 else 0
    J3, Jp, N3, Np, Nm = (np.zeros((n, n), complex) for _ in range(5))
    def put(M, j, m, col, v):
        if (j, m) in ix and v != 0: M[ix[(j, m)], col] += v
    for (j, m), c in ix.items():
        J3[c, c] = m; put(Jp, j, m + 1, c, np.sqrt((j - m) * (j + m + 1)))
        put(N3, j - 1, m, c, C(j) * np.sqrt(j * j - m * m)); put(N3, j + 1, m, c, -C(j + 1) * np.sqrt((j + 1) ** 2 - m * m))
        put(Np, j - 1, m + 1, c, C(j) * np.sqrt(max((j - m) * (j - m - 1), 0))); put(Np, j + 1, m + 1, c, C(j + 1) * np.sqrt((j + m + 1) * (j + m + 2)))
        put(Nm, j - 1, m - 1, c, -C(j) * np.sqrt(max((j + m) * (j + m - 1), 0))); put(Nm, j + 1, m - 1, c, -C(j + 1) * np.sqrt((j - m + 1) * (j - m + 2)))
    return st, ix, J3, Jp, N3, Np, Nm
for a in (1, 2, 3):                                                                                                       # are these motions of curved space? away from the cut
    st, ix, J3, Jp, N3, Np, Nm = sort(a, a + 5); ok = [i for i, (j, m) in enumerate(st) if j < a + 5]; c = lambda A, B: (A @ B - B @ A)[np.ix_(ok, ok)]
    assert np.allclose(c(N3, Np), -Jp[np.ix_(ok, ok)]) and np.allclose(c(Np, Nm), -2 * J3[np.ix_(ok, ok)]) and np.allclose(c(J3, Np), Np[np.ix_(ok, ok)])
@lru_cache(None)
def nothing(j1, j2, j3):
    """the one state of three spins that no turn changes"""
    dims = [2 * j + 1 for j in (j1, j2, j3)]; J = []
    def J3p(j): m = np.arange(-j, j + 1); return np.diag(m).astype(float), np.diag(np.sqrt((j - m[:-1]) * (j + m[:-1] + 1)), -1)
    M3 = sum(np.kron(np.kron(J3p(j1)[0] if i == 0 else np.eye(dims[0]), J3p(j2)[0] if i == 1 else np.eye(dims[1])), J3p(j3)[0] if i == 2 else np.eye(dims[2])) for i in range(3)); Mp = sum(np.kron(np.kron(J3p(j1)[1] if i == 0 else np.eye(dims[0]), J3p(j2)[1] if i == 1 else np.eye(dims[1])), J3p(j3)[1] if i == 2 else np.eye(dims[2])) for i in range(3))
    zero = np.where(np.abs(np.diag(M3)) < 1e-9)[0]; u, d, v = np.linalg.svd(Mp[:, zero]); w = np.zeros(np.prod(dims)); w[zero] = v[-1]; i = np.argmax(np.abs(w) > 1e-9); return (w * np.sign(w[i])).reshape(dims)
def ways(a, b, c, extra=4):
    """ways to join waves of the sorts a, b, c that no motion changes: unknown is what each state of three spins that no turn changes gives; every shift must give nothing"""
    tops = [x + extra for x in (a, b, c)]; tri = [(x, y, z) for x in range(a, tops[0] + 1) for y in range(b, tops[1] + 1) for z in range(c, tops[2] + 1) if abs(x - y) <= z <= x + y]; ix = {t: i for i, t in enumerate(tri)}; cc = lambda j, j0: 1j * np.sqrt((j * j - j0 * j0) / (4 * j * j - 1)) if j > j0 else 0; rows = []
    def n3(j, m, j0): return [(j - 1, cc(j, j0) * np.sqrt(j * j - m * m))] * (j > j0 and abs(m) <= j - 1) + [(j + 1, -cc(j + 1, j0) * np.sqrt((j + 1) ** 2 - m * m))]
    for x, y, z in itertools.product(range(a, tops[0]), range(b, tops[1]), range(c, tops[2])):
        for m1 in range(-x, x + 1):
            for m2 in range(-y, y + 1):
                m3 = -m1 - m2
                if abs(m3) > z or (m1, m2) > (2, 2) or m1 < -2: continue
                r = np.zeros(len(tri), complex)
                for q, v in n3(x, m1, a):
                    if (q, y, z) in ix: r[ix[(q, y, z)]] += v * nothing(q, y, z)[m1 + q, m2 + y, m3 + z]
                for q, v in n3(y, m2, b):
                    if (x, q, z) in ix: r[ix[(x, q, z)]] += v * nothing(x, q, z)[m1 + x, m2 + q, m3 + z]
                for q, v in n3(z, m3, c):
                    if (x, y, q) in ix: r[ix[(x, y, q)]] += v * nothing(x, y, q)[m1 + x, m2 + y, m3 + q]
                if np.abs(r).max() > 1e-12: rows.append(r)
    u, d, v = np.linalg.svd(np.array(rows)); N = v[np.sum(d > 1e-9):].conj().T; low = [i for t, i in ix.items() if t[0] <= a + 1 and t[1] <= b + 1 and t[2] <= c + 1]; w = np.linalg.svd(N[low], full_matrices=False); k = int(np.sum(w[1] > 1e-7)); sol = N @ w[2][:k].conj().T; return k, sol, ix, tri
def swap(a, c, sol, ix):
    """what the one way does when the two waves of the same sort change places"""
    s = {}
    for (x, y, z), i in ix.items():
        if (y, x, z) in ix and x <= a + 1 and y <= a + 1 and z <= c + 1:
            sign = np.sign(np.sum(nothing(x, y, z) * nothing(y, x, z).transpose(1, 0, 2))); u, v = sol[i, 0], sign * sol[ix[(y, x, z)], 0]
            if abs(u) > 1e-8: s[round((v / u).real, 5)] = 1
    return sorted(s)
NAME = {0: "size", 1: "closed step", 2: "bending", 3: "wave of spin 3"}
print("ways to join two waves of matter and the closed step that is the doublet, that no motion of curved space changes:")
for a, b in ((1, 2), (2, 2), (3, 3), (1, 1), (1, 3), (2, 3)):
    k, sol, ix, tri = ways(a, b, 1); print("  %-14s with %-14s: %d%s" % (NAME[a], NAME[b], k, "" if a != b else "; when the two change places it is multiplied by %s" % " ".join("%+g" % x for x in swap(a, 1, sol, ix))))
print("  size with closed step: 1 (their mean product); size with bending: 0 (two sorts that are not the same have no product)")
