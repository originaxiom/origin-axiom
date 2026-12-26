"""A crowd in which one meeting counts K, on a surface that can be bent: the one with a hole and three points where it is folded, three times over the surface of all shapes.
A ring is written in l and r and stands on one of three edges; l goes to the next edge, r to the one before. Two ways meet at a W b, b W a if they are on the same edge between.
How much of a stroke along a bending comes back?   python3 bent.py m K [K ...]      m: how long a run of one letter may be"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[3]; sys.path.insert(0, str(next(ROOT.glob('frontier/B2107_*/verification'))))
import numpy as np, sizes as z
from scipy.sparse.linalg import LinearOperator, eigs
class World:
    def __init__(s, m):
        s.m, s.n, s.N = m, 1 << m, 2 << m; x = np.arange(s.N); s.u, s.v, first = x >> 1, x & (s.n - 1), x >> m; s.to = np.where(first == 0, 1, 2); s.dead = [0, s.N - 1]
        ones = np.array([bin(i).count('1') for i in x]); end = ((m + 1 - ones) - ones) % 3; bk = z.back(m)
        s.B = np.array([((e + end) % 3)*s.N + bk for e in range(3)])                                                     # read against the direction, from the edge where it ends
        s.other = np.array([(e + np.where(first == 0, 2, 1)) % 3 for e in range(3)])                                     # the edge of one who comes in by the other letter
    def in_all(s, f):
        """how often each place stands in all rings together, a ring counting by e^-size (a ring done several times is a ring as well)"""
        w = np.exp(-f); w[:, s.dead] = 0; W = np.zeros((3*s.n, 3*s.n))
        for e in range(3): W[e*s.n + s.u, ((e + s.to) % 3)*s.n + s.v] = w[e]
        R = np.linalg.inv(np.eye(3*s.n) - W); return np.array([w[e]*R[((e + s.to) % 3)*s.n + s.v, e*s.n + s.u] for e in range(3)])
    def crossed(s, f):
        """how often a ring is met by all at each of its places"""
        n = s.in_all(f); n = (n + n.ravel()[s.B])/2; F = np.zeros((3, s.N)); x = np.arange(s.N)
        for j in range(s.m):
            w = x >> (s.m - 1 - j); ends = ((w >> (j + 1)) ^ w) & 1; tot = n.reshape(3, 1 << (j + 2), -1).sum(axis=2); flip = w ^ ((1 << (j + 1)) | 1)
            for e in range(3): F[e] += ends*tot[s.other[e], flip]
        return 2*F
    def size(s, f, w, e):
        t = 0
        for i, c in zip(z.places(w, s.m), w): t += f[e, i]; e = (e + (1 if c == 'l' else 2)) % 3
        return t
def even(W, K, d=.3, steps=500):
    """the set of sizes that is alike on the three edges and agrees with itself"""
    f = np.ones((3, W.N))*1.6
    for _ in range(steps):
        new = K*W.crossed(f); new = np.tile(new.mean(axis=0), (3, 1)); gap = abs(new - f)[:, 1:-1].max(); f = (1 - d)*f + d*new
        if gap < 1e-11: return f
    raise RuntimeError('not at rest')
def bending(W, K, f, k=2, eps=1e-5):
    """the greatest parts that come back of strokes that are not alike on the three edges"""
    def A(d):
        d = np.asarray(d).real.reshape(3, -1); d = d - d.mean(axis=0); d[:, W.dead] = 0; s = abs(d).max()
        if s == 0: return d.ravel()
        q = K*(W.crossed(f + eps*d/s) - W.crossed(f - eps*d/s))/(2*eps); q[:, W.dead] = 0; return s*(q - q.mean(axis=0)).ravel()
    w = eigs(LinearOperator((3*W.N, 3*W.N), matvec=A, dtype=float), k=k, ncv=20, which='LR', v0=np.random.default_rng(0).normal(size=3*W.N), tol=1e-7, return_eigenvectors=False); return np.sort(w.real)[::-1]
def run(W, K, f, steps, d=.3, start=1e-3, seed=0):
    """step after step, one edge a hair dearer than the others: the sizes of the three simplest rings on the way"""
    h = np.random.default_rng(seed).normal(size=3); f = f + start*(h - h.mean())[:, None]; out = []
    for _ in range(steps + 1): out.append([W.size(f, 'lr', e) for e in range(3)]); f = (1 - d)*f + d*K*W.crossed(f)
    return np.array(out)
if __name__ == '__main__':
    m = int(sys.argv[1]); W = World(m)
    for K in map(float, sys.argv[2:]):
        f = even(W, K); w = bending(W, K, f); print('runs of up to %d, a meeting counts %g: the three simplest have the size %.4f ; of the two bendings comes back %s' % (m, K, W.size(f, 'lr', 0), ' and '.join('%.3f' % v for v in w)), flush=True)
        for steps in (20, 40, 60, 80, 100):
            s = run(W, K, f, steps)[-1]; print('   begun a thousandth off, after %3d steps: %s' % (steps, ' '.join('%.3f' % v for v in s)), flush=True)
            if s.min() < .7 or s.max() > 12: break
