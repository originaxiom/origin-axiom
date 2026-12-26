"""A size is how much all the others go round one.  Histories as closed ways in the space of all pairs of records, which is the space round a trefoil (Milnor); two of them never meet there and go round each other (Ghys).
Which sizes agree with themselves, and what is given back of a stroke?   python3 go_round.py m how_many [alike]      m: how long a run of one letter may be"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[3]; sys.path.insert(0, str(next(ROOT.glob('frontier/B2107_*/verification'))))
import numpy as np, sizes as z
from scipy.sparse.linalg import LinearOperator, eigs
def rows(w): return [w[i:] + w[:i] for i in range(len(w))]
def go_round(u, v):
    """how often two rings go round each other: places l W r of the one against r W l of the other, W in common; the two rings are read for ever"""
    n = len(u) + len(v); long = lambda r: (r*(2*n//len(r) + 2))[:2*n]; U, V = [long(r) for r in rows(u)], [long(r) for r in rows(v)]
    return sum(1 for a in U for b in V if a[0] == 'l' and b[0] == 'r' and a[1:] > b[1:])
def reversed_(w): return ''.join('r' if c == 'l' else 'l' for c in reversed(w))
def cross(u, v):
    """how often two rings cross in the plane (B2106): a W b of the one against b W a of the other, the other read both ways"""
    def one(u, v):
        n = len(u) + len(v); long = lambda r: (r*(2*n//len(r) + 2))[:2*n]; t = 0
        for a in map(long, rows(u)):
            for b in map(long, rows(v)):
                if a[0] == b[0]: continue
                j = next((k for k in range(1, 2*n) if a[k] != b[k]), None); t += j is not None and a[j] == b[0]
        return t
    return one(u, v) + one(u, reversed_(v))
def round_(mu, m):
    """for a place l X of a ring: how much of the crowd reads r Y with Y before X; for r X: l Y with Y after X"""
    n = 1 << m; a, b = mu[:n], mu[n:]; F = np.empty(2*n); F[:n] = np.concatenate([[0], np.cumsum(b)[:-1]]) + b/2; F[n:] = a.sum() - np.cumsum(a) + a/2; return F
def rule(f, m, st):
    lam, mu, st = z.balance(f, m, 1e-14, st); g = round_(mu, m); K = (mu*f).sum()/(mu*g).sum()
    for _ in range(40):
        lam, nu, _s = z.balance(K*g, m, 1e-14, st); s = np.log(lam)/(nu*g).sum(); K += s
        if abs(s) < 1e-14*K: break
    return K*g, st
def fixed(m, steps=60, d=.35, start=None):
    """the sizes that agree with themselves, from the bare number of letters"""
    f = np.ones(2 << m) if start is None else start; f = f*(np.log(z.balance(np.ones(2 << m), m)[0]) + 1); st = None
    for _ in range(steps): g, st = rule(f, m, st); f = (1 - d)*f + d*g
    return f, st
def tones(m, k, sign=-1, eps=1e-4):
    """the greatest parts that come back of strokes that change their sign (-1) or keep it (+1) if l and r are exchanged"""
    f, st = fixed(m); n = 2 << m; swap = np.arange(n) ^ (n - 1)
    def A(d):
        d = np.asarray(d).real.ravel(); d = (d + sign*d[swap])/2; s = abs(d).max()
        if s == 0: return d
        new = (rule(f + eps*d/s, m, st)[0] - rule(f - eps*d/s, m, st)[0])/(2*eps); return s*(new + sign*new[swap])/2
    w = eigs(LinearOperator((n, n), matvec=A, dtype=float), k=k, ncv=max(3*k, 20), which='LM', v0=np.random.default_rng(0).normal(size=n), tol=1e-5, return_eigenvectors=False); assert abs(w.imag).max() < 1e-6; return np.sort(w.real)[::-1]
if __name__ == '__main__':
    m, k = int(sys.argv[1]), int(sys.argv[2]); s = 1 if sys.argv[3:] else -1; w = tones(m, k, s)
    print('runs of up to %2d, %s: given back with the same sign %s ; with the other %s' % (m, 'what l and r have in common' if s > 0 else 'what tells l from r', ' '.join('%.4f' % x for x in w if x > 0), ' '.join('%.4f' % x for x in w[::-1] if x < 0)), flush=True)
