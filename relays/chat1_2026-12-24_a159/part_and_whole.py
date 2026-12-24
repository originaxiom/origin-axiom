#!/usr/bin/env python3
"""Card W-P1. What is kept when nothing is chosen, how a comparison adds possibilities there, whether a ready-made list exists.
Exact, standard library. Noted before the first run: C1's guess for S_3 is wrong by hand (18 generating pairs, 6 automorphisms:
three kernels); it is left as written.   Control: --control reads the sign as +1, and then a list must exist."""
import sys
from itertools import product, permutations
from fractions import Fraction as Fr
CONTROL = "--control" in sys.argv
bad = []
def say(n, ok, t):
    print(("ok   " if ok else "FAIL ") + n + ": " + t)
    if not ok: bad.append(n)
# ---- small groups as permutations -------------------------------------------------------------------------------------
def mul(p, q): return tuple(p[i] for i in q)
def gen(gs):
    e = tuple(range(len(gs[0]))); S = {e: 0}; L = [e]
    for x in L:
        for g in gs:
            y = mul(g, x)
            if y not in S: S[y] = len(L); L.append(y)
    return L
def regular(elts, op): ix = {g: i for i, g in enumerate(elts)}; return {g: tuple(ix[op(g, h)] for h in elts) for g in elts}
def qmul(a, b):
    a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
    return (a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2, a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0)
Q8 = [tuple(s if i == k else 0 for i in range(4)) for k in range(4) for s in (1, -1)]
qr = regular(Q8, qmul); I, J, K = (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1); NEG = (-1, 0, 0, 0)
def heis(p): E = list(product(range(p), repeat=3)); return E, (lambda g, h: ((g[0]+h[0]) % p, (g[1]+h[1]) % p, (g[2]+h[2]+g[0]*h[1]) % p))
def cyc(n, k=1): return tuple((i + k) % n for i in range(n))
def refl(n): return tuple((-i) % n for i in range(n))
dic = regular([(a, b) for a in range(6) for b in range(2)],
              lambda g, h: ((g[0] + (-1) ** g[1] * h[0] + 3 * (g[1] & h[1])) % 6, (g[1] + h[1]) % 2))
hE, hop = heis(3); hr = regular(hE, hop)
G = {"S_3": [(1, 0, 2), (1, 2, 0)], "D_4": [cyc(4), refl(4)], "Q_8": [qr[I], qr[J]], "D_5": [cyc(5), refl(5)],
     "D_6": [cyc(6), refl(6)], "Dic_3": [dic[(1, 0)], dic[(0, 1)]], "A_4": [(1, 2, 0, 3), (1, 0, 3, 2)],
     "H(3), order 27": [hr[(1, 0, 0)], hr[(0, 1, 0)]]}
def signature(x, y):
    """the kernel of F_2 -> <x, y>, as the graph drawn from the identity"""
    e = tuple(range(len(x))); S = {e: 0}; L = [e]; out = []
    for g in L:
        for h in (x, y):
            z = mul(h, g)
            if z not in S: S[z] = len(L); L.append(z)
            out.append(S[z])
    return tuple(out)
res = {}
for n, gs in G.items():
    E = gen(gs); sig = {}
    for x in E:
        for y in E:
            s = signature(x, y)
            if len(s) == 2 * len(E): sig[(x, y)] = s
    kern = set(sig.values())
    kept = [k for k in kern if all(sig[m] == k for (x, y), s in sig.items() if s == k
                                   for m in ((x, mul(x, y)), (mul(x, y), y), (y, x)))]
    res[n] = (len(E), len(sig), len(kern), len(kept))
print("Q1. maps of the free group on two letters onto a group: order, maps, kernels, kernels kept by L, R and P")
for n, r in res.items(): print("    ", n, r)
say("C1", res["Q_8"][1:] == (24, 1, 1) and res["S_3"][2] == 1 and res["D_4"][2] == 3, "as written in the card")
say("C1'", res["Q_8"][2] == 1 and all(r[3] == 0 for n, r in res.items() if n not in ("Q_8", "H(3), order 27")),
    "Q_8 is the only one of the non-abelian groups up to order 12 with a kernel every move keeps")
print("Q2. order matters by a number z: a b = z b a")
okz = True
for p in (3, 5):
    E, op = heis(p); inv = {g: next(h for h in E if op(g, h) == (0, 0, 0)) for g in E}
    com = lambda x, y: op(op(x, y), op(inv[x], inv[y]))
    a, b = (1, 0, 0), (0, 1, 0); z = com(a, b)
    okz &= com(a, op(a, b)) == z and com(op(a, b), b) == z and com(b, a) == inv[z] != z
qi = {g: next(h for h in Q8 if qmul(g, h) == (1, 0, 0, 0)) for g in Q8}
c2 = lambda x, y: qmul(qmul(x, y), qmul(qi[x], qi[y]))
say("C2", okz and c2(I, J) == NEG == c2(J, I) == c2(I, qmul(I, J)),
    "at 3 and 5 the swap turns z into its inverse, a different number; L and R keep z; at 2, z = -1 is its own inverse")
print("Q3. a comparison written as a sum over the displacements")
h = Fr(1, 2); T2 = {(1, 0, 0, 0)}; L = [(Fr(1), Fr(0), Fr(0), Fr(0))]; S = set(L)
for x in L:
    for g in ((h, h, h, h), (Fr(0), Fr(1), Fr(0), Fr(0))):
        y = qmul(g, x)
        if y not in S: S.add(y); L.append(y)
out = {x for x in S if not (sum(c != 0 for c in x) == 1)}
halves = {tuple(h * s for s in t) for t in product((1, -1), repeat=4)}
def sizes(p, t):
    """X D(w) X^-1 = D(t w); returns the support of X in the basis D(v), solving for phases exactly; odd p"""
    a, b, c, d = t; half = pow(2, -1, p); w2 = lambda u, v: (u[0] * v[1] - u[1] * v[0]) * half % p
    V = list(product(range(p), repeat=2)); seen = {}; good = []
    for s in V:
        if s in seen: continue
        ph = {s: 0}; st = [s]; ok = True
        while st:
            v = st.pop()
            for w in V:
                tw = ((a * w[0] + b * w[1]) % p, (c * w[0] + d * w[1]) % p)
                u = ((v[0] + w[0]) % p, (v[1] + w[1]) % p); v2 = ((u[0] - tw[0]) % p, (u[1] - tw[1]) % p)
                q = (ph[v] + w2(v, w) - w2(tw, v2)) % p
                if v2 not in ph: ph[v2] = q; st.append(v2)
                elif ph[v2] != q: ok = False
        for v in ph: seen[v] = 1
        if ok: good.append(len(ph))
    return good
ok3 = True; tally = {}
for p in (3, 5):
    for t in product(range(p), repeat=4):
        if (t[0] * t[3] - t[1] * t[2]) % p != 1: continue
        g = sizes(p, t); one = (1 - t[0] - t[3] + 1) % p != 0            # det(t - 1) = 2 - trace
        ok3 &= len(g) == 1 and (g[0] == p * p) == one
        tally[(p, "one world" if one else "not", g[0])] = tally.get((p, "one world" if one else "not", g[0]), 0) + 1
say("C3", len(S) == 24 and out == halves and ok3, "the 16 other elements of 2T are the 16 sums (+-1 +- i +- j +- k)/2; at 3 "
    f"and 5, (order, one world or not, possibilities added, always with one size): count = {tally}")
two = {}
for nm, x in (("L", (1, 1, 0, 0)), ("R", (1, 0, 1, 0)), ("L after P", (1, 1, 1, 1)), ("nothing done", (1, 0, 0, 0))):
    two[nm] = sum(c != 0 for c in x)
act = lambda x: [next(q for q in Q8 if tuple(qmul(x, g)) == tuple(qmul(q, x))) for g in (I, J, K)]
nm = {I: "i", J: "j", K: "k", (0, -1, 0, 0): "-i", (0, 0, -1, 0): "-j", (0, 0, 0, -1): "-k"}
print("     at the common point, sums and what they do to i, j, k:", {str(x): [nm[q] for q in act(x)] for x in
      ((1, 1, 1, 1), (1, 1, 0, 0), (0, 1, 1, 0))})
print("Q4. ready-made lists")
def lists(E, op, minus, p):
    """does v: E -> p-th (for 2: fourth) roots exist with v(gh) = v(g) v(h) for commuting g, h and v(minus) = the number? """
    m = 4 if p == 2 else p; ix = {g: i for i, g in enumerate(E)}; rows = []
    one = next(g for g in E if all(op(g, x) == x for x in E))
    # exponents mod m; for m = 4 write v = base + 2 s with base from the square, and solve for s modulo 2
    if p == 2:
        base = {g: (0 if op(g, g) == one else 1) for g in E}; q = 2
        base[minus] = 0 if CONTROL else 2; base[one] = 0
        if CONTROL: base = {g: 0 for g in E}
        eq = lambda g, h: (base[op(g, h)] - base[g] - base[h]) % 4
    else: q = p; eq = lambda g, h: 0
    n = len(E); fixed = {one: 0, minus: 0 if p == 2 else 1}
    for g in E:
        for h in E:
            if op(g, h) != op(h, g): continue
            r = [0] * (n + 1); r[ix[g]] += 1; r[ix[h]] += 1; r[ix[op(g, h)]] -= 1; e = eq(g, h)
            if p == 2:
                if e % 2: return False
                r[n] = e // 2
            rows.append([x % q for x in r])
    for g, v in fixed.items(): r = [0] * (n + 1); r[ix[g]] = 1; r[n] = v % q; rows.append(r)
    piv = {}
    for r in rows:
        for c in range(n):
            if not r[c]: continue
            if c in piv: f = r[c]; r = [(x - f * y) % q for x, y in zip(r, piv[c])]
            else:
                f = pow(r[c], -1, q); piv[c] = [x * f % q for x in r]; break
        else:
            if r[n]: return False
    return True
def centre_product(E, op, z, p):
    """two commuting copies with the centres identified: pairs (g, h) modulo (z, z^-1)"""
    pw = [next(g for g in E if all(op(g, x) == x for x in E))]
    while len(pw) < p: pw.append(op(pw[-1], z))
    rep = lambda g, h: min((op(g, pw[k]), op(h, pw[-k % p])) for k in range(p))
    P = sorted({rep(g, h) for g in E for h in E}); return P, (lambda a, b: rep(op(a[0], b[0]), op(a[1], b[1]))), rep(z, pw[0])
E2, o2, m2 = centre_product(Q8, qmul, NEG, 2)
E3, o3, m3 = centre_product(*heis(3), (0, 0, 1), 3)
r = {"one copy, 2": lists(Q8, qmul, NEG, 2), "one copy, 3": lists(*heis(3), (0, 0, 1), 3), "one copy, 5": lists(*heis(5), (0, 0, 1), 5),
     f"two copies, 2 (order {len(E2)})": lists(E2, o2, m2, 2), f"two copies, 3 (order {len(E3)})": lists(E3, o3, m3, 3)}
want = [True, True, True, CONTROL, True]
say("C4", list(r.values()) == ([True, True, True, False, True]), f"a ready-made list exists: {r}")
ix = {g: i for i, g in enumerate(Q8)}
lft = lambda g: tuple(ix[qmul(g, x)] for x in Q8); rgt = lambda g: tuple(ix[qmul(x, qi[g])] for x in Q8)
W = gen([lft(I), lft(J), rgt(I), rgt(J)])
com = all(mul(lft(g), rgt(h)) == mul(rgt(h), lft(g)) for g in Q8 for h in Q8)
say("C5", len(W) == 32 and com and lft(NEG) == rgt(NEG) and not lists(W, mul, lft(NEG), 2),
    f"left and right on the 8 things: {len(W)} acts, the two sides commute and share the sign, no list")
sq = [[lft(I), rgt(I), mul(lft(I), rgt(I))], [rgt(J), lft(J), mul(lft(J), rgt(J))],
      [mul(lft(I), rgt(J)), mul(lft(J), rgt(I)), mul(lft(K), rgt(K))]]
e8 = tuple(range(8)); word = {e8: "+1", lft(NEG): "-1"}
pr = lambda t: word.get(mul(mul(t[0], t[1]), t[2]), "?")
print("     the square of nine, products along rows:", [pr(r) for r in sq], "down columns:", [pr([sq[a][b] for a in range(3)]) for b in range(3)])
print("     free choices in the square: each act stands in one row and one column, so any list gives equal products of all rows and all columns")
print("Q4'. what two parts of a balanced whole find")
H = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]; D3 = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
def dot(a, b): d = sum(x * y for x, y in zip(a, b)); n = sum(map(abs, a)) * sum(map(abs, b)); return (Fr(d), Fr(0)) if n == 1 else ((Fr(0), Fr(d, 3)) if n == 3 else (Fr(d, 3), Fr(0)))
def best(A):
    A = A + [tuple(-x for x in a) for a in A]; m = (0, None)
    for a, a2, b in product(A, repeat=3):
        for b2 in A:
            s = [sum(e * dot(*q)[k] for e, q in ((1, (a, b)), (1, (a, b2)), (1, (a2, b)), (-1, (a2, b2)))) for k in (0, 1)]
            v = float(s[0]) + float(s[1]) * 3 ** .5
            if v > m[0] + 1e-12: m = (v, (str(s[0]), str(s[1]) + " sqrt3", a, a2, b, b2))
    return m
b1, b2 = best(H), best(H + D3)
print("     Bell's sum, half-turns only:", b1); print("     half-turns and ticks:", b2)
say("C6", abs(b1[0] - 2) < 1e-12 and b2[0] > 2, f"2 with half-turns alone, {b2[0]:.4f} with the ticks (guess 2.3094: {abs(b2[0] - 4 / 3 ** .5) < 1e-9})")
print("\nRESULT:", "all hold" if not bad else "failed: " + ", ".join(bad)); sys.exit(1 if bad else 0)
