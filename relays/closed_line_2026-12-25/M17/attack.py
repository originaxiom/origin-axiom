"""M17, against B2104, B2105 and B2106: six tries, by own code. Whole numbers where it can be, floating point for costs. No data."""
import itertools, sys
from collections import defaultdict
from math import gcd, exp, sqrt
import numpy as np
RULES = {'1/d': lambda d: 1/d, '1/d^2': lambda d: 1/d**2, '1/d^6': lambda d: 1/d**6, 'e^-d': lambda d: exp(-d)}
even = lambda n, q: frozenset((i*n + q - 1)//q % n for i in range(q))                                                  # the evenest q of n
canon = lambda S, n: min(tuple(sorted((x - y) % n for x in S)) for y in S)
def best(n, q, g):
    """all least ways, up to turning, for a cost g(way from the one to the other, forwards) summed over ordered pairs"""
    low, who = 1e99, set()
    for T in itertools.combinations(range(1, n), q - 1):
        S = (0,) + T; c = sum(g((y - x) % n) for x in S for y in S if x != y)
        if c < low - 1e-9: low, who = c, {canon(S, n)}
        elif c < low + 1e-9: who.add(canon(S, n))
    return who
def exceptions(gs, top=12):
    bad = []
    for n in range(2, top + 1):
        for q in range(1, n):
            w = best(n, q, gs(n)); e = canon(even(n, q), n)
            if w != {e}: bad.append((q, n))
    return bad
PLANT = len(sys.argv) > 1; bad = 0
if PLANT: RULES['1/d'] = lambda d: {1: 10, 2: 9.9, 3: 1, 4: .9}.get(d, .8/d)            # a push that does not fall less and less, put in the place of 1/d
print('(1) B2104, theorem 1: rings of up to 12 places, all numbers taken; ways that are not the even one alone')
for name, f in RULES.items(): x, y = len(exceptions(lambda n: f)), len(exceptions(lambda n: lambda d: f(min(d, n - d)))); bad += x; print('    %-6s heard both ways round: %d; heard only the shorter way: %d' % (name, x, y))
print('    a cost that RISES with the way, d^2, heard both ways round: %d' % len(exceptions(lambda n: lambda d: d*d)))
fall = {1: 10, 2: 9.9, 3: 1, 4: .9}; b = exceptions(lambda n: lambda d: fall.get(d, .8/d)); print('    a push that falls at every step, but not less and less: %d, the first %s' % (len(b), b[:4]))
# (2) growth: each new one at angle where the others push it least, the crowd rising by a factor g more slowly each time
def grow(f, start, slow, side=1, N=260, M=2880):
    a, z, h, Z = [0.], [0.], start, 0.
    for k in range(1, N):
        Z += h; h = max(h*slow, .0006); t = np.arange(M)/M; c = np.zeros(M)
        for x, y in list(zip(a, z))[-60:]: d = np.sqrt((2*np.sin(np.pi*(t - x))/(2*np.pi))**2 + (Z - y)**2); c += f(d*12)
        if k == 2: c += side*1e-6*np.sin(2*np.pi*(t - a[-1]))
        a.append(t[c.argmin()]); z.append(Z)
    s = np.diff(a[-60:]) % 1; s = np.minimum(s, 1 - s); return s.mean(), s.std()
print('(2) B2104, section 4: the step from one to the next, for the push 1/d^2, by how fast it begins and how slowly it slows')
f = lambda d: 1/d**2; out = defaultdict(int); tab = []
for start in (.6, .3, .15, .08, .04):
    row = []
    for slow in (.999, .99, .97, .93):
        m, s = grow(f, start, slow); kind = 'golden' if abs(m - .381966) < .006 and s < .01 else ('%.3f' % m if s < .01 else 'uneven'); row.append(kind); out[kind] += 1
    tab.append((start, row))
for start, row in tab: print('    first rise %.2f: %s' % (start, '  '.join('%-7s' % x for x in row)))
print('    golden in %d of %d' % (out['golden'], sum(out.values())))
# (3) two kinds and a pull
print('(3) B2105: two kinds and a pull lock too. The width of the patch of pulls in which the amount does not change, for rows without end')
def width(q, f, top=4000): return q*sum(n*(f(n*q + 1) + f(n*q - 1) - 2*f(n*q)) for n in range(1, top))
for name in ('1/d^2', 'e^-d'): print('    %-6s %s' % (name, ', '.join('p/%d: %.4f' % (q, width(q, RULES[name])) for q in (2, 3, 4, 5, 7))))
def rest(q, n, f):                                                                                                   # cost at each place of the even row with q of n taken, both kinds keeping away from their like
    g = images(n, f); return sum(sum(g[d]*sum(1 for x in S if (x + d) % n in S) for d in range(n)) for S in (even(n, q), frozenset(range(n)) - even(n, q)))/n
def images(N, f, far=400): return np.array([sum(f(d + m*N) for m in range(far)) if d else sum(f(m*N) for m in range(1, far)) for d in range(N)])
f = RULES['1/d^2']; h = rest(1, 2, f); k = 41; up, down = (rest(k + 1, 2*k + 1, f) - h)/((k + 1)/(2*k + 1) - .5), (h - rest(k, 2*k + 1, f))/(.5 - k/(2*k + 1)); print('    the half, by the costs of long rows and not by the formula, 1/d^2, both kinds counted: %.3f against %.3f' % (up - down, 2*width(2, f)))
# (4) three kinds, amounts free: does the share of 2 : 1 : 1 settle as the rings get longer?
def images(N, f, far=400): return np.array([sum(f(d + m*N) for m in range(far)) if d else sum(f(m*N) for m in range(1, far)) for d in range(N)])
def least(N, f):
    g = images(N, f); W = np.array(list(itertools.product(range(3), repeat=N - 1)), dtype=np.int8); W = np.concatenate([np.zeros((len(W), 1), dtype=np.int8), W], 1); c = np.full(len(W), g[0]*N)
    for d in range(1, N): c = c + g[d]*(W == np.roll(W, -d, 1)).sum(1)
    out = {}; n1, n2 = (W == 1).sum(1), (W == 2).sum(1); key = n1*(N + 1) + n2
    for k in np.unique(key): out[(int(k)//(N + 1), int(k) % (N + 1))] = c[key == k].min()/N
    return {((N - a - b)/N, a/N, b/N): e for (a, b), e in out.items()}
print('(4) B2105, section 4: the part of all pulls where three kinds stand, by the longest ring let in')
R = np.random.default_rng(1); f = RULES['1/d^2']; table = {}
for N in range(1, 12):
    for r, e in least(N, f).items(): table[r, N] = e
for top in (6, 8, 10, 11):
    P = np.array([r for (r, N) in table if N <= top]); E = np.array([table[k] for k in table if k[1] <= top]); full = np.concatenate([P, P[:, [1, 0, 2]], P[:, [2, 1, 0]]]); en = np.concatenate([E]*3); mu = R.uniform(-7, 7, size=(120000, 2)); mu = np.concatenate([mu, np.zeros((120000, 1))], 1)
    w = np.concatenate([(en[None] - mu[i:i + 4000] @ full.T).argmin(1) for i in range(0, 120000, 4000)]); win = np.sort(full[w], 1)[:, ::-1]; three = win[:, 2] > 1e-9; key = [tuple(np.round(x/x[2], 3)) for x in win[three]]; cnt = defaultdict(int)
    for k in key: cnt[k] += 1
    print('    rings to %2d: 2:1:1 %.1f %%, 3:2:1 %.1f %%, 1:1:1 %.1f %%, 4:2:1 %.1f %%; other amounts %.1f %%, of %d sorts' % (top, *[100*cnt[k]/len(key) for k in ((2, 1, 1), (3, 2, 1), (1, 1, 1), (4, 2, 1))], 100*(1 - sum(cnt[k] for k in ((2, 1, 1), (3, 2, 1), (1, 1, 1), (4, 2, 1)))/len(key)), len(cnt) - 4))
# (5) one number for one history?
mat = {'l': np.array([[1, 0], [1, 1]], dtype=object), 'r': np.array([[1, 1], [0, 1]], dtype=object)}
def act(w):
    M = np.array([[1, 0], [0, 1]], dtype=object)
    for x in w: M = M.dot(mat[x])
    return M
def content(M): return gcd(gcd(int(M[0, 1]), int(M[1, 0])), int(M[0, 0] - M[1, 1]))
rings = sorted({min(w[i:] + w[:i] for i in range(n)) for n in range(2, 9) for w in map(''.join, itertools.product('lr', repeat=n)) if len(set(w)) > 1}, key=lambda w: (len(w), w)); own = defaultdict(list)
for w in rings: M = act(w); own[int((M[0, 0] + M[1, 1])**2 - 4)].append(w)
share = [v for v in own.values() if len(v) > 1]; flip = lambda w: w[::-1].translate(str.maketrans('lr', 'rl'))
unlike = [(D, a, b) for D, v in sorted(own.items()) for a, b in itertools.combinations(v, 2) if content(act(a)) != content(act(b))]
print('(5) B2106: %d rings of l and r of up to eight letters have %d different numbers of their own. Unlike, though every trace of theirs agrees (what is common to the act less nothing is another whole number, and no change of names alters it): %d pairs; the first: %s' % (len(rings), len(own), len(unlike), '; '.join('%s and %s, number %d, common %d and %d' % (a, b, D, content(act(a)), content(act(b))) for D, a, b in unlike[:3])))
# (6) how often does the order name a place, and how often a line where neither stands?
cross = miss = same = 0
for a, b in itertools.combinations([w for w in rings if len(w) <= 6], 2):
    A, B = [2*act(w) - (act(w)[0, 0] + act(w)[1, 1])*np.array([[1, 0], [0, 1]], dtype=object) for w in (a, b)]; n = (A.dot(B)[0, 0] + A.dot(B)[1, 1])//2; d = n*n - (A.dot(A)[0, 0])*(B.dot(B)[0, 0]); cross += d < 0; miss += d > 0; same += d == 0
print('(6) B2106, theorem 2: of %d pairs of rings of up to six letters, as they are written, %d cross and %d do not' % (cross + miss + same, cross, miss))
ok = not bad and 2*width(2, RULES['1/d^2']) < up - down < 2.4*width(2, RULES['1/d^2']) and len(unlike) > 0 and miss > cross
print('DECISIVE: theorem 1 holds for every push of its kind; two kinds lock under a pull; one number does not tell a history; most pairs as written do not cross: %s' % ('yes' if ok else 'NO')); sys.exit(0 if ok else 1)
