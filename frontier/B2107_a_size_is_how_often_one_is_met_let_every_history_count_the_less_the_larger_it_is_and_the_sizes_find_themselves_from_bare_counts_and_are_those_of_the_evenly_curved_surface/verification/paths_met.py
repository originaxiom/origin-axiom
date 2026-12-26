"""One floor down: the closed ways of the two records, one for every pair p, q without a common factor.  Two of them, u and v, cross |u x v| times.
The size of a way is k times how often all ways cross it, each with its share 2/(1 + e^size) (B2103), and the shares add up to one: whoever sets out ends on just one.
Which sizes agree with themselves, and what shape have they?   python3 paths_met.py"""
from math import gcd
import numpy as np
def paths(R):
    """all p, q up to R in size: what is left out weighs less than e^(-1.7 R)"""
    return np.array([(p, q) for p in range(-R, R + 1) for q in range(0, R + 1) if gcd(p, q) == 1 and (q > 0 or p > 0)])
def solve(P, N, steps=20000, d=.5):
    """from the sizes N on, half of the way at each step; the sizes, k, the steps, and by how much the last one moved"""
    X = np.abs(np.outer(P[:, 0], P[:, 1]) - np.outer(P[:, 1], P[:, 0])).astype(float); k = 2.
    share = lambda s: 2/(1 + np.exp(np.minimum(s, 700)))
    for t in range(steps):
        g = X @ share(N)
        for _ in range(60):                                                              # k so that the new shares add up to one (Newton)
            w = share((1 - d)*N + d*k*g); step = (w.sum() - 1)/(d*(w*(1 - w/2)*g).sum()); k += step
            if abs(step) < 1e-14*k: break
        new = (1 - d)*N + d*k*g; e = abs(new - N).max(); N = new
        if e < 1e-11: break
    return N, k, t, e
NAME = {(1, 0): 'a', (0, 1): 'b', (1, 1): 'ab', (-1, 1): 'aB', (2, 1): 'aab', (1, 2): 'abb', (-2, 1): 'aaB', (-1, 2): 'aBB'}
def begin(P, M): return 2.2*np.sqrt(np.einsum('ni,ij,nj->n', P, M, P)/np.linalg.det(M)**.5)
if __name__ == '__main__':
    P = paths(13); rng = np.random.default_rng(3); S = [('a square', np.eye(2)), ('a long one, upright', np.diag([.3, 3.])), ('a six', np.array([[1, .5], [.5, 1]]))]
    for i in range(8): x, y = rng.uniform(-.45, .45), rng.uniform(.95, 1.5); S.append(('thrown at random, %d' % (i + 1), np.array([[1, x], [x, x*x + y*y]])))
    for name, M in S:
        N, k, t, e = solve(P, begin(P, M)); o = np.argsort(N, kind='stable')[:4]; s = N[o]; kind = 'three alike' if s[2] - s[0] < 1e-5 else ('two alike' if s[1] - s[0] < 1e-5 else 'none alike')
        print('%-22s ends with %-11s the shortest %.4f, the next kind %.4f times that ; one crossing counts %.4f' % (name, kind + ',', s[0], s[3]/s[0] if kind == 'three alike' else s[2]/s[0], k), flush=True)
