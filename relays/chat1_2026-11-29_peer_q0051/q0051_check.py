#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0051 (fam3-v1-high-01): a second computation in other code, by other means.

The card is a bundle of four results on the Markoff congruence tower. This script checks the parts it can reach in its
own code, exactly where it can (integers, rationals, python-flint polynomials and matrices, sympy permutation groups)
and numerically in one place (a nullity by singular values, with an exact cross-check). It imports nothing of the
producer's and reads no file of theirs.

THE DEFINITIONS USED (the card's definitions field; masked digits read as stated here).
  Unscaled: O_M is the orbit of (3, 3, 3) mod M (the card's start is masked; (3, 3, 3), the root of the Markoff tree
  on x^2 + y^2 + z^2 = xyz, is this seat's reading, and the card's own orbit-size ratios test it) under
  L(x,y,z) = (x, z, xz - y) and R(x,y,z) = (z, y, yz - x); C(x,y,z) = (y, z, x), tau(x,y,z) = (y, x, z);
  W = sum_{j=0..2} (C^j L C^-j + C^j L^-1 C^-j) on functions on O_M. p_0 = charpoly of W on ker(C - 1); p_1 = charpoly
  on ker(1 + C + C^2) cap ker(tau - 1), which the card calls equivalent to ker(C - omega); this script checks that tau
  keeps O_M, commutes with W and turns C into C^-1, so that it may use that real form.
  paired = deg gcd(p_0(2x), p_1(x)), unpaired = deg p_1 - paired. Gamma_p = <L, R> on O_p.
  Scaled: O_{3^k} is the orbit of (1, 1, 1) mod 3^(k-1) on a1^2 + a2^2 + a3^2 = 3 a1 a2 a3 under L_s(a) = (a1, a3,
  3 a1 a3 - a2), R_s(a) = (a3, a2, 3 a2 a3 - a1); G_k = <L_s, R_s>; K_k = ker(G_k -> G_2) (G_2 acting on O_9);
  d_k = log_3 |G_k / G_(k-1)|. V_4 = the sign changes (1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1) as permutations of
  O_27; N_3 = (V_4 K_3) cap [G_3, G_3]; Q_6 = O_27 / N_3. On Q_6 x O_p the moves act on both factors at once.
  X_kappa: x^2 + y^2 + z^2 - xyz = kappa + 2 over F_p. On O_81: W_+ = L + R, c_r = zeta_9^r + zeta_9^-r,
  Q_r(W_+) = W_+^4 - (1 - 2 c_r) W_+^2 + 4; K_4 = ker(G_4 -> G_2) acting on itself by conjugation, and on its dual.

THE CONDITION, written before any of this was run. The card holds where this seat checks it if and only if all of:
  K1. (2z - xy)^2 - (x^2 - 4)(y^2 - 4) - 4(kappa - 2) = 4(x^2 + y^2 + z^2 - xyz - (kappa + 2)) in Z[x, y, z, kappa];
      #X_kappa(F_p) = p^2 + ((kappa - 2)/p)(3 + ((kappa + 2)/p)) p + 1 at every kappa for every odd prime p <= 101, by
      direct count of all p^3 triples; and #X_-2(F_3) = 1.
  K2. |O_15| = |O_5|, |O_45| = 8 |O_5|, |O_63| = 8 |O_7|, |O_189| = 72 |O_7|;
      |Gamma_5 / Gamma_5'| = |Gamma_7 / Gamma_7'| = 2.
  K3. tau keeps O_63 and O_189, commutes with W and conjugates C to C^-1 there; on O_63 the paired degree is 8 and
      gcd(p_0(2x), p_1(x)) = (x^2 - 1)^2 (x^2 - 2x - 1)(x^2 + 2x - 1); on O_189 (2016 points), deg p_1 = 671 and the
      paired degree is 663.
  K4. |G_3| = 216 on 72 points, |N_3| = 12, Q_6 has 6 points with 3 fixed by C; the unpaired degree is 10 on Q_6 x O_5
      and 8 on Q_6 x O_7; and the unpaired factor p_1 / gcd on Q_6 x O_7 equals that on O_189.
  K5. |G_2| = 24, and d_3, d_4, d_5 = 2, 2, 3 (|G_3|, |G_4|, |G_5| = 24 * 3^2, 24 * 3^4, 24 * 3^7).
  K6. On O_81 (648 points, |G_4| = 1944): K_4 has order 81 and is (Z/9)^2; the S_4 = G_4 / K_4 action on Dual(K_4) has
      19 orbits, of which exactly 3 have size 6, consist of order-9 characters and are closed under inversion; the
      product over r in {1, 2, 4} of x^4 - (1 - 2 c_r) x^2 + 4 is x^12 - 3x^10 + 3x^8 - 21x^6 + 12x^4 - 48x^2 + 64
      (as a resultant against t^3 - 3t + 1); and dim ker Q_r(W_+) = 8 for r = 1, 2, 4 (singular values, gap 1e-8),
      with dim ker of the degree-12 product, exact over Q, equal to 24.
  Any one failing is a fault in the card as this seat reads it, or in this seat's reading; the note says which.

Before this script's first run its sector code was tried on O_11 and O_13, which the card does not name, and its
tower code once at k = 2 (it printed |G_2| = 24, which the card's definitions state).

NOT CHECKED HERE: the Kempner valuation and truncation theorem, the Hall polycyclic sifting, d_6 to d_11 and |G_11|; the
all-k Hensel and Goursat arguments as such; the pure-translation 2-jet; the fixed-point counts over G_3 \\ N_3 and
G_4 \\ pi_4^-1(N_3); the Mackey double-coset count; the card's controls.

    python3 relays/chat1_2026-11-29_peer_q0051/q0051_check.py            # the check; exits 0, prints the verdict
    python3 relays/chat1_2026-11-29_peer_q0051/q0051_check.py --control  # one input made wrong per part; exits 1
"""
import itertools
import sys
from math import gcd

import flint
import numpy as np
import sympy as sp
from sympy.combinatorics import Permutation, PermutationGroup

CONTROL = "--control" in sys.argv
RESULTS = {}


def say(text):
    print("DECISIVE: " + text, flush=True)


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def primes(n):
    return [p for p in range(3, n + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


# ---------------------------------------------------------------- K1
def k1():
    x, y, z, kap = sp.symbols("x y z kappa")
    ident = sp.expand((2 * z - x * y) ** 2 - (x ** 2 - 4) * (y ** 2 - 4) - 4 * (kap - 2)
                      - 4 * (x ** 2 + y ** 2 + z ** 2 - x * y * z - (kap + 2))) == 0
    ok = True
    for p in primes(101):
        cnt = [0] * p
        for a in range(p):
            for b in range(p):
                base = a * a + b * b
                ab = a * b
                for c in range(p):
                    cnt[(base + c * c - ab * c - 2) % p] += 1
        for kv in range(p):
            sgn3 = -1 if (CONTROL and p == 7) else 1          # wrong on purpose in the control
            want = p * p + legendre(kv - 2, p) * (3 + sgn3 * legendre(kv + 2, p)) * p + 1
            if cnt[kv] != want:
                ok = False
    cnt3 = sum(1 for a in range(3) for b in range(3) for c in range(3) if (a * a + b * b + c * c - a * b * c) % 3 == 0)
    ok_all = ident and ok and cnt3 == 1
    say("K1 conic identity: %s; branchless law at every kappa for every odd prime <= 101: %s; #X_-2(F_3) = %d; as the "
        "card says: %s" % (ident, ok, cnt3, ok_all))
    return ok_all


# ---------------------------------------------------------------- orbits and the walk
def Lm(v, M):
    return (v[0], v[2], (v[0] * v[2] - v[1]) % M)


def Rm(v, M):
    return (v[2], v[1], (v[1] * v[2] - v[0]) % M)


def Linv(v, M):
    return (v[0], (v[0] * v[1] - v[2]) % M, v[1])


def Cm(v, M):
    return (v[1], v[2], v[0])


def Cinv(v, M):
    return (v[2], v[0], v[1])


def Tm(v, M):
    return (v[1], v[0], v[2])


def orbit(start, moves, M):
    S, fr = {start}, [start]
    while fr:
        new = []
        for v in fr:
            for f in moves:
                w = f(v, M)
                if w not in S:
                    S.add(w)
                    new.append(w)
        fr = new
    return sorted(S)


def perm_of(f, pts, M):
    idx = {v: i for i, v in enumerate(pts)}
    return [idx[f(v, M)] for v in pts]


def walk_perms(pts, moves_of_point):
    """the six permutations C^j L C^-j and C^j L^-1 C^-j, from point maps"""
    return [perm for perm in moves_of_point]


def w_matrix_rows(n, perms):
    """W as a list of rows of (index, count): (W f)(v) = sum over the six maps g of f(g v)"""
    rows = []
    for v in range(n):
        d = {}
        for pm in perms:
            d[pm[v]] = d.get(pm[v], 0) + 1
        rows.append(d)
    return rows


def six_maps(M):
    def conj(f, j):
        def g(v, M):
            for _ in range(j):
                v = Cinv(v, M)
            v = f(v, M)
            for _ in range(j):
                v = Cm(v, M)
            return v
        return g
    inv = Lm if CONTROL else Linv                # wrong on purpose in the control: L in place of L^-1
    return [conj(Lm, j) for j in range(3)] + [conj(inv, j) for j in range(3)]


def sectors(pts, maps, Cf, Tf, M):
    """integer matrices of W on ker(C - 1) (orbit indicators) and on ker(1 + C + C^2) cap ker(tau - 1)"""
    n = len(pts)
    idx = {v: i for i, v in enumerate(pts)}
    perms = [[idx[f(v, M)] for v in pts] for f in maps]
    Cp = [idx[Cf(v, M)] for v in pts]
    Tp = [idx[Tf(v, M)] for v in pts]
    W = w_matrix_rows(n, perms)
    # tau checks
    tau_ok = all(perms_commute(Tp, W, n)) and all(Tp[Cp[Tp[v]]] == inv_perm(Cp)[v] for v in range(n))
    # ker(C - 1): C-orbit indicators
    seen, corb = set(), []
    for v in range(n):
        if v in seen:
            continue
        o = [v, Cp[v], Cp[Cp[v]]]
        o = sorted(set(o))
        seen |= set(o)
        corb.append(o)
    pos = {}
    for i, o in enumerate(corb):
        for v in o:
            pos[v] = i
    m0 = len(corb)
    A0 = [[0] * m0 for _ in range(m0)]
    for i, o in enumerate(corb):
        f = {v: 1 for v in o}
        Wf = apply(W, f)
        for j, o2 in enumerate(corb):
            A0[j][i] = Wf.get(o2[0], 0)
    # the real omega-sector: <C, tau>-orbits, integer bases by orbit, coordinates by a fixed left inverse
    seen, basis, coords = set(), [], []
    for v in range(n):
        if v in seen:
            continue
        orb = {v}
        fr = [v]
        while fr:
            u = fr.pop()
            for w in (Cp[u], Tp[u]):
                if w not in orb:
                    orb.add(w)
                    fr.append(w)
        orb = sorted(orb)
        seen |= set(orb)
        k = len(orb)
        loc = {u: i for i, u in enumerate(orb)}
        cons = []
        for u in orb:
            row = [0] * k                                 # (f + f.C + f.C^2)(u) = 0
            for w in (u, Cp[u], Cp[Cp[u]]):
                row[loc[w]] += 1
            cons.append(row)
            row = [0] * k                                 # f(tau u) - f(u) = 0
            row[loc[Tp[u]]] += 1
            row[loc[u]] -= 1
            cons.append(row)
        ns = sp.Matrix(cons).nullspace()
        for vec in ns:
            vec = vec * sp.ilcm(*[sp.fraction(c)[1] for c in vec])
            basis.append({orb[i]: int(vec[i]) for i in range(k) if vec[i] != 0})
        coords.append((orb, ns))
    m1 = len(basis)
    # coordinates: solve per orbit with the orbit's basis vectors
    bpos, start = [], 0
    blocks = []
    for orb, ns in coords:
        d = len(ns)
        if d:
            B = sp.Matrix.hstack(*[sp.Matrix([basis[start + t].get(u, 0) for u in orb]) for t in range(d)])
            left = (B.T * B).inv() * B.T
            blocks.append((orb, start, d, left))
        start += d
    A1 = [[sp.Rational(0)] * m1 for _ in range(m1)]
    owner = {}
    for orb, st, d, left in blocks:
        for u in orb:
            owner[u] = (orb, st, d, left)
    for i, b in enumerate(basis):
        Wb = apply(W, b)
        touched = {}
        for u, val in Wb.items():
            if u in owner:
                touched.setdefault(id(owner[u][3]), owner[u])
        for key, (orb, st, d, left) in touched.items():
            vec = sp.Matrix([Wb.get(u, 0) for u in orb])
            c = left * vec
            for t in range(d):
                A1[st + t][i] = c[t]
    return A0, A1, tau_ok, m1


def inv_perm(p):
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return q


def perms_commute(Tp, W, n):
    for v in range(n):
        a = {Tp[u]: c for u, c in W[v].items()}
        b = W[Tp[v]]
        yield a == b


def apply(W, f):
    out = {}
    for v, row in enumerate(W):
        s = 0
        for u, c in row.items():
            if u in f:
                s += c * f[u]
        if s:
            out[v] = s
    return out


def charpoly_q(A):
    den = sp.ilcm(*([1] + [sp.fraction(x)[1] for r in A for x in r]))
    if den == 1:
        return flint.fmpz_mat([[int(x) for x in r] for r in A]).charpoly() if A else flint.fmpz_poly([1])
    M = flint.fmpq_mat([[flint.fmpq(int(sp.fraction(x)[0]), int(sp.fraction(x)[1])) for x in r] for r in A])
    return M.charpoly()


def as_zpoly(P):
    if isinstance(P, flint.fmpz_poly):
        return P
    cs = P.coeffs()
    den = 1
    for c in cs:
        q = int(c.q)
        den = den * q // gcd(den, q)
    return flint.fmpz_poly([int(c.p) * (den // int(c.q)) for c in cs])


def paired(A0, A1):
    p0 = as_zpoly(charpoly_q(A0))
    p1 = as_zpoly(charpoly_q(A1))
    p0_2x = flint.fmpz_poly([int(c) * 2 ** k for k, c in enumerate(p0.coeffs())])
    g = p0_2x.gcd(p1)
    return p1.degree(), g.degree(), g, p1


# ---------------------------------------------------------------- K2, K3
def k2_k3():
    s = (3, 3, 3)
    sz = {M: len(orbit(s, [Lm, Rm], M)) for M in (5, 7, 15, 45, 63, 189)}
    ok_sizes = sz[15] == sz[5] and sz[45] == 8 * sz[5] and sz[63] == 8 * sz[7] and sz[189] == 72 * sz[7]
    ab = {}
    for p in (5, 7):
        pts = orbit(s, [Lm, Rm], p)
        G = PermutationGroup([Permutation(perm_of(Lm, pts, p)), Permutation(perm_of(Rm, pts, p))])
        ab[p] = G.order() // G.derived_subgroup().order()
    k2 = ok_sizes and ab[5] == 2 and ab[7] == 2
    say("K2 orbit sizes %s; |Gamma_p / Gamma_p'| at 5, 7: %s, %s; as the card says: %s" % (sz, ab[5], ab[7], k2))
    out = {}
    for M in (63, 189):
        pts = orbit(s, [Lm, Rm], M)
        closed = all(Cm(v, M) in set(pts) and Tm(v, M) in set(pts) for v in pts)
        A0, A1, tau_ok, m1 = sectors(pts, six_maps(M), Cm, Tm, M)
        d1, pd, g, p1 = paired(A0, A1)
        out[M] = (len(pts), closed and tau_ok, d1, pd, g, p1)
        print("  O_%d: %d points, C and tau act and tau commutes: %s; deg p_1 %d, paired %d"
              % (M, len(pts), closed and tau_ok, d1, pd), flush=True)
    x = flint.fmpz_poly([0, 1])
    want63 = (x * x - 1) ** 2 * (x * x - 2 * x - 1) * (x * x + 2 * x - 1)
    g63 = out[63][4]
    g63 = g63 if g63.coeffs()[-1] > 0 else -g63
    k3 = out[63][1] and out[189][1] and out[63][3] == 8 and g63 == want63 and out[189][0] == 2016 and \
        out[189][2] == 671 and out[189][3] == 663
    say("K3 tau acts and commutes: %s, %s; O_63 paired %d with the card's factorization: %s; O_189: %d points, "
        "deg p_1 %d, paired %d; as the card says: %s" % (out[63][1], out[189][1], out[63][3], g63 == want63,
                                                         out[189][0], out[189][2], out[189][3], k3))
    RESULTS["unpaired189"] = out[189][5].__floordiv__(out[189][4]) if out[189][4].degree() >= 0 else None
    return k2 and k3


# ---------------------------------------------------------------- the scaled tower
def Ls(v, M):
    return (v[0], v[2], (3 * v[0] * v[2] - v[1]) % M)


def Rs(v, M):
    return (v[2], v[1], (3 * v[1] * v[2] - v[0]) % M)


def tower_group(k):
    M = 3 ** (k - 1)
    pts = orbit((1 % M, 1 % M, 1 % M), [Ls, Rs], M)
    G = PermutationGroup([Permutation(perm_of(Ls, pts, M)), Permutation(perm_of(Rs, pts, M))])
    return pts, G, M


def k4_k5():
    orders = {}
    for k in (2, 3, 4, 5):
        pts, G, M = tower_group(k)
        orders[k] = (len(pts), G.order())
        print("  G_%d: %d points, order %d" % (k, len(pts), G.order()), flush=True)
    d = []
    for k in (3, 4, 5):
        q = orders[k][1] // orders[k - 1][1]
        e = 0
        while q % 3 == 0:
            q //= 3
            e += 1
        d.append(e if q == 1 else None)
    k5 = orders[2][1] == 24 and d == [2, 2, 3]
    say("K5 |G_2| = %d; d_3, d_4, d_5 = %s; as the card says: %s" % (orders[2][1], d, k5))
    # Q_6
    pts, G3, M = tower_group(3)
    idx = {v: i for i, v in enumerate(pts)}
    n = len(pts)
    els = list(G3.generate())
    red = [(v[0] % 3, v[1] % 3, v[2] % 3) for v in pts]
    K3 = [g for g in els if all(red[g.array_form[i]] == red[i] for i in range(n))]
    signs = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
    if CONTROL:                                  # wrong on purpose: one sign change replaced by a single sign
        signs = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (1, 1, -1)]
    V4 = []
    for sg in signs:
        img = [tuple((sg[t] * v[t]) % M for t in range(3)) for v in pts]
        if all(w in idx for w in img):
            V4.append(Permutation([idx[w] for w in img]))
    D = set(tuple(g.array_form) for g in G3.derived_subgroup().generate())
    VK = set(tuple((a * b).array_form) for a in V4 for b in K3)
    N3 = [Permutation(list(t)) for t in VK & D]
    seen, q6 = set(), []
    for i in range(n):
        if i in seen:
            continue
        o = {g.array_form[i] for g in N3}
        seen |= o
        q6.append(sorted(o))
    cls = {i: c for c, o in enumerate(q6) for i in o}
    Cp = perm_of(Cm, pts, M)
    fixC = sum(1 for c, o in enumerate(q6) if cls[Cp[o[0]]] == c)
    # the moves on Q_6 (scaled), checked to be well defined
    def on_q6(f):
        img = {}
        for c, o in enumerate(q6):
            ims = {cls[idx[f(pts[i], M)]] for i in o}
            if len(ims) != 1:
                return None
            img[c] = ims.pop()
        return img
    q6maps = {nm: on_q6(f) for nm, f in (("L", Ls), ("Linv", lambda v, M: (v[0], (3 * v[0] * v[1] - v[2]) % M, v[1])),
                                         ("C", Cm), ("Cinv", Cinv), ("T", Tm))}
    well = all(v is not None for v in q6maps.values())
    unp = {}
    if well:
        for p in (5, 7):
            ptsp = orbit((3 % p, 3 % p, 3 % p), [Lm, Rm], p)
            prod = [(a, b) for a in range(len(q6)) for b in ptsp]

            def mk(nm, fp):
                def g(v, MM):
                    return (q6maps[nm][v[0]], fp(v[1], p))
                return g
            Lq, Liq, Cq, Ciq, Tq = mk("L", Lm), mk("Linv", Linv), mk("C", Cm), mk("Cinv", Cinv), mk("T", Tm)

            def conj(f, j):
                def g(v, MM):
                    for _ in range(j):
                        v = Ciq(v, MM)
                    v = f(v, MM)
                    for _ in range(j):
                        v = Cq(v, MM)
                    return v
                return g
            maps = [conj(Lq, j) for j in range(3)] + [conj(Liq, j) for j in range(3)]
            A0, A1, tau_ok, m1 = sectors(prod, maps, Cq, Tq, p)
            d1, pd, g, p1 = paired(A0, A1)
            unp[p] = (d1 - pd, tau_ok, p1 // g)
    same = 7 in unp and RESULTS.get("unpaired189") is not None and \
        (unp[7][2] == RESULTS["unpaired189"] or unp[7][2] == -RESULTS["unpaired189"])
    k4 = G3.order() == 216 and n == 72 and len(N3) == 12 and len(q6) == 6 and fixC == 3 and well and \
        5 in unp and 7 in unp and unp[5][0] == 10 and unp[7][0] == 8 and unp[5][1] and unp[7][1] and same
    say("K4 |G_3| = %d on %d points; |N_3| = %d; Q_6 has %d points, %d fixed by C, moves well defined: %s; unpaired on "
        "Q_6 x O_5, Q_6 x O_7: %s, %s; the same unpaired factor as O_189: %s; as the card says: %s"
        % (G3.order(), n, len(N3), len(q6), fixC, well, unp.get(5, (None,))[0], unp.get(7, (None,))[0], same, k4))
    return k4 and k5


# ---------------------------------------------------------------- K6
def k6():
    pts, G4, M = tower_group(4)
    n = len(pts)
    els = list(G4.generate())
    red = [(v[0] % 3, v[1] % 3, v[2] % 3) for v in pts]
    K4 = [g for g in els if all(red[g.array_form[i]] == red[i] for i in range(n))]
    key = lambda g: tuple(g.array_form)
    Kset = {key(g): g for g in K4}
    abelian = all(a * b == b * a for a in K4 for b in K4)
    exp9 = all((g ** 9).is_Identity for g in K4) and any(not (g ** 3).is_Identity for g in K4)
    # coordinates: pick k1 of order 9 and k2 with <k1, k2> = K4
    k1 = next(g for g in K4 if not (g ** 3).is_Identity)
    pw1 = [k1 ** a for a in range(9)]
    k2 = next(g for g in K4 if not (g ** 3).is_Identity and
              len({key(pw1[a] * g ** b) for a in range(9) for b in range(9)}) == 81)
    coord = {key(pw1[a] * k2 ** b): (a, b) for a in range(9) for b in range(9)}
    is_z9sq = len(K4) == 81 and abelian and exp9 and len(coord) == 81
    # the conjugation action of G4 on K4 as 2 x 2 matrices mod 9; the dual action chi -> chi o (conjugation by g^-1)
    mats = set()
    for g in els:
        gi = g ** -1
        a1 = coord[key(gi * k1 * g)]
        a2 = coord[key(gi * k2 * g)]
        mats.add((a1, a2))                       # images of k1, k2 under k -> g^-1 k g
    chars = [(u, v) for u in range(9) for v in range(9)]

    def act(mat, ch):                            # (g . chi)(k) = chi(g^-1 k g): chi o phi with phi as above
        (a, b), (c, d) = mat
        return ((ch[0] * a + ch[1] * b) % 9, (ch[0] * c + ch[1] * d) % 9)
    seen, orbs = set(), []
    for ch in chars:
        if ch in seen:
            continue
        o = {act(m, ch) for m in mats}
        seen |= o
        orbs.append(o)
    order9 = lambda ch: (ch[0] % 3 or ch[1] % 3) != 0
    inv9 = [o for o in orbs if len(o) == 6 and all(order9(c) for c in o) and {((-u) % 9, (-v) % 9) for u, v in o} == o]
    # p12 as a resultant
    t, X = sp.symbols("t X")
    res = sp.Poly(sp.resultant(t ** 3 - 3 * t + 1, X ** 4 - (1 - 2 * t) * X ** 2 + 4, t), X)
    target = sp.Poly(X ** 12 - 3 * X ** 10 + 3 * X ** 8 - 21 * X ** 6 + 12 * X ** 4 - 48 * X ** 2 + 64, X)
    p12 = res == target or res == -target
    # nullities on O_81 (unscaled points are 3 times the scaled ones; the moves agree)
    Lp, Rp = perm_of(Ls, pts, M), perm_of(Rs, pts, M)
    Wp = np.zeros((n, n))
    for v in range(n):
        Wp[Lp[v], v] += 1
        Wp[Rp[v], v] += 1
    if CONTROL:                                  # wrong on purpose: one edge of W_+ moved
        Wp[0, 0] += 1
    W2 = Wp @ Wp
    W4 = W2 @ W2
    null = {}
    for r in (1, 2, 4):
        c = 2 * np.cos(2 * np.pi * r / 9)
        Q = W4 - (1 - 2 * c) * W2 + 4 * np.eye(n)
        sv = np.linalg.svd(Q, compute_uv=False)
        null[r] = int(np.sum(sv < 1e-8 * sv.max()))
    Wz = flint.fmpz_mat([[int(round(Wp[i, j])) for j in range(n)] for i in range(n)])
    cs = [64, 0, -48, 0, 12, 0, -21, 0, 3, 0, -3, 0, 1]
    P = flint.fmpz_mat(n, n)
    Pw = flint.fmpz_mat([[1 if i == j else 0 for j in range(n)] for i in range(n)])
    for k, c in enumerate(cs):
        if c:
            P = P + Pw * c
        Pw = Pw * Wz
    null12 = n - P.rank()
    ok = len(pts) == 648 and G4.order() == 1944 and is_z9sq and len(orbs) == 19 and len(inv9) == 3 and p12 and \
        [null[r] for r in (1, 2, 4)] == [8, 8, 8] and null12 == 24
    say("K6 648 points: %s; |G_4| = %d; K_4 = (Z/9)^2: %s; dual orbits %d, inversion-closed order-9 size-6 orbits %d; "
        "degree-12 product as a resultant: %s; dim ker Q_r for r = 1, 2, 4: %s; exact nullity of the product: %d; "
        "as the card says: %s" % (len(pts) == 648, G4.order(), is_z9sq, len(orbs), len(inv9), p12,
                           [null[r] for r in (1, 2, 4)], null12, ok))
    return ok


def main():
    r = {}
    r["K1"] = k1()
    r["K23"] = k2_k3()
    r["K45"] = k4_k5()
    r["K6"] = k6()
    verdict = all(r.values())
    if CONTROL:     # each planted error must be caught by its own check
        caught = not any(r.values())
        print("CONTROL: the checks %s the errors made on purpose (K1, K2-K3, K4-K5 and K6 each fail: %s)"
              % ("caught" if caught else "MISSED", caught))
        return 1 if caught else 0
    say("VERDICT: the card holds where this seat checks it (K1-K6): %s; failing: %s"
        % (verdict, [k for k, v in r.items() if not v]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
