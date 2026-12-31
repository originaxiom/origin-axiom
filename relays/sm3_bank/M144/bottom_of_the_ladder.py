"""M144 (sm3), on B2153: 1 all three-things and four-things with their signs; 2 the state (i, j) under all short moves; 3 which groups' pairs go through a level.
--control: in 1 the sign is asked of the trivial things, in 3 the level is asked at half the order of the add; it must fail"""
import sys, random
from itertools import permutations, product
from math import gcd
CONTROL = "--control" in sys.argv; good = True
def snf(M):
    """the numbers above one in the normal form of a whole matrix, and its rank"""
    M = [r[:] for r in M]; out = []; r = 0
    while M and any(any(w) for w in M):
        i, j = min(((i, j) for i, w in enumerate(M) for j, v in enumerate(w) if v), key=lambda z: abs(M[z[0]][z[1]])); p = M[i][j]
        if all(M[k][j] % p == 0 for k in range(len(M))) and all(v % p == 0 for v in M[i]):
            for k in range(len(M)):
                if k != i and M[k][j]: q = M[k][j] // p; M[k] = [a - q * b for a, b in zip(M[k], M[i])]
            bad = next(((k, l) for k, w in enumerate(M) if k != i for l, v in enumerate(w) if v % p), None)
            if bad: M[i] = [0 if l != j else p for l in range(len(M[i]))]; M[i] = [a + b for a, b in zip(M[i], M[bad[0]])]; continue
            M = [[v for l, v in enumerate(w) if l != j] for k, w in enumerate(M) if k != i]; out.append(abs(p)); r += 1; continue
        for k in range(len(M)):
            if k != i and M[k][j] % p: q = M[k][j] // p; M[k] = [a - q * b for a, b in zip(M[k], M[i])]; break
        else:
            l = next(l for l, v in enumerate(M[i]) if v % p); q = M[i][l] // p
            for w in M: w[l] -= q * w[j]
    return [v for v in out if v > 1], r
def things(n):
    """x * y is x moved by y; y keeps itself; every y is a turning; self-distributive; up to names"""
    S = [[s for s in permutations(range(n)) if s[y] == y] for y in range(n)]; seen = set(); out = []
    for t in product(*S):
        if all(t[z][t[y][x]] == t[t[z][y]][t[z][x]] for x in range(n) for y in range(n) for z in range(n)):
            key = min(tuple(tuple(p[t[y0][x0]] for x0 in q) for y0 in q) for p in permutations(range(n)) for q in [sorted(range(n), key=lambda v: p[v])])
            if key not in seen: seen.add(key); out.append(t)
    return out
def sign(t):
    n = len(t); C2 = [(x, y) for x in range(n) for y in range(n) if x != y]; ix = {c: i for i, c in enumerate(C2)}; D3 = []
    for x, y, z in product(range(n), repeat=3):
        if x != y and y != z:
            r = [0] * len(C2)
            for c, s in (((x, z), 1), ((t[y][x], z), -1), ((x, y), -1), ((t[z][x], t[z][y]), 1)):
                if c in ix: r[ix[c]] += s
            D3.append(r)
    D2 = [[(v == x) - (v == t[y][x]) for v in range(n)] for x, y in C2]; tor, r3 = snf(D3); _, r2 = snf(D2); return tor, len(C2) - r2 - r3
print("1  ALL THREE-THINGS AND FOUR-THINGS (a thing moves the others; it keeps itself)"); one = {}
for n in (3, 4):
    L = things(n); one[n] = [0, 0, 0]
    for t in L:
        orb = {0}
        while True:
            new = orb | {t[y][x] for x in orb for y in range(n)}
            if new == orb: break
            orb = new
        whole = len(orb) == n; order = any(t[y][x] != x for x in range(n) for y in range(n)); tor, free = sign(t)
        one[n][0] += order; one[n][1] += any(v % 2 == 0 for v in tor); one[n][2] += whole and any(v % 2 == 0 for v in tor) if n == 4 else whole and order
        print(f"   {n} things, moved by each {t} | order matters: {order} | in one piece: {whole} | hidden: free {free}, signs {tor}")
    print(f"   -> {len(L)} kinds; order matters in {one[n][0]}; a sign of even order in {one[n][1]}; in one piece as the page means it {one[n][2]}")
good &= one[3][2] == 1 and one[4][2] == 1
# 2: quaternions as (w, x, y, z), whole numbers
qm = lambda p, q: (p[0]*q[0]-p[1]*q[1]-p[2]*q[2]-p[3]*q[3], p[0]*q[1]+p[1]*q[0]+p[2]*q[3]-p[3]*q[2], p[0]*q[2]-p[1]*q[3]+p[2]*q[0]+p[3]*q[1], p[0]*q[3]+p[1]*q[2]-p[2]*q[1]+p[3]*q[0])
i_, j_ = (0, 1, 0, 0), (0, 0, 1, 0); cj = lambda p: (p[0], -p[1], -p[2], -p[3])
MOVE = {"L": lambda a, b: (qm(a, b), b), "R": lambda a, b: (a, qm(b, a)), "P": lambda a, b: (b, a)}
PAR = {"L": ((1, 1), (0, 1)), "R": ((1, 0), (1, 1)), "P": ((0, 1), (1, 0))}
mul2 = lambda A, B, m: tuple(tuple(sum(A[r][k] * B[k][c] for k in range(2)) % m for c in range(2)) for r in range(2))
vec = [q for q in product((-2, -1, 0, 1, 2), repeat=4) if sum(v * v for v in q) in (1, 2, 4)]
def carriers(s):
    """u with u i = a u, u j = b u, shortest whole ones up to size"""
    c = [u for u in vec if qm(u, i_) == qm(s[0], u) and qm(u, j_) == qm(s[1], u)]; m = min(sum(v * v for v in u) for u in c); return sorted(u for u in c if sum(v * v for v in u) == m)
def order(u):
    n = sum(v * v for v in u); p = u; k = 1
    while not (p[1:] == (0, 0, 0) and p[0] > 0): p = qm(p, u); k += 1
    return k
print("2  THE STATE (i, j) UNDER EVERY WORD OF ADD, OTHER ADD, EXCHANGE UP TO SIX STEPS")
par0 = mul2(PAR["L"], PAR["P"], 2); E2 = ((1, 0), (0, 1)); by = {}; ring_ok = True
for n in range(1, 7):
    for w in product("LRP", repeat=n):
        s = (i_, j_); m = E2
        for x in reversed(w): s = MOVE[x](*s)
        for x in w: m = mul2(m, PAR[x], 2)
        by.setdefault(m, {}).setdefault(s, w)
for m, T in sorted(by.items()):
    o = sorted({tuple(order(u) for u in carriers(s)) for s in T}); k = 1; p = m
    while p != E2: p = mul2(p, m, 2); k += 1
    ring_ok &= (k == 3) == (o == [(3, 6)] or o == [(6, 3)] or set(map(frozenset, o)) == {frozenset((3, 6))}); print(f"   parity {m} of order {k}: turns met {len(T)}, orders of the two carriers {o}, first words {[''.join(w) for w in list(T.values())[:4]]}")
c = carriers(MOVE["P"](i_, j_)); sq = [qm(u, u) for u in c]; tick = carriers(MOVE["L"](*MOVE["P"](i_, j_)))
cop = {tuple(sorted((qm(qm(v, u), cj(v)) for u in carriers(MOVE["L"](*MOVE["P"](i_, j_)))))) for v in ((1, 0, 0, 0), i_, j_, (0, 0, 0, 1))}
print("   exchange: carriers", c, "squared", sq, "| the tick's carriers", tick, "| turned by 1, i, j, k:", len(cop), "copies"); good &= ring_ok and all(v[0] < 0 for v in sq) and len(cop) == 4
# 3
pm = lambda p, q: tuple(p[x] for x in q)
def pinv(p):
    r = [0] * len(p)
    for i, v in enumerate(p): r[v] = i
    return tuple(r)
def span(g, cap=10 ** 9):
    e = tuple(range(len(g[0]))); S = {e}; F = [e]
    while F and len(S) <= cap:
        F = [y for y in {pm(x, h) for x in F for h in g} if y not in S]; S.update(F)
    return S
def classes(gens):
    G = sorted(span(gens)); n = len(G); C = {}; k = 0
    for a in G:
        for b in G:
            if (a, b) in C or len(span([a, b])) != n: continue
            for g in G: h = pinv(g); C[(pm(pm(g, a), h), pm(pm(g, b), h))] = k
            k += 1
    rep = {}
    for z, v in C.items(): rep.setdefault(v, z)
    act = lambda f: tuple(C[f(*rep[v])] for v in range(k)); return n, k, act(lambda a, b: (pm(a, b), b)), act(lambda a, b: (a, pm(b, a))), act(lambda a, b: (pinv(a), pinv(b)))
def ordp(p):
    e = tuple(range(len(p))); q = p; k = 1
    while q != e: q = pm(q, p); k += 1
    return k
def size(N):
    s = N ** 3
    for p in range(2, N + 1):
        if N % p == 0 and all(p % d for d in range(2, p)): s = s * (p * p - 1) // (p * p)
    return s
def through(l, r, N, back=False):
    """do the two adds, read modulo N, already settle what is done to the classes?"""
    e = (E2, tuple(range(len(l)))); S = {e}; F = [e]; top = size(N); g = [(PAR["L"], l), (PAR["R"], r)]
    while F:
        new = []
        for m, p in F:
            for M, q in g:
                y = (mul2(m, M, N), pm(p, q) if back else pm(q, p))                     # either order of reading is tried
                if y not in S:
                    S.add(y); new.append(y)
                    if len(S) > top: return False
        F = new
    return True
cyc = lambda *c: tuple((lambda d: [d.get(i, i) for i in range(c[0])])({a: b for z in c[1:] for a, b in zip(z, z[1:] + z[:1])}))
aff = lambda p, m: [tuple((x + 1) % p for x in range(p)), tuple(m * x % p for x in range(p))]
def mats(p, *M):
    V = [v for v in product(range(p), repeat=2) if any(v)]; I = {v: k for k, v in enumerate(V)}; return [tuple(I[tuple((a * v[0] + b * v[1]) % p for a, b in m)] for v in V) for m in M]
GR = [("the six (three things)", [cyc(3, (0, 1)), cyc(3, (0, 1, 2))]), ("the twelve (four things)", [cyc(4, (0, 1, 2)), cyc(4, (0, 1), (2, 3))]), ("the cube's 24 turns", [cyc(4, (0, 1)), cyc(4, (0, 1, 2, 3))]),
      ("quaternions, 8", mats(3, ((0, 2), (1, 0)), ((1, 1), (1, 2)))), ("double of the twelve, 24", mats(3, ((1, 1), (0, 1)), ((1, 0), (1, 1)))), ("square's turns and flips, 8", [cyc(4, (0, 1, 2, 3)), cyc(4, (0, 2))]),
      ("pentagon's, 10", aff(5, 4)), ("five things, 20", aff(5, 2)), ("heptagon's, 14", aff(7, 6)), ("seven things, 21", aff(7, 2)), ("seven things, 42", aff(7, 3)), ("the sixty", [cyc(5, (0, 1, 2)), cyc(5, (0, 1, 2, 3, 4))]), ("double of the sixty, 120", mats(5, ((1, 1), (0, 1)), ((1, 0), (1, 1))))]
print("3  PAIRS THAT MAKE A GROUP, UP TO A COMMON TURN, UNDER THE TWO ADDS. From books (Wohlfahrt): if there is a level, the order N of the add serves, or 2 N"); lev = {}
for name, g in GR:
    n, k, l, r, inv = classes(g); N = ordp(l); H = len(span([l, r], 40000)); big = H > 40000; Ns = [N // 2] if CONTROL else [N, 2 * N]; T = next((M for M in Ns if M > 1 and (big or size(M) % H == 0) and (through(l, r, M) or through(l, r, M, True))), None)
    if T: T = next(M for M in range(2, T + 1) if T % M == 0 and (through(l, r, M) or through(l, r, M, True)))
    lev[name] = T; print(f"   {name:28} order {n:3} | pairs {k:3} | order of the add {N:3} | moves make a group of {'more than 40000' if big else H} | level {T if T else 'none at all'} | both inverted: pairs that stay {sum(inv[v] == v for v in range(k))}", flush=True)
W = [v for v in product(range(3), repeat=2) if any(v)]; mv = lambda x, y: tuple((x[c] + (x[0] * y[1] - x[1] * y[0]) * y[c]) % 3 for c in (0, 1)); neg = lambda v: tuple(-c % 3 for c in v)
orb = {W[0]}
while True:
    o2 = orb | {mv(x, y) for x in orb for y in W}
    if o2 == orb: break
    orb = o2
fold = all(mv(neg(x), y) == neg(mv(x, y)) and mv(x, neg(y)) == mv(x, y) for x in W for y in W)
print("   the eight pairs of thirds, each moving the others, are one piece:", len(orb) == 8, "| minus one folds them two to one onto the four things:", fold); good &= fold and len(orb) == 8
good &= lev["the six (three things)"] == 2 and lev["the twelve (four things)"] == 3 and lev["the cube's 24 turns"] is None
past = [z for z in lev if lev[z] and z not in ("the six (three things)", "the twelve (four things)")]
# 4: the three traces
r = random.Random(7); worst = 0; seen3 = 0
def inv2(m): d = m[0] * m[3] - m[1] * m[2]; return (m[3] / d, -m[1] / d, -m[2] / d, m[0] / d)
mm = lambda x, y: (x[0]*y[0]+x[1]*y[2], x[0]*y[1]+x[1]*y[3], x[2]*y[0]+x[3]*y[2], x[2]*y[1]+x[3]*y[3]); tr = lambda m: m[0] + m[3]
same = turned = other = 0
for _ in range(200):
    c = lambda: complex(r.gauss(0, 1), r.gauss(0, 1)); M = [(c(), c(), c(), c()) for _ in range(2)]
    if abs(tr(M[0]) - tr(inv2(M[0]))) > 1e-9: other += 1
    A, B = [tuple(v / (m[0] * m[3] - m[1] * m[2]) ** .5 for v in m) for m in M]; Ai, Bi = inv2(A), inv2(B)
    same += max(abs(tr(A) - tr(Ai)), abs(tr(B) - tr(Bi)), abs(tr(mm(A, B)) - tr(mm(Ai, Bi)))) < 1e-9
    X = tuple(x - y for x, y in zip(mm(A, B), mm(B, A)))          # ab - ba: a half turn, it takes a to its inverse and b to its inverse
    Xi = inv2(X); turned += max(max(abs(p - q) for p, q in zip(mm(mm(X, m), Xi), w)) for m, w in ((A, Ai), (B, Bi))) < 1e-6
print(f"4  TRACES: determinant one, inverting both leaves the three traces: {same} of 200; and ab - ba turns the pair into its inverse: {turned} of 200; any determinant: the trace sees it in {other} of 200")
good &= same == turned == other == 200
print("DECISIVE: order matters in", one[3][0], "three-things, an even sign in", one[4][1], "four-things; levels past the twelve:", past, "| the cube's turns:", lev["the cube's 24 turns"])
sys.exit(0 if good else 1)
