"""If the swap done twice is nothing: the phase of every odd run is a quarter, and what stands there (B2053's rule). Exact: 2O as pairs in Q(sqrt2) quaternions; every odd run as a word in L, R, P up to a size."""
import itertools, collections
from fractions import Fraction as Q
# quaternions with entries a + b sqrt2, a, b rational
class S:
    __slots__ = ('a', 'b')
    def __init__(s, a, b=0): s.a, s.b = Q(a), Q(b)
    def __add__(s, o): return S(s.a + o.a, s.b + o.b)
    def __sub__(s, o): return S(s.a - o.a, s.b - o.b)
    def __mul__(s, o): return S(s.a * o.a + 2 * s.b * o.b, s.a * o.b + s.b * o.a)
    def __neg__(s): return S(-s.a, -s.b)
    def __eq__(s, o): return s.a == o.a and s.b == o.b
    def __hash__(s): return hash((s.a, s.b))
def qm(p, q):
    a, b, c, d = p; e, f, g, h = q
    return (a*e - b*f - c*g - d*h, a*f + b*e + c*h - d*g, a*g - b*h + c*e + d*f, a*h + b*g - c*f + d*e)
def conj(q): return (q[0], -q[1], -q[2], -q[3])
z, one, r = S(0), S(1), S(0, Q(1, 2)); I, J, K = (z, one, z, z), (z, z, one, z), (z, z, z, one); E = (one, z, z, z); neg = lambda q: tuple(-x for x in q)
def lift(ia, ib):                                                 # u with u i u^-1 = ia, u j u^-1 = ib, among the 48 of the double cover
    return [u for u in G if qm(qm(u, I), conj(u)) == ia and qm(qm(u, J), conj(u)) == ib]
G = [tuple(s if n == k else z for n in range(4)) for k in range(4) for s in (one, -one)] + [tuple(S(Q(e, 2)) for e in es) for es in itertools.product((1, -1), repeat=4)] \
  + [tuple({x: s * 1 and (r if s == 1 else -r), y: (r if t == 1 else -r)}.get(n, z) for n in range(4)) for x, y in itertools.combinations(range(4), 2) for s in (1, -1) for t in (1, -1)]; assert len(set(G)) == 48
# the automorphisms that keep the puncture's loop: L: a -> a, b -> b a; R: a -> a b, b -> b; P: exchange
uL, uR, uP = lift(I, qm(J, I))[0], lift(qm(I, J), J)[0], lift(J, I)[0]
assert qm(uP, uP) == neg(E), 'the swap has square -1 in SU(2)'
print('the swap in SU(2) squares to -1; times i it squares to +1; every other lift by a character of the moves is one of these two up to sign')
# relations up to sign, so that u is a representation of the moves up to signs, and a run's angle b is well defined
half = {}                                                         # |real part| of a unit of 2O -> the angle b of its eigenvalues e(+-b), in turns, 0 <= b <= 1/4 up to sign
def angle(q):
    a = q[0]
    for v, b in ((one, Q(0)), (r, Q(1, 8)), (S(Q(1, 2)), Q(1, 6)), (z, Q(1, 4)), (S(Q(-1, 2)), Q(1, 3)), (-r, Q(3, 8)), (-one, Q(1, 2))):
        if a == v: return b
sg = lambda t: 0 if t % 1 in (0, Q(1, 2)) else 1 if t % 1 < Q(1, 2) else -1
Sfun = lambda th, b: sg(th + b) + sg(th - b)
tab = collections.defaultdict(collections.Counter); bad = 0; n_runs = 0
def necklace(w): return min(w[i:] + w[:i] for i in range(len(w)))
for n in range(1, 13):
    for bits in itertools.product((0, 1), repeat=n):              # n adds, a swap after some of them: words in L and L P (runs up to L <-> R)
        s = sum(bits)
        if s % 2 == 0: continue
        w = bits
        if necklace(w) != w: continue
        q = E; m = (1, 0, 0, 1)
        for b in w:
            q = qm(q, uL)
            if b: q = qm(q, uP)
        b = angle(q); bb = min(b, Q(1, 2) - b); n_runs += 1
        th = Q(s % 4, 4)                                          # i for each swap
        plus, minus = Sfun(th, b), Sfun(Q(0), b)
        tab[n % 2][(str(bb), abs(plus), abs(minus))] += 1
        if (bb == Q(1, 4)) != (plus == 0) or minus != 0: bad += 1
print('odd runs of 1 to 12 adds, L and R alike: %d; exceptions: %d' % (n_runs, bad))
for par in (1, 0): print('  size %s: (turn b, |S| when the swap squares to +1, |S| when to -1): count' % ('odd ' if par else 'even'), dict(sorted(tab[par].items())))
for b in (Q(0), Q(1, 8), Q(1, 6)):                                # the quarter is the middle of the range
    lo = min(t for t in (Q(k, 960) for k in range(960)) if Sfun(t, b) == 2); hi = max(t for t in (Q(k, 960) for k in range(960)) if Sfun(t, b) == 2); print('  b = %s: one hand from %s to %s, middle %s' % (b, lo - Q(1, 960) if lo else lo, hi + Q(1, 960), (lo + hi) / 2))
print('repeated 1, 3, 5, 7, 9 times at b = 0, 1/8, 1/6:', [[abs(Sfun(Q(k, 4) % 1, k * b % 1)) for k in (1, 3, 5, 7, 9)] for b in (Q(0), Q(1, 8), Q(1, 6))])
