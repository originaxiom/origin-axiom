"""The whole's unfolding on its spin side. A reading is a triple (x, y, z) mod N with x^2 + y^2 + z^2 = xyz (the cusp's leaf); L, R, P
move readings, and move the common point's doublet by u_L, u_R, u_P. W = L + R acts on readings x doublet and commutes with the swap.
Its n-th power traced with the swap is the sum over all runs w P of size n of (the readings w P leaves in place) x (its character on
the doublet): each run counted by what it fixes, no weight put in. The swap squares to -1 on the spin side: two sectors, +i and -i.
Claim: they have complex conjugate spectra, so neither hand ever leads for good. No data.   python3 spin_unfolding.py N [N ...]"""
import sys, time, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
import common_point as cp
uP = cp.lift("P"); uL = cp.lift("L"); uR = uP @ uL @ np.linalg.inv(uP)
st = {"L": lambda t, N: (t[0], t[2], (t[0] * t[2] - t[1]) % N), "R": lambda t, N: (t[2], t[1], (t[1] * t[2] - t[0]) % N), "P": lambda t, N: (t[1], t[0], t[2])}
def orbit(t0, N):
    idx, todo = {t0: 0}, [t0]
    for t in todo:
        for g in "LRP":
            s = st[g](t, N)
            if s not in idx: idx[s] = len(idx); todo.append(s)
    return idx
def run(N, t0=(3, 3, 3)):
    t0 = tuple(v % N for v in t0); idx = orbit(t0, N); n = len(idx); perm = {g: np.array([idx[st[g](t, N)] for t in idx]) for g in "LRP"}
    Pi = {g: sp.csr_matrix((np.ones(n), (np.arange(n), perm[g])), (n, n)) for g in "LRP"}
    W = sp.kron(Pi["L"], uL, "csr") + sp.kron(Pi["R"], uR, "csr"); S = sp.kron(Pi["P"], uP, "csr"); c = abs(W @ S - S @ W).max(); sq = abs(S @ S + sp.identity(2 * n)).max()
    w = np.linalg.eig(uP); V = []                                             # a basis of the sector S = +i: (1 - i S)/2 on the basis vectors
    Pp = ((sp.identity(2 * n) - 1j * S) / 2).tocsc(); out = {}
    for name, Q in (("+i", Pp), ("-i", (sp.identity(2 * n) + 1j * S).tocsc() / 2)):
        if 2 * n <= 1400:
            u, s, _ = np.linalg.svd(Q.toarray()); B = u[:, s > 0.5]; ev = np.linalg.eigvals(B.conj().T @ (W @ B))
        else:                                                                  # large orbits: Arnoldi inside the sector, the projection applied, never formed
            op = sl.LinearOperator((2 * n, 2 * n), matvec=lambda v: Q @ (W @ (Q @ v)), dtype=complex)
            ev = sl.eigs(op, k=8, ncv=60, which="LM", return_eigenvectors=False, tol=1e-8, v0=Q @ np.random.default_rng(1).normal(size=2 * n).astype(complex))
        out[name] = ev[np.argsort(-abs(ev), kind="stable")]
    a, b = out["+i"], out["-i"]; m = min(len(a), len(b), 400)
    miss = max(min(abs(x.conj() - y) for y in b) for x in (a if 2 * n <= 1400 else a[:6]))
    top = a[0]; same = [x for x in a[:8]]; print("mod %4d: %5d readings; commutes %.0e, swap^2 = -1 off by %.0e; leading rate |%.6f%+.6fi|/2 = %.6f, turn %.3f deg; next |.|/2: %s; the two sectors conjugate to %.0e" % (
        N, n, c, sq, top.real, top.imag, abs(top) / 2, abs(np.degrees(np.angle(top))), " ".join("%.4f" % (abs(x) / 2) for x in a[1:5]), miss), flush=True)
if __name__ == "__main__":
    t = time.time()
    for N in [int(x) for x in sys.argv[1:]] or [3, 9, 27, 81, 5, 7, 11, 13]: run(N)
    print("%.0f s" % (time.time() - t))
