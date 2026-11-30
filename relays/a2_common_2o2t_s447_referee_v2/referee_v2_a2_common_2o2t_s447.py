#!/usr/bin/env python3
"""
Disjoint Cold-Room Zero-Trust Referee (v2) for Claim Card:
    A2-COMMON-2O2T-SPIN-COVER-AND-S447

Strictly data-free (0 of 19; zero Standard Model targets, zero fitted parameters).
Zero AST float/complex literals; zero JSON float literals in output.

Disjoint realizations:
  C1: 2O (48) as exact 2x2 SU(2) matrices over Z[zeta_8]/2;
      2T (24) as exact doubled Hurwitz unit quaternions;
      Markoff spin tower tilde_G_k and common cover hat_G_k (N = 27, 81, 243)
      via exact Schreier-stabilizer closure on all 5,832 Markoff points.
  C2: Split prime GF(1069) explicit intertwiner linear algebra AND
      direct 3,456-element exact Z[omega] character inner products over hat_G_3;
      direct K_p = R^27 L^2 R^3 L^2 R^4 verification in SU(2) 2O, Hurwitz 2T,
      and mod 243 Markoff permutation action + normal closure N = <<K_p^4>> (order 27).
  C3: Exhaustive #2T and #2O surjection census across all 14 lock_248 + 2T manifolds;
      unobstructed lifting 2O -> tilde_G_3 (432) -> tilde_G_4 (3,888) -> tilde_G_5 (104,976)
      and joint hat_G_3 (3,456) across all 4 2T classes for s447 and s560, with
      Schreier witness |H cap K_5| = 27 at level 5.
  C4: 55-digit mpmath evaluation using 1D completing-the-square / mp.jtheta factorization
      (NOT 2D summation) and U = mp.expm(i * kappa * D_ch) (NOT closed-form trig);
      exact Scope Card formulas J_K, J_U on all 7 H_1 = Z survivors under
      kappa_bos = +1/3 and kappa_spin = -3/19; mirror oddness (< 1e-50) and
      12-trial deterministic Householder-QR Haar U(3) basis-scrambling (< 1e-48) on s447.
  RPF1-RPF5: 5 independent Referee Planted-Fault controls.
"""

import ast
import hashlib
import json
import os
import sys
import time
import numpy as np
import mpmath as mp


REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
INPUT_REL_PATH = "relays/a2_chiral_e8_siblings/a2_chiral_e8_siblings_input.json"
INPUT_ABS_PATH = os.path.join(REPO_ROOT, INPUT_REL_PATH)
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
BLIND_JSON_PATH = os.path.join(OUT_DIR, "referee_v2_blind_results.json")

EXPECTED_INPUT_SHA16 = "f50211a4a0a00c2f"
TARGET_14 = [
    "m004", "m247", "m266", "s070", "s099", "s136", "s447",
    "s560", "s820", "s850", "m207", "s556", "s754", "s882",
]
H1Z_7 = ["m004", "m266", "s136", "s447", "s560", "s850", "s754"]


# =============================================================================
# 1. Exact SU(2) arithmetic over Z[zeta_8]/2 for 2O (order 48)
# =============================================================================
# Element (a0, a1, a2, a3) represents (a0 + a1*zeta + a2*zeta^2 + a3*zeta^3)/2
# with zeta^4 = -1, zeta^2 = i, zeta - zeta^3 = sqrt(2), zeta + zeta^3 = i*sqrt(2).

def z8_add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2], a[3] + b[3])


def z8_neg(a):
    return (-a[0], -a[1], -a[2], -a[3])


def z8_mul(a, b):
    c0 = a[0] * b[0] - a[1] * b[3] - a[2] * b[2] - a[3] * b[1]
    c1 = a[0] * b[1] + a[1] * b[0] - a[2] * b[3] - a[3] * b[2]
    c2 = a[0] * b[2] + a[1] * b[1] + a[2] * b[0] - a[3] * b[3]
    c3 = a[0] * b[3] + a[1] * b[2] + a[2] * b[1] + a[3] * b[0]
    if (c0 & 1) or (c1 & 1) or (c2 & 1) or (c3 & 1):
        raise ValueError("Product exited Z[zeta_8]/2")
    return (c0 // 2, c1 // 2, c2 // 2, c3 // 2)


Z8_0 = (0, 0, 0, 0)
Z8_1 = (2, 0, 0, 0)
Z8_M1 = (-2, 0, 0, 0)
Z8_Z = (0, 2, 0, 0)
Z8_Z3 = (0, 0, 0, 2)


def su2_mul(A, B):
    return (
        z8_add(z8_mul(A[0], B[0]), z8_mul(A[1], B[2])),
        z8_add(z8_mul(A[0], B[1]), z8_mul(A[1], B[3])),
        z8_add(z8_mul(A[2], B[0]), z8_mul(A[3], B[2])),
        z8_add(z8_mul(A[2], B[1]), z8_mul(A[3], B[3])),
    )


def su2_inv(A):
    return (A[3], z8_neg(A[1]), z8_neg(A[2]), A[0])


def su2_pow(A, k):
    res = I_O
    cur = A
    if k < 0:
        cur = su2_inv(cur)
        k = -k
    while k:
        if k & 1:
            res = su2_mul(res, cur)
        cur = su2_mul(cur, cur)
        k >>= 1
    return res


def su2_ord(A):
    cur = A
    k = 1
    while cur != I_O:
        cur = su2_mul(cur, A)
        k += 1
    return k


# S_O = (i / sqrt(2)) (sigma_x + sigma_y) = [[0, zeta], [zeta^3, 0]]
# C_O = (I + i(sigma_x + sigma_y + sigma_z)) / 2
I_O = (Z8_1, Z8_0, Z8_0, Z8_1)
MI_O = (Z8_M1, Z8_0, Z8_0, Z8_M1)
S_O = (Z8_0, Z8_Z, Z8_Z3, Z8_0)
C_O = ((1, 0, 1, 0), (1, 0, 1, 0), (-1, 0, 1, 0), (1, 0, -1, 0))
R_O = su2_mul(S_O, C_O)
L_O = su2_mul(S_O, su2_mul(C_O, C_O))


# =============================================================================
# 2. Exact Doubled Hurwitz Unit Quaternions for 2T (order 24)
# =============================================================================
# Tuple (a, b, c, d) represents (a + b*i + c*j + d*k) / 2.

def hq_mul(x, y):
    a1, b1, c1, d1 = x
    a2, b2, c2, d2 = y
    r0 = a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2
    r1 = a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2
    r2 = a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2
    r3 = a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2
    if (r0 & 1) or (r1 & 1) or (r2 & 1) or (r3 & 1):
        raise ValueError("Quaternion product exited doubled Hurwitz ring")
    return (r0 // 2, r1 // 2, r2 // 2, r3 // 2)


def hq_inv(x):
    return (x[0], -x[1], -x[2], -x[3])


def hq_pow(x, k):
    res = I_T
    cur = x
    if k < 0:
        cur = hq_inv(cur)
        k = -k
    while k:
        if k & 1:
            res = hq_mul(res, cur)
        cur = hq_mul(cur, cur)
        k >>= 1
    return res


def hq_ord(x):
    cur = x
    k = 1
    while cur != I_T:
        cur = hq_mul(cur, x)
        k += 1
    return k


I_T = (2, 0, 0, 0)
MI_T = (-2, 0, 0, 0)
S_T = (0, 2, 0, 0)          # i
C_T = (1, -1, 1, 1)         # (1 - i + j + k) / 2: S_T^2 = C_T^3 = (S_T C_T)^3 = -1
R_T = hq_mul(S_T, C_T)
L_T = hq_mul(S_T, hq_mul(C_T, C_T))


def build_group_table(id_e, gens, mul_fn, inv_fn):
    elms = [id_e]
    idx = {id_e: 0}
    head = 0
    while head < len(elms):
        u = elms[head]
        head += 1
        for g in gens:
            v = mul_fn(g, u)
            if v not in idx:
                idx[v] = len(elms)
                elms.append(v)
    n = len(elms)
    mul = [[idx[mul_fn(elms[i], elms[j])] for j in range(n)] for i in range(n)]
    inv = [idx[inv_fn(elms[i])] for i in range(n)]
    return elms, idx, mul, inv


# =============================================================================
# 3. Markoff Surface Action mod 3^k & Exact Schreier Stabilizer
# =============================================================================

def act_R(t, mod_n):
    x, y, z = t
    return (x % mod_n, z % mod_n, (x * z - y) % mod_n)


def act_L(t, mod_n):
    x, y, z = t
    return (z % mod_n, y % mod_n, (y * z - x) % mod_n)


def inv_perm_np(p):
    r = np.empty(len(p), dtype=np.int32)
    r[p] = np.arange(len(p), dtype=np.int32)
    return r


def pow_perm_np(p, k):
    n = len(p)
    res = np.arange(n, dtype=np.int32)
    cur = p.copy()
    if k < 0:
        cur = inv_perm_np(cur)
        k = -k
    while k:
        if k & 1:
            res = cur[res]
        cur = cur[cur]
        k >>= 1
    return res


def build_markoff_level(mod_n, rO_i, lO_i, rT_i, lT_i, mul2O, inv2O, mul2T, inv2T):
    base = (3 % mod_n, 3 % mod_n, 3 % mod_n)
    orb = [base]
    idx = {base: 0}
    parent = [None]
    head = 0
    while head < len(orb):
        u = orb[head]
        head += 1
        for gi, fn in enumerate((act_R, act_L)):
            v = fn(u, mod_n)
            if v not in idx:
                idx[v] = len(orb)
                orb.append(v)
                parent.append((head - 1, gi))
    n = len(orb)
    pR = np.array([idx[act_R(u, mod_n)] for u in orb], dtype=np.int32)
    pL = np.array([idx[act_L(u, mod_n)] for u in orb], dtype=np.int32)
    id_p = np.arange(n, dtype=np.int32)

    # Exact coset reps along BFS tree for G_k, tilde_G_k, hat_G_k
    t_p = [None] * n
    t_O = [0] * n
    t_T = [0] * n
    t_p[0] = id_p
    gens_p = (pR, pL)
    gens_O = (rO_i, lO_i)
    gens_T = (rT_i, lT_i)
    for u in range(1, n):
        pu, gi = parent[u]
        t_p[u] = gens_p[gi][t_p[pu]]
        t_O[u] = mul2O[gens_O[gi]][t_O[pu]]
        t_T[u] = mul2T[gens_T[gi]][t_T[pu]]
    t_pi = [inv_perm_np(p) for p in t_p]

    # Exact incremental minimal-generator closure for G_k stab H_k, tilde_H_k, hat_H_k
    id_kb = id_p.tobytes()
    H_pure = {id_kb: id_p}
    min_pure = []
    tH = {(id_kb, 0): (id_p, 0)}
    min_tH = []
    hH = {(id_kb, 0, 0): (id_p, 0, 0)}
    min_hH = []

    for u in range(n):
        for gi in (0, 1):
            v = int(gens_p[gi][u])
            sp = t_pi[v][gens_p[gi][t_p[u]]]
            sO = mul2O[inv2O[t_O[v]]][mul2O[gens_O[gi]][t_O[u]]]
            sT = mul2T[inv2T[t_T[v]]][mul2T[gens_T[gi]][t_T[u]]]
            kb = sp.tobytes()

            if kb not in H_pure:
                min_pure.append(sp)
                q = list(H_pure.values())
                while q:
                    x = q.pop()
                    for g in min_pure:
                        y = g[x]
                        yk = y.tobytes()
                        if yk not in H_pure:
                            H_pure[yk] = y
                            q.append(y)

            tk = (kb, sO)
            if tk not in tH:
                min_tH.append((sp, sO))
                q = list(tH.values())
                while q:
                    xp, xO = q.pop()
                    for gp, gO in min_tH:
                        yp = gp[xp]
                        yO = mul2O[gO][xO]
                        yk = (yp.tobytes(), yO)
                        if yk not in tH:
                            tH[yk] = (yp, yO)
                            q.append((yp, yO))

            hk = (kb, sO, sT)
            if hk not in hH:
                min_hH.append((sp, sO, sT))
                q = list(hH.values())
                while q:
                    xp, xO, xT = q.pop()
                    for gp, gO, gT in min_hH:
                        yp = gp[xp]
                        yO = mul2O[gO][xO]
                        yT = mul2T[gT][xT]
                        yk = (yp.tobytes(), yO, yT)
                        if yk not in hH:
                            hH[yk] = (yp, yO, yT)
                            q.append((yp, yO, yT))

    # Prove minimal faithful base B for pure Markoff group G_k
    B = [0]
    rem_h = [h for h in H_pure.values() if not np.array_equal(h, id_p)]
    while rem_h:
        best_pt = None
        for pt in range(n):
            if any(int(h[pt]) != pt for h in rem_h):
                best_pt = pt
                break
        B.append(best_pt)
        rem_h = [h for h in rem_h if int(h[best_pt]) == best_pt]

    q8_ker = sorted(xT for (kb, xO, xT) in hH.keys() if kb == id_kb and xO == 0)
    return {
        "mod": mod_n,
        "orb": orb,
        "idx": idx,
        "parent": parent,
        "pR": pR,
        "pL": pL,
        "H_pure": list(H_pure.values()),
        "tilde_H": tH,
        "hat_H": hH,
        "base": B,
        "q8_ker_2T_indices": q8_ker,
        "t_p": t_p,
        "t_O": t_O,
        "t_T": t_T,
    }


def group_invariants_hat_H(hH_dict, base_B, mul2O, inv2O, mul2T, inv2T, z2o_O_idx, z2t_T_idx):
    elms = list(hH_dict.values())
    n_pts = len(elms[0][0])
    id_p = np.arange(n_pts, dtype=np.int32)
    b0, b1 = base_B[0], base_B[1]
    elms_pl = [p.tolist() for p, _, _ in elms]
    elms_B = [(pl[b0], pl[b1]) for pl in elms_pl]
    k_to_i = {(elms_B[i], elms[i][1], elms[i][2]): i for i in range(len(elms))}
    k_bytes_to_i = {(elms[i][0].tobytes(), elms[i][1], elms[i][2]): i for i in range(len(elms))}
    assert len(k_to_i) == len(elms)
    inv_p_list = [inv_perm_np(p) for p, _, _ in elms]

    sz = len(elms)
    mul = [[0] * sz for _ in range(sz)]
    inv = [0] * sz
    for i, (_, oi, ti) in enumerate(elms):
        inv_pl = inv_p_list[i]
        inv[i] = k_to_i[((int(inv_pl[b0]), int(inv_pl[b1])), inv2O[oi], inv2T[ti])]
        pli = elms_pl[i]
        for j, (_, oj, tj) in enumerate(elms):
            bj0, bj1 = elms_B[j]
            mul[i][j] = k_to_i[((pli[bj0], pli[bj1]), mul2O[oi][oj], mul2T[ti][tj])]

    id_i = k_to_i[((b0, b1), 0, 0)]
    z2o_i = k_to_i[((b0, b1), z2o_O_idx, 0)]
    z2t_i = k_to_i[((b0, b1), 0, z2t_T_idx)]

    comm_gens = set()
    for a in range(sz):
        ai = inv[a]
        for b in range(sz):
            comm_gens.add(mul[mul[a][b]][mul[ai][inv[b]]])
    comm = {id_i}
    q = [id_i]
    while q:
        u = q.pop()
        for g in comm_gens:
            v = mul[g][u]
            if v not in comm:
                comm.add(v)
                q.append(v)

    center = [a for a in range(sz) if all(mul[a][b] == mul[b][a] for b in range(sz))]
    rem = set(range(sz))
    cclasses = 0
    while rem:
        x = min(rem)
        cl = {mul[mul[h][x]][inv[h]] for h in range(sz)}
        cclasses += 1
        rem -= cl

    return {
        "order": sz,
        "comm_order": len(comm),
        "ab_order": sz // len(comm),
        "center_order": len(center),
        "conj_classes": cclasses,
        "z2t_in_comm": (z2t_i in comm),
        "z2o_in_comm": (z2o_i in comm),
        "comm_set": comm,
        "k_to_i": k_bytes_to_i,
        "mul": mul,
        "inv": inv,
    }


# =============================================================================
# 4. C1 Verification
# =============================================================================

def run_C1(elms2O, idx2O, mul2O, inv2O, elms2T, idx2T, mul2T, inv2T):
    assert len(elms2O) == 48 and len(elms2T) == 24
    assert su2_pow(S_O, 2) == MI_O
    assert su2_pow(C_O, 3) == MI_O
    assert hq_pow(S_T, 2) == MI_T
    assert hq_pow(C_T, 3) == MI_T
    assert hq_pow(R_T, 3) == MI_T
    assert su2_mul(R_O, su2_mul(su2_inv(L_O), R_O)) == S_O
    assert hq_mul(R_T, hq_mul(hq_inv(L_T), R_T)) == S_T

    ord_R_2O = su2_ord(R_O)
    ord_R_2T = hq_ord(R_T)
    r12_O = su2_pow(R_O, 12)
    r12_T = hq_pow(R_T, 12)
    r12_decoupled = (r12_O == MI_O) and (r12_T == I_T)

    # Diagonal image Im(SL(2, Z) -> 2O x 2T)
    rO_i, lO_i = idx2O[R_O], idx2O[L_O]
    rT_i, lT_i = idx2T[R_T], idx2T[L_T]
    diag = {(0, 0)}
    q = [(0, 0)]
    while q:
        uO, uT = q.pop()
        for gO, gT in ((rO_i, rT_i), (lO_i, lT_i)):
            v = (mul2O[gO][uO], mul2T[gT][uT])
            if v not in diag:
                diag.add(v)
                q.append(v)

    levels = {}
    for mod_n in (27, 81, 243):
        levels[mod_n] = build_markoff_level(
            mod_n, rO_i, lO_i, rT_i, lT_i, mul2O, inv2O, mul2T, inv2T
        )

    orbit_orders = [len(levels[m]["orb"]) for m in (27, 81, 243)]
    tilde_H_orders = [len(levels[m]["tilde_H"]) for m in (27, 81, 243)]
    hat_H_orders = [len(levels[m]["hat_H"]) for m in (27, 81, 243)]
    tilde_G_orders = [orbit_orders[i] * tilde_H_orders[i] for i in range(3)]
    hat_G_orders = [orbit_orders[i] * hat_H_orders[i] for i in range(3)]
    ratios = [hat_G_orders[i] // tilde_G_orders[i] for i in range(3)]
    q8_orders = [len(levels[m]["q8_ker_2T_indices"]) for m in (27, 81, 243)]

    z2o_O_idx = idx2O[MI_O]
    z2t_T_idx = idx2T[MI_T]
    h3_inv = group_invariants_hat_H(
        levels[27]["hat_H"], levels[27]["base"], mul2O, inv2O, mul2T, inv2T, z2o_O_idx, z2t_T_idx
    )
    h5_inv = group_invariants_hat_H(
        levels[243]["hat_H"], levels[243]["base"], mul2O, inv2O, mul2T, inv2T, z2o_O_idx, z2t_T_idx
    )

    # Explicit Q_8 lift words at mod 243:
    # K_p = R^27 L^2 R^3 L^2 R^4, C = R^{-1} L, q1 = K_p^3, q2 = C K_p^3 C^{-1}
    pR5 = levels[243]["pR"]
    pL5 = levels[243]["pL"]
    id5 = np.arange(len(pR5), dtype=np.int32)
    pR5i = inv_perm_np(pR5)
    pC5 = pR5i[pL5]
    pC5i = inv_perm_np(pC5)

    kp5 = pow_perm_np(pR5, 27)[
        pow_perm_np(pL5, 2)[
            pow_perm_np(pR5, 3)[
                pow_perm_np(pL5, 2)[
                    pow_perm_np(pR5, 4)
                ]
            ]
        ]
    ]
    kp_O = su2_mul(
        su2_pow(R_O, 27),
        su2_mul(
            su2_pow(L_O, 2),
            su2_mul(su2_pow(R_O, 3), su2_mul(su2_pow(L_O, 2), su2_pow(R_O, 4))),
        ),
    )
    kp_T = hq_mul(
        hq_pow(R_T, 27),
        hq_mul(
            hq_pow(L_T, 2),
            hq_mul(hq_pow(R_T, 3), hq_mul(hq_pow(L_T, 2), hq_pow(R_T, 4))),
        ),
    )

    q1_p = pow_perm_np(kp5, 3)
    q1_O = su2_pow(kp_O, 3)
    q1_T = hq_pow(kp_T, 3)

    q2_p = pC5[q1_p[pC5i]]
    q2_O = su2_mul(C_O, su2_mul(q1_O, su2_inv(C_O)))
    q2_T = hq_mul(C_T, hq_mul(q1_T, hq_inv(C_T)))

    q8_lift_grp = {(id5.tobytes(), I_O, I_T): (id5, I_O, I_T)}
    q = [(id5, I_O, I_T)]
    while q:
        up, uO, uT = q.pop()
        for gp, gO, gT in ((q1_p, q1_O, q1_T), (q2_p, q2_O, q2_T)):
            vp = gp[up]
            vO = su2_mul(gO, uO)
            vT = hq_mul(gT, uT)
            vk = (vp.tobytes(), vO, vT)
            if vk not in q8_lift_grp:
                q8_lift_grp[vk] = (vp, vO, vT)
                q.append((vp, vO, vT))

    q8_expected_2T = sorted([
        (-2, 0, 0, 0), (0, -2, 0, 0), (0, 0, -2, 0), (0, 0, 0, -2),
        (0, 0, 0, 2), (0, 0, 2, 0), (0, 2, 0, 0), (2, 0, 0, 0),
    ])
    q8_imgs_2T = sorted(vT for (_, _, vT) in q8_lift_grp.values())
    q8_triv_5832 = all(bool(np.array_equal(vp, id5)) for (vp, _, _) in q8_lift_grp.values())
    q8_triv_2O = all(vO == I_O for (_, vO, _) in q8_lift_grp.values())

    c1_out = {
        "order_2O": len(elms2O),
        "order_2T": len(elms2T),
        "diag_2O_x_2T_order": len(diag),
        "ord_R_2O": ord_R_2O,
        "ord_R_2T": ord_R_2T,
        "R12_is_minusI_plus1": r12_decoupled,
        "levels": [3, 4, 5],
        "moduli": [27, 81, 243],
        "orbit_orders": orbit_orders,
        "tilde_G_orders": tilde_G_orders,
        "hat_G_orders": hat_G_orders,
        "hat_over_tilde_ratios": ratios,
        "tilde_H_orders": tilde_H_orders,
        "hat_H_orders": hat_H_orders,
        "q8_kernel_orders": q8_orders,
        "proved_faithful_bases": {
            "N27": levels[27]["base"],
            "N81": levels[81]["base"],
            "N243": levels[243]["base"],
        },
        "hat_H3_invariants": {
            "order": h3_inv["order"],
            "comm_order": h3_inv["comm_order"],
            "ab_order": h3_inv["ab_order"],
            "center_order": h3_inv["center_order"],
            "conj_classes": h3_inv["conj_classes"],
            "z2t_in_comm": h3_inv["z2t_in_comm"],
            "z2o_in_comm": h3_inv["z2o_in_comm"],
            "matches_2T_x_Z2_profile": (
                h3_inv["order"] == 48
                and h3_inv["comm_order"] == 8
                and h3_inv["ab_order"] == 6
                and h3_inv["center_order"] == 4
                and h3_inv["conj_classes"] == 14
                and h3_inv["z2t_in_comm"]
                and (not h3_inv["z2o_in_comm"])
            ),
        },
        "q8_explicit_mod243_lift": {
            "generators": ["K_p^3", "(R^{-1} L) K_p^3 (L^{-1} R)"],
            "order": len(q8_lift_grp),
            "trivial_on_all_5832_markoff_pts": q8_triv_5832,
            "trivial_in_2O": q8_triv_2O,
            "equals_Q8_in_2T": (q8_imgs_2T == q8_expected_2T),
            "images_in_2T": [list(t) for t in q8_imgs_2T],
        },
    }
    return c1_out, levels, h3_inv, h5_inv, kp5, kp_O, kp_T


# =============================================================================
# 5. C2 Verification: GF(1069) + 3,456-Element Z[omega] Characters + K_p / N
# =============================================================================

def nullity_gf_np(mat_int64, p):
    M = mat_int64.copy() % p
    nrows, ncols = M.shape
    rank = 0
    for col in range(ncols):
        # Find pivot row >= rank
        col_slice = M[rank:, col]
        nz = np.nonzero(col_slice)[0]
        if len(nz) == 0:
            continue
        piv = rank + int(nz[0])
        if piv != rank:
            M[[rank, piv]] = M[[piv, rank]]
        inv_v = pow(int(M[rank, col]), -1, p)
        M[rank] = (M[rank] * inv_v) % p
        if rank + 1 < nrows:
            factors = M[rank + 1:, col]
            nz_r = np.nonzero(factors)[0]
            if len(nz_r) > 0:
                rows_to_upd = rank + 1 + nz_r
                M[rows_to_upd] = (
                    M[rows_to_upd] - np.outer(factors[nz_r], M[rank])
                ) % p
        rank += 1
    return ncols - rank


def hom_dim_gf(ind_R, ind_L, W_R, W_L, p):
    D = len(ind_R)
    ncols = 2 * D
    M = np.zeros((4 * D, ncols), dtype=np.int64)
    row_i = 0
    for ind_g, W_g in ((ind_R, W_R), (ind_L, W_L)):
        # Sparse representation of ind_g: each row has at most 2 nonzeros (monomial/block-monomial)
        for i in range(D):
            nz_cols = ind_g[i]
            for c in (0, 1):
                for k, val in nz_cols:
                    M[row_i, k * 2 + c] = (M[row_i, k * 2 + c] + val) % p
                for m in (0, 1):
                    wval = W_g[m][c]
                    if wval:
                        M[row_i, i * 2 + m] = (M[row_i, i * 2 + m] - wval) % p
                row_i += 1
    return nullity_gf_np(M, p)


def run_C2(levels, h3_inv, h5_inv, kp5, kp_O, kp_T, elms2O, idx2O, mul2O, inv2O, elms2T, idx2T, mul2T, inv2T):
    lev3 = levels[27]
    n3 = len(lev3["orb"])
    pR3 = lev3["pR"]
    pL3 = lev3["pL"]
    id3 = np.arange(n3, dtype=np.int32)
    rO_i, lO_i = idx2O[R_O], idx2O[L_O]
    rT_i, lT_i = idx2T[R_T], idx2T[L_T]
    B3 = lev3["base"]

    # Build full hat_G_3 (3,456) keyed by faithful base (p[B3], o_i, t_i)
    gR_3 = (pR3, rO_i, rT_i)
    gL_3 = (pL3, lO_i, lT_i)
    gI_3 = (id3, 0, 0)

    def key3(e):
        return (tuple(int(e[0][b]) for b in B3), e[1], e[2])

    def mul_h3(a, b):
        return (a[0][b[0]], mul2O[a[1]][b[1]], mul2T[a[2]][b[2]])

    def inv_h3(a):
        return (inv_perm_np(a[0]), inv2O[a[1]], inv2T[a[2]])

    hatG3 = {key3(gI_3): 0}
    elmsG3 = [gI_3]
    head = 0
    while head < len(elmsG3):
        u = elmsG3[head]
        head += 1
        for g in (gR_3, gL_3):
            v = mul_h3(g, u)
            vk = key3(v)
            if vk not in hatG3:
                hatG3[vk] = len(elmsG3)
                elmsG3.append(v)
    assert len(elmsG3) == 3456

    # Coset reps t_u for hat_G_3 / hat_H_3
    t_rep = [(lev3["t_p"][u], lev3["t_O"][u], lev3["t_T"][u]) for u in range(n3)]
    t_rep_inv = [inv_h3(x) for x in t_rep]

    # Coset numbering of hat_H_3 / [hat_H_3, hat_H_3] ~= Z_6 generated by gC = R^{-1} L
    gC_3 = mul_h3(inv_h3(gR_3), gL_3)
    k_to_i = h3_inv["k_to_i"]
    mulH3 = h3_inv["mul"]
    commH3 = h3_inv["comm_set"]
    gC_hi = k_to_i[(gC_3[0].tobytes(), gC_3[1], gC_3[2])]
    h_coset_i = {}
    cur = k_to_i[(id3.tobytes(), 0, 0)]
    for k in range(6):
        for c in commH3:
            h_coset_i[mulH3[cur][c]] = k
        cur = mulH3[cur][gC_hi]
    assert len(h_coset_i) == 48

    # Split prime GF(1069)
    p = 1069
    i_p = next(x for x in range(2, p) if pow(x, 2, p) == p - 1)
    w_p = next(x for x in range(2, p) if pow(x, 3, p) == 1)
    s3_p = ((2 * w_p + 1) * pow(i_p, -1, p)) % p
    assert (s3_p * s3_p) % p == 3
    invs3 = pow(s3_p, -1, p)
    S0 = [[invs3, (2 * invs3) % p], [invs3, (p - invs3) % p]]

    def mm2(A, B):
        return [
            [(A[0][0] * B[0][0] + A[0][1] * B[1][0]) % p, (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % p],
            [(A[1][0] * B[0][0] + A[1][1] * B[1][0]) % p, (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % p],
        ]

    def build_weil_gf(r):
        wr = pow(w_p, r, p)
        gam = i_p if r == 2 else (p - i_p)
        Sm = [[(gam * x) % p for x in row] for row in S0]
        Tm = [[1, 0], [0, wr]]
        Cm = mm2(Sm, Tm)
        Rm = mm2(Sm, Cm)
        Lm = mm2(Sm, mm2(Cm, Cm))
        # Build lookup from 2T index -> 2x2 matrix mod p
        tab = {0: [[1, 0], [0, 1]]}
        q = [(0, [[1, 0], [0, 1]])]
        while q:
            ti, mat = q.pop()
            for gti, gmat in ((rT_i, Rm), (lT_i, Lm)):
                nti = mul2T[gti][ti]
                if nti not in tab:
                    nmat = mm2(gmat, mat)
                    tab[nti] = nmat
                    q.append((nti, nmat))
        assert len(tab) == 24
        return Rm, Lm, tab

    RL15, LL15, tabL15 = build_weil_gf(2)
    RL15p, LL15p, tabL15p = build_weil_gf(1)

    # Precompute Schreier transitions for gR_3, gL_3
    schreier_h = []
    for g in (gR_3, gL_3):
        trans = []
        for u in range(n3):
            v = int(g[0][u])
            h = mul_h3(t_rep_inv[v], mul_h3(g, t_rep[u]))
            hi = k_to_i[(h[0].tobytes(), h[1], h[2])]
            trans.append((v, h_coset_i[hi], h[2]))
        schreier_h.append(trans)

    def psi_gf(coset_k, s, j):
        base_v = pow(w_p, j, p)
        if s == 1:
            base_v = (p - base_v) % p
        return pow(base_v, coset_k, p)

    gf_scalar_L15 = [[0, 0, 0], [0, 0, 0]]
    gf_scalar_L15p = [[0, 0, 0], [0, 0, 0]]
    gf_unlock_L15 = [[0, 0, 0], [0, 0, 0]]
    gf_unlock_L15p = [[0, 0, 0], [0, 0, 0]]

    for s in (0, 1):
        for j in (0, 1, 2):
            # 1D induced (dim 72) sparse rows
            sc_rows = []
            un_rows = []
            for gi in (0, 1):
                rows_sc = [[] for _ in range(n3)]
                rows_un = [[] for _ in range(2 * n3)]
                for u, (v, ck, t_i) in enumerate(schreier_h[gi]):
                    pv = psi_gf(ck, s, j)
                    rows_sc[v].append((u, pv))
                    blk = tabL15[t_i]
                    for a in (0, 1):
                        for b in (0, 1):
                            val = (pv * blk[a][b]) % p
                            if val:
                                rows_un[2 * v + a].append((2 * u + b, val))
                sc_rows.append(rows_sc)
                un_rows.append(rows_un)
            gf_scalar_L15[s][j] = hom_dim_gf(sc_rows[0], sc_rows[1], RL15, LL15, p)
            gf_scalar_L15p[s][j] = hom_dim_gf(sc_rows[0], sc_rows[1], RL15p, LL15p, p)
            gf_unlock_L15[s][j] = hom_dim_gf(un_rows[0], un_rows[1], RL15, LL15, p)
            gf_unlock_L15p[s][j] = hom_dim_gf(un_rows[0], un_rows[1], RL15p, LL15p, p)

    # Direct 3,456-element exact Z[omega] character inner products over hat_G_3!
    def w_add(x, y):
        return (x[0] + y[0], x[1] + y[1])

    def w_mul(x, y):
        return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0] - x[1] * y[1])

    def w_conj(x):
        return (x[0] - x[1], -x[1])

    W_pows = [(1, 0), (0, 1), (-1, -1)]
    q8_2t = {
        (2, 0, 0, 0), (-2, 0, 0, 0), (0, 2, 0, 0), (0, -2, 0, 0),
        (0, 0, 2, 0), (0, 0, -2, 0), (0, 0, 0, 2), (0, 0, 0, -2),
    }
    chi1_2t_idx = {}
    cur_t = I_T
    for k in range(3):
        for qx in q8_2t:
            chi1_2t_idx[idx2T[hq_mul(cur_t, qx)]] = W_pows[k]
        cur_t = hq_mul(cur_t, C_T)
    assert len(chi1_2t_idx) == 24
    tr_L15_w = [w_mul((elms2T[ti][0], 0), chi1_2t_idx[ti]) for ti in range(24)]
    tr_L15p_w = [w_mul((elms2T[ti][0], 0), w_conj(chi1_2t_idx[ti])) for ti in range(24)]
    # Cross-check exact Z[omega] traces against GF(1069) matrix traces on all 24 elems of 2T
    for ti in range(24):
        a, b = tr_L15_w[ti]
        assert (a + b * w_p) % p == (tabL15[ti][0][0] + tabL15[ti][1][1]) % p
        a2, b2 = tr_L15p_w[ti]
        assert (a2 + b2 * w_p) % p == (tabL15p[ti][0][0] + tabL15p[ti][1][1]) % p

    # Precompute fixed-point stabilizer coset data for all 3,456 elements of hat_G_3
    fixed_hs = []
    for g in elmsG3:
        perm = g[0]
        hs = []
        for u in range(n3):
            if int(perm[u]) == u:
                h = mul_h3(t_rep_inv[u], mul_h3(g, t_rep[u]))
                hi = k_to_i[(h[0].tobytes(), h[1], h[2])]
                hs.append((h_coset_i[hi], h[2]))
        if hs:
            fixed_hs.append((g[2], hs))

    def psi_w(ck, s, j):
        val = W_pows[(j * ck) % 3]
        if s == 1 and (ck & 1):
            return (-val[0], -val[1])
        return val

    char_sc_L15 = [[0, 0, 0], [0, 0, 0]]
    char_sc_L15p = [[0, 0, 0], [0, 0, 0]]
    char_un_L15 = [[0, 0, 0], [0, 0, 0]]
    char_un_L15p = [[0, 0, 0], [0, 0, 0]]

    for s in (0, 1):
        for j in (0, 1, 2):
            s_sc15 = (0, 0)
            s_sc15p = (0, 0)
            s_un15 = (0, 0)
            s_un15p = (0, 0)
            for gt, hs in fixed_hs:
                c_sc = (0, 0)
                c_un = (0, 0)
                for ck, ht in hs:
                    pv = psi_w(ck, s, j)
                    c_sc = w_add(c_sc, pv)
                    c_un = w_add(c_un, w_mul(pv, tr_L15_w[ht]))
                s_sc15 = w_add(s_sc15, w_mul(w_conj(tr_L15_w[gt]), c_sc))
                s_sc15p = w_add(s_sc15p, w_mul(w_conj(tr_L15p_w[gt]), c_sc))
                s_un15 = w_add(s_un15, w_mul(w_conj(tr_L15_w[gt]), c_un))
                s_un15p = w_add(s_un15p, w_mul(w_conj(tr_L15p_w[gt]), c_un))
            for arr, tot in (
                (char_sc_L15, s_sc15),
                (char_sc_L15p, s_sc15p),
                (char_un_L15, s_un15),
                (char_un_L15p, s_un15p),
            ):
                assert tot[1] == 0 and (tot[0] % 3456 == 0)
                arr[s][j] = tot[0] // 3456

    # K_p and normal closure N = <<K_p^4>> at mod 243
    lev5 = levels[243]
    pR5 = lev5["pR"]
    pL5 = lev5["pL"]
    pR5i = inv_perm_np(pR5)
    pL5i = inv_perm_np(pL5)
    id5 = np.arange(len(pR5), dtype=np.int32)
    orb5_arr = np.array(lev5["orb"], dtype=np.int32)

    kp5_ord = 1
    cur_p = kp5
    while not np.array_equal(cur_p, id5):
        cur_p = kp5[cur_p]
        kp5_ord += 1
    kp_O_ord = su2_ord(kp_O)
    kp_T_ord = hq_ord(kp_T)
    kp_hat_ord = (kp5_ord * kp_T_ord) // int(np.gcd(kp5_ord, kp_T_ord))

    kp4_5 = pow_perm_np(kp5, 4)
    kp4_O = su2_pow(kp_O, 4)
    kp4_T = hq_pow(kp_T, 4)

    # Normal closure N = <<K_p^4>> inside hat_G_5
    # Because kp4_O == I_O and kp4_T == I_T, every conjugate in hat_G_5 has (I_O, I_T)!
    conjs = {kp4_5.tobytes(): kp4_5}
    q = [kp4_5]
    while q:
        u = q.pop()
        for g, gi in ((pR5, pR5i), (pL5, pL5i)):
            c = g[u[gi]]
            kb = c.tobytes()
            if kb not in conjs:
                conjs[kb] = c
                q.append(c)
    min_gens = []
    N_grp = {id5.tobytes(): id5}
    for c in conjs.values():
        if c.tobytes() not in N_grp:
            min_gens.append(c)
            q = list(N_grp.values())
            while q:
                u = q.pop()
                for g in min_gens:
                    v = g[u]
                    kb = v.tobytes()
                    if kb not in N_grp:
                        N_grp[kb] = v
                        q.append(v)

    N_list = list(N_grp.values())
    n_triv_mod81 = all(bool(np.all((orb5_arr[pp] - orb5_arr) % 81 == 0)) for pp in N_list)
    n_exp3 = all(bool(np.array_equal(pp[pp[pp]], id5)) for pp in N_list)
    n_abelian = all(bool(np.array_equal(a[b], b[a])) for a in N_list for b in N_list)
    n_cap_h5 = sum(1 for pp in N_list if int(pp[0]) == 0)

    # Verify K_p^4 in hat_H_5 \ [hat_H_5, hat_H_5] so m=1,2 characters are nontrivial on K_p^4!
    kp4_h5_key = (kp4_5.tobytes(), 0, 0)
    kp4_in_hat_H5 = kp4_h5_key in h5_inv["k_to_i"]
    kp4_not_in_h5_comm = kp4_in_hat_H5 and (h5_inv["k_to_i"][kp4_h5_key] not in h5_inv["comm_set"])

    c2_out = {
        "split_prime_gf": p,
        "gf1069_scalar_nogo_L15": gf_scalar_L15,
        "gf1069_scalar_nogo_L15p": gf_scalar_L15p,
        "gf1069_unlock_L15": gf_unlock_L15,
        "gf1069_unlock_L15p": gf_unlock_L15p,
        "char3456_scalar_nogo_L15": char_sc_L15,
        "char3456_scalar_nogo_L15p": char_sc_L15p,
        "char3456_unlock_L15": char_un_L15,
        "char3456_unlock_L15p": char_un_L15p,
        "gf1069_equals_char3456": (
            gf_scalar_L15 == char_sc_L15
            and gf_scalar_L15p == char_sc_L15p
            and gf_unlock_L15 == char_un_L15
            and gf_unlock_L15p == char_un_L15p
        ),
        "kp_analysis": {
            "word": "R^27 L^2 R^3 L^2 R^4",
            "kp_in_2O_is_plusI": (kp_O == I_O),
            "kp_ord_2O": kp_O_ord,
            "kp_2T_hurwitz": list(kp_T),
            "kp_ord_tilde_G5": kp5_ord,
            "kp_ord_2T": kp_T_ord,
            "kp_ord_hat_G5": kp_hat_ord,
            "kp_orders_triple": [kp5_ord, kp_T_ord, kp_hat_ord],
            "kp_fixes_base_mod243": (int(kp5[0]) == 0),
            "kp4_equals_kp_mod243": bool(np.array_equal(kp4_5, kp5)),
            "kp4_trivial_in_2O": (kp4_O == I_O),
            "kp4_trivial_in_2T": (kp4_T == I_T),
            "kp4_trivial_mod81": bool(np.all((orb5_arr[kp4_5] - orb5_arr) % 81 == 0)),
            "normal_closure_N_order": len(N_list),
            "N_conjugacy_class_size_kp4": len(conjs),
            "N_all_trivial_mod81": n_triv_mod81,
            "N_all_trivial_in_2O_x_2T": (kp4_O == I_O and kp4_T == I_T),
            "N_is_abelian_exp3": (n_abelian and n_exp3),
            "N_cap_H5_order": n_cap_h5,
            "hat_H5_order": h5_inv["order"],
            "hat_H5_comm_order": h5_inv["comm_order"],
            "hat_H5_ab_order": h5_inv["ab_order"],
            "kp4_in_hat_H5": kp4_in_hat_H5,
            "kp4_not_in_hat_H5_comm": kp4_not_in_h5_comm,
            "curvature_isolation_m1_m2_proved": (
                len(N_list) == 27
                and n_triv_mod81
                and kp4_O == I_O
                and kp4_T == I_T
                and kp4_not_in_h5_comm
            ),
        },
    }
    return c2_out, N_list


# =============================================================================
# 6. C3 Verification: 14-Manifold Census & Tower Surjection for s447, s560
# =============================================================================

def eval_word_tab(word, vals, mul, inv):
    cur = 0
    for ch in word:
        if ch.islower():
            g = vals[ord(ch) - ord("a")]
        else:
            g = inv[vals[ord(ch.lower()) - ord("a")]]
        cur = mul[cur][g]
    return cur


def is_surj_tab(vals, mul):
    n = len(mul)
    seen = [False] * n
    seen[0] = True
    q = [0]
    cnt = 1
    while q:
        u = q.pop()
        for g in vals:
            v = mul[g][u]
            if not seen[v]:
                seen[v] = True
                q.append(v)
                cnt += 1
    return cnt == n


def count_surj_manifold(m, mul, inv):
    n = len(mul)
    ng = len(m["gens"])
    rels = m["rels"]
    if ng == 2:
        surjs = []
        for a in range(n):
            for b in range(n):
                ok = True
                for r in rels:
                    if eval_word_tab(r, (a, b), mul, inv) != 0:
                        ok = False
                        break
                if ok and is_surj_tab((a, b), mul):
                    surjs.append((a, b))
        rem = set(surjs)
        classes = []
        while rem:
            x = min(rem)
            cl = {(mul[mul[g][x[0]]][inv[g]], mul[mul[g][x[1]]][inv[g]]) for g in range(n)}
            classes.append(min(cl))
            rem -= cl
        return len(surjs), len(classes), classes
    else:
        rem = set(range(n))
        cclasses = []
        while rem:
            x = min(rem)
            cl = {mul[mul[g][x]][inv[g]] for g in range(n)}
            cclasses.append((x, len(cl)))
            rem -= cl
        total = 0
        for a, w in cclasses:
            for b in range(n):
                for c in range(n):
                    ok = True
                    for r in rels:
                        if eval_word_tab(r, (a, b, c), mul, inv) != 0:
                            ok = False
                            break
                    if ok and is_surj_tab((a, b, c), mul):
                        total += w
        return total, total // (n // 2), []


def build_tG_by_base(pR, pL, B, rO_i, lO_i, mul2O):
    n = len(pR)
    id_p = np.arange(n, dtype=np.int32)
    start_key = (tuple(int(b) for b in B), 0)
    elms_p = [id_p]
    elms_O = [0]
    elms_B = [start_key[0]]
    gidx = {start_key: 0}
    parent = [None]
    head = 0
    gens_p = (pR, pL)
    gens_O = (rO_i, lO_i)
    while head < len(elms_p):
        up = elms_p[head]
        uO = elms_O[head]
        head += 1
        for gi in (0, 1):
            vp = gens_p[gi][up]
            vO = mul2O[gens_O[gi]][uO]
            vB = tuple(int(vp[b]) for b in B)
            vk = (vB, vO)
            if vk not in gidx:
                gidx[vk] = len(elms_p)
                elms_p.append(vp)
                elms_O.append(vO)
                elms_B.append(vB)
                parent.append((head - 1, gi))
    words = [()] * len(elms_p)
    for i in range(1, len(elms_p)):
        pi, gi = parent[i]
        words[i] = (gi,) + words[pi]
    # Plain Python lists for ultra-fast scalar indexing
    elms_p_list = [p.tolist() for p in elms_p]
    return elms_p, elms_p_list, elms_O, elms_B, gidx, words


def run_C3(by_name, levels, N_list, idx2O, mul2O, inv2O, idx2T, mul2T, inv2T):
    census_14 = {}
    classes_cache = {}
    for name in TARGET_14:
        m = by_name[name]
        c2t, cl2t, reps2t = count_surj_manifold(m, mul2T, inv2T)
        c2o, cl2o, reps2o = count_surj_manifold(m, mul2O, inv2O)
        census_14[name] = {
            "num_gens": len(m["gens"]),
            "h1_torsion": list(m["h1_torsion"]),
            "is_amphicheiral": bool(m["is_amphicheiral"]),
            "count_2T": c2t,
            "classes_2T": cl2t,
            "count_2O": c2o,
            "classes_2O": cl2o,
        }
        classes_cache[name] = (reps2t, reps2o)

    excluded = [name for name in TARGET_14 if census_14[name]["count_2O"] == 0]
    survivors = [name for name in TARGET_14 if census_14[name]["count_2O"] > 0]

    # Build tilde_G_3 (432) and tilde_G_4 (3,888) via proved faithful bases
    rO_i, lO_i = idx2O[R_O], idx2O[L_O]
    rT_i, lT_i = idx2T[R_T], idx2T[L_T]
    lev3, lev4, lev5 = levels[27], levels[81], levels[243]
    B3, B4, B5 = lev3["base"], lev4["base"], lev5["base"]
    assert len(B3) == 2 and len(B4) == 2 and len(B5) == 2

    tG3_p, tG3_pl, tG3_O, tG3_B, idx_tG3, words3 = build_tG_by_base(
        lev3["pR"], lev3["pL"], B3, rO_i, lO_i, mul2O
    )
    tG4_p, tG4_pl, tG4_O, tG4_B, idx_tG4, words4 = build_tG_by_base(
        lev4["pR"], lev4["pL"], B4, rO_i, lO_i, mul2O
    )
    assert len(tG3_p) == 432 and len(tG4_p) == 3888

    # Exact multiplication tables for tilde_G_3
    mul3 = [
        [
            idx_tG3[((tG3_pl[i][tG3_B[j][0]], tG3_pl[i][tG3_B[j][1]]), mul2O[tG3_O[i]][tG3_O[j]])]
            for j in range(432)
        ]
        for i in range(432)
    ]
    inv3 = [
        idx_tG3[(tuple(int(inv_perm_np(tG3_p[i])[b]) for b in B3), inv2O[tG3_O[i]])]
        for i in range(432)
    ]

    pre_2O_to_3 = [[] for _ in range(48)]
    for i, o_i in enumerate(tG3_O):
        pre_2O_to_3[o_i].append(i)
    assert all(len(x) == 9 for x in pre_2O_to_3)

    g3_R = idx_tG3[(tuple(int(lev3["pR"][b]) for b in B3), rO_i)]
    g3_L = idx_tG3[(tuple(int(lev3["pL"][b]) for b in B3), lO_i)]
    pre_3_to_4 = [[] for _ in range(432)]
    proj_4_to_3 = [0] * 3888
    for i, w in enumerate(words4):
        cur = 0
        for gi in reversed(w):
            cur = mul3[g3_R if gi == 0 else g3_L][cur]
        pre_3_to_4[cur].append(i)
        proj_4_to_3[i] = cur
    assert all(len(x) == 9 for x in pre_3_to_4)
    K4_elms = pre_3_to_4[0]
    K4_idx = {x: i for i, x in enumerate(K4_elms)}
    assert len(K4_elms) == 9

    # Exact hat_G_3 (3,456) and conjugate fibered product membership sets
    hatG3_set = {(0, 0)}
    q = [(0, 0)]
    while q:
        u3, ut = q.pop()
        for g3, gt in ((g3_R, rT_i), (g3_L, lT_i)):
            v = (mul3[g3][u3], mul2T[gt][ut])
            if v not in hatG3_set:
                hatG3_set.add(v)
                q.append(v)
    R_Tc = hq_mul(hq_inv(S_T), hq_inv(C_T))
    L_Tc = hq_mul(hq_inv(S_T), hq_mul(hq_inv(C_T), hq_inv(C_T)))
    rTc_i, lTc_i = idx2T[R_Tc], idx2T[L_Tc]
    hatG3_conj_set = {(0, 0)}
    q = [(0, 0)]
    while q:
        u3, ut = q.pop()
        for g3, gt in ((g3_R, rTc_i), (g3_L, lTc_i)):
            v = (mul3[g3][u3], mul2T[gt][ut])
            if v not in hatG3_conj_set:
                hatG3_conj_set.add(v)
                q.append(v)
    assert len(hatG3_set) == 3456 and len(hatG3_conj_set) == 3456 and hatG3_set != hatG3_conj_set

    # Fast L4 operations
    b4_0, b4_1 = B4[0], B4[1]
    inv4_arr = [
        idx_tG4[(tuple(int(inv_perm_np(tG4_p[i])[b]) for b in B4), inv2O[tG4_O[i]])]
        for i in range(3888)
    ]

    def mul4(i, j):
        pi = tG4_pl[i]
        bj = tG4_B[j]
        return idx_tG4[((pi[bj[0]], pi[bj[1]]), mul2O[tG4_O[i]][tG4_O[j]])]

    def eval_word_4(word, a4, b4):
        cur = 0
        vals = (a4, b4)
        invs = (inv4_arr[a4], inv4_arr[b4])
        for ch in word:
            g = vals[ord(ch) - ord("a")] if ch.islower() else invs[ord(ch.lower()) - ord("a")]
            cur = mul4(cur, g)
        return cur == 0

    K4_mul = [
        [K4_idx[mul4(K4_elms[i], K4_elms[j])] for j in range(9)]
        for i in range(9)
    ]

    def is_surj_4_from_L3_surj(a4, b4):
        # Exact K_4 Schreier-coset collision proof:
        # Since (a4, b4) surjects onto tilde_G_3 (432), whenever two words in <a4, b4>
        # project to the same u3 in tilde_G_3, their ratio lies in <a4, b4> cap K_4.
        # Reaching |<a4, b4> cap K_4| == 9 rigorously proves |<a4, b4>| == 432 * 9 == 3888!
        first_lift = [-1] * 432
        first_lift[0] = 0
        q = [0]
        ksub = [False] * 9
        ksub[0] = True
        kcnt = 1
        kgens = []
        pa, pb = tG4_pl[a4], tG4_pl[b4]
        oa, ob = tG4_O[a4], tG4_O[b4]
        while q:
            u = q.pop()
            bu0, bu1 = tG4_B[u]
            ou = tG4_O[u]
            for gp, go in ((pa, oa), (pb, ob)):
                v = idx_tG4[((gp[bu0], gp[bu1]), mul2O[go][ou])]
                v3 = proj_4_to_3[v]
                fl = first_lift[v3]
                if fl == -1:
                    first_lift[v3] = v
                    q.append(v)
                elif v != fl:
                    k_elm = mul4(v, inv4_arr[fl])
                    ki = K4_idx[k_elm]
                    if not ksub[ki]:
                        kgens.append(ki)
                        kq = [x for x in range(9) if ksub[x]]
                        while kq:
                            x = kq.pop()
                            for sg in kgens:
                                y = K4_mul[sg][x]
                                if not ksub[y]:
                                    ksub[y] = True
                                    kcnt += 1
                                    kq.append(y)
                        if kcnt == 9:
                            return True
        return kcnt == 9

    # Level-5 lifting machinery using N_list (27) and proved faithful base B5
    pR5, pL5 = lev5["pR"], lev5["pL"]
    id5 = np.arange(len(pR5), dtype=np.int32)
    N_B_map = {tuple(int(pp[b]) for b in B5): ni for ni, pp in enumerate(N_list)}
    assert len(N_B_map) == 27
    S_B = sorted({int(pp[b]) for pp in N_list for b in B5})
    S_B_arr = np.array(S_B, dtype=np.int32)
    sb_pos = {x: idx_s for idx_s, x in enumerate(S_B)}
    B5_pos = [sb_pos[b] for b in B5]
    N_pos = [[sb_pos[int(pp[b])] for b in B5] for pp in N_list]
    N_on_B = [tuple(int(pp[b]) for b in B5) for pp in N_list]
    N_mul = [
        [N_B_map[tuple(int(N_list[i][x]) for x in N_on_B[j])] for j in range(27)]
        for i in range(27)
    ]

    def lift_word_to_5(w):
        pp = id5.copy()
        for gi in reversed(w):
            pp = (pR5 if gi == 0 else pL5)[pp]
        return pp

    def eval_word_5_base(word, pA_l, pB_l, pAi_l, pBi_l):
        b0, b1 = B5[0], B5[1]
        for ch in reversed(word):
            g = pA_l if ch == "a" else (pB_l if ch == "b" else (pAi_l if ch == "A" else pBi_l))
            b0 = g[b0]
            b1 = g[b1]
        return (b0 == B5[0]) and (b1 == B5[1])

    def verify_L5_schreier(a4, b4, pA5, pB5):
        pa, pb = tG4_pl[a4], tG4_pl[b4]
        oa, ob = tG4_O[a4], tG4_O[b4]
        order4 = [0]
        seen = {0: 0}
        parent = [None]
        head = 0
        while head < len(order4):
            u = order4[head]
            head += 1
            bu0, bu1 = tG4_B[u]
            ou = tG4_O[u]
            for gi, (gp, go) in enumerate(((pa, oa), (pb, ob))):
                v = idx_tG4[((gp[bu0], gp[bu1]), mul2O[go][ou])]
                if v not in seen:
                    seen[v] = len(order4)
                    order4.append(v)
                    parent.append((head - 1, gi))
        assert len(order4) == 3888
        t_SB = [None] * 3888
        t_SB[0] = S_B_arr.copy()
        gens5 = (pA5, pB5)
        for i in range(1, 3888):
            pi, gi = parent[i]
            t_SB[i] = gens5[gi][t_SB[pi]]

        sub = [False] * 27
        sub[0] = True
        sub_cnt = 1
        sub_gens = []
        for i in range(3888):
            u = order4[i]
            bu0, bu1 = tG4_B[u]
            ou = tG4_O[u]
            for gi, (gp, go) in enumerate(((pa, oa), (pb, ob))):
                v = idx_tG4[((gp[bu0], gp[bu1]), mul2O[go][ou])]
                vi = seen[v]
                lhs0 = int(gens5[gi][t_SB[i][B5_pos[0]]])
                lhs1 = int(gens5[gi][t_SB[i][B5_pos[1]]])
                tv = t_SB[vi]
                found = -1
                for ni in range(27):
                    np0, np1 = N_pos[ni]
                    if int(tv[np0]) == lhs0 and int(tv[np1]) == lhs1:
                        found = ni
                        break
                assert found >= 0
                if not sub[found]:
                    sub_gens.append(found)
                    q = [x for x in range(27) if sub[x]]
                    while q:
                        x = q.pop()
                        for sg in sub_gens:
                            y = N_mul[sg][x]
                            if not sub[y]:
                                sub[y] = True
                                sub_cnt += 1
                                q.append(y)
                    if sub_cnt == 27:
                        return 27
        return sub_cnt

    tower_lifting = {}
    sample_nonsurj_L3 = None

    for name in ("s447", "s560"):
        rel = by_name[name]["rels"][0]
        cls2T, cls2O = classes_cache[name]
        l3_valid_per_cl = []
        l3_surj_per_cl = []
        all_l3_surjs_by_cl = []
        for a0, b0 in cls2O:
            vc = 0
            sc = 0
            surjs = []
            for a3 in pre_2O_to_3[a0]:
                for b3 in pre_2O_to_3[b0]:
                    if eval_word_tab(rel, (a3, b3), mul3, inv3) == 0:
                        vc += 1
                        if is_surj_tab((a3, b3), mul3):
                            sc += 1
                            surjs.append((a3, b3))
                        elif sample_nonsurj_L3 is None and name == "s447":
                            sample_nonsurj_L3 = (a3, b3)
            l3_valid_per_cl.append(vc)
            l3_surj_per_cl.append(sc)
            all_l3_surjs_by_cl.append(surjs)

        # Joint hat_G_3 (3,456) on all 4 2T classes with first L3 surjection
        a3_rep, b3_rep = all_l3_surjs_by_cl[0][0]
        joint_orders = []
        exact_hat = 0
        conj_hat = 0
        for aT, bT in cls2T:
            seen = {(0, 0)}
            q = [(0, 0)]
            while q:
                u3, ut = q.pop()
                for g3, gt in ((a3_rep, aT), (b3_rep, bT)):
                    v = (mul3[g3][u3], mul2T[gt][ut])
                    if v not in seen:
                        seen.add(v)
                        q.append(v)
            joint_orders.append(len(seen))
            if seen == hatG3_set:
                exact_hat += 1
            if seen == hatG3_conj_set:
                conj_hat += 1

        # L4 lifting across ALL 18 * classes_2O L3 surjections!
        l4_valid_all = []
        l4_surj_all = []
        l4_valid_per_cl = []
        l4_surj_per_cl = []
        first_l4 = None
        for ci, surjs in enumerate(all_l3_surjs_by_cl):
            for idx_s, (a3, b3) in enumerate(surjs):
                vc = 0
                sc = 0
                for a4 in pre_3_to_4[a3]:
                    for b4 in pre_3_to_4[b3]:
                        if eval_word_4(rel, a4, b4):
                            vc += 1
                            if is_surj_4_from_L3_surj(a4, b4):
                                sc += 1
                                if first_l4 is None:
                                    first_l4 = (a4, b4)
                l4_valid_all.append(vc)
                l4_surj_all.append(sc)
                if idx_s == 0:
                    l4_valid_per_cl.append(vc)
                    l4_surj_per_cl.append(sc)

        # L5 lifting: all 729 affine lifts + Schreier witness |H cap K_5| = 27
        a4, b4 = first_l4
        pA0 = lift_word_to_5(words4[a4])
        pB0 = lift_word_to_5(words4[b4])
        l5_valid = 0
        witness_k5 = 0
        witness_full_rel_ok = False
        for na in N_list:
            pA = na[pA0]
            pAi = inv_perm_np(pA)
            pA_l = pA.tolist()
            pAi_l = pAi.tolist()
            for nb in N_list:
                pB = nb[pB0]
                pBi = inv_perm_np(pB)
                pB_l = pB.tolist()
                pBi_l = pBi.tolist()
                if eval_word_5_base(rel, pA_l, pB_l, pAi_l, pBi_l):
                    l5_valid += 1
                    if witness_k5 < 27:
                        # Full 5,832-point relator verification on witness
                        cur = id5.copy()
                        for ch in rel:
                            g = pA if ch == "a" else (pB if ch == "b" else (pAi if ch == "A" else pBi))
                            cur = cur[g]
                        if bool(np.array_equal(cur, id5)):
                            k5_sz = verify_L5_schreier(a4, b4, pA, pB)
                            if k5_sz == 27:
                                witness_k5 = k5_sz
                                witness_full_rel_ok = True

        tower_lifting[name] = {
            "count_2O": census_14[name]["count_2O"],
            "classes_2O": census_14[name]["classes_2O"],
            "count_2T": census_14[name]["count_2T"],
            "classes_2T": census_14[name]["classes_2T"],
            "L3_valid_per_2O_class": l3_valid_per_cl,
            "L3_surj_per_2O_class": l3_surj_per_cl,
            "L3_total_surj": census_14[name]["count_2O"] * l3_surj_per_cl[0],
            "hat_G3_orders_across_4_2T_classes": joint_orders,
            "hat_G3_exact_count": exact_hat,
            "hat_G3_conj_count": conj_hat,
            "L4_total_L3_surj_checked": len(l4_valid_all),
            "L4_valid_unique": sorted(set(l4_valid_all)),
            "L4_surj_unique": sorted(set(l4_surj_all)),
            "L4_valid_per_2O_class_rep": l4_valid_per_cl,
            "L4_surj_per_2O_class_rep": l4_surj_per_cl,
            "L5_affine_lifts_total": 729,
            "L5_valid_count": l5_valid,
            "L5_schreier_H_cap_K5": witness_k5,
            "L5_schreier_image_order": 3888 * witness_k5,
            "L5_witness_full_5832_relator_ok": witness_full_rel_ok,
            "hat_G4_order_by_Q8_containment": 3888 * 8,
            "hat_G5_order_by_Q8_containment": 3888 * witness_k5 * 8,
        }

    c3_out = {
        "census_14": census_14,
        "excluded_2O_zero_count": len(excluded),
        "excluded_2O_zero_manifolds": excluded,
        "surviving_2O_manifolds": survivors,
        "tower_lifting": tower_lifting,
    }
    return c3_out, mul3, sample_nonsurj_L3


# =============================================================================
# 7. C4 Verification: 55-Digit 1D jtheta + mp.expm + Haar U(3) Householder QR
# =============================================================================

def theta_1d_jtheta(c, alpha_num, alpha_den, tau):
    # Exact 1D completing-the-square evaluation via mp.jtheta with exact branch & precision guard.
    k_shift = (2 * alpha_num + alpha_den) // (2 * alpha_den)
    r_num = alpha_num - k_shift * alpha_den
    im_t = int(mp.ceil(mp.im(tau)))
    need_dps = mp.mp.dps + 3 * c * im_t + 30
    with mp.workdps(need_dps):
        two_pi_i = mp.mpf(2) * mp.pi * mp.j
        Q = mp.exp(two_pi_i * mp.mpf(c) * tau)
        if abs(4 * r_num) <= alpha_den:
            alpha = mp.mpf(r_num) / mp.mpf(alpha_den)
            pref = mp.exp(two_pi_i * mp.mpf(c) * alpha * alpha * tau)
            z = mp.mpf(2) * mp.pi * mp.mpf(c) * alpha * tau
            val = pref * mp.jtheta(3, z, Q)
        else:
            b_num = (2 * r_num - alpha_den) if r_num > 0 else (2 * r_num + alpha_den)
            b_den = 2 * alpha_den
            beta = mp.mpf(b_num) / mp.mpf(b_den)
            q_quarter_exact = mp.exp(two_pi_i * mp.mpf(c) * tau / mp.mpf(4))
            q_quarter_princ = mp.power(Q, mp.mpf(1) / mp.mpf(4))
            pref = mp.exp(two_pi_i * mp.mpf(c) * beta * beta * tau) * (q_quarter_exact / q_quarter_princ)
            z = mp.mpf(2) * mp.pi * mp.mpf(c) * beta * tau
            val = pref * mp.jtheta(2, z, Q)
    return +val


def theta_L15(a, tau):
    # Q(x, y) = x^2 + x*y + 4*y^2 = (x + y/2)^2 + (15/4)*y^2
    return (
        theta_1d_jtheta(1, 0, 1, tau) * theta_1d_jtheta(15, a, 15, tau)
        + theta_1d_jtheta(1, 1, 2, tau) * theta_1d_jtheta(15, 2 * a + 15, 30, tau)
    )


def theta_L15p(a, tau):
    # Q'(x, y) = 2*x^2 + x*y + 2*y^2 = 2*(x + y/4)^2 + (15/8)*y^2
    tot = mp.mpc(0)
    for r in range(4):
        tot += theta_1d_jtheta(2, r, 4, tau) * theta_1d_jtheta(30, 15 * r - 4 * a, 60, tau)
    return tot


def gram_H_weil(tau, prime_lattice=False):
    th = [None] * 15
    fn = theta_L15p if prime_lattice else theta_L15
    for a in range(8):
        v = fn(a, tau)
        th[a] = v
        if a > 0:
            th[15 - a] = v
    M = mp.matrix(3, 5)
    for a3 in range(3):
        for a5 in range(5):
            M[a3, a5] = th[(10 * a3 + 6 * a5) % 15]
    return M * M.H


def jarlskog_J(Hu, Hd):
    Hu_h = (Hu + Hu.H) / mp.mpf(2)
    Hd_h = (Hd + Hd.H) / mp.mpf(2)
    C = Hu_h * Hd_h - Hd_h * Hu_h
    detC = mp.det(C)
    eu = sorted(mp.re(x) for x in mp.eighe(Hu_h, eigvals_only=True))
    ed = sorted(mp.re(x) for x in mp.eighe(Hd_h, eigvals_only=True))
    du = (eu[2] - eu[1]) * (eu[2] - eu[0]) * (eu[1] - eu[0])
    dd = (ed[2] - ed[1]) * (ed[2] - ed[0]) * (ed[1] - ed[0])
    return -mp.im(detC) / (mp.mpf(2) * du * dd)


def sha_uniform_mp(tag):
    digest = hashlib.sha256(tag.encode("ascii")).digest()
    n_int = int.from_bytes(digest, "big")
    return (mp.mpf(n_int) + mp.mpf(1)) / (mp.mpf(1 << 256) + mp.mpf(2))


def haar_u3_householder(trial_idx):
    Z = mp.matrix(3, 3)
    for r in range(3):
        for c in range(3):
            u1 = sha_uniform_mp("v2_referee_haar_t" + str(trial_idx) + "_r" + str(r) + "_c" + str(c) + "_u1")
            u2 = sha_uniform_mp("v2_referee_haar_t" + str(trial_idx) + "_r" + str(r) + "_c" + str(c) + "_u2")
            rad = mp.sqrt(mp.mpf(-2) * mp.log(u1))
            ang = mp.mpf(2) * mp.pi * u2
            Z[r, c] = rad * mp.exp(mp.j * ang)
    R = Z.copy()
    Q = mp.eye(3)
    for k in range(3):
        m = 3 - k
        x = mp.matrix(m, 1)
        for i in range(m):
            x[i, 0] = R[k + i, k]
        norm_x = mp.sqrt(sum(abs(x[i, 0]) ** 2 for i in range(m)))
        phase = mp.mpc(1) if abs(x[0, 0]) == 0 else x[0, 0] / abs(x[0, 0])
        v = x.copy()
        v[0, 0] += phase * norm_x
        v_norm2 = sum(abs(v[i, 0]) ** 2 for i in range(m))
        H_sub = mp.eye(m) - (mp.mpf(2) / v_norm2) * (v * v.H)
        H_full = mp.eye(3)
        for i in range(m):
            for j in range(m):
                H_full[k + i, k + j] = H_sub[i, j]
        R = H_full * R
        Q = Q * H_full
    D_ph = mp.eye(3)
    for k in range(3):
        D_ph[k, k] = R[k, k] / abs(R[k, k])
    Q = Q * D_ph
    u_err = max(abs((Q.H * Q - mp.eye(3))[i, j]) for i in range(3) for j in range(3))
    return Q, u_err


def run_C4(by_name):
    mp.mp.dps = 55
    s3 = mp.sqrt(mp.mpf(3))
    T3 = mp.matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
    T3i = mp.matrix([[0, 1, 0], [0, 0, 1], [1, 0, 0]])
    D_ch = (mp.j / s3) * (T3 - T3i)
    I3 = mp.eye(3)

    kap_bos = mp.mpf(1) / mp.mpf(3)
    kap_spin = mp.mpf(-3) / mp.mpf(19)
    K_bos = I3 + kap_bos * D_ch
    U_bos = mp.expm(mp.j * kap_bos * D_ch)
    K_spin = I3 + kap_spin * D_ch
    U_spin = mp.expm(mp.j * kap_spin * D_ch)

    # Verify U_bos and U_spin unitarity
    u_bos_err = max(abs((U_bos.H * U_bos - I3)[i, j]) for i in range(3) for j in range(3))
    u_spin_err = max(abs((U_spin.H * U_spin - I3)[i, j]) for i in range(3) for j in range(3))
    assert u_bos_err < mp.power(10, -52) and u_spin_err < mp.power(10, -52)

    H_cache = {}
    Hm_cache = {}
    taus = {}
    all_in_fd = True

    for name in H1Z_7:
        cx_s, cy_s = by_name[name]["cusp_shape_hp"]
        tau = mp.mpc(mp.mpf(cx_s.replace(" ", "")), mp.mpf(cy_s.replace(" ", "")))
        in_fd = (
            abs(mp.re(tau)) <= mp.mpf(1) / mp.mpf(2) + mp.power(10, -50)
            and abs(tau) >= mp.mpf(1) - mp.power(10, -50)
            and mp.im(tau) > mp.mpf(0)
        )
        if not in_fd:
            all_in_fd = False
        taus[name] = (tau, in_fd)
        tau_m = -mp.conj(tau)
        H_cache[name] = (gram_H_weil(tau, False), gram_H_weil(tau, True))
        Hm_cache[name] = (gram_H_weil(tau_m, False), gram_H_weil(tau_m, True))

    manifolds_out = {}
    max_mirror_err = mp.mpf(0)
    m004_max_abs = mp.mpf(0)
    chiral_all_nonzero = True

    for name in H1Z_7:
        tau, in_fd = taus[name]
        H15, H15p = H_cache[name]
        H15m, H15pm = Hm_cache[name]
        entry = {
            "tau_FD_re": mp.nstr(mp.re(tau), 25),
            "tau_FD_im": mp.nstr(mp.im(tau), 25),
            "in_fundamental_domain": in_fd,
        }
        for label, K_mat, U_mat in (("bos", K_bos, U_bos), ("spin", K_spin, U_spin)):
            JK = jarlskog_J(K_mat * H15 * K_mat, H15p)
            JU = jarlskog_J(U_mat * H15 * U_mat.H, H15p)
            JKm = jarlskog_J(K_mat * H15m * K_mat, H15pm)
            JUm = jarlskog_J(U_mat * H15m * U_mat.H, H15pm)
            merr_K = abs(JK + JKm)
            merr_U = abs(JU + JUm)
            if merr_K > max_mirror_err:
                max_mirror_err = merr_K
            if merr_U > max_mirror_err:
                max_mirror_err = merr_U
            if name == "m004":
                m004_max_abs = max(m004_max_abs, abs(JK), abs(JU))
            else:
                if abs(JK) <= mp.power(10, -10) or abs(JU) <= mp.power(10, -10):
                    chiral_all_nonzero = False
            entry[label] = {
                "J_K_8sig": mp.nstr(JK, 8),
                "J_U_8sig": mp.nstr(JU, 8),
                "J_K_15sig": mp.nstr(JK, 15),
                "J_U_15sig": mp.nstr(JU, 15),
                "mirror_err_K": mp.nstr(merr_K, 6),
                "mirror_err_U": mp.nstr(merr_U, 6),
            }
        manifolds_out[name] = entry

    # 12-trial Householder-QR Haar U(3) basis-scrambling invariance on s447
    H15_s447, H15p_s447 = H_cache["s447"]
    max_haar_shift = mp.mpf(0)
    max_unitarity_err = mp.mpf(0)
    haar_W0 = None
    for label, K_mat, U_mat in (("bos", K_bos, U_bos), ("spin", K_spin, U_spin)):
        Hu_K = K_mat * H15_s447 * K_mat
        Hu_U = U_mat * H15_s447 * U_mat.H
        ref_K = jarlskog_J(Hu_K, H15p_s447)
        ref_U = jarlskog_J(Hu_U, H15p_s447)
        for tr in range(12):
            W, uerr = haar_u3_householder(tr)
            if haar_W0 is None:
                haar_W0 = W
            if uerr > max_unitarity_err:
                max_unitarity_err = uerr
            sh_K = abs(jarlskog_J(W * Hu_K * W.H, W * H15p_s447 * W.H) - ref_K)
            sh_U = abs(jarlskog_J(W * Hu_U * W.H, W * H15p_s447 * W.H) - ref_U)
            max_haar_shift = max(max_haar_shift, sh_K, sh_U)

    c4_out = {
        "precision_dps": 55,
        "method_weil": "1D_completing_square_mp_jtheta",
        "method_unitary": "mp_expm",
        "kappa_bos": "1/3",
        "kappa_spin": "-3/19",
        "all_7_in_fundamental_domain": all_in_fd,
        "manifolds": manifolds_out,
        "m004_max_abs_J": mp.nstr(m004_max_abs, 6),
        "m004_below_1e40": bool(m004_max_abs < mp.power(10, -40)),
        "chiral_all_nonzero": chiral_all_nonzero,
        "max_mirror_oddness_err": mp.nstr(max_mirror_err, 6),
        "mirror_oddness_below_1e50": bool(max_mirror_err < mp.power(10, -50)),
        "haar_u3_scrambling_s447": {
            "trials": 12,
            "method": "deterministic_BoxMuller_Householder_QR_Mezzadri",
            "max_unitarity_err": mp.nstr(max_unitarity_err, 6),
            "max_J_shift": mp.nstr(max_haar_shift, 6),
            "shift_below_1e48": bool(max_haar_shift < mp.power(10, -48)),
        },
    }
    return c4_out, H_cache["s447"], Hm_cache["s447"], K_bos, U_bos, haar_W0


# =============================================================================
# 8. RPF1-RPF5: 5 Independent Referee Planted-Fault Controls
# =============================================================================

def audit_ast_zero_float_complex(source_text):
    tree = ast.parse(source_text)
    floats = 0
    complexes = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            if isinstance(node.value, float):
                floats += 1
            elif isinstance(node.value, complex):
                complexes += 1
    return floats, complexes


def audit_json_zero_floats(json_text):
    found = []

    def catch_float(s):
        found.append(s)
        return s

    json.loads(json_text, parse_float=catch_float)
    return len(found)


def run_RPFs(
    idx2O, mul2O, inv2O, idx2T, mul2T, inv2T,
    kp5, kp_O, kp_T,
    by_name, mul3, sample_nonsurj_L3,
    s447_H, s447_Hm, K_bos, U_bos, haar_W0,
):
    # RPF1: Replace 2O x 2T with central product (2O x 2T) / <(z_{2O}, z_{2T})> (order 576 != 1152)
    rO_i, lO_i = idx2O[R_O], idx2O[L_O]
    rT_i, lT_i = idx2T[R_T], idx2T[L_T]
    mO_i, mT_i = idx2O[MI_O], idx2T[MI_T]

    def canon_central(o_i, t_i):
        a = (o_i, t_i)
        b = (mul2O[mO_i][o_i], mul2T[mT_i][t_i])
        return a if a < b else b

    cp_set = {canon_central(0, 0)}
    q = [(0, 0)]
    while q:
        uO, uT = q.pop()
        for gO, gT in ((rO_i, rT_i), (lO_i, lT_i)):
            v = canon_central(mul2O[gO][uO], mul2T[gT][uT])
            if v not in cp_set:
                cp_set.add(v)
                q.append(v)
    rpf1_caught = (len(cp_set) != 1152) and (len(cp_set) == 576)

    # RPF2: Wrong K_p exponent (K_p^3 instead of K_p^4): fails K_p^k == K_p mod 243 AND fails +1 in 2T
    kp3_5 = pow_perm_np(kp5, 3)
    kp3_T = hq_pow(kp_T, 3)
    rpf2_mod243_matches_kp = bool(np.array_equal(kp3_5, kp5))
    rpf2_2T_trivial = (kp3_T == I_T)
    rpf2_caught = (not rpf2_mod243_matches_kp) and (not rpf2_2T_trivial)

    # RPF3: Non-2O manifold (m266) AND valid-but-non-surjective L3 lift of s447 rejected
    c2o_m266, _, _ = count_surj_manifold(by_name["m266"], mul2O, inv2O)
    nonsurj_ok = (sample_nonsurj_L3 is not None) and (not is_surj_tab(sample_nonsurj_L3, mul3))
    rpf3_caught = (c2o_m266 == 0) and nonsurj_ok

    # RPF4: Single-sided Haar U(3) scrambling (violating SU(2)_L gauge frame) AND wrong mirror parity (+1 instead of -1)
    H15, H15p = s447_H
    H15m, H15pm = s447_Hm
    Hu_U = U_bos * H15 * U_bos.H
    ref_U = jarlskog_J(Hu_U, H15p)
    bad_single_sided_U = jarlskog_J(haar_W0 * Hu_U * haar_W0.H, H15p)
    single_sided_shift = abs(bad_single_sided_U - ref_U)
    Hu_Um = U_bos * H15m * U_bos.H
    mirror_U = jarlskog_J(Hu_Um, H15pm)
    wrong_even_parity_err = abs(ref_U - mirror_U)
    rpf4_caught = bool(
        single_sided_shift > mp.power(10, -6)
        and wrong_even_parity_err > mp.power(10, -4)
    )

    # RPF5: Static AST zero-float/complex audit on self + planted fault snippet, and planted JSON float
    with open(os.path.abspath(__file__), "r", encoding="utf-8") as fh:
        self_src = fh.read()
    self_f, self_c = audit_ast_zero_float_complex(self_src)
    plant_py_f, plant_py_c = audit_ast_zero_float_complex("x = 3 / 10\ny = 0.3333\nz = 1j\n")
    plant_json_f = audit_json_zero_floats('{"bad": 0.001735, "ok": "0.001735"}')
    rpf5_caught = (self_f == 0) and (self_c == 0) and (plant_py_f == 1) and (plant_py_c == 1) and (plant_json_f == 1)

    return {
        "RPF1_central_product_576_rejected": {
            "caught": rpf1_caught,
            "central_product_order": len(cp_set),
            "expected_direct_product_order": 1152,
        },
        "RPF2_wrong_kp_exponent_rejected": {
            "caught": rpf2_caught,
            "kp3_matches_kp_mod243": rpf2_mod243_matches_kp,
            "kp3_trivial_in_2T": rpf2_2T_trivial,
        },
        "RPF3_non2O_manifold_and_nonsurj_L3_rejected": {
            "caught": rpf3_caught,
            "m266_count_2O": c2o_m266,
            "s447_nonsurj_L3_rejected": nonsurj_ok,
        },
        "RPF4_single_sided_haar_and_wrong_mirror_parity": {
            "caught": rpf4_caught,
            "single_sided_haar_shift": mp.nstr(single_sided_shift, 6),
            "wrong_even_mirror_parity_err": mp.nstr(wrong_even_parity_err, 6),
        },
        "RPF5_ast_and_json_zero_float_auditor": {
            "caught": rpf5_caught,
            "self_ast_floats": self_f,
            "self_ast_complex": self_c,
            "planted_py_floats_detected": plant_py_f,
            "planted_py_complex_detected": plant_py_c,
            "planted_json_floats_detected": plant_json_f,
        },
        "all_5_rpf_caught": (rpf1_caught and rpf2_caught and rpf3_caught and rpf4_caught and rpf5_caught),
    }


def main():
    t0_ns = time.monotonic_ns()

    with open(INPUT_ABS_PATH, "rb") as fh:
        raw_bytes = fh.read()
    input_sha256 = hashlib.sha256(raw_bytes).hexdigest()
    assert input_sha256[:16] == EXPECTED_INPUT_SHA16, "Input SHA-256[:16] mismatch!"

    inp = json.loads(raw_bytes.decode("utf-8"))
    by_name = {m["name"]: m for m in inp["manifolds"]}

    elms2O, idx2O, mul2O, inv2O = build_group_table(I_O, (R_O, L_O), su2_mul, su2_inv)
    elms2T, idx2T, mul2T, inv2T = build_group_table(I_T, (R_T, L_T), hq_mul, hq_inv)

    c1_out, levels, h3_inv, h5_inv, kp5, kp_O, kp_T = run_C1(
        elms2O, idx2O, mul2O, inv2O, elms2T, idx2T, mul2T, inv2T
    )
    c2_out, N_list = run_C2(
        levels, h3_inv, h5_inv, kp5, kp_O, kp_T,
        elms2O, idx2O, mul2O, inv2O, elms2T, idx2T, mul2T, inv2T,
    )
    c3_out, mul3, sample_nonsurj_L3 = run_C3(
        by_name, levels, N_list, idx2O, mul2O, inv2O, idx2T, mul2T, inv2T
    )
    c4_out, s447_H, s447_Hm, K_bos, U_bos, haar_W0 = run_C4(by_name)
    rpf_out = run_RPFs(
        idx2O, mul2O, inv2O, idx2T, mul2T, inv2T,
        kp5, kp_O, kp_T,
        by_name, mul3, sample_nonsurj_L3,
        s447_H, s447_Hm, K_bos, U_bos, haar_W0,
    )

    elapsed_ms = int((time.monotonic_ns() - t0_ns) // 1000000)

    results = {
        "META": {
            "claim_card": "A2-COMMON-2O2T-SPIN-COVER-AND-S447",
            "referee_version": "v2-disjoint-cold-room",
            "data_boundary": "0 of 19",
            "input_path": INPUT_REL_PATH,
            "input_sha256_prefix16": input_sha256[:16],
            "input_sha256": input_sha256,
            "mp_dps": 55,
            "split_prime_gf": 1069,
            "disjoint_methods": [
                "2O_SU2_Z_zeta8_div_2",
                "2T_doubled_Hurwitz_quaternions",
                "exact_Schreier_stabilizer_mod27_81_243",
                "GF1069_intertwiner_linear_algebra",
                "exact_3456_Z_omega_character_inner_products",
                "1D_completing_square_mp_jtheta_55dps",
                "mp_expm_unitary_bridge",
                "12_trial_Householder_QR_Haar_U3",
            ],
            "elapsed_ms": elapsed_ms,
        },
        "C1": c1_out,
        "C2": c2_out,
        "C3": c3_out,
        "C4": c4_out,
        "RPF": rpf_out,
    }

    # Strict assertions on all pre-registered falsification criteria
    assert c1_out["diag_2O_x_2T_order"] == 1152
    assert c1_out["R12_is_minusI_plus1"] is True
    assert c1_out["tilde_G_orders"] == [432, 3888, 104976]
    assert c1_out["hat_G_orders"] == [3456, 31104, 839808]
    assert c1_out["orbit_orders"] == [72, 648, 5832]
    assert c1_out["hat_H_orders"] == [48, 48, 144]
    assert c1_out["hat_H3_invariants"]["matches_2T_x_Z2_profile"] is True
    assert c1_out["q8_explicit_mod243_lift"]["equals_Q8_in_2T"] is True
    assert c1_out["q8_explicit_mod243_lift"]["trivial_on_all_5832_markoff_pts"] is True
    assert c1_out["q8_explicit_mod243_lift"]["trivial_in_2O"] is True

    assert c2_out["gf1069_scalar_nogo_L15"] == [[0, 0, 0], [0, 0, 0]]
    assert c2_out["gf1069_scalar_nogo_L15p"] == [[0, 0, 0], [0, 0, 0]]
    assert c2_out["gf1069_unlock_L15"] == [[1, 0, 0], [0, 0, 0]]
    assert c2_out["gf1069_unlock_L15p"] == [[0, 1, 0], [0, 0, 0]]
    assert c2_out["gf1069_equals_char3456"] is True
    assert c2_out["kp_analysis"]["curvature_isolation_m1_m2_proved"] is True

    assert c3_out["excluded_2O_zero_count"] == 12
    assert c3_out["surviving_2O_manifolds"] == ["s447", "s560"]
    for nm, exp_2o, exp_cl, exp_l3 in (("s447", 144, 6, 2592), ("s560", 48, 2, 864)):
        tl = c3_out["tower_lifting"][nm]
        assert tl["count_2O"] == exp_2o and tl["classes_2O"] == exp_cl
        assert tl["L3_total_surj"] == exp_l3
        assert tl["hat_G3_orders_across_4_2T_classes"] == [3456, 3456, 3456, 3456]
        assert tl["hat_G3_exact_count"] == 2 and tl["hat_G3_conj_count"] == 2
        assert tl["L4_valid_unique"] == [27] and tl["L4_surj_unique"] == [27]
        assert tl["L5_valid_count"] == 243 and tl["L5_schreier_H_cap_K5"] == 27

    assert c4_out["all_7_in_fundamental_domain"] is True
    assert c4_out["m004_below_1e40"] is True
    assert c4_out["chiral_all_nonzero"] is True
    assert c4_out["mirror_oddness_below_1e50"] is True
    assert c4_out["haar_u3_scrambling_s447"]["shift_below_1e48"] is True
    assert rpf_out["all_5_rpf_caught"] is True

    json_text = json.dumps(results, indent=2, sort_keys=True) + "\n"
    json_floats = audit_json_zero_floats(json_text)
    assert json_floats == 0, "JSON float literal detected!"

    with open(BLIND_JSON_PATH, "w", encoding="utf-8") as fh:
        fh.write(json_text)

    print("BLIND REFEREE V2 PASSED ALL CHECKS in " + str(elapsed_ms) + " ms")
    print("RPF caught: 5/5 | AST floats/complex: 0/0 | JSON floats: 0")


if __name__ == "__main__":
    main()
