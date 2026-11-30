#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0126 (fam3-v1-high-03; it refiles Q0124): a second computation in other
code, by other means. It imports nothing of the producer's and reads no file of theirs: the 14 manifolds' groups and
cusp shapes come from this seat's own SnapPy 3.3.2 import (q0126_extract.py), not from the card's pinned input file.

    python3 relays/chat1_2026-11-30_peer_q0126/q0126_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-11-30_peer_q0126/q0126_check.py --control    # every plant at once; exits 1 if all caught
    python3 relays/chat1_2026-11-30_peer_q0126/q0126_check.py --plant W3   # one plant alone (W1-W7); exits 1 if caught
    python3 relays/chat1_2026-11-30_peer_q0126/q0126_check.py --only W7    # a subset, unplanted, no verdict line

RUNS. Run 1 (0bc914dc6) was stopped by the session's time limit inside W6's level 5, after printing W1 to W5. Run 2
(24bc86e52, W6's level 5 evaluated on two points, for speed only) printed W1 to W6 and stopped in W7 on reading
SnapPy's number '... e-65' (a space before the exponent). Run 3 (bca03f46c) fixed that reading, skipped W6's later
levels once a level fails (the verdict cannot change) and added --only; it was stopped by this seat, because the
whole would pass main's rerun limit of 1800 s. Run 4 (this version) tests surjectivity at level 5 once per orbit of
K_5's conjugation on the valid lifts. Run 5 (this version) reads SnapPy's groups and cusp shapes from
q0126_snappy.json, written by this seat's q0126_extract.py (committed before it ran), because main's rerun allows
no snappy import; the file's SHA-256 is checked. The condition below is unchanged throughout.

WHAT THIS SEAT KNEW BEFORE. It read the card through the mask, so the card's visible numbers below were known before
the run, as a peer's are. Its notes on Q0111 and Q0116 (same producer) checked |G_k|, the double cover's orders
432, 3888, 104976, K_p's word R^27 L^2 R^3 L^2 R^4 (order 3, fixing (3, 3, 3) at mod 243), the theta series, the Gram
matrices and J at tau = 1/5 + 3i/2 with kappa = 1/3, in this seat's code; J there was even in kappa and zero at
Re tau = 0. On 2026-11-30, before this script, it ran SnapPy on s447, s560, m004 and m015 for tetrahedra, H_1 and
identify() only (s447: 6 tetrahedra, H_1 = Z, no knot-table name), and it read agy-002's roadmap through the mask, which
calls s447 the unique survivor. It has never counted surjections onto 2O, 2T or the towers, never built
2O x 2T or hat_G_k, and never computed a cusp shape or J at any manifold's cusp. This seat is not blind to the mass
ratios (W-L1); nothing here touches them.

THE DEFINITIONS USED: the card's, as this seat's masked copy shows them. Products act right to left
((g2 g1)(v) = g2(g1(v))); a word is evaluated left to right as a product. On triples mod N = 3^k:
C(x, y, z) = (y, z, x), S(x, y, z) = (y, x, xy - z); O_k = the orbit of v0 = (3, 3, 3); G_k = <S, C> as permutations
of O_k; u0 = (3, 3, 6).
L = S C^-1, R = S C. 2O = <Q_S, Q_C> in the unit quaternions over Q(sqrt 2), Q_S = (i + j)/sqrt 2,
Q_C = (1 + i + j + k)/2. 2T = <T_S, T_C> in SL(2, F_3), T_S = [[0, 2], [1, 0]], T_C = [[0, 2], [1, 1]]. SL(2, Z) maps
by S -> (S, Q_S, T_S), C -> (C, Q_C, T_C) (S^2 = C^3 holds in each factor); tilde_G_k = its image in G_k x 2O, hat_G_k
its image in G_k x 2O x 2T, hat_H_k = the stabiliser of v0 in hat_G_k. z_2T = (1, 1, -I), z_2O = (1, -1, I).
K_p = R^27 L^2 R^3 L^2 R^4. For C3: pi_1 from SnapPy's Manifold(name).fundamental_group() (its default presentation;
counts of homomorphisms do not depend on it); a surjection onto a finite group is a tuple of images satisfying every
relator and generating the group; classes are orbits under simultaneous conjugation. A lift of a surjection to
tilde_G_(k+1) is a choice of preimages of the generators' images; it is valid if every relator holds, and surjective if
it generates tilde_G_(k+1). K_5 = ker(tilde_G_5 -> tilde_G_4). For C4: tau_FD(M) = SnapPy's high-precision cusp shape
(ManifoldHP, cusp 0) moved into the standard fundamental domain (|Re tau| <= 1/2, |tau| >= 1) by SL(2, Z); Q(x, y) =
x^2 + xy + 4y^2 (L_15, g* = (8, -1)/15) and 2x^2 + xy + 2y^2 (L'_15, g* = (4, -1)/15); Theta_r(tau) = sum over
(x, y) in Z^2 + r g* of exp(2 pi i tau Q(x, y)); M[a3, a5] = Theta_((10 a3 + 6 a5) mod 15)(tau); H = M M^H;
D_ch = (i/sqrt 3)(T_3 - T_3^-1), T_3 e_a = e_(a+1); K bridge: H_u = K H(L_15) K, K = I + kappa D_ch; U bridge:
H_u = U H(L_15) U^H, U = exp(i kappa D_ch); H_d = H(L'_15); J = -Im det([H_u, H_d]) / (2 Delta_u Delta_d), Delta_f the
product over i < j of (e_j - e_i), eigenvalues ascending. The constant 2 is this seat's reading (the standard
det[H_u, H_d] = 2 i J Delta_u Delta_d), as in its Q0111 note; the card's constant is masked here. kappa_bos = +1/3,
kappa_spin = -3/19. Precision: 60 digits.

THE CONDITION, written before any of this was run. The card holds where this seat checks it if and only if W1 to W7
all hold:
  W1. Q_S^2 = Q_C^3 = (Q_S Q_C)^4 = -1 and T_S^2 = T_C^3 = (T_S T_C)^3 = -I; |2O| = 48, |2T| = 24; the image of SL(2, Z)
      in 2O x 2T has order 1152 = 48 x 24; R has order 8 in 2O and 6 in 2T; R^12 -> (-1, +I).
  W2. For k = 3, 4, 5: |O_k| = 72, 648, 5832; |G_k| = 216, 1944, 52488 (by Schreier-Sims), and the map g -> (g v0, g u0)
      is injective on G_k (it takes |G_k| values); |tilde_G_k| = 432, 3888, 104976; |hat_G_k| = 3456, 31104, 839808;
      ker(hat_G_k -> tilde_G_k) has order 8, acts trivially on O_k (so lies in hat_H_k), and its 2T parts form Q_8
      (a subgroup: the identity, one element of order 2, six of order 4); |hat_H_k| = 48, 48, 144.
  W3. At k = 3, built as explicit elements: |hat_H_3| = 48; |[hat_H_3, hat_H_3]| = 8; |hat_H_3^ab| = 6;
      |Z(hat_H_3)| = 4; 14 conjugacy classes; z_2T and z_2O lie in hat_H_3, z_2T in [hat_H_3, hat_H_3], z_2O not; and
      hat_H_3 ~= 2T x Z_2, shown by: the 2T part maps hat_H_3 onto 2T with kernel {1, z_2O}, z_2O is central, and
      z_2O is not in the commutator subgroup (so a character of order 2 splits it off).
  W4. At k = 5: K_p -> +1 in 2O; K_p -> [[1, 1], [1, 2]] in 2T, of order 4; K_p has order 3 in G_5, so in tilde_G_5,
      and order 12 in hat_G_5; K_p acts trivially mod 81 (it lies in ker(G_5 -> G_4)); K_p^4 = K_p in G_5 and
      K_p^4 -> (+1, +I); the normal closure N of K_p^4 in G_5 has order 27, acts trivially mod 81, and every n in N
      gives an element (n, +1, +I) of hat_G_5; and exactly 27 elements of hat_G_5 map to the identity of hat_G_4, so
      N x {(+1, +I)} = ker(hat_G_5 -> hat_G_4), inside ker(hat_G_5 -> 2O x 2T).
  W5. For the 14 named manifolds (m004, m247, m266, s070, s099, s136, s447, s560, s820, s850; m207, s556, s754, s882):
      the number of surjections of pi_1 onto 2O is 0 for the twelve other than s447 and s560; it is 144 for s447, in
      6 classes, and 48 for s560, in 2 classes.
  W6. For s447 and s560: for every surjection onto 2O, of its 81 lifts to tilde_G_3, 27 are valid and 18 surjective
      (2592 and 864 surjections onto tilde_G_3 in all); for every surjection onto tilde_G_3, of its 81 lifts to
      tilde_G_4, 27 are valid and all 27 surjective; for every surjection onto tilde_G_4 over these, of its 729 lifts
      to tilde_G_5, 243 are valid, and every valid one is surjective (|H cap K_5| = 27). Validity and surjectivity of
      lifts are invariant under conjugation (conjugate by a lift of the conjugator), so the levels 4 and 5 are run on
      every lift of one surjection per class of surjections onto tilde_G_3, which covers every class.
  W7. With tau_FD from SnapPy for the seven H_1 = Z manifolds (m004, m266, s136, s447, s560, s850, s754), for both
      bridges and both kappas: |J| < 1e-40 for m004; |J| > 1e-12 for the six others; J(-conj tau_FD) = -J(tau_FD)
      within 1e-40; J unchanged within 1e-40 when H_u and H_d are conjugated by the same unitary, for three fixed
      unitaries; and for s447, J_K(1/3) = +0.0017356974, J_U(1/3) = +0.00059275432, J_K(-3/19) = +0.0010645614,
      J_U(-3/19) = +0.00014306622, each within one unit of its last printed digit.
  A failure is a fault in the card as this seat reads it, or in this seat's reading; the note says which. If s447's
  four values all fail by one common factor, that is reported as the masked constant; if they all fail by sign alone,
  as a reading of tau_FD's orientation; neither as a fault. In W6, if a count differs on some surjections while every
  class still lifts surjectively at each level, that is reported as this seat's reading of the counts as holding for
  every surjection, not as a fault.
Information lines, outside the verdict: the surjection counts onto 2T for all 14; H_1 and tetrahedra; the classes'
sizes; the level-5 lift counts' spread; tau_FD for the seven; every J; whether [hat_H_3, hat_H_3] is the kernel's Q_8.

PRIOR, by hand, before the run: W1 to W4 hold (the orders fit 432 x 8 = 3456 and 104976 / 3888 = 27; K_p as in this
seat's Q0111 note); W5 and W6 unknown; W7 unknown (the reading of tau_FD's orientation, and of the constant, could
differ).

NOT CHECKED HERE: C2's character no-go (the six 1D characters, the GF(1009) and GF(1033) Hom dimensions), the rank-2
quaternionic unlock [1, 0, 0] / [0, 1, 0] and the bundles B_{j,m}^{(s)} with (B)^N = 0; C3's surjection onto hat_G_k
(the Z_3 lock and the 2T classes, masked here) and its own Schreier proof; whole-census completeness (the card does
not assert it); the 2T counts' values (masked here; printed as information only); the Haar measure itself (three
fixed unitaries only); the card's 45- and 55-digit claims beyond 60-digit agreement; its controls PF1-PF5.
"""
import itertools
import math
import random
import sys
import time
from fractions import Fraction

import warnings

import mpmath as mp
import numpy as np

warnings.filterwarnings("ignore")

PLANTS = {"W1", "W2", "W3", "W4", "W5", "W6", "W7"}
if "--control" in sys.argv:
    PLANT, ONLY = set(PLANTS), None
elif "--plant" in sys.argv:
    ONLY = sys.argv[sys.argv.index("--plant") + 1]
    assert ONLY in PLANTS
    PLANT = {ONLY}
else:
    PLANT, ONLY = set(), None
T0 = time.time()


def say(text):
    print("DECISIVE: " + text, flush=True)


def info(text):
    print("  %s [%.0f s]" % (text, time.time() - T0), flush=True)


# ---------------------------------------------------------------- finite groups by closure
def closure(gens, mul, one):
    el, ix, i = [one], {one: 0}, 0
    while i < len(el):
        for g in gens:
            h = mul(g, el[i])
            if h not in ix:
                ix[h] = len(el)
                el.append(h)
        i += 1
    return el, ix


class Fin:
    def __init__(self, gens, mul, one):
        self.el, self.ix = closure(gens, mul, one)
        self.mt = [[self.ix[mul(a, b)] for b in self.el] for a in self.el]
        self.e = self.ix[one]
        n = len(self.el)
        self.inv = [self.mt[i].index(self.e) for i in range(n)]

    def m(self, a, b):
        return self.mt[a][b]

    def pw(self, a, n):
        x = self.e
        for _ in range(n):
            x = self.mt[x][a]
        return x

    def order(self, a):
        k, x = 1, a
        while x != self.e:
            x = self.mt[x][a]
            k += 1
        return k

    def gen_size(self, tup):
        seen, st = {self.e}, [self.e]
        while st:
            x = st.pop()
            for g in tup:
                y = self.mt[g][x]
                if y not in seen:
                    seen.add(y)
                    st.append(y)
        return len(seen)


# 2O: quaternions over Q(sqrt 2); a number x + y sqrt 2 is (x, y)
F0, F1, HF = Fraction(0), Fraction(1), Fraction(1, 2)


def nmul(u, v):
    return (u[0] * v[0] + 2 * u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def nsum(*us):
    return (sum(u[0] for u in us), sum(u[1] for u in us))


def nneg(u):
    return (-u[0], -u[1])


def qmul(p, q):
    a1, b1, c1, d1 = p
    a2, b2, c2, d2 = q
    return (nsum(nmul(a1, a2), nneg(nmul(b1, b2)), nneg(nmul(c1, c2)), nneg(nmul(d1, d2))),
            nsum(nmul(a1, b2), nmul(b1, a2), nmul(c1, d2), nneg(nmul(d1, c2))),
            nsum(nmul(a1, c2), nneg(nmul(b1, d2)), nmul(c1, a2), nmul(d1, b2)),
            nsum(nmul(a1, d2), nmul(b1, c2), nneg(nmul(c1, b2)), nmul(d1, a2)))


ZN = (F0, F0)
ONE_Q = ((F1, F0), ZN, ZN, ZN)
MINUS_Q = ((-F1, F0), ZN, ZN, ZN)
QS = (ZN, (F0, HF), (F0, HF), ZN)
QC = ((HF, F0), (HF, F0), (HF, F0), (HF, F0))


def tmul(A, B):
    a, b, c, d = A
    e, f, g, h = B
    return ((a * e + b * g) % 3, (a * f + b * h) % 3, (c * e + d * g) % 3, (c * f + d * h) % 3)


ONE_T, MINUS_T = (1, 0, 0, 1), (2, 0, 0, 2)
TS, TC = (0, 2, 1, 0), (0, 2, 1, 1)

O2 = Fin([QS, QC], qmul, ONE_Q)
T2 = Fin([TS, TC], tmul, ONE_T)
qS, qC, qM = O2.ix[QS], O2.ix[QC], O2.ix[MINUS_Q]
tS, tC, tM = T2.ix[TS], T2.ix[TC], T2.ix[MINUS_T]


# ---------------------------------------------------------------- W1
def w1():
    defs = (O2.pw(qS, 2) == qM and O2.pw(qC, 3) == qM and O2.pw(O2.m(qS, qC), 4) == qM
            and T2.pw(tS, 2) == tM and T2.pw(tC, 3) == tM and T2.pw(T2.m(tS, tC), 3) == tM)

    def key(s):
        if "W1" in PLANT:                                 # wrong on purpose (W1): the two centres identified
            return min(s, (O2.m(qM, s[0]), T2.m(tM, s[1])))
        return s
    start = (O2.e, T2.e)
    seen, queue = {key(start)}, [start]
    for s in queue:
        for gq, gt in ((qS, tS), (qC, tC)):
            n = (O2.m(gq, s[0]), T2.m(gt, s[1]))
            if key(n) not in seen:
                seen.add(key(n))
                queue.append(n)
    rq, rt = O2.m(qS, qC), T2.m(tS, tC)
    oq, ot = O2.order(rq), T2.order(rt)
    r12 = O2.pw(rq, 12) == qM and T2.pw(rt, 12) == T2.e
    ok = defs and len(O2.el) == 48 and len(T2.el) == 24 and len(seen) == 1152 and oq == 8 and ot == 6 and r12
    say("W1 relations %s; |2O| = %d, |2T| = %d; |Im(SL(2,Z) -> 2O x 2T)| = %d; ord R = %d (2O), %d (2T); "
        "R^12 -> (-1, +I) %s: %s" % (defs, len(O2.el), len(T2.el), len(seen), oq, ot, r12, ok))
    return ok


# ---------------------------------------------------------------- orbits
ORB = {}


def orbit(k):
    if k in ORB:
        return ORB[k]
    N = 3 ** k
    pts, ix, i = [(3, 3, 3)], {(3, 3, 3): 0}, 0
    while i < len(pts):
        x, y, z = pts[i]
        for w in ((y, z, x), (z, x, y), (y, x, (x * y - z) % N)):
            if w not in ix:
                ix[w] = len(pts)
                pts.append(w)
        i += 1
    S = np.array([ix[(y, x, (x * y - z) % N)] for (x, y, z) in pts], dtype=np.int32)
    C = np.array([ix[(y, z, x)] for (x, y, z) in pts], dtype=np.int32)
    ORB[k] = (N, pts, ix, S, C)
    return ORB[k]


def perm_order(S, C):
    from sympy.combinatorics import Permutation, PermutationGroup
    return int(PermutationGroup([Permutation(S.tolist()), Permutation(C.tolist())]).order())


# ---------------------------------------------------------------- W2 (and the level-5 states for W4)
def hat_states(k, drop_2t=False):
    N, pts, ix, S, C = orbit(k)
    n = len(pts)
    v0, u0 = ix[(3, 3, 3)], ix[(3, 3, 6)]
    gts, gtc = (T2.e, T2.e) if drop_2t else (tS, tC)
    Sl, Cl = S.tolist(), C.tolist()
    mo, mt = O2.mt, T2.mt

    def enc(a, b, q, t):
        return ((a * n + b) * 48 + q) * 24 + t
    start = (v0, u0, O2.e, T2.e)
    seen, queue = {enc(*start)}, [start]
    for (a, b, q, t) in queue:
        for P, gq, gt in ((Sl, qS, gts), (Cl, qC, gtc)):
            s = (P[a], P[b], mo[gq][q], mt[gt][t])
            e = enc(*s)
            if e not in seen:
                seen.add(e)
                queue.append(s)
    return queue, seen, enc, v0, u0


W5DATA = {}


def w2():
    want = {3: (72, 216, 432, 3456, 48), 4: (648, 1944, 3888, 31104, 48), 5: (5832, 52488, 104976, 839808, 144)}
    ok = True
    rows = []
    for k in (3, 4, 5):
        N, pts, ix, S, C = orbit(k)
        g_ss = perm_order(S, C)
        queue, seen, enc, v0, u0 = hat_states(k, drop_2t=("W2" in PLANT))
        hat = len(queue)
        tilde = len({(a, b, q) for (a, b, q, t) in queue})
        gpair = len({(a, b) for (a, b, q, t) in queue})
        hstab = sum(1 for s in queue if s[0] == v0)
        kt = [t for (a, b, q, t) in queue if a == v0 and b == u0 and q == O2.e]
        kset = set(kt)
        closed = all(T2.m(x, y) in kset for x in kset for y in kset)
        ords = sorted(T2.order(x) for x in kset)
        q8 = len(kt) == 8 and len(kset) == 8 and closed and ords == [1, 2, 4, 4, 4, 4, 4, 4]
        got = (len(pts), g_ss, tilde, hat, hstab)
        okk = got == want[k] and gpair == g_ss and q8          # injective, so the kernel acts trivially on O_k
        rows.append("k = %d: |O| %d, |G| %d (pairs %d), |tilde| %d, |hat| %d, |hat_H| %d, kernel Q_8 %s"
                    % (k, len(pts), g_ss, gpair, tilde, hat, hstab, q8))
        ok = ok and okk
        if k == 5:
            # what W4 needs: membership, and the count of elements over the identity of hat_G_4
            red = [tuple(c % 81 for c in p) for p in pts]
            r0, r1 = (3, 3, 3), (3, 3, 6)
            W5DATA["kernel_count"] = sum(1 for (a, b, q, t) in queue
                                         if red[a] == r0 and red[b] == r1 and q == O2.e and t == T2.e)
            W5DATA["seen"], W5DATA["enc"] = seen, enc
        del queue
    say("W2 %s: %s" % ("; ".join(rows), ok))
    return ok


# ---------------------------------------------------------------- W3
def w3():
    N, pts, ix, S, C = orbit(3)
    n = len(pts)
    v0 = ix[(3, 3, 3)]
    idp = tuple(range(n))

    def mul(g, h):
        return (tuple(g[0][i] for i in h[0]), O2.m(g[1], h[1]), T2.m(g[2], h[2]))

    def inv(g):
        p = [0] * n
        for i, j in enumerate(g[0]):
            p[j] = i
        return (tuple(p), O2.inv[g[1]], T2.inv[g[2]])
    gS = (tuple(S.tolist()), qS, tS)
    gC = (tuple(C.tolist()), qC, tC)
    one = (idp, O2.e, T2.e)
    el, eix = closure([gS, gC], mul, one)
    H = [g for g in el if g[0][v0] == v0]
    Hs = set(H)
    comms = {mul(mul(a, b), mul(inv(a), inv(b))) for a in H for b in H}
    D, _ = closure(list(comms), mul, one)
    Ds = set(D)
    Zc = [z for z in H if all(mul(z, g) == mul(g, z) for g in H)]
    cls, seen = 0, set()
    for g in H:
        if g in seen:
            continue
        cls += 1
        for h in H:
            seen.add(mul(mul(h, g), inv(h)))
    z2T, z2O = (idp, O2.e, tM), (idp, qM, T2.e)
    tT, tO = (z2O, z2T) if "W3" in PLANT else (z2T, z2O)  # wrong on purpose (W3): the two swapped
    mem = tT in Hs and tO in Hs and tT in Ds and tO not in Ds
    proj = {g[2] for g in H}
    kern = {g for g in H if g[2] == T2.e}
    struct = len(proj) == 24 and kern == {one, z2O} and z2O in set(Zc) and z2O not in Ds
    kq = {(idp, O2.e, t) for t in range(24) if (idp, O2.e, t) in set(el)}
    info("(information) [hat_H_3, hat_H_3] equals the kernel {(1, 1, t)}: %s" % (Ds == kq))
    ok = (len(el) == 3456 and len(H) == 48 and len(D) == 8 and len(H) // len(D) == 6 and len(Zc) == 4
          and cls == 14 and mem and struct)
    say("W3 |hat_G_3| = %d, |hat_H_3| = %d, |[H, H]| = %d, |H^ab| = %d, |Z| = %d, classes %d; z_2T in [H, H] and z_2O "
        "not %s; onto 2T with kernel {1, z_2O}, z_2O central %s: %s"
        % (len(el), len(H), len(D), len(H) // len(D), len(Zc), cls, mem, struct, ok))
    return ok


# ---------------------------------------------------------------- W4
def comp(*Ps):
    r = Ps[-1]
    for P in reversed(Ps[:-1]):
        r = P[r]
    return r


def ppow(P, e):
    r = np.arange(len(P), dtype=np.int32)
    for _ in range(e):
        r = P[r]
    return r


def kp_word(first=27):
    N, pts, ix, S, C = orbit(5)
    Ci = np.argsort(C).astype(np.int32)
    L, R = S[Ci], S[C]
    K = comp(ppow(R, first), ppow(L, 2), ppow(R, 3), ppow(L, 2), ppow(R, 4))
    qL, qR = O2.m(qS, O2.inv[qC]), O2.m(qS, qC)
    tL, tR = T2.m(tS, T2.inv[tC]), T2.m(tS, tC)
    q = O2.m(O2.m(O2.m(O2.m(O2.pw(qR, first), O2.pw(qL, 2)), O2.pw(qR, 3)), O2.pw(qL, 2)), O2.pw(qR, 4))
    t = T2.m(T2.m(T2.m(T2.m(T2.pw(tR, first), T2.pw(tL, 2)), T2.pw(tR, 3)), T2.pw(tL, 2)), T2.pw(tR, 4))
    return K, q, t


def normal_closure5(K):
    N, pts, ix, S, C = orbit(5)
    Ci = np.argsort(C).astype(np.int32)
    conj, keys = [K], {K.tobytes()}
    for x in conj:
        for y in (S[x[S]], C[x[Ci]]):
            if y.tobytes() not in keys:
                keys.add(y.tobytes())
                conj.append(y)
    idn = np.arange(len(pts), dtype=np.int32)
    el, ek = [idn], {idn.tobytes()}
    for x in el:
        for g in conj:
            y = g[x]
            if y.tobytes() not in ek:
                ek.add(y.tobytes())
                el.append(y)
        if len(el) > 10000:
            break
    return el


def w4(have_states=True):
    N, pts, ix, S, C = orbit(5)
    idn = np.arange(len(pts), dtype=np.int32)
    K, q, t = kp_word(26 if "W4" in PLANT else 27)       # wrong on purpose (W4): R^26 for R^27
    q_ok = q == O2.e
    t_ok = t == T2.ix[(1, 1, 1, 2)] and T2.order(t) == 4
    K3 = K[K[K]]
    o3 = (not np.array_equal(K, idn)) and np.array_equal(K3, idn)
    red = np.array([[c % 81 for c in p] for p in pts])
    triv81 = bool(np.all(red[K] == red))
    hord = 1
    while not (np.array_equal(ppow(K, hord), idn) and O2.pw(q, hord) == O2.e and T2.pw(t, hord) == T2.e):
        hord += 1
        if hord > 100:
            break
    K4 = ppow(K, 4)
    k4 = np.array_equal(K4, K) and O2.pw(q, 4) == O2.e and T2.pw(t, 4) == T2.e
    Nel = normal_closure5(K4)
    n_triv = all(bool(np.all(red[x] == red)) for x in Nel)
    v0, u0 = ix[(3, 3, 3)], ix[(3, 3, 6)]
    if have_states:
        seen, enc = W5DATA["seen"], W5DATA["enc"]
        inhat = all(enc(int(x[v0]), int(x[u0]), O2.e, T2.e) in seen for x in Nel)
        kc = W5DATA["kernel_count"]
    else:
        inhat, kc = None, None
    ok = (q_ok and t_ok and o3 and triv81 and hord == 12 and k4 and len(Nel) == 27 and n_triv
          and inhat is True and kc == 27)
    say("W4 K_p -> +1 in 2O %s; -> [[1, 1], [1, 2]] of order 4 in 2T %s; order 3 in G_5 %s; trivial mod 81 %s; "
        "order %d in hat_G_5; K_p^4 = K_p, -> (+1, +I) %s; |N| = %d, trivial mod 81 %s, in hat_G_5 %s; "
        "|ker(hat_G_5 -> hat_G_4)| = %s: %s"
        % (q_ok, t_ok, o3, triv81, hord, k4, len(Nel), n_triv, inhat, kc, ok))
    return ok


def kernel5():
    K, q, t = kp_word(27)
    return normal_closure5(ppow(K, 4))


# ---------------------------------------------------------------- W5
NAMES = ["m004", "m247", "m266", "s070", "s099", "s136", "s447", "s560", "s820", "s850",
         "m207", "s556", "s754", "s882"]
GROUPS = {}


SNAP_SHA = "5992cc8def8dadb46e44e22f08d417114d55ab5ef6e1e94045f31f25a7e66f77"
_SNAP = {}


def snap_data():
    """This seat's SnapPy 3.3.2 import (q0126_extract.py), read from its committed output, its SHA-256 checked."""
    if not _SNAP:
        import hashlib
        import json
        import pathlib
        f = pathlib.Path(__file__).with_name("q0126_snappy.json")
        raw = f.read_bytes()
        if hashlib.sha256(raw).hexdigest() != SNAP_SHA:
            raise ValueError("q0126_snappy.json is not the committed import")
        _SNAP.update(json.loads(raw.decode("utf-8")))
    return _SNAP


def snap_group(name):
    if name not in GROUPS:
        m = snap_data()["manifolds"][name]
        GROUPS[name] = (m["generators"], m["relators"], m["homology"], m["tetrahedra"], m["cusps"], m["orientable"])
    return GROUPS[name]


def ev(word, tup, grp, invs):
    x = grp.e
    for ch in word:
        i = ord(ch.lower()) - 97
        x = grp.mt[x][tup[i] if ch.islower() else invs[i]]
    return x


def surjections(name, grp):
    gens, rels, _, _, _, _ = snap_group(name)
    n, out = len(grp.el), []
    for tup in itertools.product(range(n), repeat=len(gens)):
        invs = [grp.inv[x] for x in tup]
        if all(ev(r, tup, grp, invs) == grp.e for r in rels) and grp.gen_size(tup) == n:
            out.append(tup)
    return out


def classes(homs, grp):
    reps, seen = [], set()
    for h in homs:
        if h in seen:
            continue
        reps.append(h)
        for g in range(len(grp.el)):
            gi = grp.inv[g]
            seen.add(tuple(grp.mt[grp.mt[g][x]][gi] for x in h))
    return reps


SURJ2O = {}


def w5():
    cnt, ncls = {}, {}
    for name in NAMES:
        hs = surjections(name, O2)
        SURJ2O[name] = hs
        cnt[name] = len(hs)
        ncls[name] = len(classes(hs, O2)) if hs else 0
        g = snap_group(name)
        t2 = len(surjections(name, T2))
        info("(information) %s: %d generators, relator lengths %s, H_1 = %s, %d tetrahedra, %d cusp(s), orientable %s;"
             " onto 2O %d (%d classes), onto 2T %d" % (name, len(g[0]), [len(r) for r in g[1]], g[2], g[3], g[4],
                                                       g[5], cnt[name], ncls[name], t2))
    r447 = "m004" if "W5" in PLANT else "s447"            # wrong on purpose (W5): s447 read as m004
    others = [x for x in NAMES if x not in ("s447", "s560")]
    ok = (all(cnt[x] == 0 for x in others) and cnt[r447] == 144 and ncls[r447] == 6
          and cnt["s560"] == 48 and ncls["s560"] == 2)
    say("W5 onto 2O: zero on the other twelve %s; s447 %d in %d classes; s560 %d in %d classes: %s"
        % (all(cnt[x] == 0 for x in others), cnt[r447], ncls[r447], cnt["s560"], ncls["s560"], ok))
    return ok


# ---------------------------------------------------------------- W6
def tilde3():
    N, pts, ix, S, C = orbit(3)
    n = len(pts)

    def mul(g, h):
        return (tuple(g[0][i] for i in h[0]), O2.m(g[1], h[1]))
    return Fin([(tuple(S.tolist()), qS), (tuple(C.tolist()), qC)], mul, (tuple(range(n)), O2.e))


def build_tilde(k):
    N, pts, ix, S, C = orbit(k)
    idn = np.arange(len(pts), dtype=np.int32)
    perms, qq, key, par = [idn], [O2.e], {(idn.tobytes(), O2.e): 0}, [(-1, -1)]
    gens = [(S, qS), (C, qC)]
    i = 0
    while i < len(perms):
        for gi, (P, gq) in enumerate(gens):
            p2, q2 = P[perms[i]], O2.m(gq, qq[i])
            kk = (p2.tobytes(), q2)
            if kk not in key:
                key[kk] = len(perms)
                perms.append(p2)
                qq.append(q2)
                par.append((i, gi))
        i += 1
    return np.array(perms), qq, key, par


def ev_perm(word, A, B, Ai, Bi, idn):
    cur = idn
    for ch in word:
        g = (A if ch == "a" else Ai) if ch in "aA" else (B if ch == "b" else Bi)
        cur = cur[g]
    return cur


def ev_pq(word, X, Xi, idn):
    """X, Xi: lists of (perm, q) per generator; returns (perm, q) of the word, read left to right."""
    cur, q = idn, O2.e
    for ch in word:
        i = ord(ch.lower()) - 97
        p, gq = X[i] if ch.islower() else Xi[i]
        cur = cur[p]
        q = O2.m(q, gq)
    return cur, q


def w6():
    t3 = tilde3()
    pre3 = {}
    for i, (p, q) in enumerate(t3.el):
        pre3.setdefault(q, []).append(i)
    if "W6" in PLANT:                                     # wrong on purpose (W6): the kernel read as trivial
        pre3 = {q: v[:1] for q, v in pre3.items()}
    ok3, tot, surj3 = True, {}, {}
    for name in ("s447", "s560"):
        gens, rels, _, _, _, _ = snap_group(name)
        assert len(gens) == 2
        allsurj = []
        for (A, B) in SURJ2O[name]:
            nv = ns = 0
            for a in pre3[A]:
                for b in pre3[B]:
                    tup, invs = (a, b), [t3.inv[a], t3.inv[b]]
                    if all(ev(r, tup, t3, invs) == t3.e for r in rels):
                        nv += 1
                        if t3.gen_size(tup) == 432:
                            ns += 1
                            allsurj.append(tup)
            ok3 = ok3 and nv == 27 and ns == 18
        tot[name] = len(allsurj)
        surj3[name] = classes(allsurj, t3) if allsurj else []
    ok3 = ok3 and tot.get("s447") == 2592 and tot.get("s560") == 864
    info("(information) level 3: surjections onto tilde_G_3: %s; classes %s"
         % (tot, {k: len(v) for k, v in surj3.items()}))
    # A level that fails ends W6 (its verdict cannot change); the later levels are then skipped, to keep controls short.
    if not ok3:
        say("W6 tilde_G_3: 27 valid, 18 surjective of 81 per 2O surjection, totals %s %s; levels 4 and 5 skipped: False"
            % (tot, ok3))
        return False
    # level 4
    P4, q4, key4, par4 = build_tilde(4)
    N4, pts4, ix4, S4, C4 = orbit(4)
    N3, pts3, ix3, S3, C3 = orbit(3)
    red = np.array([ix3[tuple(c % 27 for c in p)] for p in pts4], dtype=np.int32)
    rep = np.zeros(len(pts3), dtype=np.int32)
    for p4 in range(len(pts4) - 1, -1, -1):
        rep[red[p4]] = p4
    pre4 = {}
    for j in range(len(P4)):
        g3 = tuple(int(x) for x in red[P4[j][rep]])
        pre4.setdefault(t3.ix[(g3, q4[j])], []).append(j)
    nine = len(P4) == 3888 and all(len(v) == 9 for v in pre4.values()) and len(pre4) == 432
    idn4 = np.arange(len(pts4), dtype=np.int32)
    inv4 = [np.argsort(p).astype(np.int32) for p in P4]
    ok4, homs4 = nine, []
    for name in ("s447", "s560"):
        gens, rels, _, _, _, _ = snap_group(name)
        for (a3, b3) in surj3[name]:
            nv = ns = 0
            for a4 in pre4[a3]:
                for b4 in pre4[b3]:
                    X = [(P4[a4], q4[a4]), (P4[b4], q4[b4])]
                    Xi = [(inv4[a4], O2.inv[q4[a4]]), (inv4[b4], O2.inv[q4[b4]])]
                    good = True
                    for r in rels:
                        cur, q = ev_pq(r, X, Xi, idn4)
                        if q != O2.e or not np.array_equal(cur, idn4):
                            good = False
                            break
                    if not good:
                        continue
                    nv += 1
                    seen, st = {0}, [0]
                    while st:
                        x = st.pop()
                        for g in (a4, b4):
                            y = key4[(P4[g][P4[x]].tobytes(), O2.m(q4[g], q4[x]))]
                            if y not in seen:
                                seen.add(y)
                                st.append(y)
                    if len(seen) == 3888:
                        ns += 1
                        homs4.append((name, a4, b4))
            ok4 = ok4 and nv == 27 and ns == 27
    info("(information) level 4: %d surjections onto tilde_G_4 lie over the level-3 class representatives" % len(homs4))
    if not ok4:
        say("W6 tilde_G_3 %s; tilde_G_4: 27 of 81 valid, all surjective %s; level 5 skipped: False" % (ok3, ok4))
        return False
    # level 5
    N5, pts5, ix5, S5, C5 = orbit(5)
    C5i = np.argsort(C5).astype(np.int32)
    idn5 = np.arange(len(pts5), dtype=np.int32)
    Kel = kernel5()
    Kkey = {x.tobytes(): i for i, x in enumerate(Kel)}
    nK = len(Kel)
    Kmt = [[Kkey[Kel[i][Kel[j]].tobytes()] for j in range(nK)] for i in range(nK)]
    abel = all(Kmt[i][j] == Kmt[j][i] for i in range(nK) for j in range(nK))
    cS = [Kkey[S5[x[S5]].tobytes()] for x in Kel]
    cC = [Kkey[C5[x[C5i]].tobytes()] for x in Kel]

    def submodule(found):
        cj = set(found)
        st = list(found)
        while st:
            x = st.pop()
            for y in (cS[x], cC[x]):
                if y not in cj:
                    cj.add(y)
                    st.append(y)
        el = {0}
        st = [0]
        while st:
            x = st.pop()
            for g in cj:
                y = Kmt[g][x]
                if y not in el:
                    el.add(y)
                    st.append(y)
        return len(el)
    lift_cache = {}

    def lift5(j):
        if j not in lift_cache:
            word, jj = [], j
            while par4[jj][0] != -1:
                word.append(par4[jj][1])
                jj = par4[jj][0]
            cur = idn5
            for gi in reversed(word):
                cur = (S5 if gi == 0 else C5)[cur]
            lift_cache[j] = cur
        return lift_cache[j]
    # Revised after run 1 (speed only; the condition is unchanged): an element of G_5 is fixed by its images of v0
    # and u0 (W2's injectivity), so relators and Schreier elements are evaluated on those two points alone, with
    # scalar lookups, not on whole permutations.
    v05, u05 = ix5[(3, 3, 3)], ix5[(3, 3, 6)]
    Kl = [x.tolist() for x in Kel]
    Kil = [np.argsort(x).astype(np.int32).tolist() for x in Kel]
    Kpair = {(Kl[i][v05], Kl[i][u05]): i for i in range(nK)}
    pair_inj = len(Kpair) == nK
    ok5, spread, nsurj5, nvalid5, nonsurj = abel and nK == 27 and pair_inj, {}, 0, 0, 0
    nreps5 = 0
    for hn, (name, a4, b4) in enumerate(homs4):
        gens, rels, _, _, _, _ = snap_group(name)
        Ah, Bh = lift5(a4), lift5(b4)
        Ahl, Bhl = Ah.tolist(), Bh.tolist()
        Ahi, Bhi = np.argsort(Ah).astype(np.int32).tolist(), np.argsort(Bh).astype(np.int32).tolist()
        LA = [key4[(P4[a4][P4[j]].tobytes(), O2.m(q4[a4], q4[j]))] for j in range(len(P4))]
        LB = [key4[(P4[b4][P4[j]].tobytes(), O2.m(q4[b4], q4[j]))] for j in range(len(P4))]
        def mk_app(k1, k2):
            K1, K1i, K2, K2i = Kl[k1], Kil[k1], Kl[k2], Kil[k2]

            def app(ch, p):                                # the generator ch (a, A, b, B) of this lift on a point
                if ch == "a":
                    return Ahl[K1[p]]
                if ch == "A":
                    return K1i[Ahi[p]]
                if ch == "b":
                    return Bhl[K2[p]]
                return K2i[Bhi[p]]
            return app
        valid = []
        for k1 in range(nK):
            for k2 in range(nK):
                app = mk_app(k1, k2)
                good = True
                for r in rels:
                    for p0 in (v05, u05):
                        p = p0
                        for ch in reversed(r):
                            p = app(ch, p)
                        if p != p0:
                            good = False
                            break
                    if not good:
                        break
                if good:
                    valid.append((k1, k2))
        nv = len(valid)
        # Revised for run 4 (speed only; the condition is unchanged): conjugating a lift by x in K_5 gives the lift
        # (k1 (A^-1 x A) x^-1, k2 (B^-1 x B) x^-1), which generates a conjugate subgroup, so surjectivity is tested
        # once per orbit of K_5 on the valid lifts (checked to be unions of cosets; else every lift is tested).
        vset = set(valid)

        def cshift(x, Hl, Hi):
            return Kpair[tuple(Hi[Kl[x][Hl[Kil[x][p0]]]] for p0 in (v05, u05))]
        shifts = {(cshift(x, Ahl, Ahi), cshift(x, Bhl, Bhi)) for x in range(nK)}
        orbs, cosets_ok = {}, True
        for (k1, k2) in valid:
            orb = frozenset((Kmt[k1][a], Kmt[k2][b]) for (a, b) in shifts)
            cosets_ok = cosets_ok and orb <= vset
            orbs.setdefault(min(orb), orb)
        if not cosets_ok or sum(len(o) for o in orbs.values()) != nv:
            orbs = {v: frozenset([v]) for v in valid}
        nreps5 += len(orbs)
        for rep, orb in orbs.items():
            app = mk_app(*rep)
            # Schreier elements over tilde_G_4, collected until their submodule is all of K_5. A node keeps its
            # tree parent and letter, and t_u's images of v0 and u0; t_v^-1 is applied by walking up the tree.
            par, img = {0: (-1, None)}, {0: (v05, u05)}
            order, found, full, pos = [0], [], False, 0
            while pos < len(order) and not full:
                u = order[pos]
                pos += 1
                for ch, LX in (("a", LA), ("b", LB)):
                    v = LX[u]
                    y0, y1 = app(ch, img[u][0]), app(ch, img[u][1])
                    if v not in par:
                        par[v] = (u, ch)
                        img[v] = (y0, y1)
                        order.append(v)
                    else:
                        w = v
                        while par[w][0] != -1:
                            w, c = par[w]
                            ci = c.upper()
                            y0, y1 = app(ci, y0), app(ci, y1)
                        sx = Kpair[(y0, y1)]
                        if sx != 0 and sx not in found:
                            found.append(sx)
                            if submodule(found) == nK:
                                full = True
                                break
            size = submodule(found) if found else 1
            if size == nK:
                nsurj5 += len(orb)
            else:
                nonsurj += len(orb)
        spread[nv] = spread.get(nv, 0) + 1
        nvalid5 += nv
        ok5 = ok5 and nv == 243
        if hn % 48 == 47:
            info("(progress) level 5: %d of %d surjections onto tilde_G_4 done" % (hn + 1, len(homs4)))
        if nonsurj:
            break
    ok5 = ok5 and nonsurj == 0 and nsurj5 == nvalid5 and len(homs4) > 0
    info("(information) level 5: K_5 abelian %s, |K_5| = %d; valid lifts per level-4 surjection %s; "
         "valid %d, surjective %d, not surjective %d; orbit representatives tested %d"
         % (abel, nK, spread, nvalid5, nsurj5, nonsurj, nreps5))
    ok = ok3 and ok4 and ok5
    say("W6 tilde_G_3: 27 valid, 18 surjective of 81 per 2O surjection, totals %s %s; tilde_G_4: 27 of 81 valid, "
        "all surjective %s; tilde_G_5: 243 of 729 valid, all surjective %s: %s"
        % (tot, ok3, ok4, ok5, ok))
    return ok


# ---------------------------------------------------------------- W7
mp.mp.dps = 60
H1Z = ["m004", "m266", "s136", "s447", "s560", "s850", "s754"]


def tau_fd(name):
    re_s, im_s = snap_data()["manifolds"][name]["cusp_shape_hp"]
    t = mp.mpc(mp.mpf(re_s), mp.mpf(im_s))
    if mp.im(t) <= 0:
        raise ValueError("cusp shape with Im <= 0 for %s" % name)
    for _ in range(1000):
        t = t - mp.nint(mp.re(t))
        if abs(t) < 1 - mp.mpf("1e-50"):
            t = -1 / t
        else:
            break
    return t


def theta(tau, a, b, c, r, g, nsum):
    s0, s1 = mp.mpf((r * g[0]) % 15) / 15, mp.mpf((r * g[1]) % 15) / 15   # the coset Z^2 + r g*, shift in [0, 1)
    tot = mp.mpc(0)
    for m in range(-nsum, nsum + 1):
        x = m + s0
        for n in range(-nsum, nsum + 1):
            y = n + s1
            tot += mp.exp(2j * mp.pi * tau * (a * x * x + b * x * y + c * y * y))
    return tot


_GRAM = {}


def gram(tau, abc, g):
    kk = (mp.nstr(mp.re(tau), 55), mp.nstr(mp.im(tau), 55), abc)
    if kk in _GRAM:
        return _GRAM[kk].copy()
    nsum = max(8, int(math.ceil(1 + math.sqrt(170.0 / (5.6 * float(mp.im(tau)))))) + 2)
    th = {r: theta(tau, *abc, r, g, nsum) for r in range(15)}
    Mx = mp.matrix(3, 5)
    for a3 in range(3):
        for a5 in range(5):
            Mx[a3, a5] = th[(10 * a3 + 6 * a5) % 15]
    _GRAM[kk] = Mx * Mx.H
    return _GRAM[kk].copy()


def eigs(Hm):
    E, _ = mp.eighe(Hm)
    return sorted([mp.re(e) for e in E])


def jarlskog(Hu, Hd):
    Cm = Hu * Hd - Hd * Hu
    eu, ed = eigs(Hu), eigs(Hd)

    def dl(e):
        return (e[1] - e[0]) * (e[2] - e[0]) * (e[2] - e[1])
    return -mp.im(mp.det(Cm)) / (2 * dl(eu) * dl(ed))


T3 = mp.matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])        # e_a -> e_(a+1)
DCH = (1j / mp.sqrt(3)) * (T3 - T3.T)
I3 = mp.eye(3)


def bridges(tau, kap):
    Hl, Hp = gram(tau, (1, 1, 4), (8, -1)), gram(tau, (2, 1, 2), (4, -1))
    K = I3 + kap * DCH
    E, Q = mp.eighe(DCH)
    U = Q * mp.diag([mp.exp(1j * kap * e) for e in E]) * Q.H
    return {"K": (K * Hl * K, Hp), "U": (U * Hl * U.H, Hp)}


def w7():
    kaps = {"1/3": mp.mpf(1) / 3, "-3/19": -mp.mpf(3) / 19}
    rnd = random.Random(20261130)
    Qs = []
    for _ in range(3):
        A = mp.matrix(3, 3)
        for a in range(3):
            for b in range(3):
                A[a, b] = mp.mpc(rnd.gauss(0, 1), rnd.gauss(0, 1))
        Qs.append(mp.qr(A)[0])
    tol = mp.mpf("1e-40")
    J, ok_zero, ok_nz, ok_mir, ok_haar = {}, True, True, True, True
    for name in H1Z:
        t = tau_fd(name)
        if "W7" in PLANT and name == "s447":              # wrong on purpose (W7): s447's tau mirrored
            t = -mp.conj(t)
        info("(information) tau_FD(%s) = %s" % (name, mp.nstr(t, 30)))
        for kn, kap in kaps.items():
            bt, bm = bridges(t, kap), bridges(-mp.conj(t), kap)
            for br in ("K", "U"):
                j = jarlskog(*bt[br])
                jm = jarlskog(*bm[br])
                J[(name, kn, br)] = j
                if name == "m004":
                    ok_zero = ok_zero and abs(j) < tol
                else:
                    ok_nz = ok_nz and abs(j) > mp.mpf("1e-12")
                ok_mir = ok_mir and abs(jm + j) < tol
                Hu, Hd = bt[br]
                for Q in Qs:
                    ok_haar = ok_haar and abs(jarlskog(Q * Hu * Q.H, Q * Hd * Q.H) - j) < tol
                info("(information) J_%s(%s) at %s = %s; mirror %s" % (br, kn, name, mp.nstr(j, 20), mp.nstr(jm, 8)))
    want = {("s447", "1/3", "K"): ("0.0017356974", 10), ("s447", "1/3", "U"): ("0.00059275432", 11),
            ("s447", "-3/19", "K"): ("0.0010645614", 10), ("s447", "-3/19", "U"): ("0.00014306622", 11)}
    ok_val, ratios = True, []
    for kk, (v, d) in want.items():
        ok_val = ok_val and abs(J[kk] - mp.mpf(v)) <= mp.mpf(10) ** (-d)
        ratios.append(mp.nstr(mp.mpf(v) / J[kk], 12) if J[kk] != 0 else "inf")
    if not ok_val:
        info("(information) ratios of the card's s447 values to this seat's: %s" % ratios)
    ok = ok_zero and ok_nz and ok_mir and ok_haar and ok_val
    say("W7 J(m004) < 1e-40 %s; |J| > 1e-12 on the six %s; mirror odd %s; unitary invariance %s; s447 values %s "
        "(J_K, J_U at 1/3: %s, %s; at -3/19: %s, %s): %s"
        % (ok_zero, ok_nz, ok_mir, ok_haar, ok_val, mp.nstr(J[("s447", "1/3", "K")], 12),
           mp.nstr(J[("s447", "1/3", "U")], 12), mp.nstr(J[("s447", "-3/19", "K")], 12),
           mp.nstr(J[("s447", "-3/19", "U")], 12), ok))
    return ok


def main():
    need = {"W1": ["W1"], "W2": ["W2"], "W3": ["W3"], "W4": ["W2", "W4"], "W5": ["W5"], "W6": ["W5", "W6"],
            "W7": ["W7"]}
    run = sorted(PLANTS) if ONLY is None else need[ONLY]
    if "--only" in sys.argv:                            # a subset, unplanted, for a quick look; no verdict line
        run = sys.argv[sys.argv.index("--only") + 1].split(",")
    fns = {"W1": w1, "W2": w2, "W3": w3, "W4": w4, "W5": w5, "W6": w6, "W7": w7}
    res = {}
    for w in ("W1", "W2", "W3", "W4", "W5", "W6", "W7"):
        if w in run:
            res[w] = fns[w]()
    if "--only" in sys.argv:
        print("ONLY: %s" % res)
        return 0
    if PLANT:
        caught = all(not res[p] for p in PLANT)
        print("CONTROL: plants %s; each planted check fails: %s (results %s)" % (sorted(PLANT), caught, res))
        return 1 if caught else 0
    say("VERDICT: the card holds where this seat checks it (W1-W7): %s; %s" % (all(res.values()), res))
    return 0


if __name__ == "__main__":
    sys.exit(main())
