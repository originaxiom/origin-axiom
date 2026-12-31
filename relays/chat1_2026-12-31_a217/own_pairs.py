"""A217, second program. 1: one found state looked at by another road. 2: pairs A, B of our own two records."""
import os, sys, io, contextlib, importlib.util, collections, itertools, time
import numpy as np
here = os.path.dirname(os.path.abspath(__file__)); prev = os.path.join(os.path.dirname(here), 'chat1_2026-12-31_a216')
def load(p, n):
    s = importlib.util.spec_from_file_location(n, os.path.join(p, n+'.py')); m = importlib.util.module_from_spec(s)
    with contextlib.redirect_stdout(io.StringIO()): s.loader.exec_module(m)
    return m
fs = load(here, 'finite_states'); st = load(prev, 'states'); tk = st.tk
t0 = time.time()
print("1. THE FOUND STATE, by plain polynomials, no tables")
K = 5
def pm(a, b): return sum(((a >> i & 1)*0) for i in range(0))+__import__('functools').reduce(lambda r, i: r ^ (a << i if b >> i & 1 else 0), range(K), 0) & (1 << K)-1
def mm(A, B): return (pm(A[0], B[0]) ^ pm(A[1], B[2]), pm(A[0], B[1]) ^ pm(A[1], B[3]), pm(A[2], B[0]) ^ pm(A[3], B[2]), pm(A[2], B[1]) ^ pm(A[3], B[3]))
mi = lambda A: (A[3], A[1], A[2], A[0]); one = (1, 0, 0, 1)
X = {1: (19, 3, 4, 11), 2: (13, 5, 4, 25), 3: (19, 6, 30, 19)}
print("   determinants:", [pm(A[0], A[3]) ^ pm(A[1], A[2]) for A in X.values()])
def ev(w):
    M = one
    for x in w: M = mm(M, X[abs(x)] if x > 0 else mi(X[-x]))
    return M
c = collections.defaultdict(collections.Counter)
for e in tk.el: c[tk.kind(e)][ev(e)] += 1
for k in c: print("  ", k, "runs of the 84 give:", dict(c[k]))
# long random even runs: brackets of all four loops in any order with random turns, and products
rng = np.random.default_rng(5); red, inv = tk.red, tk.inv; loops = [(1,), (2,), (3,), (-3, -2, -1)]
def rw(n): return red(tuple(int(rng.choice([1, 2, 3, -1, -2, -3])) for _ in range(n)))
even = collections.Counter(); odd = collections.Counter(); o0 = tk.comm(tk.comm((1,), (2,)), tk.comm((1,), (2, 3)))
def turn(u, w): return red(u+w+inv(u))
for _ in range(3000):
    p = rng.permutation(4); L = [turn(rw(int(rng.integers(6))), loops[i]) for i in p]
    w = tk.comm(tk.comm(tk.comm(L[0], L[1]), L[2]), L[3]); w = turn(rw(int(rng.integers(6))), w); assert tk.hid(w)
    even[ev(w)] += 1; odd[ev(red(w+turn(rw(int(rng.integers(6))), o0)))] += 1
print("   3000 long even runs give:", dict(even)); print("   3000 long odd runs give:", dict(odd))
print("   nothing in common:", not set(even) & set(odd), round(time.time()-t0), "s", flush=True)

print("2. OUR OWN PAIRS A, B")
# the seam's four loops as automorphisms of the free group on a, b (found in A216, check.py)
tw = (1, 2)*3; bk = {3: (3,), 2: (3, 2), 1: (3, 2, 1)}
for form in (0, 1):
    Y = {4: tw}
    for i, q in bk.items(): qi = tuple(-k for k in reversed(q)); Y[i] = q+tw+qi if form == 0 else qi+tw+q
    od = next((o for o in itertools.permutations((1, 2, 3, 4)) if st.act(sum((Y[i] for i in o), ())) == st.I2), None)
    if od: break
tau = {k: st.act(Y[i]) for k, i in zip((1, 2, 3, 4), od)}
t1 = tau[1]; c1 = st.inner(st.comp(t1, t1)); assert c1 is not None
t1i = None
for k in range(1, 5): pass
# x_k = inner(u_k) after x_1
neg = lambda f: st.act(tuple(-s for s in reversed(Y[od[0]])))
u = {k: st.inner(st.comp(tau[k], neg(None))) for k in (1, 2, 3, 4)}; assert u[1] == () and all(v is not None for v in u.values())
print("   the half turn done twice is the word", c1, "; the others differ from it by", {k: v for k, v in u.items() if k > 1})
class Pair:
    """the group of a pair with the half turn joined: elements p + size*e, p an encoded matrix, e = 0, 1"""
    def __init__(s, m, A, B):
        s.m, s.S = m, m.size; s.size = 2*m.size; inv_ = lambda x: int(m.inv(x)); g = {1: A, 2: B, -1: inv_(A), -2: inv_(B)}
        s.val = lambda w: __import__('functools').reduce(lambda M, x: int(m.mul(M, g[x])), w, m.one())
        A2, B2 = s.val(t1[0]), s.val(t1[1]); s.al = np.full(m.size, -1, dtype=np.int64); s.al[m.one()] = m.one(); fr = np.array([m.one()])
        s.ok = True; pr = [(A, A2), (B, B2), (inv_(A), inv_(A2)), (inv_(B), inv_(B2))]
        while len(fr):
            nx = []
            for x, y in pr:
                n = m.mul(fr, x); v = m.mul(s.al[fr], y); new = s.al[n] < 0; s.al[n[new]] = v[new]
                if (s.al[n] != v).any(): s.ok = False; return
                nx.append(n[new])
            fr = np.unique(np.concatenate(nx))
        s.c = s.val(c1); s.ci = inv_(s.c); s.X = [s.val(u[k])+s.S for k in (1, 2, 3, 4)]
    def one(s): return s.m.one()
    def mul(s, x, y):
        x, y = np.broadcast_arrays(np.asarray(x), np.asarray(y)); p, e = x % s.S, x//s.S; q, f = y % s.S, y//s.S
        q = np.where(e == 1, s.al[q], q); r = s.m.mul(p, q); r = np.where((e == 1) & (f == 1), s.m.mul(r, s.c), r); return r+s.S*((e+f) % 2)
    def inv(s, x):
        x = np.asarray(x); p, e = x % s.S, x//s.S; pi = s.m.inv(p)
        # (p,1)^-1 = (c^-1 al(p^-1), 1) : (p,1)(q,1) = p al(q) c = 1 -> al(q) = p^-1 c^-1 ; al of al is conj by c
        q = s.m.mul(s.m.mul(s.ci, s.al[s.m.mul(pi, s.ci)]), s.c)
        return np.where(e == 1, q+s.S, pi)
    def com(s, x, y): return s.mul(s.mul(x, y), s.mul(s.inv(x), s.inv(y)))
def draw(R, m, rng, iv, un, non, two):
    while True:
        a, b, c_ = int(rng.choice(un if two else R.n)), int(rng.integers(R.n)), int(rng.choice(non) if two else rng.integers(R.n))
        if a in iv: return int(m.enc(a, b, c_, int(R.M[iv[a], R.A[m.one1, R.M[b, c_]]])))
def run(R, N, rng):
    m = fs.make(R); n = R.n; un = [x for x in range(n) if any(R.M[x, y] == m.one1 for y in range(n))]
    iv = {x: [y for y in range(n) if R.M[x, y] == m.one1][0] for x in un}; non = [x for x in range(n) if x not in iv]
    c = collections.Counter(); hits = []
    for t in range(N):
        A, B = (draw(R, m, rng, iv, un, non, t % 4 != 0) for _ in range(2)); P = Pair(m, A, B)
        if not P.ok: c['half turn does not go over'] += 1; continue
        if t < 3:
            a_, b_ = P.X[1], P.X[2]; assert int(P.mul(a_, P.inv(a_))) == P.one() and int(P.mul(P.inv(b_), b_)) == P.one()
            pr = P.one()
            for x in P.X: pr = int(P.mul(pr, x))
            assert pr == P.one()
        r = fs.tell(P, *P.X[:3]); k = 'nothing' if r is None else ('inside' if r[0] else 'OUTSIDE'); c[k] += 1
        if k == 'OUTSIDE' and len(hits) < 2: hits.append(([tuple(int(v) for v in m.dec(x)) for x in (A, B)], r[1:]))
    print("  ", R.name, dict(c), "first outside:", hits, round(time.time()-t0), "s", flush=True)
rng = np.random.default_rng(218)
for R, N in ((fs.Zn(8), 300), (fs.F2t(3), 300), (fs.Zn(16), 300), (fs.F2t(4), 400), (fs.Ram(4, 2, 0, 'r2'), 200), (fs.Ram(4, -2, 2, 'i'), 200), (fs.F2t(5), 500), (fs.Zn(32), 200),
             (fs.Ram(5, 2, 0, 'r2'), 200), (fs.Ram(5, -2, 2, 'i'), 200), (fs.F2t(6), 150)):
    run(R, N, rng)
