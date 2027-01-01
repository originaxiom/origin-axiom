"""A218, fifth program: the cold reader's law, by my own reckoning, aimed at the edges. Exact."""
import os, io, contextlib, random, collections, time, itertools
here = os.path.dirname(os.path.abspath(__file__)); rnd = random.Random(226); t0 = time.time()
v2 = lambda n: (n & -n).bit_length()-1 if n else 10**6
def law(x, y, z): x, y, z = sorted((x, y, z), key=v2); e = v2(x); return v2(y) == e < v2(z) < 2*e and v2(x*x-y*y) != 2*v2(z)
S = [m for m in itertools.product(range(4), repeat=4) if (m[0]*m[3]-m[1]*m[2]) % 4 == 1]
T0 = [m for m in S if (m[0]+m[3]) % 4 == 0]; print("1. matrices of determinant one modulo 4:", len(S), "; of trace nothing:", len(T0), "; pairs of them whose product also has trace nothing:",
      sum((a[0]*b[0]+a[1]*b[2]+a[2]*b[1]+a[3]*b[3]) % 4 == 0 for a in T0 for b in T0))
w = {'__file__': os.path.join(here, 'where.py'), '__name__': 'x'}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(open(os.path.join(here, 'where.py')).read().split("if __name__")[0], 'where', 'exec'), w)
look, qm, ax = w['look'], w['qm'], [(0, 1, 0, 0), (0, 0, 1, 0)]; tab = collections.defaultdict(collections.Counter); differ = []
print("2. near pairs, by e and v(z), full reckoning against the law", flush=True)
def go(e0, K, want, lim):
    M = 1 << K; sg = lambda a: a-M if a >= M//2 else a; t1 = time.time()
    def small(k): q = tuple(rnd.randrange(-500, 501)*(1 << k)+(i == 0) for i in range(4)); r = qm(q, q); n = sum(a*a for a in q); return tuple(a*pow(n, -1, M) % M for a in r)
    left = dict(want)
    while time.time()-t1 < lim and any(left.values()):
        A, B = qm(small(max(1, e0-2)), ax[0], M), qm(small(max(1, e0-2)), ax[1], M); T = [sg(2*q[0] % M) for q in (A, B, qm(A, B, M))]
        if not all(T): continue
        x, y, z = sorted(T, key=v2)
        if v2(x) != e0 or v2(y) != e0: continue
        k = (v2(z), v2(x*x-y*y) == 2*v2(z))
        if not left.get(k): continue
        got = look(K, A, B)
        if got == 'nothing': tab[(e0, *k)]['odd run nothing so far'] += 1; continue
        left[k] -= 1; tab[(e0, *k)][got] += 1
        if (got == 'TELLS') != law(*T): differ.append((e0, k, got))
go(2, 22, {(3, False): 8, (3, True): 6, (4, False): 8, (4, True): 4, (5, False): 6, (6, False): 4}, 130)
go(3, 28, {(4, False): 5, (5, False): 5, (5, True): 4, (6, False): 6, (6, True): 3, (7, False): 5, (8, False): 3}, 190)
go(4, 36, {(6, False): 3, (7, False): 4, (8, False): 4, (9, False): 4}, 220)
for k, c in sorted(tab.items()): print("   e =", k[0], " v(z) =", k[1], " exception" if k[2] else "", dict(c))
print("   differing from the law:", differ, round(time.time()-t0), "s")
