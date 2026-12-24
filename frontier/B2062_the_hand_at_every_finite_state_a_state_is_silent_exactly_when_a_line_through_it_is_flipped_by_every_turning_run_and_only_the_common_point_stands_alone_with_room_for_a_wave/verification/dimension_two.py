"""The builder's theorem 2, checked by main another way, with no list of groups. A two-dimensional state with room for a wave is the common point times a character chi of the counts, chi = v . (x, y) modulo 1; signs of chi do not matter. A run with matrix M brings it back when
v M - v is 0 or a half in each entry; its lift is then the common point's lift of M times the quaternion unit of that half. Run over all of GL(2, Z/N), N = 4n, by its generators; the lift of M in the double cover of the cube depends on M modulo 4 only."""
import collections, sys
from fractions import Fraction as Q
sys.setrecursionlimit(10000)
import itertools
r2 = 2 ** 0.5
def qm(p, q): a, b, c, d = p; e, f, g, h = q; return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g, a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)
key = lambda q: tuple(round(x, 6) + 0.0 for x in q)
def norm(q):                                                      # up to sign
    k = key(q); s = next((x for x in k if x), 1); return k if s > 0 else key(tuple(-x for x in q))
uL, uR, uP = (1/r2, -1/r2, 0, 0), (1/r2, 0, -1/r2, 0), (0, 1/r2, 1/r2, 0)       # L: i -> i, j -> j i = -k; R: i -> i j = k, j -> j; P: i <-> j. Checked below
I, J, K = (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1); inv = lambda q: (q[0], -q[1], -q[2], -q[3]); act = lambda u, x: key(qm(qm(u, x), inv(u)))
neg = lambda x: key(tuple(-t for t in x))
assert act(uP, I) == key(J) and act(uP, J) == key(I)
def find(ia, ib):
    for w in itertools.product((0, 1, -1), repeat=4):
        n = sum(x*x for x in w) ** 0.5
        if n and act(tuple(x / n for x in w), I) == key(ia) and act(tuple(x / n for x in w), J) == key(ib): return tuple(x / n for x in w)
uL, uR = find(I, qm(J, I)), find(qm(I, J), J)
# matrices act on the counts (exponents of a, b): the automorphism's columns. L: a -> a, b -> b a; R: a -> a b, b -> b; P: exchange
mL, mR, mP = (1, 1, 0, 1), (1, 0, 1, 1), (0, 1, 1, 0)
half = {(0, 0): (1, 0, 0, 0), (1, 0): J, (0, 1): I, (1, 1): K}    # the sign (-1)^x on a alone is undone by j, on b alone by i, on both by k
def mul(a, b, N): return ((a[0]*b[0]+a[1]*b[2]) % N, (a[0]*b[1]+a[1]*b[3]) % N, (a[2]*b[0]+a[3]*b[2]) % N, (a[2]*b[1]+a[3]*b[3]) % N)
B = {1.0: 'none', 0.707107: 'quarter', 0.5: 'third', 0.0: 'half'}; share = {'none': Q(1), 'quarter': Q(1, 2), 'third': Q(1, 3), 'half': Q(0)}
def table(n):
    N = 4 * n; start = ((1, 0, 0, 1), key((1, 0, 0, 0)), 0); seen = {start}; todo = [start]
    while todo:
        m, u, s = todo.pop()
        for g, x, t in ((mL, uL, 0), (mR, uR, 0), (mP, uP, 1)):
            e = (mul(m, g, N), norm(qm(u, x)), s ^ t)
            if e not in seen: seen.add(e); todo.append(e)
    v = (Q(1, 2 * n), Q(0)); c = collections.Counter(); back = turning = 0
    for m, u, s in seen:
        if not s: continue
        turning += 1; w = ((v[0]*m[0]+v[1]*m[2] - v[0]) % 1, (v[0]*m[1]+v[1]*m[3] - v[1]) % 1)
        if any(2 * x % 1 for x in w): continue
        back += 1; c[B[round(abs(qm(u, half[(int(2 * w[0]), int(2 * w[1]))])[0]), 6)]] += 1
    return turning, back, c
def states(n):
    r = Q(n * n); p = 2; m = n
    while m > 1:
        if m % p == 0:
            r *= 1 - Q(1, p * p)
            while m % p == 0: m //= p
        p += 1
    return int(r)
if __name__ == '__main__':
    for n in list(range(1, 11)) + [12]:
        t, b, c = table(n); mean = sum(share[k] * v for k, v in c.items()) / b; print('n = %2d: %4d states (turning lifts %6d, coming back %5d = 1 in %s); turns of those: %s; mean share %s' % (n, states(n), t, b, Q(t, b), {k: str(Q(v, b)) for k, v in sorted(c.items())}, mean))
        assert Q(t, b) == states(n) and mean == (0 if n % 4 == 2 else Q(1, 4) if n % 4 == 0 else Q(5, 18))
    print('as in the builder\'s table, at every n tried')
