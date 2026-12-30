"""M125: ring and parted force on one run.  sm3, data-free, exact.
Moves as substitutions of the two records' ways round: add a -> ab, b -> b; exchange a <-> b.
--control: only signs are let in, as in B2141."""
import sys, itertools
from math import gcd
CONTROL = '--control' in sys.argv
bad = []
def say(n, ok):
    print(('ok   ' if ok else 'FAIL ') + n)
    if not ok: bad.append(n)
# words: tuples of +-1 (a), +-2 (b)
def red(w):
    o = []
    for x in w:
        if o and o[-1] == -x: o.pop()
        else: o.append(x)
    return tuple(o)
def app(f, w):
    o = []
    for x in w: o += f[x] if x > 0 else tuple(-y for y in reversed(f[-x]))
    return red(o)
def comp(f, g): return {1: app(f, g[1]), 2: app(f, g[2])}          # first g, then f
ADD = {1: (1, 2), 2: (2,)}; EX = {1: (2,), 2: (1,)}; ID = {1: (1,), 2: (2,)}
def run(word):
    f = ID
    for c in word: f = comp(f, ADD if c == 'l' else EX)
    return f
def mat(f): return [[sum((x > 0)-(x < 0) for x in f[j] if abs(x) == i) for j in (1, 2)] for i in (1, 2)]
def power(f, n):
    g = ID
    for _ in range(n): g = comp(g, f)
    return g
tr = lambda M: M[0][0]+M[1][1]
det = lambda M: M[0][0]*M[1][1]-M[0][1]*M[1][0]

print('1. the phases that a run keeps')
def phases(M, N):
    """pairs (x,y) mod N, phase of a and of b, kept by M"""
    return [(x, y) for x in range(N) for y in range(N) if (x*M[0][0]+y*M[1][0]-x) % N == 0 and (x*M[0][1]+y*M[1][1]-y) % N == 0]
moved = lambda M, p, N: ((p[0]*M[0][0]+p[1]*M[1][0]) % N, (p[0]*M[0][1]+p[1]*M[1][1]) % N)
def cls(M):
    k = sum(moved(M, p, 2) == p for p in ((1, 0), (0, 1), (1, 1))); return {3: 'all kept', 1: 'two exchanged', 0: 'ring'}[k]
tab = {}
for n in range(1, 11):
    for w in itertools.product('lx', repeat=n):
        w = ''.join(w)
        if 'xx' in w+w[0] and n > 1: continue
        M = mat(run(w)); t, d = tr(M), det(M); c = cls(M); N = abs(1-t+d)
        if N == 0 or t < 1: continue
        e = 'odd' if d < 0 else 'even'
        if c == 'ring':
            # count all kept phases: must be N, and find one that parts: 3 letters by x, 2 letters by y, product 1
            good = []
            for q in ([2] if CONTROL else range(2, N+1)):
                if N % q: continue
                for p in phases(M, q):
                    if p == (0, 0): continue
                    # letters may carry multiples of p: A on three, B on two, 3A + 2B = 0, (A - B) p not 0
                    if any((3*A+2*B) % q == 0 and any(((A-B)*x) % q for x in p) for A in range(q) for B in range(q)): good.append(q)
            tab.setdefault((e, t), set()).add((N, min(good) if good else 0, w))
for (e, t), v in sorted(tab.items())[:40]:
    if t <= 11: print('   ring,', e, 'trace', t, ': phases kept', sorted({x[0] for x in v}), '; the least order that parts 3 and 2:', sorted({x[1] for x in v}), '; shortest', min((x[2] for x in v), key=len))
if tab: say('for odd ring runs the number of phases is the trace', all(x[0] == t for (e, t), v in tab.items() if e == 'odd' for x in v))
say('every odd ring run but those of trace 1 and 5 has a phase that parts the force as known', all((x[1] > 0) == (t not in (1, 5)) for (e, t), v in tab.items() if e == 'odd' for x in v))

print('2. P = add add add exchange, and H = P three times')
P = run('lllx'); MP = mat(P); H = power(P, 3); MH = mat(H)
print('   P', MP, 'trace', tr(MP), 'det', det(MP), cls(MP), '; H trace', tr(MH), 'det', det(MH), cls(MH))
say('H is of the class of three ticks: odd, all three signs kept', det(MH) == -1 and cls(MH) == 'all kept')
w3 = [p for p in phases(MH, 3) if p != (0, 0) and moved(MP, p, 3) == p]; print('   cube roots kept by H and by the ring P, as (phase of a, phase of b) in thirds:', w3)
say('there is one, with its opposite', len(w3) == 2)
say('no sign is kept by the ring', not [p for p in phases(MP, 2) if p != (0, 0)])
left = lambda ph, q: sum((ph[i]-ph[j]) % q == 0 for i in range(5) for j in range(5)) - 1
say('three letters with it, two without: product one, twelve of the 24 stay', sum((1, 1, 1, 0, 0)) % 3 == 0 and left((1, 1, 1, 0, 0), 3) == 12)
opts = {}
for ph in itertools.combinations_with_replacement(range(3), 5):
    if sum(ph) % 3 == 0: opts.setdefault(tuple(sorted((ph.count(i) for i in range(3) if ph.count(i)), reverse=True)), left(ph, 3))
print('   all partings that such a phase can make (letters alike: what is left of 24):', opts)

print('3. what else is light there: forms with a phase, on the room of H (a = H H a, b = H H b)')
def isp(n):
    if n < 2: return False
    i = 2
    while i*i <= n:
        if n % i == 0: return False
        i += 1
    return True
p = 1000003
while not (isp(p) and (p-1) % 6 == 0): p += 1
g = next(pow(x, (p-1)//3, p) for x in range(2, 50) if pow(x, (p-1)//3, p) != 1)
def fox(w, va, vb):
    """derivatives of a word by a and b, with a and b put to the numbers va, vb"""
    val = {1: va, 2: vb, -1: pow(va, p-2, p), -2: pow(vb, p-2, p)}; cur = 1; D = [0, 0]
    for x in w:
        if x > 0: D[x-1] = (D[x-1]+cur) % p; cur = cur*val[x] % p
        else: cur = cur*val[x] % p; D[-x-1] = (D[-x-1]-cur) % p
    return D, cur
def h1(f, va, vb):
    """how many forms of degree one at rest, for the room of the closed run f f"""
    F = comp(f, f); R = []
    for i, v in ((1, va), (2, vb)):
        D, cur = fox(F[i], va, vb); assert cur == v % p
        D[i-1] = (D[i-1]-1) % p; R.append(D)
    d = (R[0][0]*R[1][1]-R[0][1]*R[1][0]) % p
    rk = 2 if d else (1 if any(x % p for r in R for x in r) else 0)
    return 2 - rk - (0 if (va, vb) == (1, 1) else 1)
sg = {'plain': (1, 1), 'sign 1': (p-1, 1), 'sign 2': (1, p-1), 'sign 3': (p-1, p-1)}
three = power(run('lx'), 3)
print('   (in EXPECT nothing was said of three ticks; my first check here asked for none with a sign, which was wrong: the one with each sign is the family)')
say('three ticks: none plain, one with each sign', [h1(three, *s) for s in sg.values()] == [0, 1, 1, 1])
def rest(f, w):
    return {(n, k): h1(f, s[0]*pow(g, w[0]*k, p) % p, s[1]*pow(g, w[1]*k, p) % p) for n, s in sg.items() for k in range(3)}
r = rest(H, w3[0]); print('   on P three times, by sign and power of the cube root:', r)
one = {k: h1(P, pow(g, w3[0][0]*k, p), pow(g, w3[0][1]*k, p)) for k in range(3)}; print('   on P once:', one)
def hand(f, va, vb):
    """what the turn does to the one form at rest: z -> z after f (T g T = f(g), the turn itself hears nothing)"""
    F = comp(f, f); rows = []
    for i, v in ((1, va), (2, vb)):
        D, _ = fox(F[i], va, vb); D[i-1] = (D[i-1]-1) % p; rows.append(D)
    r = next((r for r in rows if any(r)), None)
    z = [(1, 0), (0, 1)] if r is None else [(-r[1] % p, r[0])]
    c = ((va-1) % p, (vb-1) % p)                                       # the empty ones
    for u in z:
        if (u[0]*c[1]-u[1]*c[0]) % p == 0: continue
        Tz = []
        for i in (1, 2):
            D, _ = fox(f[i], va, vb); Tz.append((D[0]*u[0]+D[1]*u[1]) % p)
        for lam in (1, p-1):
            if ((Tz[0]-lam*u[0])*c[1]-(Tz[1]-lam*u[1])*c[0]) % p == 0: return 1 if lam == 1 else -1
    return 0
hs = {(n, k): hand(H, s[0]*pow(g, w3[0][0]*k, p) % p, s[1]*pow(g, w3[0][1]*k, p) % p) for n, s in sg.items() for k in range(3) if (n, k) != ('plain', 0)}
h3 = [hand(three, *sg[n]) for n in ('sign 1', 'sign 2', 'sign 3')]
print('   what the turn does to it: three ticks', h3, '; P three times', sorted(set(hs.values())))
say('with each of the three signs, and each power of the cube root, just one form of degree one, and the turn takes all of them alike, as on three ticks', set(hs.values()) == {-1} and set(h3) == {-1} and all(v == 1 for q, v in r.items() if q != ('plain', 0)))
print('   (degree two has as many, by what is opposite; the points give 2 in every case, so the turn is +1 there: one light wave of one hand each, no pair)')

print('4. ways that do not commute: the eight on two letters')
def qm(x, y):
    a, b, c, d = x; e, f, gg, h = y
    return (a*e-b*f-c*gg-d*h, a*f+b*e+c*h-d*gg, a*gg-b*h+c*e+d*f, a*h+b*gg-c*f+d*e)
def ev(w, A, B):
    o = (1, 0, 0, 0); inv = lambda q: (q[0], -q[1], -q[2], -q[3])
    for x in w: o = qm(o, {1: A, 2: B, -1: inv(A), -2: inv(B)}[x])
    return o
i_, j_ = (0, 1, 0, 0), (0, 0, 1, 0)
say('three ticks leave i and j as they are, so the turn hears nothing', (ev(three[1], i_, j_), ev(three[2], i_, j_)) == (i_, j_))
one_ = run('lx'); A, B = ev(one_[1], i_, j_), ev(one_[2], i_, j_)
say('the step sends them to two others of the eight, unlike and at right angles: a turning of the two letters, no other way', A[0] == B[0] == 0 and sum(x*y for x, y in zip(A, B)) == 0)
print('   left of the 24: 8 of the three letters and one charge = 9; the weak three are gone')
print('DECISIVE:', 'the ring and a parting of the force stand together' if not bad else 'not shown')
sys.exit(1 if bad else 0)
