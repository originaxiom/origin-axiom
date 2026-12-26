"""A size is how often one is met.  Rings of the letters l and r.  Two meet where the one reads a W b and the other b W a (or so, the other read against its direction).
Begin with the number of letters for a size.  Then, again and again: each ring counts by e to the minus its size, and its new size is how often it is met by all, up to one number for all,
such that the whole neither dies out nor runs away.  A third of the way is gone at each step.  No run of one letter is longer than m.   python3 sizes.py [m ...]"""
import sys
import numpy as np
def balance(f, m, tol=1e-13, start=None):
    """rings weighed by e^-f, f a cost on m + 1 letters in a row: by how much all together grow with every letter, and how often each row of m + 1 letters turns up"""
    n = 1 << m; w = np.exp(-f); w[0] = w[-1] = 0; r, l = (np.ones(n), np.ones(n)) if start is None else start; i = np.arange(1 << (m + 1)); u, v = i >> 1, i & (n - 1); lam = 1      # a run of m + 1 like letters is left out
    for _ in range(4000):
        W = w*r[v]; r2 = W[0::2] + W[1::2]; L = l[u]*w; l2 = L[:n] + L[n:]; lam2 = r2.sum()/r.sum(); r2 /= r2.sum(); l2 /= l2.sum(); done = abs(lam2 - lam) < tol*lam and abs(r2 - r/r.sum()).max() < 1e-12; r, l, lam = r2, l2, lam2
        if done: break
    mu = l[u]*w*r[v]; return lam, mu/mu.sum(), (r, l)
def met(mu, m):
    """how often a ring is met at one of its letters: the sum over all lengths of what lies between the two that are exchanged"""
    F = np.zeros(1 << (m + 1)); i = np.arange(1 << (m + 1))
    for j in range(m):
        w = i >> (m - 1 - j); ends = ((w >> (j + 1)) ^ w) & 1; F += ends*mu.reshape(1 << (j + 2), -1).sum(axis=1)[w ^ ((1 << (j + 1)) | 1)]
    return F
def back(m):
    """every row of m + 1 letters, read against its direction, l for r"""
    n = m + 1; i = np.arange(1 << n); out = np.zeros_like(i)
    for k in range(n): out |= (1 - ((i >> k) & 1)) << (n - 1 - k)
    return out
def places(s, m): b = ['lr'.index(c) for c in s]; n = len(b); return [int(''.join(str(b[(i + k) % n]) for k in range(m + 1)), 2) for i in range(n)]
def curved(s):
    """the length on the evenly curved surface, twice the logarithm of the stretch: nobody tells the program below"""
    M = np.eye(2)
    for c in s: M = M @ np.array([[1, 1], [0, 1]] if c == 'l' else [[1, 0], [1, 1]])
    t = np.trace(M); return 2*np.log((t + (t*t - 4)**.5)/2)
RINGS = ['lr', 'llr', 'lllr', 'llrr', 'llllr', 'llrlr']
def find(m, f, steps=30, d=.35):
    """the sizes of RINGS after every step, from the cost f on"""
    B = back(m); W = [places(s, m) for s in RINGS]; a, b = .05, 30.; st = None
    while b/a > 1 + 1e-10: h = (a*b)**.5; lam, _, st = balance(h*f, m, 1e-9, st); a, b = (h, b) if lam > 1 else (a, h)      # the first number for all
    f = h*f; H = [[f[w].sum() for w in W]]
    for _ in range(steps):
        lam, mu, st = balance(f, m, start=st); g = met((mu + mu[B])/2, m); K = (mu*f).sum()/(mu*g).sum()
        for _ in range(20):
            lam, nu, _s = balance((1 - d)*f + d*K*g, m, 1e-11, st); s = np.log(lam)/(d*(nu*g).sum()); K += s
            if abs(s) < 1e-10*K: break
        f = (1 - d)*f + d*K*g; H.append([f[w].sum() for w in W])
    return np.array(H)
if __name__ == '__main__':
    C = np.array([curved(s) for s in RINGS]); end = {}
    for m in map(int, sys.argv[1:] or ['8', '10']):
        H = find(m, np.ones(1 << (m + 1)), 25); end[m] = H[-1]
        print('runs of up to %2d letters ; from the number of letters: %s ; the end: %s ; over the length: %s' % (m, ' '.join('%s %.3f' % z for z in zip(RINGS, H[0])), ' '.join('%.4f' % x for x in H[-1]), ' '.join('%.4f' % x for x in H[-1]/C)), flush=True)
    print('the lengths on the evenly curved surface: ' + ' '.join('%.4f' % x for x in C))
