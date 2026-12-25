"""Hostile reading of K10, point 4: every motion of the two-sided space N of a history onto itself, and what it does to the plane of the two waves.
The motions are found by search among the elements of the group (nothing is told to the program about reversals, half-turns or powers).  For each one: does it keep the sense
of space; its order; its matrix on the plane by its trace and determinant (trace 0 and determinant -1 is a mirror); and, if it turns space over, its fixed points with
the trace of the motion on the four directions of space-time there.  The proof says: the trace on the plane is minus half the sum of those.
Floating point.    python3 mirror.py RUN [RUN ...]"""
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import sys
from collections import Counter
import numpy as np
from scipy.spatial import cKDTree
from third_route import J, domain, fit, field, lift, boost, grid
inv = lambda g: J @ np.swapaxes(g, -1, -2) @ J
def group(F, reach):
    """all elements that move the middle by no more than reach"""
    E = np.eye(4)[None]; new = E
    while len(new):
        P = np.einsum('aij,bjk->abik', new, F).reshape(-1, 4, 4); P = P[P[:, 0, 0] < np.cosh(reach)]
        for _ in range(2): P = P @ (3*np.eye(4) - inv(P) @ P)/2
        if not len(P): break
        d, _ = cKDTree(E[:, :, 0]).query(P[:, :, 0]); P = P[d > 1e-3]
        if not len(P): break
        t = cKDTree(P[:, :, 0]); drop = {j for i, j in t.query_pairs(1e-3)}; new = P[[i for i in range(len(P)) if i not in drop]]; E = np.concatenate([E, new])
    return E[np.argsort(E[:, 0, 0], kind='stable')]
def fold(F, x):
    """y in the domain and m in the group with x = m y"""
    m = np.eye(4); x = x.copy()
    for _ in range(200):
        d = -(x @ J) @ F[:, :, 0].T; k = int(np.argmin(d))
        if d[k] > x[0] - 1e-9: break
        x = inv(F[k]) @ x; m = m @ F[k]
    return x, m
def inside(F, m):
    y, k = fold(F, m[:, 0]); return np.abs(k - m).max() < 1e-4
def motions(F, E):
    tr = np.einsum('nii->n', E); far = E[:, 0, 0]; a = E[1]; b = next(g for g in E[2:] if np.abs(g @ a - a @ g).max() > 1e-3)
    pick = lambda g: E[np.abs(tr - np.trace(g)) < 1e-6]; A1, B1 = pick(a), pick(b); t1, t2 = np.einsum('aij,bji->ab', A1, B1), np.einsum('aij,bji->ab', A1, inv(B1)); t3 = np.einsum('aij,ajk,bki->ab', A1, A1, B1)
    ok = (np.abs(t1 - np.trace(a @ b)) < 1e-6) & (np.abs(t2 - np.trace(a @ inv(b))) < 1e-6) & (np.abs(t3 - np.trace(a @ a @ b)) < 1e-5); found = []; I = np.eye(4)
    for i, j in zip(*np.where(ok)):
        s = np.linalg.svd(np.concatenate([np.kron(I, a.T) - np.kron(A1[i], I), np.kron(I, b.T) - np.kron(B1[j], I)])); 
        if s[1][-1] > 1e-6 or s[1][-2] < 1e-5: continue
        X = s[2][-1].reshape(4, 4); q = -(X.T @ J @ X)[0, 0]
        if q <= 0: continue
        X = X/np.sqrt(q); X = X if X[0, 0] > 0 else -X
        if np.abs(X.T @ J @ X - J).max() > 1e-5: continue
        y, m = fold(F, X[:, 0]); X = inv(m) @ X
        if any(np.abs(X - Y).max() < 1e-4 for Y in found) or not all(inside(F, X @ f @ inv(X)) for f in F): continue
        if any(inside(F, X @ inv(Y)) for Y in found): continue
        found.append(X)
    return found
def order(F, G, X):
    """by the table of the motions found, so that no error grows"""
    P = X
    for k in range(1, 60):
        if inside(F, P): return k
        P = next(Y for Y in G if inside(F, P @ X @ inv(Y)))
def act(F, d, X, seed=0):
    U, W = grid(d['tri'], 2, 2); U = U[np.random.default_rng(seed).choice(len(U), 60, replace=False)]; P = lift(U); hs, ts = field(P, d['xi'], d['co']), []
    for x in P:
        y, m = fold(F, inv(X) @ x); Q = (boost(x[None])[0] @ X @ m @ inv(boost(y[None])[0]))[1:, 1:]; ts.append(np.einsum('ai,ijc,bj->abc', Q, field(y[None], d['xi'], d['co'])[0], Q))
    M, r = np.linalg.lstsq(hs.reshape(-1, 2), np.array(ts).reshape(-1, 2), rcond=None)[:2]; return M, np.sqrt(r.sum()/(np.array(ts)**2).sum())
def fixed(F, E, X):
    pts, out = [], []
    for g in E[E[:, 0, 0] < np.cosh(4.2)]:
        Y = g @ X; K = np.linalg.svd(Y - np.eye(4))
        if K[1][-1] > 1e-6: continue
        if K[1][-2] < 1e-5: return ['not a point']
        v = K[2][-1]; q = -v @ J @ v
        if q < 1e-6: continue
        p, _ = fold(F, v/np.sqrt(q)*np.sign(v[0]))
        if all(np.arccosh(max(1, min(-(f @ p) @ J @ r for f in E[:400]))) > 1e-3 for r in pts): pts.append(p); out.append(round(float(np.trace(Y)), 3) + 0.0)
    return sorted(out)
def study(run):
    V, R, tri = domain(run, 25); xi, co, q = fit(tri, R, 800); U, W = grid(tri, 5, 8); h = field(lift(U), xi, co); e, w = np.linalg.eigh(np.einsum('n,nija,nijb->ab', W, h, h)); d = dict(tri=tri, xi=xi, co=co @ (w/np.sqrt(e)))
    F = []
    for g in [t[0] for t in tri]:
        if not any(np.abs(g - f).max() < 1e-6 for f in F): F.append(g)
    F = np.array(F); E = group(F, 2*R + 1.9); G = motions(F, E); rows = []
    for X in G:
        M, r = act(F, d, X); assert r < 1e-2, r; det = np.linalg.det(X) > 0; rows.append((det, order(F, G, X), round(np.trace(M), 2) + 0.0, round(np.linalg.det(M)), None if det else fixed(F, E, X)))
    return V, rows
if __name__ == '__main__':
    for run in sys.argv[1:]:
        V, rows = study(run); print('%s: volume %.4f, %d motions of N onto itself, the one that moves nothing among them' % (run, V, len(rows)))
        for (det, o, t, dt, fx), n in sorted(Counter((a, b, c, d, None if e is None else tuple(e)) for a, b, c, d, e in rows).items(), key=str):
            print('   %d x  %s  order %2d   on the plane of the two waves: trace %5.2f, determinant %2d%s' % (n, 'keeps the sense of space, ' if det else 'turns space over,         ', o, t, dt, '' if fx is None else '   fixed points: %d, traces on space-time there: %s, minus half the sum %.2f' % (len(fx), ' '.join('%g' % x for x in fx) or '-', -sum(fx)/2 + 0.0)), flush=True)
