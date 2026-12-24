"""The linking formula against S computed directly on the tensor products with the rank-60 bundle 3 x 163 (dimension up to
3600), which cusp_link.py's SVD does not reach. W = {R(l) = -1} is read as the lowest eigenspace of the Hermitian part of
R(l); a wall is a line of W on which R(a) = 1, in any block. No data.

    python3 rank60_check.py all24.npz small|self
"""
import importlib.util, multiprocessing as mp, pathlib, sys, time
import numpy as np
spec = importlib.util.spec_from_file_location("cl", pathlib.Path(__file__).resolve().parent / "cusp_link.py")
cl = importlib.util.module_from_spec(spec); spec.loader.exec_module(cl)
BIG = "3|163"

def prepare(path):
    z = np.load(path); out = {}
    sym = lambda g: S2.T @ np.kron(g, g) @ S2                          # 3|163 = Sym^2(2|0) x (1|163), the lift factor by factor:
    S2 = np.zeros((4, 3)); S2[0, 0] = S2[3, 2] = 1; S2[1, 1] = S2[2, 1] = 1 / np.sqrt(2)      # r_symmetry.py compares characters
    for k in z.files:
        a, b = (z[k][i].astype(complex) for i in (0, 1))
        if k == BIG:
            (a1, b1), (a2, b2) = ([z[n][i].astype(complex) for i in (0, 1)] for n in ("2|0", "1|163")); X1, X2 = cl.lift(a1, b1)[0], cl.lift(a2, b2)[0]
            a, b, X = np.kron(sym(a1), a2), np.kron(sym(b1), b2), np.kron(sym(X1), X2); null = 0.0
            res = max(np.abs(X @ a - a @ X).max(), np.abs(X @ b - b @ a @ np.linalg.inv(b) @ X).max(), np.abs(X @ X - a).max())
        else: X, null, _, res = cl.lift(a, b)
        if null < 1e-6 and res < 1e-6: out[k] = (a, cl.word((a, b), "BabAAbaB"), X, cl.cusp(a, b, X))
    return out

def direct(i, j):
    (a1, l1, X1, _), (a2, l2, X2, _) = i, j
    l = np.kron(l1, l2.conj()); w, V = np.linalg.eigh((l + l.conj().T) / 2); Q = V[:, w < -1 + 1e-6]; gap = w[w >= -1 + 1e-6].min() + 1; del l, V
    n1, n2 = len(a1), len(a2); T = Q.T.reshape(-1, n1, n2)
    act = lambda A, B: Q.conj().T @ np.einsum('ik,ckl,jl->cij', A, T, B.conj(), optimize=True).reshape(-1, n1 * n2).T
    XW = act(X1, X2); ev = np.linalg.eigvals(XW); al = (np.angle(ev * ev) / (2 * np.pi)) % 1.0
    walls = int((np.minimum(al, 1 - al) < 1e-6).sum()); keep = np.minimum(al, 1 - al) >= 1e-6
    sg = (ev[keep] / np.exp(1j * np.pi * al[keep])).real
    assert np.abs(np.abs(sg) - 1).max(initial=0) < 1e-5 and np.abs(XW @ XW.conj().T - np.eye(len(XW))).max() < 1e-6
    return int(np.rint(sg).sum()), walls, Q.shape[1], gap

def job(p):
    i, j = p; S, w, dim, gap = direct(D[i], D[j]); L, lw = cl.link(D[i][3], D[j][3]); return i, j, S, w, L, lw, dim, gap

if __name__ == "__main__":
    t = time.time(); D = prepare(sys.argv[1])
    if sys.argv[2] == "self": rows = [job((BIG, BIG))]
    else:
        pairs = sorted(((x, y) for k in D if k != BIG for x, y in ((BIG, k), (k, BIG))), key=lambda p: -len(D[p[0]][0]) * len(D[p[1]][0]))
        with mp.get_context("fork").Pool(4) as pool: rows = pool.map(job, pairs, chunksize=1)
    free = [r for r in rows if not r[3] and not r[5]]
    print("%s: %d ordered pairs with %s: walls counted alike on %d; S alike on %d of the %d without a wall; largest W %d, smallest gap %.2f; %.0f s" % (
        sys.argv[2], len(rows), BIG, sum(r[3] == r[5] for r in rows), sum(r[2] == r[4] for r in free), len(free), max(r[6] for r in rows), min(r[7] for r in rows), time.time() - t))
    for r in rows:
        if r[3] != r[5] or (not r[3] and r[2] != r[4]): print("  DISAGREE", r)
