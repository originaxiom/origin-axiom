"""A217, fifth program: the smallest telling pair of our own, and a check by plain multiplication of words. Exact."""
import os, io, contextlib, importlib.util, collections, itertools, random, time
here = os.path.dirname(os.path.abspath(__file__)); prev = os.path.join(os.path.dirname(here), 'chat1_2026-12-31_a216')
def load(p, n):
    s = importlib.util.spec_from_file_location(n, os.path.join(p, n+'.py')); m = importlib.util.module_from_spec(s)
    with contextlib.redirect_stdout(io.StringIO()): s.loader.exec_module(m)
    return m
dp = load(here, 'deep'); st = load(prev, 'states'); tk = st.tk
src = open(os.path.join(here, 'own_pairs.py')).read().split("class Pair:")[0]; ns = {'__file__': os.path.join(here, 'own_pairs.py'), '__name__': 'x'}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(src, 'own_pairs', 'exec'), ns)
t1, c1, u, tau = ns['t1'], ns['c1'], ns['u'], ns['tau']; rnd = random.Random(221); t0 = time.time()
def evens(G, X):
    g3 = X[:3]; R = [dp.Sub(G, g3).add([x]) for x in X]; Ev = dp.Sub(G, g3)
    for a, b in itertools.combinations(range(4), 2):
        A2 = dp.Sub(G, g3).add([dp.com(G, n, X[b]) for n in R[a].t.values()]); r = [k for k in range(4) if k not in (a, b)]
        for c, d in (r, r[::-1]):
            A3 = dp.Sub(G, g3).add([dp.com(G, n, X[c]) for n in A2.t.values()]); Ev.add([dp.com(G, n, X[d]) for n in A3.t.values()])
    return Ev
def look(K, A, B):
    """does the matrix of w alone tell, modulo t^K ; and how many steps the even matrices have"""
    R = dp.F2(K); cut = lambda M: tuple(x & R.mask for x in M); A, B = cut(A), cut(B); G = dp.Own(R, A, B, t1, c1); X = [G.word(u[k], 1) for k in (1, 2, 3, 4)]
    Ev = evens(G, X); odd = dp.com(G, dp.com(G, X[0], X[1]), dp.com(G, X[0], G.mul(X[1], X[2]))); both = Ev.sift(odd)[1] is not None
    F = dp.Free(R); P = dp.Sub(F, [A, B]).add([x[0] for x in Ev.t.values()]); return both, P.sift(odd[0])[1] is not None, len(P.t)
R20 = dp.F2(20); best = None; n = tells = alone = 0
while time.time()-t0 < 330:
    A, B = dp.draw(R20, rnd), dp.draw(R20, rnd)
    if rnd.random() < .6: A, B = (tuple(x & 63 for x in M) for M in (A, B)); A, B = ((M[0], M[1], M[2], R20.mul(dp.unit_inv(R20, M[0]), 1 ^ R20.mul(M[1], M[2]))) for M in (A, B))
    n += 1; both, al, s = look(20, A, B); tells += both; alone += al
    if not al: continue
    lo = next(K for K in range(4, 21) if look(K, A, B)[1]); s = look(lo, A, B)[2]
    if best is None or (s, lo) < best[:2]: best = (s, lo, A, B)
print("pairs", n, "; tell with the half turn beside:", tells, "; tell by the matrix of w alone:", alone, round(time.time()-t0), "s")
s, K, A, B = best; R = dp.F2(K); A, B = (tuple(x & R.mask for x in M) for M in (A, B)); print("smallest kept: t^%d = 0 ; even matrices 2^%d ; A =" % (K, s), A, " B =", B)
# plain road
def pm(a, b):
    r = 0
    for i in range(K):
        if b >> i & 1: r ^= a << i
    return r % (1 << K)
def mul(P, Q): return (pm(P[0], Q[0]) ^ pm(P[1], Q[2]), pm(P[0], Q[1]) ^ pm(P[1], Q[3]), pm(P[2], Q[0]) ^ pm(P[3], Q[2]), pm(P[2], Q[1]) ^ pm(P[3], Q[3]))
one = (1, 0, 0, 1); print("determinants", [pm(M[0], M[3]) ^ pm(M[1], M[2]) for M in (A, B)]); g = {1: A, 2: B, -1: (A[3], A[1], A[2], A[0]), -2: (B[3], B[1], B[2], B[0])}
def val(w):
    M = one
    for x in w: M = mul(M, g[x])
    return M
taui = {k: st.act(tuple(-q for q in reversed(ns['Y'][i]))) for k, i in zip((1, 2, 3, 4), ns['od'])}
def word(run):                                            # the run as a word w in the two letters, by free reduction
    f = st.I2
    for x in run: f = st.comp(f, tau[x] if x > 0 else taui[-x])
    return st.inner(f)
got = collections.defaultdict(collections.Counter); L = collections.Counter()
for e in tk.el: w = word(e); L[len(w)] += 1; got[tk.kind(e)][val(w)] += 1
print("the 84:", {k: (sum(v.values()), "runs,", len(v), "matrices") for k, v in got.items()}, "; nothing in common:", not set(got['odd']) & set(got['even']))
loops = [(1,), (2,), (3,), (-3, -2, -1)]; o0 = tk.comm(tk.comm((1,), (2,)), tk.comm((1,), (2, 3))); red, inv, com = tk.red, tk.inv, tk.comm
turn = lambda q, w: red(q+w+inv(q)); rw = lambda m: red(tuple(rnd.choice((1, 2, 3, -1, -2, -3)) for _ in range(m))); more = 0
while time.time()-t0 < 520 and more < 1500:
    p = rnd.sample(range(4), 4); q = [turn(rw(rnd.randrange(3)), loops[i]) for i in p]; e = com(com(com(q[0], q[1]), q[2]), q[3]) if rnd.random() < .5 else com(com(q[0], q[1]), com(q[2], q[3]))
    if rnd.random() < .5: e = red(e+turn(rw(rnd.randrange(3)), o0))
    w = word(e)
    if w is None: print('not inner?'); break
    got[tk.kind(e)][val(w)] += 1; more += 1
print("with", more, "longer ones:", {k: (sum(v.values()), "runs,", len(v), "matrices") for k, v in got.items()}, "; nothing in common:", not set(got['odd']) & set(got['even']), round(time.time()-t0), "s")
if len(got['even']) < 20:
    for k in got: print("  ", k, dict(got[k].most_common(8)))
