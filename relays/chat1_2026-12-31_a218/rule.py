"""A218, third program: the full rule against the first-order span, and against the full reckoning. Exact."""
import os, io, contextlib, random, collections, time, itertools
here = os.path.dirname(os.path.abspath(__file__)); rnd = random.Random(224); t0 = time.time()
f = {'__name__': 'x'}; src = open(os.path.join(here, 'first_order.py')).read().split("tab = {}")[0]; exec(compile(src, 'first_order', 'exec'), f); ask, v2 = f['ask'], f['v2']
def rule(x, y, z):
    x, y, z = sorted((x, y, z), key=v2); e = v2(x); c = v2(z)-e
    if v2(y) != e or c < 1: return False
    return c+1 <= v2(x*x-y*y+z*z)-2*e <= 2*c
n = bad = 0; by = collections.defaultdict(collections.Counter)
for _ in range(40000):
    p = [(2*rnd.randrange(1 << 14)+1)*rnd.choice((1, -1)) << e for e in (0, rnd.choice((0, 0, 0, 1, 2)), rnd.choice((0, 1, 1, 2, 2, 3, 3, 4, 5, 6)))]; rnd.shuffle(p)
    r, s = rule(*p), ask(*p)[0]; n += 1; bad += r != s; w = sorted(map(v2, p)); by[(w[1]-w[0], w[2]-w[0])][r] += 1
print("1. rule against the first-order span:", n, "draws, differing:", bad); print("   share that tells when two are least and equal, by c:", {c: round(by[(0, c)][True]/max(1, sum(by[(0, c)].values())), 3) for c in range(1, 7)})
t = sum(rule(*(rnd.randrange(1, 1 << 20) for _ in range(3))) for _ in range(200000)); print("   share of all near pairs (x, y, z drawn evenly):", round(t/200000, 4))
w = {'__file__': os.path.join(here, 'where.py'), '__name__': 'x'}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(open(os.path.join(here, 'where.py')).read().split("if __name__")[0], 'where', 'exec'), w)
look, qm, conj, ax = w['look'], w['qm'], w['conj'], [(0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]; K = 24; M = 1 << K
def unit(q): n = sum(a*a for a in q); r = qm(q, q); return tuple(a*pow(n, -1, M) % M for a in r)
def small(k): return unit(tuple(rnd.randrange(-60, 61)*(1 << k)+(i == 0) for i in range(4)))
sg = lambda a: a-M if a >= M//2 else a
print("2. rule read off the three traces, against the full reckoning, modulo 2^%d" % K, flush=True); tab = collections.Counter(); differ = []
while time.time()-t0 < 330:
    A, B = qm(small(rnd.choice((1, 1, 2))), ax[0], M), qm(small(rnd.choice((1, 1, 2))), ax[1], M); T = [sg(2*q[0] % M) for q in (A, B, qm(A, B, M))]
    if not all(T): continue
    vs = sorted(map(v2, T))
    if not (vs[0] == vs[1] < vs[2]) and rnd.random() < .85: continue
    got = look(K, A, B); r = rule(*T); tab[(got, r)] += 1
    if got != 'nothing' and (got == 'TELLS') != r: differ.append((vs, v2(T[0]**2+0) and [v2(a) for a in T], got, r))
print("   (reckoned, rule):", {str(k): v for k, v in tab.items()}, "; differing:", differ[:6], round(time.time()-t0), "s", flush=True)
print("3. elsewhere, general pairs"); K2 = 18; M2 = 1 << K2; c = collections.defaultdict(collections.Counter); red = lambda q: tuple(a % M2 for a in q)
def anyunit():
    while True:
        q = tuple(rnd.randrange(-60, 61) for _ in range(4))
        if sum(a*a for a in q) % 2: return red(unit(q))
half = [(1, 0, 0, 0)]+ax
while time.time()-t0 < 560:
    A, B = (qm(red(small(rnd.choice((1, 1, 2)))), rnd.choice(half), M2) for _ in range(2)); a, b = (tuple(t % 2 for t in q) for q in (A, B))
    if a != b and (1, 0, 0, 0) not in (a, b): continue
    tag = 'both near one' if a == b == (1, 0, 0, 0) else 'near a pair that commutes, not both near one'; c[tag][look(K2, A, B)] += 1
for k in c: print("  ", k, dict(c[k]))
