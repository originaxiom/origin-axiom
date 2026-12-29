#!/usr/bin/env python3
"""Which lines of the argument follow from line 4, now that the five is put in? Exact, whole numbers only.

Matter: products of N letters, any number n_k of each k (one hand counted against the other, the turn's own sign on
each k taken into n_k). At a special point the turn takes the letters in T over, so a product S counts n_k (-1)^|S & T|.
Charges: x_1 ... x_N with sum nothing (all of them stay charges, since the turn is diagonal).
Sums asked for in D = 2p - 2 further dimensions: the powers p, p-2, ... of the charges.
Hand: some charge is there another number of times than its opposite (counted over the point, or both points).
Mended after the first run (lines_that_follow_run1_out.txt): the products of none and of all letters have no charge, are
their own opposites, and say nothing of a hand. The first run had counted them as one."""
import itertools, random, sys
from fractions import Fraction
from math import comb
random.seed(186)

def nullspace(rows, n):
    m = [list(map(Fraction, r)) for r in rows]; piv = []; r = 0
    for c in range(n):
        q = next((i for i in range(r, len(m)) if m[i][c]), None)
        if q is None: continue
        m[r], m[q] = m[q], m[r]; d = m[r][c]; m[r] = [v / d for v in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c]:
                f = m[i][c]; m[i] = [a - f * b for a, b in zip(m[i], m[r])]
        piv.append(c); r += 1
    out = []
    for c in range(n):
        if c in piv: continue
        v = [Fraction(0)] * n; v[c] = Fraction(1)
        for i, pc in enumerate(piv): v[pc] = -m[i][c]
        out.append(v)
    return out

def points(N, how_many):
    for _ in range(how_many):
        x = [random.randint(-30, 30) for _ in range(N - 1)]
        yield x + [-sum(x)]

def subsets(N):
    return [S for k in range(N + 1) for S in itertools.combinations(range(N), k)]

def net_by_charge(N, Ts, v):
    """net number of each charge less its opposite; S and its complement have opposite charges."""
    out = {}
    for S in subsets(N):
        c = sum(v[i * (N + 1) + len(S)] * (-1) ** len(set(S) & T) for i, T in enumerate(Ts))
        comp = tuple(j for j in range(N) if j not in S)
        out[S] = out.get(S, 0) + c; out[comp] = out.get(comp, 0) - c
    out[()] = out[tuple(range(N))] = 0
    return out

def solutions(N, ps, Ts):
    n = N + 1; rows = []
    sub = subsets(N)
    for x in points(N, 6 * n * len(Ts) + 10):
        for p in ps:
            r = [0] * (n * len(Ts))
            for S in sub:
                q = sum(x[j] for j in S) ** p
                for i, T in enumerate(Ts):
                    r[i * n + len(S)] += q * (-1) ** len(set(S) & T)
            rows.append(r)
    return nullspace(rows, n * len(Ts))

def hands(N, Ts, sols):
    """the solutions modulo those without a hand, as a list of net tables that are independent"""
    keys = subsets(N); tabs = [[net_by_charge(N, Ts, v)[S] for S in keys] for v in sols]
    basis = []
    for t in tabs:
        if len(nullspace(list(zip(*(basis + [t]))), len(basis) + 1)) == 0: basis.append(t)
    return keys, basis

def powers(D):
    p = D // 2 + 1
    return list(range(p, 0, -2)) if p % 2 else list(range(p, -1, -2))

print("1. five letters, four dimensions, any number of each product: t letters turned at both points alike")
for t in range(6):
    T = frozenset(range(t)); s = solutions(5, powers(4), [T]); k, b = hands(5, [T], s)
    if b:
        lab = {S: v for S, v in zip(k, b[0]) if v and len(S) in (1, 2)}
        whole = len({v for S, v in lab.items() if len(S) == 1}) == 1 and len({v for S, v in lab.items() if len(S) == 2}) == 1
        print(f"   t = {t}: hands left {len(b)}; one letter {b[0][1]}, two letters {b[0][6]}; whole: {whole}")
    else: print(f"   t = {t}: hands left 0")

print("2. five letters, the two points not alike: all pairs up to a change of names")
seen = set(); bad = []
for a in range(6):
    for both in range(a + 1):
        for c in range(both, 6 - a + both):
            T1 = frozenset(range(a)); T2 = frozenset(range(a - both, a - both + c))
            if T1 == T2 or max(T2, default=0) > 4: continue
            s = solutions(5, powers(4), [T1, T2]); k, b = hands(5, [T1, T2], s)
            central = [T for T in (T1, T2) if len(T) in (0, 5)]
            want = len(central) and 1
            parted = [x for x in b if len({x[i] for i in range(1, 6)}) > 1 or len({x[i] for i in range(6, 16)}) > 1]
            seen.add((a, c, both)); 
            if len(b) != want or parted: bad.append((sorted(T1), sorted(T2), len(b), len(parted)))
print(f"   {len(seen)} pairs; hands that are parted, or more than the whole family of a point that turns all alike: {bad if bad else 'none'}")

print("3. as many letters as D/2 + 3, any number of each product: which t leave a hand")
for N in range(4, 9):
    D = 2 * N - 6
    print(f"   N = {N}, D = {D}: t =", [t for t in range(N + 1) if hands(N, [frozenset(range(t))], solutions(N, powers(D), [frozenset(range(t))]))[1]])

print("4. more letters than that, four dimensions (the line was needed there)")
for N in (6, 7, 8):
    print(f"   N = {N}, D = 4: t =", [t for t in range(N + 1) if hands(N, [frozenset(range(t))], solutions(N, powers(4), [frozenset(range(t))]))[1]])

print("5. the even half alone, by its series: t passes just if the one of t, N - t that is odd is more than D/2 + 1")
def even_half_ok(N, D, t):
    T = set(range(t))
    for x in points(N, 12):
        for p in powers(D):
            if sum((-1) ** len(set(S) & T) * sum(x[j] for j in S) ** p for S in subsets(N) if len(S) % 2 == 0): return False
    return True
ok = True
for N in (3, 5, 7, 9):
    for D in (4, 8, 12):
        got = [t for t in range(N + 1) if even_half_ok(N, D, t)]
        rule = [t for t in range(N + 1) if (t if t % 2 else N - t) > D // 2 + 1]
        ok &= got == rule; print(f"   N = {N}, D = {D}: t = {got}", "" if got == rule else f"RULE SAYS {rule}")
print("   the rule holds:", ok)

print("6. control, has to fail: the sums not asked for, five letters, two turned")
T = frozenset({0, 1}); n = 6
print("   hands left:", len(hands(5, [T], [[Fraction(int(i == j)) for i in range(n)] for j in range(n)])[1]))
print("   only the first power asked for:", len(hands(5, [T], solutions(5, [1], [T]))[1]))
print("   only the third power asked for:", len(hands(5, [T], solutions(5, [3], [T]))[1]))
