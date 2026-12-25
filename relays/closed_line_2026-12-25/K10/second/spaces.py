"""Step 1. The spaces and their groups.

word_of(run)      run in L, F  ->  bundle word in L, R
closed_space(run) the filled manifold N
Group(run)        matrices of a face-pairing group of N, long list of
                  group elements, a base point of our own with a small
                  outer radius, and the cocycle space Z^1(Gamma, R^{3,1})

Coordinates: x = (x0, x1, x2, x3), <x,y> = -x0 y0 + x1 y1 + x2 y2 + x3 y3.
"""
import warnings
warnings.filterwarnings("ignore")
import sys
import numpy as np
import snappy
from scipy.spatial import HalfspaceIntersection
from scipy.optimize import minimize

J = np.diag([-1.0, 1.0, 1.0, 1.0])


def word_of(run):
    bit, out = 0, []
    for c in (run + run).replace("F", "LP"):
        if c == "P":
            bit ^= 1
        else:
            out.append("R" if bit else "L")
    return "".join(out)


def filling_slope(M):
    """Slope with b1 = 1 is the longitude. Then the primitive slope that
    meets it once with translation at a right angle."""
    lon = None
    for p in range(-8, 9):
        for q in range(0, 9):
            if np.gcd(p, q) != 1:
                continue
            if q == 0 and p != 1:
                continue
            K = M.copy()
            K.dehn_fill((p, q))
            if K.homology().betti_number() == 1:
                lon = (p, q)
    m, l = [complex(z) for z in M.cusp_neighborhood().translations()]
    tl = lon[0] * m + lon[1] * l
    best = None
    for p in range(-40, 41):
        for q in range(0, 41):
            if np.gcd(p, q) != 1 or abs(p * lon[1] - q * lon[0]) != 1:
                continue
            t = p * m + q * l
            c = abs((t * tl.conjugate()).real) / abs(t) / abs(tl)
            if best is None or c < best[0]:
                best = (c, (p, q))
    return lon, best[1], best[0]


def closed_space(run):
    w = word_of(run)
    M = snappy.Manifold("b++" + w)
    lon, sl, c = filling_slope(M)
    N = M.copy()
    N.dehn_fill(sl)
    return M, N, w, lon, sl, c


def inv(g):
    return J @ g.T @ J


def polish(g):
    """Put a nearly Lorentz matrix on the group (Newton steps)."""
    for _ in range(3):
        g = 0.5 * g @ (3 * np.eye(4) - J @ g.T @ J @ g)
    return g


def boost_to(p):
    """Lorentz matrix that carries (1,0,0,0) to p."""
    v = p[1:]
    B = np.eye(4)
    B[0] = p
    B[:, 0] = p
    B[1:, 1:] = np.eye(3) + np.outer(v, v) / (1 + p[0])
    return B


class Elements:
    """Look-up table for group elements."""

    def __init__(self):
        self.tab, self.list = {}, []

    @staticmethod
    def keys(g):
        v = g[:, 0] * 40.0
        return tuple(np.floor(v + 0.5).astype(int)), v

    def find(self, g):
        k, v = self.keys(g)
        # neighbours in the grid
        lo = np.floor(v + 0.5 - 0.02).astype(int)
        hi = np.floor(v + 0.5 + 0.02).astype(int)
        for a in {lo[0], hi[0]}:
            for b in {lo[1], hi[1]}:
                for c in {lo[2], hi[2]}:
                    for d in {lo[3], hi[3]}:
                        for i in self.tab.get((a, b, c, d), ()):
                            if np.abs(self.list[i] - g).max() < 1e-3:
                                return i
        return None

    def add(self, g):
        i = self.find(g)
        if i is not None:
            return i, False
        k, _ = self.keys(g)
        self.list.append(g)
        self.tab.setdefault(k, []).append(len(self.list) - 1)
        return len(self.list) - 1, True


def spread(gens, reach):
    """All products with displacement of the origin up to `reach`."""
    E = Elements()
    E.add(np.eye(4))
    k = 0
    cosh = np.cosh(reach)
    while k < len(E.list):
        g = E.list[k]
        for s in gens:
            h = polish(g @ s)
            if h[0, 0] <= cosh:
                E.add(h)
        k += 1
    L = np.array(E.list)
    return L[np.argsort(L[:, 0, 0], kind="stable")]


def dirichlet(els, p):
    """Dirichlet domain of p from a list of elements (origin frame).
    Returns indices of the faces and the vertices in the frame of p."""
    B = boost_to(p)
    Bi = inv(B)
    G = Bi @ els @ B
    d = G[:, 0, 0]
    idx = np.where(d > 1 + 1e-9)[0]
    idx = idx[np.argsort(d[idx])][:400]
    # <x, g o> <= <x, o> means  -x0 g0 + x.gv <= -x0
    a = G[idx, 1:, 0]
    b = -(G[idx, 0, 0] - 1.0)
    nrm = np.linalg.norm(a, axis=1)
    hs = np.hstack([a / nrm[:, None], (b / nrm)[:, None]])
    H = HalfspaceIntersection(hs, np.zeros(3))
    V = H.intersections
    r = np.linalg.norm(V, axis=1)
    return idx, hs, V, r, G


class Group:
    def __init__(self, run, seed=1, reach=5.0, tries=60, away=None):
        self.run = run
        M, N, w, lon, sl, c = closed_space(run)
        self.cusped_volume = float(M.volume())
        self.volume = float(N.volume())
        self.slope, self.lon, self.cosine = sl, lon, c
        D = N.high_precision().dirichlet_domain()
        gens = []
        for m in D.pairing_matrices():
            g = np.array([[float(m[i, j]) for j in range(4)]
                          for i in range(4)])
            gens.append(polish(g))
        self.n_first = len(gens)
        els = spread(gens, reach)
        self.n_elements = len(els)
        # a base point of our own: minimise the outer radius
        rng = np.random.default_rng(seed)

        def outer(v):
            p = np.array([np.sqrt(1 + v @ v), *v])
            try:
                _, _, _, r, _ = dirichlet(els, p)
            except Exception:
                return 9.0
            m = r.max()
            return np.arctanh(m) if m < 0.99999 else 9.0

        cand = []
        for _ in range(tries):
            v = rng.normal(size=3)
            v *= 0.6 * rng.random() ** (1 / 3) / np.linalg.norm(v)
            cand.append((outer(v), tuple(v)))
        cand.sort()
        best = None
        if away is not None:
            # another base point: far from the orbit of `away`, but with an
            # outer radius at most 0.2 above the best one of the sample
            O = (els @ away) @ J
            far = []
            for val, v in cand:
                if val < cand[0][0] + 0.2:
                    q = np.array([np.sqrt(1 + np.dot(v, v)), *v])
                    far.append((np.arccosh(max(1, (-O @ q).min())), val, v))
            far.sort()
            self.shift = far[-1][0]
            best = (far[-1][1], np.array(far[-1][2]))
        for val, v in cand[:4] if away is None else []:
            s = minimize(outer, np.array(v), method="Nelder-Mead",
                         options=dict(maxiter=150, xatol=1e-3, fatol=1e-4))
            if best is None or s.fun < best[0]:
                best = (s.fun, s.x)
        # step a little off the optimum so that the domain is generic
        v = best[1] + 0.003 * rng.normal(size=3)
        self.p = np.array([np.sqrt(1 + v @ v), *v])
        self.v = v
        idx, hs, V, r, G = dirichlet(els, self.p)
        self.outer = np.arctanh(r.max())
        self.inner = 0.5 * np.arccosh(G[idx, 0, 0].min())
        # faces that carry a true polygon
        used = []
        for k in range(len(idx)):
            on = np.abs(V @ hs[k, :3] + hs[k, 3]) < 1e-9
            if on.sum() >= 3:
                used.append(idx[k])
        self.verts = V
        self.faces = np.array([polish(G[i]) for i in used])
        # all elements in the frame of p, nearest first
        self.planes = np.array([hs[list(idx).index(i)] for i in used])
        self.els = spread(list(self.faces), reach)
        self.partner = np.array([
            int(np.argmin(np.abs(self.faces - inv(g)).max(axis=(1, 2))))
            for g in self.faces])
        self.closing = max(np.abs(self.faces - inv(g)).max(axis=(1, 2)).min()
                           for g in self.faces)

    def cocycles(self):
        """a_{gh} = a_g + g a_h for every triple of near elements.
        Unknown: a_g for the faces and the products that occur."""
        F = self.faces
        n = len(F)
        E = Elements()
        for g in F:
            E.add(g)
        rows = []
        worst = 0.0

        def row(terms):
            R = np.zeros((4, 4 * n))
            for i, m in terms:
                R[:, 4 * i:4 * i + 4] += m
            return R
        I = np.eye(4)
        for i in range(n):          # a_{g^-1} = -g^-1 a_g
            j = self.partner[i]
            rows.append(row([(i, I), (j, F[i])]))
        ntri = 0
        for i in range(n):
            for j in range(n):
                if j == self.partner[i]:
                    continue
                k = E.find(F[i] @ F[j])
                if k is not None:
                    worst = max(worst, np.abs(F[i] @ F[j] - F[k]).max())
                    rows.append(row([(i, I), (j, F[i]), (k, -I)]))
                    ntri += 1
        A = np.vstack(rows)
        U, s, Vt = np.linalg.svd(A, full_matrices=True)
        s = np.concatenate([s, np.zeros(4 * n - len(s))])
        self.ntri, self.closing3 = ntri, worst
        dim = int((s < 1e-6).sum())
        Z = Vt[4 * n - dim:]
        # take away the coboundaries a_g = b - g b
        C = np.array([np.concatenate([(I - g)[:, m] for g in F])
                      for m in range(4)]).T
        Q, _ = np.linalg.qr(C)
        R = Z - (Z @ Q) @ Q.T
        U2, s2, Vt2 = np.linalg.svd(R)
        h1 = int((s2 > 1e-6).sum())
        self.sing = s
        self.dimZ, self.dimH = dim, h1
        self.sing_H = s2
        return Vt2[:h1].reshape(h1, n, 4)


if __name__ == "__main__":
    import time
    runs = sys.argv[1:] or ["FFFFF"]
    for run in runs:
        t = time.time()
        G = Group(run)
        a = G.cocycles()
        s = np.sort(G.sing)
        print(f"{run}: word {word_of(run)} slope {G.slope} longitude {G.lon}"
              f" cosine {G.cosine:.1e}")
        print(f"  volume {G.volume:.6f}, elements {G.n_elements},"
              f" faces {len(G.faces)}, inner radius {G.inner:.4f},"
              f" outer radius {G.outer:.4f}")
        print(f"  worst error of g*g' = g'': {G.closing3:.1e};"
              f" relations {G.ntri}; elements about the base point"
              f" {len(G.els)}")
        print(f"  dim Z1 {G.dimZ}, small values up to {s[G.dimZ-1]:.1e},"
              f" next {s[G.dimZ]:.3f}; dim H1 {G.dimH};"
              f" [{time.time()-t:.0f} s]", flush=True)
