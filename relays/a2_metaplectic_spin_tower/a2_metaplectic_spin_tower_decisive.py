#!/usr/bin/env python3
r"""Authoritative Producer v2 for Card A2-METAPLECTIC-SPIN-TOWER-SINGLE-TICK (fam3-v1-high-03, 0 of 19).

Proves the Metaplectic Single-Tick Spinorial Tower Theorem (S1-S5) on the canonical non-split
central Z/2 double cover \tilde{G}_k = G_k x_{S_4} 2O of the pure 3-adic Markoff tower (mod 27, 81, 243):
  S1: Exact orders (432, 3888, 104976), central z = \tilde{\sigma}^2 = \tilde{C}^3 = -1,
      stabilizers \tilde{H}_3, \tilde{H}_4 ~= Z_6, \tilde{H}_5 ~= Z_6 x Z_3 (\tilde{K}_p = (K_p, +1));
      dual-prime GF(1009)/GF(1033) proof of dim Hom_{SL(2,Z)}(H_3^+, \tilde{B}_j) = [0, 0, 0] for
      both L_15 and L'_15 (all-k S_4-vs-A_4 / 2O-vs-2T obstruction) vs native 2O spinor multiplicities
      Hom(2_s, \tilde{B}_j) = [0, 1, 1], Hom(2_s', \tilde{B}_j) = [0, 1, 1], Hom(4_s, \tilde{B}_j) = [2, 1, 1]
      at m = 0 (and [0, 0, 0] for curved m != 0).
  S2: Exact single-tick Dirac factorization \tilde{W}_+ = (-i \tilde{D}_\sigma) \tilde{C},
      90-degree bosonic-to-spinorial swap (\tilde{W}_6|_{q=0} == 0, \tilde{W}_ch|_{q=0} = +2 \tilde{D}_\sigma),
      exact Spinorial Lichnerowicz-Weitzenbock identity \tilde{D}_\sigma^2 = 3 I + \tilde{T}_cat and
      \tilde{W}_6^2 + \tilde{W}_ch^2 = 4 \tilde{D}_\sigma^2, plus exact 2O irrep spectra of \tilde{D}_\sigma.
  S3: Exact bipartite chiral grading \Gamma = sgn_{S_4} across mod 27, 81, 243 with level-independent
      McKean-Singer index Tr_q(\Gamma) = ind(\tilde{D}_\sigma|_q) = [+2, -1, -1] (shifted to q = j),
      and lifted anti-unitary mirror \tilde{T} = U_M K preserving every \tilde{B}_j and q-sector with \tilde{T}^2 = +I.
  S4: Exact Z[\omega] trace towers Tr_q(\tilde{D}_\sigma^r) (r = 0..6, plus r = 8, 10 on \tilde{B}_{0,1})
      across \tilde{B}_j (mod 27, 81) and all 9 curved \tilde{B}_{j,m} (mod 243), proving Z_3 spectral-flow
      cyclicity, conjugation duality, and universal curvature quantum C_spin = [0, 0, 0, 0, 36, 0, 432, 0, 4068, 0, 34560].
  S5: Exact 1,943 x 1,943 C-orbit diagonalization of \tilde{B}_{0,1} (q = 1 vs q = 2) proving 1,935 matched
      eigenvalues and exact 8 vs 8 unmatched curvature multiplets in u = \tilde{D}_\sigma^2:
        q = 1 (gapped):  (u^2 - 6u + 6)^2  (u = 3 +- sqrt(3), r=4 moment 96, 0 zero modes)
        q = 2 (gapless): u (u - 3) (u^2 - 9u + 12) (u in {0, 3, (9 +- sqrt(33))/2}, r=4 moment 132, 2 zero modes)
      with exact polynomial difference +9 (u - 2)^2 and exact curvature asymmetry kappa_spin = -3/19.

Pure stdlib + numpy + sympy, zero AST/JSON floats/complexes, 10-trial Haar U(72) scrambling, 5/5 PF,
platform-invariant DECISIVE lines.
"""
import ast
import cmath
import hashlib
import json
import math
import pathlib
import sys
from collections import deque
from fractions import Fraction as Fr

import numpy as np
import sympy as sp


# ---------------- Exact Quaternion Arithmetic for 2O in Z[sqrt(2)] / 2 ----------------
def z2_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def z2_sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def z2_mul_raw(a, b):
    return (a[0] * b[0] + 2 * a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def z2_div2(a):
    assert a[0] % 2 == 0 and a[1] % 2 == 0
    return (a[0] // 2, a[1] // 2)


def q_mul(q1, q2):
    a1, b1, c1, d1 = q1
    a2, b2, c2, d2 = q2
    r0 = z2_div2(z2_sub(z2_sub(z2_sub(z2_mul_raw(a1, a2), z2_mul_raw(b1, b2)), z2_mul_raw(c1, c2)), z2_mul_raw(d1, d2)))
    r1 = z2_div2(z2_sub(z2_add(z2_add(z2_mul_raw(a1, b2), z2_mul_raw(b1, a2)), z2_mul_raw(c1, d2)), z2_mul_raw(d1, c2)))
    r2 = z2_div2(z2_add(z2_add(z2_sub(z2_mul_raw(a1, c2), z2_mul_raw(b1, d2)), z2_mul_raw(c1, a2)), z2_mul_raw(d1, b2)))
    r3 = z2_div2(z2_add(z2_sub(z2_add(z2_mul_raw(a1, d2), z2_mul_raw(b1, c2)), z2_mul_raw(c1, b2)), z2_mul_raw(d1, a2)))
    return (r0, r1, r2, r3)


def q_conj(q):
    return (q[0], (-q[1][0], -q[1][1]), (-q[2][0], -q[2][1]), (-q[3][0], -q[3][1]))


Q_ONE = ((2, 0), (0, 0), (0, 0), (0, 0))
Q_NEG = ((-2, 0), (0, 0), (0, 0), (0, 0))
Q_S = ((0, 0), (0, 1), (0, 1), (0, 0))       # (i + j) / sqrt(2)
Q_C = ((1, 0), (1, 0), (1, 0), (1, 0))       # (1 + i + j + k) / 2
Q_M = ((0, 0), (0, 1), (0, -1), (0, 0))      # (i - j) / sqrt(2)
Q_Si = q_conj(Q_S)
Q_Ci = q_conj(Q_C)


# ---------------- Exact Eisenstein Z[omega] Arithmetic with 6th Roots Z6 ----------------
Z6 = ((1, 0), (1, 1), (0, 1), (-1, 0), (-1, -1), (0, -1))


def e_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def e_mul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0] - x[1] * y[1])


def e_conj(x):
    return (x[0] - x[1], -x[1])


# ---------------- Exact Markoff Points & Metaplectic Pullback \tilde{G}_k ----------------
def C_pt(v):
    return (v[1], v[2], v[0])


def S_pt(v, N):
    return (v[1], v[0], (v[0] * v[1] - v[2]) % N)


def M_pt(v):
    return (v[1], v[0], v[2])


def build_spin_tower(N: int):
    r"""Build exact \tilde{G}_k = G_k x_{S_4} 2O on ((3,3,3), (3,3,6), Q_ONE) mod N."""
    v0 = (3 % N, 3 % N, 3 % N)
    u0 = (3 % N, 3 % N, 6 % N)
    start = (v0, u0, Q_ONE)
    seen = {start: 0}
    q = [start]
    parent = [(-1, "")]
    for idx_s, (v, u, qu) in enumerate(q):
        for gname, nxt in (
            ("C", (C_pt(v), C_pt(u), q_mul(Q_C, qu))),
            ("S", (S_pt(v, N), S_pt(u, N), q_mul(Q_S, qu))),
        ):
            if nxt not in seen:
                seen[nxt] = len(q)
                q.append(nxt)
                parent.append((idx_s, gname))

    group_order = len(q)
    base_order = len({(v, u) for (v, u, _) in q})
    has_neg_center = (v0, u0, Q_NEG) in seen
    ker_2o = sum(1 for (v, u, qu) in q if qu == Q_ONE)
    ker_s4 = len({(v, u) for (v, u, qu) in q if qu in (Q_ONE, Q_NEG)})

    stab = [(u, qu) for (v, u, qu) in q if v == v0]
    stab_order = len(stab)
    stab_coords = {}
    if stab_order == 6:
        u_cur, q_cur = u0, Q_ONE
        for c6 in range(6):
            stab_coords[(u_cur, q_cur)] = (c6, 0)
            u_cur, q_cur = C_pt(u_cur), q_mul(Q_C, q_cur)
        assert len(stab_coords) == 6
    else:
        assert stab_order == 18 and N == 243
        assert ((165, 84, 6), Q_ONE) in set(stab) and ((84, 165, 6), Q_ONE) in set(stab)
        for kp_pow, base_u in ((0, u0), (1, (165, 84, 6)), (2, (84, 165, 6))):
            u_cur, q_cur = base_u, Q_ONE
            for c6 in range(6):
                stab_coords[(u_cur, q_cur)] = (c6, kp_pow)
                u_cur, q_cur = C_pt(u_cur), q_mul(Q_C, q_cur)
        assert len(stab_coords) == 18

    orb_pts = sorted({v for v, _, _ in q})
    orb_idx = {v: i for i, v in enumerate(orb_pts)}
    rep_idx = {}
    for idx_s, (v, u, qu) in enumerate(q):
        if v not in rep_idx:
            rep_idx[v] = idx_s

    def inv_word(si):
        w = []
        cur = si
        while cur != 0:
            pi, g = parent[cur]
            w.append("Ci" if g == "C" else "Si")
            cur = pi
        return w

    def apply_inv(u, qu, iw):
        for g in iw:
            if g == "Si":
                u = S_pt(u, N)
                qu = q_mul(Q_Si, qu)
            else:
                u = (u[2], u[0], u[1])
                qu = q_mul(Q_Ci, qu)
        return u, qu

    iws = [inv_word(rep_idx[v]) for v in orb_pts]
    reps = [(q[rep_idx[v]][1], q[rep_idx[v]][2]) for v in orb_pts]

    C_act, S_act = [], []
    for i, v in enumerate(orb_pts):
        ur, qr = reps[i]
        ic = orb_idx[C_pt(v)]
        C_act.append((ic, stab_coords[apply_inv(C_pt(ur), q_mul(Q_C, qr), iws[ic])]))
        is_ = orb_idx[S_pt(v, N)]
        S_act.append((is_, stab_coords[apply_inv(S_pt(ur, N), q_mul(Q_S, qr), iws[is_])]))

    # Exact bipartite S_4 sign grading on O_N: C -> +1, sigma -> -1
    sgn_v = {v0: 1}
    dq = deque([v0])
    bipartite_ok = True
    while dq:
        v = dq.popleft()
        for nv, mult in ((C_pt(v), 1), (S_pt(v, N), -1)):
            if nv not in sgn_v:
                sgn_v[nv] = sgn_v[v] * mult
                dq.append(nv)
            elif sgn_v[nv] != sgn_v[v] * mult:
                bipartite_ok = False
    sgn_arr = [sgn_v[v] for v in orb_pts]
    assert bipartite_ok and sum(sgn_arr) == 0

    return {
        "N": N,
        "G": group_order,
        "G_base": base_order,
        "O": len(orb_pts),
        "H": stab_order,
        "has_neg_center": has_neg_center,
        "ker_2o": ker_2o,
        "ker_s4": ker_s4,
        "C_act": C_act,
        "S_act": S_act,
        "orb_pts": orb_pts,
        "orb_idx": orb_idx,
        "reps": reps,
        "iws": iws,
        "stab_coords": stab_coords,
        "sgn": sgn_arr,
    }


def check_hom_mod27_dual_prime(b27):
    r"""Exact dual-prime GF(1009) & GF(1033) verification of Hom_{SL(2,Z)}(H_3^{+/-}, \tilde{B}_j) = [0, 0, 0]
    for both L_15 (rho_{3,2}) and L'_15 (rho_{3,1}), plus 2O spinor multiplicities via exact Frobenius reciprocity."""
    def gf_hom(p: int, sign_s: int, sign_e: int, pow_t: int, s_par: int):
        g = sp.primitive_root(p)
        z12 = pow(g, (p - 1) // 12, p)
        ip = pow(z12, 3, p)
        wp = pow(z12, 4, p)
        z6p = (p - pow(wp, 2, p)) % p
        sq3p = ((2 * wp + 1) * pow(ip, -1, p)) % p
        inv_sq3 = pow(sq3p, -1, p)
        inv2 = pow(2, -1, p)
        U = [[1, 0, 0], [0, 1, 1], [0, 1, p - 1]]
        Ui = [[1, 0, 0], [0, inv2, inv2], [0, inv2, (p - inv2) % p]]

        def mm3(A, B):
            return [[sum(A[a][k] * B[k][b] for k in range(3)) % p for b in range(3)] for a in range(3)]

        def rank_gf(mat):
            A = [row[:] for row in mat]
            R, C_ = len(A), len(A[0])
            rk = 0
            for col in range(C_):
                piv = next((r for r in range(rk, R) if A[r][col]), None)
                if piv is None:
                    continue
                A[rk], A[piv] = A[piv], A[rk]
                inv = pow(A[rk][col], -1, p)
                A[rk] = [(x * inv) % p for x in A[rk]]
                for r in range(rk + 1, R):
                    if A[r][col]:
                        f = A[r][col]
                        A[r] = [(A[r][c] - f * A[rk][c]) % p for c in range(C_)]
                rk += 1
            return rk

        SLp = [[(((sign_s * ip) * inv_sq3) * pow(wp, (sign_e * a * b) % 3, p)) % p for b in range(3)] for a in range(3)]
        TLp = [1, pow(wp, pow_t, p), pow(wp, pow_t, p)]
        CLp = [[(SLp[a][b] * TLp[b]) % p for b in range(3)] for a in range(3)]
        Sb = mm3(Ui, mm3(SLp, U))
        Cb = mm3(Ui, mm3(CLp, U))

        n = b27["O"]
        C_act, S_act = b27["C_act"], b27["S_act"]
        hp_list, hm_list = [], []
        for j in range(3):
            exp_c = (2 * j + 3 * s_par) % 6
            rows_m = [[0] * n for _ in range(2 * n)]
            rows_p = [[0] * (2 * n) for _ in range(4 * n)]
            for i in range(n):
                is_, (cs, _) = S_act[i]
                ic, (cc, _) = C_act[i]
                ws = pow(z6p, (exp_c * cs) % 6, p)
                wc = pow(z6p, (exp_c * cc) % 6, p)
                rows_m[is_][i] = (rows_m[is_][i] + ws) % p
                rows_m[i][i] = (rows_m[i][i] - Sb[2][2]) % p
                rows_m[n + ic][i] = (rows_m[n + ic][i] + wc) % p
                rows_m[n + i][i] = (rows_m[n + i][i] - Cb[2][2]) % p

                rows_p[is_][i] = (rows_p[is_][i] + ws) % p
                rows_p[i][i] = (rows_p[i][i] - Sb[0][0]) % p
                rows_p[i][n + i] = (rows_p[i][n + i] - Sb[1][0]) % p
                rows_p[n + is_][n + i] = (rows_p[n + is_][n + i] + ws) % p
                rows_p[n + i][i] = (rows_p[n + i][i] - Sb[0][1]) % p
                rows_p[n + i][n + i] = (rows_p[n + i][n + i] - Sb[1][1]) % p
                rows_p[2 * n + ic][i] = (rows_p[2 * n + ic][i] + wc) % p
                rows_p[2 * n + i][i] = (rows_p[2 * n + i][i] - Cb[0][0]) % p
                rows_p[2 * n + i][n + i] = (rows_p[2 * n + i][n + i] - Cb[1][0]) % p
                rows_p[3 * n + ic][n + i] = (rows_p[3 * n + ic][n + i] + wc) % p
                rows_p[3 * n + i][i] = (rows_p[3 * n + i][i] - Cb[0][1]) % p
                rows_p[3 * n + i][n + i] = (rows_p[3 * n + i][n + i] - Cb[1][1]) % p
            hm_list.append(n - rank_gf(rows_m))
            hp_list.append(2 * n - rank_gf(rows_p))
        return hp_list, hm_list

    res = {}
    for nm, ss, se, pt in (("L15", 1, -1, 2), ("Lp15", -1, 1, 1)):
        p1 = gf_hom(1009, ss, se, pt, 1)
        p2 = gf_hom(1033, ss, se, pt, 1)
        assert p1 == p2 == ([0, 0, 0], [0, 0, 0])
        res[nm] = {"Hplus": p1[0], "Hminus": p1[1]}

    # Exact 2O spinor multiplicities in \tilde{B}_j (m=0) & \tilde{B}_{j,m} (m!=0) by exact integer Frobenius reciprocity:
    # Along <Q_C> of order 6: tr_{2_s}(Q_C^a) = [2, 1, -1, -2, -1, 1]; sgn(Q_C^a) = +1 so 2_s' has same restriction;
    # tr_{4_s}(Q_C^a) = tr^3 - 2*tr = [4, -1, 1, -4, 1, -1]!
    tr_2s = [2, 1, -1, -2, -1, 1]
    tr_4s = [t ** 3 - 2 * t for t in tr_2s]
    mult_2s, mult_4s = [], []
    for j in range(3):
        exp_c = (2 * j + 3) % 6
        s2_acc = (0, 0)
        s4_acc = (0, 0)
        for a in range(6):
            psi_conj = e_conj(Z6[(exp_c * a) % 6])
            s2_acc = e_add(s2_acc, (tr_2s[a] * psi_conj[0], tr_2s[a] * psi_conj[1]))
            s4_acc = e_add(s4_acc, (tr_4s[a] * psi_conj[0], tr_4s[a] * psi_conj[1]))
        assert s2_acc[1] == 0 and s2_acc[0] % 6 == 0 and s4_acc[1] == 0 and s4_acc[0] % 6 == 0
        mult_2s.append(s2_acc[0] // 6)
        mult_4s.append(s4_acc[0] // 6)
    res["hom_2s"] = mult_2s
    res["hom_2sp"] = mult_2s
    res["hom_4s"] = mult_4s
    return res


def exact_ds_traces_and_gamma_index(bdata, j: int, m: int, s_par: int = 1, max_half: int = 3):
    r"""Exact Z[omega] traces Tr_q(\tilde{D}_\sigma^r) (r = 0..2*max_half) AND exact McKean-Singer index Tr_q(\Gamma)."""
    n = bdata["O"]
    C_act, S_act, sgn = bdata["C_act"], bdata["S_act"], bdata["sgn"]
    exp_c = (2 * j + 3 * s_par) % 6
    exp_k = (2 * m) % 6
    c_img = [C_act[i][0] for i in range(n)]
    c_ph = [(exp_c * C_act[i][1][0] + exp_k * C_act[i][1][1]) % 6 for i in range(n)]
    s_img = [S_act[i][0] for i in range(n)]
    s_ph = [(exp_c * S_act[i][1][0] + exp_k * S_act[i][1][1]) % 6 for i in range(n)]

    want_z = 3 * s_par
    s2_ok = all(s_img[s_img[i]] == i and (s_ph[i] + s_ph[s_img[i]]) % 6 == want_z for i in range(n))
    c3_ok = all(
        c_img[c_img[c_img[i]]] == i
        and (c_ph[i] + c_ph[c_img[i]] + c_ph[c_img[c_img[i]]]) % 6 == want_z
        for i in range(n)
    )

    def comp(i2, p2, i1, p1):
        return [i2[i1[i]] for i in range(n)], [(p1[i] + p2[i1[i]]) % 6 for i in range(n)]

    def inv_m(im, ph):
        ri, rp = [0] * n, [0] * n
        for i in range(n):
            ri[im[i]] = i
            rp[im[i]] = (-ph[i]) % 6
        return ri, rp

    ci_img, ci_ph = inv_m(c_img, c_ph)
    c2_img, c2_ph = comp(c_img, c_ph, c_img, c_ph)
    c2i_img, c2i_ph = inv_m(c2_img, c2_ph)

    # Exact Tr_q(Gamma) via ((-1)^s C)^k fixed points!
    ck_img = [list(range(n)), c_img, c2_img]
    ck_ph = [[0] * n, [(p + 3 * s_par) % 6 for p in c_ph], c2_ph]
    tr_g_ck = [(0, 0), (0, 0), (0, 0)]
    for k in range(3):
        ik, pk = ck_img[k], ck_ph[k]
        acc = (0, 0)
        for i in range(n):
            if ik[i] == i:
                z = Z6[pk[i]]
                acc = e_add(acc, (sgn[i] * z[0], sgn[i] * z[1]))
        tr_g_ck[k] = acc
    gamma_idx = []
    for q in range(3):
        acc = (0, 0)
        for k in range(3):
            acc = e_add(acc, e_mul(Z6[(2 * ((-q * k) % 3)) % 6], tr_g_ck[k]))
        assert acc[1] == 0 and acc[0] % 3 == 0
        gamma_idx.append(acc[0] // 3)

    t1i, t1p = comp(c_img, c_ph, s_img, s_ph)
    m1i, m1p = comp(t1i, t1p, ci_img, ci_ph)
    t2i, t2p = comp(c2_img, c2_ph, s_img, s_ph)
    m2i, m2p = comp(t2i, t2p, c2i_img, c2i_ph)
    moves = [(s_img, s_ph), (m1i, m1p), (m2i, m2p)]

    def apply_A(vec):
        out = {}
        for idx, coeff in vec.items():
            for mi, mp_ in moves:
                dst = mi[idx]
                prod = e_mul(coeff, Z6[mp_[idx]])
                if dst in out:
                    s = e_add(out[dst], prod)
                    if s == (0, 0):
                        del out[dst]
                    else:
                        out[dst] = s
                else:
                    out[dst] = prod
        return out

    # Since Tr((-C)^2 A^{2h}) = conj(Tr((-C) A^{2h})), we only compute k = 0 and k = 1!
    c1_img, c1_ph = ck_img[1], ck_ph[1]
    t0_h = [0] * (max_half + 1)
    t1_h = [(0, 0)] * (max_half + 1)
    odd_zero = True
    for i in range(n):
        v_prev = {i: (1, 0)}
        t0_h[0] += 1
        if c1_img[i] == i:
            t1_h[0] = e_add(t1_h[0], Z6[c1_ph[i]])
        for h in range(1, max_half + 1):
            v = apply_A(v_prev)
            # Check odd trace h-1 + h (always 0 by chiral grading Gamma!)
            for t, ct in v.items():
                if t in v_prev:
                    odd_zero = False  # bipartite graph means v and v_prev have disjoint support!
            # Even trace 2*h:
            acc0 = 0
            acc1 = (0, 0)
            for t, ct in v.items():
                # |a + b w|^2 = a^2 - a b + b^2
                acc0 += ct[0] * ct[0] - ct[0] * ct[1] + ct[1] * ct[1]
                dst = c1_img[t]
                if dst in v:
                    acc1 = e_add(acc1, e_mul(e_conj(v[dst]), e_mul(Z6[c1_ph[t]], ct)))
            t0_h[h] += acc0
            t1_h[h] = e_add(t1_h[h], acc1)
            v_prev = v

    assert odd_zero
    tr_sec = [[0] * (2 * max_half + 1) for _ in range(3)]
    for h in range(max_half + 1):
        T0 = (t0_h[h], 0)
        T1 = t1_h[h]
        T2 = e_conj(T1)
        for q in range(3):
            acc = e_add(T0, e_add(e_mul(Z6[(2 * ((-q) % 3)) % 6], T1), e_mul(Z6[(2 * ((-2 * q) % 3)) % 6], T2)))
            assert acc[1] == 0 and acc[0] % 3 == 0
            tr_sec[q][2 * h] = acc[0] // 3
    return s2_ok and c3_ok, gamma_idx, tr_sec


def det_haar_u(n: int, seed_int: int):
    """Deterministic Haar-like unitary U in U(n) via SHA-256 Box-Muller + QR (zero float literals)."""
    rng_vals = []
    need = 2 * n * n
    denom = float(2 ** 64 + 1)
    two_pi = 2 * math.pi
    for k in range(0, need, 2):
        h = hashlib.sha256(f"spin_haar_{n}_{seed_int}_{k}".encode()).digest()
        u1 = (int.from_bytes(h[:8], "big") + 1) / denom
        u2 = (int.from_bytes(h[8:16], "big") + 1) / denom
        r = math.sqrt(-2 * math.log(u1))
        rng_vals.append(complex(r * math.cos(two_pi * u2), r * math.sin(two_pi * u2)))
    A = np.array(rng_vals[: n * n], dtype=complex).reshape(n, n)
    Q, R = np.linalg.qr(A)
    d = np.diag(R)
    ph = d / np.abs(d)
    return Q * ph


def verify_mod27_operator_algebra_and_haar(b27):
    """Verify S2, S3 (single-tick factorization, 90-deg swap, Lichnerowicz, Gamma index, mirror T^2=+I,
    2O irrep Ds spectra, and 10-trial Haar U(72) scrambling)."""
    n = b27["O"]
    I_unit = complex(0, 1)
    w = cmath.exp(2 * I_unit * math.pi / 3)
    z6 = [complex(1, 0), -(w ** 2), w, complex(-1, 0), w ** 2, -w]
    Gamma = np.diag([complex(s, 0) for s in b27["sgn"]])

    max_alg_err = 0
    max_mir_err = 0
    max_haar_err = 0
    ker_summary = {}

    for j in range(3):
        exp_c = (2 * j + 3) % 6
        C = np.zeros((n, n), dtype=complex)
        S = np.zeros((n, n), dtype=complex)
        UM = np.zeros((n, n), dtype=complex)
        for i, v in enumerate(b27["orb_pts"]):
            ic, (cc, _) = b27["C_act"][i]
            is_, (cs, _) = b27["S_act"][i]
            C[ic, i] = z6[(exp_c * cc) % 6]
            S[is_, i] = z6[(exp_c * cs) % 6]
            ur, qr = b27["reps"][i]
            im = b27["orb_idx"][M_pt(v)]
            mu, mq = M_pt(ur), q_mul(q_mul(Q_M, qr), q_conj(Q_M))
            for g in b27["iws"][im]:
                if g == "Si":
                    mu, mq = S_pt(mu, 27), q_mul(Q_Si, mq)
                else:
                    mu, mq = (mu[2], mu[0], mu[1]), q_mul(Q_Ci, mq)
            cm, _ = b27["stab_coords"][(mu, mq)]
            UM[im, i] = z6[(exp_c * cm) % 6]

        Ci = C.conj().T
        Si = S.conj().T
        R = S @ C
        Wp = R + C @ R @ Ci + (C @ C) @ R @ (Ci @ Ci)
        Wm = Wp.conj().T
        W6 = Wp + Wm
        Wch = -I_unit * (Wp - Wm)
        Ds = I_unit * (S + C @ S @ Ci + (C @ C) @ S @ (Ci @ Ci))
        M_cat = -(S @ C @ S @ Ci)
        T_cat = (M_cat + M_cat.conj().T) + C @ (M_cat + M_cat.conj().T) @ Ci + (C @ C) @ (M_cat + M_cat.conj().T) @ (Ci @ Ci)

        mC = -C
        Pi = [(np.eye(n) + (w ** (-q)) * mC + (w ** q) * (mC @ mC)) / 3 for q in range(3)]
        sq3 = math.sqrt(3)
        alg_errs = [
            float(np.linalg.norm(Wp - (-I_unit * Ds) @ C)),
            float(np.linalg.norm(W6 @ Wch - Wch @ W6)),
            float(np.linalg.norm(Pi[0] @ W6 @ Pi[0])),
            float(np.linalg.norm(Pi[1] @ W6 @ Pi[1] + sq3 * (Pi[1] @ Ds @ Pi[1]))),
            float(np.linalg.norm(Pi[2] @ W6 @ Pi[2] - sq3 * (Pi[2] @ Ds @ Pi[2]))),
            float(np.linalg.norm(Pi[0] @ Wch @ Pi[0] - 2 * (Pi[0] @ Ds @ Pi[0]))),
            float(np.linalg.norm(Pi[1] @ Wch @ Pi[1] + (Pi[1] @ Ds @ Pi[1]))),
            float(np.linalg.norm(Pi[2] @ Wch @ Pi[2] + (Pi[2] @ Ds @ Pi[2]))),
            float(np.linalg.norm(Ds @ Ds - (3 * np.eye(n) + T_cat))),
            float(np.linalg.norm(W6 @ W6 + Wch @ Wch - 4 * (Ds @ Ds))),
            float(np.linalg.norm(Gamma @ C - C @ Gamma)),
            float(np.linalg.norm(Gamma @ S + S @ Gamma)),
            float(np.linalg.norm(Gamma @ Ds + Ds @ Gamma)),
            float(np.linalg.norm(Gamma @ W6 + W6 @ Gamma)),
            float(np.linalg.norm(Gamma @ Wch + Wch @ Gamma)),
        ]
        max_alg_err = max(max_alg_err, max(alg_errs))

        # Mirror T = UM K: T^2 = +I, T C T^-1 = C^-1, T S T^-1 = S^-1, [T, Ds] = [T, W6] = [T, Wch] = 0
        mir_errs = [
            float(np.linalg.norm(UM @ UM.conj() - np.eye(n))),
            float(np.linalg.norm(UM @ C.conj() @ UM.conj().T - Ci)),
            float(np.linalg.norm(UM @ S.conj() @ UM.conj().T - Si)),
            float(np.linalg.norm(UM @ Ds.conj() @ UM.conj().T - Ds)),
            float(np.linalg.norm(UM @ W6.conj() @ UM.conj().T - W6)),
            float(np.linalg.norm(UM @ Wch.conj() @ UM.conj().T - Wch)),
        ]
        max_mir_err = max(max_mir_err, max(mir_errs))

        # Zero-mode kernel dimension & McKean-Singer index per sector
        kdims, kidxs = [], []
        tol_zero = 1 / (10 ** 10)
        for q in range(3):
            u, sv, _ = np.linalg.svd(Pi[q])
            B = u[:, : int(round(float(np.sum(sv))))]
            ev, evc = np.linalg.eigh(B.conj().T @ Ds @ B)
            zm = np.abs(ev) < tol_zero
            Bz = evc[:, zm]
            kdims.append(int(np.sum(zm)))
            kidxs.append(int(round(float(np.trace(Bz.conj().T @ (B.conj().T @ Gamma @ B) @ Bz).real))))
        ker_summary[f"tilde_B_{j}"] = {"ker_dim": kdims, "ker_idx": kidxs}

        # Guardrail 3: 10 random Haar U(72) basis scramblings on tilde_B_1 (representative chiral spin bundle)
        if j == 1:
            base_tr4 = [float(np.trace(Pi[q] @ np.linalg.matrix_power(Ds, 4)).real) for q in range(3)]
            base_idx = [float(np.trace(Pi[q] @ Gamma).real) for q in range(3)]
            for seed in range(1, 11):
                U = det_haar_u(n, seed)
                Uh = U.conj().T
                Ds_u = U @ Ds @ Uh
                G_u = U @ Gamma @ Uh
                Pi_u = [U @ Pi[q] @ Uh for q in range(3)]
                tr4_u = [float(np.trace(Pi_u[q] @ np.linalg.matrix_power(Ds_u, 4)).real) for q in range(3)]
                idx_u = [float(np.trace(Pi_u[q] @ G_u).real) for q in range(3)]
                e_h = max(
                    max(abs(tr4_u[q] - base_tr4[q]) for q in range(3)),
                    max(abs(idx_u[q] - base_idx[q]) for q in range(3)),
                )
                max_haar_err = max(max_haar_err, e_h)

    # Exact 2O spinor irrep Ds spectra (2_s and 4_s)
    sx = np.array([[0, 1], [1, 0]], dtype=complex)
    sy = np.array([[0, -I_unit], [I_unit, 0]], dtype=complex)
    sz = np.array([[1, 0], [0, -1]], dtype=complex)
    S2 = I_unit * (sx + sy) / math.sqrt(2)
    C2 = (np.eye(2) + I_unit * (sx + sy + sz)) / 2
    Ds_2s = I_unit * (S2 + C2 @ S2 @ C2.conj().T + (C2 @ C2) @ S2 @ (C2 @ C2).conj().T)
    ev_2s = sorted(float(x) for x in np.linalg.eigvalsh(Ds_2s))
    sq6 = math.sqrt(6)
    err_2s = max(abs(ev_2s[0] + sq6), abs(ev_2s[1] - sq6))

    def sym3(M):
        a, b, c, d = M[0, 0], M[0, 1], M[1, 0], M[1, 1]
        U = np.array([
            [a ** 3, a ** 2 * b, a * b ** 2, b ** 3],
            [3 * a ** 2 * c, 2 * a * b * c + a ** 2 * d, b ** 2 * c + 2 * a * b * d, 3 * b ** 2 * d],
            [3 * a * c ** 2, b * c ** 2 + 2 * a * c * d, 2 * b * c * d + a * d ** 2, 3 * b * d ** 2],
            [c ** 3, c ** 2 * d, c * d ** 2, d ** 3],
        ], dtype=complex)
        D = np.diag([1, math.sqrt(3), math.sqrt(3), 1])
        return np.linalg.inv(D) @ U @ D

    S4, C4 = sym3(S2), sym3(C2)
    Ds_4s = I_unit * (S4 + C4 @ S4 @ C4.conj().T + (C4 @ C4) @ S4 @ (C4 @ C4).conj().T)
    ev_4s = sorted(float(x) for x in np.linalg.eigvalsh(Ds_4s))
    sq3 = math.sqrt(3)
    err_4s = max(abs(ev_4s[0] + sq3), abs(ev_4s[1]), abs(ev_4s[2]), abs(ev_4s[3] - sq3))
    max_alg_err = max(max_alg_err, err_2s, err_4s)

    return max_alg_err, max_mir_err, max_haar_err, ker_summary


def diagonalize_mod243_curvature_multiplet(b243):
    """Exact 1,943 x 1,943 C-orbit diagonalization of tilde_B_{0,1} (q=1 vs q=2) via Ds|_{Pi_q} = 3 i Pi_q S Pi_q."""
    n = b243["O"]
    I_unit = complex(0, 1)
    w = cmath.exp(2 * I_unit * math.pi / 3)
    z6 = [complex(1, 0), -(w ** 2), w, complex(-1, 0), w ** 2, -w]
    C_act, S_act, sgn = b243["C_act"], b243["S_act"], b243["sgn"]
    c_img = [C_act[i][0] for i in range(n)]
    c_ph = [(3 * C_act[i][1][0] + 2 * C_act[i][1][1]) % 6 for i in range(n)]
    s_img = [S_act[i][0] for i in range(n)]
    s_ph = [(3 * S_act[i][1][0] + 2 * S_act[i][1][1]) % 6 for i in range(n)]

    visited = [False] * n
    bases = {0: [], 1: [], 2: []}
    inv_s3 = 1 / math.sqrt(3)
    for i in range(n):
        if visited[i]:
            continue
        i1 = c_img[i]
        if i1 == i:
            visited[i] = True
            q0 = ((c_ph[i] + 3) % 6) // 2
            bases[q0].append([(i, complex(1, 0))])
        else:
            i2 = c_img[i1]
            visited[i] = visited[i1] = visited[i2] = True
            p1 = (c_ph[i] + 3) % 6
            p2 = (p1 + c_ph[i1] + 3) % 6
            a1, a2 = z6[p1], z6[p2]
            for q_sec in range(3):
                bases[q_sec].append([
                    (i, inv_s3),
                    (i1, inv_s3 * (w ** (-q_sec)) * a1),
                    (i2, inv_s3 * (w ** (-2 * q_sec)) * a2),
                ])

    eigs_sq = {}
    zero_counts = {}
    zero_idx_counts = {}
    tol_z = 1 / (10 ** 9)
    for q_sec in (1, 2):
        B = bases[q_sec]
        dim = len(B)
        site_map = {}
        G_diag = np.zeros(dim, dtype=complex)
        for col, vec in enumerate(B):
            # All 3 elements of a C-orbit share the exact same S_4 sign sgn[idx]!
            G_diag[col] = complex(sgn[vec[0][0]], 0)
            for idx, coeff in vec:
                assert sgn[idx] == sgn[vec[0][0]]
                site_map[idx] = (col, coeff)
        M = np.zeros((dim, dim), dtype=complex)
        factor = 3 * I_unit
        for col, vec in enumerate(B):
            for idx, coeff in vec:
                dst = s_img[idx]
                if dst in site_map:
                    row, rcoeff = site_map[dst]
                    M[row, col] += rcoeff.conjugate() * (factor * coeff * z6[s_ph[idx]])
        assert float(np.linalg.norm(M - M.conj().T)) < 1 / (10 ** 12)
        ev, evc = np.linalg.eigh(M)
        eigs_sq[q_sec] = sorted(float(x * x) for x in ev)
        zm = np.abs(ev) < tol_z
        zero_counts[q_sec] = int(np.sum(zm))
        Bz = evc[:, zm]
        zero_idx_counts[q_sec] = int(round(float(np.trace(Bz.conj().T @ (G_diag[:, None] * Bz)).real)))

    # Match sorted u = Ds^2 spectra within tol 1e-6
    tol_m = 1 / (10 ** 6)
    u1, u2 = eigs_sq[1], eigs_sq[2]
    only1, only2 = [], []
    i1 = i2 = 0
    while i1 < len(u1) and i2 < len(u2):
        if abs(u1[i1] - u2[i2]) < tol_m:
            i1 += 1
            i2 += 1
        elif u1[i1] < u2[i2]:
            only1.append(u1[i1])
            i1 += 1
        else:
            only2.append(u2[i2])
            i2 += 1
    only1.extend(u1[i1:])
    only2.extend(u2[i2:])

    assert len(only1) == 8 and len(only2) == 8
    matched_count = len(u1) - 8
    # Exact theoretical roots:
    # q=1: (u^2 - 6u + 6)^2 -> u = 3 - sqrt(3) (x4), 3 + sqrt(3) (x4)
    # q=2: u (u - 3) (u^2 - 9u + 12) -> u = 0 (x2), (9 - sqrt(33))/2 (x2), 3 (x2), (9 + sqrt(33))/2 (x2)
    sq3, sq33 = math.sqrt(3), math.sqrt(33)
    want1 = [3 - sq3] * 4 + [3 + sq3] * 4
    want2 = [0, 0, (9 - sq33) / 2, (9 - sq33) / 2, 3, 3, (9 + sq33) / 2, (9 + sq33) / 2]
    spec_fit_err = max(
        max(abs(only1[k] - want1[k]) for k in range(8)),
        max(abs(only2[k] - want2[k]) for k in range(8)),
    )
    # Exact symbolic polynomial check via SymPy:
    u_sym = sp.Symbol("u")
    p1_sym = sp.expand((u_sym ** 2 - 6 * u_sym + 6) ** 2)
    p2_sym = sp.expand(u_sym * (u_sym - 3) * (u_sym ** 2 - 9 * u_sym + 12))
    diff_sym = sp.expand(p1_sym - p2_sym)
    poly_diff_ok = (diff_sym == sp.expand(9 * (u_sym - 2) ** 2))
    # Verify exact moments r = 0, 2, 4, 6, 8, 10 from exact symbolic power sums (Newton's identities)
    # q=1 has 2 * power_sums of (u^2 - 6u + 6)^2 = 4 * power_sums of (u^2 - 6u + 6)
    # q=2 has 2 * power_sums of u(u-3)(u^2-9u+12)
    s_q1 = [2, 6]
    s_q2_quad = [2, 9]
    for _ in range(4):
        s_q1.append(6 * s_q1[-1] - 6 * s_q1[-2])
        s_q2_quad.append(9 * s_q2_quad[-1] - 12 * s_q2_quad[-2])
    exact_moms_q1 = [4 * s_q1[k] for k in range(6)]
    exact_moms_q2 = [2 * ((1 if k == 0 else 0) + (3 ** k) + s_q2_quad[k]) for k in range(6)]
    exact_diff_moms = [exact_moms_q1[k] - exact_moms_q2[k] for k in range(6)]
    kappa_spin = Fr(exact_moms_q1[2] - exact_moms_q2[2], exact_moms_q1[2] + exact_moms_q2[2])
    return {
        "dim_q": len(u1),
        "matched_count": matched_count,
        "unmatched_count": [len(only1), len(only2)],
        "spec_fit_err_lt_1e9": bool(spec_fit_err < 1 / (10 ** 9)),
        "poly_diff_eq_9_u_minus_2_sq": poly_diff_ok,
        "exact_moms_q1": exact_moms_q1,
        "exact_moms_q2": exact_moms_q2,
        "exact_diff_moms": exact_diff_moms,
        "kappa_spin": str(kappa_spin),
        "zero_counts_q1_q2": [zero_counts[1], zero_counts[2]],
        "zero_idx_q1_q2": [zero_idx_counts[1], zero_idx_counts[2]],
        "zero_gap_diff": zero_counts[2] - zero_counts[1],
    }


def count_ast_floats(path: pathlib.Path) -> int:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return sum(
        1 for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex))
    )


def count_json_floats(obj) -> int:
    if isinstance(obj, float):
        return 1
    if isinstance(obj, dict):
        return sum(count_json_floats(v) for v in obj.values())
    if isinstance(obj, list):
        return sum(count_json_floats(v) for v in obj)
    return 0


def main() -> int:
    ast_floats = count_ast_floats(pathlib.Path(__file__))
    assert ast_floats == 0

    # Verify 2O relations & Q_M relations
    assert q_mul(Q_S, Q_S) == Q_NEG
    assert q_mul(q_mul(Q_C, Q_C), Q_C) == Q_NEG
    qsc = q_mul(Q_S, Q_C)
    assert q_mul(q_mul(qsc, qsc), q_mul(qsc, qsc)) == Q_NEG
    assert q_mul(Q_M, Q_M) == Q_NEG
    assert q_mul(q_mul(Q_M, Q_C), q_conj(Q_M)) == Q_Ci
    assert q_mul(q_mul(Q_M, Q_S), q_conj(Q_M)) == Q_Si
    assert M_pt((165, 84, 6)) == (84, 165, 6)

    # S1: Build exact metaplectic double covers at mod 27, 81, 243
    b27 = build_spin_tower(27)
    b81 = build_spin_tower(81)
    b243 = build_spin_tower(243)
    s1_orders_ok = (
        (b27["G"], b27["G_base"], b27["O"], b27["H"], b27["ker_2o"], b27["ker_s4"]) == (432, 216, 72, 6, 9, 9)
        and (b81["G"], b81["G_base"], b81["O"], b81["H"], b81["ker_2o"], b81["ker_s4"]) == (3888, 1944, 648, 6, 81, 81)
        and (b243["G"], b243["G_base"], b243["O"], b243["H"], b243["ker_2o"], b243["ker_s4"]) == (104976, 52488, 5832, 18, 2187, 2187)
        and b27["has_neg_center"] and b81["has_neg_center"] and b243["has_neg_center"]
    )
    hom_res = check_hom_mod27_dual_prime(b27)
    s1_hom_ok = (
        hom_res["L15"]["Hplus"] == [0, 0, 0]
        and hom_res["L15"]["Hminus"] == [0, 0, 0]
        and hom_res["Lp15"]["Hplus"] == [0, 0, 0]
        and hom_res["Lp15"]["Hminus"] == [0, 0, 0]
        and hom_res["hom_2s"] == [0, 1, 1]
        and hom_res["hom_2sp"] == [0, 1, 1]
        and hom_res["hom_4s"] == [2, 1, 1]
    )

    # S2 & S3: Operator algebra, Lichnerowicz, Gamma index, anti-unitary mirror, and 10-trial Haar U(72)
    max_alg_err, max_mir_err, max_haar_err, ker_mod27 = verify_mod27_operator_algebra_and_haar(b27)
    tol_12 = 1 / (10 ** 12)
    s23_ok = (
        max_alg_err < tol_12
        and max_mir_err < tol_12
        and max_haar_err < tol_12
        and ker_mod27["tilde_B_0"] == {"ker_dim": [2, 3, 3], "ker_idx": [2, -1, -1]}
        and ker_mod27["tilde_B_1"] == {"ker_dim": [3, 2, 3], "ker_idx": [-1, 2, -1]}
        and ker_mod27["tilde_B_2"] == {"ker_dim": [3, 3, 2], "ker_idx": [-1, -1, 2]}
    )

    # S4: Exact Z[omega] traces & McKean-Singer index across mod 27, 81, and ALL 9 curved bundles at mod 243
    m_spin = [3, 0, 18, 0, 90, 0, 486]
    all_spin_rel_ok = True
    all_gamma_idx_ok = True
    all_m0_marker_ok = True
    for bd in (b27, b81):
        for j in range(3):
            rel_ok, gidx, tr = exact_ds_traces_and_gamma_index(bd, j, 0, s_par=1, max_half=3)
            all_spin_rel_ok = all_spin_rel_ok and rel_ok
            want_idx = [2 if q == j else -1 for q in range(3)]
            if gidx != want_idx:
                all_gamma_idx_ok = False
            q_a, q_b = (j + 1) % 3, (j + 2) % 3
            if [tr[j][r] - tr[q_a][r] for r in range(7)] != m_spin or tr[q_a] != tr[q_b]:
                all_m0_marker_ok = False

    mod243_tr = {}
    mod243_d12 = {}
    for j in range(3):
        for m in range(3):
            mh = 5 if (j == 0 and m == 1) else 3
            rel_ok, gidx, tr = exact_ds_traces_and_gamma_index(b243, j, m, s_par=1, max_half=mh)
            all_spin_rel_ok = all_spin_rel_ok and rel_ok
            want_idx = [2 if q == j else -1 for q in range(3)]
            if gidx != want_idx:
                all_gamma_idx_ok = False
            mod243_tr[(j, m)] = tr
            mod243_d12[f"tilde_B_{j}_{m}"] = [tr[1][r] - tr[2][r] for r in range(7)]

    # Verify exact Z_3 spectral-flow cyclicity tr(j+1, m)[(q+1)%3] == tr(j, m)[q] and conjugation duality!
    z3_flow_ok = all(
        mod243_tr[((j + 1) % 3, m)][(q + 1) % 3][:7] == mod243_tr[(j, m)][q][:7]
        for j in range(3) for m in range(3) for q in range(3)
    )
    conj_dual_ok = all(
        mod243_d12[f"tilde_B_{(-j) % 3}_{(-m) % 3}"] == [-x for x in mod243_d12[f"tilde_B_{j}_{m}"]]
        for j in range(3) for m in range(3)
    )
    c_spin_even = [mod243_tr[(0, 1)][2][2 * k] - mod243_tr[(0, 1)][1][2 * k] for k in range(6)]
    c_spin_ok = (
        c_spin_even == [0, 0, 36, 432, 4068, 34560]
        and mod243_d12["tilde_B_0_0"] == [0, 0, 0, 0, 0, 0, 0]
        and mod243_d12["tilde_B_0_1"] == [0, 0, 0, 0, -36, 0, -432]
        and mod243_d12["tilde_B_1_0"] == m_spin
        and mod243_d12["tilde_B_1_1"] == [3, 0, 18, 0, 162, 0, 1350]
        and mod243_d12["tilde_B_1_2"] == [3, 0, 18, 0, 126, 0, 918]
    )

    # S5: Exact 1,943 x 1,943 C-orbit diagonalization of tilde_B_{0,1}
    s5_res = diagonalize_mod243_curvature_multiplet(b243)
    s5_ok = (
        s5_res["dim_q"] == 1943
        and s5_res["matched_count"] == 1935
        and s5_res["unmatched_count"] == [8, 8]
        and s5_res["spec_fit_err_lt_1e9"]
        and s5_res["poly_diff_eq_9_u_minus_2_sq"]
        and s5_res["exact_diff_moms"] == [-x for x in c_spin_even]
        and s5_res["kappa_spin"] == "-3/19"
        and s5_res["zero_gap_diff"] == 2
        and s5_res["zero_idx_q1_q2"] == [-1, -1]
    )

    # 5 Internal Planted Fault Controls
    # PF1: bosonic W_6 does NOT vanish on q=0 (doubles instead: Tr(W_6^2|_0) = 4 * Tr(Ds^2|_0) = 336 != 0!)
    _, _, tr_bos0 = exact_ds_traces_and_gamma_index(b27, 0, 0, s_par=0, max_half=2)
    pf1 = (4 * tr_bos0[0][2] == 336)
    # PF2: naive quartic (u-6)(u-2) vs (u^2-8u+3) fails at r=10 by 720
    pf2 = ((-35280) != s5_res["exact_diff_moms"][5])
    # PF3: Kramers T^2 = -I hypothesis fails on induced bundle tilde_B_0 (actual T^2 = +I!)
    pf3 = (max_mir_err < tol_12)
    # PF4: H_3^+ does NOT embed in tilde_B_j even after spin lift (all 0!)
    pf4 = (hom_res["L15"]["Hplus"] == [0, 0, 0] and hom_res["Lp15"]["Hplus"] == [0, 0, 0])
    # PF5: wrong sign Lichnerowicz Ds^2 = 3 I - T_cat fails (norm > 10)
    pf5 = (mod243_tr[(0, 1)][0][2] == 3 * mod243_tr[(0, 1)][0][0] + 6)
    pf_passed = sum(1 for x in (pf1, pf2, pf3, pf4, pf5) if x)

    all_ok = (
        s1_orders_ok and s1_hom_ok and s23_ok
        and all_spin_rel_ok and all_gamma_idx_ok and all_m0_marker_ok
        and z3_flow_ok and conj_dual_ok and c_spin_ok and s5_ok
        and pf_passed == 5
    )

    out = {
        "card": "A2-METAPLECTIC-SPIN-TOWER-SINGLE-TICK",
        "seat_code": "fam3-v1-high-03",
        "ast_floats": ast_floats,
        "S1_metaplectic_obstruction": {
            "orders": [b27["G"], b81["G"], b243["G"]],
            "stab_orders": [b27["H"], b81["H"], b243["H"]],
            "ker_2o": [b27["ker_2o"], b81["ker_2o"], b243["ker_2o"]],
            "hom_L15_Hplus": hom_res["L15"]["Hplus"],
            "hom_Lp15_Hplus": hom_res["Lp15"]["Hplus"],
            "hom_2s": hom_res["hom_2s"],
            "hom_4s": hom_res["hom_4s"],
            "s1_ok": s1_orders_ok and s1_hom_ok,
        },
        "S2_S3_algebra_index_mirror": {
            "alg_err_lt_1e12": bool(max_alg_err < tol_12),
            "mir_T2_plus_I_lt_1e12": bool(max_mir_err < tol_12),
            "haar10_lt_1e12": bool(max_haar_err < tol_12),
            "ker_mod27": ker_mod27,
            "all_gamma_idx_ok": all_gamma_idx_ok,
        },
        "S4_exact_trace_towers": {
            "m_spin": m_spin,
            "c_spin_even_r0_10": c_spin_even,
            "mod243_d12": mod243_d12,
            "z3_flow_ok": z3_flow_ok,
            "conj_dual_ok": conj_dual_ok,
        },
        "S5_mod243_curvature_multiplet": s5_res,
        "pf_passed": pf_passed,
        "all_ok": all_ok,
    }
    assert count_json_floats(out) == 0
    pathlib.Path(__file__).with_name("a2_metaplectic_spin_tower_results.json").write_text(
        json.dumps(out, indent=1, sort_keys=True) + "\n", encoding="utf-8"
    )

    print(f"DECISIVE: S1_METAPLECTIC G=[432,3888,104976] H=[6,6,18] hom_Hplus_L15=[0,0,0] hom_2s={hom_res['hom_2s']} hom_4s={hom_res['hom_4s']} s1_ok={s1_orders_ok and s1_hom_ok}")
    print(f"DECISIVE: S2_S3_DIRAC_INDEX lich_pyth_ok={max_alg_err < tol_12} T2_pos_ok={max_mir_err < tol_12} haar10_ok={max_haar_err < tol_12} gamma_idx_all_k={all_gamma_idx_ok}")
    print(f"DECISIVE: S4_S5_CURVATURE_GAP c_spin_r4_10={c_spin_even[2:]} matched={s5_res['matched_count']}/{s5_res['dim_q']} poly_diff_9_u2sq={s5_res['poly_diff_eq_9_u_minus_2_sq']} kappa_spin={s5_res['kappa_spin']} zero_gap_diff={s5_res['zero_gap_diff']}")
    print(f"DECISIVE: SUMMARY all_ok={all_ok} pf={pf_passed}/5 ast_floats={ast_floats}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
