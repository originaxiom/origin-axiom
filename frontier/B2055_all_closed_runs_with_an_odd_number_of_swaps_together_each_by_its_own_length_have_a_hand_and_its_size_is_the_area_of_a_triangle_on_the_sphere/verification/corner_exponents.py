"""B2055's setting, the web seat's A153 checked by main's own code: at a corner pi/p of the triangle, which exponents mu does a field r^mu (e^{i mu t} a, e^{-i mu t} b) with both mirror conditions have?
A mirror's condition is (n . gamma)(v . sigma) psi = psi, n across the mirror, v its direction in the doublet; v . v' = 0 at pi/2 and -1/2 at pi/3, and the second sign is free. Least singular value 0: allowed. A whole number -1 is not square-integrable at a point; -1/2 would be."""
import numpy as np
s = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex)]
def least(mu, p, sign):
    th = np.pi / p; d = {2: s[2], 3: np.cos(2 * np.pi / 3) * s[0] + np.sin(2 * np.pi / 3) * s[2]}[p]; rows = []
    for t, v in ((0.0, s[0]), (th, sign * d)):
        n = np.array([[0, -1j * np.exp(-1j * t)], [1j * np.exp(1j * t), 0]]); U = np.diag([np.exp(1j * mu * t)] * 2 + [np.exp(-1j * mu * t)] * 2); rows.append((np.kron(n, v) - np.eye(4)) @ U)
    return np.linalg.svd(np.vstack(rows))[1][-1]
for p, sign in ((2, 1), (2, -1), (3, -1)):
    v = {m: least(m, p, sign) for m in (-1, -0.5, 0, 0.5, 1, 2)}; print('corner pi/%d, sign %+d:' % (p, sign), '  '.join('%+.1f: %.3f' % (m, abs(x)) for m, x in v.items()))
