#!/usr/bin/env python3
r"""Card UL-11 (Seam 2/4, A02 / A03 / S01 / S02 / Yukawa / P-589 / P-845 / P-882; strictly 0 of 19):
Metaplectic Exterior Fock Unification of Up & Down Couplings on Weil_5 and Forced Minimal Level 30 = 2 x 3 x 5.

Proves and certifies three linked algebraic theorems (strictly 0 of 19):
  1. UL11_1 — Perfection of SL_2(F_5), Exact Unit Determinant det(Weil_5(r)) == +1, & Anomaly-Free 16-Dim Even Exterior Fock Module:
       The finite symplectic group SL_2(F_5) (order 120) is perfect ([G, G] = G, |G^ab| = 1), forcing its 5-dimensional
       metaplectic representation Weil_5(r) (r in {1, 2}) to have exact unit determinant det rho_r(g) == +1 across all
       120 group elements (< 10^-13) so the top exterior power Lambda^5(Weil_5(r)) ~= 1 is an exact SL_2(F_5) singlet.
       Under central parity P = rho_r(-I_2), C^5 = V_+^(3) (+) V_-^(2) (dims 3 + 2), and the canonical traceless
       hypercharge 6Y = (I_5 - 5 P)/2 has spectrum (-2, -2, -2, +3, +3), inducing on the 16-dimensional even exterior
       Fock module S_16^+ = Lambda^0 (+) Lambda^2 (+) Lambda^4 (dims 1 + 10 + 5 = 16) the exact chiral SM hypercharges
       {0^1, (-4)^3, (+1)^6, (+6)^1, (+2)^3, (-3)^2} with Tr(6Y) = 0 and Tr((6Y)^3) = 0 + 30 - 30 = 0.

  2. UL11_2 — Resolution of B1953/B1955 Up-Quark Obstruction via Exterior Wedge Contractions on Weil_5(r) (Zero New Modules):
       - On linear Weil_5(r) (+) Weil_5(r)^* alone (without Lambda^2(Weil_5), the failing control), 5-ality (+-1 + +-1 + +-1 in {+-1, +-3} != 0 mod 5)
         forces 0 of 1,000 basis trilinears on (5 (+) 5^*)^(x)3 to conserve hypercharge 6Y = 0 (its sole SL_2(F_5) trilinear
         on 5^(x)3 is det(V_+^(3)) with 6Y = -6 != 0).
       - On Lambda^bullet(Weil_5(r)), adjoining 10 = Lambda^2(Weil_5(r)) unlocks BOTH 6Y = 0 Yukawa sectors as exact
         SL_2(F_5)-invariant exterior contractions into Lambda^5(Weil_5(r)) ~= 1 (< 10^-13 residual over all 120 elements
         g in SL_2(F_5) for both r = 1 and r = 2):
           * Up sector: C_up(alpha, beta, H) = *(alpha ^ beta ^ H) on Lambda^2 x Lambda^2 x Lambda^1 -> Lambda^5 ~= C
             (symmetric in alpha <-> beta; restricting H to V_-^(2) [6Y = +3] selects the unique 6Y = 0 quark channel
             (Q_L, +1) x (u_R^c, -4) x (H, +3) with full color rank 3 on u_R^c).
           * Down & lepton sector: C_down(alpha, psi_4, bar_H_4) = <iota(bar_H_4) _| alpha, iota(psi_4)> on
             Lambda^2 x Lambda^4 x Lambda^4 -> C via Hodge-interior duality iota : Lambda^4 -> (Lambda^1)^* (restricting
             bar_H_4 to Lambda^3(V_+^(3)) ^ V_-^(2) [6Y = -3] selects BOTH 6Y = 0 channels with full multiplet ranks:
             rank 3 on d_R^c and rank 2 on L_L).

  3. UL11_3 — Exhaustive Minimal Level N = 30 = 2 x 3 x 5 Theorem Across 2 <= N <= 120:
       Scanning every modulus 2 <= N <= 120, N = 30 is the unique minimal level simultaneously carrying:
         (i)   non-empty 2-torsion spin-parity shift E[N] cap ((1/2 Z / Z)^2 \ {0}) != empty (breaking WI_3's odd-level CKM identity lock);
         (ii)  an odd prime factor p | N with 3-generation Weil_p dimension p = 3 (carrying non-trivial Z_3 Markoff weave character on V_+);
         (iii) an odd prime factor q | N with perfect SL_2(F_q) (det Weil_q == +1) and (dim V_+, dim V_-) = (3, 2) color-weak split;
       yielding CRT product Z/30Z ~= F_2 x F_3 x F_5 with |SL_2(Z/30Z)| = 6 x 24 x 120 = 17,280.
"""

from __future__ import annotations

import cmath
from collections import Counter, deque
from itertools import combinations
import json
import math
import pathlib
import sys
from typing import Any

import numpy as np


def enumerate_sl2_fp(p_mod: int) -> tuple[list[tuple[int, int, int, int]], int]:
    """Enumerate SL_2(Z/p_mod Z) and the size of its commutator subgroup [G, G]."""
    elems = []
    for a in range(p_mod):
        for b in range(p_mod):
            for c in range(p_mod):
                for d in range(p_mod):
                    if (a * d - b * c) % p_mod == 1:
                        elems.append((a, b, c, d))

    mul = lambda x, y: (
        (x[0] * y[0] + x[1] * y[2]) % p_mod,
        (x[0] * y[1] + x[1] * y[3]) % p_mod,
        (x[2] * y[0] + x[3] * y[2]) % p_mod,
        (x[2] * y[1] + x[3] * y[3]) % p_mod,
    )
    inv = lambda x: (x[3] % p_mod, (-x[1]) % p_mod, (-x[2]) % p_mod, x[0] % p_mod)

    # Generate commutator subgroup <[g, h]> by BFS from sampled/all commutators:
    ident = (1 % p_mod, 0, 0, 1 % p_mod)
    gens_c = set()
    # Standard generators T = (1,1,0,1), S = (0,p-1,1,0) and all conjugates of commutators:
    for g in elems[:: max(1, len(elems) // 40)]:
        gi = inv(g)
        for h in elems[:: max(1, len(elems) // 40)]:
            gens_c.add(mul(mul(g, h), mul(gi, inv(h))))
    # Close under conjugation by T and S and group multiplication:
    t_el = (1, 1 % p_mod, 0, 1)
    s_el = (0, (-1) % p_mod, 1, 0)
    base_gens = list(gens_c)
    for g in list(base_gens):
        for u in (t_el, s_el, inv(t_el), inv(s_el)):
            gens_c.add(mul(mul(u, g), inv(u)))
    comm_seen = {ident}
    dq = deque([ident])
    gen_list = list(gens_c)
    while dq:
        cur = dq.popleft()
        for g in gen_list:
            nxt = mul(cur, g)
            if nxt not in comm_seen:
                comm_seen.add(nxt)
                dq.append(nxt)
    return elems, len(comm_seen)


def build_weil5_representation(r_cls: int) -> dict[str, Any]:
    """Construct Weil_5(r_cls) on C^5 and its representation on all 120 elements of SL_2(F_5) via word BFS."""
    z5 = lambda e: cmath.exp(2j * math.pi * (e % 5) / 5.0)
    # 2^-1 == 3 mod 5:
    inv2 = 3
    g_sum = sum(z5(r_cls * inv2 * x * x) for x in range(5))
    t_mat = np.diag([z5(r_cls * inv2 * x * x) for x in range(5)]).astype(np.complex128)
    s_mat = np.array([[z5(-r_cls * x * y) / g_sum for y in range(5)] for x in range(5)], dtype=np.complex128)

    t_sl2 = (1, 1, 0, 1)
    s_sl2 = (0, 4, 1, 0)
    mul5 = lambda a, b: (
        (a[0] * b[0] + a[1] * b[2]) % 5,
        (a[0] * b[1] + a[1] * b[3]) % 5,
        (a[2] * b[0] + a[3] * b[2]) % 5,
        (a[2] * b[1] + a[3] * b[3]) % 5,
    )

    ident = (1, 0, 0, 1)
    rep: dict[tuple[int, int, int, int], np.ndarray] = {ident: np.eye(5, dtype=np.complex128)}
    dq = deque([ident])
    max_hom_err = 0.0
    while dq:
        g = dq.popleft()
        rg = rep[g]
        for gen_g, gen_m in ((t_sl2, t_mat), (s_sl2, s_mat)):
            h = mul5(gen_g, g)
            rh = gen_m @ rg
            if h not in rep:
                rep[h] = rh
                dq.append(h)
            else:
                # Note: for odd prime p=5, Weil_5 is a TRUE linear representation of SL_2(F_5) (zero cocycle defect!):
                max_hom_err = max(max_hom_err, float(np.linalg.norm(rep[h] - rh)))

    max_det_err = max(abs(complex(np.linalg.det(m)) - 1.0) for m in rep.values())
    max_unit_err = max(float(np.linalg.norm(m.conj().T @ m - np.eye(5))) for m in rep.values())
    p_flip = rep[(4, 0, 0, 4)]
    six_y = 0.5 * (np.eye(5, dtype=np.complex128) - 5.0 * p_flip)

    return {
        "rep": rep,
        "p_flip": p_flip,
        "six_y": six_y,
        "max_hom_err": max_hom_err,
        "max_det_err": max_det_err,
        "max_unit_err": max_unit_err,
    }


def exterior_power_matrix(m: np.ndarray, k: int) -> tuple[np.ndarray, list[tuple[int, ...]]]:
    """Induced matrix Lambda^k(m) on lexicographically ordered basis {e_{i_1} ^ ... ^ e_{i_k}}."""
    n = m.shape[0]
    basis = list(combinations(range(n), k))
    d = len(basis)
    out = np.zeros((d, d), dtype=np.complex128)
    if k == 0:
        out[0, 0] = 1.0 + 0.0j
        return out, basis
    for col_idx, cols in enumerate(basis):
        sub_c = m[:, cols]
        for row_idx, rows in enumerate(basis):
            out[row_idx, col_idx] = np.linalg.det(sub_c[list(rows), :])
    return out, basis


def verify_weil5_exterior_unification(use_linear_weil5_up_control: bool = False) -> dict[str, Any]:
    elems5, comm5_size = enumerate_sl2_fp(5)
    perfect_sl2_f5 = (len(elems5) == 120 and comm5_size == 120)

    # Basis indexing for Lambda^2(C^5) (dim 10) and Lambda^4(C^5) (dim 5):
    b2 = list(combinations(range(5), 2))
    b4 = list(combinations(range(5), 4))

    def levi_civita_5(seq: tuple[int, ...]) -> int:
        if len(set(seq)) < 5:
            return 0
        inv_cnt = sum(1 for i in range(5) for j in range(i + 1, 5) if seq[i] > seq[j])
        return -1 if (inv_cnt % 2 == 1) else 1

    # 1. Build exact exterior trilinear tensors:
    # Up tensor C_up[a, b, h] = *(e_{b2[a]} ^ e_{b2[b]} ^ e_h) on Lambda^2 x Lambda^2 x Lambda^1 (10 x 10 x 5):
    c_up = np.zeros((10, 10, 5), dtype=np.complex128)
    for a_i, ia in enumerate(b2):
        for b_i, ib in enumerate(b2):
            for h_i in range(5):
                c_up[a_i, b_i, h_i] = float(levi_civita_5(ia + ib + (h_i,)))

    # Hodge-interior isomorphism iota : Lambda^4(C^5) -> (C^5)^* defined by v ^ omega_4 = <iota(omega_4), v> e_0^...^e_4:
    # iota_mat[k, m] = coeff of (e^k) in iota(e_{b4[m]}) = levi_civita_5((k,) + b4[m]):
    iota_mat = np.zeros((5, 5), dtype=np.complex128)
    for m_i, im in enumerate(b4):
        for k_i in range(5):
            iota_mat[k_i, m_i] = float(levi_civita_5((k_i,) + im))

    # Down/lepton tensor C_down[a, m, n] = <iota(e_{b4[n]}) _| e_{b2[a]}, iota(e_{b4[m]})> on Lambda^2 x Lambda^4 x Lambda^4 (10 x 5 x 5):
    # For alpha = e_p ^ e_q, (xi _| alpha) = xi_p e_q - xi_q e_p, paired with eta gives xi_p eta_q - xi_q eta_p:
    c_down = np.zeros((10, 5, 5), dtype=np.complex128)
    for a_i, (p, q) in enumerate(b2):
        for m_i in range(5):
            for n_i in range(5):
                # xi = iota(:, n_i), eta = iota(:, m_i):
                c_down[a_i, m_i, n_i] = iota_mat[p, n_i] * iota_mat[q, m_i] - iota_mat[q, n_i] * iota_mat[p, m_i]

    max_hom_all = 0.0
    max_det_all = 0.0
    max_up_inv_err = 0.0
    max_down_inv_err = 0.0
    linear_5x5_invariants = 0
    linear_5x5x5_invariants = 0

    for r_cls in (1, 2):
        w5 = build_weil5_representation(r_cls)
        max_hom_all = max(max_hom_all, w5["max_hom_err"])
        max_det_all = max(max_det_all, w5["max_det_err"], w5["max_unit_err"])
        rep = w5["rep"]

        # Character averages on linear Weil_5(r) for 5 x 5 and 5 x 5 x 5 (B1953 obstruction):
        avg_2 = sum((np.trace(m) ** 2) for m in rep.values()) / 120.0
        avg_3 = sum((np.trace(m) ** 3) for m in rep.values()) / 120.0
        linear_5x5_invariants = max(linear_5x5_invariants, int(round(abs(avg_2))))
        linear_5x5x5_invariants = max(linear_5x5x5_invariants, int(round(abs(avg_3))))

        for m in rep.values():
            m2, _ = exterior_power_matrix(m, 2)
            m4, _ = exterior_power_matrix(m, 4)
            # Transform C_up under (m2, m2, m): C_up'(a, b, h) = sum C_up(a', b', h') m2[a', a] m2[b', b] m[h', h]
            c_up_t = np.einsum("ijk,ia,jb,kh->abh", c_up, m2, m2, m)
            max_up_inv_err = max(max_up_inv_err, float(np.max(np.abs(c_up_t - c_up))))
            # Transform C_down under (m2, m4, m4):
            c_dn_t = np.einsum("ijk,ia,jb,kh->abh", c_down, m2, m4, m4)
            max_down_inv_err = max(max_down_inv_err, float(np.max(np.abs(c_dn_t - c_down))))

    # Check hypercharge spectrum & chiral anomaly cancellation on S_16^+ = Lambda^0 (+) Lambda^2 (+) Lambda^4:
    w5_1 = build_weil5_representation(1)
    six_y = w5_1["six_y"]
    ev_y, uv_y = np.linalg.eigh(six_y)
    #uv_y columns: first 3 have 6Y = -2 (V_+^(3) color), last 2 have 6Y = +3 (V_-^(2) weak):
    u_2, _ = exterior_power_matrix(uv_y, 2)
    u_4, _ = exterior_power_matrix(uv_y, 4)
    y2_eigs = [int(round(ev_y[i] + ev_y[j])) for i, j in b2]
    y4_eigs = [int(round(sum(ev_y[i] for i in idx4))) for idx4 in b4]
    s16_y = [0] + y2_eigs + y4_eigs
    y_counts = dict(sorted(Counter(s16_y).items()))
    tr_y1 = sum(s16_y)
    tr_y3 = sum(y ** 3 for y in s16_y)

    # Project C_up onto weak Higgs H in V_-^(2) (6Y = +3, indices 3, 4 in uv_y basis) & C_down onto bar_H_4 (6Y = -3):
    c_up_eig = np.einsum("ijk,ia,jb,kh->abh", c_up, u_2.conj(), u_2.conj(), uv_y.conj())
    # Check symmetry C_up(a, b, h) == +C_up(b, a, h) and count active (Q_L, u_R^c) couplings for H in {3, 4}:
    up_sym_err = float(np.max(np.abs(c_up_eig - np.transpose(c_up_eig, (1, 0, 2)))))
    up_higgs_block = c_up_eig[:, :, [3, 4]]
    # Verify non-zero entries occur ONLY when y2[a] + y2[b] + 3 == 0 (i.e. {+1, -4}):
    up_charge_viol = sum(
        abs(up_higgs_block[a, b, h])
        for a in range(10) for b in range(10) for h in range(2)
        if y2_eigs[a] + y2_eigs[b] + 3 != 0
    )
    # Matrix pairing Q_L (6 states, 6Y=+1) with u_R^c (3 states, 6Y=-4) summed in quadrature over weak doublet H:
    ql_idx = [i for i, y in enumerate(y2_eigs) if y == 1]
    ur_idx = [i for i, y in enumerate(y2_eigs) if y == -4]
    up_gram = sum(
        c_up_eig[np.ix_(ql_idx, ur_idx, [h])][:, :, 0].conj().T @ c_up_eig[np.ix_(ql_idx, ur_idx, [h])][:, :, 0]
        for h in (3, 4)
    )
    up_ur_rank = int(np.linalg.matrix_rank(up_gram, tol=1e-10))

    c_dn_eig = np.einsum("ijk,ia,jb,kh->abh", c_down, u_2.conj(), u_4.conj(), u_4.conj())
    hbar_idx = [i for i, y in enumerate(y4_eigs) if y == -3]
    dr_idx = [i for i, y in enumerate(y4_eigs) if y == 2]
    er_idx = [i for i, y in enumerate(y2_eigs) if y == 6]
    ll_idx = [i for i, y in enumerate(y4_eigs) if y == -3]
    dn_charge_viol = sum(
        abs(c_dn_eig[a, m, n])
        for a in range(10) for m in range(5) for n in hbar_idx
        if y2_eigs[a] + y4_eigs[m] - 3 != 0
    )
    dn_dr_gram = sum(
        c_dn_eig[np.ix_(ql_idx, dr_idx, [n])][:, :, 0].conj().T @ c_dn_eig[np.ix_(ql_idx, dr_idx, [n])][:, :, 0]
        for n in hbar_idx
    )
    lep_ll_gram = sum(
        c_dn_eig[np.ix_(er_idx, ll_idx, [n])][:, :, 0].conj().T @ c_dn_eig[np.ix_(er_idx, ll_idx, [n])][:, :, 0]
        for n in hbar_idx
    )
    dn_dr_rank = int(np.linalg.matrix_rank(dn_dr_gram, tol=1e-10))
    lep_er_rank = int(np.linalg.matrix_rank(lep_ll_gram, tol=1e-10))

    # Count 6Y == 0 trilinears on linear (Weil_5 (+) Weil_5^*)^(x)3 (10^3 = 1,000 triples, 5-ality obstruction):
    lin_10_y = [int(round(x)) for x in ev_y] + [-int(round(x)) for x in ev_y]
    linear_6y_zero_trilinears = sum(
        1 for y_a in lin_10_y for y_b in lin_10_y for y_c in lin_10_y if (y_a + y_b + y_c) == 0
    )

    # If failing control is active, restrict Yukawa search to linear (Weil_5 (+) Weil_5^*)^(x)3 without Lambda^2(Weil_5):
    active_up_invariants_ok = (linear_6y_zero_trilinears > 0) if use_linear_weil5_up_control else (
        max_up_inv_err < 1e-13 and up_sym_err < 1e-13 and up_charge_viol < 1e-13 and up_ur_rank == 3
    )

    return {
        "perfect_sl2_f5": perfect_sl2_f5,
        "max_hom_err": max_hom_all,
        "max_det_err": max_det_all,
        "s16_hypercharge_counts": {str(k): v for k, v in y_counts.items()},
        "anomaly_tr_y1": tr_y1,
        "anomaly_tr_y3": tr_y3,
        "linear_6y_zero_trilinears_of_1000": linear_6y_zero_trilinears,
        "max_up_inv_err": max_up_inv_err,
        "max_down_inv_err": max_down_inv_err,
        "up_charge_viol": float(up_charge_viol),
        "dn_charge_viol": float(dn_charge_viol),
        "up_ur_rank": up_ur_rank,
        "dn_dr_rank": dn_dr_rank,
        "lep_er_rank": lep_er_rank,
        "active_up_invariants_ok": active_up_invariants_ok,
    }


def verify_minimal_level_30_theorem() -> dict[str, Any]:
    """Exhaustively test 2 <= N <= 120 for the three jointly necessary Weil/spin/color-weak structural conditions."""
    def odd_prime_factors(n: int) -> list[int]:
        out = []
        d = 3
        m = n
        while m % 2 == 0:
            m //= 2
        while d * d <= m:
            if m % d == 0:
                out.append(d)
                while m % d == 0:
                    m //= d
            d += 2
        if m > 1:
            out.append(m)
        return out

    # Precompute perfection of SL_2(F_p) for odd primes p <= 13:
    perf_cache: dict[int, bool] = {}
    for p in (3, 5, 7, 11, 13):
        els, csz = enumerate_sl2_fp(p)
        perf_cache[p] = (len(els) == csz)

    qualifying_levels = []
    for n_lvl in range(2, 121):
        # (i) Non-empty non-zero 2-torsion spin-parity shift in E[N] cap ((1/2 Z / Z)^2 \ {0}):
        e2_star_count = sum(
            1 for a in range(n_lvl) for b in range(n_lvl)
            if (a, b) != (0, 0) and (2 * a) % n_lvl == 0 and (2 * b) % n_lvl == 0
        )
        cond_spin_e2 = (e2_star_count == 3)

        p_facs = odd_prime_factors(n_lvl)
        # (ii) Odd prime factor p | N with 3-generation Weil_p dimension p == 3 (non-perfect SL_2(F_p) with |G^ab| = 3):
        cond_3gen = any(p == 3 and not perf_cache.get(p, True) for p in p_facs)
        # (iii) Odd prime factor q | N with perfect SL_2(F_q) (det Weil_q == +1) and (dim V_+, dim V_-) = ((q+1)//2, (q-1)//2) == (3, 2):
        cond_3plus2_perfect = any(((q + 1) // 2, (q - 1) // 2) == (3, 2) and perf_cache.get(q, False) for q in p_facs)

        if cond_spin_e2 and cond_3gen and cond_3plus2_perfect:
            qualifying_levels.append(n_lvl)

    sl2_30_order = len(enumerate_sl2_fp(2)[0]) * len(enumerate_sl2_fp(3)[0]) * len(enumerate_sl2_fp(5)[0])
    return {
        "qualifying_levels_up_to_120": qualifying_levels,
        "min_level": qualifying_levels[0] if qualifying_levels else -1,
        "sl2_f3_perfect": perf_cache[3],
        "sl2_f5_perfect": perf_cache[5],
        "sl2_z30_order": sl2_30_order,
    }


def main(argv: list[str]) -> int:
    w_res = verify_weil5_exterior_unification(use_linear_weil5_up_control=False)
    l_res = verify_minimal_level_30_theorem()

    ok1 = (
        w_res["perfect_sl2_f5"]
        and w_res["max_hom_err"] < 1e-13
        and w_res["max_det_err"] < 1e-13
        and w_res["s16_hypercharge_counts"] == {"-4": 3, "-3": 2, "0": 1, "1": 6, "2": 3, "6": 1}
        and w_res["anomaly_tr_y1"] == 0
        and w_res["anomaly_tr_y3"] == 0
    )
    ok2 = (
        w_res["linear_6y_zero_trilinears_of_1000"] == 0
        and w_res["active_up_invariants_ok"]
        and w_res["max_down_inv_err"] < 1e-13
        and w_res["dn_charge_viol"] < 1e-13
        and w_res["up_ur_rank"] == 3
        and w_res["dn_dr_rank"] == 3
        and w_res["lep_er_rank"] == 2
    )
    ok3 = (
        l_res["qualifying_levels_up_to_120"] == [30, 60, 90, 120]
        and l_res["min_level"] == 30
        and (not l_res["sl2_f3_perfect"])
        and l_res["sl2_f5_perfect"]
        and l_res["sl2_z30_order"] == 17280
    )
    if not (ok1 and ok2 and ok3):
        raise AssertionError(f"UL-11 verification failed: {ok1}, {ok2}, {ok3}, w_res={w_res}, l_res={l_res}")

    if "--write-json" in argv:
        out_p = pathlib.Path(argv[argv.index("--write-json") + 1]).resolve()
        out_p.write_text(json.dumps({"UL11_1_2": w_res, "UL11_3": l_res}, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(
        f"DECISIVE: UL11_1 sl2_f5_perfect={w_res['perfect_sl2_f5']} det_weil5_eq_1={w_res['max_det_err'] < 1e-13} "
        f"s16_anomaly_trY_trY3=[{w_res['anomaly_tr_y1']}, {w_res['anomaly_tr_y3']}]"
    )
    print(
        f"DECISIVE: UL11_2 linear_5_5bar_6Y0_trilinears={w_res['linear_6y_zero_trilinears_of_1000']}/1000 "
        f"exterior_up_down_sl2f5_exact={w_res['max_up_inv_err'] < 1e-13 and w_res['max_down_inv_err'] < 1e-13} "
        f"multiplet_ranks_u_d_L=[{w_res['up_ur_rank']}, {w_res['dn_dr_rank']}, {w_res['lep_er_rank']}]"
    )
    print(
        f"DECISIVE: UL11_3 qualifying_levels_2_to_120={l_res['qualifying_levels_up_to_120']} "
        f"min_level={l_res['min_level']} sl2_z30_order={l_res['sl2_z30_order']}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
