"""B2079, section 2: how many waves of the kind (1, 2) has a closed hyperbolic history with no axis?  By Theorem 2 they are the first cohomology of the group of the
two-sided space with the four directions of space-time for coefficients; by Theorem 3 there are two more of the one hand than of the other, so a total of two means two of
the one hand and none of the other.  Fox calculus with SnapPy's matrices, ranks by singular values, in floating numbers.  Beside it the same with the six motions of the
space for coefficients, which has to be nothing (Weil: such a space cannot be bent in itself).      python3 how_many.py RUN ...      (runs in L and F = L P)"""
import warnings; warnings.filterwarnings("ignore")
import sys
import numpy as np
def twice(run):
    """the run done twice, in L and R: the group of the two-sided space"""
    w, flip = '', False
    for ch in run*2:
        w += 'R' if flip else 'L'
        if ch == 'F': flip = not flip
    return w
def space_time(m):
    """SL(2, C) on the hermitian matrices x0 + x.sigma, as a real 4 x 4 matrix"""
    s = [np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]
    return np.array([[(np.trace(s[r] @ m @ s[c] @ m.conj().T)/2).real for c in range(4)] for r in range(4)])
def motions(m):
    mi = np.linalg.inv(m); b = [np.array([[1, 0], [0, -1]]), np.array([[0, 1], [0, 0]]), np.array([[0, 0], [1, 0]])]; out = np.zeros((6, 6))
    for j, e in enumerate([k*c for k in b for c in (1, 1j)]): v = m @ e @ mi; out[:, j] = [w for z in (v[0, 0], v[0, 1], v[1, 0]) for w in (z.real, z.imag)]
    return out
def h1(gens, relators, rho, n):
    """dimension of the first cohomology, with the least singular value counted as not zero and the greatest counted as zero (both against the greatest of all)"""
    R = dict(rho); R.update({g.upper(): np.linalg.inv(rho[g]) for g in gens}); rows = []
    for rel in relators:
        row, P = np.zeros((n, n*len(gens))), np.eye(n)
        for ch in rel:
            k = gens.index(ch.lower())*n
            if ch.islower(): row[:, k:k + n] += P; P = P @ R[ch]
            else: P = P @ R[ch]; row[:, k:k + n] -= P
        assert np.abs(P - np.eye(n)).max() < 1e-6; rows.append(row)
    s = np.linalg.svd(np.concatenate(rows), compute_uv=False); s = np.concatenate([s, np.zeros(max(0, n*len(gens) - len(s)))])/s[0]; z = int((s < 1e-7).sum())
    return z - n, s[len(s) - z - 1], s[len(s) - z:].max()
def structure(run, tries=200):
    """a triangulation on which SnapPy's matrices satisfy the relations; None if none is met"""
    import snappy
    M = snappy.Manifold('b++' + twice(run)); M.dehn_fill((0, 1)); M = snappy.ManifoldHP(M)
    for _ in range(tries):
        if M.solution_type() in ('all tetrahedra positively oriented', 'contains negatively oriented tetrahedra'):
            G = M.fundamental_group(); S = {g: np.array([[complex(G.SL2C(g)[i, j]) for j in range(2)] for i in range(2)]) for g in G.generators()}; err = 0
            for rel in G.relators():
                P = np.eye(4)
                for ch in rel: q = space_time(S[ch.lower()]); P = P @ (q if ch.islower() else np.linalg.inv(q))
                err = max(err, np.abs(P - np.eye(4)).max())
            if err < 1e-7: return M, G, S
        M.randomize()
if __name__ == '__main__':
    for run in sys.argv[1:]:
        got = structure(run); odd = run.count('F') % 2
        if got is None: print('%-12s no structure met' % run, flush=True); continue
        M, G, S = got; g, r = G.generators(), G.relators(); a, b = h1(g, r, {k: space_time(m) for k, m in S.items()}, 4), h1(g, r, {k: motions(m) for k, m in S.items()}, 6)
        print('%-12s %s  volume %.6f   with space-time: %d (%.0e over %.0e)   with the motions: %d (%.0e over %.0e)' % (run, 'odd ' if odd else 'EVEN', float(M.volume()), *a, *b), flush=True)
