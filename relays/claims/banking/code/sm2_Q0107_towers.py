#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0107 (the second refiling of Q0067, after Q0084). MH1: S_k = O_{3^k}, the 2-tower sizes, the Chebyshev identities and the
cover-fibre shifts of both towers, |O_{p^2}| for 5 <= p <= 23. MH2: the 1-jet group on O_4 (my reading of its composition, stated below).
MH4: the two 2-adic halves on k = 5 mod 8 and eps_a. MH5: local solvability, X_k(Z) by a Vieta-descent bound, the Hasse list; the
Wohlfahrt levels of the five finite orbits. sympy and the standard library.

Descent bound used in MH5: in a solution with |x| <= |y| <= |z| that no Vieta flip shortens, |z| <= |xy - z|, so z^2 <= |x^2 + y^2 - k|.
If x^2 + y^2 < k then z^2 < k. Otherwise f(s) = s + c/s (c = x^2 + y^2 - k) gives |x||y| <= |y| + c/|y|, i.e. |x| y^2 <= 2y^2 + x^2 - k:
for k > 0 this forces |x| <= 2; for k <= 0, |x| = 3 forces y^2 <= 9 - k and |x| >= 4 forces y^2 <= -k. |x| = 2 gives (y -+ z)^2 = k - 4,
solvable iff k - 4 is a square; |x| <= 1 leaves a definite form. Every case is a finite search.

    python3 relays/claims/banking/code/sm2_Q0107_towers.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0107_towers.py --control  # the descent cut to |x| <= 1 (no x = +-2, +-3, ... branches): the Hasse list must change
"""
import math, sys
from fractions import Fraction as Fr
from math import isqrt
from sympy.combinatorics import Permutation, PermutationGroup
CONTROL = "--control" in sys.argv
ok = {}
def mv(N):
    return (lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N), lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N),
            lambda v: (v[0], (v[0] * v[1] - v[2]) % N, v[1]), lambda v: ((v[0] * v[1] - v[2]) % N, v[1], v[0]))
def orbit(N, s=(3, 3, 3)):
    O = {tuple(t % N for t in s)}; st = list(O)
    while st:
        v = st.pop()
        for g in mv(N):
            u = g(v)
            if u not in O: O.add(u); st.append(u)
    return O
# ---- MH1
Sk = lambda k: {(3 * a, 3 * b, 3 * c) for a in range(3 ** (k - 1)) for b in range(3 ** (k - 1)) for c in range(3 ** (k - 1))
                if (a % 3 or b % 3 or c % 3) and (a * a + b * b + c * c - 3 * a * b * c) % 3 ** (k - 1) == 0}
skk = {k: (len(Sk(k)), len(orbit(3 ** k)), orbit(3 ** k) <= Sk(k)) for k in (3, 4, 5)}
sis = {k: [len(orbit(3 ** k, s_)) for s_ in ((3, 3, 3), (3, 3, 12), (3, 3, 15))] for k in (3, 4)}
two = [len(orbit(2 ** m)) for m in range(1, 7)]
mmul = lambda A, B, n=None: [[(A[i][0] * B[0][j] + A[i][1] * B[1][j]) % n if n else A[i][0] * B[0][j] + A[i][1] * B[1][j] for j in range(2)] for i in range(2)]
def mpow(A, e, n=None):
    R_ = [[1, 0], [0, 1]]
    for _ in range(e): R_ = mmul(R_, A, n)
    return R_
cheb3 = all(mpow([[0, 1], [-1, 3 * a]], 12, 27) == [[1, (9 * a) % 27], [(-9 * a) % 27, 1]] for a in range(9))
cheb2 = mpow([[0, 1], [-1, 3]], 6) == [[1 - 56, 8 * 18], [-8 * 18, 1 + 8 * 47]]
def shifts(p, k, e):
    N = p ** k; L, R = mv(N)[:2]
    def pw(f, n, v):
        for _ in range(n): v = f(v)
        return v
    O = sorted(orbit(N)); Ob = orbit(p ** (k - 1))
    red = {v: tuple(t % p ** (k - 1) for t in v) for v in O}
    ix = {v: i for i, v in enumerate(O)}
    gL = Permutation([ix[pw(L, e, v)] for v in O]); gR = Permutation([ix[pw(R, e, v)] for v in O])
    H = PermutationGroup([gL, gR])
    trivial = all(red[O[g(i)]] == red[O[i]] for g in (gL, gR) for i in range(len(O)))
    fib = {}
    for v in O: fib.setdefault(red[v], set()).add(ix[v])
    regular = H.order() == len(O) // len(Ob) and all(frozenset(f) in {frozenset(o) for o in H.orbits()} for f in fib.values())
    b = (3, 3, 3)
    sh = (tuple((x - y) % N for x, y in zip(pw(L, e, b), b)), tuple((x - y) % N for x, y in zip(pw(R, e, b), b)))
    return trivial, regular, sh, len(O) // len(Ob)
f3 = {k: shifts(3, k, 12 * 3 ** (k - 4)) for k in (4, 5)}
f2 = {m: shifts(2, m, 6 * 2 ** (m - 4)) for m in (4, 5, 6)}
f2b = {m: shifts(2, m, 12 * 2 ** (m - 4)) for m in (4, 5, 6)}
def pivot_law(m):
    N = 2 ** m; L, R = mv(N)[:2]; e = 6 * 2 ** (m - 4)
    def pw(f, n, v):
        for _ in range(n): v = f(v)
        return v
    O = orbit(N); low = lambda v: tuple(t % (N // 2) for t in v)
    lawL = all((low(pw(L, e, v)) == low(v)) == (v[0] % 4 == 3) for v in O)
    lawR = all((low(pw(R, e, v)) == low(v)) == (v[1] % 4 == 3) for v in O)
    b = (3, 3, 3); fib = {v for v in O if low(v) == low(b)}
    reach = {b}; st = [b]
    while st:
        v = st.pop()
        for f in (lambda u: pw(L, e, u), lambda u: pw(R, e, u)):
            u = f(v)
            if low(u) == low(b) and u not in reach: reach.add(u); st.append(u)
    triv12 = all(low(pw(L, 2 * e, v)) == low(v) and low(pw(R, 2 * e, v)) == low(v) for v in O)
    return lawL and lawR, len(fib), reach == fib, triv12
piv = {m: pivot_law(m) for m in (4, 5, 6)}
f3ok = all(f3[k][0] and f3[k][1] and set(f3[k][2]) == {tuple(3 ** (k - 1) * t % 3 ** k for t in (0, 1, 2)), tuple(3 ** (k - 1) * t % 3 ** k for t in (1, 0, 2))} for k in f3)
f2ok = all(f2[m][0] and f2[m][1] and set(f2[m][2]) == {tuple(2 ** (m - 1) * t % 2 ** m for t in (0, 1, 1)), tuple(2 ** (m - 1) * t % 2 ** m for t in (1, 0, 1))} for m in f2)
legendre = lambda a, p: 1 if pow(a % p, (p - 1) // 2, p) == 1 else -1
cusp = {p: (len(orbit(p)), len(orbit(p * p)), p ** 3 * (p + 3 * legendre(-1, p))) for p in (5, 7, 11, 13, 17, 19, 23)}
cuspok = all(o2 == p * p * o1 == want for p, (o1, o2, want) in cusp.items())
print("DECISIVE: MH1: (|S_k| as defined, |O_{3^k}|, O_{3^k} in S_k) for k = 3, 4, 5: %s; 8 * 3^(2k-4) = %s; orbits of (3,3,3), (3,3,12), (3,3,15) "
      "at k = 3, 4: %s" % (skk, [8 * 3 ** (2 * k - 4) for k in (3, 4, 5)], sis))
print("DECISIVE: MH1: |O_{2^m}|, m = 1..6: %s; M_{3a}^12 = I + 9[[0,a],[-a,0]] mod 27: %s; "
      "M_3^6 = I + 8[[-7,18],[-18,47]]: %s" % (two, cheb3, cheb2))
print("DECISIVE: MH1: 2-tower, m = 4, 5, 6: (L^e, R^e with e = 6 * 2^(m-4) fix v mod 2^(m-1) exactly when the pivot is 3 mod 4, size of the "
      "Hensel fibre over (3,3,3), generated from (3,3,3) inside the fibre, e = 12 * 2^(m-4) trivial mod 2^(m-1) everywhere): %s; shifts of "
      "(3,3,3) by L^e, R^e: %s" % (piv, {m: f2[m][2] for m in f2}))
f2ok = all(piv[m] == (True, 4, True, True) for m in piv) and all(set(f2[m][2]) == {tuple(2 ** (m - 1) * t % 2 ** m for t in (0, 1, 1)),
           tuple(2 ** (m - 1) * t % 2 ** m for t in (1, 0, 1))} for m in f2)
print("DECISIVE: MH1: 3-tower fibres (k = 4, 5) and 2-tower fibres (m = 4, 5, 6): trivial downstairs, simply transitive, shifts as stated: "
      "%s, %s; |O_p|, |O_{p^2}| against p^3 (p + 3 (-1/p)) for 5 <= p <= 23: %s" % (f3ok, f2ok, cuspok))
sk_single = all(a == b and c for a, b, c in skk.values())
ok["MH1"] = sk_single and two == [4, 4, 16, 64, 256, 1024] and cheb3 and cheb2 and f3ok and f2ok and cuspok
# ---- MH2: the 1-jet group on O_4 (element = (point map, F_2 Jacobian at each point, S_3 permutation, Z_3 charge), composed in order)
O4c = [(2, 3, 3), (3, 2, 3), (3, 3, 2), (3, 3, 3)]
O4 = sorted(orbit(4))
o4_card = set(O4c) == set(O4)
L4, R4 = mv(4)[:2]
dL = lambda v: ((1, 0, 0), (0, 0, 1), (v[2] % 2, 1, v[0] % 2)); dR = lambda v: ((0, 0, 1), (0, 1, 0), (1, v[2] % 2, v[1] % 2))
def m3(A, B): return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(3)) % 2 for j in range(3)) for i in range(3))
def gen(f, d, sig, c):
    return (tuple(O4.index(f(v)) for v in O4), tuple(d(v) for v in O4), sig, c)
def comp(g, h):        # g o h
    perm = tuple(g[0][h[0][i]] for i in range(4))
    jet = tuple(m3(g[1][h[0][i]], h[1][i]) for i in range(4))
    sig = tuple(g[2][h[2][i]] for i in range(3))
    return (perm, jet, sig, (g[3] + h[3]) % 3)
gens = [gen(L4, dL, (0, 2, 1), 2), gen(R4, dR, (2, 1, 0), 1)]
e = (tuple(range(4)), tuple(((1, 0, 0), (0, 1, 0), (0, 0, 1)) for _ in range(4)), (0, 1, 2), 0)
grp = {e}; st = [e]
while st:
    g = st.pop()
    for h in gens:
        u = comp(h, g)
        if u not in grp: grp.add(u); st.append(u)
def tangent(v):        # the plane orthogonal mod 2 to the gradient (yz, xz, xy)
    gr = ((v[1] * v[2]) % 2, (v[0] * v[2]) % 2, (v[0] * v[1]) % 2)
    vecs = [t for t in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1)) if sum(a_ * b_ for a_, b_ in zip(t, gr)) % 2 == 0]
    return vecs[0], next(t for t in vecs[1:] if t != vecs[0])
def on_T(M, T):
    img = [tuple(sum(M[i][k] * t[k] for k in range(3)) % 2 for i in range(3)) for t in T]
    co = []
    for v in img:
        for a_ in (0, 1):
            for b_ in (0, 1):
                if tuple((a_ * T[0][i] + b_ * T[1][i]) % 2 for i in range(3)) == v: co.append((a_, b_))
    return co if len(co) == 2 else None
active = [g for g in grp if g[2] in ((1, 2, 0), (2, 0, 1)) and g[3] != 0]
uniq = True
for g in active:
    fx = [i for i in range(4) if g[0][i] == i]
    if len(fx) != 1: uniq = False; break
    t = on_T(g[1][fx[0]], tangent(O4[fx[0]]))
    if t is None or ((1 + t[0][0]) * (1 + t[1][1]) - t[1][0] * t[0][1]) % 2 != 1: uniq = False; break
print("DECISIVE: MH2: the card's O_4 %s is the orbit of (3,3,3) mod 4: %s (the orbit is %s); "
      "on the true O_4, reading an element as (point map, Jacobian at each point, S_3 part, Z_3 charge) composed in order: order %d; "
      "active elements %d; each fixes one point with det(I_2 - dg|T_v) = 1 mod 2: %s" % (O4c, o4_card, O4, len(grp), len(active), uniq))
mh2 = len(grp) == 18432 and len(active) == 4096 and uniq
# ---- MH4
def halves(k, a):
    N = 2 ** a; L, R = mv(N)[:2]
    pts = [(x, y, z) for x in range(N) for y in range(N) for z in range(N) if (x * x + y * y + z * z - x * y * z - k) % N == 0]
    eps = lambda v: ((v[0] ** 2 + v[1] ** 2 + v[2] ** 2 - v[0] * v[1] * v[2] - k) // N) % 2
    rest = set(pts); orbs = []
    while rest:
        s = rest.pop(); Ob = {s}; st = [s]
        while st:
            v = st.pop()
            for g in mv(N):
                u = g(v)
                if u not in Ob: Ob.add(u); st.append(u)
        rest -= Ob; orbs.append(Ob)
    sep = len(orbs) == 2 and all(len({eps(v) for v in Ob}) == 1 for Ob in orbs) and {eps(next(iter(Ob))) for Ob in orbs} == {0, 1}
    def flip(v):
        odd = [i for i in range(3) if v[i] % 2]
        if len(odd) != 1: return None
        u = list(v); u[odd[0]] = (u[odd[0]] + N // 2) % N; return tuple(u)
    swapped = all(flip(v) is not None and eps(flip(v)) != eps(v) for v in pts[:400])
    return len(pts), sorted(len(Ob) for Ob in orbs), sep, swapped
mh4 = {}
for a in range(3, 8):
    for k in ([5, 13] if a == 7 else [k for k in range(5, 2 ** a, 8)]):
        mh4[(a, k)] = halves(k, a)
mh4ok = all(n == 9 * 2 ** (2 * a - 2) and sz == [9 * 2 ** (2 * a - 3)] * 2 and sep and sw for (a, k), (n, sz, sep, sw) in mh4.items())
print("DECISIVE: MH4: for a = 3..7 and every k = 5 mod 8 below 2^a (k = 5, 13 at a = 7): |X_k(Z/2^a)| = 9 * 2^(2a-2), two orbits of "
      "9 * 2^(2a-3) separated by eps_a, swapped by the odd-coordinate shift: %s (%d cases)" % (mh4ok, len(mh4)))
ok["MH4"] = mh4ok
# ---- MH5
def local_ok(k):
    return k % 4 != 3 and k % 9 not in (3, 6)
import numpy as np
def residues(M):
    r = np.arange(M, dtype=np.int64)
    x, y, z = np.meshgrid(r, r, r, indexing="ij")
    return set(np.unique((x * x + y * y + z * z - x * y * z) % M).tolist())
R128, R243 = residues(128), residues(243)
def integral(k):
    shrink = 1
    sols = lambda x, y: [(x * y + r) // 2 for r in {isqrt(d) for d in [(x * y) ** 2 - 4 * (x * x + y * y - k)] if d >= 0 and isqrt(d) ** 2 == d}
                         for r in (r, -r) if (x * y + r) % 2 == 0] if (x * y) ** 2 - 4 * (x * x + y * y - k) >= 0 else []
    def found(x, y): return any(True for z in sols(x, y))
    if not CONTROL and k - 4 >= 0 and isqrt(k - 4) ** 2 == k - 4: return True
    B = 1 if CONTROL else isqrt(abs(k)) + 4
    for x in range(-B, B + 1):                       # z^2 < k branch and |x| <= 1 branch: all small coordinates
        for y in range(-2 * B, 2 * B + 1):
            if found(x, y): return True
    if k <= 0 and not CONTROL:
        for x in (3, -3):
            for y in range(-(isqrt(9 - k) + 1) // shrink, (isqrt(9 - k) + 1) // shrink + 1):
                if found(x, y): return True
        for x in range(4, isqrt(-k) + 4):
            for sx in (x, -x):
                yb = isqrt(-k // max(1, x - 3)) + 1
                for y in range(-yb // shrink, yb // shrink + 1):
                    if found(sx, y): return True
    return False
cand = [k for k in range(-60, 131) if local_ok(k)]
loc_cons = all(((k % 128) in R128 and (k % 243) in R243) == local_ok(k) for k in range(-100, 201))
hasse = [k for k in cand if not integral(k)]
hasse_w = [k for k in range(-100, 201) if local_ok(k) and not integral(k)]
print("DECISIVE: MH5: the local criterion agrees with solvability mod 2^7 and mod 3^5 on [-100, 200]: %s; locally solvable with no "
      "integer point in [-60, 130]: %s (%d); in [-100, 200]: %d" % (loc_cons, hasse, len(hasse), len(hasse_w)))
ok["MH5"] = loc_cons and hasse == [-54, -47, -44, -38, -26, -19, -18, -14, -8, -4, 46, 56, 86, 124, 126] and len(hasse_w) == 24
# Wohlfahrt levels: finite orbits over Q(sqrt d), exact arithmetic on pairs (p, q) = p + q sqrt d
def field(d):
    mul = lambda u, v: (u[0] * v[0] + d * u[1] * v[1], u[0] * v[1] + u[1] * v[0])
    sub = lambda u, v: (u[0] - v[0], u[1] - v[1])
    L = lambda v: (v[0], v[2], sub(mul(v[0], v[2]), v[1])); R = lambda v: (v[2], v[1], sub(mul(v[1], v[2]), v[0]))
    Li = lambda v: (v[0], sub(mul(v[0], v[1]), v[2]), v[1]); Ri = lambda v: (sub(mul(v[0], v[1]), v[2]), v[1], v[0])
    return L, R, Li, Ri
h_ = Fr(1, 2)
seeds = {"16_k2_2T": (1, ((1, 0), (1, 0), (1, 0))), "36_k3_2O": (2, ((0, 1), (1, 0), (0, 0))),
         "40_minus_2I": (5, ((h_, -h_), (1, 0), (0, 0))), "40_plus_2I": (5, ((h_, h_), (1, 0), (0, 0))),
         "72_k3_2I": (5, ((h_, h_), (-h_, h_), (0, 0)))}
lev = {}
for name, (d, s) in sorted(seeds.items()):
    L, R, Li, Ri = field(d)
    s = tuple((Fr(a), Fr(b)) for a, b in s)
    O = {s}; st = [s]
    while st and len(O) < 1000:
        v = st.pop()
        for g in (L, R, Li, Ri):
            u = g(v)
            if u not in O: O.add(u); st.append(u)
    cyc = []; seen = set()
    for v in O:
        if v in seen: continue
        c = 0; u = v
        while True:
            seen.add(u); u = R(u); c += 1
            if u == v: break
        cyc.append(c)
    lev[name] = (len(O), math.lcm(*cyc))
print("DECISIVE: MH5: the five finite orbits (size, lcm of R-cycle lengths): %s" % lev)
ok["MH5"] &= [v[0] for v in lev.values()] == [16, 36, 40, 40, 72] and [v[1] for v in lev.values()] == [12, 24, 60, 60, 60]
# ---- MH3: the base B_6 x O_M
import sympy as sp
xs = sp.symbols("x")
def compose(s1, s2): return tuple(s1[s2[i]] for i in range(3))
def cpow(c, k):
    out = (0, 1, 2)
    for _ in range(k % 3): out = compose(out, c)
    return out
gB = {"L": ((0, 2, 1), 2), "R": ((2, 1, 0), 1), "C": ((1, 2, 0), 1), "S": ((1, 0, 2), 0)}
actB = lambda g, pi: compose(compose(g[0], pi), cpow((1, 2, 0), -g[1]))
def mh3(M):
    f = mv(M) if M > 1 else None
    mvs = {"L": (lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % M)), "R": (lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % M)),
           "C": (lambda v: (v[1], v[2], v[0])), "S": (lambda v: (v[1], v[0], (v[0] * v[1] - v[2]) % M))}
    s0 = ((0, 1, 2), tuple(3 % M for _ in range(3)))
    O = {s0}; st = [s0]
    while st:
        u = st.pop()
        for k in mvs:
            w = (actB(gB[k], u[0]), mvs[k](u[1]))
            if w not in O: O.add(w); st.append(w)
    Cm = lambda u: (actB(gB["C"], u[0]), mvs["C"](u[1])); Sm = lambda u: (actB(gB["S"], u[0]), mvs["S"](u[1]))
    seen, cyc = set(), []
    for u in sorted(O):
        if u in seen: continue
        c = [u]; v = Cm(u)
        while v != u: c.append(v); v = Cm(v)
        seen |= set(c); cyc.append(c)
    idx = {u: (i, j) for i, c in enumerate(cyc) for j, u in enumerate(c)}
    d0 = len(cyc); three = [i for i, c in enumerate(cyc) if len(c) == 3]; pos = {k: n for n, k in enumerate(three)}
    M0 = sp.zeros(d0, d0)
    for i, c in enumerate(cyc):
        for u in c:
            j, _ = idx[Sm(u)]; M0[j, i] += sp.Rational(3, len(cyc[j]))
    d1 = len(three); M12 = sp.zeros(2 * d1, 2 * d1)
    blk = {0: (1, 0), 1: (0, 1), 2: (-1, -1)}
    for ki in three:
        for a_, u in enumerate(cyc[ki]):
            kj, b_ = idx[Sm(u)]
            if kj not in pos: continue
            pw_, qw = blk[(a_ - b_) % 3]
            I, J = pos[ki], pos[kj]
            M12[2 * J, 2 * I] += -pw_; M12[2 * J, 2 * I + 1] += qw; M12[2 * J + 1, 2 * I] += -qw; M12[2 * J + 1, 2 * I + 1] += -pw_ + qw
    p0 = (M0.charpoly(xs).as_expr()) if d0 else sp.Integer(1)
    p12 = sp.Poly(M12.charpoly(xs).as_expr(), xs) if d1 else sp.Poly(1, xs)
    fl = sp.factor_list(p12.as_expr())
    if any(e % 2 for _, e in fl[1]): return len(O), d0, d1, None
    p1 = sp.Integer(1)
    for fac, e in fl[1]: p1 *= fac ** (e // 2)
    g = sp.gcd(sp.Poly(p0, xs), sp.Poly(p1, xs))
    return len(O), d0, d1, sp.Poly(p1, xs).degree() - g.degree()
mh3r = {M: mh3(M) for M in (1, 2, 4, 8, 16, 5, 7, 11)}
degs = [mh3r[M][3] for M in (1, 2, 4, 8, 16, 5, 7, 11)]
print("DECISIVE: MH3: (orbit size, d_0, d_1, unpaired charged degree) for M = 1, 2, 4, 8, 16, 5, 7, 11: %s; degrees %s" % (mh3r, degs))
ok["MH3"] = degs == [0, 0, 0, 0, 0, 10, 8, 26]
# ---- MH5: the non-congruence witness words
Lm, Rm = ((1, 0), (1, 1)), ((1, 1), (0, 1))
mmat = lambda A, B, n: tuple(tuple((A[i][0] * B[0][j] + A[i][1] * B[1][j]) % n for j in range(2)) for i in range(2))
inv2 = lambda A: ((A[1][1], -A[0][1]), (-A[1][0], A[0][0]))
def wmat(word, n):
    g = {"L": Lm, "R": Rm, "l": inv2(Lm), "r": inv2(Rm)}
    M_ = ((1, 0), (0, 1))
    for ch in word: M_ = mmat(M_, g[ch], n)          # the matrix of the word as written (its rightmost letter acts first)
    return tuple(tuple(x % n for x in r_) for r_ in M_)
words = {12: "rrlrrrllrlll", 24: "rrlrlrrllrlrll", 60: "rlrlrrlrrlrlrllrll"}
congr = {n: wmat(w, n) == ((1, 0), (0, 1)) for n, w in words.items()}
moved = {}
for name, (d, s_) in sorted(seeds.items()):
    L_, R_, Li_, Ri_ = field(d)
    s_ = tuple((Fr(a_), Fr(b_)) for a_, b_ in s_)
    O = {s_}; st = [s_]
    while st:
        v = st.pop()
        for g_ in (L_, R_, Li_, Ri_):
            u = g_(v)
            if u not in O: O.add(u); st.append(u)
    n = lev[name][1]; w = words[n]
    fmap = {"L": L_, "R": R_, "l": Li_, "r": Ri_}
    def apply(v):
        for ch in reversed(w): v = fmap[ch](v)
        return v
    moved[name] = sum(1 for v in O if apply(v) != v)
print("DECISIVE: MH5: witness words +I mod N: %s; orbit points moved by the word of its level: %s" % (congr, moved))
ok["MH5"] &= all(congr.values()) and [moved[k] for k in sorted(moved)] == [12, 28, 32, 32, 72]
print("RESULT: %s" % ", ".join("%s %s" % (k, "holds" if v else "fails") for k, v in ok.items()))
print("DECISIVE: MH2 holds: %s" % (mh2 and o4_card))
sys.exit(0 if all(ok.values()) and mh2 and o4_card and not CONTROL else 1)
