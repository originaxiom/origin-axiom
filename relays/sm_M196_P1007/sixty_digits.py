"""For an evenly curved closed run: every phase that it keeps, and for each the steps and bendings and what the turn does to them.  All that can grow is
reckoned with sixty digits, move by move and never by a long word; only the last count of noughts is done with sixteen."""
import numpy as np, mpmath as mp
mp.mp.dps = 60
letters = lambda r: "".join("L" * (n - 1) + "F" for n in r)
def table(r):
    a, b, c, d = 1, 0, 0, 1
    for n in r: a, b, c, d = c, d, a + n * c, b + n * d
    return a, b, c, d
obj = lambda rows: np.array([[mp.mpmathify(v) for v in row] for row in rows], object)
eye = lambda n: obj([[int(i == j) for j in range(n)] for i in range(n)]); con = np.vectorize(mp.conj, otypes=[object]); dbl = lambda M: np.array([[complex(v) for v in row] for row in M]); far = lambda M: max(abs(v) for v in np.ravel(M))
def pair(X): x, y, z = X; u = (z + mp.sqrt(z * z - 4)) / 2; return obj([[x, -1], [1, 0]]), obj([[0, u], [-1 / u, y]])
def pages(run, A, B):
    for m in run: A, B = (A, B.dot(A)) if m == "L" else (B.dot(A), A)
    return A, B
def shape(run, X):
    """the three traces to sixty digits: the run done twice gives a and b back up to a sign (three unknowns, eight equations, Gauss and Newton)"""
    X = [mp.mpmathify(v) for v in X]; A, B = pair(X); A2, B2 = pages(run * 2, A, B); e = [1 if far(M - N) < far(M + N) else -1 for M, N in ((A2, A), (B2, B))]
    def F(X): A, B = pair(X); A2, B2 = pages(run * 2, A, B); return mp.matrix([v for v in np.ravel(A2 - e[0] * A)] + [v for v in np.ravel(B2 - e[1] * B)])
    for _ in range(7):
        f = F(X); h = mp.mpf(10) ** -30; J = mp.matrix(8, 3)
        for k in range(3):
            Y = list(X); Y[k] += h; g = F(Y)
            for i in range(8): J[i, k] = (g[i] - f[i]) / h
        d = mp.lu_solve(J.H * J, -(J.H * f)); X = [x + d[k] for k, x in enumerate(X)]
    return X, max(abs(v) for v in F(X))
PAULI = [obj([[1, 0], [0, 1]]), obj([[0, 1], [1, 0]]), obj([[0, -1j], [1j, 0]]), obj([[1, 0], [0, -1]])]
def lorentz(g):
    h = con(g).T; return np.array([[mp.re(np.trace(PAULI[i].dot(g).dot(PAULI[j]).dot(h))) / 2 for j in range(4)] for i in range(4)], object)
def turn(run, X):
    """g with  image(w) g = sign g conj(w): the turn, which mirrors space"""
    A, B = pair(X); A1, B1 = pages(run, A, B); best = None
    for sa in (1, -1):
        for sb in (1, -1):
            M = np.vstack([np.kron(A1, eye(2)) - sa * np.kron(eye(2), con(A).T), np.kron(B1, eye(2)) - sb * np.kron(eye(2), con(B).T)]); s = np.linalg.svd(dbl(M), compute_uv=False)
            if best is None or s[-1] < best[0]: best = (s[-1], M)
    M = best[1]; v = np.linalg.svd(dbl(M))[2][-1].conj(); N = mp.matrix([[x for x in row] for row in con(M).T.dot(M)]); w = mp.matrix([mp.mpmathify(complex(x)) for x in v])
    for _ in range(5): w = mp.lu_solve(N + mp.eye(4) * mp.mpf(10) ** -40, w); w = w / mp.norm(w)
    g = obj([[w[0], w[1]], [w[2], w[3]]]); g = g / mp.sqrt(g[0, 0] * g[1, 1] - g[0, 1] * g[1, 0]); return g, far(M.dot(np.array([w[i] for i in range(4)], object)))
class Room:
    def __init__(self, r, X):
        self.r, self.run = r, letters(r); self.X, self.off = shape(self.run, X); A, B = pair(self.X); g, self.fit = turn(self.run, self.X); self.act = (lorentz(A), lorentz(B)); self.T = lorentz(g).dot(obj(np.diag([1, 1, -1, 1]).tolist())); self.t = table(r)[0] + table(r)[3]
        self.back = max(far(M - N) for M, N in zip(pages(self.run * 2, *self.act), self.act)); self.points = float(np.trace(self.T))
    def phases(self):
        a, b, c, d = table(self.r); t = self.t; return [(x, y) for x in range(t) for y in range(t) if self.moved(x, y) == (x, y)]
    def moved(self, x, y):
        for m in self.run: x, y = (x, (x + y) % self.t) if m == "L" else ((x + y) % self.t, x)
        return x, y
    def count(self, x, y, act=None, T=None):
        """dimension of the maps modulo the empty ones; the turn's trace on them; the greatest nought and the least other"""
        act = act or self.act; T = self.T if T is None else T; n = len(T); Z = obj([[0] * n] * n); th = lambda k: mp.expjpi(mp.mpf(2 * k) / self.t); A, B = act[0] * th(x), act[1] * th(y); first = (A, B)
        DA, DB = np.hstack([eye(n), Z]), np.hstack([Z, eye(n)]); I = (DA, DB); half = None
        for k, m in enumerate(self.run * 2):
            if k == len(self.run): half = (DA, DB)
            DC, C = DB + B.dot(DA), B.dot(A); A, B, DA, DB = (A, C, DA, DC) if m == "L" else (C, A, DC, DA)
        assert max(far(A - first[0]), far(B - first[1])) < mp.mpf(10) ** -25
        u, d, v = np.linalg.svd(dbl(np.vstack([DA - I[0], DB - I[1]]))); d = d / max(d[0], 1.); rank = int((d > 1e-9).sum()); K = v[rank:].conj().T
        E = np.vstack([np.eye(n) - dbl(first[0]), np.eye(n) - dbl(first[1])]); eu, ed, _ = np.linalg.svd(E, full_matrices=False); s = int((ed > 1e-9).sum()); Bd = eu[:, :s]
        M = dbl(np.vstack([T.dot(half[0]), T.dot(half[1])])); tr = lambda V: np.trace(np.linalg.lstsq(V, M @ V, rcond=None)[0]).real if V.shape[1] else 0.
        return K.shape[1] - s, tr(K) - tr(Bd), (d[rank] if rank < len(d) else 0.), (d[rank - 1] if rank else 1.)
def matter(r, X, extra=()):
    R = Room(r, X); one = (eye(1), eye(1)); out, nought, other = {}, 0., 1.
    for x, y in R.phases() + list(extra):
        s, ts, a, b = R.count(x, y, one, eye(1)); k, tk, c, d = R.count(x, y); nought, other = max(nought, a, c), min(other, b, d); size = int((x, y) == (0, 0)); whole = abs(ts - round(ts)) < 1e-6 and abs(tk - round(tk)) < 1e-6 and (s, size) in ((1, 0), (0, 1)) and (size or round(ts) == 1 or round(ts) == -1)
        key = (1 + round((k + tk) / 2), round((k - tk) / 2)) if whole else ("steps %d" % s, "bendings %d" % k); out[key] = out.get(key, 0) + 1
    return out, dict(phases=len(R.phases()), relations=float(max(R.off, R.back)), turn=float(R.fit), points=R.points, nought=nought, other=other)
