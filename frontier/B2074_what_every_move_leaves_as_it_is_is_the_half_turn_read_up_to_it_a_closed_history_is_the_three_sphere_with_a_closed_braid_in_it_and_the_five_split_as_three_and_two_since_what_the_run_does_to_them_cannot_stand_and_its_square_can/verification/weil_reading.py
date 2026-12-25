"""agy-exp's other reading of 'what the run does to its five' (M107), and agy-002's two forms of it (M138), by main's own code: the run H, of determinant -1, acts on functions of the five places j by the Weil representation W of
SL(2, 5). Two ways to make a move of determinant 1 of it: 3H (since 3 3 = -1), and W(3H) with a quarter turn on the odd functions, whose square is then the action of H H. Which can stand? By the rule of B2074, section 2 (no two
charged states with the same sign under h and opposite numbers under T). The numbers are read off the matrices. No data."""
import cmath, itertools, math
import numpy as np
from every_version import by_rule
from fractions import Fraction as Q
p, z = 5, cmath.exp(2j*cmath.pi/5); GAMMA, TURN = -1, 1                                                                                        # the two signs that make it a representation; held below
def W(g):
    """W(g) for g in SL(2, 5), exactly multiplicative: from the shears and the turn"""
    (a, b), (c, d) = [[x % p for x in r] for r in g]; F = GAMMA*np.array([[z**(TURN*i*j % p) for j in range(p)] for i in range(p)])/math.sqrt(5)            # the turn [[0, 1], [-1, 0]]
    leg = lambda x: 1 if x % p in (1, 4) else -1
    def shear(b): return np.diag([z**(3*b*j*j % p) for j in range(p)])                                                                              # [[1, b], [0, 1]]: 3 is one half
    def scale(a): return np.array([[leg(a) if (a*i - j) % p == 0 else 0 for j in range(p)] for i in range(p)], dtype=complex)                    # [[a, 0], [0, 1/a]]: f(j) -> f(a j)
    if c == 0: return shear(a*b) @ scale(a)
    ci = pow(c, -1, p); return shear(a*ci) @ scale(-ci) @ F @ shear(d*ci)
def mul(x, y): return [[sum(x[i][k]*y[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def word(w):
    m = [[1, 0], [0, 1]]
    for s in w: m = mul(m, {'L': [[1, 1], [0, 1]], 'P': [[0, 1], [1, 0]]}[s])
    return m
def turns(v, den=600):
    x = Q(round(cmath.phase(v)/(2*math.pi)*den), den) % 1; assert abs(v - cmath.exp(2j*math.pi*float(x))) < 1e-7; return x
def fields(T):
    """five pairs (sign under h, number under T): T commutes with h = (j -> -j), so read T on the even and on the odd functions"""
    e = np.zeros((5, 3)); e[0, 0] = 1; e[1, 1] = e[4, 1] = e[2, 2] = e[3, 2] = 1/math.sqrt(2); o = np.zeros((5, 2)); o[1, 0] = o[2, 1] = 1/math.sqrt(2); o[4, 0] = o[3, 1] = -1/math.sqrt(2)
    return [(0, turns(v)) for v in np.linalg.eigvals(e.T @ T @ e)] + [(1, turns(v)) for v in np.linalg.eigvals(o.T @ T @ o)]
if __name__ == '__main__':
    G = [g for g in itertools.product(range(5), repeat=4) if (g[0]*g[3] - g[1]*g[2]) % 5 == 1]; G = [[[a, b], [c, d]] for a, b, c, d in G]; assert len(G) == 120
    sign = max(min(abs(W(x) @ W(y) - W(mul(x, y))).max(), abs(W(x) @ W(y) + W(mul(x, y))).max()) for x in G[::3] for y in G[::5]); same = max(abs(W(x) @ W(y) - W(mul(x, y))).max() for x in G[::3] for y in G[::5])
    print('W is a representation of SL(2, 5): error %.0e (up to a sign %.0e); W(-1) is j -> -j: %s' % (same, sign, np.allclose(W([[4, 0], [0, 4]]), np.eye(5)[[0, 4, 3, 2, 1]])))
    for w in ('LP', 'LLLLP', 'LPLPLP', 'LLPLPLP', 'LLP', 'LLLP'):
        H = word(w); t = H[0][0] + H[1][1]; T = W([[3*x for x in r] for r in H]); order = next(k for k in range(1, 61) if np.allclose(np.linalg.matrix_power(T, k), np.eye(5))); f = fields(T); assert abs(np.linalg.det(T) - 1) < 1e-9
        least = next(n for n in range(1, 61) if 2*n % order == 0)
        U = np.eye(5, dtype=complex); K = np.eye(5)[[0, 4, 3, 2, 1]]; U = (U + K)/2 + 1j*(U - K)/2; T2 = U @ T; assert np.allclose(T2 @ T2, W(mul(H, H)))
        ok2 = []
        for k in range(20):                                                                                                                         # any number that brings its determinant to 1
            c = Q(k, 20); d = turns(np.linalg.det(T2)); ok2 += [(c, by_rule([(0, (x + c) % 1) for _, x in fields(T2)]), by_rule([(s, (x + c) % 1) for s, x in fields(T2)]))] if (5*c + d) % 1 == 0 else []
        print('%-8s trace %d, a five of its own: %-5s | as 3H: order %2d, closes when %d divides the axis; stands alone %-5s, with h %-5s | with the quarter turn: stands alone %s, with h %s' % (w, t, (t*t + 4) % 5 == 0, order, least, by_rule([(0, x) for _, x in f]), by_rule(f), any(x[1] for x in ok2), any(x[2] for x in ok2)))
