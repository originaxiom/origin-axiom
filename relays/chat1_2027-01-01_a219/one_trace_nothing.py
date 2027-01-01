"""A219: if one trace is nothing, two loops cancel, and the odd run is even. Exact."""
import os, io, contextlib, random, collections, time, itertools
from fractions import Fraction as Fr
here = os.path.dirname(os.path.abspath(__file__)); a218 = os.path.join(os.path.dirname(here), 'chat1_2026-12-31_a218'); rnd = random.Random(228); t0 = time.time()
w = {'__file__': os.path.join(a218, 'where.py'), '__name__': 'x'}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(open(os.path.join(a218, 'where.py')).read().split("if __name__")[0], 'where', 'exec'), w)
look, qm, conj, val, b = w['look'], w['qm'], w['conj'], w['val'], w['b']; tk = b['tk']; red, inv, com = tk.red, tk.inv, tk.comm
print("1. the identity: put x4 = x2 undone, x3 = x2^-1 x1^-1 x2 into the odd run [[x1,x2],[x1,x2 x3]]")
x1, x2 = (1,), (2,); x3 = red((-2, -1, 2)); odd = com(com(x1, x2), com(x1, red(x2+x3))); c = com(x1, x2); print("   equals [c, x1^-1 c x1]:", odd == com(c, red((-1,)+c+(1,))), "; product of the four loops is one:", red(x1+x2+x3+(-2,)) == ())
d = com((-1,), c); print("   and that is a turned copy of [c, [x1^-1, c]]:", any(red(g+com(c, d)+inv(g)) == odd for n in range(4) for g in itertools.product((1, -1, 2, -2), repeat=n)) or red(odd) == red(com(c, red(d+c))))
print("2. which loops cancel, exact fractions")
v = b['v']                                                # the four loops are the half turn after these words
def unitpure(q, ax): n = sum(a*a for a in q); r = qm(qm(q, ax), conj(q)); return tuple(Fr(a, n) for a in r)
ax = [(0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
def rq(): 
    while True:
        q = tuple(rnd.randrange(-6, 7) for _ in range(4))
        if sum(a*a for a in q) % 2: return q
def loops(A, B, h): return [qm(val(v[k], A, B), h) for k in (1, 2, 3, 4)]
def cancels(X): return [(i+1, j+1) for i, j in itertools.combinations(range(4), 2) if qm(X[i], X[j]) in ((1, 0, 0, 0), (-1, 0, 0, 0))]
res = collections.defaultdict(collections.Counter)
for _ in range(60):
    q, r = rq(), rq(); p, s, t = unitpure(q, ax[0]), unitpure(q, ax[1]), unitpure(r, rnd.choice(ax))   # p and s at right angles, t any
    for nm, (p1, p2, p3) in (('tr AB = 0', (p, t, s)), ('tr A = 0', (p, s, t)), ('tr B = 0', (t, p, s)), ('A = -1', (p, p, t)), ('AB = -1 or 1', (p, t, p)), ('control, general', (p, t, unitpure(rq(), ax[2])))):
        res[nm][str(cancels(loops(qm(p1, p2), qm(p2, p3), p2)))] += 1
for nm in res: print("  ", nm, dict(res[nm]))
print("3. full reckoning, pairs with one trace exactly nothing, modulo 2^22"); K = 22; M = 1 << K; tab = collections.Counter()
md = lambda q: tuple(int(a.numerator*pow(a.denominator, -1, M) % M) for a in map(Fr, q))
while time.time()-t0 < 330:
    q, r = rq(), rq(); p, s, t = unitpure(q, ax[0]), unitpure(q, ax[1]), unitpure(r, ax[2]); pr = rnd.choice(((p, t, s), (p, s, t), (t, p, s))); A, B = md(qm(pr[0], pr[1])), md(qm(pr[1], pr[2])); tab[look(K, A, B)] += 1
print("  ", dict(tab), round(time.time()-t0), "s")
