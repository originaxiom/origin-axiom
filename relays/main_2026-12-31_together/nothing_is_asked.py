"""R104-7: "nothing is asked of the whole" (docs/THE_ARGUMENT.md), made again by main from the two seats' pages (rows 2337, 2339).
Exact but for the last line of 1, which solves for a number.  No data.   python3 nothing_is_asked.py      ... plant: the ten without the five-bar
1. an arrow n along the history and the own spin s give a mass s.n that the turn keeps, and that makes all of matter heavy where n is not nothing;
2. where n vanishes cleanly just one wave is held, of one hand, with the two spins joined to nothing;
3. the one count that is left, the waves in the smallest knot of the force, is odd just where the sum of the cubes is, for ALL matter of SU(5);
4. for a family it is four, and even."""
import itertools, sys
from fractions import Fraction as F
from math import comb
import numpy as np
PLANT = 'plant' in sys.argv[1:]
s1, s2, s3, I2 = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1]).astype(complex), np.eye(2, dtype=complex)
kr = lambda *a: a[0] if len(a) == 1 else np.kron(a[0], kr(*a[1:])); S = [s1, s2, s3]; same = lambda a, b: np.allclose(a, b)
# four wide directions (with lengths only) and three of the history; the last factor is the own spin
g4 = [kr(s1, S[k]) for k in range(3)] + [kr(s2, I2)]; g5 = kr(s3, I2)
wide = [kr(g, I2, I2) for g in g4]; hist = [kr(g5, s, I2) for s in S]; own = [kr(np.eye(4), I2, s) for s in S]; one = np.eye(16)
G = wide + hist; assert all(same(G[i]@G[j] + G[j]@G[i], 2*one*(i == j)) for i in range(7) for j in range(7))
def arrow():
    U = hist[0]@hist[1]@hist[2]                                             # the turn of the history's three directions, on the spin in all seven; forms carry the own spin unturned
    a = all(same(U@h, h@U) for h in hist) and all(same(U@w, -w@U) for w in wide)            # so U (p.G) U^-1 = - (turned p).G : a plain mass changes against it
    b = all(same(U@o, o@U) for o in own)                                                   # s.n(x) goes to s.n(-x) = - s.n(x) if the arrow turns: it changes in the same way, and is kept
    rng = np.random.default_rng(2); least = 9
    for _ in range(300): p, n = rng.normal(size=7), rng.normal(size=3); M = 1j*sum(a*b for a, b in zip(p, G)) + sum(a*b for a, b in zip(n, own)); least = min(least, np.linalg.svd(M, compute_uv=False)[-1]/np.linalg.norm(n))
    return a, b, least > 1 - 1e-9
def one_wave():
    """g5 S_i d_i psi + s.x psi = 0 with psi = e^(-x x/2) chi asks S_i s_i chi = g5 chi for each i; the product of the three S_i s_i is minus one, so all three are minus one and g5 is"""
    pr = [hist[i]@own[i]@kr(g5, I2, I2) for i in range(3)]                    # S_i s_i without g5
    assert same(pr[0]@pr[1]@pr[2], -one)
    A = np.vstack([pr[i] - kr(g5, I2, I2) for i in range(3)]); u, d, v = np.linalg.svd(A); K = v[(d > 1e-9).sum():].conj().T
    J = [(kr(np.eye(4), s, I2) + kr(np.eye(4), I2, s))/2 for s in S]                       # both spins together
    return K.shape[1], same(kr(g5, I2, I2)@K, -K), all(np.allclose(j@K, 0) for j in J)
def weights(lam):                                                             # all fillings of a table of boxes with five letters, by strips: weight -> how often
    out = {}
    def grow(shape, letter, w):
        if letter == 0:
            if not any(shape): out[tuple(w)] = out.get(tuple(w), 0) + 1
            return
        for low in itertools.product(*[range(shape[i + 1] if i + 1 < 5 else 0, shape[i] + 1) for i in range(5)]):
            if any(low[i] for i in range(letter - 1, 5)): continue
            grow(low, letter - 1, [sum(shape) - sum(low)] + w)
    grow(tuple(lam), 5, []); return out
def counts(lam):
    """(states, waves in the smallest knot, sum of cubes in units of the five's)"""
    W = weights(lam); dim = sum(W.values()); h = (1, -1, 0, 0, 0); knot = F(sum(m*sum(a*b for a, b in zip(w, h))**2 for w, m in W.items()), 2)
    y = (1, 1, 1, 1, -4); cube = F(sum(m*sum(a*b for a, b in zip(w, y))**3 for w, m in W.items()), sum(a**3 for a in y)); assert knot.denominator == cube.denominator == 1; return dim, int(knot), int(cube)
def main():
    print('1 the turn keeps the mass of the arrow:', all(arrow()[:2]), '; nothing is light where the arrow is not nothing:', arrow()[2])
    k = one_wave(); print('2 waves held where the arrow vanishes:', k[0]//2, '(two components each); of one hand:', k[1], '; the two spins joined to nothing:', k[2])
    L = [l + (0,) for l in itertools.product(range(5), repeat=4) if all(l[i] >= l[i + 1] for i in range(3)) and 0 < sum(l) <= 9]; T = {l: counts(l) for l in L}
    print('3 matter of SU(5) with up to nine boxes:', len(T), 'kinds; knot and cubes odd together on all:', all((k - c) % 2 == 0 for _, k, c in T.values()))
    lam = {k: (comb(5, k), comb(3, k - 1), T[(1,)*k + (0,)*(5 - k)][2]) for k in range(1, 5)}; assert all(T[(1,)*k + (0,)*(5 - k)][1] == lam[k][1] for k in lam)
    rule = all(counts_of_product(a, b) for a, b in itertools.combinations_with_replacement(range(1, 5), 2)); print('  why, for all: both counts of a product are (states of the one) x (count of the other) and the other way round:', rule, '; and on the four that make all others they are', {k: v[1:] for k, v in lam.items()})
    parts = [4] if PLANT is False else []; fam = [2] + parts; n = sum(lam[k][1] for k in fam); c = sum(lam[k][2] for k in fam); print('4 %s: cubes %d, waves in the smallest knot %d, even: %s' % ('a family, ten and five-bar' if not PLANT else 'the ten alone', c, n, n % 2 == 0)); return n % 2 == 0 and c == 0
def counts_of_product(a, b):
    A, B = ({}, {})
    for D, k in ((A, a), (B, b)):
        for s in itertools.combinations(range(5), k): w = tuple(int(i in s) for i in range(5)); D[w] = 1
    h, y = (1, -1, 0, 0, 0), (1, 1, 1, 1, -4); dot = lambda u, v: sum(p*q for p, q in zip(u, v)); q2 = lambda D: F(sum(m*dot(w, h)**2 for w, m in D.items()), 2); q3 = lambda D: F(sum(m*dot(w, y)**3 for w, m in D.items()), -60)
    P = {}
    for u in A:
        for v in B: w = tuple(p + q for p, q in zip(u, v)); P[w] = P.get(w, 0) + 1
    return q2(P) == len(A)*q2(B) + len(B)*q2(A) and q3(P) == len(A)*q3(B) + len(B)*q3(A)
if __name__ == '__main__': sys.exit(0 if main() else 1)
