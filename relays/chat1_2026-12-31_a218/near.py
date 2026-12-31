"""A218, fourth program: the mended rule, against the first-order span and, for pairs really near, against the full reckoning. Exact."""
import os, io, contextlib, random, collections, time
here = os.path.dirname(os.path.abspath(__file__)); rnd = random.Random(225); t0 = time.time()
f = {'__name__': 'x'}; exec(compile(open(os.path.join(here, 'first_order.py')).read().split("tab = {}")[0], 'first_order', 'exec'), f); ask, v2 = f['ask'], f['v2']
def rule(x, y, z):
    x, y, z = sorted((x, y, z), key=v2); return v2(x) == v2(y) < v2(z) and v2(x*x-y*y) != 2*v2(z)-0*v2(x) if False else (v2(x) == v2(y) < v2(z) and v2(x*x-y*y)-2*v2(x) != 2*(v2(z)-v2(x)))
n = bad = 0
for _ in range(40000):
    p = [(2*rnd.randrange(1 << 14)+1)*rnd.choice((1, -1)) << e for e in (0, rnd.choice((0, 0, 0, 1, 2)), rnd.choice((0, 1, 1, 2, 2, 3, 3, 4, 5, 6)))]; rnd.shuffle(p); n += 1; bad += rule(*p) != ask(*p)[0]
print("1. mended rule against the first-order span:", n, "draws, differing:", bad)
print("   share of near pairs that tell:", round(sum(rule(*(rnd.randrange(1, 1 << 20) for _ in range(3))) for _ in range(200000))/200000, 4))
w = {'__file__': os.path.join(here, 'where.py'), '__name__': 'x'}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(open(os.path.join(here, 'where.py')).read().split("if __name__")[0], 'where', 'exec'), w)
look, qm, ax = w['look'], w['qm'], [(0, 1, 0, 0), (0, 0, 1, 0)]; tab = collections.defaultdict(collections.Counter); differ = []
def go(e0, K, cs, lim):
    M = 1 << K; sg = lambda a: a-M if a >= M//2 else a
    def small(k): q = tuple(rnd.randrange(-500, 501)*(1 << k)+(i == 0) for i in range(4)); r = qm(q, q); n = sum(a*a for a in q); return tuple(a*pow(n, -1, M) % M for a in r)
    t1 = time.time()
    while time.time()-t1 < lim:
        A, B = qm(small(e0-2), ax[0], M), qm(small(e0-2), ax[1], M); T = [sg(2*q[0] % M) for q in (A, B, qm(A, B, M))]
        if not all(T): continue
        x, y, z = sorted(T, key=v2); e = v2(x); c = v2(z)-e
        if e < e0: continue
        kind = 'other' if v2(y) != e or c < 1 else ('c=%d' % c + (' exception' if not rule(*T) else ''))
        if kind not in cs or sum(tab[(e0, kind)].values()) >= cs[kind]: continue
        got = look(K, A, B); r = rule(*T); tab[(e0, kind)][(got, 'rule: tells' if r else 'rule: does not')] += 1
        if got != 'nothing' and (got == 'TELLS') != r: differ.append((e0, sorted(map(v2, T)), v2(x*x-y*y), got))
go(6, 44, {'c=1': 14, 'c=2': 14, 'c=2 exception': 14, 'other': 14}, 260); go(8, 56, {'c=2': 8, 'c=2 exception': 8, 'c=3': 8, 'c=3 exception': 8}, 280)
print("2. near pairs, traces divisible by 2^e0:"); [print("   e0 =", k[0], k[1], {str(a): b for a, b in v.items()}) for k, v in sorted(tab.items())]; print("   differing:", differ, round(time.time()-t0), "s")
