#!/usr/bin/env python3
"""M87: the law of P-979 with a little count, on random numbers (p, M, c drawn at chance; no history, nothing measured). numpy. python3 tie.py
d-table: rows step, two bendings with the sign; columns size, two bendings without: [[b a, p], [X c, b M]]; e the same with a', c'. b is the little count."""
import numpy as np
rng = np.random.default_rng(87); K = 20000; g = lambda *n: (rng.normal(size=n) + 1j * 0)
def table(p, M, c, a, b, X): T = np.zeros((len(p), 3, 3), complex); T[:, 0, 0] = b * a; T[:, 0, 1:] = p; T[:, 1:, 0] = X * c; T[:, 1:, 1:] = b * M; return T
def look(T): u, s, _ = np.linalg.svd(T); return s[:, ::-1], np.abs(u[:, 0, ::-1]) ** 2
p, M, cd, a, a1 = g(K, 2), g(K, 2, 2), g(K, 2), g(K), g(K); P = np.linalg.norm(p, axis=1); ph = p / P[:, None]; n = np.stack([-ph[:, 1], ph[:, 0]], 1); k = (P > .3) & (np.linalg.norm(cd, axis=1) > .3)
print("the little count b, X = 0.01; middle one of the tables, and eight in ten between")
for b in (1e-3, 1e-4):
    for name, ce in (("c' along c (its own reverse)", 2.2 * cd), ("c' any way", g(K, 2))):
        m, t = look(table(p, M, cd, a, b, .01)); l, _ = look(table(p, M, ce, a1, b, .01)); q = lambda x: "%.3f (%.3f to %.3f)" % (np.median(x[k]), *np.quantile(x[k], [.1, .9])); v = np.einsum("nij,nj->ni", M, n); w = np.einsum("nij,nj->ni", M, ph); cr = abs(v[:, 0] * cd[:, 1] - v[:, 1] * cd[:, 0]) / np.linalg.norm(cd, axis=1); kap = np.linalg.norm(w, axis=1) / cr
        print("b = %.0e, %-28s: heaviest d/e %s | lightest d/e %s | middle d/e over |c|/|c'| %s | root(t1 + t2) m3/m1 over |M p|/|M n x c| %s" % (b, name, q(m[:, 2] / l[:, 2]), q(m[:, 0] / l[:, 0]), q(m[:, 1] / l[:, 1] * np.linalg.norm(ce, axis=1) / np.linalg.norm(cd, axis=1)), q(np.sqrt(t[:, 0] + t[:, 1]) * m[:, 2] / m[:, 0] / kap)))
