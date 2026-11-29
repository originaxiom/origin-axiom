#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0116 (fam3-v1-high-03): a second computation in other code, by other
means. It imports nothing of the producer's and reads no file of theirs.

    python3 relays/chat1_2026-11-29_peer_q0116/q0116_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-11-29_peer_q0116/q0116_check.py --control    # every plant at once; exits 1 if all caught
    python3 relays/chat1_2026-11-29_peer_q0116/q0116_check.py --plant M3   # one plant alone (M1-M6); exits 1 if caught

WHAT THIS SEAT KNEW BEFORE. From its checks of Q0073 and Q0111 (the bosonic bundles B_j, B_{j,m} of the same tower):
|G_k| = 216, 1 944, 52 488; the two-point action on ((3,3,3), (3,3,6)) is faithful; K_p (two-point action
(3,3,6) -> (165, 84, 6)) equals the word R^27 L^2 R^3 L^2 R^4 (right to left). It has computed nothing spinorial.

THE DEFINITIONS USED: the card's, as this seat's masked copy shows them. Products act right to left. On triples mod
3^k: C(x, y, z) = (y, z, x), sigma(x, y, z) = (y, x, xy - z), M(x, y, z) = (y, x, z); O = the orbit of omega =
(3, 3, 3); G_k = <C, sigma>. Quaternions: Q_S = (i + j)/sqrt 2, Q_C = (1 + i + j + k)/2, Q_M = (i - j)/sqrt 2;
2O = <Q_S, Q_C>. tilde_G_k = <(C, Q_C), (sigma, Q_S)> in G_k x 2O, counted as the orbit of (omega, (3,3,6), 1) (the
two-point action is faithful, so the orbit has |tilde_G_k| states). z = (id, -1). K_p = R^27 L^2 R^3 L^2 R^4, R =
sigma C, L = sigma C^-1, tilde_K_p = (K_p, +1); tilde_H = <tilde_C, tilde_K_p>. Bundles tilde_B_{j,m} =
Ind_tilde_H^tilde_G(tilde_psi_{j,m}), tilde_psi(tilde_C^a tilde_K_p^b) = (-w^j)^a w^(m b), w = e^(2 pi i/3); at mod 27
and 81 only m = 0 (tilde_B_j); g e_v = tilde_psi(t_g(v)^-1 g t_v) e_g(v), t_v lifted along a fixed tree of O.
Sectors: tilde_C = -w^q, q = 0, 1, 2 (P_q = (1/3) sum_k w^(-q k) (-tilde_C)^k). tilde_R = tilde_sigma tilde_C;
W_+ = sum_a tilde_C^a tilde_R tilde_C^-a; W_6 = W_+ + W_+^H; W_ch = -i (W_+ - W_+^H); D_sigma = i sum_a tilde_C^a
tilde_sigma tilde_C^-a; M_gold = -tilde_sigma tilde_C tilde_sigma tilde_C^-1; T_cat = sum_a tilde_C^a (M_gold +
M_gold^H) tilde_C^-a; Gamma e_v = sgn(t_v) e_v with sgn(C) = +1, sgn(sigma) = -1; the mirror's automorphism
phi(g, q) = (M g M, Q_M q Q_M^-1), U_M e_v = tilde_psi(t_M(v)^-1 phi(t_v)) e_M(v), T = U_M K (K complex conjugation).
Delta_r(X) = Tr_{q=1}(X^r) - Tr_{q=2}(X^r), exact in Q(w, i). 2O's spinors: 2_s the defining representation
(quaternions in SU(2)), 2_s' = 2_s (x) sgn, 4_s = 2_s (x) E, with sgn and E (the two-dimensional irreducible
representation of S_3) read through 2O -> O = S_4 -> S_3, S_3 permuting the three coordinate axes; a G-representation
through tilde_G -> 2O. Hom by Frobenius on tilde_H.
READINGS, the card's text being masked here: the m = 0 marker's bundle is tilde_B_1 (and tilde_B_{1,0}), by the
bosonic analogue; the McKean-Singer vector [+2, -1, -1] sits on tilde_B_j with its +2 at q = j (the card's "shifted to
q = j"); C_spin is Delta(tilde_B_{0,2}) for r = 0..10, the negative of the printed tilde_B_{0,1} vector extended.

THE CONDITION, written before any of this was run. The card holds where this seat checks it if and only if M1 to M6
all hold:
  M1. 2O has 48 elements, Q_S^2 = Q_C^3 = (Q_S Q_C)^4 = Q_M^2 = -1, Q_M Q_C Q_M^-1 = Q_C^-1, Q_M Q_S Q_M^-1 = -Q_S;
      |tilde_G_k| = 432, 3 888, 104 976; its quaternions cover 2O; z = tilde_sigma^2 = tilde_C^3; |K_k| = the number
      of its elements (g, +1) = 9, 81, 2 187; |tilde_H_k| = 6, 6, 18, and tilde_H_k is {tilde_C^a tilde_K_p^b}, with
      K_p(3,3,6) = (165, 84, 6) and (K_p, +1) in tilde_G_5.
  M2. For k = 3, 4, 5: no homomorphism G_k -> A_4 is onto, and one G_k -> S_4 is (both by enumerating the images of
      C and sigma); 2_s, 2_s', 4_s are irreducible characters of 2O; Hom(2_s, tilde_B_j) = [0, 1, 1], Hom(2_s',
      tilde_B_j) = [0, 1, 1], Hom(4_s, tilde_B_j) = [2, 1, 1] at mod 27, 81 and for tilde_B_{j,0} at mod 243, and
      [0, 0, 0] for every tilde_B_{j,m} with m != 0.
  M3. On every bundle built (mod 27 and 81: j = 0, 1, 2; mod 243: all nine), within 1e-9: D_sigma Hermitian and
      commuting with tilde_C; W_+ = (-i D_sigma) tilde_C; [W_6, W_ch] = 0; P_0 W_6 = 0, P_1 W_6 = -sqrt3 P_1 D_sigma,
      P_2 W_6 = +sqrt3 P_2 D_sigma; P_0 W_ch = 2 P_0 D_sigma, P_q W_ch = -P_q D_sigma (q = 1, 2);
      D_sigma^2 = 3 I + T_cat; W_6^2 + W_ch^2 = 4 D_sigma^2. In 2O's spinors: D_sigma on 2_s has eigenvalues
      +-sqrt 6; on 4_s, +-sqrt 3 where rho(Q_C) = -1 and 0 where rho(Q_C) = -w, -w^2.
  M4. O is bipartite under sigma's parity (C keeps it, sigma flips it, on every edge), with 36 + 36, 324 + 324,
      2 916 + 2 916 points; on every bundle built, Gamma commutes with tilde_C and anticommutes with D_sigma, W_6 and
      W_ch; Tr_q(Gamma) on tilde_B_j (mod 27, 81) and tilde_B_{j,0} (mod 243) is [2, -1, -1] with the 2 at q = j; at
      mod 27 and 81, ind(D_sigma on sector q) (kernel dimensions with Gamma = +1 minus -1) equals Tr_q(Gamma). The
      mirror: phi(tilde_C) = tilde_C^-1 and phi(tilde_sigma) = z tilde_sigma, M K_p M = K_p^-1, so U_M is defined on
      every bundle; on tilde_B_j (27, 81) and tilde_B_{j,0} (243): T^2 = +I, T D_sigma = D_sigma T, T P_q = P_q T.
  M5. Exact traces: a character chi_1 of tilde_G_k with chi_1(tilde_C) = w, chi_1(tilde_sigma) = 1 exists, with
      chi_1(tilde_K_p) = 1, and Tr_q(D_sigma^r) on tilde_B_{j+1,m} equals Tr_{q-1}(D_sigma^r) on tilde_B_{j,m} for all
      j, m, q and r = 0..6; Delta(D_sigma) = [3, 0, 18, 0, 90, 0, 486] and Delta(W_6) = [3, 0, 54, 0, 810, 0, 13122] on
      tilde_B_1 (mod 27, 81) and tilde_B_{1,0} (mod 243); Delta(D_sigma, tilde_B_{-j,-m}) = -Delta(tilde_B_{j,m}) for
      all nine; Delta(tilde_B_{0,1}) = [0, 0, 0, 0, -36, 0, -432], Delta(tilde_B_{1,1}) = [3, 0, 18, 0, 162, 0, 1350],
      Delta(tilde_B_{1,2}) = [3, 0, 18, 0, 126, 0, 918]; Delta(tilde_B_{0,2}) for r = 0..10 is
      [0, 0, 0, 0, 36, 0, 432, 0, 4068, 0, 34560].
  M6. On tilde_B_{0,1}: sectors q = 1 and q = 2 have 1 943 dimensions each; D_sigma's eigenvalues match between them
      within 1e-8 except 8 on each side, and the unmatched are the roots of (x^4 - 6x^2 + 6)^2 on q = 1 and of
      x^2 (x^2 - 3)(x^4 - 9x^2 + 12) on q = 2, within 1e-8; their fourth moments are 96 and 132, kappa_spin = -3/19.
  A failure is a fault in the card as this seat reads it, or in this seat's reading; the note says which.
Information lines, outside the verdict: the kernel dimensions and their Gamma splits on tilde_B_{0,1} (the card's
referee states 7 = 3 + 4 on q = 1 and 9 = 4 + 5 on q = 2); every Delta vector; Delta(tilde_B_0); the index vectors at
m != 0.

PRIOR, by hand, before the run: M1 holds (|tilde_G| = 2|G| if Q_S, Q_C give a double cover; |K_k| = |G_k|/24); M3's
sector identities follow from W_+ = (-i D) tilde_C and D commuting with tilde_C, so they hold if D_sigma^2 = 3 + T_cat
does; M2's Hom vectors follow from Q_C's eigenvalues -w, -w^2 on 2_s by Frobenius; M5 and M6 unknown; the
moments 96 and 132 and the difference 9 (u - 2)^2 check by hand from the polynomials.

NOT CHECKED HERE: the all-k proof beyond k = 5 (its argument: K_k is a 3-group and S_4 has no normal subgroup of order
2; checked here only that no G_k -> A_4 is onto at k = 3, 4, 5); the GF(1009) and GF(1033) ranks; the Haar
scrambling; the masked items (the mod-243 kernel dimensions on tilde_B_#, the r range and extra r of the towers); the
card's controls.
"""
import cmath
import itertools
import math
import sys
from fractions import Fraction

import numpy as np
import scipy.sparse as sps

PLANTS = {"M1", "M2", "M3", "M4", "M5", "M6"}
if "--control" in sys.argv:
    PLANT = set(PLANTS)
elif "--plant" in sys.argv:
    PLANT = {sys.argv[sys.argv.index("--plant") + 1]}
else:
    PLANT = set()
W3 = cmath.exp(2j * math.pi / 3)
TOL = 1e-9


def say(text):
    print("DECISIVE: " + text, flush=True)


# ---------------------------------------------------------------- quaternions and 2O
def qmul(p, q):
    a1, b1, c1, d1 = p
    a2, b2, c2, d2 = q
    return (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2, a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
            a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2, a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)


def qkey(q):
    return tuple(int(round(x * 1e8)) for x in q)


def qconj(q):
    return (q[0], -q[1], -q[2], -q[3])


R2 = 1 / math.sqrt(2)
QS = (0.0, R2, R2, 0.0)
QC = (0.5, 0.5, 0.5, 0.5)
QM = (0.0, R2, -R2, 0.0)
QS_M1 = (0.0, 1.0, 0.0, 0.0) if "M1" in PLANT else QS   # wrong on purpose (M1, its checks only): Q_S = i


class TwoO:
    def __init__(self, gens):
        one = (1.0, 0.0, 0.0, 0.0)
        self.el, self.ix = [one], {qkey(one): 0}
        i = 0
        while i < len(self.el):
            for g in gens:
                h = qmul(g, self.el[i])
                if qkey(h) not in self.ix:
                    self.ix[qkey(h)] = len(self.el)
                    self.el.append(h)
            i += 1
        n = len(self.el)
        self.mul = np.zeros((n, n), dtype=np.int64)
        for a in range(n):
            for b in range(n):
                self.mul[a, b] = self.ix[qkey(qmul(self.el[a], self.el[b]))]
        self.inv = [self.ix[qkey(qconj(q))] for q in self.el]
        self.one, self.mone = self.ix[qkey(one)], self.ix.get(qkey((-1.0, 0.0, 0.0, 0.0)))

    def idx(self, q):
        return self.ix[qkey(q)]


def rot(q):
    """the rotation x -> q x q^-1 of R^3, as a 3 x 3 matrix"""
    out = np.zeros((3, 3))
    for c, e in enumerate(((0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))):
        v = qmul(qmul(q, e), qconj(q))
        out[:, c] = v[1:]
    return out


def axis_perm(q):
    Rm = rot(q)
    perm = []
    for c in range(3):
        r = int(np.argmax(abs(Rm[:, c])))
        assert abs(abs(Rm[r, c]) - 1) < 1e-9
        perm.append(r)
    return tuple(perm)


def perm_sign(p):
    s, seen = 1, set()
    for i in range(len(p)):
        if i in seen:
            continue
        j, L = i, 0
        while j not in seen:
            seen.add(j)
            j = p[j]
            L += 1
        s *= (-1) ** (L - 1)
    return s


def su2(q):
    a, b, c, d = q
    return np.array([[a + 1j * b, c + 1j * d], [-c + 1j * d, a - 1j * b]])


# ---------------------------------------------------------------- the tower
def C_(v, M):
    return (v[1], v[2], v[0])


def Ci_(v, M):
    return (v[2], v[0], v[1])


def s_(v, M):
    return (v[1], v[0], (v[0] * v[1] - v[2]) % M)


def M_(v, M):
    return (v[1], v[0], v[2])


BASIC = {"C": C_, "Ci": Ci_, "s": s_}


def act(sq, v, M):
    for x in sq:
        v = BASIC[x](v, M)
    return v


def tower(k):
    M = 3 ** k
    start = (3, 3, 3)
    pts, idx, par, via = [start], {start: 0}, [-1], [None]
    i = 0
    while i < len(pts):
        for g in ("C", "Ci", "s"):
            w = BASIC[g](pts[i], M)
            if w not in idx:
                idx[w] = len(pts)
                pts.append(w)
                par.append(i)
                via.append(g)
        i += 1
    perms = {g: np.array([idx[BASIC[g](v, M)] for v in pts], dtype=np.int64) for g in BASIC}
    perms["M"] = np.array([idx[M_(v, M)] for v in pts], dtype=np.int64)
    return {"M": M, "pts": pts, "idx": idx, "par": par, "via": via, "P": perms}


L_ = ["Ci", "s"]
R_ = ["C", "s"]
KSEQ = R_ * 4 + L_ * 2 + R_ * 3 + L_ * 2 + R_ * 27          # K_p = R^27 L^2 R^3 L^2 R^4, right to left


# ---------------------------------------------------------------- M1: the cover
def cover(tw, O2, tgens):
    """the orbit of (omega, (3,3,6), 1) under the tilde generators: states (x, y, quaternion index)."""
    P = tw["P"]
    p2 = tw["idx"][(3, 3, 6)]
    start = (0, p2, O2.one)
    seen = {start: 0}
    order = [start]
    i = 0
    while i < len(order):
        x, y, q = order[i]
        for g, qg in tgens:
            st = (int(P[g][x]), int(P[g][y]), int(O2.mul[qg, q]))
            if st not in seen:
                seen[st] = len(order)
                order.append(st)
        i += 1
    return seen, order


def m1_checks(towers):
    O2 = TwoO([QS_M1, QC])
    iS, iC, iM = O2.idx(QS_M1), O2.idx(QC), O2.ix.get(qkey(QM))
    m = O2.mone

    def pw(a, n):
        r = O2.one
        for _ in range(n):
            r = O2.mul[a, r]
        return r
    rel = (len(O2.el) == 48 and m is not None and iM is not None and pw(iS, 2) == m and pw(iC, 3) == m
           and pw(O2.mul[iS, iC], 4) == m)
    rel = rel and pw(iM, 2) == m and O2.mul[O2.mul[iM, iC], O2.inv[iM]] == O2.inv[iC]
    rel = rel and O2.mul[O2.mul[iM, iS], O2.inv[iM]] == O2.mul[m, iS]
    tg = [("C", iC), ("Ci", O2.inv[iC]), ("s", iS)]
    res, info = True, {}
    for k in (3, 4, 5):
        tw = towers[k]
        seen, order = cover(tw, O2, tg)
        n = len(order)
        quats = {q for (_, _, q) in order}
        ker = sum(1 for (x, y, q) in order if q == O2.one)
        stab = [(x, y, q) for (x, y, q) in order if x == 0]
        zin = (0, tw["idx"][(3, 3, 6)], m) in seen
        # tilde_sigma^2 and tilde_C^3 as states
        s2 = (0, int(tw["P"]["s"][tw["P"]["s"][tw["idx"][(3, 3, 6)]]]), int(O2.mul[iS, iS]))
        c3y = tw["idx"][(3, 3, 6)]
        for _ in range(3):
            c3y = int(tw["P"]["C"][c3y])
        c3 = (0, c3y, int(pw(iC, 3)))
        zst = (0, tw["idx"][(3, 3, 6)], m)
        # tilde_H as {tilde_C^a tilde_K_p^b}
        Hset = set()
        Kp_y = tw["idx"][act(KSEQ, (3, 3, 6), tw["M"])] if k == 5 else tw["idx"][(3, 3, 6)]
        for a in range(6):
            for b in range(3 if k == 5 else 1):
                y = tw["idx"][(3, 3, 6)]
                for _ in range(b):
                    y = tw["idx"][act(KSEQ, tw["pts"][y], tw["M"])]
                for _ in range(a):
                    y = int(tw["P"]["C"][y])
                Hset.add((0, y, int(pw(iC, a))))
        hok = Hset == set(stab)
        info[k] = (n, len(quats), ker, len(stab), zin, s2 == zst, c3 == zst, hok)
        want = {3: (432, 9, 6), 4: (3888, 81, 6), 5: (104976, 2187, 18)}[k]
        ok = (n, ker, len(stab)) == want and len(quats) == 48 and zin and s2 == zst and c3 == zst and hok
        if k == 5:
            kp_ok = tw["pts"][Kp_y] == (165, 84, 6) and (0, Kp_y, O2.one) in seen
            info["Kp"] = (tw["pts"][Kp_y], (0, Kp_y, O2.one) in seen)
            ok = ok and kp_ok
        res = res and ok
        print("  mod %d: |tilde_G| = %d, quaternions %d, |K| = %d, |tilde_H| = %d, z in %s, sigma^2 = z %s, "
              "C^3 = z %s, tilde_H = {C^a K_p^b} %s" % ((3 ** k,) + info[k]), flush=True)
    say("M1 2O of order 48 with the stated relations %s; |tilde_G_k|, |K_k|, |tilde_H_k| = %s; K_p(3,3,6) = %s, "
        "(K_p, +1) in tilde_G_5 %s: %s" % (rel, [(info[k][0], info[k][2], info[k][3]) for k in (3, 4, 5)],
                                          info["Kp"][0], info["Kp"][1], bool(rel and res)))
    return bool(rel and res)


# ---------------------------------------------------------------- M2: no G_k -> A_4 onto; Frobenius
S4 = list(itertools.permutations(range(4)))


def pmul(a, b):                                   # (a b)(i) = a(b(i))
    return tuple(a[b[i]] for i in range(4))


def gen_group(gs):
    e = tuple(range(4))
    seen, fr = {e}, [e]
    while fr:
        nx = []
        for x in fr:
            for g in gs:
                y = pmul(g, x)
                if y not in seen:
                    seen.add(y)
                    nx.append(y)
        fr = nx
    return seen


A4 = [p for p in S4 if perm_sign(p) == 1]


def homs_onto(tw, target, size):
    """pairs (c, s) of target elements, c^3 = s^2 = 1, that extend to a homomorphism G_k -> target onto <c, s> of
    order `size`; G_k realised on its two-point states (faithful)."""
    P = tw["P"]
    p2 = tw["idx"][(3, 3, 6)]
    start = (0, p2)
    seen = {start: 0}
    order = [start]
    i = 0
    while i < len(order):
        x, y = order[i]
        for g in ("C", "s"):
            st = (int(P[g][x]), int(P[g][y]))
            if st not in seen:
                seen[st] = len(order)
                order.append(st)
        i += 1
    nxt = {g: np.array([seen[(int(P[g][x]), int(P[g][y]))] for (x, y) in order]) for g in ("C", "s")}
    e = tuple(range(4))
    found = 0
    for c in target:
        if pmul(c, pmul(c, c)) != e:
            continue
        for s in target:
            if pmul(s, s) != e:
                continue
            if len(gen_group([c, s])) != size:
                continue
            img = [None] * len(order)
            img[0] = e
            ok = True
            for i in range(len(order)):
                for g, gi in (("C", c), ("s", s)):
                    j = nxt[g][i]
                    v = pmul(gi, img[i])
                    if img[j] is None:
                        img[j] = v
                    elif img[j] != v:
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                found += 1
    return found


def m2_checks(towers, O2, bundles_lab):
    a4 = []
    s4 = []
    for k in (3, 4, 5):
        tw = towers[k]
        a4.append(homs_onto(tw, A4 if "M2" not in PLANT else S4, 12 if "M2" not in PLANT else 24))
        s4.append(homs_onto(tw, S4, 24))
    # characters of 2O
    chi2 = [2 * q[0] for q in O2.el]
    sg = [perm_sign(axis_perm(q)) for q in O2.el]
    chiE = [sum(1 for i, p in enumerate(axis_perm(q)) if p == i) - 1 for q in O2.el]
    chars = {"2_s": chi2, "2_s'": [a * b for a, b in zip(chi2, sg)], "4_s": [a * b for a, b in zip(chi2, chiE)]}
    norms = {n: sum(x * x for x in ch) / 48 for n, ch in chars.items()}
    irr = all(abs(v - 1) < 1e-9 for v in norms.values())
    # Frobenius on tilde_H: h = tilde_C^a tilde_K_p^b, pi(h) = Q_C^a; psi = (-w^j)^a w^(m b)
    iC = O2.idx(QC)
    qa = [O2.one]
    for a in range(1, 6):
        qa.append(int(O2.mul[iC, qa[-1]]))
    mult = {}
    for k in (3, 4, 5):
        nb = 3 if k == 5 else 1
        for n, ch in chars.items():
            for m in range(3 if k == 5 else 1):
                vec = []
                for j in range(3):
                    tot = 0
                    for a in range(6):
                        for b in range(nb):
                            psi = (-W3 ** j) ** a * W3 ** (m * b)
                            tot += ch[qa[a]] * psi.conjugate()
                    vec.append(int(round((tot / (6 * nb)).real)))
                mult[(k, n, m)] = vec
    want = {"2_s": [0, 1, 1], "2_s'": [0, 1, 1], "4_s": [2, 1, 1]}
    hom = all(mult[(k, n, 0)] == want[n] for k in (3, 4, 5) for n in want)
    hom = hom and all(mult[(5, n, m)] == [0, 0, 0] for n in want for m in (1, 2))
    print("  onto A_4: %s; onto S_4: %s (pairs (C, sigma) extending, at mod 27, 81, 243); character norms %s; Hom "
          "vectors %s" % (a4, s4, norms, {"%d %s m=%d" % key: v for key, v in mult.items()}), flush=True)
    ok = a4 == [0, 0, 0] and all(x > 0 for x in s4) and irr and hom
    say("M2 no G_k -> A_4 onto at k = 3, 4, 5 %s, G_k -> S_4 onto %s, 2_s, 2_s', 4_s irreducible %s, Hom vectors "
        "[0,1,1], [0,1,1], [2,1,1] at m = 0 and 0 at m != 0 %s: %s" % (a4 == [0, 0, 0], all(x > 0 for x in s4), irr,
                                                                       hom, bool(ok)))
    return bool(ok)


# ---------------------------------------------------------------- the bundles
class Bundle:
    """sections over O for tilde_psi_{j,m}; monomial operators as (target, sign, w-power)."""

    def __init__(self, tw, O2, j, m, k):
        self.tw, self.O2, self.j, self.m, self.k = tw, O2, j, m, k
        Mm = tw["M"]
        pts = tw["pts"]
        self.iC, self.iS, self.iM = O2.idx(QC), O2.idx(QS), O2.idx(QM)
        self.qg = {"C": self.iC, "Ci": O2.inv[self.iC], "s": self.iS}
        nb = 3 if k == 5 else 1
        # H (permutation parts): labels (a0, b), a0 in 0..2
        self.H = [((a, b), KSEQ * b + ["C"] * a) for b in range(nb) for a in range(3)]
        base = None
        for v in pts:
            if len({act(sq, v, Mm) for _, sq in self.H}) == len(self.H):
                base = v
                break
        assert base is not None
        self.base = base
        n = len(pts)
        T = []
        for _, sq in self.H:
            row = [None] * n
            row[0] = act(sq, base, Mm)
            for p in range(1, n):
                row[p] = BASIC[tw["via"][p]](row[tw["par"][p]], Mm)
            T.append(row)
        self.T = T
        self.lookup = [dict() for _ in range(n)]
        for i in range(len(self.H)):
            for p, y in enumerate(T[i]):
                self.lookup[p][y] = i
        self.e0 = [lab for lab, _ in self.H].index((0, 0))
        # tau_p: the quaternion of the lifted tree element
        tau = [O2.one] * n
        par = [0] * n
        for p in range(1, n):
            tau[p] = int(O2.mul[self.qg[tw["via"][p]], tau[tw["par"][p]]])
            par[p] = 1 - par[tw["par"][p]] if tw["via"][p] == "s" else par[tw["par"][p]]
        self.tau = tau
        self.parity = np.array(par, dtype=np.int64)
        # Q_C^a for a = 0..5
        self.qa = [O2.one]
        for a in range(1, 6):
            self.qa.append(int(O2.mul[self.iC, self.qa[-1]]))

    def h_phase(self, q_pt, i, quat):
        """the H element (perm label i, quaternion quat) -> (sign, w-power) of tilde_psi."""
        a0, b = self.H[i][0]
        if quat == self.qa[a0]:
            a = a0
        elif quat == self.qa[a0 + 3]:
            a = a0 + 3
        else:
            raise AssertionError("not in tilde_H")
        return (-1) ** a, (self.j * a + self.m * b) % 3

    def op(self, g):
        """the operator of a basic tilde generator g in C, Ci, s."""
        tw, O2 = self.tw, self.O2
        Mm = tw["M"]
        n = len(tw["pts"])
        tgt = np.zeros(n, dtype=np.int64)
        sgn = np.zeros(n, dtype=np.int64)
        tpw = np.zeros(n, dtype=np.int64)
        qg = self.qg[g]
        for p in range(n):
            q = int(tw["P"][g][p])
            y = BASIC[g](self.T[self.e0][p], Mm)
            i = self.lookup[q][y]
            quat = int(O2.mul[O2.inv[self.tau[q]], O2.mul[qg, self.tau[p]]])
            s, t = self.h_phase(q, i, quat)
            tgt[p], sgn[p], tpw[p] = q, s, t
        return (tgt, sgn, tpw)

    def mirror(self):
        tw, O2 = self.tw, self.O2
        Mm = tw["M"]
        n = len(tw["pts"])
        Mb = M_(self.base, Mm)
        TM = [None] * n
        TM[0] = Mb
        for p in range(1, n):
            TM[p] = BASIC[tw["via"][p]](TM[tw["par"][p]], Mm)
        tgt = np.zeros(n, dtype=np.int64)
        val = np.zeros(n, dtype=complex)
        for p in range(n):
            q = int(tw["P"]["M"][p])
            y = M_(TM[p], Mm)
            i = self.lookup[q][y]
            quat = int(O2.mul[O2.inv[self.tau[q]], O2.mul[O2.mul[self.iM, self.tau[p]], O2.inv[self.iM]]])
            s, t = self.h_phase(q, i, quat)
            tgt[p], val[p] = q, s * W3 ** t
        return tgt, val


def compose(B, A):
    """the monomial B after A."""
    ta, sa, pa = A
    tb, sb, pb = B
    return (tb[ta], sb[ta] * sa, (pb[ta] + pa) % 3)


def minv(A):
    t, s, p = A
    n = len(t)
    ti, si, pi = np.zeros(n, dtype=np.int64), np.zeros(n, dtype=np.int64), np.zeros(n, dtype=np.int64)
    ti[t] = np.arange(n)
    si[t] = s
    pi[t] = (-p) % 3
    return (ti, si, pi)


def mneg(A):
    return (A[0], -A[1], A[2])


def mpow(A, e):
    n = len(A[0])
    out = (np.arange(n), np.ones(n, dtype=np.int64), np.zeros(n, dtype=np.int64))
    for _ in range(e):
        out = compose(A, out)
    return out


def msparse(A):
    t, s, p = A
    n = len(t)
    return sps.csr_matrix((s * W3 ** p, (t, np.arange(n))), shape=(n, n))


def exact_traces(summands, Chat, rmax):
    """Tr(Chat^a X^r) for a = 0, 1, 2, r = 0..rmax-1, X = the sum of the monomial summands, exact in Z[w]."""
    n = len(Chat[0])
    Wt = []
    for t in range(3):
        rows, cols, vals = [], [], []
        for (tg, sg, pw) in summands:
            mask = pw == t
            rows.append(tg[mask])
            cols.append(np.nonzero(mask)[0])
            vals.append(sg[mask])
        Wt.append(sps.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n)))
    Cp = [mpow(Chat, a) for a in range(3)]
    tr = [[np.zeros(3, dtype=object) for _ in range(rmax)] for _ in range(3)]
    for a in range(3):
        for r in range(rmax):
            tr[a][r] = np.zeros(3, dtype=object)
    block = 972
    for b0 in range(0, n, block):
        b1 = min(n, b0 + block)
        cols = np.arange(b0, b1)
        V = [np.zeros((n, b1 - b0), dtype=np.int64) for _ in range(3)]
        V[0][cols, cols - b0] = 1
        for r in range(rmax):
            for a in range(3):
                # Tr(Chat^a V)[cols]: (Chat^a V)[p, p] = sum_x Chat^a[p, x] V[x, p]; Chat^a e_x = s w^t e_tgt(x)
                tg, sg, pw = Cp[a]
                pinv = np.empty(n, dtype=np.int64)
                pinv[tg] = np.arange(n)
                src = pinv[cols]                         # x with tgt(x) = p
                s_, t_ = sg[src], pw[src]
                for c in range(3):
                    vals = V[c][src, cols - b0] * s_
                    for t in range(3):
                        tr[a][r][(c + t) % 3] += int(vals[t_ == t].sum())
            V = [sum(Wt[t] @ V[(s - t) % 3] for t in range(3)) for s in range(3)]
    return tr


def zw_to_c(v):
    """c0 + c1 w + c2 w^2 -> (real, imaginary / sqrt 3) as Fractions"""
    c0, c1, c2 = (Fraction(int(x)) for x in v)
    return (c0 - (c1 + c2) / 2, (c1 - c2) / 2)


def sector_traces(tr, rmax):
    """Tr_q(X^r) = (1/3) sum_a w^(-q a) Tr(Chat^a X^r), as (real, imag/sqrt3) Fractions."""
    out = {q: [] for q in range(3)}
    for r in range(rmax):
        zs = [zw_to_c(tr[a][r]) for a in range(3)]
        for q in range(3):
            re, im = Fraction(0), Fraction(0)
            for a in range(3):
                ang = (-q * a) % 3                        # w^ang = (cos, sin) = (-1/2, +-sqrt3/2) or 1
                x, y = zs[a]                              # x + i sqrt3 y
                if ang == 0:
                    cr, ci = Fraction(1), Fraction(0)     # w^0 = 1
                elif ang == 1:
                    cr, ci = Fraction(-1, 2), Fraction(1, 2)   # w = -1/2 + i sqrt3/2
                else:
                    cr, ci = Fraction(-1, 2), Fraction(-1, 2)
                # (cr + i sqrt3 ci)(x + i sqrt3 y) = (cr x - 3 ci y) + i sqrt3 (cr y + ci x)
                re += cr * x - 3 * ci * y
                im += cr * y + ci * x
            out[q].append((re / 3, im / 3))
    return out


def d_traces(st, rmax):
    """Tr_q(D^r) from Tr_q(A^r), D = i A: i^r times; each must come out rational."""
    out = {}
    for q in range(3):
        v = []
        for r in range(rmax):
            re, im = st[q][r]
            if r % 2 == 0:
                assert im == 0, "Tr_q(A^r) not real at even r"
                v.append(re * (-1) ** (r // 2))
            else:
                assert re == 0 and im == 0, "Tr_q(A^r) nonzero at odd r"
                v.append(Fraction(0))
        out[q] = v
    return out


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


# ---------------------------------------------------------------- per-bundle work
def build(tw, O2, j, m, k):
    b = Bundle(tw, O2, j, m, k)
    Cm = b.op("C")
    Sm = b.op("s")
    Ci = minv(Cm)
    Si = minv(Sm)
    conjs_s = [compose(mpow(Cm, a), compose(Sm, mpow(Ci, a))) for a in range(3)]          # C^a sigma C^-a
    Rt = compose(Sm, Cm)                                                                   # sigma C: C first
    Rti = minv(Rt)
    conjs_r = [compose(mpow(Cm, a), compose(Rt, mpow(Ci, a))) for a in range(3)]
    conjs_ri = [compose(mpow(Cm, a), compose(Rti, mpow(Ci, a))) for a in range(3)]
    Mg = mneg(compose(Sm, compose(Cm, compose(Sm, Ci))))                                   # -sigma C sigma C^-1
    Mgi = minv(Mg)
    conjs_g = [compose(mpow(Cm, a), compose(X, mpow(Ci, a))) for a in range(3) for X in (Mg, Mgi)]
    return b, Cm, Sm, conjs_s, conjs_r, conjs_ri, conjs_g


def float_checks(b, Cm, conjs_s, conjs_r, conjs_ri, conjs_g, plant3=False):
    n = len(Cm[0])
    Cs = msparse(Cm)
    A = sum(msparse(x) for x in conjs_s)
    D = 1j * A
    if plant3:
        D = D + 0.01 * sps.identity(n)                  # wrong on purpose (M3): D shifted
    Wp = sum(msparse(x) for x in conjs_r)
    W6 = Wp + Wp.conj().T
    Wch = -1j * (Wp - Wp.conj().T)
    Tc = sum(msparse(x) for x in conjs_g)
    Ch = -Cs
    P = []
    for q in range(3):
        Pq = sps.csr_matrix((n, n), dtype=complex)
        Ck = sps.identity(n, dtype=complex, format="csr")
        for kk in range(3):
            Pq = Pq + (W3 ** (-q * kk)) * Ck
            Ck = Ch @ Ck
        P.append(Pq / 3)
    I = sps.identity(n, dtype=complex, format="csr")

    def z(X):
        X = X.tocsr()
        return X.nnz == 0 or abs(X).max() < TOL
    G = sps.diags(1.0 - 2.0 * b.parity).tocsr()
    r3 = math.sqrt(3)
    c = {
        "D Hermitian": z(D - D.conj().T), "[D, C] = 0": z(D @ Cs - Cs @ D),
        "W_+ = -i D C": z(Wp - (-1j) * D @ Cs), "[W_6, W_ch] = 0": z(W6 @ Wch - Wch @ W6),
        "P_0 W_6 = 0": z(P[0] @ W6), "P_1 W_6 = -sqrt3 P_1 D": z(P[1] @ W6 + r3 * P[1] @ D),
        "P_2 W_6 = +sqrt3 P_2 D": z(P[2] @ W6 - r3 * P[2] @ D), "P_0 W_ch = 2 P_0 D": z(P[0] @ Wch - 2 * P[0] @ D),
        "P_1 W_ch = -P_1 D": z(P[1] @ Wch + P[1] @ D), "P_2 W_ch = -P_2 D": z(P[2] @ Wch + P[2] @ D),
        "D^2 = 3 + T_cat": z(D @ D - 3 * I - Tc), "W_6^2 + W_ch^2 = 4 D^2": z(W6 @ W6 + Wch @ Wch - 4 * D @ D),
    }
    g = {"[Gamma, C] = 0": z(G @ Cs - Cs @ G), "{Gamma, D} = 0": z(G @ D + D @ G),
         "{Gamma, W_6} = 0": z(G @ W6 + W6 @ G), "{Gamma, W_ch} = 0": z(G @ Wch + Wch @ G)}
    return c, g, D, P, G, Ch


def sector_compress(D, Chm, q):
    """D compressed to Chat = w^q: Chm is the monomial (tgt, sign, wpow) of Chat."""
    tc, sc, pc = Chm
    n = len(tc)
    seen = np.zeros(n, dtype=bool)
    cols = []
    for p in range(n):
        if seen[p]:
            continue
        cyc = [p]
        seen[p] = True
        while tc[cyc[-1]] != p:
            cyc.append(int(tc[cyc[-1]]))
            seen[cyc[-1]] = True
        v, cur, ph = {}, p, 1 + 0j
        for a in range(3):
            v[cur] = v.get(cur, 0) + (W3 ** (-q * a)) * ph
            ph = ph * sc[cur] * W3 ** pc[cur]
            cur = int(tc[cur])
        nrm = math.sqrt(sum(abs(x) ** 2 for x in v.values()))
        if nrm > 1e-9:
            cols.append({kk: x / nrm for kk, x in v.items()})
    r = [kk for i, col in enumerate(cols) for kk in col]
    c_ = [i for i, col in enumerate(cols) for kk in col]
    d = [x for col in cols for x in col.values()]
    Q = sps.csr_matrix((d, (r, c_)), shape=(n, len(cols)))
    A = (Q.conj().T @ D @ Q).toarray()
    return (A + A.conj().T) / 2, Q


def unmatched(a, b, tol=1e-8):
    i = j = 0
    la, lb = [], []
    while i < len(a) and j < len(b):
        if abs(a[i] - b[j]) < tol:
            i += 1
            j += 1
        elif a[i] < b[j]:
            la.append(a[i])
            i += 1
        else:
            lb.append(b[j])
            j += 1
    return la + list(a[i:]), lb + list(b[j:])


def roots_of(coeffs):
    return sorted(np.roots(coeffs).real)


def same(xs, ys, tol=1e-8):
    return len(xs) == len(ys) and all(abs(x - y) < tol for x, y in zip(sorted(xs), sorted(ys)))


# ---------------------------------------------------------------- M3's spinor part
def spinor_part(O2):
    iC, iS = O2.idx(QC), O2.idx(QS)
    qc, qs = O2.el[iC], O2.el[iS]
    U2c, U2s = su2(qc), su2(qs)
    D2 = 1j * sum(np.linalg.matrix_power(U2c, a) @ U2s @ np.linalg.matrix_power(np.linalg.inv(U2c), a)
                  for a in range(3))
    e2 = sorted(np.linalg.eigvalsh((D2 + D2.conj().T) / 2))
    Bm = np.array([[1, -1, 0], [1, 1, -2]], dtype=float).T
    Bm = Bm / np.linalg.norm(Bm, axis=0)

    def Emat(q):
        p = axis_perm(q)
        Pm = np.zeros((3, 3))
        for c in range(3):
            Pm[p[c], c] = 1
        return Bm.T @ Pm @ Bm
    U4c, U4s = np.kron(U2c, Emat(qc)), np.kron(U2s, Emat(qs))
    D4 = 1j * sum(np.linalg.matrix_power(U4c, a) @ U4s @ np.linalg.matrix_power(np.linalg.inv(U4c), a)
                  for a in range(3))
    ev, V = np.linalg.eig(U4c)
    out = {}
    for q, lam in ((0, -1), (1, -W3), (2, -W3 ** 2)):
        cols = V[:, np.abs(ev - lam) < 1e-8]
        Qo, _ = np.linalg.qr(cols)
        A = Qo.conj().T @ D4 @ Qo
        out[q] = sorted(np.linalg.eigvalsh((A + A.conj().T) / 2))
    ok = same(e2, [-math.sqrt(6), math.sqrt(6)]) and same(out[0], [-math.sqrt(3), math.sqrt(3)])
    ok = ok and same(out[1], [0]) and same(out[2], [0])
    print("  spinors: D on 2_s %s; on 4_s by sector %s" % ([round(x, 9) for x in e2],
                                                           {q: [round(x, 9) for x in v] for q, v in out.items()}),
          flush=True)
    return ok


# ---------------------------------------------------------------- the main run
def main():
    O2 = TwoO([QS, QC])
    towers = {k: tower(k) for k in (3, 4, 5)}
    # K_k as two-point images: elements g with quaternion +1 in tilde_G
    tg = [("C", O2.idx(QC)), ("Ci", O2.inv[O2.idx(QC)]), ("s", O2.idx(QS))]
    res = {}
    res["M1"] = m1_checks(towers)
    res["M2"] = m2_checks(towers, O2, None)
    # bipartite
    bip = []
    for k in (3, 4, 5):
        tw = towers[k]
        flips = {"s": 1, "C": 1, "Ci": 1} if "M4" in PLANT else {"s": 1, "C": 0, "Ci": 0}   # wrong on purpose (M4)
        par = [0] * len(tw["pts"])
        for p in range(1, len(par)):
            par[p] = (par[tw["par"][p]] + flips[tw["via"][p]]) % 2
        cons = all(par[int(tw["P"]["C"][p])] == (par[p] + flips["C"]) % 2 and
                   par[int(tw["P"]["s"][p])] == (par[p] + flips["s"]) % 2 for p in range(len(par)))
        cons = cons and all(par[int(tw["P"]["C"][p])] == par[p] for p in range(len(par)))
        bip.append((cons, par.count(0), par.count(1)))
    print("  bipartite (consistent, even, odd): %s" % bip, flush=True)
    bip_ok = [b for b in bip] == [(True, 36, 36), (True, 324, 324), (True, 2916, 2916)]
    m3_ok, m4_ok, m5_ok = True, bip_ok, True
    m3_ok = m3_ok and spinor_part(O2)
    traces = {}
    m6 = None
    chi_ok = True
    # chi_1 on tilde_G
    for k in (3, 4, 5):
        seen, order = cover(towers[k], O2, tg)
        P = towers[k]["P"]
        chi = [None] * len(order)
        chi[0] = 0
        ok = True
        delta = {"C": 1, "Ci": 2, "s": 0}
        if "M5" in PLANT:
            delta = {"C": 1, "Ci": 2, "s": 1}            # wrong on purpose (M5): chi_1(sigma) = w
        for i, (x, y, q) in enumerate(order):
            for g, qg in tg:
                jx = seen[(int(P[g][x]), int(P[g][y]), int(O2.mul[qg, q]))]
                v = (chi[i] + delta[g]) % 3
                if chi[jx] is None:
                    chi[jx] = v
                elif chi[jx] != v:
                    ok = False
        kp = None
        if ok and k == 5:
            tw = towers[5]
            kp = chi[seen[(0, tw["idx"][(165, 84, 6)], O2.one)]]
            ok = ok and kp == 0
        chi_ok = chi_ok and ok
        print("  mod %d: chi_1 defined %s%s" % (3 ** k, ok, "" if k < 5 else ", chi_1(tilde_K_p) = w^%s" % kp),
              flush=True)
    for k in (3, 4, 5):
        tw = towers[k]
        labels = [(j, 0) for j in range(3)] if k < 5 else [(j, m) for j in range(3) for m in range(3)]
        for j, m in labels:
            jj = j
            b, Cm, Sm, cs, cr, cri, cg = build(tw, O2, jj, m, k)
            c, g, D, P, G, Ch = float_checks(b, Cm, cs, cr, cri, cg, plant3=("M3" in PLANT))
            m3_ok = m3_ok and all(c.values())
            m4_ok = m4_ok and all(g.values())
            Chm = mneg(Cm)
            # Tr_q(Gamma), exact: Tr(Chat^a Gamma) = sum over fixed points of Chat^a of entry * Gamma
            gam = 1 - 2 * b.parity
            trg = []
            for a in range(3):
                tg_, sg_, pw_ = mpow(Chm, a)
                fx = np.nonzero(tg_ == np.arange(len(tg_)))[0]
                v = np.zeros(3, dtype=object)
                for p in fx:
                    v[pw_[p]] += int(sg_[p] * gam[p])
                trg.append(v)
            tq = sector_traces([[trg[a]] for a in range(3)], 1)
            trq = [tq[q][0] for q in range(3)]
            assert all(im == 0 for _, im in trq)
            gvec = [int(re) for re, _ in trq]
            want = [-1, -1, -1]
            want[j] = 2
            line = "  mod %d tilde_B_{%d,%d}: identities %s; Gamma %s; Tr_q(Gamma) %s" % (
                3 ** k, j, m, all(c.values()), all(g.values()), gvec)
            if m == 0:
                m4_ok = m4_ok and gvec == want
                # mirror
                tgM, valM = b.mirror()
                n = len(tgM)
                U = sps.csr_matrix((valM, (tgM, np.arange(n))), shape=(n, n))
                T2 = U @ U.conj()
                tsq = abs(T2 - sps.identity(n)).max() < TOL
                tcom = abs(U @ D.conj() - D @ U).max() < TOL
                tsec = all(abs(U @ P[q].conj() - P[q] @ U).max() < TOL for q in range(3))
                m4_ok = m4_ok and tsq and tcom and tsec
                line += "; T^2 = +I %s, [T, D] = 0 %s, T keeps sectors %s" % (tsq, tcom, tsec)
            if k < 5:
                ind = []
                for q in range(3):
                    Aq, Q = sector_compress(D, Chm, q)
                    ev, V = np.linalg.eigh(Aq)
                    K = V[:, np.abs(ev) < 1e-8]
                    Gq = (Q.conj().T @ G @ Q).toarray()
                    ind.append(int(round(np.trace(K.conj().T @ Gq @ K).real)) if K.shape[1] else 0)
                m4_ok = m4_ok and ind == gvec
                line += "; ind(D|_q) %s" % ind
            # exact traces of D (r = 0..6, or 0..10 for (0,1), (0,2) at 243) and of W_6 (r = 0..6) where needed
            rmax = 11 if (k == 5 and (j, m) in ((0, 1), (0, 2))) else 7
            trA = exact_traces(cs, Chm, rmax)
            Dq = d_traces(sector_traces(trA, rmax), rmax)
            traces[(k, j, m)] = Dq
            dvec = [Dq[1][r] - Dq[2][r] for r in range(rmax)]
            line += "; Delta(D) %s" % show(dvec)
            if (j, m) == (1, 0):
                trW = exact_traces(cr + cri, Chm, 7)
                Wq = sector_traces(trW, 7)
                assert all(im == 0 for q in range(3) for _, im in Wq[q])
                wvec = [Wq[1][r][0] - Wq[2][r][0] for r in range(7)]
                traces[("W", k)] = wvec
                line += "; Delta(W_6) %s" % show(wvec)
            print(line, flush=True)
            if k == 5 and (j, m) == (0, 1):
                A1, _ = sector_compress(D, Chm, 1)
                A2, _ = sector_compress(D, Chm, 2)
                e1, e2 = np.linalg.eigvalsh(A1), np.linalg.eigvalsh(A2)
                u1, u2 = unmatched(sorted(e1), sorted(e2))
                kz1 = sum(1 for x in e1 if abs(x) < 1e-8)
                kz2 = sum(1 for x in e2 if abs(x) < 1e-8)
                m6 = (len(e1), len(e2), u1, u2, kz1, kz2)
    # M4's mirror algebra: phi on the generators and M K_p M = K_p^-1
    tw5 = towers[5]
    mk = M_(act(KSEQ, M_((3, 3, 6), 243), 243), 243)
    kk2 = act(KSEQ + KSEQ, (3, 3, 6), 243)
    iC, iS, iM = O2.idx(QC), O2.idx(QS), O2.idx(QM)
    phiC = O2.mul[O2.mul[iM, iC], O2.inv[iM]] == O2.inv[iC]
    phiS = O2.mul[O2.mul[iM, iS], O2.inv[iM]] == O2.mul[O2.mone, iS]
    mirror_alg = mk == kk2 and phiC and phiS
    print("  mirror: M K_p M (3,3,6) = %s, K_p^2 (3,3,6) = %s; phi(tilde_C) = tilde_C^-1 %s, phi(tilde_sigma) = "
          "z tilde_sigma %s" % (mk, kk2, phiC, phiS), flush=True)
    m4_ok = bool(m4_ok and mirror_alg)
    res["M3"] = bool(m3_ok)
    say("M3 the single-tick identities on all fifteen bundles and the spinor spectra (+-sqrt6 on 2_s; +-sqrt3, 0, 0 "
        "on 4_s): %s" % res["M3"])
    res["M4"] = m4_ok
    say("M4 bipartite %s; Gamma graded; Tr_q(Gamma) = [2, -1, -1] at q = j; ind = Tr_q(Gamma) at 27, 81; the mirror "
        "T^2 = +I, [T, D] = 0, sectors kept: %s" % ([b[1:] for b in bip], m4_ok))
    # M5
    flow = chi_ok
    for k in (3, 4, 5):
        ms = [0] if k < 5 else [0, 1, 2]
        for m in ms:
            for j in range(3):
                a, bq = traces[(k, (j + 1) % 3, m)], traces[(k, j, m)]
                for q in range(3):
                    flow = flow and a[q][:7] == bq[(q - 1) % 3][:7]

    def dv(k, j, m, rr=7):
        t = traces[(k, j, m)]
        return [t[1][r] - t[2][r] for r in range(rr)]
    mk_ = [3, 0, 18, 0, 90, 0, 486]
    ok5 = all(dv(k, 1, 0) == mk_ for k in (3, 4, 5))
    ok5 = ok5 and all(traces[("W", k)] == [3, 0, 54, 0, 810, 0, 13122] for k in (3, 4, 5))
    ok5 = ok5 and all(dv(5, (-j) % 3, (-m) % 3) == [-x for x in dv(5, j, m)] for j in range(3) for m in range(3))
    ok5 = ok5 and dv(5, 0, 1) == [0, 0, 0, 0, -36, 0, -432] and dv(5, 1, 1) == [3, 0, 18, 0, 162, 0, 1350]
    ok5 = ok5 and dv(5, 1, 2) == [3, 0, 18, 0, 126, 0, 918]
    cs_ = dv(5, 0, 2, 11)
    ok5 = ok5 and cs_ == [0, 0, 0, 0, 36, 0, 432, 0, 4068, 0, 34560]
    print("  (information) Delta(D) on tilde_B_0: %s; C_spin read as Delta(tilde_B_{0,2}), r = 0..10: %s"
          % ([show(dv(k, 0, 0)) for k in (3, 4, 5)], show(cs_)), flush=True)
    res["M5"] = bool(ok5 and flow)
    say("M5 chi_1 exists with chi_1(tilde_K_p) = 1 and the Z_3 flow holds on Tr_q(D^r) %s; the marker, W_6's, the "
        "duality, the three printed vectors and C_spin to r = 10: %s" % (bool(flow), res["M5"]))
    # M6
    d1, d2, u1, u2, kz1, kz2 = m6
    f1 = [1, 0, -6, 0, 7] if "M6" in PLANT else [1, 0, -6, 0, 6]     # wrong on purpose (M6): 6 -> 7
    r1 = sorted(roots_of(f1) * 2)                                     # (x^4 - 6x^2 + 6)^2
    r2 = sorted([0.0, 0.0] + roots_of([1, 0, -3]) + roots_of([1, 0, -9, 0, 12]))
    mom1, mom2 = sum(x ** 4 for x in u1), sum(x ** 4 for x in u2)
    ok6 = d1 == 1943 and d2 == 1943 and len(u1) == 8 and len(u2) == 8 and same(u1, r1) and same(u2, r2)
    ok6 = ok6 and abs(mom1 - 96) < 1e-6 and abs(mom2 - 132) < 1e-6
    kap = Fraction(round(mom1) - round(mom2), round(mom1) + round(mom2))
    ok6 = ok6 and kap == Fraction(-3, 19)
    print("  (information) tilde_B_{0,1}: zero modes q = 1: %d, q = 2: %d" % (kz1, kz2), flush=True)
    res["M6"] = bool(ok6)
    say("M6 tilde_B_{0,1}: sectors %d, %d; unmatched %d vs %d, the two polynomials' roots %s; moments %.6f, %.6f; "
        "kappa_spin = %s: %s" % (d1, d2, len(u1), len(u2), same(u1, r1) and same(u2, r2), mom1, mom2, kap, res["M6"]))
    if PLANT:
        caught = all(not res[p] for p in PLANT)
        print("CONTROL: plants %s; each planted check fails: %s (results %s)" % (sorted(PLANT), caught, res))
        return 1 if caught else 0
    say("VERDICT: the card holds where this seat checks it (M1-M6): %s; %s" % (all(res.values()), res))
    return 0


if __name__ == "__main__":
    sys.exit(main())
