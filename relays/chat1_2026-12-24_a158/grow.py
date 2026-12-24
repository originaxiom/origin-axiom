#!/usr/bin/env python3
"""Card W-T1. Three ways to grow from the comparison structure T_4: by its own sign, by all its equations, by one tie.
Exact integers, standard library. Run: grow.py   Control: grow.py --control (a planted fault must be caught)."""
import sys, itertools
from collections import Counter
CONTROL = "--control" in sys.argv
bad = []
def say(name, ok, text):
    print(("ok   " if ok else "FAIL ") + name + ": " + text)
    if not ok: bad.append(name)

# --- comparison structures as tables: Q[a][b] = a > b ---------------------------------------------------------------
def is_structure(Q):
    n = range(len(Q))
    return all(Q[a][a] == a for a in n) and all(len(set(r)) == len(Q) for r in Q) and \
        all(Q[a][Q[b][c]] == Q[Q[a][b]][Q[a][c]] for a in n for b in n for c in n)
def orbit(Q, s):
    seen = [s]
    for x in seen:
        for a in range(len(Q)):
            if Q[a][x] not in seen: seen.append(Q[a][x])
    return seen
def iso(A, B):
    n = len(A)
    return n == len(B) and any(all(p[A[a][b]] == B[p[a]][p[b]] for a in range(n) for b in range(n))
                               for p in itertools.permutations(range(n)))
F4add = lambda x, y: x ^ y
F4w = [0, 2, 3, 1]                                   # times w in F_4 = {0, 1, w, w + 1} written 0, 1, 2, 3
T4 = [[F4add(a, F4w[F4add(a, b)]) for b in range(4)] for a in range(4)]          # (1 - w) a + w b
R3 = [[(2 * a - b) % 3 for b in range(3)] for a in range(3)]

# --- order of a finitely presented group by coset enumeration over the trivial subgroup (HLT, standard) -------------
def order(ngen, rels, limit=20000):
    """letters 0..ngen-1 and their inverses as ~letter"""
    cols = 2 * ngen; col = lambda g: 2 * g if g >= 0 else 2 * (~g) + 1
    T = [[None] * cols]; P = [0]
    def find(x):
        while P[x] != x: P[x] = P[P[x]]; x = P[x]
        return x
    def merge(x, y):
        q = [(x, y)]
        while q:
            x, y = q.pop(); x, y = find(x), find(y)
            if x == y: continue
            if x > y: x, y = y, x
            P[y] = x
            for c in range(cols):
                z = T[y][c]
                if z is None: continue
                z = find(z)
                if T[x][c] is None: T[x][c] = z
                else: q.append((T[x][c], z))
                if T[z][c ^ 1] is None: T[z][c ^ 1] = x
                else: q.append((T[z][c ^ 1], x))
    def step(x, c, make):
        x = find(x)
        if T[x][c] is None:
            if not make: return None
            T.append([None] * cols); P.append(len(T) - 1); T[x][c] = len(T) - 1; T[-1][c ^ 1] = x
            if len(T) > limit: raise OverflowError
        return find(T[x][c])
    i = 0
    while i < len(T):
        if find(i) == i:
            for r in rels:
                x = i
                for g in r[:-1]: x = step(x, col(g), True)
                x, c, home = find(x), col(r[-1]), find(i)
                if T[x][c] is None: T[x][c] = home
                else: merge(T[x][c], home)
                x, home = find(x), find(home)
                if T[home][c ^ 1] is None: T[home][c ^ 1] = x
                else: merge(T[home][c ^ 1], x)
            if find(i) == i:
                for c in range(cols): step(i, c, True)
        i += 1
    return sum(1 for x in range(len(T)) if find(x) == x)
def group_rels(Q, power):
    n = range(len(Q))
    return [[a, b, ~a, ~Q[a][b]] for a in n for b in n if a != b] + [[a] * power for a in n]

print("== way 1: by its own sign")
say("T_4 and R_3", is_structure(T4) and is_structure(R3) and len(orbit(T4, 0)) == 4 and len(orbit(R3, 0)) == 3,
    "both are comparison structures and one world each")
o4, o3 = order(4, group_rels(T4, 3)), order(3, group_rels(R3, 2))
# a power of one generator is central (it acts trivially) and meets [G,G] only in 1, so |[G,G]| = order / power;
# the full unfolding of a one-world structure has |[G,G]| things
say("C1", o4 == 24 and o3 == 6, f"unfolded once and for all, T_4 has {o4 // 3} things and R_3 has {o3 // 2}")

print("== way 2: by all its equations")
pairs = list(itertools.product(range(4), repeat=2))
gen = [tuple(p[0] for p in pairs), tuple(p[1] for p in pairs)]
elts = list(gen)
for x in elts:
    for y in list(elts):
        for u, v in ((x, y), (y, x)):
            for z in (tuple(T4[s][t] for s, t in zip(u, v)), tuple(T4[s].index(t) for s, t in zip(u, v))):
                if z not in elts: elts.append(z)
say("C2", len(elts) == 4, f"two things under all of T_4's equations generate {len(elts)} things")

print("== way 3: by one tie")
def ties(k):
    L = [("a", 1), ("a", -1), ("b", 1), ("b", -1)]
    def rec(w):
        if len(w) == k:
            if w[0][0] != "b" and w[-1][0] != "a": yield tuple(w)
            return
        for l in L:
            if not w or not (w[-1][0] == l[0] and w[-1][1] == -l[1]): yield from rec(w + [l])
    yield from rec([])
def act(Q, x, e, y): return Q[x][y] if e == 1 else Q[x].index(y)
def holds(Q, w, a, b):
    y = a
    for g, e in reversed(w): y = act(Q, a if g == "a" else b, e, y)
    return y == b
# linear content: things are numbers, a = 0, b = 1, x > y = (1 - t) x + t y.  A Laurent polynomial is {power: coefficient}
def lin(w):
    y = {}
    for g, e in reversed(w):
        y = {p + e: c for p, c in y.items()}
        if g == "b":
            y[0] = y.get(0, 0) + 1; y[e] = y.get(e, 0) - 1
        y = {p: c for p, c in y.items() if c}
    y[0] = y.get(0, 0) - 1                             # w > a minus b
    y = {p: c for p, c in y.items() if c}
    if not y: return ()
    lo, hi = min(y), max(y); s = 1 if y[hi] > 0 else -1
    return tuple(s * y.get(p, 0) for p in range(hi, lo - 1, -1))            # leading coefficient first
NAMES = {(1, -1, 1): "sixfold", (1, -1, -1): "golden", (1, 1, -1): "golden undone", (1, -3, 1): "golden twice"}
word = lambda w: " ".join(g if e == 1 else g + "'" for g, e in w)
first = {}; K = 7; allok = True; misses = 0
print("length  ties  hold in T_4  hold in R_3  two whole-number records  of these: sixfold golden undone twice"
      "  other two-record polynomials")
share = {}
for k in range(1, K + 1):
    n = h4 = h3 = two = 0; c = Counter(); other = Counter()
    for w in ties(k):
        n += 1; p = lin(w); t4 = holds(T4, w, 0, 1); h4 += t4; h3 += holds(R3, w, 0, 1)
        if CONTROL and k == 4 and p == (1, -3, 1): t4 = False                 # planted fault
        whole2 = len(p) == 3 and abs(p[0]) == 1 and abs(p[2]) == 1
        if whole2:
            two += 1
            if p in NAMES: c[NAMES[p]] += 1; first.setdefault(NAMES[p], (k, word(w)))
            else: other[p] += 1
            if not t4: allok = False
        elif not t4: misses += 1
    share[k] = (two, n)
    print(f"{k:6d} {n:5d} {h4:12d} {h3:12d} {two:25d}  {c['sixfold']:17d} {c['golden']:6d} {c['golden undone']:6d}"
          f" {c['golden twice']:5d}  {dict(other)}")
say("C3a", [word(w) for w in ties(2) if holds(T4, w, 0, 1)] == ["a b", "a' b'"] and not list(ties(1)),
    "the ties of length 2 that hold in T_4: " + ", ".join(word(w) for w in ties(2) if holds(T4, w, 0, 1))
    + " (the second is the first with the names exchanged)")
say("C5", allok, f"each tie with two whole-number records holds in T_4 ({misses} other ties do not, so the test can fail)")
print("     first appearance:", first)
say("C6", first["golden"][0] == 3 and 2 * share[3][0] == share[3][1], f"golden first at length {first['golden'][0]}; "
    f"two records in {share[3][0]} of {share[3][1]} ties of length 3")
print("     C7, share with two whole-number records:", {k: f"{a}/{b}" for k, (a, b) in share.items() if b},
      "under a tenth at length 6:", 10 * share[6][0] < share[6][1])

print("== the shortest tie: pairs of coprime numbers")
from math import gcd
def plus(v, w, m, e=1):
    d = e * (v[0] * w[1] - v[1] * w[0]); return ((w[0] + d * v[0]) % m, (w[1] + d * v[1]) % m)
def table(m, sign):
    V = [(x, y) for x in range(m) for y in range(m) if gcd(gcd(x, y), m) == 1]
    cl = (lambda v: min(v, ((-v[0]) % m, (-v[1]) % m))) if not sign else (lambda v: v)
    S = sorted({cl(v) for v in V}); ix = {v: i for i, v in enumerate(S)}
    return [[ix[cl(plus(a, b, m))] for b in S] for a in S], ix, cl
t2, t3, t3s = table(2, False)[0], table(3, False)[0], table(3, True)[0]
fibre = all(is_structure(q) for q in (t2, t3, t3s)) and len(orbit(t3s, 0)) == 8
say("C3b", iso(t2, R3) and iso(t3, T4) and fibre, "modulo 2 it is R_3; modulo 3 without sign it is T_4; with sign it has "
    f"{len(t3s)} things and is one world")
big = range(-9, 10); prim = [(x, y) for x in big for y in big if gcd(x, y) == 1]
det = lambda v, w: v[0] * w[1] - v[1] * w[0]
T = lambda v, w, e=1: (w[0] + e * det(v, w) * v[0], w[1] + e * det(v, w) * v[1])
okt = all((T(v, T(w, v)) in (w, (-w[0], -w[1]))) == (abs(det(v, w)) == 1 or w in (v, (-v[0], -v[1])))
          for v in prim for w in prim)
okm = all(T((1, 0), w) == (w[0] + w[1], w[1]) and T((0, 1), w, -1) == (w[0], w[0] + w[1]) and
          T((1, 0), w)[::-1] == T((0, 1), w[::-1], -1) for w in prim)
say("the moves", okt and okm, "on coprime pairs with entries up to 9: the tie holds exactly between pairs of determinant 1 or "
    "-1 (or equal ones); comparing by (1,0) is L, by (0,1) undone is R, and P carries one into the other")

print("== the golden tie in letters")
def red(w):
    o = []
    for g in w:
        if o and o[-1] == ~g: o.pop()
        else: o.append(g)
    return o
inv = lambda w: [~g for g in reversed(w)]
# G = F(x0, x1) with a acting by f: x0 -> x1, x1 -> x1 x0.  An element is (word, power of a).
def f(w, n):
    im = {0: [1], 1: [1, 0]}; bk = {1: [0], 0: [~0, 1]}                      # inverse: x1 -> x0, x0 -> x0' x1
    for _ in range(abs(n)):
        m = im if n > 0 else bk
        w = red([h for g in w for h in (m[g] if g >= 0 else inv(m[~g]))])
    return w
def mul(p, q): return (red(p[0] + f(q[0], p[1])), p[1] + q[1])
def iv(p): return (f(inv(p[0]), -p[1]), -p[1])
A, B = ([], 1), ([0], 1)
def conj(w, x):
    for g, e in reversed(w):
        h = A if g == "a" else B; h = h if e == 1 else iv(h); x = mul(mul(h, x), iv(h))
    return x
gold = (("a", 1), ("a", 1), ("b", -1))
say("letters", lin(gold) == (1, -1, -1) and conj(gold, A) == B and mul(mul(A, ([0], 0)), iv(A))[0] == [1]
    and mul(mul(A, ([1], 0)), iv(A))[0] == [1, 0],
    "with one comparison acting as x1 -> x1 x0, x0 -> x1, the tie b = a a b' > a holds in the group")

print("== records: which whole-number maps t have t and t - 1 invertible")
P2 = Counter()
R = range(-12, 13)
for a in R:
    for d in R:
        for b in R:
            for c in R:
                e = a * d - b * c
                if abs(e) == 1 and abs(e - a - d + 1) == 1: P2[(1, -(a + d), e)] += 1
r3 = range(-2, 3); P3 = set(); par = set()
for m in itertools.product(r3, repeat=9):
    a, b, c, d, e, g, h, i, j = m
    D3 = a * (e * j - g * i) - b * (d * j - g * h) + c * (d * i - e * h)
    if abs(D3) != 1: continue
    tr = a + e + j; s2 = a * e - b * d + a * j - c * h + e * j - g * i
    if abs(1 - tr + s2 - D3) == 1: P3.add((1, -tr, s2, -D3)); par.add((tr % 2, s2 % 2))
one = [t for t in (1, -1) if abs(t - 1) == 1]
say("C4", set(P2) == set(NAMES) and one == [] and len(P3) > 10,
    f"one record: none; two: {sorted(P2)}; three, entries up to 2: {len(P3)} polynomials, parities {sorted(par)}")
print("\nRESULT:", "all checks hold" if not bad else "failed: " + ", ".join(bad))
sys.exit(1 if bad else 0)
