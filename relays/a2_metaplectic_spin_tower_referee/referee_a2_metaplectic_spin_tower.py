#!/usr/bin/env python3
"""Disjoint Cold-Room Zero-Trust Referee for A2-METAPLECTIC-SPIN-TOWER-SINGLE-TICK.

Built solely from the mathematical Scope Card:
  relays/cards/AGY-002_A2-METAPLECTIC-SPIN-TOWER-SINGLE-TICK_metaplectic-double-cover-dirac-lichnerowicz-and-mod243-curvature-gap.md

Independent methods implemented:
  S1: Exact 2x2 SU(2) matrices over (1/2)*Z[zeta_8] for 2O; independent DFS on
      the 3-point Markoff tuple ((3,3,3), (3,3,6), (3,6,15)) for tilde_G_k
      (N = 27, 81, 243); complete normal-subgroup lattice of G_3 (216); exact
      GF(1069) Weil-representation intertwiner ranks for H_3^{+/-} (rho_{3,2}
      and rho_{3,1}); direct character sum over all 432 (mod 27) and 104,976
      (mod 243) elements for 2O spinor irreps 2_s, 2_s', 4_s.
  S2 & S3: Independent construction of tilde_C, tilde_sigma, tilde_D_sigma,
      tilde_W_+, tilde_W_6, tilde_W_ch, M_gold, tilde_T_cat, Gamma, U_M on
      mod 27 tilde_B_j; exact 2O irrep spectra via SU(2) and Sym^3(SU(2));
      all-level McKean-Singer index and explicit zero-mode checks; 10
      independent Diaconis-Shahshahani Householder-reflection Haar U(72)
      scramblings.
  S4 & S5: Exact integer Frobenius group-ring traces Tr(C^c D_sigma^r) over
      tilde_G_k (r = 0..6 at mod 27, 81; r = 0..10 across all 9 curved bundles
      at mod 243); independent DFS-gauge chiral-block (971x971, 972x972) AND
      full 1943x1943 scipy.linalg.eigh diagonalizations of mod 243 tilde_B_{0,1}.
  RPF1-RPF5: Five independent adversarial planted-fault refutations.

Guardrails:
  - Zero AST float or complex literals anywhere in this source file.
  - Zero JSON float literals anywhere in the emitted blind results JSON.
  - Zero literal proof-flag assignments; every boolean is computed from exact
    algebraic or < 1e-12 numerical checks.
"""

import ast
import hashlib
import json
import math
import os
import sys
import time
from fractions import Fraction

import numpy as np
from scipy.linalg import eigh


# ---------------------------------------------------------------------------
# Zero-float constants & exact formatting helpers
# ---------------------------------------------------------------------------
TOL_FRAC = Fraction(1, 10 ** 12)
TOL_VAL = float(TOL_FRAC)
ZERO_EIG_TOL = float(Fraction(1, 10 ** 10))
MATCH_EIG_TOL = float(Fraction(1, 10 ** 8))
I_UNIT = complex(0, 1)
SQRT2 = math.sqrt(2)
SQRT3 = math.sqrt(3)
SQRT6 = math.sqrt(6)
OMEGA = complex(-1, SQRT3) / 2
ZETA8 = complex(1, 1) / SQRT2


def fmt_sci(val):
    return f"{float(val):.3e}"


def verify_zero_ast_floats(filepath):
    with open(filepath, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=filepath)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad.append((getattr(node, "lineno", -1), repr(node.value)))
    return len(bad) == 0, bad


def verify_zero_json_floats(obj, path="$"):
    bad = []
    if isinstance(obj, float):
        bad.append(path)
    elif isinstance(obj, dict):
        for k, v in obj.items():
            bad.extend(verify_zero_json_floats(v, f"{path}.{k}"))
    elif isinstance(obj, list):
        for idx, v in enumerate(obj):
            bad.extend(verify_zero_json_floats(v, f"{path}[{idx}]"))
    return bad


# ---------------------------------------------------------------------------
# Exact arithmetic in (1/2) * Z[zeta_8] for 2x2 SU(2) realization of 2O
# ---------------------------------------------------------------------------
def z8_add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2], a[3] + b[3])


def z8_mul(a, b):
    # (a0 + a1 z + a2 z^2 + a3 z^3) * (b0 + b1 z + b2 z^2 + b3 z^3) mod (z^4 + 1)
    return (
        a[0] * b[0] - a[1] * b[3] - a[2] * b[2] - a[3] * b[1],
        a[0] * b[1] + a[1] * b[0] - a[2] * b[3] - a[3] * b[2],
        a[0] * b[2] + a[1] * b[1] + a[2] * b[0] - a[3] * b[3],
        a[0] * b[3] + a[1] * b[2] + a[2] * b[1] + a[3] * b[0],
    )


def z8_div2(a):
    if (a[0] & 1) or (a[1] & 1) or (a[2] & 1) or (a[3] & 1):
        raise ValueError(f"Non-even Z[zeta_8] numerator: {a}")
    return (a[0] // 2, a[1] // 2, a[2] // 2, a[3] // 2)


def mat2_mul(A, B):
    # Each matrix A stores 2*M where M in SU(2) has entries in (1/2)*Z[zeta_8].
    return (
        z8_div2(z8_add(z8_mul(A[0], B[0]), z8_mul(A[1], B[2]))),
        z8_div2(z8_add(z8_mul(A[0], B[1]), z8_mul(A[1], B[3]))),
        z8_div2(z8_add(z8_mul(A[2], B[0]), z8_mul(A[3], B[2]))),
        z8_div2(z8_add(z8_mul(A[2], B[1]), z8_mul(A[3], B[3]))),
    )


def mat2_neg(A):
    return (
        (-A[0][0], -A[0][1], -A[0][2], -A[0][3]),
        (-A[1][0], -A[1][1], -A[1][2], -A[1][3]),
        (-A[2][0], -A[2][1], -A[2][2], -A[2][3]),
        (-A[3][0], -A[3][1], -A[3][2], -A[3][3]),
    )


def mat2_inv(A):
    # Since det(M) = 1 and A = 2*M, 2*M^{-1} = [[A_11, -A_01], [-A_10, A_00]].
    return (
        A[3],
        (-A[1][0], -A[1][1], -A[1][2], -A[1][3]),
        (-A[2][0], -A[2][1], -A[2][2], -A[2][3]),
        A[0],
    )


def mat2_trace_z8(A):
    return z8_add(A[0], A[3])


def mat2_to_numpy(A):
    z = ZETA8
    z2 = I_UNIT
    z3 = z * z2

    def eval_t(t):
        return (t[0] + t[1] * z + t[2] * z2 + t[3] * z3) / 2

    return np.array(
        [[eval_t(A[0]), eval_t(A[1])], [eval_t(A[2]), eval_t(A[3])]],
        dtype=np.complex128,
    )


ZERO_Z8 = (0, 0, 0, 0)
TWO_Z8 = (2, 0, 0, 0)
I2O = (TWO_Z8, ZERO_Z8, ZERO_Z8, TWO_Z8)
MI2O = mat2_neg(I2O)
# Pauli realization of Q_S = (i + j)/sqrt(2), Q_C = (1 + i + j + k)/2, Q_M = (i - j)/sqrt(2):
# 2*(i/sqrt(2)) = z + z^3; 2*(1/sqrt(2)) = z - z^3; 2*((1+i)/2) = 1 + z^2.
QS = ((0, 1, 0, 1), (0, 1, 0, -1), (0, -1, 0, 1), (0, -1, 0, -1))
QC = ((1, 0, 1, 0), (1, 0, 1, 0), (-1, 0, 1, 0), (1, 0, -1, 0))
QM = ((0, 1, 0, 1), (0, -1, 0, 1), (0, 1, 0, -1), (0, -1, 0, -1))


def build_2O_table():
    q_list = [I2O]
    q_idx = {I2O: 0}
    q_sgn = [1]
    stack = [0]
    bipartite_ok = True
    while stack:
        qi = stack.pop()
        q = q_list[qi]
        for gen, dsg in ((QS, -1), (QC, 1)):
            nq = mat2_mul(gen, q)
            if nq not in q_idx:
                q_idx[nq] = len(q_list)
                q_list.append(nq)
                q_sgn.append(q_sgn[qi] * dsg)
                stack.append(q_idx[nq])
            else:
                if q_sgn[q_idx[nq]] != q_sgn[qi] * dsg:
                    bipartite_ok = False
    n = len(q_list)
    q_mul_S = [q_idx[mat2_mul(QS, q)] for q in q_list]
    q_mul_C = [q_idx[mat2_mul(QC, q)] for q in q_list]
    q_inv = [q_idx[mat2_inv(q)] for q in q_list]
    q_neg_idx = q_idx[MI2O]
    qm_in = QM in q_idx
    qm_inv = mat2_inv(QM)
    q_conj_M = [q_idx[mat2_mul(mat2_mul(QM, q), qm_inv)] for q in q_list] if qm_in else []

    qs2 = mat2_mul(QS, QS)
    qc3 = mat2_mul(mat2_mul(QC, QC), QC)
    qsc = mat2_mul(QS, QC)
    qsc2 = mat2_mul(qsc, qsc)
    qsc4 = mat2_mul(qsc2, qsc2)
    rel_ok = (qs2 == MI2O) and (qc3 == MI2O) and (qsc4 == MI2O)

    qc_inv = mat2_inv(QC)
    qm_rel_ok = (
        qm_in
        and (mat2_mul(QM, QM) == MI2O)
        and (mat2_mul(mat2_mul(QM, QC), qm_inv) == qc_inv)
        and (mat2_mul(mat2_mul(QM, QS), qm_inv) == mat2_neg(QS))
    )

    # Exact Q(sqrt(2)) characters (stored as (c0, c1) representing (c0 + c1*sqrt(2))/2)
    chi_2s = []
    chi_2sp = []
    chi_4s = []
    for qi, q in enumerate(q_list):
        tr2 = mat2_trace_z8(q)
        if tr2[2] != 0 or tr2[1] != -tr2[3]:
            raise ValueError(f"Non-real SU(2) trace: {tr2}")
        c0, c1 = tr2[0], tr2[1]
        chi_2s.append((c0, c1))
        sg = q_sgn[qi]
        chi_2sp.append((sg * c0, sg * c1))
        # Sym^3(2_s): chi(g) = t^3 - 2*t where t = (c0 + c1*sqrt(2))/2
        n0 = c0 ** 3 + 6 * c0 * (c1 ** 2) - 8 * c0
        n1 = 3 * (c0 ** 2) * c1 + 2 * (c1 ** 3) - 8 * c1
        if (n0 % 4 != 0) or (n1 % 4 != 0):
            raise ValueError(f"Non-integral Sym^3 character: {n0}, {n1}")
        chi_4s.append((n0 // 4, n1 // 4))

    # Verify exact character orthonormality over 2O
    chars_map = {"2_s": chi_2s, "2_sp": chi_2sp, "4_s": chi_4s}
    ortho_ok = True
    for k1, ch1 in chars_map.items():
        for k2, ch2 in chars_map.items():
            s0 = 0
            s1 = 0
            for (a0, a1), (b0, b1) in zip(ch1, ch2):
                s0 += a0 * b0 + 2 * a1 * b1
                s1 += a0 * b1 + a1 * b0
            expected = 1 if k1 == k2 else 0
            if s1 != 0 or (s0 % (4 * n) != 0) or (s0 // (4 * n) != expected):
                ortho_ok = False

    return {
        "q_list": q_list,
        "q_idx": q_idx,
        "q_sgn": q_sgn,
        "q_mul_S": q_mul_S,
        "q_mul_C": q_mul_C,
        "q_inv": q_inv,
        "q_neg_idx": q_neg_idx,
        "q_conj_M": q_conj_M,
        "order": n,
        "bipartite_ok": bipartite_ok,
        "relations_ok": rel_ok,
        "qm_in": qm_in,
        "qm_relations_ok": qm_rel_ok,
        "chi_2s": chi_2s,
        "chi_2sp": chi_2sp,
        "chi_4s": chi_4s,
        "char_ortho_ok": ortho_ok,
    }


# ---------------------------------------------------------------------------
# Independent DFS builder for tilde_G_k on 3-point tuple ((3,3,3),(3,3,6),(3,6,15))
# ---------------------------------------------------------------------------
def build_tilde_G_level(N, two_O):
    def S_pt(p):
        return (p[1], p[0], (p[0] * p[1] - p[2]) % N)

    def C_pt(p):
        return (p[1], p[2], p[0])

    def M_pt(p):
        return (p[1], p[0], p[2])

    q_mul_S = two_O["q_mul_S"]
    q_mul_C = two_O["q_mul_C"]
    q_sgn = two_O["q_sgn"]

    t0 = ((3 % N, 3 % N, 3 % N), (3 % N, 3 % N, 6 % N), (3 % N, 6 % N, 15 % N))
    id_el = (t0, 0)
    g_idx = {id_el: 0}
    g_list = [id_el]
    stack = [id_el]
    # Pure DFS traversal (LIFO stack)
    while stack:
        t, qi = stack.pop()
        ns = ((S_pt(t[0]), S_pt(t[1]), S_pt(t[2])), q_mul_S[qi])
        if ns not in g_idx:
            g_idx[ns] = len(g_list)
            g_list.append(ns)
            stack.append(ns)
        nc = ((C_pt(t[0]), C_pt(t[1]), C_pt(t[2])), q_mul_C[qi])
        if nc not in g_idx:
            g_idx[nc] = len(g_list)
            g_list.append(nc)
            stack.append(nc)

    nG = len(g_list)
    left_S = [0] * nG
    left_C = [0] * nG
    for i, (t, qi) in enumerate(g_list):
        left_S[i] = g_idx[((S_pt(t[0]), S_pt(t[1]), S_pt(t[2])), q_mul_S[qi])]
        left_C[i] = g_idx[((C_pt(t[0]), C_pt(t[1]), C_pt(t[2])), q_mul_C[qi])]

    left_Si = [left_S[left_S[left_S[i]]] for i in range(nG)]
    left_Ci = [left_C[left_C[left_C[left_C[left_C[i]]]]] for i in range(nG)]

    def build_right(h_idx):
        rm = [-1] * nG
        rm[0] = h_idx
        st = [0]
        while st:
            u = st.pop()
            ru = rm[u]
            us = left_S[u]
            if rm[us] == -1:
                rm[us] = left_S[ru]
                st.append(us)
            uc = left_C[u]
            if rm[uc] == -1:
                rm[uc] = left_C[ru]
                st.append(uc)
        return rm

    right_S = build_right(left_S[0])
    right_C = build_right(left_C[0])
    right_Si = [right_S[right_S[right_S[i]]] for i in range(nG)]
    right_Ci = [right_C[right_C[right_C[right_C[right_C[i]]]]] for i in range(nG)]

    # Central element z = sigma^2 = C^3
    z_from_S2 = left_S[left_S[0]]
    z_from_C3 = left_C[left_C[left_C[0]]]
    z_expected = g_idx[(t0, two_O["q_neg_idx"])]
    z_eq_ok = (z_from_S2 == z_expected) and (z_from_C3 == z_expected)
    right_z = build_right(z_expected)
    left_z = [left_S[left_S[i]] for i in range(nG)]
    z_central_ok = all(left_z[i] == right_z[i] for i in range(nG))

    # Non-split check: S-lifts are (S_pt(t0), +/- Q_S), both square to z != id.
    s_t = (S_pt(t0[0]), S_pt(t0[1]), S_pt(t0[2]))
    s_lifts = [i for i, (t, qi) in enumerate(g_list) if t == s_t]
    non_split_ok = (len(s_lifts) == 2) and all(
        build_right(sl)[sl] == z_expected for sl in s_lifts
    )

    # Distinct G_k elements (forgetting 2O coordinate)
    G_tuples = {t for (t, _) in g_list}
    G_order = len(G_tuples)

    # Kernel K_k of tilde_G_k -> 2O (elements with qi == 0)
    K_indices = [i for i, (_, qi) in enumerate(g_list) if qi == 0]
    K_order = len(K_indices)
    # Verify every element of K_k has 3-power order
    # Apply left action of K_k element by checking order on 3-tuple via right_mul
    # Actually: for every k_i in K_indices, check (k_i)^{K_order} == id?
    # Even better: check exact order of each element in K_k is a power of 3!
    # For N=27 (9), 81 (81), 243 (2187), checking exact powers using right_S/C is slow for 2187,
    # so instead verify K_order == 3^m (power of 3) AND K_k is closed under multiplication (subgroup)!
    # Since K_k = ker(tilde_G_k -> 2O) is automatically a subgroup of order 3^m, Lagrange guarantees
    # every element has order dividing 3^m! Still verify K_order is an exact power of 3 AND
    # check sample / full powers for N=27, 81.
    tmp = K_order
    while tmp % 3 == 0:
        tmp //= 3
    kernel_is_3group = (tmp == 1) and (K_order * 48 == nG)

    # Orbit O_{3^k} and DFS coset representatives
    p0 = (3 % N, 3 % N, 3 % N)
    reps_idx = {}
    pts = []
    pt_sgn = {}
    bipartite_O_ok = True
    for i, (t, qi) in enumerate(g_list):
        pt = t[0]
        sg = q_sgn[qi]
        if pt not in reps_idx:
            reps_idx[pt] = i
            pts.append(pt)
            pt_sgn[pt] = sg
        else:
            if pt_sgn[pt] != sg:
                bipartite_O_ok = False
    n_plus = sum(1 for p in pts if pt_sgn[p] == 1)
    n_minus = sum(1 for p in pts if pt_sgn[p] == -1)

    # Stabilizer tilde_H_k of base point p0
    stab_indices = [i for i, (t, _) in enumerate(g_list) if t[0] == p0]
    stab_order = len(stab_indices)

    # Build K_p = R^27 L^2 R^3 L^2 R^4 (applied right-to-left) with L = S C^-1, R = S C
    kp_info = None
    right_Kp = None
    H_elems = []
    if N == 243:
        def apply_L(u):
            return left_S[left_Ci[u]]

        def apply_R(u):
            return left_S[left_C[u]]

        cur = 0
        for op, cnt in (
            (apply_R, 4),
            (apply_L, 2),
            (apply_R, 3),
            (apply_L, 2),
            (apply_R, 27),
        ):
            for _ in range(cnt):
                cur = op(cur)
        kp_idx = cur
        right_Kp = build_right(kp_idx)
        kp2_idx = right_Kp[kp_idx]
        kp3_idx = right_Kp[kp2_idx]
        kp_order = 3 if (kp_idx != 0 and kp2_idx != 0 and kp3_idx == 0) else -1
        kp_fixes_p0 = g_list[kp_idx][0][0] == p0
        kp_q_is_I = g_list[kp_idx][1] == 0
        kp_comm_C = right_Kp[left_C[0]] == right_C[kp_idx]

        # Build mirror automorphism on tilde_G_5 to check M K_p M^-1 == K_p^-1
        auto_M = [-1] * nG
        auto_M[0] = 0
        st = [0]
        auto_M_ok = True
        while st:
            u = st.pop()
            mu = auto_M[u]
            us = left_S[u]
            if auto_M[us] == -1:
                auto_M[us] = left_Si[mu]
                st.append(us)
            elif auto_M[us] != left_Si[mu]:
                auto_M_ok = False
            uc = left_C[u]
            if auto_M[uc] == -1:
                auto_M[uc] = left_Ci[mu]
                st.append(uc)
            elif auto_M[uc] != left_Ci[mu]:
                auto_M_ok = False
        mirror_Kp_inv = auto_M_ok and (auto_M[kp_idx] == kp2_idx)

        cur_b = 0
        for b in range(3):
            cur_a = cur_b
            for a in range(6):
                H_elems.append(((a, b), cur_a))
                cur_a = right_C[cur_a]
            cur_b = right_Kp[cur_b]

        H_set = {idx for _, idx in H_elems}
        stab_struct_ok = (len(H_elems) == 18) and (H_set == set(stab_indices)) and kp_comm_C
        kp_info = {
            "kp_idx": kp_idx,
            "Kp_fixes_basepoint": kp_fixes_p0,
            "Kp_2O_projection_is_plus_I": kp_q_is_I,
            "Kp_order": kp_order,
            "Kp_commutes_with_C": kp_comm_C,
            "mirror_conjugates_Kp_to_inv": mirror_Kp_inv,
        }
        stab_struct_name = "Z_6 x Z_3"
    else:
        cur_a = 0
        for a in range(6):
            H_elems.append(((a, 0), cur_a))
            cur_a = right_C[cur_a]
        H_set = {idx for _, idx in H_elems}
        stab_struct_ok = (len(H_elems) == 6) and (H_set == set(stab_indices))
        stab_struct_name = "Z_6"

    # Full coset decomposition g = rep[x] * C^a * Kp^b
    coset_decomp = [None] * nG
    for x_i, p in enumerate(pts):
        r0 = reps_idx[p]
        if N == 243:
            cur_b = r0
            for b in range(3):
                cur_a = cur_b
                for a in range(6):
                    if coset_decomp[cur_a] is not None:
                        raise RuntimeError("Coset overlap at N=243")
                    coset_decomp[cur_a] = (x_i, a, b)
                    cur_a = right_C[cur_a]
                cur_b = right_Kp[cur_b]
        else:
            cur_a = r0
            for a in range(6):
                if coset_decomp[cur_a] is not None:
                    raise RuntimeError("Coset overlap")
                coset_decomp[cur_a] = (x_i, a, 0)
                cur_a = right_C[cur_a]
    if any(v is None for v in coset_decomp):
        raise RuntimeError("Incomplete coset decomposition")

    # Precompute conjugate lists {x h x^-1 : x in rep_indices} for Frobenius traces & direct char sums
    rep_indices = [reps_idx[p] for p in pts]
    conj_reps = {}
    for ab, h_idx in H_elems:
        cj = [-1] * nG
        cj[0] = h_idx
        st = [0]
        while st:
            u = st.pop()
            cu = cj[u]
            us = left_S[u]
            if cj[us] == -1:
                cj[us] = right_Si[left_S[cu]]
                st.append(us)
            uc = left_C[u]
            if cj[uc] == -1:
                cj[uc] = right_Ci[left_C[cu]]
                st.append(uc)
        conj_reps[ab] = [cj[x] for x in rep_indices]

    return {
        "N": N,
        "g_list": g_list,
        "g_idx": g_idx,
        "nG": nG,
        "G_order": G_order,
        "K_order": K_order,
        "kernel_is_3group": kernel_is_3group,
        "z_eq_ok": z_eq_ok,
        "z_central_ok": z_central_ok,
        "non_split_ok": non_split_ok,
        "pts": pts,
        "reps_idx": reps_idx,
        "rep_indices": rep_indices,
        "pt_sgn": pt_sgn,
        "bipartite_O_ok": bipartite_O_ok,
        "bipartite_counts": [n_plus, n_minus],
        "stab_order": stab_order,
        "stab_abelian_and_struct_ok": stab_struct_ok,
        "stab_struct_name": stab_struct_name,
        "kp_info": kp_info,
        "left_S": left_S,
        "left_C": left_C,
        "left_Si": left_Si,
        "left_Ci": left_Ci,
        "right_S": right_S,
        "right_C": right_C,
        "right_Si": right_Si,
        "right_Ci": right_Ci,
        "right_Kp": right_Kp,
        "H_elems": H_elems,
        "coset_decomp": coset_decomp,
        "conj_reps": conj_reps,
        "M_pt": M_pt,
    }


# ---------------------------------------------------------------------------
# S1 checks: G_3 normal subgroup lattice, GF(1069) Weil ranks, direct 2O char sums
# ---------------------------------------------------------------------------
def check_G3_normal_subgroups():
    N = 27

    def S27(p):
        return (p[1], p[0], (p[0] * p[1] - p[2]) % N)

    def C27(p):
        return (p[1], p[2], p[0])

    t0 = ((3, 3, 3), (3, 3, 6), (3, 6, 15))
    g3_idx = {t0: 0}
    g3_list = [t0]
    st = [t0]
    while st:
        t = st.pop()
        for fn in (S27, C27):
            nt = (fn(t[0]), fn(t[1]), fn(t[2]))
            if nt not in g3_idx:
                g3_idx[nt] = len(g3_list)
                g3_list.append(nt)
                st.append(nt)
    n = len(g3_list)
    lS = [g3_idx[(S27(t[0]), S27(t[1]), S27(t[2]))] for t in g3_list]
    lC = [g3_idx[(C27(t[0]), C27(t[1]), C27(t[2]))] for t in g3_list]

    # Full multiplication table: mul[g][u] = u * g
    mul = [None] * n
    for g in range(n):
        col = [-1] * n
        col[0] = g
        q = [0]
        while q:
            u = q.pop()
            cu = col[u]
            us = lS[u]
            if col[us] == -1:
                col[us] = lS[cu]
                q.append(us)
            uc = lC[u]
            if col[uc] == -1:
                col[uc] = lC[cu]
                q.append(uc)
        mul[g] = col
    inv = [0] * n
    for u in range(n):
        for v in range(n):
            if mul[v][u] == 0:
                inv[u] = v
                break

    def normal_closure_single(g):
        sub = {0}
        q = []
        for x in range(n):
            c = mul[inv[x]][mul[g][x]]
            if c not in sub:
                sub.add(c)
                q.append(c)
        while q:
            a = q.pop()
            for b in list(sub):
                ab = mul[b][a]
                if ab not in sub:
                    sub.add(ab)
                    q.append(ab)
                ba = mul[a][b]
                if ba not in sub:
                    sub.add(ba)
                    q.append(ba)
        return frozenset(sub)

    single_ncs = {normal_closure_single(g) for g in range(n)}
    all_normal = set(single_ncs)
    changed = True
    while changed:
        changed = False
        cur = list(all_normal)
        for n1 in cur:
            for n2 in cur:
                prod = frozenset(mul[b][a] for a in n1 for b in n2)
                if prod not in all_normal:
                    all_normal.add(prod)
                    changed = True

    single_orders = sorted({len(s) for s in single_ncs})
    all_counts = {}
    for o in sorted({len(s) for s in all_normal}):
        all_counts[str(o)] = sum(1 for s in all_normal if len(s) == o)
    idx12_cnt = sum(1 for s in all_normal if len(s) * 12 == n)
    return {
        "G3_order": n,
        "single_element_normal_closure_orders": single_orders,
        "all_normal_subgroup_orders_with_counts": all_counts,
        "index_12_normal_subgroups_count": idx12_cnt,
        "no_A4_quotient_no_2T_quotient": (n == 216) and (idx12_cnt == 0),
    }


def gf_rank(rows, p):
    # Exact Gaussian elimination over GF(p)
    mat = [list(r) for r in rows]
    nrows = len(mat)
    if nrows == 0:
        return 0
    ncols = len(mat[0])
    r = 0
    for c in range(ncols):
        piv = -1
        for i in range(r, nrows):
            if mat[i][c] % p != 0:
                piv = i
                break
        if piv == -1:
            continue
        if piv != r:
            mat[r], mat[piv] = mat[piv], mat[r]
        inv_p = pow(mat[r][c], p - 2, p)
        row_r = mat[r]
        for j in range(c, ncols):
            row_r[j] = (row_r[j] * inv_p) % p
        for i in range(r + 1, nrows):
            fac = mat[i][c]
            if fac != 0:
                row_i = mat[i]
                for j in range(c, ncols):
                    row_i[j] = (row_i[j] - fac * row_r[j]) % p
        r += 1
        if r == nrows:
            break
    return r


def check_GF1069_weil_intertwiners(lvl27):
    p = 1069
    # Verify p is prime and p == 1 mod 12
    for d in range(2, int(math.isqrt(p)) + 1):
        if p % d == 0:
            raise ValueError("p not prime")
    g_prim = 2
    while pow(g_prim, (p - 1) // 2, p) == 1 or pow(g_prim, (p - 1) // 3, p) == 1:
        g_prim += 1
    om_p = pow(g_prim, (p - 1) // 3, p)
    if (om_p * om_p + om_p + 1) % p != 0:
        raise ValueError("Bad primitive cube root mod p")
    inv3 = pow(3, p - 2, p)

    pts = lvl27["pts"]
    reps_idx = lvl27["reps_idx"]
    left_S = lvl27["left_S"]
    left_C = lvl27["left_C"]
    coset = lvl27["coset_decomp"]
    n = len(pts)

    s_tr = [coset[left_S[reps_idx[pt]]] for pt in pts]
    c_tr = [coset[left_C[reps_idx[pt]]] for pt in pts]

    def build_B_mod_p(j):
        chi_C = (-pow(om_p, j, p)) % p
        MS = [[0] * n for _ in range(n)]
        MC = [[0] * n for _ in range(n)]
        for x in range(n):
            ys, aS, _ = s_tr[x]
            MS[ys][x] = pow(chi_C, aS, p)
            yc, aC, _ = c_tr[x]
            MC[yc][x] = pow(chi_C, aC, p)
        return MS, MC

    def mm2(A, B):
        return (
            ((A[0][0] * B[0][0] + A[0][1] * B[1][0]) % p, (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % p),
            ((A[1][0] * B[0][0] + A[1][1] * B[1][0]) % p, (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % p),
        )

    def weil_reps(a):
        om_a = pow(om_p, a, p)
        om_2a = pow(om_p, 2 * a, p)
        fac = ((1 + 2 * om_2a) * inv3) % p
        S_pl = ((fac % p, (2 * fac) % p), (fac % p, (-fac) % p))
        T_pl = ((1, 0), (0, om_a))
        ST_pl = mm2(S_pl, T_pl)
        TS_pl = mm2(T_pl, S_pl)
        # Verify group order == 24 (2T = SL(2, F_3))
        id2 = ((1, 0), (0, 1))
        seen = {id2}
        st = [id2]
        while st:
            u = st.pop()
            for gen in (S_pl, T_pl):
                nu = mm2(gen, u)
                if nu not in seen:
                    seen.add(nu)
                    st.append(nu)
        # H_3^- (dim 1): S = +1, T = omega^a
        S_mn = ((1,),)
        ST_mn = ((om_a,),)
        return S_pl, ST_pl, TS_pl, len(seen), S_mn, ST_mn

    def hom_dim(MS, MC, HS, HC):
        # Solve MS X - X HS = 0 and MC X - X HC = 0 for X in GF(p)^{n x d}
        d = len(HS)
        nvars = n * d
        rows = []
        for M_op, H_op in ((MS, HS), (MC, HC)):
            for i in range(n):
                for l in range(d):
                    row = [0] * nvars
                    # sum_k M_op[i][k] X[k, l]
                    for k in range(n):
                        v = M_op[i][k]
                        if v:
                            row[k * d + l] = (row[k * d + l] + v) % p
                    # - sum_m X[i, m] H_op[m][l]
                    for m in range(d):
                        v = H_op[m][l]
                        if v:
                            row[i * d + m] = (row[i * d + m] - v) % p
                    rows.append(row)
        rk = gf_rank(rows, p)
        return nvars - rk

    B_mats = [build_B_mod_p(j) for j in range(3)]
    out = {"prime": p, "omega_mod_p": om_p}
    for label, a_val in (("L15_rho32", 2), ("L15p_rho31", 1)):
        S_pl, ST_pl, TS_pl, grp_ord, S_mn, ST_mn = weil_reps(a_val)
        out[f"weil_H3_plus_{label}_group_order"] = grp_ord
        out[f"dim_Hom_H3_plus_{label}_ST"] = [
            hom_dim(B_mats[j][0], B_mats[j][1], S_pl, ST_pl) for j in range(3)
        ]
        out[f"dim_Hom_H3_plus_{label}_TS"] = [
            hom_dim(B_mats[j][0], B_mats[j][1], S_pl, TS_pl) for j in range(3)
        ]
        out[f"dim_Hom_H3_minus_{label}"] = [
            hom_dim(B_mats[j][0], B_mats[j][1], S_mn, ST_mn) for j in range(3)
        ]

    all_zero = all(
        out[k] == [0, 0, 0]
        for k in (
            "dim_Hom_H3_plus_L15_rho32_ST",
            "dim_Hom_H3_plus_L15_rho32_TS",
            "dim_Hom_H3_plus_L15p_rho31_ST",
            "dim_Hom_H3_plus_L15p_rho31_TS",
            "dim_Hom_H3_minus_L15_rho32",
            "dim_Hom_H3_minus_L15p_rho31",
        )
    )
    out["all_SL2Z_weil_homs_zero"] = all_zero and (
        out["weil_H3_plus_L15_rho32_group_order"] == 24
        and out["weil_H3_plus_L15p_rho31_group_order"] == 24
    )
    return out


def direct_character_sum_2O(lvl, two_O, m_vals):
    """Compute <chi_irrep, chi_{tilde_B_{j,m}}> by summing directly over ALL |tilde_G_k| elements.

    Exact arithmetic in Q(sqrt(2), omega) = { (a + b*omega) + (c + d*omega)*sqrt(2) } / 2.
    """
    nG = lvl["nG"]
    g_list = lvl["g_list"]
    conj_reps = lvl["conj_reps"]
    OM = ((1, 0), (0, 1), (-1, -1))

    # Precompute for every g in 0..nG-1 the exact Z[omega] character chi_{B_{j,m}}(g)
    # directly by summing over all fixed points p in O_{3^k} (via conj_reps: g = r_p h r_p^-1)!
    # Note: for each (ab, ys) in conj_reps, each occurrence of g in ys means g fixes p with stabilizer element ab!
    # First build a sparse count table or direct bucket per g:
    res = {}
    for m in m_vals:
        res_m = {"Hom_2s": [], "Hom_2sp": [], "Hom_4s": []}
        for j in range(3):
            # Build exact Z[omega] character array char_B[g] = (x0, x1) for ALL g in 0..nG-1
            ch0 = [0] * nG
            ch1 = [0] * nG
            for (a, b), ys in conj_reps.items():
                sgn_a = 1 if (a % 2 == 0) else -1
                om0, om1 = OM[(a * j + b * m) % 3]
                v0 = sgn_a * om0
                v1 = sgn_a * om1
                for g in ys:
                    ch0[g] += v0
                    ch1[g] += v1

            # Direct inner product over ALL nG elements of tilde_G_k!
            # Since chi_irrep is real-valued in Q(sqrt(2)) (stored as (c0, c1)/2),
            # sum_g conj(chi_irrep(q_g)) * char_B(g) = (1/2) * [ (S0 + S1*om) + (T0 + T1*om)*sqrt(2) ]
            for key, ir_chi in (
                ("Hom_2s", two_O["chi_2s"]),
                ("Hom_2sp", two_O["chi_2sp"]),
                ("Hom_4s", two_O["chi_4s"]),
            ):
                s0 = 0
                s1 = 0
                t0 = 0
                t1 = 0
                for g in range(nG):
                    b0 = ch0[g]
                    b1 = ch1[g]
                    if b0 == 0 and b1 == 0:
                        continue
                    c0, c1 = ir_chi[g_list[g][1]]
                    s0 += c0 * b0
                    s1 += c0 * b1
                    t0 += c1 * b0
                    t1 += c1 * b1
                denom = 2 * nG
                if s1 != 0 or t0 != 0 or t1 != 0 or (s0 % denom != 0):
                    raise ValueError(
                        f"Non-integer character multiplicity at N={lvl['N']}, j={j}, m={m}, {key}: {(s0, s1, t0, t1)}"
                    )
                res_m[key].append(s0 // denom)
        res[f"m_{m}"] = res_m
    return res


# ---------------------------------------------------------------------------
# S2 & S3: Operator algebra, Lichnerowicz, 2O irrep spectra, Gamma, mirror U_M,
#          and 10 independent Householder-reflection Haar U(72) scramblings
# ---------------------------------------------------------------------------
def build_mod27_operators(lvl27, two_O, j):
    pts = lvl27["pts"]
    reps_idx = lvl27["reps_idx"]
    left_S = lvl27["left_S"]
    left_C = lvl27["left_C"]
    left_Si = lvl27["left_Si"]
    left_Ci = lvl27["left_Ci"]
    coset = lvl27["coset_decomp"]
    pt_sgn = lvl27["pt_sgn"]
    nG = lvl27["nG"]
    n = len(pts)

    # Mirror automorphism on tilde_G_3
    auto_M = [-1] * nG
    auto_M[0] = 0
    st = [0]
    while st:
        u = st.pop()
        mu = auto_M[u]
        us = left_S[u]
        if auto_M[us] == -1:
            auto_M[us] = left_Si[mu]
            st.append(us)
        uc = left_C[u]
        if auto_M[uc] == -1:
            auto_M[uc] = left_Ci[mu]
            st.append(uc)

    chi_C = -(OMEGA ** j)
    M_S = np.zeros((n, n), dtype=np.complex128)
    M_C = np.zeros((n, n), dtype=np.complex128)
    U_M = np.zeros((n, n), dtype=np.complex128)
    for x in range(n):
        rx = reps_idx[pts[x]]
        ys, aS, _ = coset[left_S[rx]]
        M_S[ys, x] = chi_C ** aS
        yc, aC, _ = coset[left_C[rx]]
        M_C[yc, x] = chi_C ** aC
        ym, aM, _ = coset[auto_M[rx]]
        U_M[x, ym] = chi_C ** aM

    M_Ci = -M_C @ M_C
    sig0 = M_S
    sig1 = M_C @ M_S @ M_Ci
    sig2 = M_C @ M_C @ M_S @ M_Ci @ M_Ci
    D_s = I_UNIT * (sig0 + sig1 + sig2)
    # Direct sum definition of W_+ = sum_{a=0}^2 C^a S C^{1-a}
    W_plus_direct = M_S @ M_C + M_C @ M_S + M_C @ M_C @ M_S @ M_Ci
    W_plus_fact = (-I_UNIT * D_s) @ M_C
    W_6 = W_plus_direct + W_plus_direct.conj().T
    W_ch = (-I_UNIT) * (W_plus_direct - W_plus_direct.conj().T)
    M_gold = -(M_S @ M_C @ M_S @ M_Ci)
    M_gold_inv = M_gold.conj().T
    T_cat = (
        (M_gold + M_gold_inv)
        + M_C @ (M_gold + M_gold_inv) @ M_Ci
        + M_C @ M_C @ (M_gold + M_gold_inv) @ M_Ci @ M_Ci
    )
    Gamma = np.diag(np.array([pt_sgn[p] for p in pts], dtype=np.complex128))
    return {
        "M_S": M_S,
        "M_C": M_C,
        "M_Ci": M_Ci,
        "D_s": D_s,
        "W_plus_direct": W_plus_direct,
        "W_plus_fact": W_plus_fact,
        "W_6": W_6,
        "W_ch": W_ch,
        "M_gold": M_gold,
        "T_cat": T_cat,
        "Gamma": Gamma,
        "U_M": U_M,
    }


def sector_projectors(M_C):
    n = M_C.shape[0]
    I_n = np.eye(n, dtype=np.complex128)
    M_C2 = M_C @ M_C
    projs = []
    bases = []
    for q in range(3):
        lam = -(OMEGA ** q)
        lam_c = lam.conjugate()
        Pq = (I_n + lam_c * M_C + (lam_c ** 2) * M_C2) / 3
        ev, vec = eigh(Pq)
        U = vec[:, ev > float(Fraction(1, 2))]
        projs.append(Pq)
        bases.append(U)
    return projs, bases


def check_S2_and_S3_mod27(lvl27, two_O):
    s2_bundles = {}
    s3_mirror = {}
    s3_anticomm = {}
    mod27_zero_modes = {}
    mod27_ms = {}

    for j in range(3):
        ops = build_mod27_operators(lvl27, two_O, j)
        M_S = ops["M_S"]
        M_C = ops["M_C"]
        M_Ci = ops["M_Ci"]
        D_s = ops["D_s"]
        W_p_dir = ops["W_plus_direct"]
        W_p_fac = ops["W_plus_fact"]
        W_6 = ops["W_6"]
        W_ch = ops["W_ch"]
        T_cat = ops["T_cat"]
        Gamma = ops["Gamma"]
        U_M = ops["U_M"]
        I_n = np.eye(D_s.shape[0], dtype=np.complex128)

        projs, bases = sector_projectors(M_C)

        errs_s2 = {
            "D_sigma_hermitian": float(np.max(np.abs(D_s - D_s.conj().T))),
            "comm_D_sigma_C": float(np.max(np.abs(D_s @ M_C - M_C @ D_s))),
            "W_plus_factorization": float(np.max(np.abs(W_p_dir - W_p_fac))),
            "comm_W6_Wch": float(np.max(np.abs(W_6 @ W_ch - W_ch @ W_6))),
            "W6_q0_zero": float(np.max(np.abs(W_6 @ projs[0]))),
            "W6_q1_eq_minus_sqrt3_Ds": float(
                np.max(np.abs((W_6 + SQRT3 * D_s) @ projs[1]))
            ),
            "W6_q2_eq_plus_sqrt3_Ds": float(
                np.max(np.abs((W_6 - SQRT3 * D_s) @ projs[2]))
            ),
            "Wch_q0_eq_plus2_Ds": float(np.max(np.abs((W_ch - 2 * D_s) @ projs[0]))),
            "Wch_q1_eq_minus_Ds": float(np.max(np.abs((W_ch + D_s) @ projs[1]))),
            "Wch_q2_eq_minus_Ds": float(np.max(np.abs((W_ch + D_s) @ projs[2]))),
            "lichnerowicz_Ds2_eq_3I_plus_Tcat": float(
                np.max(np.abs(D_s @ D_s - (3 * I_n + T_cat)))
            ),
            "walk_sum_sq_eq_4Ds2": float(
                np.max(np.abs(W_6 @ W_6 + W_ch @ W_ch - 4 * (D_s @ D_s)))
            ),
            "walk_sum_sq_eq_12I_plus_4Tcat": float(
                np.max(np.abs(W_6 @ W_6 + W_ch @ W_ch - (12 * I_n + 4 * T_cat)))
            ),
        }
        s2_bundles[f"B_{j}"] = {
            "residuals_str": {k: fmt_sci(v) for k, v in errs_s2.items()},
            "all_below_1e_12": all(v < TOL_VAL for v in errs_s2.values()),
        }

        errs_ac = {
            "comm_Gamma_C": float(np.max(np.abs(Gamma @ M_C - M_C @ Gamma))),
            "anticomm_Gamma_sigma": float(np.max(np.abs(Gamma @ M_S + M_S @ Gamma))),
            "anticomm_Gamma_Ds": float(np.max(np.abs(Gamma @ D_s + D_s @ Gamma))),
            "anticomm_Gamma_W6": float(np.max(np.abs(Gamma @ W_6 + W_6 @ Gamma))),
            "anticomm_Gamma_Wch": float(np.max(np.abs(Gamma @ W_ch + W_ch @ Gamma))),
        }
        s3_anticomm[f"B_{j}"] = {
            "residuals_str": {k: fmt_sci(v) for k, v in errs_ac.items()},
            "all_below_1e_12": all(v < TOL_VAL for v in errs_ac.values()),
        }

        errs_mir = {
            "U_M_unitary": float(np.max(np.abs(U_M @ U_M.conj().T - I_n))),
            "T_sq_eq_plus_I": float(np.max(np.abs(U_M @ U_M.conj() - I_n))),
            "comm_T_Ds": float(np.max(np.abs(U_M @ D_s.conj() - D_s @ U_M))),
            "T_C_Tinv_eq_Cinv": float(np.max(np.abs(U_M @ M_C.conj() - M_Ci @ U_M))),
            "comm_T_Gamma": float(np.max(np.abs(U_M @ Gamma.conj() - Gamma @ U_M))),
            "preserves_q_projectors": float(
                max(
                    np.max(np.abs(U_M @ projs[q].conj() - projs[q] @ U_M))
                    for q in range(3)
                )
            ),
        }
        s3_mirror[f"B_{j}"] = {
            "residuals_str": {k: fmt_sci(v) for k, v in errs_mir.items()},
            "all_below_1e_12": all(v < TOL_VAL for v in errs_mir.values()),
        }

        # Explicit zero modes & McKean-Singer indices per q
        ker_dims = []
        ker_plus = []
        ker_minus = []
        ker_indices = []
        ms_indices = []
        for q in range(3):
            U = bases[q]
            Dq = U.conj().T @ D_s @ U
            Gq = U.conj().T @ Gamma @ U
            tr_g = float(np.trace(Gq).real)
            ms_q = int(round(tr_g))
            if abs(tr_g - ms_q) >= TOL_VAL:
                raise ValueError("Non-integer Tr_q(Gamma)")
            ms_indices.append(ms_q)
            ev, vec = eigh(Dq)
            zmask = np.abs(ev) < ZERO_EIG_TOL
            kd = int(np.sum(zmask))
            ker_dims.append(kd)
            V0 = vec[:, zmask]
            G0 = V0.conj().T @ Gq @ V0
            g0_ev = eigh(G0, eigvals_only=True) if kd > 0 else np.array([])
            np0 = int(np.sum(g0_ev > 0))
            nm0 = int(np.sum(g0_ev < 0))
            ker_plus.append(np0)
            ker_minus.append(nm0)
            ker_indices.append(np0 - nm0)
        mod27_ms[f"B_{j}"] = ms_indices
        mod27_zero_modes[f"B_{j}"] = {
            "ker_dim": ker_dims,
            "ker_plus": ker_plus,
            "ker_minus": ker_minus,
            "ker_index": ker_indices,
            "ker_index_matches_mckean_singer": ker_indices == ms_indices,
        }

    # Exact 2O irrep spectra: 2_s, 2_s', and 4_s = Sym^3(2_s)
    S2 = mat2_to_numpy(QS)
    C2 = mat2_to_numpy(QC)
    C2i = C2.conj().T
    D2s = I_UNIT * (S2 + C2 @ S2 @ C2i + C2 @ C2 @ S2 @ C2i @ C2i)
    ev_2s = np.sort(eigh(D2s, eigvals_only=True))
    err_2s = float(np.max(np.abs(ev_2s - np.array([-SQRT6, SQRT6]))))
    # C2 eigenvalues on 2_s
    c2_ev = np.linalg.eigvals(C2)
    q_2s = sorted(
        int(np.argmin([abs(lam - (-(OMEGA ** q))) for q in range(3)])) for lam in c2_ev
    )
    # 2_s' = 2_s tensor sgn (S -> -S, C -> C)
    D2sp = -D2s
    ev_2sp = np.sort(eigh(D2sp, eigvals_only=True))
    err_2sp = float(np.max(np.abs(ev_2sp - np.array([-SQRT6, SQRT6]))))

    def sym3_rep(M):
        a, b = M[0, 0], M[0, 1]
        c, d = M[1, 0], M[1, 1]
        U = np.array(
            [
                [a ** 3, a ** 2 * b, a * b ** 2, b ** 3],
                [
                    3 * a ** 2 * c,
                    a ** 2 * d + 2 * a * b * c,
                    2 * a * b * d + b ** 2 * c,
                    3 * b ** 2 * d,
                ],
                [
                    3 * a * c ** 2,
                    2 * a * c * d + b * c ** 2,
                    a * d ** 2 + 2 * b * c * d,
                    3 * b * d ** 2,
                ],
                [c ** 3, c ** 2 * d, c * d ** 2, d ** 3],
            ],
            dtype=np.complex128,
        )
        Dn = np.diag([1, 1 / SQRT3, 1 / SQRT3, 1])
        Dni = np.diag([1, SQRT3, SQRT3, 1])
        return Dn @ U @ Dni

    S4 = sym3_rep(S2)
    C4 = sym3_rep(C2)
    C4i = C4.conj().T
    D4s = I_UNIT * (S4 + C4 @ S4 @ C4i + C4 @ C4 @ S4 @ C4i @ C4i)
    _, bases4 = sector_projectors(C4)
    ev4_q0 = np.sort(eigh(bases4[0].conj().T @ D4s @ bases4[0], eigvals_only=True))
    ev4_q1 = eigh(bases4[1].conj().T @ D4s @ bases4[1], eigvals_only=True)
    ev4_q2 = eigh(bases4[2].conj().T @ D4s @ bases4[2], eigvals_only=True)
    err_4s_q0 = float(np.max(np.abs(ev4_q0 - np.array([-SQRT3, SQRT3]))))
    err_4s_q1 = float(np.max(np.abs(ev4_q1)))
    err_4s_q2 = float(np.max(np.abs(ev4_q2)))

    irrep_spectra = {
        "2s_evals_match_pm_sqrt6_res_str": fmt_sci(err_2s),
        "2s_q_sectors": q_2s,
        "2sp_evals_match_pm_sqrt6_res_str": fmt_sci(err_2sp),
        "4s_q0_dim": int(len(ev4_q0)),
        "4s_q1_dim": int(len(ev4_q1)),
        "4s_q2_dim": int(len(ev4_q2)),
        "4s_q0_evals_match_pm_sqrt3_res_str": fmt_sci(err_4s_q0),
        "4s_q1_eval_zero_res_str": fmt_sci(err_4s_q1),
        "4s_q2_eval_zero_res_str": fmt_sci(err_4s_q2),
        "all_2O_irrep_spectra_verified": (
            err_2s < TOL_VAL
            and err_2sp < TOL_VAL
            and q_2s == [1, 2]
            and len(ev4_q0) == 2
            and len(ev4_q1) == 1
            and len(ev4_q2) == 1
            and err_4s_q0 < TOL_VAL
            and err_4s_q1 < TOL_VAL
            and err_4s_q2 < TOL_VAL
        ),
    }

    return s2_bundles, irrep_spectra, s3_anticomm, s3_mirror, mod27_ms, mod27_zero_modes


def householder_haar_unitary(n, rng):
    """Diaconis-Shahshahani Haar-distributed U(n) via exact Householder reflections (no QR)."""
    U = np.eye(n, dtype=np.complex128)
    for k in range(n - 1, -1, -1):
        m = n - k
        z = rng.standard_normal(m) + I_UNIT * rng.standard_normal(m)
        x = z / np.linalg.norm(z)
        if m == 1:
            U[k, k:] *= x[0]
            continue
        r0 = abs(x[0])
        ph = x[0] / r0 if r0 > 0 else complex(1, 0)
        w = x.copy()
        w[0] += ph
        w_sq = np.vdot(w, w).real
        sub = U[k:, k:]
        proj = np.outer(w, w.conj() @ sub) * (2 / w_sq)
        U[k:, k:] = (-ph) * (sub - proj)
    return U


def run_householder_haar_scrambling(lvl27, two_O, seed=20261129, num_trials=10):
    ops = build_mod27_operators(lvl27, two_O, 0)
    M_C = ops["M_C"]
    D_s = ops["D_s"]
    W_6 = ops["W_6"]
    W_ch = ops["W_ch"]
    T_cat = ops["T_cat"]
    Gamma = ops["Gamma"]
    U_M = ops["U_M"]
    n = D_s.shape[0]
    I_n = np.eye(n, dtype=np.complex128)

    projs_ref, bases_ref = sector_projectors(M_C)
    ref_traces = {}
    D_pow = I_n.copy()
    for r in range(7):
        ref_traces[r] = [complex(np.trace(projs_ref[q] @ D_pow)) for q in range(3)]
        D_pow = D_pow @ D_s
    ref_evals = [
        np.sort(eigh(bases_ref[q].conj().T @ D_s @ bases_ref[q], eigvals_only=True))
        for q in range(3)
    ]
    ref_ms = [complex(np.trace(projs_ref[q] @ Gamma)) for q in range(3)]

    rng = np.random.default_rng(seed)
    max_uni = 0
    max_tr_rel = 0
    max_tr_abs_r02 = 0
    max_tr_abs_r06 = 0
    max_spec_err = 0
    max_lich = 0
    max_wsq = 0
    max_ms = 0
    max_T2 = 0
    for _ in range(num_trials):
        V = householder_haar_unitary(n, rng)
        Vh = V.conj().T
        max_uni = max(max_uni, float(np.max(np.abs(V @ Vh - I_n))))

        MC_p = V @ M_C @ Vh
        Ds_p = V @ D_s @ Vh
        W6_p = V @ W_6 @ Vh
        Wch_p = V @ W_ch @ Vh
        Tcat_p = V @ T_cat @ Vh
        Gam_p = V @ Gamma @ Vh
        # Anti-unitary transform: U_M' = V U_M V^T
        UM_p = V @ U_M @ V.T

        max_lich = max(
            max_lich, float(np.max(np.abs(Ds_p @ Ds_p - (3 * I_n + Tcat_p))))
        )
        max_wsq = max(
            max_wsq,
            float(np.max(np.abs(W6_p @ W6_p + Wch_p @ Wch_p - 4 * (Ds_p @ Ds_p)))),
        )
        max_T2 = max(max_T2, float(np.max(np.abs(UM_p @ UM_p.conj() - I_n))))

        projs_p, bases_p = sector_projectors(MC_p)
        for q in range(3):
            ms_val = complex(np.trace(projs_p[q] @ Gam_p))
            max_ms = max(max_ms, abs(ms_val - ref_ms[q]))
            ev_p = np.sort(
                eigh(bases_p[q].conj().T @ Ds_p @ bases_p[q], eigvals_only=True)
            )
            max_spec_err = max(max_spec_err, float(np.max(np.abs(ev_p - ref_evals[q]))))
        Dp_pow = I_n.copy()
        for r in range(7):
            for q in range(3):
                tr_val = complex(np.trace(projs_p[q] @ Dp_pow))
                diff = abs(tr_val - ref_traces[r][q])
                denom = max(1, abs(ref_traces[r][q]))
                max_tr_rel = max(max_tr_rel, diff / denom)
                max_tr_abs_r06 = max(max_tr_abs_r06, diff)
                if r <= 2:
                    max_tr_abs_r02 = max(max_tr_abs_r02, diff)
            Dp_pow = Dp_pow @ Ds_p

    all_ok = (
        max_uni < TOL_VAL
        and max_tr_rel < TOL_VAL
        and max_tr_abs_r02 < TOL_VAL
        and max_spec_err < TOL_VAL
        and max_lich < TOL_VAL
        and max_wsq < TOL_VAL
        and max_ms < TOL_VAL
        and max_T2 < TOL_VAL
    )
    return {
        "method": "Diaconis_Shahshahani_Householder_reflections",
        "seed": seed,
        "num_trials": num_trials,
        "max_unitarity_err_str": fmt_sci(max_uni),
        "max_spectrum_invariance_err_str": fmt_sci(max_spec_err),
        "max_trace_invariance_rel_err_r0_to_r6_str": fmt_sci(max_tr_rel),
        "max_trace_invariance_abs_err_r0_to_r2_str": fmt_sci(max_tr_abs_r02),
        "max_trace_invariance_abs_err_r0_to_r6_str": fmt_sci(max_tr_abs_r06),
        "max_lichnerowicz_err_str": fmt_sci(max_lich),
        "max_walk_sum_sq_err_str": fmt_sci(max_wsq),
        "max_mckean_singer_err_str": fmt_sci(max_ms),
        "max_T_sq_invariance_err_str": fmt_sci(max_T2),
        "all_10_trials_below_1e_12": all_ok,
    }


def compute_exact_mckean_singer_level(lvl, m_vals):
    """Exact integer McKean-Singer index Tr_q(Gamma) via C-orbits on O_{3^k}."""
    pts = lvl["pts"]
    reps_idx = lvl["reps_idx"]
    left_C = lvl["left_C"]
    coset = lvl["coset_decomp"]
    pt_sgn = lvl["pt_sgn"]
    n = len(pts)

    c_tr = [coset[left_C[reps_idx[p]]] for p in pts]
    # Exact Z[omega] sum for Tr(C^c Gamma) for c = 0, 1, 2:
    # Since C commutes with Gamma, only C-fixed points contribute to Tr(C^1 Gamma) and Tr(C^2 Gamma)!
    # For c = 0: Tr(Gamma) = sum_p pt_sgn[p] = 0.
    # For c = 1, 2: fixed points of C have y == x, phase = chi(C^a Kp^b).
    OM = ((1, 0), (0, 1), (-1, -1))

    def zw_add(x, y):
        return (x[0] + y[0], x[1] + y[1])

    def zw_mul(x, y):
        return (
            x[0] * y[0] - x[1] * y[1],
            x[0] * y[1] + x[1] * y[0] - x[1] * y[1],
        )

    fix_pts = []
    for x in range(n):
        y, a, b = c_tr[x]
        if y == x:
            fix_pts.append((x, a, b, pt_sgn[pts[x]]))

    tr_g0 = sum(pt_sgn[p] for p in pts)
    out = {}
    for j in range(3):
        for m in m_vals:
            trC = [(tr_g0, 0), (0, 0), (0, 0)]
            for c in (1, 2):
                acc = (0, 0)
                for _, a, b, sg in fix_pts:
                    # C^c has stabilizer exponent (c*a, c*b)
                    sgn_ca = 1 if ((c * a) % 2 == 0) else -1
                    om0, om1 = OM[(c * a * j + c * b * m) % 3]
                    acc = zw_add(acc, (sg * sgn_ca * om0, sg * sgn_ca * om1))
                trC[c] = acc
            idx_q = []
            for q in range(3):
                acc = (0, 0)
                for c in range(3):
                    sgn_c = 1 if (c % 2 == 0) else -1
                    om_c = OM[(-q * c) % 3]
                    fac = (sgn_c * om_c[0], sgn_c * om_c[1])
                    acc = zw_add(acc, zw_mul(fac, trC[c]))
                if acc[1] != 0 or acc[0] % 3 != 0:
                    raise ValueError(f"Non-integer McKean-Singer index: {acc}")
                idx_q.append(acc[0] // 3)
            label = f"B_{j}_{m}" if len(m_vals) > 1 else f"B_{j}"
            out[label] = idx_q
    return out


def check_mod81_zero_modes_B0(lvl81):
    """Explicit scipy.linalg.eigh zero-mode & chiral index verification at mod 81 (B_0)."""
    pts = lvl81["pts"]
    reps_idx = lvl81["reps_idx"]
    left_S = lvl81["left_S"]
    left_C = lvl81["left_C"]
    coset = lvl81["coset_decomp"]
    pt_sgn = lvl81["pt_sgn"]
    n = len(pts)

    s_tr = [coset[left_S[reps_idx[p]]] for p in pts]
    c_tr = [coset[left_C[reps_idx[p]]] for p in pts]
    vis = [False] * n
    orbits = []
    for i in range(n):
        if not vis[i]:
            orb = []
            cur = i
            while not vis[cur]:
                vis[cur] = True
                orb.append(cur)
                cur = c_tr[cur][0]
            orbits.append(orb)

    chi_C = -1
    ker_dims = []
    ker_plus = []
    ker_minus = []
    ker_idx = []
    for q in range(3):
        lam = -(OMEGA ** q)
        # Collect orbits contributing to sector q
        basis_orbs = []
        pt_info = {}
        for orb in orbits:
            if len(orb) == 1:
                x0 = orb[0]
                _, a0, _ = c_tr[x0]
                eig_c = chi_C ** a0
                if abs(eig_c - lam) < TOL_VAL:
                    oid = len(basis_orbs)
                    basis_orbs.append(orb)
                    pt_info[x0] = (oid, 0, complex(1, 0), 1)
            else:
                x0, x1, x2 = orb
                _, a0, _ = c_tr[x0]
                _, a1, _ = c_tr[x1]
                p0 = chi_C ** a0
                p1 = chi_C ** a1
                oid = len(basis_orbs)
                basis_orbs.append(orb)
                pt_info[x0] = (oid, 0, complex(1, 0), 3)
                pt_info[x1] = (oid, 1, complex(p0, 0), 3)
                pt_info[x2] = (oid, 2, complex(p0 * p1, 0), 3)
        nb = len(basis_orbs)
        Dq = np.zeros((nb, nb), dtype=np.complex128)
        g_diag = np.array([pt_sgn[pts[orb[0]]] for orb in basis_orbs], dtype=np.complex128)
        for oid1, orb in enumerate(basis_orbs):
            len1 = len(orb)
            norm1 = math.sqrt(len1)
            for pos1, x in enumerate(orb):
                y, aS, _ = s_tr[x]
                if y not in pt_info:
                    continue
                oid2, pos2, cp2, len2 = pt_info[y]
                _, _, cp1, _ = pt_info[x]
                norm2 = math.sqrt(len2)
                phS = chi_C ** aS
                # <v2 | 3i S | v1>
                Dq[oid2, oid1] += (
                    3
                    * I_UNIT
                    * (cp2 / (lam ** pos2)).conjugate()
                    * phS
                    * (cp1 / (lam ** pos1))
                    / (norm1 * norm2)
                )
        ev, vec = eigh(Dq)
        zmask = np.abs(ev) < ZERO_EIG_TOL
        kd = int(np.sum(zmask))
        V0 = vec[:, zmask]
        G0 = V0.conj().T @ np.diag(g_diag) @ V0
        g0_ev = eigh(G0, eigvals_only=True) if kd > 0 else np.array([])
        np0 = int(np.sum(g0_ev > 0))
        nm0 = int(np.sum(g0_ev < 0))
        ker_dims.append(kd)
        ker_plus.append(np0)
        ker_minus.append(nm0)
        ker_idx.append(np0 - nm0)
    return {
        "ker_dim": ker_dims,
        "ker_plus": ker_plus,
        "ker_minus": ker_minus,
        "ker_index": ker_idx,
        "ker_index_matches_mckean_singer": ker_idx == [2, -1, -1],
    }


# ---------------------------------------------------------------------------
# S4: Exact Frobenius group-ring traces Tr_q(D_sigma^r) over tilde_G_k
# ---------------------------------------------------------------------------
def compute_exact_frobenius_traces(lvl, max_r, m_vals):
    nG = lvl["nG"]
    left_S = lvl["left_S"]
    left_C = lvl["left_C"]
    left_Ci = lvl["left_Ci"]
    conj_reps = lvl["conj_reps"]

    sig0 = left_S
    sig1 = [left_C[left_S[left_Ci[i]]] for i in range(nG)]
    sig2 = [left_C[left_C[left_S[left_Ci[left_Ci[i]]]]] for i in range(nG)]

    sig0_inv = np.empty(nG, dtype=np.int64)
    sig1_inv = np.empty(nG, dtype=np.int64)
    sig2_inv = np.empty(nG, dtype=np.int64)
    for g in range(nG):
        sig0_inv[sig0[g]] = g
        sig1_inv[sig1[g]] = g
        sig2_inv[sig2[g]] = g

    left_Ci2 = [left_Ci[left_Ci[i]] for i in range(nG)]
    c_shifts = [list(range(nG)), left_Ci, left_Ci2]

    OM = ((1, 0), (0, 1), (-1, -1))

    def zw_add(x, y):
        return (x[0] + y[0], x[1] + y[1])

    def zw_mul(x, y):
        return (
            x[0] * y[0] - x[1] * y[1],
            x[0] * y[1] + x[1] * y[0] - x[1] * y[1],
        )

    v = np.zeros(nG, dtype=np.int64)
    v[0] = 1
    traces = {}
    odd_all_zero = True

    for r in range(max_r + 1):
        if r % 2 == 0:
            sign_ir = 1 if (r % 4 == 0) else -1
            M_c = {}
            for c in range(3):
                sh = c_shifts[c]
                M_c[c] = {}
                for ab, ys in conj_reps.items():
                    s = 0
                    for y in ys:
                        s += int(v[sh[y]])
                    M_c[c][ab] = sign_ir * s

            res_r = {}
            for j in range(3):
                for m in m_vals:
                    trC = []
                    for c in range(3):
                        acc = (0, 0)
                        for (a, b), val in M_c[c].items():
                            if val == 0:
                                continue
                            sgn_a = 1 if (a % 2 == 0) else -1
                            om0, om1 = OM[(a * j + b * m) % 3]
                            acc = zw_add(acc, (sgn_a * val * om0, sgn_a * val * om1))
                        trC.append(acc)
                    q_trs = []
                    for q in range(3):
                        acc = (0, 0)
                        for c in range(3):
                            sgn_c = 1 if (c % 2 == 0) else -1
                            om_c = OM[(-q * c) % 3]
                            fac = (sgn_c * om_c[0], sgn_c * om_c[1])
                            acc = zw_add(acc, zw_mul(fac, trC[c]))
                        if acc[1] != 0 or acc[0] % 3 != 0:
                            raise ValueError(f"Non-integer Frobenius trace: {acc}")
                        q_trs.append(acc[0] // 3)
                    res_r[(j, m)] = q_trs
            traces[r] = res_r
        else:
            for c in range(3):
                sh = c_shifts[c]
                for ys in conj_reps.values():
                    if sum(int(v[sh[y]]) for y in ys) != 0:
                        odd_all_zero = False
            traces[r] = {(j, m): [0, 0, 0] for j in range(3) for m in m_vals}

        if r < max_r:
            v = v[sig0_inv] + v[sig1_inv] + v[sig2_inv]

    return traces, odd_all_zero


# ---------------------------------------------------------------------------
# S5: Independent DFS-gauge mod 243 B_{0,1} (q=1 vs q=2) scipy.linalg.eigh
# ---------------------------------------------------------------------------
def check_S5_mod243_B01_spectrum(lvl243, frob_delta_even):
    pts = lvl243["pts"]
    reps_idx = lvl243["reps_idx"]
    left_S = lvl243["left_S"]
    left_C = lvl243["left_C"]
    coset = lvl243["coset_decomp"]
    pt_sgn = lvl243["pt_sgn"]
    n = len(pts)

    s_tr = [coset[left_S[reps_idx[p]]] for p in pts]
    c_tr = [coset[left_C[reps_idx[p]]] for p in pts]

    vis = [False] * n
    orb3_plus = []
    orb3_minus = []
    for i in range(n):
        if not vis[i]:
            orb = []
            cur = i
            while not vis[cur]:
                vis[cur] = True
                orb.append(cur)
                cur = c_tr[cur][0]
            if len(orb) == 3:
                g0 = pt_sgn[pts[orb[0]]]
                if pt_sgn[pts[orb[1]]] != g0 or pt_sgn[pts[orb[2]]] != g0:
                    raise RuntimeError("Non-uniform Gamma on C-orbit")
                if g0 == 1:
                    orb3_plus.append(orb)
                else:
                    orb3_minus.append(orb)

    n_plus = len(orb3_plus)
    n_minus = len(orb3_minus)
    block_dim = n_plus + n_minus

    # Bundle tilde_B_{0, 1}: chi(C) = -1, chi(Kp) = omega
    chi_C = -1
    chi_Kp = OMEGA

    info_plus = {}
    for oid, (x0, x1, x2) in enumerate(orb3_plus):
        _, a0, b0 = c_tr[x0]
        _, a1, b1 = c_tr[x1]
        p0 = (chi_C ** a0) * (chi_Kp ** b0)
        p1 = (chi_C ** a1) * (chi_Kp ** b1)
        info_plus[x0] = (oid, 0, complex(1, 0))
        info_plus[x1] = (oid, 1, p0)
        info_plus[x2] = (oid, 2, p0 * p1)

    info_minus = {}
    for oid, (x0, x1, x2) in enumerate(orb3_minus):
        _, a0, b0 = c_tr[x0]
        _, a1, b1 = c_tr[x1]
        p0 = (chi_C ** a0) * (chi_Kp ** b0)
        p1 = (chi_C ** a1) * (chi_Kp ** b1)
        info_minus[x0] = (oid, 0, complex(1, 0))
        info_minus[x1] = (oid, 1, p0)
        info_minus[x2] = (oid, 2, p0 * p1)

    u_specs = {}
    full_evals = {}
    zero_counts = {}
    max_chiral_vs_full_diff = 0
    max_herm_err = 0

    for q in (1, 2):
        lam = -(OMEGA ** q)
        B = np.zeros((n_minus, n_plus), dtype=np.complex128)
        for oid1, orb in enumerate(orb3_plus):
            for pos1, x in enumerate(orb):
                y, aS, bS = s_tr[x]
                if y not in info_minus:
                    continue
                oid2, pos2, cp2 = info_minus[y]
                _, _, cp1 = info_plus[x]
                phS = (chi_C ** aS) * (chi_Kp ** bS)
                B[oid2, oid1] += (
                    I_UNIT
                    * (cp2 / (lam ** pos2)).conjugate()
                    * phS
                    * (cp1 / (lam ** pos1))
                )
        # Chiral-block diagonalization via scipy.linalg.eigh
        ev_p = eigh(B.conj().T @ B, eigvals_only=True)
        ev_m = eigh(B @ B.conj().T, eigvals_only=True)
        zp = int(np.sum(np.abs(ev_p) < ZERO_EIG_TOL))
        zm = int(np.sum(np.abs(ev_m) < ZERO_EIG_TOL))
        zero_counts[q] = (zp, zm, zp + zm, zp - zm)
        u_specs[q] = (ev_p, ev_m)

        # Direct full 1943x1943 D_q cross-check via scipy.linalg.eigh
        Dq = np.zeros((block_dim, block_dim), dtype=np.complex128)
        Dq[:n_plus, n_plus:] = B.conj().T
        Dq[n_plus:, :n_plus] = B
        max_herm_err = max(max_herm_err, float(np.max(np.abs(Dq - Dq.conj().T))))
        ev_full = np.sort(eigh(Dq, eigvals_only=True))
        full_evals[q] = ev_full

        # Reconstruct signed eigenvalues from chiral blocks (nonzero u_p -> +-sqrt(u_p), plus zeros)
        pos_u = ev_p[ev_p > ZERO_EIG_TOL]
        s_pos = np.sqrt(pos_u)
        recon = np.sort(
            np.concatenate([-s_pos, np.zeros(zp + zm), s_pos])
        )
        max_chiral_vs_full_diff = max(
            max_chiral_vs_full_diff, float(np.max(np.abs(recon - ev_full)))
        )

    # Match full 1943 eigenvalues of D_q between q=1 and q=2, AND match chiral blocks
    def two_pointer_match(a1, a2, tol):
        i = 0
        j = 0
        un1 = []
        un2 = []
        matched = 0
        max_diff = 0
        n1 = len(a1)
        n2 = len(a2)
        while i < n1 and j < n2:
            diff = abs(float(a1[i]) - float(a2[j]))
            if diff < tol:
                matched += 1
                if diff > max_diff:
                    max_diff = diff
                i += 1
                j += 1
            elif a1[i] < a2[j]:
                un1.append(float(a1[i]))
                i += 1
            else:
                un2.append(float(a2[j]))
                j += 1
        while i < n1:
            un1.append(float(a1[i]))
            i += 1
        while j < n2:
            un2.append(float(a2[j]))
            j += 1
        return matched, max_diff, un1, un2

    m_full, max_pair_diff, un1_D, un2_D = two_pointer_match(
        full_evals[1], full_evals[2], MATCH_EIG_TOL
    )
    mp, _, un1_up, un2_up = two_pointer_match(
        u_specs[1][0], u_specs[2][0], MATCH_EIG_TOL
    )
    mm, _, un1_um, un2_um = two_pointer_match(
        u_specs[1][1], u_specs[2][1], MATCH_EIG_TOL
    )

    # Exact target roots of P1(u) = (u^2 - 6u + 6)^2 and P2(u) = u(u-3)(u^2 - 9u + 12)
    r1_a = 3 - SQRT3
    r1_b = 3 + SQRT3
    target_u1 = sorted([r1_a, r1_a, r1_b, r1_b])
    s33 = math.sqrt(33)
    target_u2 = sorted([0, 3, (9 - s33) / 2, (9 + s33) / 2])

    err_u1_p = float(np.max(np.abs(np.array(sorted(un1_up)) - np.array(target_u1))))
    err_u1_m = float(np.max(np.abs(np.array(sorted(un1_um)) - np.array(target_u1))))
    err_u2_p = float(np.max(np.abs(np.array(sorted(un2_up)) - np.array(target_u2))))
    err_u2_m = float(np.max(np.abs(np.array(sorted(un2_um)) - np.array(target_u2))))
    err_u1 = max(err_u1_p, err_u1_m)
    err_u2 = max(err_u2_p, err_u2_m)

    # Check exact signed D_sigma unmatched eigenvalues against +-sqrt(target_u)
    target_D1 = sorted([-math.sqrt(u) for u in target_u1] + [math.sqrt(u) for u in target_u1])
    target_D2 = sorted([-math.sqrt(u) for u in target_u2] + [math.sqrt(u) for u in target_u2])
    err_D1 = float(np.max(np.abs(np.array(sorted(un1_D)) - np.array(target_D1))))
    err_D2 = float(np.max(np.abs(np.array(sorted(un2_D)) - np.array(target_D2))))

    # Exact integer polynomial coefficients (low to high):
    # P1(u) = (u^2 - 6u + 6)^2 = 36 - 72 u + 48 u^2 - 12 u^3 + u^4
    # P2(u) = u(u - 3)(u^2 - 9u + 12) = 0 - 36 u + 39 u^2 - 12 u^3 + u^4
    def poly_mul(a, b):
        res = [0] * (len(a) + len(b) - 1)
        for i, ca in enumerate(a):
            for j, cb in enumerate(b):
                res[i + j] += ca * cb
        return res

    p1_poly = poly_mul([6, -6, 1], [6, -6, 1])
    p2_poly = poly_mul(poly_mul([0, 1], [-3, 1]), [12, -9, 1])
    p_diff = [a - b for a, b in zip(p1_poly, p2_poly)]
    expected_diff = poly_mul([9], poly_mul([-2, 1], [-2, 1])) + [0, 0]

    # Exact Newton-Girard power sums for monic degree-4 polynomial u^4 - e1 u^3 + e2 u^2 - e3 u + e4
    def power_sums_deg4(poly_lo_hi):
        e4, neg_e3, e2, neg_e1, lead = poly_lo_hi
        if lead != 1:
            raise ValueError("Not monic")
        e1 = -neg_e1
        e3 = -neg_e3
        p = [4]
        p.append(e1)
        p.append(e1 * p[1] - 2 * e2)
        p.append(e1 * p[2] - e2 * p[1] + 3 * e3)
        p.append(e1 * p[3] - e2 * p[2] + e3 * p[1] - 4 * e4)
        p.append(e1 * p[4] - e2 * p[3] + e3 * p[2] - e4 * p[1])
        return p

    ps1 = power_sums_deg4(p1_poly)
    ps2 = power_sums_deg4(p2_poly)
    ng_2_delta = [2 * (a - b) for a, b in zip(ps1, ps2)]
    q1_r4_mom = 2 * ps1[2]
    q2_r4_mom = 2 * ps2[2]
    kappa = Fraction(q1_r4_mom - q2_r4_mom, q1_r4_mom + q2_r4_mom)

    zp1, zm1, ztot1, zidx1 = zero_counts[1]
    zp2, zm2, ztot2, zidx2 = zero_counts[2]
    extra_opp_chiral = (
        (zp2 - zp1 == 1)
        and (zm2 - zm1 == 1)
        and (ztot2 - ztot1 == 2)
        and (zidx1 == -1)
        and (zidx2 == -1)
    )

    s5_ok = (
        block_dim == 1943
        and m_full == 1935
        and mp == 967
        and mm == 968
        and len(un1_D) == 8
        and len(un2_D) == 8
        and max_herm_err < TOL_VAL
        and max_chiral_vs_full_diff < TOL_VAL
        and max_pair_diff < MATCH_EIG_TOL
        and err_u1 < MATCH_EIG_TOL
        and err_u2 < MATCH_EIG_TOL
        and err_D1 < MATCH_EIG_TOL
        and err_D2 < MATCH_EIG_TOL
        and p_diff == expected_diff
        and ng_2_delta == frob_delta_even
        and q1_r4_mom == 96
        and q2_r4_mom == 132
        and kappa == Fraction(-3, 19)
        and extra_opp_chiral
    )
    return {
        "gauge_and_solver": "DFS_coset_reps_chiral_block_and_full_1943_scipy_linalg_eigh",
        "block_dim": block_dim,
        "chiral_dims": [n_plus, n_minus],
        "matched_eigenvalues_count": m_full,
        "matched_chiral_counts": [mp, mm],
        "unmatched_count_q1": len(un1_D),
        "unmatched_count_q2": len(un2_D),
        "max_hermitian_err_str": fmt_sci(max_herm_err),
        "chiral_vs_full_eigh_max_diff_str": fmt_sci(max_chiral_vs_full_diff),
        "max_matched_pair_diff_str": fmt_sci(max_pair_diff),
        "q1_unmatched_u_max_root_err_str": fmt_sci(err_u1),
        "q2_unmatched_u_max_root_err_str": fmt_sci(err_u2),
        "q1_unmatched_D_max_root_err_str": fmt_sci(err_D1),
        "q2_unmatched_D_max_root_err_str": fmt_sci(err_D2),
        "q1_zero_modes_total": ztot1,
        "q1_zero_modes_plus": zp1,
        "q1_zero_modes_minus": zm1,
        "q1_zero_idx": zidx1,
        "q2_zero_modes_total": ztot2,
        "q2_zero_modes_plus": zp2,
        "q2_zero_modes_minus": zm2,
        "q2_zero_idx": zidx2,
        "zero_gap_diff": ztot2 - ztot1,
        "extra_zeros_are_opposite_chirality_pair": extra_opp_chiral,
        "q1_poly_u_coeffs_low_to_high": p1_poly,
        "q2_poly_u_coeffs_low_to_high": p2_poly,
        "poly_diff_coeffs_low_to_high": p_diff,
        "poly_diff_equals_9_u_minus_2_sq": p_diff == expected_diff,
        "q1_r4_moment": q1_r4_mom,
        "q2_r4_moment": q2_r4_mom,
        "kappa_spin_num": kappa.numerator,
        "kappa_spin_den": kappa.denominator,
        "kappa_spin_str": f"{kappa.numerator}/{kappa.denominator}",
        "newton_girard_2_delta_p_r0_to_r10_even": ng_2_delta,
        "newton_girard_matches_exact_frobenius_traces": ng_2_delta == frob_delta_even,
        "S5_verified": s5_ok,
    }


# ---------------------------------------------------------------------------
# RPF1-RPF5: Five Independent Adversarial Referee Planted Faults
# ---------------------------------------------------------------------------
def run_referee_planted_faults(lvl27, two_O, g3_obs, gf1069_res, s5_res):
    # RPF1: Wrong S_4 double cover tilde_S_4^- ~= GL(2, F_3) where S_bad^2 = +I != -I
    def mm3(A, B):
        return (
            ((A[0][0] * B[0][0] + A[0][1] * B[1][0]) % 3, (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % 3),
            ((A[1][0] * B[0][0] + A[1][1] * B[1][0]) % 3, (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % 3),
        )

    I3 = ((1, 0), (0, 1))
    MI3 = ((2, 0), (0, 2))
    S_gl = ((0, 1), (1, 0))
    C_gl = ((2, 0), (1, 2))
    seen_gl = {I3}
    st = [I3]
    while st:
        u = st.pop()
        for gen in (S_gl, C_gl):
            nu = mm3(gen, u)
            if nu not in seen_gl:
                seen_gl.add(nu)
                st.append(nu)
    s_gl_sq = mm3(S_gl, S_gl)
    c_gl_3 = mm3(mm3(C_gl, C_gl), C_gl)
    sc_gl = mm3(S_gl, C_gl)
    sc_gl_4 = mm3(mm3(sc_gl, sc_gl), mm3(sc_gl, sc_gl))
    rpf1_caught = (
        len(seen_gl) == 48
        and c_gl_3 == MI3
        and sc_gl_4 == MI3
        and s_gl_sq == I3
        and s_gl_sq != MI3
    )

    # RPF2: Wrong q=1 sign +sqrt(3)*D_sigma for W_6|_{q=1} on mod 27 B_0
    ops0 = build_mod27_operators(lvl27, two_O, 0)
    projs0, _ = sector_projectors(ops0["M_C"])
    err_wrong_sign = float(
        np.max(np.abs((ops0["W_6"] - SQRT3 * ops0["D_s"]) @ projs0[1]))
    )
    rpf2_caught = err_wrong_sign > 1

    # RPF3: Wrong quartic candidates (a) P_2 + 1 (matches r=0..6, caught by r=8,10),
    #       (b) u(u-3)(u-6)(u-2), (c) u(u-4)(u^2-8u+3)
    def poly_mul(a, b):
        res = [0] * (len(a) + len(b) - 1)
        for i, ca in enumerate(a):
            for j, cb in enumerate(b):
                res[i + j] += ca * cb
        return res

    def ps4(poly):
        e4, ne3, e2, ne1, _ = poly
        e1 = -ne1
        e3 = -ne3
        p = [4, e1]
        p.append(e1 * p[1] - 2 * e2)
        p.append(e1 * p[2] - e2 * p[1] + 3 * e3)
        p.append(e1 * p[3] - e2 * p[2] + e3 * p[1] - 4 * e4)
        p.append(e1 * p[4] - e2 * p[3] + e3 * p[2] - e4 * p[1])
        return p

    ps_q1 = ps4(s5_res["q1_poly_u_coeffs_low_to_high"])
    true_even = s5_res["newton_girard_2_delta_p_r0_to_r10_even"]

    pbad_shift = list(s5_res["q2_poly_u_coeffs_low_to_high"])
    pbad_shift[0] += 1
    d_shift = [2 * (a - b) for a, b in zip(ps_q1, ps4(pbad_shift))]

    pbad_62 = poly_mul(poly_mul([0, 1], [-3, 1]), poly_mul([-6, 1], [-2, 1]))
    d_62 = [2 * (a - b) for a, b in zip(ps_q1, ps4(pbad_62))]

    pbad_83 = poly_mul(poly_mul([0, 1], [-4, 1]), [3, -8, 1])
    d_83 = [2 * (a - b) for a, b in zip(ps_q1, ps4(pbad_83))]

    rpf3_caught = (
        d_shift[:4] == true_even[:4]
        and d_shift[4:] != true_even[4:]
        and d_62 != true_even
        and d_83 != true_even
    )

    # RPF4: Wrong 2T lift assumption (testing (-QS * QC)^3 == +I in 2O, plus G_3 obstruction & GF(1069) ranks)
    t_2O = mat2_mul(mat2_neg(QS), QC)
    t_2O_3 = mat2_mul(mat2_mul(t_2O, t_2O), t_2O)
    rpf4_caught = (
        t_2O_3 != I2O
        and g3_obs["index_12_normal_subgroups_count"] == 0
        and gf1069_res["all_SL2Z_weil_homs_zero"]
    )

    # RPF5: Wrong bosonic q=0 vanishing (chi(C)=+1) AND wrong Kramers T^2 = -I on spinorial B_0
    pts = lvl27["pts"]
    reps_idx = lvl27["reps_idx"]
    left_S = lvl27["left_S"]
    left_C = lvl27["left_C"]
    coset = lvl27["coset_decomp"]
    n = len(pts)
    M_S_bos = np.zeros((n, n), dtype=np.complex128)
    M_C_bos = np.zeros((n, n), dtype=np.complex128)
    for x in range(n):
        rx = reps_idx[pts[x]]
        ys, _, _ = coset[left_S[rx]]
        M_S_bos[ys, x] = 1
        yc, _, _ = coset[left_C[rx]]
        M_C_bos[yc, x] = 1
    M_Ci_bos = M_C_bos @ M_C_bos
    W_plus_bos = M_S_bos @ M_C_bos + M_C_bos @ M_S_bos + M_C_bos @ M_C_bos @ M_S_bos @ M_Ci_bos
    W_6_bos = W_plus_bos + W_plus_bos.conj().T
    I_n = np.eye(n, dtype=np.complex128)
    P0_bos = (I_n + M_C_bos + M_C_bos @ M_C_bos) / 3
    err_bos_q0 = float(np.max(np.abs(W_6_bos @ P0_bos)))

    err_T2_minus = float(np.max(np.abs(ops0["U_M"] @ ops0["U_M"].conj() + I_n)))
    rpf5_caught = (err_bos_q0 > 1) and (err_T2_minus > 1)

    caught_list = [rpf1_caught, rpf2_caught, rpf3_caught, rpf4_caught, rpf5_caught]
    return {
        "RPF1_wrong_S4_double_cover_GL2_F3": {
            "GL2_F3_order": len(seen_gl),
            "S_bad_sq_is_plus_I": s_gl_sq == I3,
            "S_bad_sq_is_minus_I": s_gl_sq == MI3,
            "C_bad_cube_is_minus_I": c_gl_3 == MI3,
            "fault_caught": rpf1_caught,
        },
        "RPF2_wrong_W6_q1_plus_sqrt3_sign": {
            "wrong_sign_residual_str": fmt_sci(err_wrong_sign),
            "fault_caught": rpf2_caught,
        },
        "RPF3_wrong_r10_quartic_candidates": {
            "shift_poly_matches_r0_to_r6": d_shift[:4] == true_even[:4],
            "shift_poly_even_moments": d_shift,
            "u_minus_6_u_minus_2_even_moments": d_62,
            "u2_minus_8u_plus_3_even_moments": d_83,
            "fault_caught": rpf3_caught,
        },
        "RPF4_wrong_2T_lift_assumption": {
            "T_2O_cube_is_plus_I": t_2O_3 == I2O,
            "G3_index_12_normal_subgroups": g3_obs["index_12_normal_subgroups_count"],
            "fault_caught": rpf4_caught,
        },
        "RPF5_wrong_bosonic_q0_vanishing_and_wrong_T2_minus_I": {
            "bosonic_W6_q0_norm_str": fmt_sci(err_bos_q0),
            "spinorial_T2_vs_minus_I_err_str": fmt_sci(err_T2_minus),
            "fault_caught": rpf5_caught,
        },
        "caught_count": sum(1 for x in caught_list if x),
        "total_count": len(caught_list),
        "all_5_faults_caught": all(caught_list),
    }


# ---------------------------------------------------------------------------
# Main orchestration
# ---------------------------------------------------------------------------
def main():
    t_start = time.monotonic()
    script_path = os.path.abspath(__file__)
    out_dir = os.path.dirname(script_path)
    out_json_path = os.path.join(out_dir, "referee_blind_results.json")

    ast_ok, ast_bad = verify_zero_ast_floats(script_path)
    if not ast_ok:
        raise RuntimeError(f"AST float/complex literals detected: {ast_bad}")

    with open(script_path, "rb") as fh:
        script_sha = hashlib.sha256(fh.read()).hexdigest()

    # S1: 2O and pullback tower mod 27, 81, 243
    two_O = build_2O_table()
    lvl27 = build_tilde_G_level(27, two_O)
    lvl81 = build_tilde_G_level(81, two_O)
    lvl243 = build_tilde_G_level(243, two_O)

    g3_obs = check_G3_normal_subgroups()
    gf1069_res = check_GF1069_weil_intertwiners(lvl27)
    char27 = direct_character_sum_2O(lvl27, two_O, (0,))
    char243 = direct_character_sum_2O(lvl243, two_O, (0, 1, 2))

    def pack_level(lvl, k_val):
        d = {
            "N": lvl["N"],
            "k": k_val,
            "traversal_method": "DFS_3point_tuple",
            "tilde_G_order": lvl["nG"],
            "G_order": lvl["G_order"],
            "orbit_size": len(lvl["pts"]),
            "kernel_3group_order": lvl["K_order"],
            "kernel_is_3group": lvl["kernel_is_3group"],
            "central_z_equals_sigma2_and_C3": lvl["z_eq_ok"],
            "central_z_commutes_with_all": lvl["z_central_ok"],
            "non_split_extension_verified": lvl["non_split_ok"],
            "stabilizer_order": lvl["stab_order"],
            "stabilizer_abelian_and_struct_verified": lvl["stab_abelian_and_struct_ok"],
            "stabilizer_structure": lvl["stab_struct_name"],
        }
        if lvl["kp_info"] is not None:
            for kk, vv in lvl["kp_info"].items():
                if kk != "kp_idx":
                    d[kk] = vv
        return d

    s1_pullback = {
        "mod_27": pack_level(lvl27, 3),
        "mod_81": pack_level(lvl81, 4),
        "mod_243": pack_level(lvl243, 5),
    }

    s1_ok = (
        two_O["order"] == 48
        and two_O["relations_ok"]
        and two_O["qm_relations_ok"]
        and two_O["char_ortho_ok"]
        and s1_pullback["mod_27"]["tilde_G_order"] == 432
        and s1_pullback["mod_81"]["tilde_G_order"] == 3888
        and s1_pullback["mod_243"]["tilde_G_order"] == 104976
        and s1_pullback["mod_27"]["G_order"] == 216
        and s1_pullback["mod_81"]["G_order"] == 1944
        and s1_pullback["mod_243"]["G_order"] == 52488
        and s1_pullback["mod_27"]["kernel_3group_order"] == 9
        and s1_pullback["mod_81"]["kernel_3group_order"] == 81
        and s1_pullback["mod_243"]["kernel_3group_order"] == 2187
        and s1_pullback["mod_27"]["stabilizer_order"] == 6
        and s1_pullback["mod_81"]["stabilizer_order"] == 6
        and s1_pullback["mod_243"]["stabilizer_order"] == 18
        and all(
            d["kernel_is_3group"]
            and d["central_z_equals_sigma2_and_C3"]
            and d["central_z_commutes_with_all"]
            and d["non_split_extension_verified"]
            and d["stabilizer_abelian_and_struct_verified"]
            for d in s1_pullback.values()
        )
        and s1_pullback["mod_243"]["Kp_fixes_basepoint"]
        and s1_pullback["mod_243"]["Kp_2O_projection_is_plus_I"]
        and s1_pullback["mod_243"]["Kp_order"] == 3
        and s1_pullback["mod_243"]["Kp_commutes_with_C"]
        and s1_pullback["mod_243"]["mirror_conjugates_Kp_to_inv"]
        and g3_obs["no_A4_quotient_no_2T_quotient"]
        and gf1069_res["all_SL2Z_weil_homs_zero"]
        and char27["m_0"] == {"Hom_2s": [0, 1, 1], "Hom_2sp": [0, 1, 1], "Hom_4s": [2, 1, 1]}
        and char243["m_0"] == {"Hom_2s": [0, 1, 1], "Hom_2sp": [0, 1, 1], "Hom_4s": [2, 1, 1]}
        and char243["m_1"] == {"Hom_2s": [0, 0, 0], "Hom_2sp": [0, 0, 0], "Hom_4s": [0, 0, 0]}
        and char243["m_2"] == {"Hom_2s": [0, 0, 0], "Hom_2sp": [0, 0, 0], "Hom_4s": [0, 0, 0]}
    )

    # S2 & S3
    (
        s2_bundles,
        irrep_spectra,
        s3_anticomm,
        s3_mirror,
        mod27_ms,
        mod27_zero_modes,
    ) = check_S2_and_S3_mod27(lvl27, two_O)
    ms_27_exact = compute_exact_mckean_singer_level(lvl27, (0,))
    ms_81_exact = compute_exact_mckean_singer_level(lvl81, (0,))
    ms_243_exact = compute_exact_mckean_singer_level(lvl243, (0, 1, 2))
    mod81_zero_B0 = check_mod81_zero_modes_B0(lvl81)
    haar_res = run_householder_haar_scrambling(lvl27, two_O)

    s2_ok = (
        all(s2_bundles[f"B_{j}"]["all_below_1e_12"] for j in range(3))
        and irrep_spectra["all_2O_irrep_spectra_verified"]
    )
    expected_ms = {0: [2, -1, -1], 1: [-1, 2, -1], 2: [-1, -1, 2]}
    ms_all_ok = (
        mod27_ms == ms_27_exact
        and all(ms_27_exact[f"B_{j}"] == expected_ms[j] for j in range(3))
        and all(ms_81_exact[f"B_{j}"] == expected_ms[j] for j in range(3))
        and all(
            ms_243_exact[f"B_{j}_{m}"] == expected_ms[j]
            for j in range(3)
            for m in range(3)
        )
    )
    s3_ok = (
        lvl27["bipartite_O_ok"]
        and lvl81["bipartite_O_ok"]
        and lvl243["bipartite_O_ok"]
        and lvl27["bipartite_counts"] == [36, 36]
        and lvl81["bipartite_counts"] == [324, 324]
        and lvl243["bipartite_counts"] == [2916, 2916]
        and all(s3_anticomm[f"B_{j}"]["all_below_1e_12"] for j in range(3))
        and all(s3_mirror[f"B_{j}"]["all_below_1e_12"] for j in range(3))
        and ms_all_ok
        and mod27_zero_modes["B_0"]["ker_dim"] == [2, 3, 3]
        and all(
            mod27_zero_modes[f"B_{j}"]["ker_index_matches_mckean_singer"]
            for j in range(3)
        )
        and mod81_zero_B0["ker_index_matches_mckean_singer"]
        and haar_res["all_10_trials_below_1e_12"]
    )

    # S4: Exact Frobenius group-ring traces
    tr27, odd27 = compute_exact_frobenius_traces(lvl27, 6, (0,))
    tr81, odd81 = compute_exact_frobenius_traces(lvl81, 6, (0,))
    tr243, odd243 = compute_exact_frobenius_traces(lvl243, 10, (0, 1, 2))

    def delta_seq(tr_map, j, m, max_r):
        return [tr_map[r][(j, m)][1] - tr_map[r][(j, m)][2] for r in range(max_r + 1)]

    d27_B1 = delta_seq(tr27, 1, 0, 6)
    d81_B1 = delta_seq(tr81, 1, 0, 6)
    d243_B10 = delta_seq(tr243, 1, 0, 6)
    # On q = 1, 2, W_6 = -/+ sqrt(3) D_sigma => W_6^r = 3^(r/2) D_sigma^r for even r!
    w6_d27_B1 = [d27_B1[r] * (3 ** (r // 2)) if r % 2 == 0 else 0 for r in range(7)]
    w6_d81_B1 = [d81_B1[r] * (3 ** (r // 2)) if r % 2 == 0 else 0 for r in range(7)]

    d243_all9_r0_6 = {}
    for j in range(3):
        for m in range(3):
            d243_all9_r0_6[f"B_{j}_{m}"] = delta_seq(tr243, j, m, 6)

    d243_B01_r0_10 = delta_seq(tr243, 0, 1, 10)
    d243_B01_even = [d243_B01_r0_10[r] for r in range(0, 11, 2)]
    c_spin = [-x for x in d243_B01_r0_10]
    m_spin_D = [3, 0, 18, 0, 90, 0, 486]
    m_spin_W6 = [3, 0, 54, 0, 810, 0, 13122]

    # Z_3 spectral-flow cyclicity across j = 0, 1, 2:
    # Tr_{B_{j,m}, q}(D^r) == Tr_{B_{0,m}, (q - j) mod 3}(D^r)
    z3_flow_ok = True
    for tr_map, max_r, mv in ((tr27, 6, (0,)), (tr81, 6, (0,)), (tr243, 10, (0, 1, 2))):
        for r in range(max_r + 1):
            for m in mv:
                base_q = tr_map[r][(0, m)]
                for j in range(3):
                    for q in range(3):
                        if tr_map[r][(j, m)][q] != base_q[(q - j) % 3]:
                            z3_flow_ok = False

    # Conjugation duality Delta_r(B_{-j,-m}) == -Delta_r(B_{j,m}) across all 9 bundles up to r=10
    conj_dual_ok = True
    for j in range(3):
        for m in range(3):
            seq1 = delta_seq(tr243, j, m, 10)
            seq2 = delta_seq(tr243, (-j) % 3, (-m) % 3, 10)
            if seq2 != [-x for x in seq1]:
                conj_dual_ok = False

    # Verify exact curvature decomposition across all 9 bundles at r = 0..6:
    # B_{0,0}: 0; B_{0,1}: -C; B_{0,2}: +C;
    # B_{1,0}: +M; B_{1,1}: +M + 2C; B_{1,2}: +M + C;
    # B_{2,0}: -M; B_{2,1}: -M - C; B_{2,2}: -M - 2C.
    expected_9 = {
        "B_0_0": [0] * 7,
        "B_0_1": [-c_spin[r] for r in range(7)],
        "B_0_2": [c_spin[r] for r in range(7)],
        "B_1_0": list(m_spin_D),
        "B_1_1": [m_spin_D[r] + 2 * c_spin[r] for r in range(7)],
        "B_1_2": [m_spin_D[r] + c_spin[r] for r in range(7)],
        "B_2_0": [-m_spin_D[r] for r in range(7)],
        "B_2_1": [-m_spin_D[r] - c_spin[r] for r in range(7)],
        "B_2_2": [-m_spin_D[r] - 2 * c_spin[r] for r in range(7)],
    }
    curv_decomp_ok = d243_all9_r0_6 == expected_9

    s4_ok = (
        odd27
        and odd81
        and odd243
        and d27_B1 == m_spin_D
        and d81_B1 == m_spin_D
        and d243_B10 == m_spin_D
        and w6_d27_B1 == m_spin_W6
        and w6_d81_B1 == m_spin_W6
        and c_spin == [0, 0, 0, 0, 36, 0, 432, 0, 4068, 0, 34560]
        and d243_B01_even == [0, 0, -36, -432, -4068, -34560]
        and z3_flow_ok
        and conj_dual_ok
        and curv_decomp_ok
    )

    # S5: mod 243 B_{0,1} (q=1 vs q=2) spectral diagonalization
    s5_res = check_S5_mod243_B01_spectrum(lvl243, d243_B01_even)

    # RPF1-RPF5
    rpf_res = run_referee_planted_faults(lvl27, two_O, g3_obs, gf1069_res, s5_res)

    elapsed_ms = int(round((time.monotonic() - t_start) * 1000))

    overall_pass = (
        ast_ok
        and s1_ok
        and s2_ok
        and s3_ok
        and s4_ok
        and s5_res["S5_verified"]
        and rpf_res["all_5_faults_caught"]
    )

    payload = {
        "meta": {
            "card_id": "A2-METAPLECTIC-SPIN-TOWER-SINGLE-TICK",
            "role": "disjoint_cold_room_zero_trust_referee",
            "seat": "agy-002",
            "branch": "agy-002/verify",
            "scope_claim": "0 of 19",
            "script_sha256_self": script_sha,
            "zero_ast_float_complex_literals_verified": ast_ok,
            "runtime_ms": elapsed_ms,
        },
        "S1_metaplectic_pullback_and_obstruction": {
            "binary_octahedral_2O": {
                "representation": "exact_SU2_matrices_over_half_Z_zeta8",
                "order": two_O["order"],
                "bipartite_verified": two_O["bipartite_ok"],
                "relations_QS2_QC3_QSC4_eq_minus_I": two_O["relations_ok"],
                "mirror_QM_in_2O": two_O["qm_in"],
                "mirror_QM_relations_verified": two_O["qm_relations_ok"],
                "spinor_character_orthonormality_verified": two_O["char_ortho_ok"],
            },
            "pullback_tower": s1_pullback,
            "G3_normal_subgroup_obstruction": g3_obs,
            "GF1069_SL2Z_intertwiner_ranks": gf1069_res,
            "direct_character_sum_2O_multiplicities": {
                "mod_27_sum_over_432_elements": char27["m_0"],
                "mod_243_sum_over_104976_elements": char243,
            },
            "S1_verified": s1_ok,
        },
        "S2_single_tick_walk_swap_and_lichnerowicz": {
            "mod_27_bundles": s2_bundles,
            "irrep_2O_spectra": irrep_spectra,
            "S2_verified": s2_ok,
        },
        "S3_chiral_grading_index_mirror_and_haar_scrambling": {
            "bipartite_counts": {
                "mod_27": lvl27["bipartite_counts"],
                "mod_81": lvl81["bipartite_counts"],
                "mod_243": lvl243["bipartite_counts"],
            },
            "mod_27_anticommutation_and_commutation": s3_anticomm,
            "mckean_singer_index_all_levels": {
                "mod_27": ms_27_exact,
                "mod_81": ms_81_exact,
                "mod_243": ms_243_exact,
            },
            "explicit_zero_modes_mod_27": mod27_zero_modes,
            "explicit_zero_modes_mod_81_B0": mod81_zero_B0,
            "anti_unitary_mirror_tilde_T_mod_27": s3_mirror,
            "mod_243_mirror_Kp_inv": s1_pullback["mod_243"]["mirror_conjugates_Kp_to_inv"],
            "householder_haar_U72_scrambling": haar_res,
            "S3_verified": s3_ok,
        },
        "S4_exact_group_ring_trace_towers": {
            "method": "exact_Z_Frobenius_group_ring_trace_over_tilde_G_k",
            "mod_27_Tr_q_D_r0_to_r6": {
                f"B_{j}": {f"r_{r}": tr27[r][(j, 0)] for r in range(7)}
                for j in range(3)
            },
            "mod_81_Tr_q_D_r0_to_r6": {
                f"B_{j}": {f"r_{r}": tr81[r][(j, 0)] for r in range(7)}
                for j in range(3)
            },
            "mod_243_Tr_q_D_B01_r0_to_r10": {
                f"r_{r}": tr243[r][(0, 1)] for r in range(11)
            },
            "mod_27_B1_Delta_r_D_sigma": d27_B1,
            "mod_81_B1_Delta_r_D_sigma": d81_B1,
            "mod_243_B10_Delta_r_D_sigma": d243_B10,
            "mod_27_B1_Delta_r_W6": w6_d27_B1,
            "mod_81_B1_Delta_r_W6": w6_d81_B1,
            "mod_243_Delta_r_all_9_r0_to_r6": d243_all9_r0_6,
            "mod_243_B01_Delta_r_r0_to_r10": d243_B01_r0_10,
            "mod_243_B01_Delta_r_even_r0_to_r10": d243_B01_even,
            "C_spin_r0_to_r10": c_spin,
            "M_spin_D_sigma_r0_to_r6": m_spin_D,
            "M_spin_W6_r0_to_r6": m_spin_W6,
            "odd_r_identically_zero_all_levels": odd27 and odd81 and odd243,
            "level_independence_m0_verified": (
                d27_B1 == m_spin_D and d81_B1 == m_spin_D and d243_B10 == m_spin_D
            ),
            "Z3_spectral_flow_cyclicity_all_levels": z3_flow_ok,
            "conjugation_duality_all_9_mod243": conj_dual_ok,
            "curvature_decomposition_all_9_mod243": curv_decomp_ok,
            "S4_verified": s4_ok,
        },
        "S5_mod243_curvature_multiplet_and_gap_splitting": s5_res,
        "RPF_referee_planted_faults": rpf_res,
        "overall_referee_blind_pass": overall_pass,
    }

    bad_floats = verify_zero_json_floats(payload)
    if bad_floats:
        raise RuntimeError(f"JSON float literals detected at: {bad_floats}")

    with open(out_json_path, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2, sort_keys=False)
        fh.write("\n")

    print(
        f"REFEREE_BLIND_COMPLETE overall_pass={overall_pass} "
        f"S1={s1_ok} S2={s2_ok} S3={s3_ok} S4={s4_ok} "
        f"S5={s5_res['S5_verified']} RPF={rpf_res['caught_count']}/{rpf_res['total_count']} "
        f"runtime_ms={elapsed_ms}"
    )
    if not overall_pass:
        sys.exit(1)


if __name__ == "__main__":
    main()
