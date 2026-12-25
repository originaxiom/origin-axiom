"""For every odd run that closes and every flat phase psi it keeps on the two records (T acting as 1), how many waves of each hand stand on the closed space? The waves are forms with coefficients psi: one hand the even forms, the other the odd ones (B2064), so the count is by cohomology. Exact up to the rounding of small matrices. No data.
H^0: psi trivial. H^1: crossed homomorphisms u of the closed run's group modulo the trivial ones, u(T) = 0 since T^(2n) = 1. H^2 and H^3 by duality: the same with the conjugate and the sense of the space (T acting as -1)."""
import itertools, sys
import numpy as np
from versions import exponents, runs, turn, odd
def words(run):
    a, b = 'A', 'B'
    for m in run: a, b = (a, b + a) if m == 'L' else (b, a)
    return a, b
def fox(w, x, y):                                                                                   # u(w) as a row in (u(a), u(b)), for the character a -> x, b -> y; w has no inverses
    r, p = np.zeros(2, complex), 1
    for c in w: r[0 if c == 'A' else 1] += p; p *= x if c == 'A' else y
    return r
def h0h1(run, x, y, s):                                                                             # T acts as s = 1 or -1
    A, B = words(run); M = np.array([s*np.array([1, 0]) - fox(A, x, y), s*np.array([0, 1]) - fox(B, x, y)])                # u(T w T^-1) = s u(w) when u(T) = 0; for s = -1 u(T) is a number tau with (1 - 1 + ...) tau = 0 free: then tau adds a column
    if s == -1: M = np.hstack([M, np.array([[1 - x], [1 - y]])])                                     # u(T a T^-1) = tau + s u(a) - x tau
    z1 = M.shape[1] - np.linalg.matrix_rank(M, tol=1e-7); triv = abs(x - 1) < 1e-9 and abs(y - 1) < 1e-9; h0 = 1 if triv and s == 1 else 0; b1 = 1 - h0; return h0, z1 - b1
size = int(sys.argv[1]) if len(sys.argv) > 1 else 6; n = 0; bad = []; seen = set()
for r in runs(size):
    if turn(r) == 'a half': continue
    ea, eb = exponents(r); t = ea[0] + eb[1]
    for u, v in itertools.product(range(t), repeat=2):
        if (ea[0]*u + ea[1]*v - u) % t or (eb[0]*u + eb[1]*v - v) % t: continue
        x, y = np.exp(2j*np.pi*u/t), np.exp(2j*np.pi*v/t); h0, h1 = h0h1(r, x, y, 1); k0, k1 = h0h1(r, x.conjugate(), y.conjugate(), -1); n += 1; seen.add((h0, h1, k1, k0))
        if (h0 + k1, h1 + k0) != (1, 0): bad.append((r, u, v, h0, h1, k1, k0))
print('odd runs to %d adds that close with a hand, every phase they keep: %d cases; one hand has one wave and the other none, except: %s' % (size, n, bad[:3])); print('waves by degree 0, 1, 2, 3 of the form:', sorted(tuple(int(v) for v in s) for s in seen), '; the first pattern is every phase but the trivial one, the second the trivial one')
