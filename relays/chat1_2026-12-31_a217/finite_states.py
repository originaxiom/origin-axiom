"""A217: is the odd hidden run ever outside the group made by the even ones, for matrices over finite rings? Exact.
A state: X1, X2, X3 of determinant one, X4 = (X1 X2 X3)^-1. Even runs make the product of the brackets [[[Ra,Rb],Rc],Rd] over all orders,
Ri the normal closure of Xi in the group G of the state. Odd run: [[X1,X2],[X1,X2X3]]."""
import numpy as np, itertools, sys, collections, time
class Ring:
    def __init__(s, name, n, add, mul, unit_neg):
        s.name, s.n = name, n; r = range(n)
        s.A = np.array([[add(a, b) for b in r] for a in r], dtype=np.int64); s.M = np.array([[mul(a, b) for b in r] for a in r], dtype=np.int64)
        s.N = np.array([unit_neg(a) for a in r], dtype=np.int64)
def Zn(m): return Ring(f"Z/{m}", m, lambda a, b: (a+b) % m, lambda a, b: a*b % m, lambda a: -a % m)
def F2t(k):
    def mul(a, b):
        r = 0
        for i in range(k):
            if b >> i & 1: r ^= a << i
        return r & ((1 << k)-1)
    return Ring(f"F2[t]/t^{k}", 1 << k, lambda a, b: a ^ b, mul, lambda a: a)
def F4t(k):
    m4 = lambda a, b: 0 if 0 in (a, b) else {0: 1, 1: 2, 2: 3}[({1: 0, 2: 1, 3: 2}[a]+{1: 0, 2: 1, 3: 2}[b]) % 3]
    dig = lambda a: [(a >> 2*i) & 3 for i in range(k)]
    def mul(a, b):
        A, B = dig(a), dig(b); r = [0]*k
        for i in range(k):
            for j in range(k-i): r[i+j] ^= m4(A[i], B[j])
        return sum(v << 2*i for i, v in enumerate(r))
    return Ring(f"F4[t]/t^{k}", 4**k, lambda a, b: a ^ b, mul, lambda a: a)
def Ram(k, p, q, nm):                                    # u with u^2 = p + q u, modulo u^k ; a mod 2^ceil, b mod 2^floor
    ma, mb = 2**((k+1)//2), 2**(k//2); enc = lambda a, b: (a % ma)*mb+(b % mb); dec = lambda x: divmod(x, mb)
    # lift, multiply in integers, reduce (u^k spans ma and mb u)
    def mul(x, y):
        a, b = dec(x); c, d = dec(y); return enc(a*c+b*d*p, a*d+b*c+b*d*q)
    return Ring(f"Z[{nm}]/u^{k}", ma*mb, lambda x, y: enc(dec(x)[0]+dec(y)[0], dec(x)[1]+dec(y)[1]), mul, lambda x: enc(-dec(x)[0], -dec(x)[1]))
class Mat:
    def __init__(s, R): s.R = R; s.n = R.n; s.size = R.n**4
    def dec(s, x): n = s.n; x = np.asarray(x); return x//n**3, x//n**2 % n, x//n % n, x % n
    def enc(s, a, b, c, d): n = s.n; return ((a*n+b)*n+c)*n+d
    def mul(s, x, y):
        A, M = s.R.A, s.R.M; a, b, c, d = s.dec(x); e, f, g, h = s.dec(y)
        return s.enc(A[M[a, e], M[b, g]], A[M[a, f], M[b, h]], A[M[c, e], M[d, g]], A[M[c, f], M[d, h]])
    def inv(s, x): N = s.R.N; a, b, c, d = s.dec(x); return s.enc(d, N[b], N[c], a)
    def com(s, x, y): return s.mul(s.mul(x, y), s.mul(s.inv(x), s.inv(y)))
    def det1(s, x): A, M, N = s.R.A, s.R.M, s.R.N; a, b, c, d = s.dec(x); return A[M[a, d], N[M[b, c]]] == s.one1
    def one(s): return int(s.enc(s.one1, 0, 0, s.one1))
def grow(m, H, mem, gens):                                # the group made by H (a group, listed) and gens
    fr = H
    while len(fr):
        new = np.unique(np.concatenate([m.mul(fr, g) for g in gens])); new = new[~mem[new]]; mem[new] = True
        H = np.concatenate([H, new]); fr = new
    return H
def ncl(m, cand, X):                                      # smallest normal subgroup of <X> holding cand
    mem = np.zeros(m.size, bool); H = np.array([m.one()]); mem[H] = True; gens = []; cand = np.unique(np.asarray(cand)); pend = cand
    XX = [int(x) for x in X]+[int(m.inv(x)) for x in X]
    while True:
        pend = pend[~mem[pend]]
        if not len(pend): break
        g = int(pend[0]); gens.append(g); H = grow(m, H, mem, gens)
        pend = np.unique(np.concatenate([pend, np.array([int(m.mul(m.mul(x, g), m.inv(x))) for x in XX])]))
    return H, mem
def group(m, X):
    mem = np.zeros(m.size, bool); H = np.array([m.one()]); mem[H] = True; return grow(m, H, mem, [int(x) for x in X])
def tell(m, X1, X2, X3):
    """None if the odd run is nothing; else (inside the even ones?, size of G)"""
    odd = int(m.com(m.com(X1, X2), m.com(X1, m.mul(X2, X3))))
    if odd == m.one(): return None
    X4 = int(m.inv(m.mul(m.mul(X1, X2), X3))); X = [X1, X2, X3, X4]; g3 = X[:3]
    Ev = np.array([m.one()]); R = [ncl(m, [x], g3)[0] for x in X]
    for a, b in itertools.combinations(range(4), 2):
        A2 = ncl(m, m.com(R[a], X[b]), g3)[0]
        rest = [c for c in range(4) if c not in (a, b)]
        for c, d in (rest, rest[::-1]):
            A3 = ncl(m, m.com(A2, X[c]), g3)[0]; A4 = m.com(A3, X[d]); Ev = np.unique(np.concatenate([Ev, A4]))
        if a == 0:
            H, mem = ncl(m, Ev, g3)
            if mem[odd]: return True, len(group(m, g3)), len(H)
    H, mem = ncl(m, Ev, g3); return bool(mem[odd]), len(group(m, g3)), len(H)
def make(R):
    m = Mat(R); one = [x for x in range(R.n) if all(R.M[x, y] == y for y in range(R.n))][0]; m.one1 = one; return m
if __name__ == '__main__':
    rng = np.random.default_rng(217); t0 = time.time()
    print("A. small solvable groups in full: the group of 24 (over the field of three), the group of 48 (over the field of seven)")
    for p, want in ((3, 24), (7, 48)):
        m = make(Zn(p))
        if p == 3: G = np.arange(m.size)[m.det1(np.arange(m.size))]
        else:                                             # the group of 48: made by an element of order 8 and one of order 6
            al = np.arange(m.size)[m.det1(np.arange(m.size))]; G = None
            for x, y in itertools.product(al, al):
                g = group(m, [x, y]) if rng.random() < .02 else []
                if len(g) == 48: G = g; break
        assert len(G) == want; cl = []; left = set(int(g) for g in G)
        while left:
            x = min(left); cl.append(x); left -= set(int(v) for v in m.mul(m.mul(G, x), m.inv(G)))
        c = collections.Counter()
        for x in cl:
            for y in G:
                for z in G: r = tell(m, int(x), int(y), int(z)); c['nothing' if r is None else ('inside' if r[0] else 'OUTSIDE')] += 1
        print("   group of", len(G), "classes for X1:", len(cl), dict(c), round(time.time()-t0), "s", flush=True)
    print("B. rings, by drawing: X's of determinant one, half of the draws from the 2-part (upper triangular modulo the prime)")
    for R, N in ((Zn(4), 4000), (F2t(2), 4000), (Zn(8), 3000), (F2t(3), 3000), (Ram(3, 2, 0, 'r2'), 3000), (Ram(3, -2, 2, 'i'), 3000), (Zn(16), 1200), (F2t(4), 1200),
                 (Ram(4, 2, 0, 'r2'), 1200), (Ram(4, -2, 0, 'r-2'), 1200), (Ram(4, -2, 2, 'i'), 1200), (F4t(2), 1200), (F2t(5), 300), (Zn(32), 300), (Ram(5, 2, 0, 'r2'), 300), (Ram(5, -2, 2, 'i'), 300)):
        m = make(R); n = R.n; c = collections.Counter(); hits = []; sz = collections.Counter()
        un = [x for x in range(n) if any(R.M[x, y] == m.one1 for y in range(n))]; iv = {x: [y for y in range(n) if R.M[x, y] == m.one1][0] for x in un}; non = [x for x in range(n) if x not in iv]
        def draw(two):
            while True:
                a, b, c_ = int(rng.choice(un if two else n)), int(rng.integers(n)), int(rng.choice(non) if two else rng.integers(n))
                if a in iv: d = int(R.M[iv[a], R.A[m.one1, R.M[b, c_]]]); return int(m.enc(a, b, c_, d))
        for t in range(N):
            X = [draw(t % 2 == 0) for _ in range(3)]; r = tell(m, *X)
            k = 'nothing' if r is None else ('inside' if r[0] else 'OUTSIDE'); c[k] += 1
            if k == 'OUTSIDE' and len(hits) < 2: hits.append((X, r[1:]))
        print("  ", R.name, dict(c), "first outside:", [([tuple(int(v) for v in m.dec(x)) for x in X], "group", r[0], "even runs", r[1]) for X, r in hits], round(time.time()-t0), "s", flush=True)
