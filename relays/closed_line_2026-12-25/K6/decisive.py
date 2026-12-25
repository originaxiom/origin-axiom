"""The three answers of P-908 as quotients of one group: the tick done twelve times to be nothing. Exact; standard library only; no data.

G_k = < A, B, T | T A T^-1 = B A, T B T^-1 = A, T^k >.  Checked here:
 1. T has order exactly k in G_k (the map A, B -> 0, T -> 1 onto Z/k respects the relations), so a homomorphism G_m -> G_n that
    sends A, B, T to A, B, T exists exactly if n divides m. Among 3, 4 and 6 only G_6 -> G_3 exists; the least k with G_k -> G_3,
    G_k -> G_4 and G_k -> G_6 all three is lcm(3, 4, 6) = 12.
 2. At the common point (A -> i, B -> j in the unit quaternions) the tick's lift U is found by search among the 24 units
    (+-1, +-i, +-j, +-k, (+-1 +-i +-j +-k)/2) as the one of positive real part with U i U^-1 = j i, U j U^-1 = i (its negative is
    the only other). With the swap done twice nothing (B2063) the turn on the state is X = sqrt(-1) U.
    U has order 6, -U order 3, X order 12 with X^6 = -1. So the state at the quarter is a representation of G_12 on which T has
    order 12; of G_6 it is not one, and of G_3 the state with the phase a half is one (the doublet of the group of order 24).
 3. G_3 and G_4 are finite of orders 24 and 20, by coset enumeration here; the kernel of G_12 -> G_4 x G_3 therefore has index at
    most 480 in G_12, and G_12 maps onto G_6, the crystal of B2064, so G_12 is infinite if G_6 is (B2064's crystal_group.py)."""
from fractions import Fraction as Fr
from math import lcm

# ---- quaternions with rational coefficients (w, x, y, z) = w + x i + y j + z k
def qmul(p, q):
    a, b, c, d = p; e, f, g, h = q
    return (a*e - b*f - c*g - d*h, a*f + b*e + c*h - d*g, a*g - b*h + c*e + d*f, a*h + b*g - c*f + d*e)
def qinv(p):
    n = sum(x * x for x in p); return (p[0] / n, -p[1] / n, -p[2] / n, -p[3] / n)
def qpow(p, k):
    r = (Fr(1), Fr(0), Fr(0), Fr(0))
    for _ in range(k): r = qmul(r, p)
    return r
ONE = (Fr(1), Fr(0), Fr(0), Fr(0)); MINUS = (Fr(-1), Fr(0), Fr(0), Fr(0))
I = (Fr(0), Fr(1), Fr(0), Fr(0)); J = (Fr(0), Fr(0), Fr(1), Fr(0))
def order(p, top=48): return next(k for k in range(1, top) if qpow(p, k) == ONE)

# 2. the lift carries the tick: T A T^-1 = B A, T B T^-1 = A with A -> i, B -> j
import itertools
conj = lambda u, x: qmul(qmul(u, x), qinv(u))
units = [tuple(Fr(s) if n == m else Fr(0) for n in range(4)) for m in range(4) for s in (1, -1)] + [tuple(Fr(s, 2) for s in t) for t in itertools.product((1, -1), repeat=4)]
lifts = [u for u in units if conj(u, I) == qmul(J, I) and conj(u, J) == I]
U = next(u for u in lifts if u[0] > 0)
ok_rel = len(units) == 24 and len(lifts) == 2 and sorted(lifts) == sorted([U, tuple(-x for x in U)])
oU = order(U); omU = order(tuple(-x for x in U))
# X = sqrt(-1) U: X^k = (sqrt(-1))^k U^k; X^k = 1 exactly if k = 0 mod 4 and U^k = 1, or k = 2 mod 4 and U^k = -1
def x_is_one(k):
    u = qpow(U, k)
    return (k % 4 == 0 and u == ONE) or (k % 4 == 2 and u == MINUS)
def x_is_minus_one(k):
    u = qpow(U, k)
    return (k % 4 == 0 and u == MINUS) or (k % 4 == 2 and u == ONE)
oX = next(k for k in range(1, 49) if x_is_one(k))

# 3. coset enumeration (Todd-Coxeter, HLT) for the finite ones
def enum(rels, ngens=3, limit=200000):
    cols = list(range(1, ngens + 1)) + [-g for g in range(1, ngens + 1)]; ci = {g: i for i, g in enumerate(cols)}
    tab = [[-1] * len(cols)]; par = [0]
    def find(c):
        while par[c] != c: par[c] = par[par[c]]; c = par[c]
        return c
    todo = []
    def merge(a, b):
        a, b = find(a), find(b)
        if a != b:
            if a > b: a, b = b, a
            par[b] = a; todo.append(b)
    def settle():
        while todo:
            b = todo.pop()
            for i, g in enumerate(cols):
                d = tab[b][i]
                if d < 0: continue
                tab[b][i] = -1; d = find(d); a = find(b); j = ci[-g]
                if tab[d][j] >= 0 and find(tab[d][j]) == b: tab[d][j] = -1
                if tab[a][i] < 0: tab[a][i] = d
                else: merge(tab[a][i], d)
                d = find(d); a = find(a)
                if tab[d][j] < 0: tab[d][j] = a
                else: merge(tab[d][j], a)
    def new(c, g):
        if len(tab) > limit: raise MemoryError
        d = len(tab); tab.append([-1] * len(cols)); par.append(d); tab[c][ci[g]] = d; tab[d][ci[-g]] = c
    def scan(c, w):
        while True:
            f, i, b, j = find(c), 0, find(c), len(w) - 1
            while i <= j and tab[f][ci[w[i]]] >= 0: f = find(tab[f][ci[w[i]]]); i += 1
            if i > j:
                if f != b: merge(f, b); settle()
                return
            while j >= i and tab[b][ci[-w[j]]] >= 0: b = find(tab[b][ci[-w[j]]]); j -= 1
            if j < i: merge(f, b); settle(); return
            if j == i: tab[f][ci[w[i]]] = b; tab[b][ci[-w[i]]] = f; return
            new(f, w[i])
    c = 0
    while c < len(tab):
        if find(c) == c:
            for w in rels:
                scan(c, w)
                if find(c) != c: break
            if find(c) == c:
                for g in cols:
                    if tab[c][ci[g]] < 0: new(c, g)
        c += 1
    return sum(1 for c in range(len(tab)) if find(c) == c)
A, B, T = 1, 2, 3
def G(k): return [(T, A, -T, -A, -B), (T, B, -T, -A), (T,) * k]          # T A T^-1 (B A)^-1 ; T B T^-1 A^-1 ; T^k
orders = {k: enum(G(k)) for k in (3, 4)}

lines = [
    "the lift of the tick at the common point, found among the 24 units: U = (%s + %s i + %s j + %s k), and -U the only other: %s" % (*U, ok_rel),
    "order of U: %d; of -U: %d; of X = sqrt(-1) U: %d; X^6 = -1: %s" % (oU, omU, oX, x_is_minus_one(6)),
    "the least k with T-respecting maps of G_k onto G_3, G_4 and G_6: lcm(3, 4, 6) = %d; it is the order of X: %s" % (lcm(3, 4, 6), lcm(3, 4, 6) == oX),
    "T-respecting maps among G_3, G_4, G_6 (n divides m): %s" % sorted((m, n) for m in (3, 4, 6) for n in (3, 4, 6) if m != n and m % n == 0),
    "orders by coset enumeration: G_3 = %d, G_4 = %d; the product bounds the index of the common kernel in G_12 by %d" % (orders[3], orders[4], orders[3] * orders[4]),
]
for s in lines: print("DECISIVE: " + s)
assert ok_rel and (oU, omU, oX) == (6, 3, 12) and x_is_minus_one(6) and orders == {3: 24, 4: 20}
