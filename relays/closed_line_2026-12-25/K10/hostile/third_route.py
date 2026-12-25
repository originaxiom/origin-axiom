"""Hostile reading of K10, a third route to the form c of a history (runs in L and F, F the tick), sharing no line with the first or the second program.
Each building block is h = u^-3 (3 n n - g): u = -<x, xi>, xi a point at infinity, n the unit vector towards it.  It has no trace, no curl, no divergence.  A sum of
these is asked to match itself across the faces of a Dirichlet domain (tensors only, no function f, no cocycle).  Integrals: Gauss points in the cones over the
faces, straight coordinates.  Only the shape of the domain comes from SnapPy.  Floating point.
    python3 third_route.py RUN [RUN ...]"""
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import warnings; warnings.filterwarnings('ignore')
import sys
import numpy as np
J = np.diag([-1., 1, 1, 1])
def domain(run, tries=20):
    import snappy
    w, r = '', 0
    for ch in run*2:
        w += 'LR'[r]; r ^= ch == 'F'
    M = snappy.Manifold('b++' + w); M.dehn_fill((0, 1)); M = snappy.ManifoldHP(M); V, best = float(M.volume()), None
    for k in range(tries):
        try:
            D = M.dirichlet_domain()
            if abs(float(D.volume()) - V) < 1e-6 and (best is None or float(D.out_radius()) < best[0]): best = float(D.out_radius()), D
        except Exception: pass
        M.randomize()
    R, D = best; vert = np.array([[float(t) for t in v] for v in D.vertex_list()]); G = [np.array([[float(m[i, j]) for j in range(4)] for i in range(4)]) for m in D.pairing_matrices()]; tri = []
    for f in D.face_list():
        v = vert[list(f['vertex_indices'])]; X = lift(v); g = min(G, key=lambda g: np.abs(X @ J @ g[:, 0] + X[:, 0]).max()); assert np.abs(X @ J @ g[:, 0] + X[:, 0]).max() < 1e-8
        tri += [(g, v[0], v[i], v[i + 1]) for i in range(1, len(v) - 1)]
    return V, R, tri
def lift(u): return np.column_stack([np.ones(len(u)), u])/np.sqrt(1 - (u*u).sum(1))[:, None]
def boost(X):
    """for each point x a motion that carries it to the middle: its lower rows are an orthonormal frame at x"""
    B = np.zeros((len(X), 4, 4)); p = X[:, 1:]; B[:, 0, 0] = X[:, 0]; B[:, 0, 1:] = -p; B[:, 1:, 0] = -p; B[:, 1:, 1:] = np.eye(3) + p[:, :, None]*p[:, None, :]/(1 + X[:, 0])[:, None, None]; return B
def ends(n):
    k = np.arange(n) + .5; z = 1 - 2*k/n; t = np.pi*(3 - 5**.5)*k; s = np.sqrt(1 - z*z); return np.column_stack([np.ones(n), s*np.cos(t), s*np.sin(t), z])
PAIR = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]; ROOT = np.array([1, 1, 1, 2**.5, 2**.5, 2**.5])
def blocks(B, xi):
    """the six numbers of every block at every point, in the frame of B"""
    e = np.einsum('nij,kj->nki', B, xi); u = e[..., 0]; n = e[..., 1:]/u[..., None]; return np.stack([u**-3*(3*n[..., i]*n[..., j] - (i == j))*r for (i, j), r in zip(PAIR, ROOT)], 1)
def turn(R):
    M = np.zeros((len(R), 6, 6))
    for b, (k, l) in enumerate(PAIR):
        E = np.zeros((3, 3)); E[k, l] = E[l, k] = 1/ROOT[b] if k != l else 1; Q = R @ E @ R.transpose(0, 2, 1)
        for a, (i, j) in enumerate(PAIR): M[:, a, b] = Q[:, i, j]*ROOT[a]
    return M
def fit(tri, R, n=900, seed=5):
    rng = np.random.default_rng(seed); xi = ends(n); g, Y = [], []; area = np.array([np.linalg.norm(np.cross(b - a, c - a)) for _, a, b, c in tri])
    for k in rng.choice(len(tri), size=700, p=area/area.sum()): w = rng.dirichlet((1, 1, 1)); g.append(tri[k][0]); Y.append(w @ np.array(tri[k][1:]))
    g = np.array(g); Y = lift(np.array(Y)); X = np.einsum('nij,nj->ni', J @ g.transpose(0, 2, 1) @ J, Y); BY, BX = boost(Y), boost(X); Q = (BY @ g @ (J @ BX.transpose(0, 2, 1) @ J))[:, 1:, 1:]
    jump = (blocks(BY, xi) - turn(Q) @ blocks(BX, xi)).reshape(-1, n); size = blocks(BY, xi).reshape(-1, n)
    U, s, Vt = np.linalg.svd(size, full_matrices=False); keep = s > 1e-11*s[0]; P = Vt[keep].T/s[keep]; _, q, Wt = np.linalg.svd(jump @ P, full_matrices=False); return xi, (P @ Wt[-2:].T), q[::-1][:3]
def grid(tri, m=7, k=11):
    x, w = np.polynomial.legendre.leggauss(m); x, w = (x + 1)/2, w/2; z, wz = np.polynomial.legendre.leggauss(k); z, wz = (z + 1)/2, wz/2; U, W = [], []
    for _, a, b, c in tri:
        s, p, q = (t.ravel() for t in np.meshgrid(z, x, x, indexing='ij')); ws = (wz[:, None, None]*w[None, :, None]*w[None, None]).ravel(); u = (s*(1 - p))[:, None]*a + (s*p*(1 - q))[:, None]*b + (s*p*q)[:, None]*c
        U.append(u); W.append(abs(np.linalg.det(np.array([a, b, c])))*s*s*p*ws/(1 - (u*u).sum(1))**2)
    return np.concatenate(U), np.concatenate(W)
def field(X, xi, co):
    out = np.concatenate([np.einsum('nak,kc->nac', blocks(boost(X[i:i + 2000]), xi), co) for i in range(0, len(X), 2000)])/ROOT[None, :, None]; h = np.zeros((len(X), 3, 3, co.shape[1]))
    for a, (i, j) in enumerate(PAIR): h[:, i, j] = h[:, j, i] = out[:, a]
    return h
def solve(run, n=900):
    V, R, tri = domain(run); xi, co, q = fit(tri, R, n); U, W = grid(tri); h = field(lift(U), xi, co); e, w = np.linalg.eigh(np.einsum('n,nija,nijb->ab', W, h, h)); T = w/np.sqrt(e); return dict(V=V, R=R, tri=tri, xi=xi, co=co @ T, q=q, h=h @ T, W=W)
def numbers(d):
    f = lambda t: np.sqrt(d['W'].sum())*(d['W'] @ np.linalg.det(np.cos(t)*d['h'][..., 0] + np.sin(t)*d['h'][..., 1])); t = 2*np.pi*np.arange(8)/8; v = np.fft.fft([f(x) for x in t])/4; A, B = v[3], v[1]
    return A, B, abs(np.angle(A*np.conj(B)**3))
if __name__ == '__main__':
    print('run         V two-sided   two waves, the third a hundred times worse   A        B        angle 3 beta - alpha, up to sign')
    for run in sys.argv[1:]:
        d = solve(run); A, B, an = numbers(d); print('%-11s %.4f       %-5s                                        %.4f   %.4f   %s' % (run, d['W'].sum(), bool(d['q'][2] > 100*d['q'][1]), abs(A), abs(B), '%.3f' % an if min(abs(A), abs(B)) > 1e-3 else '-'), flush=True)
