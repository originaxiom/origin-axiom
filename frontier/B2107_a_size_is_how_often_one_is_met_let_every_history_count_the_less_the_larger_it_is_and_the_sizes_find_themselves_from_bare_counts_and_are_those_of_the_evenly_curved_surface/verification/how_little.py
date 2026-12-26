"""And if one crossing counts for a fixed amount k?  The size of c is k times the sum over all rings d of e^(-size of d) times how often the two meet.  There is a solution for every k.   python3 how_little.py [m]"""
import sys
import numpy as np
import sizes as z
def in_all(f, m):
    """how often each row of m + 1 letters stands in all rings together, a ring counting by e^-size (a ring done several times is a ring as well)"""
    n = 1 << m; i = np.arange(1 << (m + 1)); u, v = i >> 1, i & (n - 1); w = np.exp(-f); w[0] = w[-1] = 0; W = np.zeros((n, n)); W[u, v] = w; return w*np.linalg.inv(np.eye(n) - W)[v, u]
def solve(grow, m, f, d=.35, steps=60):
    """the solution for which all weights together change by the factor grow, below one, with every letter; the cost and k"""
    B = z.back(m); lam, mu, st = z.balance(f, m); f = f + np.log(lam/grow)
    for _ in range(steps):
        N = in_all(f, m); g = 2*z.met((N + N[B])/2, m); mu = z.balance(f, m, start=st)[1]; K = (mu*f).sum()/(mu*g).sum()
        for _ in range(20):
            lam, nu, _s = z.balance((1 - d)*f + d*K*g, m, 1e-11, st); s = np.log(lam/grow)/(d*(nu*g).sum()); K += s
            if abs(s) < 1e-10*K: break
        new = (1 - d)*f + d*K*g; done = abs(new - f).max() < 1e-9; f = new
        if done: break
    return f, K
if __name__ == '__main__':
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 7; W = [z.places(s, m) for s in z.RINGS]; f = np.ones(1 << (m + 1)); print('runs of up to %d letters ; over the size of lr: %s' % (m, ' '.join(z.RINGS[1:])))
    for grow in (.4, .6, .8, .9, .97, .99, .999): f, K = solve(grow, m, f); s = np.array([f[w].sum() for w in W]); print('one crossing counts %-8.3g : lr %.4f ; %s' % (K, s[0], ' '.join('%.4f' % v for v in s[1:]/s[0])), flush=True)
    s = z.find(m, np.ones(1 << (m + 1)), 45)[-1]; print('in proportion only           : lr %.4f ; %s' % (s[0], ' '.join('%.4f' % v for v in s[1:]/s[0])))
