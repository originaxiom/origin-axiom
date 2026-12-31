"""A217, fourth program: the same question deep down, by steps of the filtration. Exact.
Group: matrices of determinant one over F2[t]/t^K or Z/2^K, upper triangular with ones on the diagonal modulo the prime.
Step 2j-1: the digits b_(j-1), c_j ; step 2j: the digit j of the diagonal. Each step is abelian of exponent two modulo the next."""
import random, collections, time, sys, os, io, contextlib, importlib.util
class F2:
    def __init__(s, K): s.K, s.mask, s.name = K, (1 << K)-1, f"F2[t]/t^{K}"
    def mul(s, a, b):
        r = 0
        while b: l = b & -b; r ^= a*l; b ^= l
        return r & s.mask
    add = staticmethod(lambda a, b: a ^ b)
    neg = staticmethod(lambda a: a)
class Z2:
    def __init__(s, K): s.K, s.mask, s.name = K, (1 << K)-1, f"Z/2^{K}"
    def mul(s, a, b): return a*b & s.mask
    def add(s, a, b): return a+b & s.mask
    def neg(s, a): return -a & s.mask
def unit_inv(R, a):                                       # a = 1 + small
    x = 1
    for _ in range(R.K.bit_length()+1): x = R.mul(x, R.add(2 & R.mask if isinstance(R, Z2) else 0, R.neg(R.mul(a, x))))  # Newton x(2 - a x)
    assert R.mul(a, x) == 1; return x
def mm(R, A, B): m, p = R.mul, R.add; return (p(m(A[0], B[0]), m(A[1], B[2])), p(m(A[0], B[1]), m(A[1], B[3])), p(m(A[2], B[0]), m(A[3], B[2])), p(m(A[2], B[1]), m(A[3], B[3])))
def mi(R, A): return (A[3], R.neg(A[1]), R.neg(A[2]), A[0])
ID = (1, 0, 0, 1)
def lead(K, A):                                           # first step where A is not one, as a number; None if one
    a, b, c = A[0] ^ 1, A[1], A[2]; best = None
    # for whole numbers a-1 and a^1 have the same lowest digit since a is odd
    if b: v = (b & -b).bit_length()-1; best = (2*v+1, 0)
    if c: v = (c & -c).bit_length()-1; k = (2*v-1, 1); best = k if best is None or k < best else best
    if a: v = (a & -a).bit_length()-1; k = (2*v, 0); best = k if best is None or k < best else best
    if best is None and A[3] != 1: v = ((A[3] ^ 1) & -(A[3] ^ 1)).bit_length()-1; best = (2*v, 0)
    return best
class Free:                                               # a state: the matrices themselves
    def __init__(s, R): s.R = R; s.one = ID
    def mul(s, x, y): return mm(s.R, x, y)
    def inv(s, x): return mi(s.R, x)
    def lead(s, x): return lead(s.R.K, x)
class Own:                                                # a pair A, B with the half turn: (p, p after the half turn x1, e)
    def __init__(s, R, A, B, t1, c1):
        s.R = R; s.one = (ID, ID, 0); g = {1: A, 2: B, -1: mi(R, A), -2: mi(R, B)}
        def val(w, g):
            M = ID
            for x in w: M = mm(R, M, g[x])
            return M
        A1, B1 = val(t1[0], g), val(t1[1], g); h = {1: A1, 2: B1, -1: mi(R, A1), -2: mi(R, B1)}; s.g, s.h, s.val = g, h, val
        s.c = val(c1, g); s.ci = mi(R, s.c); s.C = (val(c1, g), val(c1, h)); s.Ci = (s.ci, mi(R, s.C[1]))
    def word(s, w, e=0): return (s.val(w, s.g), s.val(w, s.h), e)
    def al(s, x): R = s.R; return (x[1], mm(R, mm(R, s.c, x[0]), s.ci))
    def mul(s, x, y):
        R = s.R; q = s.al(y) if x[2] else y; r = (mm(R, x[0], q[0]), mm(R, x[1], q[1]))
        if x[2] and y[2]: r = (mm(R, r[0], s.C[0]), mm(R, r[1], s.C[1]))
        return (*r, x[2] ^ y[2])
    def inv(s, x):
        R = s.R; q = (mi(R, x[0]), mi(R, x[1]))
        if not x[2]: return (*q, 0)
        # (1,x1)^-1 = (c^-1 , x1) ; (p x1)^-1 = x1^-1 p^-1
        return s.mul((*s.Ci, 1), (*q, 0))
    def lead(s, x):
        if x[2]: return (0, -1)
        k = [(l, i) for i, l in enumerate((lead(s.R.K, x[0]), lead(s.R.K, x[1]))) if l]
        return None if not k else min((l[0], i, l[1]) for l, i in k)
class Sub:
    """a normal subgroup of <gens>, by one element for each leading place"""
    def __init__(s, G, gens): s.G, s.gens, s.t = G, gens, {}
    def sift(s, x):
        G = s.G
        while True:
            l = G.lead(x)
            if l is None or l not in s.t: return x, l
            x = G.mul(G.inv(s.t[l]), x)
            assert G.lead(x) is None or G.lead(x) > l
    def add(s, xs):
        G = s.G; todo = list(xs)
        while todo:
            x, l = s.sift(todo.pop())
            if l is None: continue
            s.t[l] = x; todo.append(G.mul(x, x))
            for g in s.gens: todo.append(G.mul(G.mul(x, g), G.mul(G.inv(x), G.inv(g))))
        return s
def com(G, x, y): return G.mul(G.mul(x, y), G.mul(G.inv(x), G.inv(y)))
def tell(G, X):
    odd = com(G, com(G, X[0], X[1]), com(G, X[0], G.mul(X[1], X[2])))
    if G.lead(odd) is None: return 'nothing', None, None
    g3 = X[:3]; R = [Sub(G, g3).add([x]) for x in X]; Ev = Sub(G, g3)
    for a in range(4):
        for b in range(a+1, 4):
            A2 = Sub(G, g3).add([com(G, n, X[b]) for n in R[a].t.values()]); c, d = [k for k in range(4) if k not in (a, b)]
            for c, d in ((c, d), (d, c)):
                A3 = Sub(G, g3).add([com(G, n, X[c]) for n in A2.t.values()]); Ev.add([com(G, n, X[d]) for n in A3.t.values()])
    x, l = Ev.sift(odd); return ('inside' if l is None else 'OUTSIDE'), G.lead(odd), l
def draw(R, rnd):
    a = 1 | rnd.randrange(1 << R.K) & ~1; b = rnd.randrange(1 << R.K); c = rnd.randrange(1 << R.K) & ~1
    return (a, b, c, R.mul(unit_inv(R, a), R.add(1, R.mul(b, c))))
if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__)); src = open(os.path.join(here, 'own_pairs.py')).read().split("class Pair:")[0]
    ns = {'__file__': os.path.join(here, 'own_pairs.py'), '__name__': 'x'}
    with contextlib.redirect_stdout(io.StringIO()): exec(compile(src, 'own_pairs', 'exec'), ns)
    t1, c1, u = ns['t1'], ns['c1'], ns['u']; rnd = random.Random(220); t0 = time.time()
    print("1. control: free states"); 
    for R, N in ((F2(5), 3000), (F2(8), 600), (Z2(5), 1000), (Z2(8), 600), (Z2(12), 300)):
        c = collections.Counter()
        for _ in range(N):
            G = Free(R); X = [draw(R, rnd) for _ in range(3)]; X.append(mi(R, mm(R, mm(R, X[0], X[1]), X[2]))); c[tell(G, X)[0]] += 1
        print("  ", R.name, dict(c), round(time.time()-t0), "s", flush=True)
    print("2. our own pairs")
    for R, lim in ((F2(8), 40), (F2(12), 60), (F2(20), 90), (Z2(8), 40), (Z2(12), 60), (Z2(18), 80)):
        c = collections.Counter(); first = collections.Counter(); hit = []; t2 = time.time()
        while time.time()-t2 < lim:
            A, B = draw(R, rnd), draw(R, rnd); G = Own(R, A, B, t1, c1); X = [G.word(u[k], 1) for k in (1, 2, 3, 4)]
            if sum(c.values()) < 3:
                p = G.one
                for x in X: p = G.mul(p, x)
                assert p == G.one and G.mul(X[1], G.inv(X[1])) == G.one and G.mul(G.inv(X[2]), X[2]) == G.one
            r, l, s = tell(G, X); c[r] += 1
            if l: first[l[0]] += 1
            if r == 'OUTSIDE' and len(hit) < 2: hit.append((A, B, 'odd begins at step', l, 'left over at', s))
        print("  ", R.name, dict(c), "; odd run begins at step:", dict(sorted(first.items())[:8]), hit, round(time.time()-t0), "s", flush=True)
