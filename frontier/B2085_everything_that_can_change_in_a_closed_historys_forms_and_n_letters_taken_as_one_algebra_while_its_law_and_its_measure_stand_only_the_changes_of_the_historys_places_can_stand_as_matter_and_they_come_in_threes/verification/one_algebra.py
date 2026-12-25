"""One algebra: polynomials in the history's three places, its three differences dx1 dx2 dx3, and N letters t1 ... tN that anticommute with one another and with the differences.  Its law d, its measure (the part
with every difference and every letter, integrated), and its changes: maps that keep the rule for products.  Exact.   python3 one_algebra.py [--control]"""
import itertools, random, sys
from fractions import Fraction as F
N, ODD = 5, 8                                                          # bits 0..2: dx, bits 3..7: letters
def clean(u): return {k: v for k, v in u.items() if v}
def padd(p, q, c=1): r = dict(p); [r.__setitem__(e, r.get(e, 0) + c*v) for e, v in q.items()]; return clean(r)
def pmul(p, q):
    r = {}
    for e, v in p.items():
        for f, w in q.items(): g = tuple(a + b for a, b in zip(e, f)); r[g] = r.get(g, 0) + v*w
    return clean(r)
def pdif(p, i): return clean({tuple(a - (k == i) for k, a in enumerate(e)): v*e[i] for e, v in p.items() if e[i]})
def add(u, v, c=1): r = dict(u); [r.__setitem__(k, padd(r.get(k, {}), p, c)) for k, p in v.items()]; return clean(r)
def sgn(a, b): return -1 if sum(bin(a >> (i + 1)).count('1') for i in range(ODD) if b >> i & 1) % 2 else 1
def mul(u, v):
    r = {}
    for a, p in u.items():
        for b, q in v.items():
            if a & b: continue
            r[a | b] = padd(r.get(a | b, {}), pmul(p, q), sgn(a, b))
    return clean(r)
ONE = {0: {(0, 0, 0): F(1)}}; gen = lambda i: {1 << i: {(0, 0, 0): F(1)}}
def d(u):
    r = {}
    for a, p in u.items():
        for i in range(3): r = add(r, mul(gen(i), {a: pdif(p, i)}) if pdif(p, i) else {})
    return r
def part(u, i):
    """the derivative by the i-th anticommuting letter, from the left"""
    return clean({a ^ (1 << i): {e: v*(-1)**bin(a & ((1 << i) - 1)).count('1') for e, v in p.items()} for a, p in u.items() if a >> i & 1})
class Change:
    """x_i goes to K[i], letter a to C[a], and dx_i to (-1)^p d K[i], p the change's parity"""
    def __init__(s, K, C, p, spoil=None): s.K, s.C, s.p = K, C, p; s.on = [{k: {e: (-1)**p*v for e, v in q.items()} for k, q in d(k_).items()} for k_ in K] + list(C); s.on = s.on if spoil is None else [add(o, spoil) for o in s.on[:3]] + s.on[3:]
    def __call__(s, u):
        r = {}
        for a, p in u.items():
            for i in range(3):
                q = pdif(p, i)
                if q: r = add(r, mul(s.K[i], {a: q}))
            for i in range(ODD):
                if a >> i & 1: low = bin(a & ((1 << i) - 1)).count('1'); hi = a >> (i + 1) << (i + 1); lo = a & ((1 << i) - 1); r = add(r, mul(mul({lo: p}, s.on[i]), {hi: {(0, 0, 0): F(1)}}), (-1)**(s.p*low))
        return r
    def divergence(s):
        """sum over the places of dK/dx, and over the differences and letters of the derivative of where they go, with the signs of the graded rule"""
        r = {}
        for i in range(3): r = add(r, clean({a: pdif(p, i) for a, p in s.K[i].items()}))
        for i in range(ODD): r = add(r, part(s.on[i], i), -(-1)**s.p)
        return r
def rnd(R, parity, deg, terms=3, letters_only=False):
    S = [a for a in range(1 << ODD) if bin(a).count('1') % 2 == parity and not (letters_only and a & 7)]; mon = [e for e in itertools.product(range(deg + 1), repeat=3) if sum(e) <= deg]
    u = {}
    for _ in range(terms): u = add(u, {R.choice(S): {R.choice(mon): F(R.choice((-3, -2, -1, 1, 2, 3)))}})
    return u
def whole(u):
    """the measure over a box of side one, with the ends of the box taken out by letting everything vanish there: the integral of the top part times prod x(1-x), only for the test of the divergence"""
    top = u.get((1 << ODD) - 1, {}); return sum(v*F(1, 1)/((e[0] + 1)*(e[1] + 1)*(e[2] + 1)) for e, v in top.items())
BUMP = {0: {(0, 0, 0): F(1)}}
for i in range(3): BUMP = mul(BUMP, {0: {tuple(int(k == i) for k in range(3)): F(1), tuple(2*int(k == i) for k in range(3)): F(-1)}})
def tr(K):
    r = {}
    for i in range(3): r = add(r, part(K[i], i))
    return r
if __name__ == '__main__':
    control = '--control' in sys.argv; R = random.Random(5); ok = []
    def say(t, g): ok.append(bool(g)); print(t, '|', bool(g))
    law = spoil = lei = div = True
    for p in (0, 1):
        for _ in range(6):
            K, C = [rnd(R, p, 2) for _ in range(3)], [d(rnd(R, p, 2)) if R.random() < .5 else rnd(R, 1 - p, 0, letters_only=True) for _ in range(N)]
            D = Change(K, C, p); u, v = rnd(R, R.randrange(2), 1), rnd(R, 1, 1); q = bin(next(iter(u))).count('1') % 2 if u else 0
            law &= add(d(D(u)), D(d(u)), -(-1)**p) == {}; lei &= add(D(mul(u, v)), add(mul(D(u), v), mul(u, D(v)), (-1)**(p*q)), -1) == {}
            E = Change(K, [rnd(R, 1 - p, 2) if not control else C[a] for a in range(N)], p); w = rnd(R, 0, 0, letters_only=True); th = gen(3); spoil &= any(add(d(E(gen(3 + a))), E(d(gen(3 + a))), -(-1)**p) for a in range(N))
            f = mul(BUMP, rnd(R, R.randrange(2), 1, 4)); dv = D.divergence(); e = add(D(f), mul(dv, f)); div &= whole(e) == 0
            say_ = add(Change(K, [{}]*N, p).divergence(), d(tr(K)), (-1)**p); div &= say_ == {} or add(Change(K, [{}]*N, p).divergence(), d(tr(K)), -(-1)**p) == {}
    say('a change is told by where the places and the letters go; it leaves d standing if the letters go to what d takes to nothing', law and lei)
    say('  and not if a letter goes to something else', spoil)
    say('the measure of a change of f, and of its divergence times f, add up to nothing; and for a change of the places the divergence is d of the trace, up to a sign', div)
    ideal = True
    for _ in range(8):
        p, q = R.randrange(2), R.randrange(2); A, B = Change([rnd(R, p, 1) for _ in range(3)], [{}]*N, p), Change([rnd(R, q, 1) for _ in range(3)], [rnd(R, 1 - q, 0, letters_only=True) for _ in range(N)], q)
        br = lambda u: add(A(B(u)), B(A(u)), -(-1)**(p*q)); ideal &= all(br(gen(3 + a)) == add({}, A(B.C[a])) for a in range(N))
    const = True
    for _ in range(8):
        p, q = R.randrange(2), R.randrange(2); lam = lambda par: rnd(R, par, 0, letters_only=True); A = Change([mul(gen(i), lam(1 - p)) for i in range(3)], [{}]*N, p); B = Change([mul(gen(i), lam(1 - q)) for i in range(3)], [lam(1 - q) for _ in range(N)], q); A2 = Change([mul(gen(i), lam(1 - p)) for i in range(3)], [{}]*N, p)
        br = lambda u, X, Y, a, b: add(X(Y(u)), Y(X(u)), -(-1)**(a*b)); x = [{0: {tuple(int(k == i) for k in range(3)): F(1)}} for i in range(3)]
        const &= all(br(gen(3 + a), A, B, p, q) == {} for a in range(N)) and all(br(x[i], A, A2, p, p) == {} for i in range(3)) and all(set(br(x[i], A, B, p, q)) <= {a for a in range(1 << ODD) if a & 7 == 1 << i} for i in range(3))
    say('of the changes that stand (x_i to dx_i times letters, letters to letters) every one takes the places\' changes into themselves, and two of these do nothing to one another', const)
    print('all as stated' if all(ok) else 'NOT as stated'); sys.exit(0 if all(ok) else 1)
