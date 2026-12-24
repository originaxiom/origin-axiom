"""Why the spin side's slowest rate is the same at every level. Let W = Pi_L x u_L + Pi_R x u_R on readings x doublet and K = W's cross term,
Pi_L^-1 Pi_R x u_L^-1 u_R. L^-1 R is of order 3 on every reading (its matrix has cube -1) and u_L^-1 u_R has cube -1, so K^3 = -1, the
eigenvalues of K are -1 and e(+-1/6), and W* W = 2 + K + K* has only the eigenvalues 0 and 3. So |W| <= sqrt3 on any orbit of any leaf
modulo any N, and the constant reading with the doublet has the eigenvalues sqrt2 +- i, of modulus sqrt3. Checked on orbits of several leaves.
    python3 stretch.py"""
import numpy as np
import spin_unfolding as su
def orbit_moves(N, t0):
    idx = su.orbit(tuple(v % N for v in t0), N); n = len(idx); Pi = {}
    for g in "LR":
        M = np.zeros((n, n)); M[np.arange(n), [idx[su.st[g](t, N)] for t in idx]] = 1; Pi[g] = M
    return Pi, n
def check(N, t0):
    Pi, n = orbit_moves(N, t0); W = np.kron(Pi["L"], su.uL) + np.kron(Pi["R"], su.uR); K = np.kron(Pi["L"].T @ Pi["R"], np.linalg.inv(su.uL) @ su.uR)
    e = np.linalg.eigvalsh(W.conj().T @ W); near = np.minimum(abs(e), abs(e - 3)).max(); rad = abs(np.linalg.eigvals(W)).max()
    E = np.linalg.eigvalsh((Pi["L"] + Pi["R"]).T @ (Pi["L"] + Pi["R"])); even = np.minimum(abs(E - 4), abs(E - 1)).max()
    return n, np.abs(K @ K @ K + np.eye(2 * n)).max(), near, int((e > 1.5).sum()), rad, even
if __name__ == "__main__":
    for N, t0 in ((5, (3, 3, 3)), (7, (3, 3, 3)), (9, (3, 3, 3)), (11, (3, 3, 3)), (27, (3, 3, 3)), (7, (1, 2, 4)), (8, (1, 2, 3)), (10, (1, 1, 3)), (13, (2, 5, 7)), (12, (1, 0, 5))):
        x, y, z = t0; n, k3, near, r, rad, even = check(N, t0); print("mod %2d, leaf %2d: %4d readings; K^3 = -1 off by %.0e; W*W in {0, 3} off by %.0e, 3 on %d of %d; spectral radius %.6f; without the doublet W*W in {1, 4} off by %.0e" % (
            N, (x * x + y * y + z * z - x * y * z - 2) % N, n, k3, near, r, 2 * n, rad, even))
