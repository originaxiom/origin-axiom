"""B2079, section 3: the two waves of the kind (1, 2) on a closed hyperbolic history with no axis, and how far they are from being the same everywhere.

Near every place such a wave is h = Hess f - f g with Laplacian f = 3 f, and going round a loop f changes by a function linear in space-time (Theorem 2, sm3's).  Here f is
written in the regular solutions of Laplacian f = 3 f about the middle of a Dirichlet domain, S_lm(x) times a hypergeometric function; each pair of faces asks that f there and
f here differ by a linear function.  The null space of this least-squares problem has the four linear functions and the waves.  Taken as a function F of degree one inside the
light cone, h is the matrix of its second derivatives.  Then V int |h|^4 / (int |h|^2)^2 by Gauss points in the cones over the faces, in the Klein model.  Floating point.
    python3 two_waves.py RUN L[,L...] [points across] [points along]          (runs in L and F = L P)"""
import warnings; warnings.filterwarnings("ignore")
import sys, time
import numpy as np
from scipy.special import hyp2f1
from how_many import twice
ETA = np.array([-1.0, 1, 1, 1])
def solid(L, X):
    """the solid harmonics r^l Y_lm (real, not normed) at the points X, by recursion"""
    x, y, z = X.T; r2 = x*x + y*y + z*z; C, S, out = [np.ones_like(x)], [np.zeros_like(x)], {}
    for m in range(1, L + 1): C.append(x*C[-1] - y*S[-1]); S.append(x*S[m - 1] + y*C[m - 1])
    for m in range(L + 1):
        P0, P1 = np.ones_like(x), (2*m + 1)*z
        for l in range(m, L + 1):
            if l == m: P = P0
            elif l == m + 1: P = P1
            else: P = ((2*l - 1)*z*P1 - (l + m - 1)*r2*P0)/(l - m); P0, P1 = P1, P
            out[l, m] = P*C[m]
            if m: out[l, -m] = P*S[m]
    return out
def basis(L, X, scale):
    """the regular solutions at the points X (n, 4) inside the cone, as functions of degree one: q S_lm(x/q) 2F1(l + 3, l - 1; l + 3/2; (1 - x0/q)/2), q the length of X"""
    q = np.sqrt(X[:, 0]**2 - (X[:, 1:]**2).sum(1)); w = X[:, 0]/q; S = solid(L, X[:, 1:]/q[:, None]); g = {l: hyp2f1(l + 3, l - 1, l + 1.5, (1 - w)/2) for l in range(L + 1)}
    return np.array([q*S[l, m]*g[l]/scale[l, m] for l in range(L + 1) for m in range(-l, l + 1)]).T
def up(u): return np.concatenate([np.ones((len(u), 1)), u], 1)/np.sqrt(1 - (u**2).sum(1))[:, None]
def frame(X):
    E = np.zeros((len(X), 3, 4))
    for i in range(3):
        v = np.zeros((len(X), 4)); v[:, i + 1] = 1; v = v + (v*ETA*X).sum(1)[:, None]*X
        for j in range(i): v = v - (v*ETA*E[:, j]).sum(1)[:, None]*E[:, j]
        E[:, i] = v/np.sqrt((v*ETA*v).sum(1))[:, None]
    return E
class Space:
    """a Dirichlet domain of small radius, its faces, and with each face the motion that brings it"""
    def __init__(self, run, tries=60):
        import snappy
        M = snappy.Manifold('b++' + twice(run)); M.dehn_fill((0, 1)); M = snappy.ManifoldHP(M); self.V, D = float(M.volume()), None
        for k in range(tries):
            try:
                E = M.dirichlet_domain()
                if abs(float(E.volume()) - self.V) < 1e-6 and (D is None or float(E.out_radius()) < D[0]): D = (float(E.out_radius()), E)
            except Exception: pass
            M.randomize()
            if k > 12 and D is not None: break
        self.R, D = D; self.vert = np.array([[float(c) for c in v] for v in D.vertex_list()]); self.faces = [list(f['vertex_indices']) for f in D.face_list()]
        pair = [np.array([[float(m[i, j]) for j in range(4)] for i in range(4)]) for m in D.pairing_matrices()]; self.g = []
        for f in self.faces:                       # a face lies half way between the middle and its image
            X = up(self.vert[f]); off = [np.abs((X*ETA*g[:, 0]).sum(1) + X[:, 0]).max() for g in pair]; k = int(np.argmin(off)); assert off[k] < 1e-8; self.g.append(pair[k])
    def triangles(self):
        for f in self.faces:
            for k in range(1, len(f) - 1): yield self.vert[f[0]], self.vert[f[k]], self.vert[f[k + 1]]
def solve(sp, L, pts=12, off=0.04, seed=3):
    rng = np.random.default_rng(seed); p = rng.normal(size=(400, 3)); p /= np.linalg.norm(p, axis=1)[:, None]; r = sp.R*1.03; one = {(l, m): 1.0 for l in range(L + 1) for m in range(-l, l + 1)}
    scale = dict(zip(one, np.abs(basis(L, np.concatenate([np.full((400, 1), np.cosh(r)), np.sinh(r)*p], 1), one)).max(0))); nc = (L + 1)**2; rows = []
    for i, (f, g) in enumerate(zip(sp.faces, sp.g)):
        u = np.concatenate([rng.dirichlet((1, 1, 1), size=pts) @ np.array([sp.vert[f[0]], sp.vert[f[k]], sp.vert[f[k + 1]]]) for k in range(1, len(f) - 1)])
        u = np.concatenate([u*(1 - off), u, u*(1 + off/2)]); u = u[(u**2).sum(1) < np.tanh(sp.R*1.03)**2]; X = up(u); Y = X @ np.linalg.inv(g).T
        M = np.zeros((len(X), nc + 4*len(sp.g))); M[:, :nc] = basis(L, Y, scale) - basis(L, X, scale); M[:, nc + 4*i:nc + 4*i + 4] = X; rows.append(M/np.sqrt(len(X)))
    A = np.concatenate(rows); assert A.shape[0] > A.shape[1], 'too few points for this order'; _, s, Vt = np.linalg.svd(A, full_matrices=False); return scale, s[::-1], Vt[::-1], nc, A.shape
def tensor(L, scale, coef, X, eps=2e-3):
    """h at the points X in an orthonormal frame, one for each column of coef, by second differences of fourth order"""
    E = frame(X); F = lambda Z: basis(L, Z, scale) @ coef; F0 = F(X); d2 = {}; h = np.zeros((len(X), 3, 3, coef.shape[1])); P = ((0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2))
    for i, j in P: u = E[:, i] if i == j else E[:, i] + E[:, j]; d2[i, j] = (16*sum(F(X + s*eps*u) for s in (1, -1)) - sum(F(X + s*2*eps*u) for s in (1, -1)) - 30*F0)/(12*eps*eps)
    for i, j in P: h[:, i, j] = h[:, j, i] = d2[i, i] if i == j else (d2[i, j] - d2[i, i] - d2[j, j])/2
    return h
def points(sp, across=8, along=14):
    gauss = lambda n: (lambda x, w: ((x + 1)/2, w/2))(*np.polynomial.legendre.leggauss(n)); (x, w), (z, wz) = gauss(across), gauss(along); U, dV = [], []
    for a, b, c in sp.triangles():
        S, P, T = np.meshgrid(z, x, x, indexing='ij'); W = wz[:, None, None]*w[None, :, None]*w[None, None, :]; u = (S*P)[..., None]*a + (S*(1 - P)*T)[..., None]*b + (S*(1 - P)*(1 - T))[..., None]*c
        U.append(u.reshape(-1, 3)); dV.append((abs(np.linalg.det(np.array([a, b, c])))*S**2*(1 - P)*W/(1 - (u**2).sum(-1))**2).ravel())
    return np.concatenate(U), np.concatenate(dV)
def numbers(sp, L, *grid):
    scale, s, N, nc, shape = solve(sp, L); keep = np.array([l >= 2 for l in range(L + 1) for m in range(-l, l + 1)]); u, q, _ = np.linalg.svd(np.where(keep[:, None], N[:6, :nc].T, 0), full_matrices=False)
    U, dV = points(sp, *grid); H = np.concatenate([tensor(L, scale, u[:, :2], up(U[k:k + 1500])) for k in range(0, len(U), 1500)]); G = np.einsum('n,nija,nijb->ab', dV, H, H); ev, ew = np.linalg.eigh(G); H = H @ (ew/np.sqrt(ev))
    h2 = np.einsum('nija,nijb->nab', H, H); tr = np.abs(np.einsum('niia->na', H)).max()/np.sqrt(h2.max()); rho = h2[:, 0, 0] + h2[:, 1, 1]; vol = dV.sum(); one = []
    for th in np.linspace(0, np.pi, 181)[:-1]: v = np.array([np.cos(th), np.sin(th)]); e = np.einsum('nab,a,b->n', h2, v, v); one.append(vol*(dV @ e**2)/(dV @ e)**2)
    m = (dV @ rho)/vol; return dict(shape=shape, low=s[4:8], left=q[1:3], vol=vol, trace=tr, one=(min(one), max(one)), both=(dV @ rho**2)/vol/m**2, ends=(rho.min()/m, rho.max()/m))
if __name__ == '__main__':
    t0 = time.time(); run = sys.argv[1]; sp = Space(run); print('%s: volume %.6f, %d faces, radius %.3f' % (run, sp.V, len(sp.faces), sp.R), flush=True)
    for L in sys.argv[2].split(','):
        n = numbers(sp, int(L), *map(int, sys.argv[3:5]))
        print('  L = %s, %d equations for %d unknowns; after the four linear functions the least singular values are %s;  volume by the points %.5f, trace %.0e' % (L, *n['shape'], ' '.join('%.1e' % v for v in n['low']), n['vol'], n['trace']))
        print('  %s | one wave %.4f to %.4f | both together %.4f | both, least and greatest against the mean %.3f to %.3f   (%.0f s)' % (run, *n['one'], n['both'], *n['ends'], time.time() - t0), flush=True)
