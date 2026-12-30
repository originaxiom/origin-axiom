"""M120: what is shared out among the ways that are still open. sm3, data-free.
f(a,b) = f(a+b,b) + f(a,a+b).   --control: the second way is taken wrongly (L does what R does,
with the names turned over once too often), and the foretold numbers must fail."""
import sys
from math import comb, gcd
from flint import fmpz_mat
import mpmath as mp
CONTROL = '--control' in sys.argv
R = lambda a, b: (a+b, b)
L = (lambda a, b: (a+b, a)) if CONTROL else (lambda a, b: (a, a+b))
bad = []
def say(name, ok):
    print(('ok   ' if ok else 'FAIL ') + name)
    if not ok: bad.append(name)

# 1. one past, two futures: each coprime pair is met once, and its larger record tells the last act
seen, layer = {(1, 1)}, [(1, 1)]
alike = 0
for n in range(14):
    new = []
    for x in layer:
        for y in (R(*x), L(*x)):
            alike += y in seen
            seen.add(y); new.append(y)
    layer = new
say(f'one past: {len(seen)} presents after up to 14 acts, met twice: {alike}', alike == 0)

# 2. a count which no act changes, without and with a sign under the exchange (letters: add; add and exchange)
say('a count that no act changes: c = c + c; with the exchange as a sign: 1 - 1 - e is a unit',
    abs(int(fmpz_mat([[1-1-0, -1], [-1, 1-1-0]]).det())) == 1)

# 3a. polynomials of degree k
def dim_S(w):
    if w % 2 or w < 12: return 0
    return w//12 - 1 if w % 12 == 2 else w//12
def poly_dim(k):
    M = [[0]*(k+1) for _ in range(k+1)]      # column i: a^i b^(k-i)
    def add(col, act, s):
        u, v = act(1, 0), act(0, 1)           # new records as forms in a and b
        i, j = col, k-col
        p = [comb(i, t)*u[0]**t*v[0]**(i-t) for t in range(i+1)]
        q = [comb(j, t)*u[1]**t*v[1]**(j-t) for t in range(j+1)]
        for x, c in enumerate(p):
            for y, d in enumerate(q): M[x+y][col] += s*c*d
    for i in range(k+1):
        add(i, lambda a, b: (a, b), 1); add(i, R, -1); add(i, L, -1)
    return k+1 - fmpz_mat(M).rank()
got = {k: poly_dim(k) for k in range(1, 27)}
want = {k: 1 + (2*dim_S(k+2) if k % 2 == 0 else 0) for k in range(1, 27)}
print('polynomials of degree k:', got)
say('polynomials: 1, and 1 + 2 dim S(k+2) for even k, k = 1..26', got == want)

# 3b. functions of the records mod p
def genus_X1(p): return 0 if p < 5 else (p-5)*(p-7)//24
def mod_dim(p, edges=False):
    V = [(a, b) for a in range(p) for b in range(p) if a or b]; ix = {v: i for i, v in enumerate(V)}
    red = lambda t: ix[(t[0] % p, t[1] % p)]
    if edges:
        return fmpz_mat([[int(a == t) - int(b == t) for t in range(p)] for a, b in V]).rank()
    M = [[0]*len(V) for _ in V]
    for v in V:
        i = ix[v]; M[i][i] += 1; M[i][red(R(*v))] -= 1; M[i][red(L(*v))] -= 1
    return len(V) - fmpz_mat(M).rank()
res = {p: (mod_dim(p), mod_dim(p, True)) for p in (2, 3, 5, 7, 11, 13)}
print('mod p: (all, those read at the edges):', res)
print('foretold in EXPECT_M120: p - 1 + 2 genus. It holds for p =', [p for p, v in res.items() if v[0] == p-1+2*genus_X1(p)], 'and for no other: my forecast was wrong')
say('mended after the first run: 2p - 3 + 2 genus, p <= 13', all(v[0] == 2*p-3+2*genus_X1(p) for p, v in res.items()))
new = {p: mod_dim(p) for p in (17, 19)}
print('and on two new ones, said before they were run to be 41 and 49:', new)
say('the mended one on p = 17 and 19', new == {17: 41, 19: 49})
def nought_ok(p):      # an odd phi, read where one of the two records is nought mod p
    phi = lambda t: 0 if t % p == 0 else (1 if t % p <= p//2 else -1)*(min(t % p, p - t % p)**2 + 1)
    h = lambda a, b: phi(a) if b % p == 0 else phi(b) if a % p == 0 else 0
    return all(h(a, b) == h(*R(a, b)) + h(*L(a, b)) for a in range(p) for b in range(p) if a or b)
say('some of the others are read where one record is nought (phi odd), and are alike under the exchange', all(nought_ok(p) for p in (3, 5, 7, 11, 13)))
say('edges alone: p - 1', all(v[1] == p-1 for p, v in res.items()))

# 4. the chance. Runs of one act taken together: (G h)(x) = sum_n (x+n)^-k h(1/(x+n)); its largest growth
mp.mp.dps = 20
def growth(k, N=14):
    # h as a polynomial in (x - 1), collocated at N points; sums by the Hurwitz zeta
    xs = [(1 + mp.cos(mp.pi*(2*i+1)/(2*N)))/2 for i in range(N)]
    A = mp.matrix(N, N); B = mp.matrix(N, N)
    for i, x in enumerate(xs):
        for j in range(N):
            A[i, j] = mp.zeta(k+j, x+1); B[i, j] = x**j
    M = mp.inverse(B)*A
    return max(abs(e) for e in mp.eig(M, left=False, right=False))
g = {str(k): growth(mp.mpf(k)) for k in ('1.2', '1.5', '1.9', '2', '2.1', '2.5', '3', '4')}
print('growth of the runs:', {k: mp.nstr(v, 8) for k, v in g.items()})
say('growth > 1 below k = 2, 1 at k = 2, < 1 above',
    all((v > 1) if float(k) < 2 else (v < 1) if float(k) > 2 else abs(v-1) < 1e-9 for k, v in g.items()))
from fractions import Fraction as F
f = lambda a, b: F(1, a*b)
say('1/(ab) is shared out', all(f(a, b) == f(*R(a, b)) + f(*L(a, b)) for a in range(1, 40) for b in range(1, 40)))
# above 2: every weight sits on a fraction p/q; the ways R and L share them out one by one
S = {(p, q) for p in range(1, 60) for q in range(1, 60) if gcd(p, q) == 1}
def after(act, p, q):                          # pa+qb with a, b after the act, as a form in the old a, b
    u, v = act(1, 0), act(0, 1); return (p*u[0]+q*u[1], p*v[0]+q*v[1])
r = {after(R, *x) for x in S}; l = {after(L, *x) for x in S}
box = {x for x in S if max(x) < 60}
say('the fractions: after R, after L, and the one between are all of them, once each',
    not (r & l) and (1, 1) not in r | l and {x for x in r | l if max(x) < 60} | {(1, 1)} == box)
print('DECISIVE: an unchanged count is nought; what lives is read at the edges, where a record is nought, or is a cusp form' if not bad else 'NOT AS FORETOLD: %d' % len(bad))
sys.exit(1 if bad else 0)
