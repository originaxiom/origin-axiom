"""A217, sixth program: the cold reader's pair made again, and pairs of unit matrices beside the common point and elsewhere. Exact.
Quaternions a + b i + c j + d k. Two-adic steps: u_n = those that are one modulo the n-th power of 1 + i in the ring with the halves."""
import os, io, contextlib, importlib.util, collections, itertools, random, time
from fractions import Fraction as Fr
here = os.path.dirname(os.path.abspath(__file__)); prev = os.path.join(os.path.dirname(here), 'chat1_2026-12-31_a216')
def load(p, n):
    s = importlib.util.spec_from_file_location(n, os.path.join(p, n+'.py')); m = importlib.util.module_from_spec(s)
    with contextlib.redirect_stdout(io.StringIO()): s.loader.exec_module(m)
    return m
dp = load(here, 'deep'); st = load(prev, 'states'); tk = st.tk
src = open(os.path.join(here, 'own_pairs.py')).read().split("class Pair:")[0]; ns = {'__file__': os.path.join(here, 'own_pairs.py'), '__name__': 'x'}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(src, 'own_pairs', 'exec'), ns)
tau, Y, od = ns['tau'], ns['Y'], ns['od']; taui = {k: st.act(tuple(-q for q in reversed(Y[i]))) for k, i in zip((1, 2, 3, 4), od)}
half = ((-1,), (-2,)); v = {k: st.inner(st.comp(tau[k], half)) for k in tau}; assert all(x is not None for x in v.values())
print("the four loops are the half turn after the words", v)
def qm(x, y, M=None):
    a, b, c, d = x; e, f, g, h = y; r = (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g, a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e); return r if M is None else tuple(t % M for t in r)
conj = lambda x: (x[0], -x[1], -x[2], -x[3])
def word(run):
    f = st.I2
    for x in run: f = st.comp(f, tau[x] if x > 0 else taui[-x])
    return st.inner(f)
def val(w, A, B, M=None):
    g = {1: A, 2: B, -1: conj(A), -2: conj(B)}; r = (1, 0, 0, 0)
    for x in w: r = qm(r, g[x], M)
    return r if M is None else tuple(t % M for t in r)
class Q:                                                  # unit quaternions modulo 2^K, by steps
    def __init__(s, K): s.K, s.M, s.one = K, 1 << K, (1, 0, 0, 0)
    def mul(s, x, y): return qm(x, y, s.M)
    def inv(s, x): return tuple(t % s.M for t in conj(x))
    def lead(s, x):
        M = s.M; y = [((t-(i == 0)) % M) for i, t in enumerate(x)]; y = [t-M if t >= M//2 else t for t in y]; n = sum(t*t for t in y)
        if not any(y): return None
        n = (n & -n).bit_length()-1
        if n >= 2*s.K: return None                        # one, in the ring with the halves
        z = tuple(y); p = (1, -1, 0, 0)
        for _ in range(n): z = qm(p, z)
        z = [2*t for t in z]; z = [t >> n for t in z]     # twice the element, whole
        hf = z[0] & 1; z = [(t-hf)//2 for t in z]; pr = sum(z) & 1
        return (n, 0) if hf else (n, 1)
def evens(G, X):
    g3 = X[:3]; R = [dp.Sub(G, g3).add([x]) for x in X]; Ev = dp.Sub(G, g3)
    for a, b in itertools.combinations(range(4), 2):
        A2 = dp.Sub(G, g3).add([dp.com(G, n, X[b]) for n in R[a].t.values()]); r = [k for k in range(4) if k not in (a, b)]
        for c, d in (r, r[::-1]):
            A3 = dp.Sub(G, g3).add([dp.com(G, n, X[c]) for n in A2.t.values()]); Ev.add([dp.com(G, n, X[d]) for n in A3.t.values()])
    return Ev
def look(K, A, B, h):                                     # h: the pure unit that turns A, B into their inverses
    G = Q(K); X = [qm(val(v[k], A, B, G.M), h, G.M) for k in (1, 2, 3, 4)]; Ev = evens(G, X); o = dp.com(G, dp.com(G, X[0], X[1]), dp.com(G, X[0], G.mul(X[1], X[2])))
    if G.lead(o) is None: return 'nothing', len(Ev.t)
    return ('inside' if Ev.sift(o)[1] is None else 'TELLS'), len(Ev.t)
t0 = time.time(); rnd = random.Random(222)
print("1. THE READER'S PAIR"); A = tuple(Fr(t, 3) for t in (-2, 0, -2, 1)); B = tuple(Fr(t, 15) for t in (-14, 3, 2, -4)); M = 2048
rem = lambda x: tuple(t.numerator*pow(t.denominator, -1, M) % M for t in map(Fr, x)); print("   lengths", sum(t*t for t in A), sum(t*t for t in B), "; modulo 2:", [t % 2 for t in rem(A)], [t % 2 for t in rem(B)])
c = collections.defaultdict(collections.Counter)
for e in tk.el: c[tk.kind(e)][rem(val(word(e), A, B))] += 1
for k in c: print("   the 84, exact fractions, then the remainder modulo 2^11:", k, dict(c[k]))
Am, Bm = rem(A), rem(B); loops = [(1,), (2,), (3,), (-3, -2, -1)]; o0 = tk.comm(tk.comm((1,), (2,)), tk.comm((1,), (2, 3))); red, inv, com = tk.red, tk.inv, tk.comm
turn = lambda q, w: red(q+w+inv(q)); rw = lambda m: red(tuple(rnd.choice((1, 2, 3, -1, -2, -3)) for _ in range(m)))
for _ in range(1500):
    p = rnd.sample(range(4), 4); q = [turn(rw(rnd.randrange(3)), loops[i]) for i in p]; e = com(com(com(q[0], q[1]), q[2]), q[3]) if rnd.random() < .5 else com(com(q[0], q[1]), com(q[2], q[3]))
    if rnd.random() < .5: e = red(e+turn(rw(rnd.randrange(3)), o0))
    c[tk.kind(e)][val(word(e), Am, Bm, M)] += 1
print("   with 1500 longer ones:", {k: sorted(x) for k, x in c.items()}, "; nothing in common:", not set(c['odd']) & set(c['even']))
p2 = rem(tuple(Fr(t, 3) for t in (0, 2, 1, 2))); assert qm(qm(p2, Am, M), conj(p2), M) == tuple(t % M for t in conj(Am)) and qm(qm(p2, Bm, M), conj(p2), M) == tuple(t % M for t in conj(Bm))
print("   by my own steps, modulo 2^11:", look(11, Am, Bm, p2), round(time.time()-t0), "s", flush=True)
print("2. THE READER'S WHOLE-NUMBER STATE WITH FOUR DIFFERENT HOLES, modulo 2^14")
R = dp.Z2(14); X = [tuple(t % (1 << 14) for t in x) for x in ((1, 4, -12, -47), (-191, 12, 3804, -239), (49, -4, -796, 65))]; X.append(dp.mi(R, dp.mm(R, dp.mm(R, X[0], X[1]), X[2]))); print("  ", dp.tell(dp.Free(R), X))
print("3. PAIRS OF UNIT MATRICES A = p1 p2, B = p2 p3, by where p1, p2, p3 stand modulo 2")
K = 20; Mk = 1 << K; ax = {'i': (0, 1, 0, 0), 'j': (0, 0, 1, 0), 'k': (0, 0, 0, 1)}
def pure(u, near):                                        # turn the axis u by a whole quaternion of odd length; near: that is one modulo 2 (or 4)
    while True:
        s = 2*near; q = tuple(rnd.randrange(-40, 41)*s+(i == 0) for i in range(4)) if near else tuple(rnd.randrange(-40, 41) for _ in range(4)); n = sum(t*t for t in q)
        if n % 2: break
    r = qm(qm(q, ax[u]), conj(q)); return tuple(t*pow(n, -1, Mk) % Mk for t in r)
for tag, axes, near in (('i,j,k: beside the common point', 'ijk', 1), ('i,j,k: closer still', 'ijk', 2), ('i,j,k, any odd turn', 'ijk', 0), ('i,i,j', 'iij', 1), ('i,j,i', 'iji', 1), ('i,i,i: beside a pair that commutes', 'iii', 1), ('i,i,j any odd turn', 'iij', 0), ('i,i,i any odd turn', 'iii', 0)):
    c = collections.Counter(); t1 = time.time()
    while time.time()-t1 < 38 and sum(c.values()) < 400:
        p = [pure(u, near) for u in axes]; r = look(K, qm(p[0], p[1], Mk), qm(p[1], p[2], Mk), p[1]); c[r[0]] += 1
    print("  ", tag, dict(c), round(time.time()-t0), "s", flush=True)
