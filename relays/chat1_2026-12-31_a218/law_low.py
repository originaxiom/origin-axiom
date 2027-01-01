"""A218, sixth program: the lowest edge, e = 2, which the fifth program never reached (its pairs all had e of 3 and more). Exact.
Expected, as in EXPECT4: the law holds. Counts against the reader: one pair that differs."""
import os, io, contextlib, random, collections, time
here = os.path.dirname(os.path.abspath(__file__)); rnd = random.Random(227); t0 = time.time()
v2 = lambda n: (n & -n).bit_length()-1 if n else 10**6
def law(x, y, z): x, y, z = sorted((x, y, z), key=v2); e = v2(x); return v2(y) == e < v2(z) < 2*e and v2(x*x-y*y) != 2*v2(z)
w = {'__file__': os.path.join(here, 'where.py'), '__name__': 'x'}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(open(os.path.join(here, 'where.py')).read().split("if __name__")[0], 'where', 'exec'), w)
look, qm, conj, ax = w['look'], w['qm'], w['conj'], [(0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]; K = 22; M = 1 << K; sg = lambda a: a-M if a >= M//2 else a
def pure():
    while True:
        q = tuple(rnd.randrange(-60, 61) for _ in range(4)); n = sum(a*a for a in q)
        if n % 2: r = qm(qm(q, rnd.choice(ax)), conj(q)); return tuple(a*pow(n, -1, M) % M for a in r)
def draw():
    r = (1, 0, 0, 0)
    for _ in range(rnd.randrange(2, 6)): r = qm(r, pure(), M)
    return r
tab = collections.defaultdict(collections.Counter); differ = []; want = {(3, False): 10, (3, True): 6, (4, False): 8, (4, True): 5, (5, False): 6, (6, False): 4, 'others, e of the least alone or all equal': 12}
while time.time()-t0 < 480 and any(want.values()):
    A, B = draw(), draw(); a, b = (tuple(t % 2 for t in q) for q in (A, B))
    if a == b or (1, 0, 0, 0) in (a, b): continue
    T = [sg(2*q[0] % M) for q in (A, B, qm(A, B, M))]
    if not all(T): continue
    x, y, z = sorted(T, key=v2)
    if v2(x) != 2: continue
    k = (v2(z), v2(x*x-y*y) == 2*v2(z)) if v2(y) == 2 < v2(z) else 'others, e of the least alone or all equal'
    if not want.get(k): continue
    got = look(K, A, B)
    if got == 'nothing': tab[k]['odd run nothing so far'] += 1; continue
    want[k] -= 1; tab[k][got] += 1
    if (got == 'TELLS') != law(*T): differ.append((k, got))
for k, c in sorted(tab.items(), key=str): print("   e = 2 ", k, dict(c))
print("   differing from the law:", differ, round(time.time()-t0), "s")
