"""B2124: what of agy-002's campaign main has made again (row 2461). Own code. Pure numbers."""
import itertools, collections
import numpy as np


def group(p):                                                       # PSL2 over p, by closing up l and r
    norm = lambda m: min(m, tuple(-x % p for x in m)); mul = lambda a, b: norm(((a[0]*b[0] + a[1]*b[2]) % p, (a[0]*b[1] + a[1]*b[3]) % p, (a[2]*b[0] + a[3]*b[2]) % p, (a[2]*b[1] + a[3]*b[3]) % p)); l, r = norm((1, 1, 0, 1)), norm((1, 0, 1, 1)); G, F = {(1, 0, 0, 1)}, [(1, 0, 0, 1)]
    while F: F = [x for x in {mul(g, h) for g in F for h in (l, r)} if x not in G]; G |= set(F)
    return sorted(G), l, r, mul


for p in (3, 5, 7):
    G, l, r, mul = group(p); i = {g: k for k, g in enumerate(G)}; n = len(G); T = np.zeros((n, n))
    for g in G: T[i[mul(l, g)], i[g]] += .5; T[i[mul(r, g)], i[g]] += .5
    size = collections.Counter(np.round(abs(np.linalg.eigvals(T)), 4)); print("half l and half r on the %3d classes by %d: how large the eigenvalues are: %s ; two thirds of them less two: %d, a third and one: %d; |det| is a half to the power 2/3 of them: %s" % (n, p, {float(k): v for k, v in sorted(size.items())}, 2 * n // 3 - 2, n // 3 + 1, abs(np.linalg.slogdet(T)[1] + 2 * n / 3 * np.log(2)) < 1e-9))
for N in (5, 7, 9, 15, 25):
    q = np.arange(N); w = np.exp(2j * np.pi / N); S = w**np.outer(q, q) / N**.5; h = pow(2, -1, N); U = np.diag(w**(h * q * q % N)); L, R = U, S.conj().T @ U.conj().T @ S; e = abs(np.linalg.eigvals((L + R) / 2)); print("l and r as turns of %2d places: what is left for ever of half and half: %d" % (N, (e > 1 - 1e-9).sum()))
