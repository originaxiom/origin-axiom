"""B2073, section 2, by crossed homomorphisms of the closed group itself (Fox sums, exact fractions).
G = < a, b, T | T a T^-1 = h(a), T b T^-1 = h(b), T^(2n) = 1 >, h the lift of the run with h(l) = l^-1, l = [a, b]."""
import sys
from fractions import Fraction as Q
from itertools import product
from collections import Counter
CONTROL = "--control" in sys.argv
MAX = 9
def red(w):
    o = []
    for x in w:
        if o and o[-1] == -x: o.pop()
        else: o.append(x)
    return tuple(o)
inv = lambda w: tuple(-x for x in reversed(w))
def app(f, w):
    o = []
    for x in w: o += f[x] if x > 0 else inv(f[-x])
    return red(o)
L = {1: (1, 2), 2: (2,)}; LP = {1: (2, 1), 2: (1,)}
comp = lambda f, g: {k: app(f, g[k]) for k in (1, 2)}
l = (1, 2, -1, -2)
def lift(bits):
    f = {1: (1,), 2: (2,)}
    for b in bits: f = comp(f, LP if b else L)
    w = app(f, l); c = []
    while w[0] == -w[-1]: c.append(w[0]); w = w[1:-1]
    g = tuple(c)
    while w != inv(l): g += (w[0],); w = w[1:] + (w[0],)
    h = {k: red(inv(g) + f[k] + g) for k in (1, 2)}
    assert app(h, l) == inv(l)
    return h
def mm(A, B): return [[sum(x * y for x, y in zip(r, c)) for c in zip(*B)] for r in A]
def eye(d): return [[int(i == j) for j in range(d)] for i in range(d)]
def tr(A): return [list(r) for r in zip(*A)]
def rank(M):
    M = [[Q(x) for x in r] for r in M]; r = 0
    for c in range(len(M[0]) if M else 0):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(r + 1, len(M)):
            if M[i][c]:
                q = M[i][c] / M[r][c]; M[i] = [x - q * y for x, y in zip(M[i], M[r])]
        r += 1
    return r
def h1(rep, h, n):
    """dimension of first cohomology; rep = {1: a, 2: b, 3: T} orthogonal; n None: the end left open"""
    d = len(rep[1]); mats = dict(rep); mats.update({-k: tr(m) for k, m in rep.items()})
    rels = [(3, k, -3) + inv(h[k]) for k in (1, 2)] + ([(3,) * (2 * n)] if n else [])
    rows = []
    for w in rels:
        J = [[[0] * d for _ in range(d)] for _ in range(3)]; S = eye(d)
        for x in w:
            if x < 0: S = mm(S, mats[x])
            J[abs(x) - 1] = [[u + (1 if x > 0 else -1) * v for u, v in zip(r, s)] for r, s in zip(J[abs(x) - 1], S)]
            if x > 0: S = mm(S, mats[x])
        assert S == eye(d), "not a field on this space"
        rows += [J[0][i] + J[1][i] + J[2][i] for i in range(d)]
    bd = [[mats[k][i][j] - (i == j) for j in range(d)] for k in (1, 2, 3) for i in range(d)]
    return 3 * d - rank(rows) - rank(bd)
# the undisturbed state: a -> i, b -> j
TAB = {(1, 2): (1, 3), (2, 3): (1, 1), (3, 1): (1, 2), (2, 1): (-1, 3), (3, 2): (-1, 1), (1, 3): (-1, 2)}
def mul(p, q):
    s = p[0] * q[0]
    if p[1] == 0: return s, q[1]
    if q[1] == 0: return s, p[1]
    if p[1] == q[1]: return -s, 0
    t = TAB[p[1], q[1]]; return s * t[0], t[1]
def rho(w):
    r = (1, 0)
    for x in w: r = mul(r, (1, x) if x > 0 else (-1, -x))
    return r
diag = lambda v: [[v[i] if i == j else 0 for j in range(len(v))] for i in range(len(v))]
XA, XB = diag((1, -1, -1)), diag((-1, 1, -1))
PAR = [(1, -1), (-1, 1), (-1, -1)]
neck = lambda t: t == min(t[i:] + t[:i] for i in range(len(t)))
name = lambda t: "".join("LP" if x else "L" for x in t)
tab = {}; tot = Counter(); odd = 0
for size in range(1, MAX + 1):
    for bits in product((0, 1), repeat=size):
        if sum(bits) % 2 == 0 or not neck(bits): continue
        h = lift(bits); A, B = rho(h[1]), rho(h[2]); C = mul(A, B)
        R = [[0] * 3 for _ in range(3)]
        for col, q in enumerate((A, B, C)): R[q[1] - 1][col] = q[0]
        n, P = 1, R
        while P != eye(3): P = mm(P, R); n += 1
        turn = {1: 0, 4: 90, 3: 120, 2: 180}[n]; ax = {0: 1, 90: 2, 120: 3, 180: 1}[turn]
        kept = [p for p in PAR if all(rho_p == q for rho_p, q in zip(
            [p[0] ** (sum(abs(x) == 1 for x in h[k]) % 2) * p[1] ** (sum(abs(x) == 2 for x in h[k]) % 2) for k in (1, 2)], p))]
        one = [[1]]; st = {1: XA, 2: XB, 3: R}; T1 = 1 if not CONTROL else -1
        r = dict(still=h1({1: one, 2: one, 3: one}, h, ax), still_open=h1({1: one, 2: one, 3: one}, h, None),
                 state_open=h1(st, h, None),
                 split=tuple(h1({1: [[p[0]]], 2: [[p[1]]], 3: [[T1]]}, h, ax) for p in kept),
                 split_open=tuple(h1({1: [[p[0]]], 2: [[p[1]]], 3: [[T1]]}, h, None) for p in kept),
                 signed=tuple(h1({1: [[p[0]]], 2: [[p[1]]], 3: [[-1]]}, h, ax) for p in kept),
                 state=h1(st, h, ax),
                 space=h1({1: XA, 2: XB, 3: [[-x for x in q] for q in R]}, h, ax))
        key = (turn, tuple(r.items()))
        tot[size <= 8, turn] += 1; tab.setdefault(turn, Counter())[tuple(r.items())] += 1
u8 = {t: tot[True, t] for t in (0, 90, 120, 180)}
print("odd runs of up to eight adds by turn of the cube:", u8, "all", sum(u8.values()), "with a hand", sum(u8.values()) - u8[180])
print("runs of up to", MAX, "adds:", sum(tot.values()))
for t in sorted(tab):
    for k, c in tab[t].items(): print("turn", t, "runs", c, dict(k))
good = all(d["still"] == 0 and d["state"] == 0 and not any(d["split"]) for t in (0, 90, 120) for k in tab[t] for d in [dict(k)])
print("the three fields cannot be moved, to first order, on every run with a hand:", good)
sys.exit(0 if good else 1)
