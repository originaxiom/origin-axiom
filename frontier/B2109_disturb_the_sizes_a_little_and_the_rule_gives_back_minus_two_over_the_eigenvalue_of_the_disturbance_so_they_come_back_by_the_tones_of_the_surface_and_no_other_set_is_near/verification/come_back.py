"""Disturb the sizes that agree with themselves by a little, and apply the rule once.  How much is given back, tone by tone?
    python3 come_back.py m how_many [alike]      m: how long a run of one letter may be; alike: what l and r have in common, and not what tells them apart"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[3]; sys.path.insert(0, str(next(ROOT.glob('frontier/B2107_*/verification'))))
import numpy as np, sizes as z
from scipy.sparse.linalg import LinearOperator, eigs
def rule(f, m, B, st=None):
    """the new cost of each letter among its neighbours, up to the one number that keeps the whole at the edge"""
    lam, mu, st = z.balance(f, m, 1e-15, st); g = z.met((mu + mu[B])/2, m); K = (mu*f).sum()/(mu*g).sum()
    for _ in range(30):
        lam, nu, _s = z.balance(K*g, m, 1e-14, st); s = np.log(lam)/(nu*g).sum(); K += s
        if abs(s) < 1e-14*K: break
    return K*g, st
def fixed(m, steps=60, d=.35):
    """the sizes that agree with themselves, from the bare number of letters"""
    f = np.ones(1 << (m + 1)); B = z.back(m); st = None; f = f*(np.log(z.balance(f, m)[0]) + 1)
    for _ in range(steps): g, st = rule(f, m, B, st); f = (1 - d)*f + d*g
    return f, B, st
def once(d, f, m, B, st, eps=1e-4):
    """what one use of the rule gives back of the disturbance d"""
    return (rule(f + eps*d, m, B, st)[0] - rule(f - eps*d, m, B, st)[0])/(2*eps)
def tones(m, k, sign=-1, vectors=False, at=None):
    """the k greatest multiples among the disturbances that change their sign (-1) or keep it (+1) if l and r are exchanged"""
    f, B, st = at or fixed(m); n = 1 << (m + 1); swap = np.arange(n) ^ (n - 1)
    def A(d):
        d = np.asarray(d).real.ravel(); d = (d + sign*d[swap])/2; s = abs(d).max()
        if s == 0: return d
        new = once(d/s, f, m, B, st); return s*(new + sign*new[swap])/2
    w, V = eigs(LinearOperator((n, n), matvec=A, dtype=float), k=k, ncv=max(3*k, 18), which='LM', v0=np.random.default_rng(0).normal(size=n), tol=1e-6)
    assert abs(w.imag).max() < 1e-6; o = np.argsort(-abs(w)); return (w[o].real, V[:, o].real) if vectors else w[o].real
if __name__ == '__main__':
    m, k = int(sys.argv[1]), int(sys.argv[2]); s = 1 if sys.argv[3:] else -1; w = tones(m, k, s)
    print('runs of up to %2d, %s: given back with the same sign %s ; with the other %s' % (m, 'what l and r have in common' if s > 0 else 'what tells l from r', ' '.join('%.4f' % x for x in w if x > 0), ' '.join('%.4f' % x for x in w if x < 0)), flush=True)
