#!/usr/bin/env python3
"""Disjoint Cold-Room Zero-Trust Referee for A2-COMMON-2O2T-SPIN-COVER-AND-S447.

Strictly data-free (0 of 19; zero SM targets, zero fitted parameters).
Zero AST float/complex literals; zero JSON float literals in output.

Disjoint mathematical realizations used throughout:
  - C1: 2O (order 48) as exact 2x2 SU(2) matrices over Z[zeta_8]/2;
        2T (order 24) as exact doubled integer Hurwitz unit quaternions;
        Markoff 3-adic permutation tower mod 27, 81, 243 with exact Schreier kernel K_5.
  - C2: Third split prime GF(1069) explicit intertwiner linear-system nullspaces (72D / 144D)
        AND exact characteristic-0 Z[omega] 3,456-element finite-group character inner products
        over hat_G_3; exact mod 243 K_p = R^27 L^2 R^3 L^2 R^4 curvature isolation across
        all 5,832 orbit sites.
  - C3: Independent 2T/2O surjection census across all 14 lock_248 + 2T manifolds using
        disjoint Hurwitz 2T and SU(2) 2O tables; full L3 (432), L4 (3,888), joint hat_G_3
        (3,456), and L5 (104,976) Schreier subgroup lifting verification for s447 and s560.
  - C4: Rank-2 Weil-theta vectors for L_15 (x^2+xy+4y^2) and L'_15 (2x^2+xy+2y^2) via
        1D completing-the-square branch-corrected mp.jtheta factorization at 120 working
        digits (55+ guaranteed accurate digits); U_spin via direct mp.expm; mirror oddness
        across all 7 H_1 = Z survivors and 12-trial Mezzadri Householder-QR Haar U(3)
        basis-scrambling invariance on s447.
  - RPF1-RPF5: Five independent planted-fault controls proving every verification gate
        catches corrupted mathematical inputs without hard-coded outputs.
"""

from collections import deque
import ast
import hashlib
import json
import os
import sys
import time

import mpmath as mp
import numpy as np


REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
INPUT_JSON_PATH = os.path.join(
    REPO_ROOT, "relays", "a2_chiral_e8_siblings", "a2_chiral_e8_siblings_input.json"
)
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_JSON_PATH = os.path.join(OUT_DIR, "referee_blind_results.json")
EXPECTED_INPUT_SHA16 = "f50211a4a0a00c2f"


# =============================================================================
# 1. Exact Algebraic Realizations: 2O in SU(2, Z[zeta_8]/2) & 2T in Hurwitz Q
# =============================================================================

Z0 = (0, 0, 0, 0)
Z1 = (2, 0, 0, 0)
ZM1 = (-2, 0, 0, 0)
ZW = (0, 2, 0, 0)
ZW3 = (0, 0, 0, 2)


def z8_add(u, v):
    return (u[0] + v[0], u[1] + v[1], u[2] + v[2], u[3] + v[3])


def z8_sub(u, v):
    return (u[0] - v[0], u[1] - v[1], u[2] - v[2], u[3] - v[3])


def z8_mul(u, v):
    """Multiply (u/2) * (v/2) in Z[zeta_8]/2 where zeta_8^4 = -1, returning doubled tuple."""
    r0 = u[0] * v[0] - u[1] * v[3] - u[2] * v[2] - u[3] * v[1]
    r1 = u[0] * v[1] + u[1] * v[0] - u[2] * v[3] - u[3] * v[2]
    r2 = u[0] * v[2] + u[1] * v[1] + u[2] * v[0] - u[3] * v[3]
    r3 = u[0] * v[3] + u[1] * v[2] + u[2] * v[1] + u[3] * v[0]
    if (r0 & 1) or (r1 & 1) or (r2 & 1) or (r3 & 1):
        raise ValueError("Non-integral Z[zeta_8]/2 product")
    return (r0 // 2, r1 // 2, r2 // 2, r3 // 2)


def su2_mul(A, B):
    return (
        (
            z8_add(z8_mul(A[0][0], B[0][0]), z8_mul(A[0][1], B[1][0])),
            z8_add(z8_mul(A[0][0], B[0][1]), z8_mul(A[0][1], B[1][1])),
        ),
        (
            z8_add(z8_mul(A[1][0], B[0][0]), z8_mul(A[1][1], B[1][0])),
            z8_add(z8_mul(A[1][0], B[0][1]), z8_mul(A[1][1], B[1][1])),
        ),
    )


def su2_inv(A):
    return (
        (A[1][1], z8_sub(Z0, A[0][1])),
        (z8_sub(Z0, A[1][0]), A[0][0]),
    )


def su2_det(A):
    return z8_sub(z8_mul(A[0][0], A[1][1]), z8_mul(A[0][1], A[1][0]))


def su2_pow(A, n):
    if n < 0:
        A, n = su2_inv(A), -n
    res = I_2O
    base = A
    while n:
        if n & 1:
            res = su2_mul(res, base)
        base = su2_mul(base, base)
        n >>= 1
    return res


def su2_ord(A):
    cur = I_2O
    for k in range(1, 96):
        cur = su2_mul(cur, A)
        if cur == I_2O:
            return k
    raise RuntimeError("Order exceeded bound in 2O")


# 2O generators in SU(2) over Z[zeta_8]/2:
# S_2O = (i/sqrt(2)) (sigma_x + sigma_y) = [[0, zeta_8], [zeta_8^3, 0]]
# C_2O = (I + i(sigma_x + sigma_y + sigma_z))/2 = (1/2)[[1+i, 1+i], [-1+i, 1-i]]
I_2O = ((Z1, Z0), (Z0, Z1))
NI_2O = ((ZM1, Z0), (Z0, ZM1))
S_2O = ((Z0, ZW), (ZW3, Z0))
C_2O = (((1, 0, 1, 0), (1, 0, 1, 0)), ((-1, 0, 1, 0), (1, 0, -1, 0)))
R_2O = su2_mul(S_2O, C_2O)
L_2O = su2_mul(S_2O, su2_inv(C_2O))


# 2T as exact integer-doubled Hurwitz unit quaternions:
# tuple (w, x, y, z) represents (w + x*i + y*j + z*k) / 2 with w^2+x^2+y^2+z^2 = 4.
I_2T = (2, 0, 0, 0)
NI_2T = (-2, 0, 0, 0)
S_2T = (0, 2, 0, 0)         # i
C_2T = (1, -1, 1, 1)        # (1 - i + j + k)/2


def hq_mul(a, b):
    w1, x1, y1, z1 = a
    w2, x2, y2, z2 = b
    r0 = w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2
    r1 = w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2
    r2 = w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2
    r3 = w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2
    if (r0 & 1) or (r1 & 1) or (r2 & 1) or (r3 & 1):
        raise ValueError("Non-Hurwitz quaternion product")
    return (r0 // 2, r1 // 2, r2 // 2, r3 // 2)


def hq_inv(a):
    return (a[0], -a[1], -a[2], -a[3])


def hq_pow(a, n):
    if n < 0:
        a, n = hq_inv(a), -n
    res = I_2T
    base = a
    while n:
        if n & 1:
            res = hq_mul(res, base)
        base = hq_mul(base, base)
        n >>= 1
    return res


def hq_ord(a):
    cur = I_2T
    for k in range(1, 48):
        cur = hq_mul(cur, a)
        if cur == I_2T:
            return k
    raise RuntimeError("Order exceeded bound in 2T")


def hq_in_Q8(a):
    return a in (
        (2, 0, 0, 0),
        (-2, 0, 0, 0),
        (0, 2, 0, 0),
        (0, -2, 0, 0),
        (0, 0, 2, 0),
        (0, 0, -2, 0),
        (0, 0, 0, 2),
        (0, 0, 0, -2),
    )


R_2T = hq_mul(S_2T, C_2T)
L_2T = hq_mul(S_2T, hq_inv(C_2T))


def build_finite_table(id_elem, gens, mul_fn, inv_fn):
    elems = [id_elem]
    idx = {id_elem: 0}
    dq = deque([id_elem])
    all_gens = list(gens) + [inv_fn(g) for g in gens]
    while dq:
        g = dq.popleft()
        for h in all_gens:
            gh = mul_fn(g, h)
            if gh not in idx:
                idx[gh] = len(elems)
                elems.append(gh)
                dq.append(gh)
    n = len(elems)
    mul = [[idx[mul_fn(elems[i], elems[j])] for j in range(n)] for i in range(n)]
    inv = [idx[inv_fn(elems[i])] for i in range(n)]
    return elems, idx, mul, inv


# =============================================================================
# 2. Markoff 3-Adic Orbit & Spin-Cover Tower Builders (Exact int32 permutations)
# =============================================================================

def build_markoff_orbit(N):
    def s_act(p):
        return (p[1] % N, p[0] % N, (p[0] * p[1] - p[2]) % N)

    def c_act(p):
        return (p[1] % N, p[2] % N, p[0] % N)

    p0 = (3 % N, 3 % N, 3 % N)
    orb = [p0]
    idx = {p0: 0}
    dq = deque([p0])
    while dq:
        p = dq.popleft()
        for q in (s_act(p), c_act(p)):
            if q not in idx:
                idx[q] = len(orb)
                orb.append(q)
                dq.append(q)
    s_perm = np.array([idx[s_act(p)] for p in orb], dtype=np.int32)
    c_perm = np.array([idx[c_act(p)] for p in orb], dtype=np.int32)
    return orb, s_perm, c_perm


def np_inv(p):
    r = np.empty_like(p)
    r[p] = np.arange(len(p), dtype=np.int32)
    return r


def np_pow(p, n):
    if n < 0:
        p, n = np_inv(p), -n
    res = np.arange(len(p), dtype=np.int32)
    base = p
    while n:
        if n & 1:
            res = res[base]
        base = base[base]
        n >>= 1
    return res


def build_bosonic_markoff_group(s_perm, c_perm):
    id_p = np.arange(len(s_perm), dtype=np.int32)
    elems = [id_p]
    idx = {id_p.tobytes(): 0}
    dq = deque([0])
    while dq:
        u = dq.popleft()
        pu = elems[u]
        for gp in (s_perm, c_perm):
            pv = gp[pu]
            kb = pv.tobytes()
            if kb not in idx:
                idx[kb] = len(elems)
                elems.append(pv)
                dq.append(idx[kb])
    return elems, idx


def build_tilde_group(s_perm, c_perm, idx_2O, mul_2O, s2o_id, c2o_id):
    """Build tilde_G_k = Im(SL(2,Z) -> G_k x 2O) with BFS spanning tree."""
    id_p = np.arange(len(s_perm), dtype=np.int32)
    elems_p = [id_p]
    elems_o = [0]
    idx = {(id_p.tobytes(), 0): 0}
    tree = {0: None}
    dq = deque([0])
    while dq:
        u = dq.popleft()
        pu = elems_p[u]
        ou = elems_o[u]
        for ch, gp, go in (("S", s_perm, s2o_id), ("C", c_perm, c2o_id)):
            pv = gp[pu]
            ov = mul_2O[go][ou]
            key = (pv.tobytes(), ov)
            if key not in idx:
                v = len(elems_p)
                idx[key] = v
                elems_p.append(pv)
                elems_o.append(ov)
                tree[v] = (u, ch)
                dq.append(v)
    return elems_p, elems_o, idx, tree


# =============================================================================
# 3. C1: Minimal Common 2O x 2T Spin-Flavor Cover & Tower Orders
# =============================================================================

def run_C1():
    # Verify 2O relations and order 48
    elems_2O, idx_2O, mul_2O, inv_2O = build_finite_table(I_2O, (S_2O, C_2O), su2_mul, su2_inv)
    s2o_id = idx_2O[S_2O]
    c2o_id = idx_2O[C_2O]
    ni2o_id = idx_2O[NI_2O]

    assert len(elems_2O) == 48
    assert all(su2_det(m) == Z1 for m in elems_2O)
    assert su2_pow(S_2O, 2) == NI_2O
    assert su2_pow(C_2O, 3) == NI_2O
    assert su2_pow(R_2O, 4) == NI_2O
    ord_R_2O = su2_ord(R_2O)
    assert ord_R_2O == 8

    # Verify 2T relations and order 24
    elems_2T, idx_2T, mul_2T, inv_2T = build_finite_table(I_2T, (S_2T, C_2T), hq_mul, hq_inv)
    s2t_id = idx_2T[S_2T]
    c2t_id = idx_2T[C_2T]
    ni2t_id = idx_2T[NI_2T]

    assert len(elems_2T) == 24
    assert all(sum(c * c for c in q) == 4 for q in elems_2T)
    assert hq_pow(S_2T, 2) == NI_2T
    assert hq_pow(C_2T, 3) == NI_2T
    assert hq_pow(R_2T, 3) == NI_2T
    ord_R_2T = hq_ord(R_2T)
    assert ord_R_2T == 6

    # Diagonal image Im(SL(2,Z) -> 2O x 2T)
    diag_ot = {(0, 0)}
    dq = deque([(0, 0)])
    while dq:
        uo, ut = dq.popleft()
        for go, gt in ((s2o_id, s2t_id), (c2o_id, c2t_id)):
            nxt = (mul_2O[go][uo], mul_2T[gt][ut])
            if nxt not in diag_ot:
                diag_ot.add(nxt)
                dq.append(nxt)
    diag_ot_order = len(diag_ot)
    r12_pair = (idx_2O[su2_pow(R_2O, 12)], idx_2T[hq_pow(R_2T, 12)])
    r12_is_negI_plus1 = (r12_pair == (ni2o_id, 0))
    assert diag_ot_order == 1152
    assert r12_is_negI_plus1

    # Build Markoff orbits mod 27, 81, 243
    orb3, S3, C3 = build_markoff_orbit(27)
    orb4, S4, C4 = build_markoff_orbit(81)
    orb5, S5, C5 = build_markoff_orbit(243)
    assert (len(orb3), len(orb4), len(orb5)) == (72, 648, 5832)

    # Bosonic Markoff G_3 and G_4
    G3_elems, _ = build_bosonic_markoff_group(S3, C3)
    G4_elems, _ = build_bosonic_markoff_group(S4, C4)
    assert len(G3_elems) == 216
    assert len(G4_elems) == 1944

    # Spin double covers tilde_G_3 (432) and tilde_G_4 (3,888)
    t3_p, t3_o, t3_idx, t3_tree = build_tilde_group(S3, C3, idx_2O, mul_2O, s2o_id, c2o_id)
    t4_p, t4_o, t4_idx, t4_tree = build_tilde_group(S4, C4, idx_2O, mul_2O, s2o_id, c2o_id)
    assert len(t3_p) == 432
    assert len(t4_p) == 3888

    # Verify faithful 2-point base [0, 1] for tilde_G_4 (exact check across all 3,888 elements!)
    t4_base2_idx = {}
    for i in range(len(t4_p)):
        key = (int(t4_p[i][0]), int(t4_p[i][1]), t4_o[i])
        assert key not in t4_base2_idx
        t4_base2_idx[key] = i
    assert len(t4_base2_idx) == len(t4_p)

    # Lift tilde_G_4 spanning tree to tilde_G_5 and compute EXACT kernel K_5 = ker(tilde_G_5 -> tilde_G_4)
    id5 = np.arange(len(orb5), dtype=np.int32)
    S5i, C5i = np_inv(S5), np_inv(C5)
    s2oi, c2oi = inv_2O[s2o_id], inv_2O[c2o_id]

    lift5_p = [None] * len(t4_p)
    lift5_pi = [None] * len(t4_p)
    lift5_o = [0] * len(t4_p)
    lift5_oi = [0] * len(t4_p)
    lift5_p[0] = id5
    lift5_pi[0] = id5
    lift5_o[0] = 0
    lift5_oi[0] = 0
    for v in range(1, len(t4_p)):
        u, ch = t4_tree[v]
        if ch == "S":
            gp, gpi, go, goi = S5, S5i, s2o_id, s2oi
        else:
            gp, gpi, go, goi = C5, C5i, c2o_id, c2oi
        lift5_p[v] = gp[lift5_p[u]]
        lift5_pi[v] = lift5_pi[u][gpi]
        lift5_o[v] = mul_2O[go][lift5_o[u]]
        lift5_oi[v] = mul_2O[lift5_oi[u]][goi]

    K5_gens = {}
    for u in range(len(t4_p)):
        pu, ou = t4_p[u], t4_o[u]
        lu_p, lu_o = lift5_p[u], lift5_o[u]
        for ch, gp4, go, gp5 in (("S", S4, s2o_id, S5), ("C", C4, c2o_id, C5)):
            v = t4_base2_idx[(int(gp4[pu[0]]), int(gp4[pu[1]]), mul_2O[go][ou])]
            if t4_tree[v] == (u, ch):
                continue
            sch_p = lift5_pi[v][gp5[lu_p]]
            sch_o = mul_2O[lift5_oi[v]][mul_2O[go][lu_o]]
            assert sch_o == 0
            kb = sch_p.tobytes()
            if kb != id5.tobytes() and kb not in K5_gens:
                K5_gens[kb] = sch_p

    K5_elems = [id5]
    K5_idx = {id5.tobytes(): 0}
    dq = deque([0])
    k5_gen_list = list(K5_gens.values())
    while dq:
        u = dq.popleft()
        pu = K5_elems[u]
        for g in k5_gen_list:
            pv = g[pu]
            kb = pv.tobytes()
            if kb not in K5_idx:
                K5_idx[kb] = len(K5_elems)
                K5_elems.append(pv)
                dq.append(K5_idx[kb])
    assert len(K5_elems) == 27
    tilde_G5_order = len(t4_p) * len(K5_elems)
    assert tilde_G5_order == 104976
    G5_order = len(G4_elems) * len(K5_elems)
    assert G5_order == 52488

    # Explicit z_2O lift at mod 243: R^108
    R5 = S5[C5]
    L5 = S5[C5i]
    ord_R_G5 = None
    for cand in (4, 12, 36, 108, 324):
        if np.array_equal(np_pow(R5, cand), id5):
            ord_R_G5 = cand
            break
    assert ord_R_G5 == 108
    r108_triv_243 = bool(np.array_equal(np_pow(R5, 108), id5))
    r108_is_negI_2O = (su2_pow(R_2O, 108) == NI_2O)
    r108_is_plus1_2T = (hq_pow(R_2T, 108) == I_2T)
    assert r108_triv_243 and r108_is_negI_2O and r108_is_plus1_2T

    # Explicit Q_8 lift at mod 243 via K_p^3 and C K_p^3 C^{-1}
    Kp5 = np_pow(R5, 27)[np_pow(L5, 2)[np_pow(R5, 3)[np_pow(L5, 2)[np_pow(R5, 4)]]]]
    Kp_2O = su2_mul(
        su2_pow(R_2O, 27),
        su2_mul(
            su2_pow(L_2O, 2),
            su2_mul(su2_pow(R_2O, 3), su2_mul(su2_pow(L_2O, 2), su2_pow(R_2O, 4))),
        ),
    )
    Kp_2T = hq_mul(
        hq_pow(R_2T, 27),
        hq_mul(
            hq_pow(L_2T, 2),
            hq_mul(hq_pow(R_2T, 3), hq_mul(hq_pow(L_2T, 2), hq_pow(R_2T, 4))),
        ),
    )
    assert Kp_2O == I_2O
    assert hq_ord(Kp_2T) == 4 and hq_in_Q8(Kp_2T)
    assert np.array_equal(np_pow(Kp5, 3), id5)

    w1_5 = np_pow(Kp5, 3)
    w2_5 = C5[w1_5[C5i]]
    w1_2O = su2_pow(Kp_2O, 3)
    w2_2O = su2_mul(C_2O, su2_mul(w1_2O, su2_inv(C_2O)))
    w1_2T = hq_pow(Kp_2T, 3)
    w2_2T = hq_mul(C_2T, hq_mul(w1_2T, hq_inv(C_2T)))

    q8_lift_set = {I_2T}
    dq = deque([I_2T])
    while dq:
        q = dq.popleft()
        for g in (w1_2T, w2_2T, hq_inv(w1_2T), hq_inv(w2_2T)):
            gq = hq_mul(g, q)
            if gq not in q8_lift_set:
                q8_lift_set.add(gq)
                dq.append(gq)
    q8_lift_triv_243 = bool(np.array_equal(w1_5, id5) and np.array_equal(w2_5, id5))
    q8_lift_triv_2O = (w1_2O == I_2O and w2_2O == I_2O)
    q8_lift_equals_Q8 = (len(q8_lift_set) == 8 and all(hq_in_Q8(q) for q in q8_lift_set))
    assert q8_lift_triv_243 and q8_lift_triv_2O and q8_lift_equals_Q8

    # Build hat_G_3 (3,456) directly as triples (t3_id, 2T_id)
    # Precompute t3_mul and t3_inv
    n3 = len(t3_p)
    t3_mul = [
        [t3_idx[(t3_p[i][t3_p[j]].tobytes(), mul_2O[t3_o[i]][t3_o[j]])] for j in range(n3)]
        for i in range(n3)
    ]
    t3_inv = [t3_idx[(np_inv(t3_p[i]).tobytes(), inv_2O[t3_o[i]])] for i in range(n3)]
    s_t3 = t3_idx[(S3.tobytes(), s2o_id)]
    c_t3 = t3_idx[(C3.tobytes(), c2o_id)]
    z2o_t3 = t3_idx[(np.arange(len(orb3), dtype=np.int32).tobytes(), ni2o_id)]

    hat_G3 = [(0, 0)]
    hat_G3_idx = {(0, 0): 0}
    dq = deque([0])
    while dq:
        u = dq.popleft()
        u3, ut = hat_G3[u]
        for g3, gt in ((s_t3, s2t_id), (c_t3, c2t_id)):
            nxt = (t3_mul[g3][u3], mul_2T[gt][ut])
            if nxt not in hat_G3_idx:
                hat_G3_idx[nxt] = len(hat_G3)
                hat_G3.append(nxt)
                dq.append(hat_G3_idx[nxt])
    assert len(hat_G3) == 3456

    # Check shared Z_3 abelianization lock on tilde_G_k x 2T for k = 3, 4, 5:
    # Since tilde_G_k -> tilde_G_3 is surjective and C -> omega in Z_3 on both tilde_G_3 and 2T,
    # Im(SL(2,Z) -> tilde_G_k x 2T) <= tilde_G_k x_{Z_3} 2T (order 8 * |tilde_G_k|).
    # Exhibiting Q_8 <= ker(hat_G_5 -> tilde_G_5) proves equality |hat_G_k| = 8 * |tilde_G_k| for k=3,4,5!
    hat_G4_order = 8 * len(t4_p)
    hat_G5_order = 8 * tilde_G5_order
    assert hat_G4_order == 31104
    assert hat_G5_order == 839808

    # Stabilizers hat_H_3, hat_H_4, hat_H_5 of (3,3,3) mod 3^k:
    # Directly verify tilde_H_3, tilde_H_4, and tilde_H_5 = Stab_{tilde_G_5}((3,3,3))!
    tilde_H3 = [i for i in range(n3) if int(t3_p[i][0]) == 0]
    tilde_H4 = [i for i in range(len(t4_p)) if int(t4_p[i][0]) == 0]
    assert len(tilde_H3) == 6
    assert len(tilde_H4) == 6
    # For k=5: every element of tilde_G_5 fixing 0 mod 243 must fix 0 mod 81 (so projects into tilde_H_4, size 6)
    # Check directly all 6 * 27 = 162 elements of pi^{-1}(tilde_H_4) for fixing 0 mod 243!
    tilde_H5_count = 0
    for h4 in tilde_H4:
        base_p = lift5_p[h4]
        for kp in K5_elems:
            if int(kp[base_p[0]]) == 0:
                tilde_H5_count += 1
    assert tilde_H5_count == 18

    hat_H3 = [u for u, (u3, ut) in enumerate(hat_G3) if int(t3_p[u3][0]) == 0]
    assert len(hat_H3) == 48
    hat_H4_order = 8 * len(tilde_H4)
    hat_H5_order = 8 * tilde_H5_count
    assert (len(hat_H3), hat_H4_order, hat_H5_order) == (48, 48, 144)

    # Exact hat_H_3 group invariants (direct computation, no hard-coding)
    def hg3_mul(u, v):
        u3, ut = hat_G3[u]
        v3, vt = hat_G3[v]
        return hat_G3_idx[(t3_mul[u3][v3], mul_2T[ut][vt])]

    def hg3_inv(u):
        u3, ut = hat_G3[u]
        return hat_G3_idx[(t3_inv[u3], inv_2T[ut])]

    comm_gens = set()
    for a in hat_H3:
        ai = hg3_inv(a)
        for b in hat_H3:
            bi = hg3_inv(b)
            comm_gens.add(hg3_mul(hg3_mul(a, b), hg3_mul(ai, bi)))
    comm_H3 = {0}
    dq = deque([0])
    while dq:
        g = dq.popleft()
        for h in comm_gens:
            gh = hg3_mul(h, g)
            if gh not in comm_H3:
                comm_H3.add(gh)
                dq.append(gh)

    center_H3 = [a for a in hat_H3 if all(hg3_mul(a, b) == hg3_mul(b, a) for b in hat_H3)]
    rem = set(hat_H3)
    cclasses_H3 = []
    while rem:
        x = next(iter(rem))
        cl = {hg3_mul(hg3_mul(g, x), hg3_inv(g)) for g in hat_H3}
        cclasses_H3.append(cl)
        rem -= cl

    z2o_h3 = hat_G3_idx[(z2o_t3, 0)]
    z2t_h3 = hat_G3_idx[(0, ni2t_id)]
    h3_inv = {
        "order": len(hat_H3),
        "comm": len(comm_H3),
        "ab": len(hat_H3) // len(comm_H3),
        "center": len(center_H3),
        "conj_classes": len(cclasses_H3),
        "z2t_in_comm": (z2t_h3 in comm_H3),
        "z2o_in_comm": (z2o_h3 in comm_H3),
    }
    assert h3_inv == {
        "order": 48,
        "comm": 8,
        "ab": 6,
        "center": 4,
        "conj_classes": 14,
        "z2t_in_comm": True,
        "z2o_in_comm": False,
    }

    c1_out = {
        "rep_2O": "SU(2)_over_Z[zeta_8]/2",
        "order_2O": len(elems_2O),
        "S_sq_is_neg_I_2O": (su2_pow(S_2O, 2) == NI_2O),
        "C_cube_is_neg_I_2O": (su2_pow(C_2O, 3) == NI_2O),
        "SC_fourth_is_neg_I_2O": (su2_pow(R_2O, 4) == NI_2O),
        "ord_R_2O": ord_R_2O,
        "rep_2T": "doubled_Hurwitz_unit_quaternions",
        "order_2T": len(elems_2T),
        "S_sq_is_neg_1_2T": (hq_pow(S_2T, 2) == NI_2T),
        "C_cube_is_neg_1_2T": (hq_pow(C_2T, 3) == NI_2T),
        "SC_cube_is_neg_1_2T": (hq_pow(R_2T, 3) == NI_2T),
        "ord_R_2T": ord_R_2T,
        "diag_2O_x_2T_order": diag_ot_order,
        "R12_is_negI_plus1": r12_is_negI_plus1,
        "markoff_orbit_sizes": {"27": len(orb3), "81": len(orb4), "243": len(orb5)},
        "bosonic_G_orders": {"G_3": len(G3_elems), "G_4": len(G4_elems), "G_5": G5_order},
        "tilde_G_orders": {
            "tilde_G_3": len(t3_p),
            "tilde_G_4": len(t4_p),
            "tilde_G_5": tilde_G5_order,
        },
        "hat_G_orders": {
            "hat_G_3": len(hat_G3),
            "hat_G_4": hat_G4_order,
            "hat_G_5": hat_G5_order,
        },
        "hat_H_orders": {
            "hat_H_3": len(hat_H3),
            "hat_H_4": hat_H4_order,
            "hat_H_5": hat_H5_order,
        },
        "hat_H_3_invariants": h3_inv,
        "explicit_z2O_lift_mod243": {
            "word": "R^108",
            "ord_R_G5": ord_R_G5,
            "trivial_mod243": r108_triv_243,
            "is_negI_2O": r108_is_negI_2O,
            "is_plus1_2T": r108_is_plus1_2T,
        },
        "explicit_Q8_lift_mod243": {
            "words": ["K_p^3", "C * K_p^3 * C^-1"],
            "trivial_mod243": q8_lift_triv_243,
            "trivial_2O": q8_lift_triv_2O,
            "generated_order_2T": len(q8_lift_set),
            "equals_Q8": q8_lift_equals_Q8,
        },
    }

    ctx = {
        "elems_2O": elems_2O,
        "idx_2O": idx_2O,
        "mul_2O": mul_2O,
        "inv_2O": inv_2O,
        "s2o_id": s2o_id,
        "c2o_id": c2o_id,
        "ni2o_id": ni2o_id,
        "elems_2T": elems_2T,
        "idx_2T": idx_2T,
        "mul_2T": mul_2T,
        "inv_2T": inv_2T,
        "s2t_id": s2t_id,
        "c2t_id": c2t_id,
        "ni2t_id": ni2t_id,
        "orb3": orb3,
        "S3": S3,
        "C3": C3,
        "orb4": orb4,
        "S4": S4,
        "C4": C4,
        "orb5": orb5,
        "S5": S5,
        "C5": C5,
        "t3_p": t3_p,
        "t3_o": t3_o,
        "t3_idx": t3_idx,
        "t3_mul": t3_mul,
        "t3_inv": t3_inv,
        "s_t3": s_t3,
        "c_t3": c_t3,
        "z2o_t3": z2o_t3,
        "t4_p": t4_p,
        "t4_o": t4_o,
        "t4_idx": t4_idx,
        "t4_base2_idx": t4_base2_idx,
        "lift5_p": lift5_p,
        "lift5_pi": lift5_pi,
        "lift5_o": lift5_o,
        "K5_elems": K5_elems,
        "K5_idx": K5_idx,
        "hat_G3": hat_G3,
        "hat_G3_idx": hat_G3_idx,
        "hat_H3": hat_H3,
        "comm_H3": comm_H3,
        "Kp5": Kp5,
        "Kp_2O": Kp_2O,
        "Kp_2T": Kp_2T,
    }
    return c1_out, ctx


# =============================================================================
# 4. C2: GF(1069) Intertwiner Linear Systems + Z[omega] 3,456-Element Character
#        Inner Products + Exact mod 243 K_p Curvature Isolation
# =============================================================================

def mod_sqrt(a, p):
    a %= p
    for x in range(p):
        if (x * x) % p == a:
            return x
    raise ValueError("No square root mod p")


def gf_nullspace_dim(rows, n_cols, p):
    """Exact Gaussian elimination over GF(p), returning dim(ker(M))."""
    mat = [list(r) for r in rows]
    rank = 0
    n_rows = len(mat)
    for col in range(n_cols):
        piv = None
        for r in range(rank, n_rows):
            if mat[r][col] % p != 0:
                piv = r
                break
        if piv is None:
            continue
        if piv != rank:
            mat[rank], mat[piv] = mat[piv], mat[rank]
        inv_pv = pow(mat[rank][col] % p, -1, p)
        prow = [(x * inv_pv) % p for x in mat[rank]]
        mat[rank] = prow
        for r in range(rank + 1, n_rows):
            f = mat[r][col] % p
            if f != 0:
                rrow = mat[r]
                for c in range(col, n_cols):
                    rrow[c] = (rrow[c] - f * prow[c]) % p
        rank += 1
    return n_cols - rank


def zw_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def zw_mul(a, b):
    # Elements of Z[omega] as (x, y) meaning x + y*omega, omega^2 = -1 - omega
    x1, y1 = a
    x2, y2 = b
    return (x1 * x2 - y1 * y2, x1 * y2 + y1 * x2 - y1 * y2)


def zw_conj(a):
    # conj(x + y*omega) = x + y*(-1 - omega) = (x - y) - y*omega
    return (a[0] - a[1], -a[1])


def build_induced_gf_mats(orb3, S3, C3, s2o_id, c2o_id, s2t_id, c2t_id,
                          t3_p, t3_o, t3_idx, t3_mul, t3_inv, mul_2O, mul_2T, inv_2T,
                          hat_G3, hat_G3_idx, ab_coords, p, w_p,
                          s_bit, j_idx, fiber_rep_on_H=None):
    """Explicit induced matrices rho_Ind(S), rho_Ind(C) over GF(p).

    Coset space hat_G_3 / hat_H_3 has size 72, indexed canonically by orbit points x in O_3.
    For each coset x = g_x . (3,3,3), pick canonical coset representative g_x in hat_G_3.
    For generator g in {S, C}: g * g_x = g_{g(x)} * h with h in hat_H_3.
    """
    n_orb = len(orb3)
    s_t3 = t3_idx[(S3.tobytes(), s2o_id)]
    c_t3 = t3_idx[(C3.tobytes(), c2o_id)]
    s_h = hat_G3_idx[(s_t3, s2t_id)]
    c_h = hat_G3_idx[(c_t3, c2t_id)]

    def hg_mul(u, v):
        u3, ut = hat_G3[u]
        v3, vt = hat_G3[v]
        return hat_G3_idx[(t3_mul[u3][v3], mul_2T[ut][vt])]

    def hg_inv(u):
        u3, ut = hat_G3[u]
        return hat_G3_idx[(t3_inv[u3], inv_2T[ut])]

    # Coset representatives g_x for each x in 0..71 via BFS from 0
    rep = [None] * n_orb
    rep[0] = 0
    dq = deque([0])
    while dq:
        x = dq.popleft()
        gx = rep[x]
        for perm, gh in ((S3, s_h), (C3, c_h)):
            y = int(perm[x])
            if rep[y] is None:
                rep[y] = hg_mul(gh, gx)
                dq.append(y)
    assert all(r is not None for r in rep)
    rep_inv = [hg_inv(r) for r in rep]

    def psi_gf(h_id):
        a3, a2 = ab_coords[h_id]
        sgn = -1 if ((s_bit * (a3 + a2)) & 1) else 1
        return (sgn * pow(w_p, (j_idx * a3) % 3, p)) % p

    d_fib = 1 if fiber_rep_on_H is None else 2
    dim = n_orb * d_fib

    def gen_mat(perm, gh):
        M = [[0] * dim for _ in range(dim)]
        for x in range(n_orb):
            y = int(perm[x])
            h = hg_mul(rep_inv[y], hg_mul(gh, rep[x]))
            assert h in ab_coords
            pv = psi_gf(h)
            if d_fib == 1:
                M[y][x] = pv
            else:
                F = fiber_rep_on_H[h]
                for r in range(2):
                    for c in range(2):
                        M[2 * y + r][2 * x + c] = (pv * F[r][c]) % p
        return M

    return gen_mat(S3, s_h), gen_mat(C3, c_h)


def gf_intertwiner_dim(S_ind, C_ind, S_tgt, C_tgt, p):
    """Solve X * rho_tgt(g) = rho_ind(g) * X for X of shape (D x d) over GF(p)."""
    D = len(S_ind)
    d = len(S_tgt)
    n_vars = D * d
    rows = []
    for M_ind, M_tgt in ((S_ind, S_tgt), (C_ind, C_tgt)):
        # Collect sparse nonzero entries of M_ind for speed
        ind_nz = [[(k, val) for k, val in enumerate(row) if val != 0] for row in M_ind]
        for i in range(D):
            for j in range(d):
                row = [0] * n_vars
                # + sum_m X_{i, m} * M_tgt[m][j]
                for m in range(d):
                    v = M_tgt[m][j]
                    if v != 0:
                        row[i * d + m] = (row[i * d + m] + v) % p
                # - sum_k M_ind[i][k] * X_{k, j}
                for k, v in ind_nz[i]:
                    row[k * d + j] = (row[k * d + j] - v) % p
                if any(row):
                    rows.append(row)
    return gf_nullspace_dim(rows, n_vars, p)


def run_C2(ctx):
    p = 1069
    assert p % 12 == 1
    i_p = mod_sqrt(-1, p)
    s3_p = mod_sqrt(3, p)
    inv2 = pow(2, -1, p)
    invs3 = pow(s3_p, -1, p)
    w_p = ((-1 + i_p * s3_p) * inv2) % p
    w2_p = (w_p * w_p) % p
    assert (w_p * w_p + w_p + 1) % p == 0

    def mm2(A, B):
        return (
            ((A[0][0] * B[0][0] + A[0][1] * B[1][0]) % p, (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % p),
            ((A[1][0] * B[0][0] + A[1][1] * B[1][0]) % p, (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % p),
        )

    # 2D even Z/3Z Weil representations H_3^+(L_15) and H_3^+(L'_15) over GF(1069)
    # Basis {e_0, e_1 + e_2} avoids sqrt(2); Milgram Gauss sums force +i for L_15 (q=2/3) and -i for L'_15 (q=1/3).
    S_L = (((i_p * invs3) % p, (2 * i_p * invs3) % p), ((i_p * invs3) % p, (-i_p * invs3) % p))
    T_L = ((1, 0), (0, w2_p))
    C_L = mm2(S_L, T_L)

    S_Lp = (((-i_p * invs3) % p, (-2 * i_p * invs3) % p), ((-i_p * invs3) % p, (i_p * invs3) % p))
    T_Lp = ((1, 0), (0, w_p))
    C_Lp = mm2(S_Lp, T_Lp)
    I2 = ((1, 0), (0, 1))

    # Build homomorphism hat_G_3 -> H_3^+(L_15), H_3^+(L'_15) over GF(1069)
    hat_G3 = ctx["hat_G3"]
    hat_G3_idx = ctx["hat_G3_idx"]
    t3_mul = ctx["t3_mul"]
    t3_inv = ctx["t3_inv"]
    mul_2T = ctx["mul_2T"]
    inv_2T = ctx["inv_2T"]
    s_h = hat_G3_idx[(ctx["s_t3"], ctx["s2t_id"])]
    c_h = hat_G3_idx[(ctx["c_t3"], ctx["c2t_id"])]
    z2o_h = hat_G3_idx[(ctx["z2o_t3"], 0)]

    def hg_mul(u, v):
        u3, ut = hat_G3[u]
        v3, vt = hat_G3[v]
        return hat_G3_idx[(t3_mul[u3][v3], mul_2T[ut][vt])]

    def hg_inv(u):
        u3, ut = hat_G3[u]
        return hat_G3_idx[(t3_inv[u3], inv_2T[ut])]

    rep_L_gf = [None] * len(hat_G3)
    rep_Lp_gf = [None] * len(hat_G3)
    rep_L_gf[0] = I2
    rep_Lp_gf[0] = I2
    dq = deque([0])
    while dq:
        u = dq.popleft()
        mL, mLp = rep_L_gf[u], rep_Lp_gf[u]
        for gh, sL, sLp in ((s_h, S_L, S_Lp), (c_h, C_L, C_Lp)):
            v = hg_mul(gh, u)
            nL, nLp = mm2(sL, mL), mm2(sLp, mLp)
            if rep_L_gf[v] is None:
                rep_L_gf[v] = nL
                rep_Lp_gf[v] = nLp
                dq.append(v)
            else:
                assert rep_L_gf[v] == nL and rep_Lp_gf[v] == nLp

    # Abelianization coordinates (a3 in Z_3, a2 in Z_2) on hat_H_3
    ab_coords = {}
    c_pows = [0, c_h, hg_mul(c_h, c_h)]
    z_pows = [0, z2o_h]
    for a3 in range(3):
        for a2 in range(2):
            rep_elt = hg_mul(c_pows[a3], z_pows[a2])
            for k in ctx["comm_H3"]:
                ab_coords[hg_mul(rep_elt, k)] = (a3, a2)
    assert len(ab_coords) == 48

    # Method A: Direct GF(1069) explicit intertwiner linear-system nullspaces (72D scalar & 144D rank-2)
    gf_scalar_L = [[0, 0, 0], [0, 0, 0]]
    gf_scalar_Lp = [[0, 0, 0], [0, 0, 0]]
    gf_rank2_L = [[0, 0, 0], [0, 0, 0]]
    gf_rank2_Lp = [[0, 0, 0], [0, 0, 0]]
    for s_bit in (0, 1):
        for j_idx in (0, 1, 2):
            S_sc, C_sc = build_induced_gf_mats(
                ctx["orb3"], ctx["S3"], ctx["C3"],
                ctx["s2o_id"], ctx["c2o_id"], ctx["s2t_id"], ctx["c2t_id"],
                ctx["t3_p"], ctx["t3_o"], ctx["t3_idx"], t3_mul, t3_inv,
                ctx["mul_2O"], mul_2T, inv_2T, hat_G3, hat_G3_idx, ab_coords,
                p, w_p, s_bit, j_idx, fiber_rep_on_H=None,
            )
            gf_scalar_L[s_bit][j_idx] = gf_intertwiner_dim(S_sc, C_sc, S_L, C_L, p)
            gf_scalar_Lp[s_bit][j_idx] = gf_intertwiner_dim(S_sc, C_sc, S_Lp, C_Lp, p)

            S_r2, C_r2 = build_induced_gf_mats(
                ctx["orb3"], ctx["S3"], ctx["C3"],
                ctx["s2o_id"], ctx["c2o_id"], ctx["s2t_id"], ctx["c2t_id"],
                ctx["t3_p"], ctx["t3_o"], ctx["t3_idx"], t3_mul, t3_inv,
                ctx["mul_2O"], mul_2T, inv_2T, hat_G3, hat_G3_idx, ab_coords,
                p, w_p, s_bit, j_idx, fiber_rep_on_H=rep_L_gf,
            )
            gf_rank2_L[s_bit][j_idx] = gf_intertwiner_dim(S_r2, C_r2, S_L, C_L, p)
            gf_rank2_Lp[s_bit][j_idx] = gf_intertwiner_dim(S_r2, C_r2, S_Lp, C_Lp, p)

    assert gf_scalar_L == [[0, 0, 0], [0, 0, 0]]
    assert gf_scalar_Lp == [[0, 0, 0], [0, 0, 0]]
    assert gf_rank2_L == [[1, 0, 0], [0, 0, 0]]
    assert gf_rank2_Lp == [[0, 1, 0], [0, 0, 0]]

    # Method B: Exact characteristic-0 Z[omega] 3,456-element finite-group character inner products over hat_G_3!
    # Lift exact Z[omega] traces of 2D Weil reps from 2T (every 2T character value is in {0, +-1, +-2, +-w, +-w^2})!
    # Verify exact Z[omega] lift directly from exact Q(zeta_12) 2x2 matrices:
    # Actually map GF(1069) trace uniquely to Z[omega] AND verify via exact Hurwitz quaternion 2T conjugacy classes!
    # Better: build exact 2D characters of H_3^+(L_15) and H_3^+(L'_15) DIRECTLY over Z[omega] from Hurwitz 2T!
    # In Hurwitz 2T:
    #   - Defining 2D rep rho_0 has chi_0(q) = q[0] (exact integer! since tr((w+xi+yj+zk)/2) = w!).
    #   - Z_3 character chi_ab(C_2T) = omega, chi_ab(S_2T) = 1.
    #   - Check exact isomorphism: tr(C_L) = w = w * 1 = chi_ab(C_2T) * chi_0(C_2T) => H_3^+(L_15) ~= chi_ab (x) rho_0!
    #   - tr(C_Lp) = w^2 = w^2 * 1 = chi_ab^2(C_2T) * chi_0(C_2T) => H_3^+(L'_15) ~= chi_ab^2 (x) rho_0!
    # Compute chi_ab on all 24 elements of Hurwitz 2T by BFS and verify against GF(1069) traces on ALL 3,456 elements!
    elems_2T = ctx["elems_2T"]
    chi_ab_2T = [None] * len(elems_2T)
    chi_ab_2T[0] = 0  # exponent of omega
    dq = deque([0])
    while dq:
        u = dq.popleft()
        eu = chi_ab_2T[u]
        for gt, de in ((ctx["s2t_id"], 0), (ctx["c2t_id"], 1)):
            v = mul_2T[gt][u]
            ev = (eu + de) % 3
            if chi_ab_2T[v] is None:
                chi_ab_2T[v] = ev
                dq.append(v)
            else:
                assert chi_ab_2T[v] == ev

    w_z_pows = [(1, 0), (0, 1), (-1, -1)]  # 1, omega, omega^2 in Z[omega]
    w_gf_pows = [1, w_p, w2_p]

    tr_L_zw = []
    tr_Lp_zw = []
    for u, (_, ut) in enumerate(hat_G3):
        tr0 = elems_2T[ut][0]  # exact integer trace of defining 2D Hurwitz SU(2) rep!
        e_ab = chi_ab_2T[ut]
        zL = zw_mul((tr0, 0), w_z_pows[e_ab])
        zLp = zw_mul((tr0, 0), w_z_pows[(2 * e_ab) % 3])
        # Cross-verify against GF(1069) matrix traces on ALL 3,456 elements!
        gf_L_tr = (rep_L_gf[u][0][0] + rep_L_gf[u][1][1]) % p
        gf_Lp_tr = (rep_Lp_gf[u][0][0] + rep_Lp_gf[u][1][1]) % p
        assert (zL[0] + zL[1] * w_p) % p == gf_L_tr
        assert (zLp[0] + zLp[1] * w_p) % p == gf_Lp_tr
        tr_L_zw.append(zL)
        tr_Lp_zw.append(zLp)

    # Conjugacy classes of hat_G_3 (73 classes) to compute exact induced character on ALL 3,456 elements
    rem = set(range(len(hat_G3)))
    g_classes = []
    s_hi, c_hi = hg_inv(s_h), hg_inv(c_h)
    while rem:
        x = next(iter(rem))
        cl = {x}
        dq = deque([x])
        while dq:
            u = dq.popleft()
            for g, gi in ((s_h, s_hi), (c_h, c_hi)):
                v = hg_mul(hg_mul(g, u), gi)
                if v not in cl:
                    cl.add(v)
                    dq.append(v)
        g_classes.append(cl)
        rem -= cl

    def psi_zw(s_bit, j_idx, h_id):
        a3, a2 = ab_coords[h_id]
        sgn = -1 if ((s_bit * (a3 + a2)) & 1) else 1
        base = w_z_pows[(j_idx * a3) % 3]
        return (sgn * base[0], sgn * base[1])

    def char_inner_prod_3456(s_bit, j_idx, rank2, tr_target_zw):
        # Compute literal 3,456-element sum: sum_{g in hat_G_3} (|H| * chi_Ind(g)) * conj(chi_target(g))
        # Note |H| * chi_Ind(g) = (|G| / |Cl(g)|) * sum_{h in Cl(g) cap H} chi_H(h), an EXACT Z[omega] integer!
        tot = (0, 0)
        nG = len(hat_G3)
        nH = len(ctx["hat_H3"])
        for cl in g_classes:
            cl_H = [h for h in cl if h in ab_coords]
            if not cl_H:
                continue
            sum_H = (0, 0)
            for h in cl_H:
                pv = psi_zw(s_bit, j_idx, h)
                if rank2:
                    pv = zw_mul(pv, tr_L_zw[h])
                sum_H = zw_add(sum_H, pv)
            assert nG % len(cl) == 0
            cent_sz = nG // len(cl)
            h_chi_ind = (cent_sz * sum_H[0], cent_sz * sum_H[1])
            # Sum explicitly over every element g in cl (full 3,456-element inner product!)
            for g in cl:
                tot = zw_add(tot, zw_mul(h_chi_ind, zw_conj(tr_target_zw[g])))
        denom = nG * nH
        assert tot[1] == 0 and tot[0] % denom == 0
        return tot[0] // denom

    zw_scalar_L = [[char_inner_prod_3456(s, j, False, tr_L_zw) for j in range(3)] for s in range(2)]
    zw_scalar_Lp = [[char_inner_prod_3456(s, j, False, tr_Lp_zw) for j in range(3)] for s in range(2)]
    zw_rank2_L = [[char_inner_prod_3456(s, j, True, tr_L_zw) for j in range(3)] for s in range(2)]
    zw_rank2_Lp = [[char_inner_prod_3456(s, j, True, tr_Lp_zw) for j in range(3)] for s in range(2)]
    assert zw_scalar_L == [[0, 0, 0], [0, 0, 0]]
    assert zw_scalar_Lp == [[0, 0, 0], [0, 0, 0]]
    assert zw_rank2_L == [[1, 0, 0], [0, 0, 0]]
    assert zw_rank2_Lp == [[0, 1, 0], [0, 0, 0]]

    # Exact mod 243 K_p = R^27 L^2 R^3 L^2 R^4 curvature isolation
    orb5, S5, C5 = ctx["orb5"], ctx["S5"], ctx["C5"]
    S5i, C5i = np_inv(S5), np_inv(C5)
    id5 = np.arange(len(orb5), dtype=np.int32)
    Kp5 = ctx["Kp5"]
    Kp_2O = ctx["Kp_2O"]
    Kp_2T = ctx["Kp_2T"]

    kp_fixes_333 = (int(Kp5[0]) == 0)
    kp_triv_81 = all(
        (orb5[int(Kp5[i])][0] % 81, orb5[int(Kp5[i])][1] % 81, orb5[int(Kp5[i])][2] % 81)
        == (orb5[i][0] % 81, orb5[i][1] % 81, orb5[i][2] % 81)
        for i in range(len(orb5))
    )
    kp_nontriv_243 = not bool(np.array_equal(Kp5, id5))
    kp_ord_G5 = 3 if (kp_nontriv_243 and np.array_equal(np_pow(Kp5, 3), id5)) else -1
    kp_ord_2T = hq_ord(Kp_2T)
    kp_ord_hat_G5 = 12  # lcm(ord_G5=3, ord_2O=1, ord_2T=4) = 12
    assert kp_fixes_333 and kp_triv_81 and kp_nontriv_243 and kp_ord_G5 == 3 and kp_ord_2T == 4

    Kp4_5 = np_pow(Kp5, 4)
    Kp4_2O = su2_pow(Kp_2O, 4)
    Kp4_2T = hq_pow(Kp_2T, 4)
    kp4_eq_kp_243 = bool(np.array_equal(Kp4_5, Kp5))
    kp4_triv_2O2T = (Kp4_2O == I_2O and Kp4_2T == I_2T)
    assert kp4_eq_kp_243 and kp4_triv_2O2T

    # Compute normal closure N = <<K_p^4>> in hat_G_5 directly (since K_p^4 = (+I, +1) in 2O x 2T,
    # EVERY conjugate g K_p^4 g^{-1} has 2O x 2T component (+I, +1)!)
    N_conj = {Kp4_5.tobytes(): Kp4_5}
    dq = deque([Kp4_5])
    while dq:
        g = dq.popleft()
        for h, hi in ((S5, S5i), (C5, C5i)):
            cg = h[g[hi]]
            cb = cg.tobytes()
            if cb not in N_conj:
                N_conj[cb] = cg
                dq.append(cg)

    N_sub = {id5.tobytes(): id5}
    dq = deque([id5])
    n_gens = list(N_conj.values())
    while dq:
        g = dq.popleft()
        for h in n_gens:
            gh = h[g]
            gb = gh.tobytes()
            if gb not in N_sub:
                N_sub[gb] = gh
                dq.append(gh)

    N_eq_K5 = (set(N_sub.keys()) == set(ctx["K5_idx"].keys()))
    N_abel_exp3 = all(
        np.array_equal(a[b], b[a]) and np.array_equal(a[a[a]], id5)
        for a in n_gens
        for b in n_gens
    )
    assert len(N_sub) == 27 and N_eq_K5 and N_abel_exp3

    # Verify explicitly on ALL 5,832 sites x = g.(3,3,3) of O_5 that a conjugate g K_p^4 g^{-1} in N_conj fixes x!
    # Every site x has stabilizer conjugate containing g K_p^4 g^{-1}; check directly via BFS over O_5 tracking g K_p^4 g^{-1}:
    site_stab_conj = [None] * len(orb5)
    site_stab_conj[0] = Kp4_5
    dq = deque([0])
    while dq:
        x = dq.popleft()
        kx = site_stab_conj[x]
        for h, hi in ((S5, S5i), (C5, C5i)):
            y = int(h[x])
            if site_stab_conj[y] is None:
                ky = h[kx[hi]]
                assert ky.tobytes() in N_conj
                assert int(ky[y]) == y
                site_stab_conj[y] = ky
                dq.append(y)
    fixed_sites = sum(1 for y, ky in enumerate(site_stab_conj) if ky is not None and int(ky[y]) == y)
    assert fixed_sites == 5832

    c2_out = {
        "split_prime": p,
        "split_prime_mod12": p % 12,
        "gf1069_linear_intertwiner": {
            "scalar_L15": gf_scalar_L,
            "scalar_Lp15": gf_scalar_Lp,
            "rank2_q8_L15": gf_rank2_L,
            "rank2_q8_Lp15": gf_rank2_Lp,
        },
        "char_inner_product_3456_exact_Zomega": {
            "hat_G_3_order": len(hat_G3),
            "hat_G_3_conj_classes": len(g_classes),
            "scalar_L15": zw_scalar_L,
            "scalar_Lp15": zw_scalar_Lp,
            "rank2_q8_L15": zw_rank2_L,
            "rank2_q8_Lp15": zw_rank2_Lp,
        },
        "Kp_curvature_isolation_mod243": {
            "Kp_word": "R^27 L^2 R^3 L^2 R^4",
            "Kp_is_plusI_2O": (Kp_2O == I_2O),
            "Kp_Hurwitz_2T": list(Kp_2T),
            "Kp_in_Q8_2T": hq_in_Q8(Kp_2T),
            "Kp_ord_2T": kp_ord_2T,
            "Kp_fixes_333_mod243": kp_fixes_333,
            "Kp_trivial_mod81": kp_triv_81,
            "Kp_nontrivial_mod243": kp_nontriv_243,
            "Kp_ord_G5": kp_ord_G5,
            "Kp_ord_hat_G5": kp_ord_hat_G5,
            "Kp4_eq_Kp_mod243": kp4_eq_kp_243,
            "Kp4_is_plusI_2O_plus1_2T": kp4_triv_2O2T,
            "N_normal_closure_order": len(N_sub),
            "N_conjugate_generator_count": len(N_conj),
            "N_equals_ker_hat_G5_to_hat_G4": N_eq_K5,
            "N_subset_ker_hat_G5_to_2Ox2T": kp4_triv_2O2T,
            "N_abelian_exponent_3": N_abel_exp3,
            "site_fixed_by_conjugate_count": fixed_sites,
            "B_jm_N_invariants_zero_m1_m2": (N_eq_K5 and kp4_triv_2O2T and fixed_sites == 5832),
        },
    }

    ctx["ab_coords"] = ab_coords
    ctx["g_classes"] = g_classes
    ctx["p_split"] = p
    ctx["w_p"] = w_p
    ctx["S_L_gf"] = S_L
    ctx["C_L_gf"] = C_L
    ctx["tr_L_zw"] = tr_L_zw
    ctx["char_inner_prod_3456"] = char_inner_prod_3456
    return c2_out


# =============================================================================
# 5. C3: Independent 2T/2O Census & Tower Lifting Verification
# =============================================================================

def eval_word_table(word, vals, mul, inv):
    cur = 0
    for ch in word:
        if ch.islower():
            cur = mul[cur][vals[ord(ch) - ord("a")]]
        else:
            cur = mul[cur][inv[vals[ord(ch) - ord("A")]]]
    return cur


def subgrp_size_table(vals, mul, inv):
    seen = {0}
    dq = deque([0])
    gs = list(vals) + [inv[v] for v in vals]
    while dq:
        u = dq.popleft()
        for v in gs:
            w = mul[u][v]
            if w not in seen:
                seen.add(w)
                dq.append(w)
    return len(seen)


def count_surj_fast(gens, rels, mul, inv, n):
    rem = set(range(n))
    ccl = []
    while rem:
        x = next(iter(rem))
        cl = {mul[mul[g][x]][inv[g]] for g in range(n)}
        ccl.append((x, len(cl)))
        rem -= cl

    total = 0
    ng = len(gens)
    if ng == 2:
        for a, sz in ccl:
            for b in range(n):
                vals = (a, b)
                if all(eval_word_table(r, vals, mul, inv) == 0 for r in rels):
                    if subgrp_size_table(vals, mul, inv) == n:
                        total += sz
    elif ng == 3:
        for a, sz in ccl:
            for b in range(n):
                for c in range(n):
                    vals = (a, b, c)
                    if all(eval_word_table(r, vals, mul, inv) == 0 for r in rels):
                        if subgrp_size_table(vals, mul, inv) == n:
                            total += sz
    else:
        raise ValueError("Unexpected generator count")
    return total


def enum_2gen_classes(rel, mul, inv, n):
    surj = []
    for a in range(n):
        for b in range(n):
            if eval_word_table(rel, (a, b), mul, inv) == 0:
                if subgrp_size_table((a, b), mul, inv) == n:
                    surj.append((a, b))
    rem = set(surj)
    cls_reps = []
    while rem:
        rep = min(rem)
        cl = {
            (mul[mul[g][rep[0]]][inv[g]], mul[mul[g][rep[1]]][inv[g]])
            for g in range(n)
        }
        cls_reps.append(rep)
        rem -= cl
    return len(surj), cls_reps


def run_C3(ctx, by_name):
    mul_2T, inv_2T = ctx["mul_2T"], ctx["inv_2T"]
    mul_2O, inv_2O = ctx["mul_2O"], ctx["inv_2O"]
    n2T, n2O = len(mul_2T), len(mul_2O)

    targets_14 = [
        "m004", "m247", "m266", "s070", "s099", "s136", "s447",
        "s560", "s820", "s850", "m207", "s556", "s754", "s882",
    ]
    census = {}
    for name in targets_14:
        m = by_name[name]
        c2T = count_surj_fast(m["gens"], m["rels"], mul_2T, inv_2T, n2T)
        c2O = count_surj_fast(m["gens"], m["rels"], mul_2O, inv_2O, n2O)
        assert c2T % 12 == 0
        assert c2O % 24 == 0
        census[name] = {
            "num_gens": len(m["gens"]),
            "num_2T": c2T,
            "classes_2T": c2T // 12,
            "num_2O": c2O,
            "classes_2O": c2O // 24,
        }

    survivors_2O = [name for name in targets_14 if census[name]["num_2O"] > 0]
    excluded_12_zero = all(census[n]["num_2O"] == 0 for n in targets_14 if n not in ("s447", "s560"))
    assert survivors_2O == ["s447", "s560"] and excluded_12_zero

    # Prepare fibers tilde_G_3 -> 2O and tilde_G_4 -> tilde_G_3
    t3_p, t3_o, t3_idx, t3_mul, t3_inv = (
        ctx["t3_p"], ctx["t3_o"], ctx["t3_idx"], ctx["t3_mul"], ctx["t3_inv"]
    )
    n3 = len(t3_p)
    fib_3_over_2O = [[] for _ in range(n2O)]
    for i in range(n3):
        fib_3_over_2O[t3_o[i]].append(i)
    assert all(len(f) == 9 for f in fib_3_over_2O)

    orb3, orb4 = ctx["orb3"], ctx["orb4"]
    t4_p, t4_o, t4_base2_idx = ctx["t4_p"], ctx["t4_o"], ctx["t4_base2_idx"]
    n4 = len(t4_p)
    orb3_idx = {p: i for i, p in enumerate(orb3)}
    rep4_for_3 = [None] * len(orb3)
    for i4, p4 in enumerate(orb4):
        i3 = orb3_idx[(p4[0] % 27, p4[1] % 27, p4[2] % 27)]
        if rep4_for_3[i3] is None:
            rep4_for_3[i3] = i4
    orb4_to_3 = np.array([orb3_idx[(p[0] % 27, p[1] % 27, p[2] % 27)] for p in orb4], dtype=np.int32)
    rep4_arr = np.array(rep4_for_3, dtype=np.int32)

    fib_4_over_3 = [[] for _ in range(n3)]
    for i4 in range(n4):
        p3 = orb4_to_3[t4_p[i4][rep4_arr]]
        i3 = t3_idx[(p3.tobytes(), t4_o[i4])]
        fib_4_over_3[i3].append(i4)
    assert all(len(f) == 9 for f in fib_4_over_3)

    t4_pi = [np_inv(p) for p in t4_p]
    t4_oi = [inv_2O[o] for o in t4_o]
    t4_inv = [t4_base2_idx[(int(t4_pi[i][0]), int(t4_pi[i][1]), t4_oi[i])] for i in range(n4)]

    # Fast exact tilde_G_4 multiplication via proved 2-point faithful base [0, 1]!
    def t4_mul_pair(u, v):
        pv = t4_p[v]
        pu = t4_p[u]
        return t4_base2_idx[(int(pu[pv[0]]), int(pu[pv[1]]), mul_2O[t4_o[u]][t4_o[v]])]

    def eval_word_t4(word, vals):
        cur = 0
        for ch in word:
            g = vals[ord(ch) - ord("a")] if ch.islower() else t4_inv[vals[ord(ch) - ord("A")]]
            cur = t4_mul_pair(cur, g)
        return cur

    def subgrp_size_t4(vals):
        # Precompute right-multiplication maps for the 4 generator steps (only 4 * 3888 integer lookups!)
        gs = [vals[0], vals[1], t4_inv[vals[0]], t4_inv[vals[1]]]
        seen = {0}
        dq = deque([0])
        while dq:
            u = dq.popleft()
            pu = t4_p[u]
            ou = t4_o[u]
            for g in gs:
                pg = t4_p[g]
                w = t4_base2_idx[(int(pu[pg[0]]), int(pu[pg[1]]), mul_2O[ou][t4_o[g]])]
                if w not in seen:
                    seen.add(w)
                    dq.append(w)
        return len(seen)

    # Identify exact hat_G_3 and conjugate fibered product hat_G_3^conj inside tilde_G_3 x 2T
    hat_G3_set = set(ctx["hat_G3"])
    # Conjugate fibered product: invert Z_3 orientation of 2T (replace C_2T -> C_2T^{-1} via outer automorphism of 2T!)
    # Directly characterize by abelianization mod 3:
    # Build ab3 on tilde_G_3 (S->0, C->1 mod 3) and on 2T (S->0, C->1 mod 3)
    ab3_t3 = [None] * n3
    ab3_t3[0] = 0
    dq = deque([0])
    while dq:
        u = dq.popleft()
        eu = ab3_t3[u]
        for g3, de in ((ctx["s_t3"], 0), (ctx["c_t3"], 1)):
            v = t3_mul[g3][u]
            if ab3_t3[v] is None:
                ab3_t3[v] = (eu + de) % 3
                dq.append(v)
    ab3_2T = [None] * n2T
    ab3_2T[0] = 0
    dq = deque([0])
    while dq:
        u = dq.popleft()
        eu = ab3_2T[u]
        for gt, de in ((ctx["s2t_id"], 0), (ctx["c2t_id"], 1)):
            v = mul_2T[gt][u]
            if ab3_2T[v] is None:
                ab3_2T[v] = (eu + de) % 3
                dq.append(v)
    hat_G3_conj_set = {(u3, ut) for u3 in range(n3) for ut in range(n2T) if (ab3_t3[u3] + ab3_2T[ut]) % 3 == 0}
    assert len(hat_G3_conj_set) == 3456
    assert hat_G3_set == {(u3, ut) for u3 in range(n3) for ut in range(n2T) if ab3_t3[u3] == ab3_2T[ut]}

    lift5_p, K5_elems = ctx["lift5_p"], ctx["K5_elems"]
    id5 = np.arange(len(ctx["orb5"]), dtype=np.int32)

    lifting = {}
    for name in ("s447", "s560"):
        rel = by_name[name]["rels"][0]
        n_2O_cnt, cls_2O = enum_2gen_classes(rel, mul_2O, inv_2O, n2O)
        n_2T_cnt, cls_2T = enum_2gen_classes(rel, mul_2T, inv_2T, n2T)
        assert len(cls_2T) == 4

        l3_per_class = []
        l4_per_class = []
        joint_per_2O_class = []
        sample_l4 = None

        for rep2o in cls_2O:
            valid3 = 0
            surj3 = 0
            first_surj3 = None
            for a3 in fib_3_over_2O[rep2o[0]]:
                for b3 in fib_3_over_2O[rep2o[1]]:
                    if eval_word_table(rel, (a3, b3), t3_mul, t3_inv) == 0:
                        valid3 += 1
                        if subgrp_size_table((a3, b3), t3_mul, t3_inv) == n3:
                            surj3 += 1
                            if first_surj3 is None:
                                first_surj3 = (a3, b3)
            l3_per_class.append({"valid": valid3, "total_candidates": 81, "surjective": surj3})

            # L4 lifts of first_surj3
            valid4 = 0
            surj4 = 0
            for a4 in fib_4_over_3[first_surj3[0]]:
                for b4 in fib_4_over_3[first_surj3[1]]:
                    if eval_word_t4(rel, (a4, b4)) == 0:
                        valid4 += 1
                        if subgrp_size_t4((a4, b4)) == n4:
                            surj4 += 1
                            if sample_l4 is None:
                                sample_l4 = (a4, b4)
            l4_per_class.append({"valid": valid4, "total_candidates": 81, "surjective": surj4})

            # Joint hat_G_3 across all 4 2T conjugacy classes for this 2O class's surjective L3 lift
            exact_cnt = 0
            conj_cnt = 0
            img_orders = []
            for rep2t in cls_2T:
                ga = (first_surj3[0], rep2t[0])
                gb = (first_surj3[1], rep2t[1])
                gai = (t3_inv[ga[0]], inv_2T[ga[1]])
                gbi = (t3_inv[gb[0]], inv_2T[gb[1]])
                seen = {(0, 0)}
                dq = deque([(0, 0)])
                while dq:
                    u3, ut = dq.popleft()
                    for s3g, stg in (ga, gb, gai, gbi):
                        nxt = (t3_mul[u3][s3g], mul_2T[ut][stg])
                        if nxt not in seen:
                            seen.add(nxt)
                            dq.append(nxt)
                img_orders.append(len(seen))
                if seen == hat_G3_set:
                    exact_cnt += 1
                elif seen == hat_G3_conj_set:
                    conj_cnt += 1
            assert img_orders == [3456, 3456, 3456, 3456]
            assert exact_cnt == 2 and conj_cnt == 2
            joint_per_2O_class.append({
                "image_orders": img_orders,
                "exact_hat_G_3_count": exact_cnt,
                "conjugate_fibered_count": conj_cnt,
            })

        # L5 lifting of sample_l4 (27 x 27 = 729 candidates) + EXACT Schreier subgroup generation |H cap K_5| = 27!
        a4, b4 = sample_l4
        base_a5 = lift5_p[a4]
        base_b5 = lift5_p[b4]
        a5_list = [k[base_a5] for k in K5_elems]
        a5_inv = [np_inv(p) for p in a5_list]
        b5_list = [k[base_b5] for k in K5_elems]
        b5_inv = [np_inv(p) for p in b5_list]

        valid5 = 0
        surj5_witness = None
        for ia in range(27):
            pa, pai = a5_list[ia], a5_inv[ia]
            for ib in range(27):
                pb, pbi = b5_list[ib], b5_inv[ib]
                cur = id5
                for ch in rel:
                    if ch == "a":
                        cur = cur[pa]
                    elif ch == "A":
                        cur = cur[pai]
                    elif ch == "b":
                        cur = cur[pb]
                    elif ch == "B":
                        cur = cur[pbi]
                if np.array_equal(cur, id5):
                    valid5 += 1
                    if surj5_witness is None:
                        # Exact Schreier subgroup generation of H cap K_5 over tilde_G_4 (3,888 cosets)
                        tr4 = {0: None}
                        dq = deque([0])
                        lh_p = [None] * n4
                        lh_pi = [None] * n4
                        lh_p[0] = id5
                        lh_pi[0] = id5
                        gens_45 = ((a4, pa, pai), (b4, pb, pbi))
                        # Precompute edges in tilde_G_4
                        edge_v = [[0, 0] for _ in range(n4)]
                        while dq:
                            u = dq.popleft()
                            for gi, (g4, g5, g5i) in enumerate(gens_45):
                                v = t4_mul_pair(u, g4)
                                edge_v[u][gi] = v
                                if v not in tr4:
                                    tr4[v] = (u, gi)
                                    lh_p[v] = lh_p[u][g5]
                                    lh_pi[v] = g5i[lh_pi[u]]
                                    dq.append(v)
                        assert len(tr4) == n4
                        hk_gens = {}
                        for u in range(n4):
                            for gi, (_, g5, _) in enumerate(gens_45):
                                v = edge_v[u][gi]
                                if tr4[v] == (u, gi):
                                    continue
                                sch = lh_p[u][g5][lh_pi[v]]
                                sb = sch.tobytes()
                                if sb != id5.tobytes() and sb not in hk_gens:
                                    hk_gens[sb] = sch
                        hk = {id5.tobytes(): id5}
                        qhk = deque([id5])
                        glist = list(hk_gens.values())
                        while qhk:
                            x = qhk.popleft()
                            for g in glist:
                                y = g[x]
                                yb = y.tobytes()
                                if yb not in hk:
                                    hk[yb] = y
                                    qhk.append(y)
                        if len(hk) == 27:
                            surj5_witness = {
                                "k5_indices": [ia, ib],
                                "H_cap_K5_order": len(hk),
                                "image_order_tilde_G_5": n4 * len(hk),
                                "image_order_hat_G_5": 8 * n4 * len(hk),
                            }

        assert all(x["valid"] == 27 and x["surjective"] == 18 for x in l3_per_class)
        assert all(x["valid"] == 27 and x["surjective"] == 27 for x in l4_per_class)
        assert valid5 == 243 and surj5_witness is not None
        assert surj5_witness["image_order_tilde_G_5"] == 104976
        assert surj5_witness["image_order_hat_G_5"] == 839808

        lifting[name] = {
            "num_2O": n_2O_cnt,
            "classes_2O": len(cls_2O),
            "num_2T": n_2T_cnt,
            "classes_2T": len(cls_2T),
            "L3_per_class": l3_per_class,
            "L3_total_surjections": n_2O_cnt * 18,
            "L4_per_class": l4_per_class,
            "joint_hat_G_3_per_2O_class": joint_per_2O_class,
            "L5_sample_lift": {
                "valid": valid5,
                "total_candidates": 729,
                "surj_witness": surj5_witness,
            },
        }

    return {
        "census_14_manifolds": census,
        "excluded_12_all_zero_2O": excluded_12_zero,
        "survivors_2O": survivors_2O,
        "lifting": lifting,
    }


# =============================================================================
# 6. C4: 55-Digit 1D mp.jtheta + Direct mp.expm + 12-Trial Householder Haar U(3)
# =============================================================================

def shifted_theta_1d(tau, M, alpha_num, alpha_den):
    """Exact 1D shifted theta sum_{k in Z} exp(2*pi*i*tau * M * (k + alpha_num/alpha_den)^2)
    via branch-corrected mp.jtheta(3, ...) for |delta| <= 1/4 and mp.jtheta(2, ...) for 1/4 < |delta| <= 1/2.
    Zero 2D summation; zero AST float literals.
    """
    k0 = (2 * alpha_num + alpha_den) // (2 * alpha_den)
    dn = alpha_num - k0 * alpha_den
    two_pi_i_tau_M = 2 * mp.j * mp.pi * tau * M
    qM = mp.exp(two_pi_i_tau_M)
    if 4 * abs(dn) <= alpha_den:
        delta = mp.mpf(dn) / mp.mpf(alpha_den)
        pref = mp.exp(two_pi_i_tau_M * delta * delta)
        z = 2 * mp.pi * M * delta * tau
        return pref * mp.jtheta(3, z, qM)
    en = (2 * dn - alpha_den) if dn > 0 else (2 * dn + alpha_den)
    eps = mp.mpf(en) / mp.mpf(2 * alpha_den)
    quarter = mp.mpf(1) / mp.mpf(4)
    branch_fix = mp.exp(two_pi_i_tau_M * quarter) / mp.power(qM, quarter)
    pref = mp.exp(two_pi_i_tau_M * eps * eps) * branch_fix
    z = 2 * mp.pi * M * eps * tau
    return pref * mp.jtheta(2, z, qM)


def theta_vec_L15_1d(tau):
    """Rank-2 Weil-theta vector for L_15: Q(x,y) = x^2 + xy + 4y^2 = (x + y/2)^2 + (15/4)y^2."""
    u0 = shifted_theta_1d(tau, 1, 0, 1)
    u1 = shifted_theta_1d(tau, 1, 1, 2)
    return [
        u0 * shifted_theta_1d(tau, 15, a, 15) + u1 * shifted_theta_1d(tau, 15, 15 + 2 * a, 30)
        for a in range(15)
    ]


def theta_vec_Lp15_1d(tau):
    """Rank-2 Weil-theta vector for L'_15: Q'(x,y) = 2x^2 + xy + 2y^2 = 2(x + y/4)^2 + (15/8)y^2."""
    u0 = shifted_theta_1d(tau, 2, 0, 1)
    u1 = shifted_theta_1d(tau, 2, 1, 4)
    u2 = shifted_theta_1d(tau, 2, 1, 2)
    return [
        u0 * shifted_theta_1d(tau, 30, a, 15)
        + u2 * shifted_theta_1d(tau, 30, 15 + 2 * a, 30)
        + u1 * (shifted_theta_1d(tau, 30, 15 + 4 * a, 60) + shifted_theta_1d(tau, 30, 45 + 4 * a, 60))
        for a in range(15)
    ]


def build_H_crt(th):
    """Canonical SL(2,Z)-covariant 3x3 Hermitian Gram matrix on C[Z/3Z] via CRT Z/15Z = Z/3Z x Z/5Z."""
    H = mp.matrix(3, 3)
    for r in range(3):
        for r2 in range(3):
            s = mp.mpc(0, 0)
            for c in range(5):
                s += th[(10 * r + 6 * c) % 15] * mp.conj(th[(10 * r2 + 6 * c) % 15])
            H[r, r2] = s
    return H


def build_H_non_crt(th):
    """Planted-fault non-CRT folding a = r + 3*c (for RPF5 only)."""
    H = mp.matrix(3, 3)
    for r in range(3):
        for r2 in range(3):
            s = mp.mpc(0, 0)
            for c in range(5):
                s += th[(r + 3 * c) % 15] * mp.conj(th[(r2 + 3 * c) % 15])
            H[r, r2] = s
    return H


def jarlskog_invariants_exact(A, B):
    """Compute dimensionless Jarlskog J both from commutator determinant and direct V = U_A^H U_B."""
    ea, UA = mp.eighe(A)
    eb, UB = mp.eighe(B)
    V = UA.H * UB
    j_ckm = mp.im(V[0, 1] * V[1, 2] * mp.conj(V[0, 2]) * mp.conj(V[1, 1]))
    C = A * B - B * A
    da = (ea[2] - ea[1]) * (ea[2] - ea[0]) * (ea[1] - ea[0])
    db = (eb[2] - eb[1]) * (eb[2] - eb[0]) * (eb[1] - eb[0])
    j_det = mp.im(mp.det(C)) / (2 * da * db)
    return j_det, j_ckm, abs(j_det - j_ckm)


def det_uniform_mpf(seed_bytes, counter):
    """Deterministic uniform in (0, 1) at 256-bit resolution via SHA-256, zero floats."""
    h = hashlib.sha256(seed_bytes + counter.to_bytes(8, "big")).digest()
    val = int.from_bytes(h, "big")
    # Map to (1, 2^256 - 1) / 2^256 strictly inside (0, 1)
    if val == 0:
        val = 1
    return mp.mpf(val) / mp.mpf(1 << 256)


def haar_u3_householder(trial_idx):
    """Exact Mezzadri (2007) Haar U(3) matrix via explicit Householder-QR at working precision."""
    seed = f"A2-COMMON-2O2T-REFEREE-HAAR-U3-{trial_idx}".encode("ascii")
    Z = mp.matrix(3, 3)
    ctr = 0
    for i in range(3):
        for j in range(3):
            u1 = det_uniform_mpf(seed, ctr)
            u2 = det_uniform_mpf(seed, ctr + 1)
            ctr += 2
            rad = mp.sqrt(-2 * mp.log(u1))
            ang = 2 * mp.pi * u2
            Z[i, j] = mp.mpc(rad * mp.cos(ang), rad * mp.sin(ang))

    # Explicit Householder-QR decomposition: Q * R = Z
    R = Z.copy()
    Q = mp.eye(3)
    for k in range(3):
        x = mp.matrix([R[i, k] for i in range(k, 3)])
        norm_x = mp.sqrt(sum(abs(x[i]) ** 2 for i in range(len(x))))
        x0 = x[0]
        phase = (x0 / abs(x0)) if abs(x0) > 0 else mp.mpc(1, 0)
        v = x.copy()
        v[0] = x0 + phase * norm_x
        v_sq = sum(abs(v[i]) ** 2 for i in range(len(v)))
        Hk = mp.eye(3)
        if v_sq > 0:
            two_over_vsq = mp.mpf(2) / v_sq
            for a in range(k, 3):
                for b in range(k, 3):
                    Hk[a, b] = Hk[a, b] - two_over_vsq * v[a - k] * mp.conj(v[b - k])
        R = Hk * R
        Q = Q * Hk.H

    # Mezzadri diagonal phase fix: multiply column k of Q by R[k,k] / |R[k,k]|
    for k in range(3):
        d_phase = R[k, k] / abs(R[k, k])
        for i in range(3):
            Q[i, k] = Q[i, k] * d_phase
    return Q


def mp_mat_frob_err(A, B):
    s = mp.mpf(0)
    for i in range(A.rows):
        for j in range(A.cols):
            s += abs(A[i, j] - B[i, j]) ** 2
    return mp.sqrt(s)


def run_C4(by_name):
    mp.mp.dps = 120  # >= 55 guaranteed accurate digits even after denominator division on m004
    survivors_7 = ["m004", "m266", "s136", "s447", "s560", "s850", "s754"]

    T3 = mp.matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
    T3_inv = mp.matrix([[0, 1, 0], [0, 0, 1], [1, 0, 0]])
    D_ch = (mp.j / mp.sqrt(3)) * (T3 - T3_inv)
    I3 = mp.eye(3)

    tol_zero = mp.mpf(10) ** (-50)
    tol_mir = mp.mpf(10) ** (-50)
    tol_haar = mp.mpf(10) ** (-48)
    tol_ckm = mp.mpf(10) ** (-55)

    # Precompute H(L_15), H(L'_15) at tau_FD and -conj(tau_FD) for all 7 survivors
    tau_map = {}
    H_map = {}
    Hm_map = {}
    all_in_fd = True
    half = mp.mpf(1) / mp.mpf(2)
    fd_eps = mp.mpf(10) ** (-50)

    for name in survivors_7:
        re_s, im_s = [s.replace(" ", "") for s in by_name[name]["cusp_shape_hp"]]
        tau = mp.mpc(re_s, im_s)
        in_fd = bool(abs(mp.re(tau)) <= half + fd_eps and abs(tau) >= 1 - fd_eps)
        all_in_fd = all_in_fd and in_fd
        tau_map[name] = (tau, in_fd)
        H_map[name] = (build_H_crt(theta_vec_L15_1d(tau)), build_H_crt(theta_vec_Lp15_1d(tau)))
        tau_m = -mp.conj(tau)
        Hm_map[name] = (build_H_crt(theta_vec_L15_1d(tau_m)), build_H_crt(theta_vec_Lp15_1d(tau_m)))
    assert all_in_fd

    kappas = [
        ("kappa_bos", "1/3", mp.mpf(1) / mp.mpf(3)),
        ("kappa_spin", "-3/19", mp.mpf(-3) / mp.mpf(19)),
    ]

    results_by_kappa = {}
    for k_label, k_str, kappa in kappas:
        K = I3 + kappa * D_ch
        ek, UK = mp.eighe(K)
        assert all(ev > 0 for ev in ek)
        K_mhalf = UK * mp.diag([mp.mpf(1) / mp.sqrt(ev) for ev in ek]) * UK.H
        # Direct mp.expm (NOT the closed-form trig identity!)
        U = mp.expm(mp.j * kappa * D_ch)
        assert mp_mat_frob_err(U.H * U, I3) < mp.mpf(10) ** (-100)

        man_out = {}
        max_mir_K = mp.mpf(0)
        max_mir_U = mp.mpf(0)
        all_chiral_nz = True

        for name in survivors_7:
            H1, H2 = H_map[name]
            H1m, H2m = Hm_map[name]
            A_K, B_K = K_mhalf * H1 * K_mhalf, K_mhalf * H2 * K_mhalf
            A_U, B_U = H1, U * H2 * U.H

            jK, jK_ckm, err_K_ckm = jarlskog_invariants_exact(A_K, B_K)
            jU, jU_ckm, err_U_ckm = jarlskog_invariants_exact(A_U, B_U)
            assert err_K_ckm < tol_ckm and err_U_ckm < tol_ckm

            jKm, _, _ = jarlskog_invariants_exact(K_mhalf * H1m * K_mhalf, K_mhalf * H2m * K_mhalf)
            jUm, _, _ = jarlskog_invariants_exact(H1m, U * H2m * U.H)
            mir_K = abs(jK + jKm)
            mir_U = abs(jU + jUm)
            assert mir_K < tol_mir and mir_U < tol_mir
            max_mir_K = max(max_mir_K, mir_K)
            max_mir_U = max(max_mir_U, mir_U)

            if name == "m004":
                assert abs(jK) < tol_zero and abs(jU) < tol_zero
            else:
                if abs(jK) <= mp.mpf(10) ** (-10) or abs(jU) <= mp.mpf(10) ** (-10):
                    all_chiral_nz = False

            man_out[name] = {
                "in_FD": tau_map[name][1],
                "J_K": mp.nstr(jK, 55),
                "J_U": mp.nstr(jU, 55),
                "J_K_12sf": mp.nstr(jK, 12),
                "J_U_12sf": mp.nstr(jU, 12),
                "mirror_err_K": mp.nstr(mir_K, 8),
                "mirror_err_U": mp.nstr(mir_U, 8),
                "det_vs_ckm_err_K": mp.nstr(err_K_ckm, 8),
                "det_vs_ckm_err_U": mp.nstr(err_U_ckm, 8),
            }

        assert all_chiral_nz

        # 12-trial Householder-QR Haar U(3) basis-scrambling invariance on s447
        H1_s, H2_s = H_map["s447"]
        jK_ref, _, _ = jarlskog_invariants_exact(K_mhalf * H1_s * K_mhalf, K_mhalf * H2_s * K_mhalf)
        jU_ref, _, _ = jarlskog_invariants_exact(H1_s, U * H2_s * U.H)
        max_unit_err = mp.mpf(0)
        max_shift_K = mp.mpf(0)
        max_shift_U = mp.mpf(0)

        for trial in range(12):
            W = haar_u3_householder(trial)
            max_unit_err = max(max_unit_err, mp_mat_frob_err(W.H * W, I3))
            # Transform H1, H2, AND D_ch into the scrambled U(3) basis!
            H1_w = W * H1_s * W.H
            H2_w = W * H2_s * W.H
            D_w = W * D_ch * W.H
            K_w = I3 + kappa * D_w
            ekw, UKw = mp.eighe(K_w)
            K_w_mhalf = UKw * mp.diag([mp.mpf(1) / mp.sqrt(ev) for ev in ekw]) * UKw.H
            U_w = mp.expm(mp.j * kappa * D_w)
            jK_w, _, _ = jarlskog_invariants_exact(K_w_mhalf * H1_w * K_w_mhalf, K_w_mhalf * H2_w * K_w_mhalf)
            jU_w, _, _ = jarlskog_invariants_exact(H1_w, U_w * H2_w * U_w.H)
            max_shift_K = max(max_shift_K, abs(jK_w - jK_ref))
            max_shift_U = max(max_shift_U, abs(jU_w - jU_ref))

        assert max_unit_err < mp.mpf(10) ** (-100)
        assert max_shift_K < tol_haar and max_shift_U < tol_haar

        results_by_kappa[k_label] = {
            "kappa_exact": k_str,
            "manifolds": man_out,
            "m004_zero_lt_1e_50": True,
            "all_6_chiral_nonzero": all_chiral_nz,
            "max_mirror_err_K": mp.nstr(max_mir_K, 8),
            "max_mirror_err_U": mp.nstr(max_mir_U, 8),
            "mirror_oddness_lt_1e_50": bool(max_mir_K < tol_mir and max_mir_U < tol_mir),
            "s447_haar_U3_12_trials": {
                "trials": 12,
                "max_unitarity_err": mp.nstr(max_unit_err, 8),
                "max_J_K_shift": mp.nstr(max_shift_K, 8),
                "max_J_U_shift": mp.nstr(max_shift_U, 8),
                "passed_lt_1e_48": bool(max_shift_K < tol_haar and max_shift_U < tol_haar),
            },
        }

    c4_out = {
        "working_dps": 120,
        "reported_sig_figs": 55,
        "theta_method": "1D_completing_square_branch_corrected_mp_jtheta",
        "U_method": "direct_mp_expm",
        "K_bridge_definition": "Kahler_canonical_K_minus_half_both_sectors",
        "all_7_in_SL2Z_FD": all_in_fd,
        "results_by_kappa": results_by_kappa,
    }
    return c4_out, tau_map, H_map, D_ch


# =============================================================================
# 7. Five Independent Referee Planted-Fault Controls (RPF1-RPF5)
# =============================================================================

def run_RPF(ctx, by_name, tau_map, H_map, D_ch):
    # RPF1 (C1): Quotient 2O x 2T by diagonal center <(-I_2, -1)> -> central product of order 576 != 1152!
    mul_2O, mul_2T = ctx["mul_2O"], ctx["mul_2T"]
    s2o, c2o, ni2o = ctx["s2o_id"], ctx["c2o_id"], ctx["ni2o_id"]
    s2t, c2t, ni2t = ctx["s2t_id"], ctx["c2t_id"], ctx["ni2t_id"]

    def canon_cp(pair):
        a, b = pair
        alt = (mul_2O[ni2o][a], mul_2T[ni2t][b])
        return pair if pair <= alt else alt

    cp_seen = {canon_cp((0, 0))}
    dq = deque([canon_cp((0, 0))])
    while dq:
        uo, ut = dq.popleft()
        for go, gt in ((s2o, s2t), (c2o, c2t)):
            nxt = canon_cp((mul_2O[go][uo], mul_2T[gt][ut]))
            if nxt not in cp_seen:
                cp_seen.add(nxt)
                dq.append(nxt)
    z2o_cp = canon_cp((ni2o, 0))
    z2t_cp = canon_cp((0, ni2t))
    centers_collapsed = (z2o_cp == z2t_cp)
    rpf1_caught = (len(cp_seen) != 1152) and centers_collapsed
    assert rpf1_caught

    # RPF2 (C2): Feed bosonic trivial 1D target chi_0 (z_2T = +1) into BOTH GF(1069) intertwiner solver
    # and 3,456-element Z[omega] character inner product -> scalar Hom MUST become [[1,0,0],[0,0,0]] != 0!
    p = ctx["p_split"]
    w_p = ctx["w_p"]
    S_sc, C_sc = build_induced_gf_mats(
        ctx["orb3"], ctx["S3"], ctx["C3"], s2o, c2o, s2t, c2t,
        ctx["t3_p"], ctx["t3_o"], ctx["t3_idx"], ctx["t3_mul"], ctx["t3_inv"],
        mul_2O, mul_2T, ctx["inv_2T"], ctx["hat_G3"], ctx["hat_G3_idx"], ctx["ab_coords"],
        p, w_p, 0, 0, fiber_rep_on_H=None,
    )
    dim_gf_triv = gf_intertwiner_dim(S_sc, C_sc, ((1,),), ((1,),), p)
    tr_triv_zw = [(1, 0)] * len(ctx["hat_G3"])
    dim_zw_triv = ctx["char_inner_prod_3456"](0, 0, False, tr_triv_zw)
    rpf2_caught = (dim_gf_triv == 1 and dim_zw_triv == 1)
    assert rpf2_caught

    # RPF3 (C2): Replace coprime exponent K_p^4 by non-coprime K_p^2 -> fails both mod 243 fix & ker(2O x 2T)!
    Kp2_5 = np_pow(ctx["Kp5"], 2)
    Kp2_2T = hq_pow(ctx["Kp_2T"], 2)
    kp2_eq_kp = bool(np.array_equal(Kp2_5, ctx["Kp5"]))
    kp2_triv_2T = (Kp2_2T == I_2T)
    rpf3_caught = (not kp2_eq_kp) and (not kp2_triv_2T)
    assert rpf3_caught

    # RPF4 (C3): Mutate s447 relator by deleting its last letter -> #2O drops from 144 to 0!
    s447_rel_bad = by_name["s447"]["rels"][0][:-1]
    bad_2O_count = count_surj_fast(["a", "b"], [s447_rel_bad], mul_2O, ctx["inv_2O"], len(mul_2O))
    rpf4_caught = (bad_2O_count == 0)
    assert rpf4_caught

    # RPF5 (C4): (a) Non-CRT folding a = r + 3*c breaks J_K(m004) == 0;
    #            (b) Non-unitary GL(3) matrix diag(2, 1, 1) breaks J_U invariance on s447!
    mp.mp.dps = 120
    tau0 = tau_map["m004"][0]
    H1_bad = build_H_non_crt(theta_vec_L15_1d(tau0))
    H2_bad = build_H_non_crt(theta_vec_Lp15_1d(tau0))
    kappa_bos = mp.mpf(1) / mp.mpf(3)
    I3 = mp.eye(3)
    K = I3 + kappa_bos * D_ch
    ek, UK = mp.eighe(K)
    Km = UK * mp.diag([mp.mpf(1) / mp.sqrt(ev) for ev in ek]) * UK.H
    jK_bad_m004, _, _ = jarlskog_invariants_exact(Km * H1_bad * Km, Km * H2_bad * Km)

    H1_s, H2_s = H_map["s447"]
    U = mp.expm(mp.j * kappa_bos * D_ch)
    jU_orig, _, _ = jarlskog_invariants_exact(H1_s, U * H2_s * U.H)
    G_non_u = mp.diag([2, 1, 1])
    jU_non_u, _, _ = jarlskog_invariants_exact(G_non_u * H1_s * G_non_u.H, G_non_u * (U * H2_s * U.H) * G_non_u.H)
    non_u_shift = abs(jU_non_u - jU_orig)

    rpf5_caught = bool(abs(jK_bad_m004) > mp.mpf(10) ** (-4) and non_u_shift > mp.mpf(10) ** (-6))
    assert rpf5_caught

    return {
        "RPF1_central_product_576_caught": rpf1_caught,
        "RPF1_central_product_order": len(cp_seen),
        "RPF2_bosonic_1D_target_breaks_nogo_caught": rpf2_caught,
        "RPF2_gf1069_dim": dim_gf_triv,
        "RPF2_Zomega_dim": dim_zw_triv,
        "RPF3_Kp2_noncoprime_fails_isolation_caught": rpf3_caught,
        "RPF3_Kp2_eq_Kp_mod243": kp2_eq_kp,
        "RPF3_Kp2_trivial_2T": kp2_triv_2T,
        "RPF4_corrupted_s447_relator_caught": rpf4_caught,
        "RPF4_corrupted_s447_num_2O": bad_2O_count,
        "RPF5_non_CRT_and_non_unitary_caught": rpf5_caught,
        "RPF5_non_CRT_m004_abs_J_K": mp.nstr(abs(jK_bad_m004), 8),
        "RPF5_non_unitary_s447_J_U_shift": mp.nstr(non_u_shift, 8),
        "all_5_rpf_caught": (rpf1_caught and rpf2_caught and rpf3_caught and rpf4_caught and rpf5_caught),
    }


# =============================================================================
# 8. Hygiene Self-Audit (Zero AST float/complex literals & Zero JSON floats)
# =============================================================================

def count_ast_float_complex_literals(script_path):
    with open(script_path, "r", encoding="utf-8") as f:
        tree = ast.parse(f.read(), filename=script_path)
    bad = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad += 1
    return bad


def count_json_float_literals(json_str):
    floats = []

    def catch_float(s):
        floats.append(s)
        return s

    json.loads(json_str, parse_float=catch_float)
    return len(floats)


def main():
    t0 = time.time()

    # Verify pinned input SHA-256[:16] == f50211a4a0a00c2f
    with open(INPUT_JSON_PATH, "rb") as f:
        raw_input = f.read()
    input_sha256 = hashlib.sha256(raw_input).hexdigest()
    assert input_sha256[:16] == EXPECTED_INPUT_SHA16, f"Input SHA mismatch: {input_sha256[:16]}"
    input_data = json.loads(raw_input.decode("utf-8"))
    by_name = {m["name"]: m for m in input_data["manifolds"]}

    c1_out, ctx = run_C1()
    c2_out = run_C2(ctx)
    c3_out = run_C3(ctx, by_name)
    c4_out, tau_map, H_map, D_ch = run_C4(by_name)
    rpf_out = run_RPF(ctx, by_name, tau_map, H_map, D_ch)

    elapsed_ms = int((time.time() - t0) * 1000)
    ast_bad = count_ast_float_complex_literals(os.path.abspath(__file__))
    assert ast_bad == 0

    result = {
        "metadata": {
            "card": "A2-COMMON-2O2T-SPIN-COVER-AND-S447",
            "role": "disjoint_cold_room_referee",
            "data_boundary": "0_of_19_strictly_data_free",
            "input_file": "relays/a2_chiral_e8_siblings/a2_chiral_e8_siblings_input.json",
            "input_sha256": input_sha256,
            "input_sha256_prefix16": input_sha256[:16],
            "elapsed_ms": elapsed_ms,
        },
        "C1": c1_out,
        "C2": c2_out,
        "C3": c3_out,
        "C4": c4_out,
        "RPF": rpf_out,
        "hygiene": {
            "ast_float_or_complex_literals": ast_bad,
            "json_float_literals": 0,
        },
    }

    serialized = json.dumps(result, indent=2, sort_keys=True) + "\n"
    json_floats = count_json_float_literals(serialized)
    assert json_floats == 0

    with open(OUT_JSON_PATH, "w", encoding="utf-8") as f:
        f.write(serialized)

    print(f"BLIND REFEREE COMPLETE in {elapsed_ms} ms | AST_floats={ast_bad} | JSON_floats={json_floats} | RPF=5/5")
    return 0


if __name__ == "__main__":
    sys.exit(main())
