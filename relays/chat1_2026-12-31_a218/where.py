"""A218, second program: general pairs of unit matrices (two-adic, modulo 2^K), sorted by where they stand. Exact.
Uses the steps and the four loops of A217 (deep.py, beside.py)."""
import os, io, contextlib, importlib.util, collections, itertools, random, time, sys
here = os.path.dirname(os.path.abspath(__file__)); a217 = os.path.join(os.path.dirname(here), 'chat1_2026-12-31_a217')
src = open(os.path.join(a217, 'beside.py')).read().split("t0 = time.time(); rnd = random.Random(222)")[0]; b = {'__file__': os.path.join(a217, 'beside.py'), '__name__': 'x'}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(src, 'beside', 'exec'), b)
dp, st, qm, conj, val, Q, evens, ns = b['dp'], b['st'], b['qm'], b['conj'], b['val'], b['Q'], b['evens'], b['ns']; t1, c1, u = ns['t1'], ns['c1'], ns['u']
class Own:                                                # a pair with the half turn joined: (p, p after x1, e), as in A217
    def __init__(s, K, A, B):
        s.F = Q(K); M = s.M = s.F.M; s.one = (s.F.one, s.F.one, 0); s.A, s.B = A, B; s.A1, s.B1 = val(t1[0], A, B, M), val(t1[1], A, B, M)
        s.C = (val(c1, A, B, M), val(c1, s.A1, s.B1, M)); s.Ci = tuple(s.F.inv(x) for x in s.C)
    def word(s, w, e): return (val(w, s.A, s.B, s.M), val(w, s.A1, s.B1, s.M), e)
    def mul(s, x, y):
        m = s.F.mul; q = (y[1], m(m(s.C[0], y[0]), s.Ci[0])) if x[2] else y; r = (m(x[0], q[0]), m(x[1], q[1]))
        if x[2] and y[2]: r = (m(r[0], s.C[0]), m(r[1], s.C[1]))
        return (*r, x[2] ^ y[2])
    def inv(s, x): q = (s.F.inv(x[0]), s.F.inv(x[1])); return (*q, 0) if not x[2] else s.mul((*s.Ci, 1), (*q, 0))
    def lead(s, x):
        if x[2]: return (-1, 0, 0)
        k = [(l[0], i, l[1]) for i, l in enumerate((s.F.lead(x[0]), s.F.lead(x[1]))) if l]; return min(k) if k else None
def look(K, A, B):
    G = Own(K, A, B); X = [G.word(u[k], 1) for k in (1, 2, 3, 4)]; Ev = evens(G, X); o = dp.com(G, dp.com(G, X[0], X[1]), dp.com(G, X[0], G.mul(X[1], X[2])))
    if G.F.lead(o[0]) is None: return 'nothing'
    P = dp.Sub(G.F, [A, B]).add([x[0] for x in Ev.t.values()]); return 'inside' if P.sift(o[0])[1] is None else 'TELLS'
if __name__ == '__main__':
    K = 26; M = 1 << K; rnd = random.Random(223); t0 = time.time(); ax = [(0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
    def turnq(near):
        while True:
            q = tuple(rnd.randrange(-60, 61)*(2 << near >> 1)+(i == 0) if near else rnd.randrange(-60, 61) for i in range(4)); n = sum(t*t for t in q)
            if n % 2: return q, n
    def pure(): q, n = turnq(0); r = qm(qm(q, rnd.choice(ax)), conj(q)); return tuple(t*pow(n, -1, M) % M for t in r)
    def small(k):                                         # a unit that is one modulo 2^k : q q / |q|^2, q = 1 + 2^k ...
        q, n = turnq(k); r = qm(q, q); return tuple(t*pow(n, -1, M) % M for t in r)
    v = lambda t: min(K, ((t % M) & -(t % M)).bit_length()-1) if t % M else K
    print("0. control: the pair of A217:", look(20, tuple(t % (1 << 20) for t in (-2*pow(3, -1, 1 << 20), 0, -2*pow(3, -1, 1 << 20), pow(3, -1, 1 << 20))), tuple(t*pow(15, -1, 1 << 20) % (1 << 20) for t in (-14, 3, 2, -4))))
    print("1. general pairs, products of pure units, by residue modulo two"); c = collections.defaultdict(collections.Counter); names = {(1, 0, 0, 0): '1', (0, 1, 0, 0): 'i', (0, 0, 1, 0): 'j', (0, 0, 0, 1): 'k'}
    while time.time()-t0 < 230:
        A = B = (1, 0, 0, 0)
        for _ in range(rnd.randrange(1, 5)): A = qm(A, pure(), M)
        for _ in range(rnd.randrange(1, 5)): B = qm(B, pure(), M)
        a, d = names[tuple(t % 2 for t in A)], names[tuple(t % 2 for t in B)]; tag = 'beside the common point' if '1' not in (a, d) and a != d else 'elsewhere'
        c[tag][look(K, A, B)] += 1
    for t in c: print("  ", t, dict(c[t]))
    print("2. beside the common point: A = i(1 + 2^k ..), B = j(1 + 2^l ..), by v(x), v(y), v(z) of the three traces", round(time.time()-t0), "s", flush=True); tab = collections.defaultdict(collections.Counter)
    while time.time()-t0 < 520:
        A, B = qm(small(rnd.choice((1, 1, 2, 3))), ax[0], M), qm(small(rnd.choice((1, 1, 2, 3))), ax[1], M); z = qm(A, B, M)
        w = sorted(v(2*t[0]) for t in (A, B, z)); tab[tuple(w)][look(K, A, B)] += 1
    for w in sorted(tab): print("  ", w, dict(tab[w]))
    by = collections.defaultdict(collections.Counter)
    for w, x in tab.items(): by[(w[1]-w[0], w[2]-w[0])].update(x)
    print("   by differences:", {k: dict(x) for k, x in sorted(by.items())})
