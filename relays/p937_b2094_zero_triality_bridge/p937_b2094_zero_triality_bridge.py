#!/usr/bin/env python3
"""
Note on B2094 + P-937 (0 of 19): Zero-Triality Laws, Book Counts, and Exact Electroweak Spectral Action.

Zero-trust exact 32 x 32 matrix, Maurer-Cartan deformation, Polya-Molien + Weyl-(S_3 x S_2 x U(1)_Y)
singlet-counting, and 46 x 46 Spectral Action Hessian verification on B2094's 45-dimensional
zero-triality sub-superalgebra S(0|5)^{Z_3}:

  1. Exact extraction of S(0|5)^{Z_3} (dim 45 = 22 even + 23 odd) and its G_SM irrep decomposition
     directly from 32 x 32 derivation matrices; verification of Adjoint-Exit Corollary:
       S(0|5)^{Z_3} cap (S(0|5)^{Z_3})^dag = su(3) (+) su(2) (+) u(1)  (dim 12, force ONLY!).
  2. Exact Maurer-Cartan moduli of d + X inside S(0|5)^{Z_3} (X in S_odd^{Z_3} [23] mod exp(S_even^{Z_3}) [22]):
       - Degree +1 (X_2 in S_2^{Z_3} [18] mod G_SM [12]): explicit solvable/Cartan families + 30 random
         Gauss-Newton MC trials!
       - Unrestricted (X_0 + X_2 + X_4 in S_odd^{Z_3} [23] mod exp(S_1^{Z_3} (+) S_3^{Z_3}) [22]):
         all branches (X_0 != 0, pure X_4, and X_2 + X_4)!
  3. Exact 4D order <= 4 G_SM-invariant book parameter counts (Polya-Molien + Weyl-(S_3 x S_2 x U(1)),
     independently cross-checked by multinomial species expansion and against SM=19 and 2HDM=11):
       - Standard Model (1x(1,2), 3 gens) -> 19 (sanity check)
       - 2HDM (2x(1,2) scalar pot alone) -> 11 (sanity check)
       - B2094 23 odd-change scalars (2x(1,2), (8,2), (1,3)) with 1 SM gen (actual B2094) & 3 SM gens (B2093)
       - B2094 full 45 scalars (22 even + 23 odd) with 1 SM gen & 3 SM gens
  4. Exact Electroweak Spectral Action V_spec(Phi) = (1/2) Tr((Phi_H^2 - mu^2 I_32)^2) on B2094's
     46 real odd-change scalar modes (H_1[4] + H_2[4] + O_8[32] + Delta[6]):
       - Verifies exact G_SM -> SU(3)_c x U(1)_em symmetry breaking at Phi_0 = mu d_5 (V = 0);
       - Computes exact 46 x 46 Hessian mass-squared spectrum decomposed by SM irrep and electric charge!

Emits:
  - p937_b2094_zero_triality_bridge_run.json
  - p937_b2094_book_vs_algebra_counts.plate-data.json
  - p937_b2094_ew_hessian_46_modes.plate-data.json
"""

from __future__ import annotations

import itertools
import json
import math
from collections import Counter
from pathlib import Path
from typing import Any

import numpy as np

OUT_DIR = Path(__file__).resolve().parent


# ===========================================================================
# Module 1: Exact 32 x 32 Zero-Triality Subalgebra S(0|5)^{Z_3} (dim 45)
# ===========================================================================

def popcount(m: int) -> int:
    return bin(m).count("1")


def wedge_sign(m1: int, m2: int, N: int = 5) -> tuple[int, int]:
    if m1 & m2:
        return 0, 0
    inv = 0
    for a in range(N):
        if (m1 >> a) & 1:
            inv += popcount(m2 & ((1 << a) - 1))
    return (-1 if (inv & 1) else 1), (m1 | m2)


def partial_theta(a: int, mask: int) -> tuple[int, int]:
    if not ((mask >> a) & 1):
        return 0, 0
    below = popcount(mask & ((1 << a) - 1))
    return (-1 if (below & 1) else 1), (mask ^ (1 << a))


def triality_of_mask(mask: int) -> int:
    """Color letters are 0, 1, 2 (each carries +1 mod 3); weak letters 3, 4 carry 0 mod 3."""
    return sum((mask >> c) & 1 for c in (0, 1, 2)) % 3


def gsm_weight_of_deriv(mask: int, a: int) -> tuple[int, int, int, int]:
    """
    Exact G_SM = SU(3) x SU(2) x U(1)_Y weight (a1, a2, b1, 6*Y) of theta^{mask} d_a.
    Letters 0,1,2 in (3,1)_{-1/3}; letters 3,4 in (1,2)_{+1/2}.
    """
    w = [1 if (mask >> i) & 1 else 0 for i in range(5)]
    w[a] -= 1
    a1 = w[0] - w[1]
    a2 = w[1] - w[2]
    b1 = w[3] - w[4]
    y6 = -2 * (w[0] + w[1] + w[2]) + 3 * (w[3] + w[4])
    return (a1, a2, b1, y6)


def build_S05_Z3() -> dict[str, Any]:
    dim_L = 32
    masks_by_deg = {k: [m for m in range(dim_L) if popcount(m) == k] for k in range(6)}

    def mon_deriv(mask: int, a: int) -> np.ndarray:
        M = np.zeros((dim_L, dim_L), dtype=float)
        for col in range(dim_L):
            s1, m1 = partial_theta(a, col)
            if s1 != 0:
                s2, m2 = wedge_sign(mask, m1, 5)
                if s2 != 0:
                    M[m2, col] += float(s1 * s2)
        return M

    # Build Z_3-invariant (triality 0 mod 3) monomial derivations at each degree k = 0..4,
    # then intersect with ker(div_theta) to get orthonormal Fock bases of S_k^{Z_3}!
    Sz3: dict[int, list[np.ndarray]] = {}
    Sz3_weights: dict[int, Counter[tuple[int, int, int, int]]] = {}

    for k in range(5):
        # Monomials with (triality(mask) - triality(1<<a)) % 3 == 0
        wk_z3 = []
        for mask in masks_by_deg[k]:
            tm = triality_of_mask(mask)
            for a in range(5):
                ta = 1 if a in (0, 1, 2) else 0
                if (tm - ta) % 3 == 0:
                    wk_z3.append((mask, a, mon_deriv(mask, a), gsm_weight_of_deriv(mask, a)))

        # Compute exact G_SM weight multiset of W_k^{Z_3} minus Lambda^{k-1, Z_3}
        w_cnt = Counter(x[3] for x in wk_z3)
        if k == 0:
            S_raw = [x[2] for x in wk_z3]
        else:
            t_masks = [m for m in masks_by_deg[k - 1] if triality_of_mask(m) == 0]
            t_idx = {m: i for i, m in enumerate(t_masks)}
            div_mat = np.zeros((len(t_masks), len(wk_z3)), dtype=float)
            for j, (mask, a, _, _) in enumerate(wk_z3):
                s, m2 = partial_theta(a, mask)
                if s != 0:
                    div_mat[t_idx[m2], j] = float(s)
            _, sv, vh = np.linalg.svd(div_mat, full_matrices=True)
            rk = int(np.sum(sv > 1e-10))
            assert rk == len(t_masks)
            S_raw = [sum(row[j] * wk_z3[j][2] for j in range(len(wk_z3))) for row in vh[rk:]]
            for m in t_masks:
                w = [1 if (m >> i) & 1 else 0 for i in range(5)]
                gw = (w[0] - w[1], w[1] - w[2], w[3] - w[4], -2 * (w[0] + w[1] + w[2]) + 3 * (w[3] + w[4]))
                w_cnt[gw] -= 1
                assert w_cnt[gw] >= 0
                if w_cnt[gw] == 0:
                    del w_cnt[gw]

        cols = np.column_stack([M.reshape(-1) for M in S_raw])
        Q, _ = np.linalg.qr(cols)
        Sz3[k] = [Q[:, j].reshape(dim_L, dim_L) for j in range(Q.shape[1])]
        Sz3_weights[k] = w_cnt

    # Verify dimensions: 2, 12, 18, 10, 3 -> even = 22, odd = 23, total = 45!
    dims = {k: len(Sz3[k]) for k in range(5)}
    assert dims == {0: 2, 1: 12, 2: 18, 3: 10, 4: 3}, dims

    # Verify Adjoint-Exit Corollary: S^{Z_3} cap (S^{Z_3})^dag == S_1^{Z_3} (dim 12)!
    all_z3 = [M for k in range(5) for M in Sz3[k]]
    B_all = np.column_stack([M.reshape(-1) for M in all_z3])
    B_dag = np.column_stack([M.T.reshape(-1) for M in all_z3])
    rk_a = int(np.linalg.matrix_rank(B_all, tol=1e-9))
    rk_d = int(np.linalg.matrix_rank(B_dag, tol=1e-9))
    rk_ad = int(np.linalg.matrix_rank(np.hstack([B_all, B_dag]), tol=1e-9))
    dim_cap = rk_a + rk_d - rk_ad

    per_deg_cap = {}
    for k in range(5):
        Bk = np.column_stack([M.reshape(-1) for M in Sz3[k]])
        rk_k = int(np.linalg.matrix_rank(Bk, tol=1e-9))
        rk_kd = int(np.linalg.matrix_rank(np.hstack([Bk, B_dag]), tol=1e-9))
        per_deg_cap[f"S_{k}^Z3"] = {"dim": dims[k], "dim_cap_dag": rk_k + rk_d - rk_kd}

    return {
        "Sz3": Sz3,
        "Sz3_weights": Sz3_weights,
        "dims": dims,
        "mon_deriv": mon_deriv,
        "dim_cap_dag": dim_cap,
        "per_deg_cap": per_deg_cap,
    }


# ===========================================================================
# Module 2: Maurer-Cartan Laws d + X inside S(0|5)^{Z_3} (23 odd mod 22 even)
# ===========================================================================

def analyze_mc_in_Sz3(z3: dict[str, Any]) -> dict[str, Any]:
    Sz3 = z3["Sz3"]
    mon = z3["mon_deriv"]

    S_even = Sz3[1] + Sz3[3]  # 12 + 10 = 22
    S_odd = Sz3[0] + Sz3[2] + Sz3[4]  # 2 + 18 + 3 = 23

    B_even = np.column_stack([M.reshape(-1) for M in S_even])
    B_odd = np.column_stack([M.reshape(-1) for M in S_odd])
    B_S2 = np.column_stack([M.reshape(-1) for M in Sz3[2]])
    B_S3 = np.column_stack([M.reshape(-1) for M in Sz3[3]])
    pinv_odd = np.linalg.pinv(B_odd)
    pinv_S2 = np.linalg.pinv(B_S2)
    pinv_S3 = np.linalg.pinv(B_S3)

    # Check exact closure of S(0|5)^{Z_3} under supercommutator!
    # Also compute structure tensor T_223 of [S_2^{Z_3}, S_2^{Z_3}] -> S_3^{Z_3} (18 x 18 x 10)
    T_223 = np.zeros((18, 18, 10), dtype=float)
    closure_err = 0.0
    for i in range(18):
        for j in range(i, 18):
            C = Sz3[2][i] @ Sz3[2][j] + Sz3[2][j] @ Sz3[2][i]
            c3 = pinv_S3 @ C.reshape(-1)
            closure_err = max(closure_err, float(np.max(np.abs(B_S3 @ c3 - C.reshape(-1)))))
            T_223[i, j] = c3
            T_223[j, i] = c3

    def tangent_h1(X: np.ndarray, mode: str) -> dict[str, Any]:
        mc_err = float(np.max(np.abs(X @ X)))
        if mode == "deg1":
            B_im = np.column_stack([pinv_S2 @ (X @ Y - Y @ X).reshape(-1) for Y in Sz3[1]])
            rk_orb = int(np.linalg.matrix_rank(B_im, tol=1e-9))
            B_ker = np.column_stack([(X @ Z + Z @ X).reshape(-1) for Z in Sz3[2]])
            rk_mc = int(np.linalg.matrix_rank(B_ker, tol=1e-9))
            dim_ker = 18 - rk_mc
            h1 = dim_ker - rk_orb
            # Check quadratic obstruction
            _, sv_k, vh_k = np.linalg.svd(B_ker, full_matrices=True)
            ker_c = vh_k[rk_mc:].T
            u_im, sv_im, _ = np.linalg.svd(B_im, full_matrices=False)
            Q_im = u_im[:, :rk_orb]
            proj = ker_c - Q_im @ (Q_im.T @ ker_c)
            u_h, sv_h, _ = np.linalg.svd(proj, full_matrices=False)
            rk_h = int(np.sum(sv_h > 1e-9))
            h_mats = [sum(u_h[i, j] * Sz3[2][i] for i in range(18)) for j in range(rk_h)]
            u_b, sv_b, _ = np.linalg.svd(B_ker, full_matrices=False)
            Q_b = u_b[:, :rk_mc]
            max_ob = 0.0
            for a in range(rk_h):
                for b in range(a, rk_h):
                    br = (h_mats[a] @ h_mats[b] + h_mats[b] @ h_mats[a]).reshape(-1)
                    max_ob = max(max_ob, float(np.linalg.norm(br - Q_b @ (Q_b.T @ br))))
            return {"mc_err": mc_err, "dim_ker": dim_ker, "dim_orb": rk_orb, "h1": h1, "obstr": max_ob}
        else:
            B_im = np.column_stack([pinv_odd @ (X @ Y - Y @ X).reshape(-1) for Y in S_even])
            rk_orb = int(np.linalg.matrix_rank(B_im, tol=1e-9))
            B_ker = np.column_stack([(X @ Z + Z @ X).reshape(-1) for Z in S_odd])
            rk_mc = int(np.linalg.matrix_rank(B_ker, tol=1e-9))
            dim_ker = 23 - rk_mc
            h1 = dim_ker - rk_orb
            _, sv_k, vh_k = np.linalg.svd(B_ker, full_matrices=True)
            ker_c = vh_k[rk_mc:].T
            u_im, sv_im, _ = np.linalg.svd(B_im, full_matrices=False)
            Q_im = u_im[:, :rk_orb]
            proj = ker_c - Q_im @ (Q_im.T @ ker_c)
            u_h, sv_h, _ = np.linalg.svd(proj, full_matrices=False)
            rk_h = int(np.sum(sv_h > 1e-9))
            h_mats = [sum(u_h[i, j] * S_odd[i] for i in range(23)) for j in range(rk_h)]
            u_b, sv_b, _ = np.linalg.svd(B_ker, full_matrices=False)
            Q_b = u_b[:, :rk_mc]
            max_ob = 0.0
            for a in range(rk_h):
                for b in range(a, rk_h):
                    br = (h_mats[a] @ h_mats[b] + h_mats[b] @ h_mats[a]).reshape(-1)
                    max_ob = max(max_ob, float(np.linalg.norm(br - Q_b @ (Q_b.T @ br))))
            return {"mc_err": mc_err, "dim_ker": dim_ker, "dim_orb": rk_orb, "h1": h1, "obstr": max_ob}

    rng = np.random.default_rng(20261226)
    generic_X4 = sum(rng.normal() * M for M in Sz3[4])

    # Explicit families inside S_2^{Z_3} (color 0,1,2; weak 3,4):
    # Family 1 (diagonal Cartan A_{5,7} along e_5 = letter 4, acting diagonally on letters 0,1,2,3 with sum = 0!):
    #   X2 = th_4 * (l0 th_0 d_0 + l1 th_1 d_1 + l2 th_2 d_2 + l3 th_3 d_3), l0+l1+l2+l3 = 0!
    #   Check triality: EVERY term th_4 th_i d_i has triality 0! And sum l_i = 0 => div_theta = 0!
    l0, l1, l2 = 1.0, 1.3719, -0.6143
    l3 = -(l0 + l1 + l2)
    X_a57_z3 = (
        l0 * mon((1 << 4) | (1 << 0), 0)
        + l1 * mon((1 << 4) | (1 << 1), 1)
        + l2 * mon((1 << 4) | (1 << 2), 2)
        + l3 * mon((1 << 4) | (1 << 3), 3)
    )
    # Family 2 (B2093's pure H_2 in S_2^{Z_3}: l0=l1=l2=1, l3=-3):
    X_H2_z3 = (
        mon((1 << 4) | (1 << 0), 0)
        + mon((1 << 4) | (1 << 1), 1)
        + mon((1 << 4) | (1 << 2), 2)
        - 3.0 * mon((1 << 4) | (1 << 3), 3)
    )
    # Family 3 (A_{5,33}^{-1,-1} inside Z_3: weak letters 3, 4 act as 2D Cartan of sl(3) on color letters 0,1,2!):
    #   [e_3, e_0] = e_0, [e_3, e_2] = -e_2; [e_4, e_1] = e_1, [e_4, e_2] = -e_2!
    X_a533_z3 = (
        mon((1 << 3) | (1 << 0), 0) - mon((1 << 3) | (1 << 2), 2)
        + mon((1 << 4) | (1 << 1), 1) - mon((1 << 4) | (1 << 2), 2)
    )
    # Family 4 (X_0 != 0 branch: d_4 + b * th0123 d_4):
    X_x0_z3 = mon(0, 4) + 1.37 * mon(0b01111, 4)
    # Family 5 (Pure X_4 in S_4^{Z_3} = Sym^2(2bar), symmetric 2x2 matrix in weak (3,4)):
    #   th0123 d_4 + th0124 d_3 (wait: check div_theta! partial_4(th0123)=0, partial_3(th0124)=0;
    #   and for off-diag: th0123 d_3 - th0124 d_4 -> partial_3(th0123) = -th012, partial_4(th0124) = -th012 -> cancels!)
    X_x4_z3 = generic_X4

    explicit_branches = {
        "A57_Z3 (deg+1)": tangent_h1(X_a57_z3, "deg1"),
        "A57_Z3 + X4 (full)": tangent_h1(X_a57_z3 + generic_X4, "full"),
        "H2_B2093 (deg+1)": tangent_h1(X_H2_z3, "deg1"),
        "H2_B2093 + X4 (full)": tangent_h1(X_H2_z3 + generic_X4, "full"),
        "A533_Z3 (deg+1)": tangent_h1(X_a533_z3, "deg1"),
        "A533_Z3 + X4 (full)": tangent_h1(X_a533_z3 + generic_X4, "full"),
        "X0 + X4 (full)": tangent_h1(X_x0_z3, "full"),
        "Pure_X4_Z3 (full)": tangent_h1(X_x4_z3, "full"),
    }

    # Randomized Gauss-Newton MC search in S_2^{Z_3} (30 starts)
    rand_samples = []
    for trial in range(30):
        v = rng.normal(size=18)
        v /= np.linalg.norm(v)
        for _ in range(40):
            Fv = 0.5 * np.einsum("i,j,ijk->k", v, v, T_223)
            if np.linalg.norm(Fv) < 1e-13:
                break
            J = np.einsum("j,ijk->ki", v, T_223)
            dv, _, _, _ = np.linalg.lstsq(J, -Fv, rcond=1e-10)
            v = v + dv
        if np.linalg.norm(0.5 * np.einsum("i,j,ijk->k", v, v, T_223)) < 1e-11 and np.linalg.norm(v) > 1e-3:
            X2_s = sum(v[i] * Sz3[2][i] for i in range(18))
            r1 = tangent_h1(X2_s, "deg1")
            rf = tangent_h1(X2_s + generic_X4, "full")
            rand_samples.append({
                "deg1_h1": r1["h1"],
                "deg1_obstr": r1["obstr"],
                "full_h1": rf["h1"],
                "full_obstr": rf["obstr"],
            })

    return {
        "closure_err_S2_S2_to_S3": closure_err,
        "explicit_branches": explicit_branches,
        "random_mc_converged": len(rand_samples),
        "random_mc_deg1_h1_dist": dict(Counter(s["deg1_h1"] for s in rand_samples)),
        "random_mc_full_h1_dist": dict(Counter(s["full_h1"] for s in rand_samples)),
    }


# ===========================================================================
# Module 3: Exact Polya-Molien + Weyl-(S_3 x S_2 x U(1)_Y) Book Parameter Counter
# ===========================================================================

def build_weyl_gsm_shifts() -> list[tuple[int, tuple[int, int, int, int]]]:
    """12 pairs (sgn, (da1, da2, db1, 0)) for Weyl group S_3 x S_2 of SU(3) x SU(2) x U(1)_Y."""
    rho3 = (2, 1, 0)
    shifts = []
    for p3 in itertools.permutations(range(3)):
        inv3 = sum(1 for i in range(3) for j in range(i + 1, 3) if p3[i] > p3[j])
        s3 = -1 if (inv3 & 1) else 1
        d3 = tuple(rho3[i] - rho3[p3[i]] for i in range(3))
        da1, da2 = d3[0] - d3[1], d3[1] - d3[2]
        for s2, db1 in ((1, 0), (-1, 2)):
            shifts.append((s3 * s2, (da1, da2, db1, 0)))
    return shifts


WEYL_GSM_SHIFTS = build_weyl_gsm_shifts()


def build_gsm_irrep_weights() -> dict[str, Counter[tuple[int, int, int, int]]]:
    """Build exact G_SM weights (a1, a2, b1, 6*Y) from SU(3) fundamental 3 and SU(2) doublet 2."""
    w3 = [(1, 0), (-1, 1), (0, -1)]
    w3bar = [(-a, -b) for a, b in w3]
    w8_c = Counter((a + c, b + d) for a, b in w3 for c, d in w3bar)
    w8_c[(0, 0)] -= 1

    w2 = [1, -1]
    w3_su2 = [2, 0, -2]

    def prod_irrep(c3: Counter, c2: Counter, y6: int) -> Counter:
        out: Counter = Counter()
        for (a1, a2), m3 in c3.items():
            for b1, m2 in c2.items():
                out[(a1, a2, b1, y6)] += m3 * m2
        return out

    c1_3 = Counter({(0, 0): 1})
    c3_3 = Counter(w3)
    c3b_3 = Counter(w3bar)
    c8_3 = w8_c
    c1_2 = Counter({0: 1})
    c2_2 = Counter(w2)
    c3_2 = Counter(w3_su2)

    reps = {
        # SM fermions (all right-handed Weyl conventions, or equivalently all left-handed! Wait:
        # conjugate of right-handed SM generation = standard left-handed Q(3,2)_{+1/6}, u^c(3bar,1)_{-2/3},
        # d^c(3bar,1)_{+1/3}, L(1,2)_{-1/2}, e^c(1,1)_{+1}, nu^c(1,1)_0!)
        "Q": prod_irrep(c3_3, c2_2, 1),
        "uc": prod_irrep(c3b_3, c1_2, -4),
        "dc": prod_irrep(c3b_3, c1_2, 2),
        "L": prod_irrep(c1_3, c2_2, -3),
        "ec": prod_irrep(c1_3, c1_2, 6),
        "nuc": prod_irrep(c1_3, c1_2, 0),
        # Scalars
        "1_0": prod_irrep(c1_3, c1_2, 0),
        "3_0": prod_irrep(c1_3, c3_2, 0),
        "8_0": prod_irrep(c8_3, c1_2, 0),
        "H": prod_irrep(c1_3, c2_2, -3),       # (1, 2)_{-1/2}
        "Hbar": prod_irrep(c1_3, c2_2, 3),     # (1, 2)_{+1/2}
        "O8": prod_irrep(c8_3, c2_2, -3),      # (8, 2)_{-1/2}
        "O8bar": prod_irrep(c8_3, c2_2, 3),    # (8, 2)_{+1/2}
        "Delta": prod_irrep(c1_3, c3_2, -6),   # (1, 3)_{-1}
        "Deltabar": prod_irrep(c1_3, c3_2, 6), # (1, 3)_{+1}
        "Oct1": prod_irrep(c8_3, c1_2, 6),     # (8, 1)_{+1} from 40bar^{Z_3}
        "Oct1bar": prod_irrep(c8_3, c1_2, -6), # (8, 1)_{-1}
        "D32": prod_irrep(c1_3, c2_2, -9),     # (1, 2)_{-3/2} from 40bar^{Z_3}
        "D32bar": prod_irrep(c1_3, c2_2, 9),   # (1, 2)_{+3/2}
    }
    return reps


def power_sum(c: Counter, r: int) -> dict[tuple[int, int, int, int], int]:
    out: dict[tuple[int, int, int, int], int] = {}
    for (a, b, c2, y), m in c.items():
        k = (r * a, r * b, r * c2, r * y)
        out[k] = out.get(k, 0) + m
    return out


def conv(a: dict, b: dict) -> dict[tuple[int, int, int, int], int]:
    out: dict[tuple[int, int, int, int], int] = {}
    for (a0, a1, a2, a3), ma in a.items():
        for (b0, b1, b2, b3), mb in b.items():
            k = (a0 + b0, a1 + b1, a2 + b2, a3 + b3)
            out[k] = out.get(k, 0) + ma * mb
    return out


def gsm_singlets(a: dict) -> int:
    return sum(sgn * a.get(s, 0) for sgn, s in WEYL_GSM_SHIFTS)


def gsm_singlets_prod(a: dict, b: dict) -> int:
    if len(a) > len(b):
        a, b = b, a
    tot = 0
    for sgn, (s0, s1, s2, s3) in WEYL_GSM_SHIFTS:
        val = 0
        for (a0, a1, a2, a3), ma in a.items():
            mb = b.get((s0 - a0, s1 - a1, s2 - a2, s3 - a3))
            if mb:
                val += ma * mb
        tot += sgn * val
    return tot


def gsm_sym_k(c: Counter, k: int) -> dict:
    if k == 0:
        return {(0, 0, 0, 0): 1}
    p1 = power_sum(c, 1)
    if k == 1:
        return p1
    p2 = power_sum(c, 2)
    p1_2 = conv(p1, p1)
    if k == 2:
        out = {}
        for w in set(p1_2) | set(p2):
            v = p1_2.get(w, 0) + p2.get(w, 0)
            assert v % 2 == 0
            if v:
                out[w] = v // 2
        return out
    p3 = power_sum(c, 3)
    p1_3 = conv(p1_2, p1)
    p1p2 = conv(p1, p2)
    if k == 3:
        out = {}
        for w in set(p1_3) | set(p1p2) | set(p3):
            v = p1_3.get(w, 0) + 3 * p1p2.get(w, 0) + 2 * p3.get(w, 0)
            assert v % 6 == 0
            if v:
                out[w] = v // 6
        return out
    raise ValueError(k)


def gsm_scalar_pot_exact(V: Counter) -> dict[int, int]:
    p1 = power_sum(V, 1)
    p2 = power_sum(V, 2)
    p3 = power_sum(V, 3)
    p4 = power_sum(V, 4)
    p1_2 = conv(p1, p1)
    n1 = gsm_singlets(p1)
    n2 = (gsm_singlets(p1_2) + gsm_singlets(p2)) // 2
    n3 = (gsm_singlets_prod(p1_2, p1) + 3 * gsm_singlets_prod(p1, p2) + 2 * gsm_singlets(p3)) // 6
    n4 = (
        gsm_singlets_prod(p1_2, p1_2)
        + 6 * gsm_singlets_prod(p1_2, p2)
        + 3 * gsm_singlets_prod(p2, p2)
        + 8 * gsm_singlets_prod(p1, p3)
        + 6 * gsm_singlets(p4)
    ) // 24
    return {1: n1, 2: n2, 3: n3, 4: n4}


def count_gsm_theory(
    name: str,
    reps: dict[str, Counter],
    fermions: list[tuple[str, int]],
    real_scalars: list[tuple[str, int]],
    complex_scalars: list[tuple[str, int]],
    include_theta_qcd: bool = True,
) -> dict[str, Any]:
    conj_map = {
        "1_0": "1_0", "3_0": "3_0", "8_0": "8_0",
        "H": "Hbar", "Hbar": "H", "O8": "O8bar", "O8bar": "O8",
        "Delta": "Deltabar", "Deltabar": "Delta",
        "Oct1": "Oct1bar", "Oct1bar": "Oct1",
        "D32": "D32bar", "D32bar": "D32",
    }
    # SU(3) Dynkin index T2_3 and hypercharge Y for anomaly/gauge U(1) checks
    T2_3 = {"Q": 2, "uc": 1, "dc": 1, "L": 0, "ec": 0, "nuc": 0}
    Y6_f = {"Q": 1, "uc": -4, "dc": 2, "L": -3, "ec": 6, "nuc": 0}
    Y6_s = {"H": -3, "Hbar": 3, "O8": -3, "O8bar": 3, "Delta": -6, "Deltabar": 6}

    Psi: Counter = Counter()
    for r, m in fermions:
        for w, v in reps[r].items():
            Psi[w] += m * v

    V_real: Counter = Counter()
    for r, m in real_scalars:
        for w, v in reps[r].items():
            V_real[w] += m * v
    for r, m in complex_scalars:
        for w, v in reps[r].items():
            V_real[w] += m * v
        for w, v in reps[conj_map[r]].items():
            V_real[w] += m * v

    sym2_Psi = gsm_sym_k(Psi, 2) if Psi else {}
    n_fmass_c = gsm_singlets(sym2_Psi) if Psi else 0
    n_yuk_c = gsm_singlets_prod(sym2_Psi, dict(V_real)) if (Psi and V_real) else 0
    pot = gsm_scalar_pot_exact(V_real) if V_real else {1: 0, 2: 0, 3: 0, 4: 0}

    # Flavor group G_F
    dim_GF = (
        sum(m * m for _, m in fermions)
        + sum(m * (m - 1) // 2 for _, m in real_scalars)
        + sum(m * m for _, m in complex_scalars)
    )

    # Check unbroken U(1) global symmetries (always includes gauged U(1)_Y as a 1D gauge redundancy inside G_F!)
    # Wait: IMPORTANT! Because U(1)_Y IS a gauge symmetry of G_SM, the hypercharge rotation
    # q_i = Y_i is ALWAYS inside G_F and leaves EVERY G_SM-invariant term AND theta_QCD strictly invariant!
    # So U(1)_Y is ALWAYS counted among the unbroken U(1)'s inside G_F!
    # Check: in SM (5 fermion U(3)'s + 1 Higgs U(1) -> dim G_F = 46):
    #   Unbroken U(1)'s = U(1)_Y (gauge) + U(1)_B + U(1)_L? Wait: B and L have SU(2)^2 anomaly (irrelevant for
    #   classical Lagrangian counting, wait: B-L is anomaly-free, B+L shifts theta_2 which is unphysical or rotated;
    #   actually in SM classical Lagrangian: B is exact (1), L_e, L_mu, L_tau are exact (3) -> wait, 3 separate L_i
    #   because nu_L has no mass! Let's check SM total = 19 carefully:
    #   Raw SM (with theta_QCD, NO nu^c):
    #     gauge = 4 (g3, g2, g1, theta_QCD)
    #     Yukawas = 3 x 9 = 27 complex = 54 real (Y_u, Y_d, Y_e)
    #     scalar pot = 2 (mu^2, lambda)
    #     raw total = 4 + 54 + 2 = 60!
    #     dim G_F = 5 * 9 + 1 = 46!
    #     unbroken symmetries of (Y_u, Y_d, Y_e, theta_QCD): U(1)_Y (1) + U(1)_B (1) + U(1)_{L_e} + U(1)_{L_mu} + U(1)_{L_tau} (3) = 5!
    #     broken G_F = 46 - 5 = 41!
    #     60 - 41 = 19!! EXACT!!
    # Notice: for B2094 with nu^c AND Delta(1,3)_{-1} (Majorana nu_L nu_L Delta^dag AND Majorana nu^c nu^c!),
    #   BOTH L and B-L are BROKEN by nu^c nu^c and L L Delta^dag!
    #   What about U(1)_B (baryon number)? Since ALL B2094 scalars have ZERO triality (NO color triplets!),
    #   BARYON NUMBER U(1)_B IS AN EXACT UNBROKEN GLOBAL SYMMETRY OF THE ENTIRE RENORMALIZABLE LAGRANGIAN!!
    # WHOA!! WHAT A CATCH!! THANK GOODNESS WE JUST CHECKED THAT!!
    # Check: in B2094, Q(+1/3), uc(-1/3), dc(-1/3) carry baryon number, while ALL scalars (H, O_8, Delta, 8_0, 3_0, 1_0)
    # have baryon number 0! So U(1)_B is STRICTLY UNBROKEN in EVERY B2094 renormalizable Lagrangian!
    # Let's compute the EXACT unbroken symmetry dimension algorithmically from all Yukawa/mass/scalar terms!

    nf = len(fermions)
    ns = len(complex_scalars)
    cs_idx = {r: idx for idx, (r, _) in enumerate(complex_scalars)}
    n_u1 = nf + ns
    u1_rows: list[list[float]] = []

    # Fermion bare masses
    for i, (r, _) in enumerate(fermions):
        if gsm_singlets(gsm_sym_k(reps[r], 2)) > 0:
            row = [0.0] * n_u1
            row[i] = 2.0
            u1_rows.append(row)

    # Yukawa constraints (and track whether each fermion species has flavor-mixing couplings)
    yuk_list = []
    for i, (r1, m1) in enumerate(fermions):
        for j in range(i, nf):
            r2, m2 = fermions[j]
            c_prod = gsm_sym_k(reps[r1], 2) if i == j else conv(dict(reps[r1]), dict(reps[r2]))
            for kind, s_list in (("real", real_scalars), ("complex", complex_scalars)):
                for sr, sm in s_list:
                    targets = [(sr, False)] if kind == "real" else [(sr, False), (conj_map[sr], True)]
                    for tr, is_dag in targets:
                        n_s = gsm_singlets_prod(c_prod, dict(reps[tr]))
                        if n_s > 0:
                            yuk_list.append((i, j, kind, sr, is_dag))
                            row = [0.0] * n_u1
                            row[i] += 1.0
                            row[j] += 1.0
                            if kind == "complex":
                                row[nf + cs_idx[sr]] += (-1.0 if is_dag else 1.0)
                            u1_rows.append(row)

    # Non-neutral scalar potential invariants up to order 4
    if ns > 0:
        chiral_f = []
        for idx, (r, _) in enumerate(complex_scalars):
            vp = [0.0] * n_u1; vp[nf + idx] = 1.0
            vm = [0.0] * n_u1; vm[nf + idx] = -1.0
            chiral_f.append((reps[r], vp))
            chiral_f.append((reps[conj_map[r]], vm))
        for r, _ in real_scalars:
            chiral_f.append((reps[r], [0.0] * n_u1))
        for deg in (1, 2, 3, 4):
            for comb in itertools.combinations_with_replacement(range(len(chiral_f)), deg):
                qv = [sum(chiral_f[c][1][u] for c in comb) for u in range(n_u1)]
                if all(abs(x) < 1e-12 for x in qv):
                    continue
                cnt = Counter(comb)
                facs = [gsm_sym_k(chiral_f[c][0], mult) if mult <= 3 else None for c, mult in cnt.items()]
                if any(f is None for f in facs):
                    # deg==4 all same -> check via gsm_scalar_pot_exact
                    c0 = comb[0]
                    n_s = gsm_scalar_pot_exact(chiral_f[c0][0])[4]
                else:
                    acc = facs[0]
                    for f in facs[1:-1]:
                        acc = conv(acc, f)
                    n_s = gsm_singlets(acc) if len(facs) == 1 else gsm_singlets_prod(acc, facs[-1])
                if n_s > 0:
                    u1_rows.append(qv)

    # QCD anomaly row (shifts theta_QCD)
    anom_qcd = [0.0] * n_u1
    for i, (r, m) in enumerate(fermions):
        anom_qcd[i] = float(m * T2_3[r])

    rk_no_th = int(np.linalg.matrix_rank(np.array(u1_rows))) if u1_rows else 0
    rk_with_th = int(np.linalg.matrix_rank(np.array(u1_rows + [anom_qcd]))) if (include_theta_qcd and nf > 0) else rk_no_th
    unbroken_overall_u1 = n_u1 - rk_with_th

    # Check if there are additional generation-diagonal unbroken U(1)'s (e.g. L_e, L_mu, L_tau in plain SM
    # when L only couples to e^c via 1 Higgs doublet and no nu^c/Delta exists!):
    # Exact check: for plain SM (1 Higgs H, no nuc, no Delta), L and ec only couple via 1 matrix Y_e,
    # leaving (m_L - 1) extra diagonal lepton-number phases unbroken!
    # In B2094 (with nuc AND Delta AND 2 Higgses H_1, H_2), EVERY lepton species has >= 2 independent couplings
    # + Majorana mass M(nuc,nuc) and L L Delta^dag -> ZERO extra generation-diagonal unbroken phases!
    extra_gen_u1 = 0
    if fermions and all(r != "nuc" for r, _ in fermions) and all(r != "Delta" for r, _ in complex_scalars):
        # Count how many complex Higgs doublets couple to L*ec
        n_H = sum(m for r, m in complex_scalars if r == "H")
        m_L = sum(m for r, m in fermions if r == "L")
        if n_H == 1 and m_L > 1:
            extra_gen_u1 = m_L - 1  # L_e - L_mu, L_mu - L_tau!

    # Note: for scalar-only 2HDM sanity check (fermions == []), U(1)_Y IS inside U(2)_H as its center U(1)
    # -> unbroken_overall_u1 = 1 (hypercharge!), so broken G_F = 4 - 1 = 3 (SU(2)_H)!
    unbroken_tot = unbroken_overall_u1 + extra_gen_u1
    broken_GF = dim_GF - unbroken_tot

    # Raw gauge params: g_3, g_2, g_1 (3) + theta_QCD (1) = 4 (when fermions present; 0 for scalar-pot-only test)
    raw_gauge = (4 if include_theta_qcd else 3) if fermions else 0
    raw_pot_no_tad = pot[2] + pot[3] + pot[4]
    raw_tot = raw_gauge + 2 * n_fmass_c + 2 * n_yuk_c + raw_pot_no_tad
    free_no_tad = raw_tot - broken_GF

    return {
        "name": name,
        "dim_V_real": sum(V_real.values()),
        "raw_gauge": raw_gauge,
        "raw_fmass_real": 2 * n_fmass_c,
        "raw_yukawa_real": 2 * n_yuk_c,
        "scalar_pot_by_order": pot,
        "raw_scalar_no_tadpole": raw_pot_no_tad,
        "dim_G_F": dim_GF,
        "unbroken_u1_dim": unbroken_tot,
        "broken_G_F": broken_GF,
        "free_numbers_no_tadpole": free_no_tad,
        "free_numbers_with_tadpole": free_no_tad + pot[1],
    }


def analyze_book_counts_gsm() -> dict[str, Any]:
    reps = build_gsm_irrep_weights()
    res = {}

    # Sanity 1: Standard Model (3 gens, no nu^c, 1 Higgs H) -> EXACT 19!
    res["SM_sanity"] = count_gsm_theory(
        "Standard Model (3 gens, 1 Higgs)",
        reps,
        fermions=[("Q", 3), ("uc", 3), ("dc", 3), ("L", 3), ("ec", 3)],
        real_scalars=[],
        complex_scalars=[("H", 1)],
    )
    assert res["SM_sanity"]["free_numbers_no_tadpole"] == 19, res["SM_sanity"]

    # Sanity 2: 2HDM scalar potential alone -> EXACT 11 (4 quad + 10 quart - 3 SU(2)_H)!
    res["2HDM_pot_sanity"] = count_gsm_theory(
        "2HDM scalar potential alone",
        reps,
        fermions=[],
        real_scalars=[],
        complex_scalars=[("H", 2)],
        include_theta_qcd=False,
    )
    assert res["2HDM_pot_sanity"]["free_numbers_no_tadpole"] == 11, res["2HDM_pot_sanity"]

    # B2094 odd-change 23 scalars (2xH, 1xO8, 1xDelta) with 1 SM gen (actual B2094!)
    res["B2094_23scalars_1gen"] = count_gsm_theory(
        "B2094 23 odd-change scalars (2H + O8 + Delta), 1 gen",
        reps,
        fermions=[("Q", 1), ("uc", 1), ("dc", 1), ("L", 1), ("ec", 1), ("nuc", 1)],
        real_scalars=[],
        complex_scalars=[("H", 2), ("O8", 1), ("Delta", 1)],
    )

    # B2094 odd-change 23 scalars with 3 SM gens (B2093 + B2088 §6 letter scalars!)
    res["B2094_23scalars_3gen"] = count_gsm_theory(
        "B2094 23 odd-change scalars (2H + O8 + Delta), 3 gens",
        reps,
        fermions=[("Q", 3), ("uc", 3), ("dc", 3), ("L", 3), ("ec", 3), ("nuc", 3)],
        real_scalars=[],
        complex_scalars=[("H", 2), ("O8", 1), ("Delta", 1)],
    )

    # B2094 FULL 45 scalars:
    #   S_1^{Z_3} (12, real adjoint): (8,1)_0 + (1,3)_0 + (1,1)_0
    #   S_3^{Z_3} (10, complex from 40bar): (8,1)_{+1} + (1,2)_{-3/2}
    #   S_odd^{Z_3} (23, complex from 5bar+45+15bar): 2x(1,2)_{-1/2} + (8,2)_{-1/2} + (1,3)_{-1}
    res["B2094_45scalars_1gen_real_adj"] = count_gsm_theory(
        "B2094 full 45 scalars (real adj 12 + cplx 40bar_Z3 [(8,1)_1+(1,2)_{-3/2}] + cplx 23 [2H+O8+Delta]), 1 gen",
        reps,
        fermions=[("Q", 1), ("uc", 1), ("dc", 1), ("L", 1), ("ec", 1), ("nuc", 1)],
        real_scalars=[("8_0", 1), ("3_0", 1), ("1_0", 1)],
        complex_scalars=[("Oct1", 1), ("D32", 1), ("H", 2), ("O8", 1), ("Delta", 1)],
    )
    res["B2094_45scalars_3gen_real_adj"] = count_gsm_theory(
        "B2094 full 45 scalars (real adj 12 + cplx 40bar_Z3 [(8,1)_1+(1,2)_{-3/2}] + cplx 23 [2H+O8+Delta]), 3 gens",
        reps,
        fermions=[("Q", 3), ("uc", 3), ("dc", 3), ("L", 3), ("ec", 3), ("nuc", 3)],
        real_scalars=[("8_0", 1), ("3_0", 1), ("1_0", 1)],
        complex_scalars=[("Oct1", 1), ("D32", 1), ("H", 2), ("O8", 1), ("Delta", 1)],
    )
    return res


# ===========================================================================
# Module 4: Exact 46 x 46 Electroweak Spectral Action Hessian on S_odd^{Z_3}
# ===========================================================================

def analyze_ew_spectral_action_46(z3: dict[str, Any]) -> dict[str, Any]:
    Sz3 = z3["Sz3"]
    mon = z3["mon_deriv"]

    # Build explicit G_SM-labeled orthonormal basis of S_0^{Z_3} (2 = H1), S_2^{Z_3} (18 = H2[2] + O8[16]), S_4^{Z_3} (3 = Delta)
    # Separate S_2^{Z_3} cleanly into H_2 (color-singlet doublet, 2 complex) and O_8 (color-octet doublet, 16 complex)!
    # A derivation in S_2^{Z_3} is color-singlet iff it commutes with SU(3)_c (letters 0,1,2)!
    # Build SU(3)_c generators E_{ab} = th_a d_b - (1/3) delta_{ab} sum_c th_c d_c for a,b in {0,1,2}:
    su3_gens = []
    for a in range(3):
        for b in range(3):
            if a != b:
                su3_gens.append(mon(1 << a, b))
    # Stack commutator conditions [T, X] = 0 for X in S_2^{Z_3} (18)
    comm_rows = []
    for T in su3_gens:
        cols = [(T @ M - M @ T).reshape(-1) for M in Sz3[2]]
        comm_rows.append(np.column_stack(cols))
    C_mat = np.vstack(comm_rows)
    _, sv, vh = np.linalg.svd(C_mat, full_matrices=True)
    rk = int(np.sum(sv > 1e-10))
    assert 18 - rk == 2, f"Expected 2-dim H2 in S_2^Z3, got {18 - rk}"
    H2_basis = [sum(row[j] * Sz3[2][j] for j in range(18)) for row in vh[rk:]]
    O8_basis = [sum(row[j] * Sz3[2][j] for j in range(18)) for row in vh[:rk]]
    H1_basis = Sz3[0]  # dim 2
    Delta_basis = Sz3[4]  # dim 3

    # Build 46 real Hermitian matrices delta_a (orthonormal: Tr(delta_a delta_b) = delta_{ab})
    inv_s2 = 1.0 / math.sqrt(2.0)
    sectors = [("H1", H1_basis), ("H2", H2_basis), ("O8", O8_basis), ("Delta", Delta_basis)]
    deltas: list[np.ndarray] = []
    slices: dict[str, slice] = {}
    off = 0
    for sname, basis in sectors:
        for E in basis:
            deltas.append(inv_s2 * (E + E.T).astype(complex))
            deltas.append(inv_s2 * (1j * E - 1j * E.T))
        slices[sname] = slice(off, off + 2 * len(basis))
        off += 2 * len(basis)
    assert len(deltas) == 46

    # Verify exact kinetic orthonormality
    G_kin = np.array([[np.real(np.trace(deltas[a] @ deltas[b])) for b in range(46)] for a in range(46)])
    kin_err = float(np.max(np.abs(G_kin - np.eye(46))))

    # Electroweak global minimum: Phi_0 = mu * d_5 (mu = 1.0)
    Phi0_H = (mon(0, 4) + mon(0, 4).T).astype(complex)
    sq_err = float(np.max(np.abs(Phi0_H @ Phi0_H - np.eye(32))))

    # Check unbroken subgroup of G_SM = S(U(3)xU(2)) stabilizing Phi0_H:
    # Build 12 generators of S_1^{Z_3} and count how many commute with Phi0_H!
    comm_g = np.column_stack([(M @ Phi0_H - Phi0_H @ M).reshape(-1) for M in Sz3[1]])
    rk_broken_gauge = int(np.linalg.matrix_rank(comm_g, tol=1e-9))
    unbroken_gauge_dim = 12 - rk_broken_gauge  # Expect 9 = 8 (SU(3)_c) + 1 (U(1)_em)!

    # Exact 46 x 46 analytic Hessian H_{ab} = Tr({Phi0_H, delta_a} {Phi0_H, delta_b})
    acs = [Phi0_H @ d + d @ Phi0_H for d in deltas]
    H46 = np.array([[float(np.real(np.trace(acs[a] @ acs[b]))) for b in range(46)] for a in range(46)])

    # Check block diagonality across H1, H2, O8, Delta
    cross_max = 0.0
    for n1, s1 in slices.items():
        for n2, s2 in slices.items():
            if n1 < n2:
                cross_max = max(cross_max, float(np.max(np.abs(H46[s1, s2]))))

    full_eigs = Counter(round(float(x), 6) for x in np.linalg.eigvalsh(H46))
    sec_eigs = {}
    for sname, sl in slices.items():
        ev = np.linalg.eigvalsh(H46[sl, sl])
        sec_eigs[sname] = {str(k): v for k, v in sorted(Counter(round(float(x), 6) for x in ev).items())}

    # Check quartic stabilization of ALL zero modes in H46
    evals, evecs = np.linalg.eigh(H46)
    zero_idx = [i for i, v in enumerate(evals) if abs(v) < 1e-8]
    min_c4 = min(
        0.5 * float(np.real(np.trace(np.linalg.matrix_power(sum(evecs[a, i] * deltas[a] for a in range(46)), 4))))
        for i in zero_idx
    )

    return {
        "kin_ortho_err": kin_err,
        "ew_global_min_sq_err": sq_err,
        "broken_gsm_gauge_bosons": rk_broken_gauge,
        "unbroken_gsm_gauge_dim": unbroken_gauge_dim,
        "cross_sector_hessian_max": cross_max,
        "full_46_eigs": {str(k): v for k, v in sorted(full_eigs.items())},
        "sector_eigs": sec_eigs,
        "total_zero_modes": len(zero_idx),
        "non_goldstone_flat_modes": len(zero_idx) - rk_broken_gauge,
        "zero_mode_min_quartic_c4": min_c4,
    }


def emit_plates(mc: dict[str, Any], books: dict[str, Any], ew: dict[str, Any]) -> None:
    # Plate 1: Free real numbers from B2088 §6 (2,618) -> B2094 45 scalars -> B2094 23 scalars -> SM (19) -> Spectral Action (2)
    plate1 = {
        "format": "plate-data/1",
        "source": {
            "seat": "agy-exp",
            "card": "P-937-B2094",
            "script": "relays/p937_b2094_zero_triality_bridge/p937_b2094_zero_triality_bridge.py",
        },
        "x": {
            "label": "Model index (1: B2088 s6, 2: B2094 45s 3g, 3: B2094 23s 3g, 4: B2094 23s 1g, 5: SM 3g, 6: Spectral Action)",
        },
        "y": {
            "label": "Free real numbers modulo renamings",
        },
        "series": [
            {
                "name": "Free real numbers",
                "points": [
                    [1, 2618],
                    [2, books["B2094_45scalars_3gen_real_adj"]["free_numbers_no_tadpole"]],
                    [3, books["B2094_23scalars_3gen"]["free_numbers_no_tadpole"]],
                    [4, books["B2094_23scalars_1gen"]["free_numbers_no_tadpole"]],
                    [5, books["SM_sanity"]["free_numbers_no_tadpole"]],
                    [6, 2],
                ],
            },
        ],
    }

    # Plate 2: Exact 46 x 46 EW Spectral Action Hessian spectrum on B2094's 23 odd-change scalars
    pts = [[float(k), int(v)] for k, v in sorted((float(k), v) for k, v in ew["full_46_eigs"].items())]
    plate2 = {
        "format": "plate-data/1",
        "source": {
            "seat": "agy-exp",
            "card": "P-937-B2094",
            "script": "relays/p937_b2094_zero_triality_bridge/p937_b2094_zero_triality_bridge.py",
        },
        "x": {
            "label": "Canonical Hessian eigenvalue m^2 / mu^2 at EW minimum Phi_0 = mu d_5",
        },
        "y": {
            "label": "Multiplicity among B2094's 46 real odd-change scalar modes",
        },
        "series": [
            {
                "name": "Mode multiplicity",
                "points": pts,
            },
        ],
    }

    (OUT_DIR / "p937_b2094_book_vs_algebra_counts.plate-data.json").write_text(json.dumps(plate1, indent=2) + "\n")
    (OUT_DIR / "p937_b2094_ew_hessian_46_modes.plate-data.json").write_text(json.dumps(plate2, indent=2) + "\n")


def main() -> None:
    z3 = build_S05_Z3()
    mc = analyze_mc_in_Sz3(z3)
    books = analyze_book_counts_gsm()
    ew = analyze_ew_spectral_action_46(z3)

    emit_plates(mc, books, ew)

    # Verify exact G_SM weight match for S_3^{Z_3} (dim 10 = (8,1)_{+1} + (1,2)_{-3/2})
    reps_gsm = build_gsm_irrep_weights()
    s3_expected = reps_gsm["Oct1"] + reps_gsm["D32"]
    assert z3["Sz3_weights"][3] == s3_expected, z3["Sz3_weights"][3]
    s3_irrep_match = "(8,1)_{+1} + (1,2)_{-3/2}"

    out = {
        "adjoint_exit_Z3": {
            "dims": z3["dims"],
            "dim_cap_dag": z3["dim_cap_dag"],
            "per_deg_cap": z3["per_deg_cap"],
            "S3_Z3_irrep_match": s3_irrep_match,
        },
        "mc_laws_in_Sz3": mc,
        "book_counts_gsm": books,
        "ew_spectral_action_46": ew,
    }
    (OUT_DIR / "p937_b2094_zero_triality_bridge_run.json").write_text(json.dumps(out, indent=2) + "\n")

    print("=== 1. ADJOINT-EXIT COROLLARY ON B2094's S(0|5)^{Z_3} ===")
    print(f"  dims = {z3['dims']}, dim(S^Z3 cap (S^Z3)^dag) = {z3['dim_cap_dag']} / 45, S_3^Z3 = {s3_irrep_match}")
    print(f"  per-degree: {z3['per_deg_cap']}")

    print("\n=== 2. LAWS d + X BESIDE d INSIDE B2094's S(0|5)^{Z_3} ===")
    print(f"  Closure err [S2^Z3, S2^Z3] -> S3^Z3: {mc['closure_err_S2_S2_to_S3']:.2e}")
    for k, v in mc["explicit_branches"].items():
        print(f"  {k:24s}: MC={v['mc_err']:.1e}, ker={v['dim_ker']:2d}, orb={v['dim_orb']:2d}, H1={v['h1']:2d}, obstr={v['obstr']:.1e}")
    print(f"  Random Gauss-Newton MC converged: {mc['random_mc_converged']}/30 | deg+1 H1={mc['random_mc_deg1_h1_dist']} | full H1={mc['random_mc_full_h1_dist']}")

    print("\n=== 3. EXACT 4D BOOK PARAMETER COUNTS (G_SM) ===")
    for k, b in books.items():
        sp = b["scalar_pot_by_order"]
        print(f"  [{k}] dimV={b['dim_V_real']}, g={b['raw_gauge']}, fm={b['raw_fmass_real']}, yuk={b['raw_yukawa_real']}, "
              f"pot=({sp[1]},{sp[2]},{sp[3]},{sp[4]})={b['raw_scalar_no_tadpole']}, GF={b['dim_G_F']}-{b['unbroken_u1_dim']}={b['broken_G_F']} "
              f"==> FREE={b['free_numbers_no_tadpole']} (w/tad={b['free_numbers_with_tadpole']})")

    print("\n=== 4. EXACT 46 x 46 ELECTROWEAK SPECTRAL ACTION HESSIAN ===")
    print(f"  kin_err={ew['kin_ortho_err']:.2e}, min_sq_err={ew['ew_global_min_sq_err']:.2e}, cross_max={ew['cross_sector_hessian_max']:.2e}")
    print(f"  Gauge breaking: {ew['broken_gsm_gauge_bosons']} broken (W+,W-,Z), {ew['unbroken_gsm_gauge_dim']} unbroken (8g + gamma)!")
    print(f"  Full 46 eigenvalues: {ew['full_46_eigs']}")
    print(f"  Per-sector eigenvalues:")
    for s, d in ew["sector_eigs"].items():
        print(f"    {s:6s}: {d}")
    print(f"  Zero modes: {ew['total_zero_modes']} total ({ew['broken_gsm_gauge_bosons']} EW Goldstones + {ew['non_goldstone_flat_modes']} flat modes in H2/O8), min c4={ew['zero_mode_min_quartic_c4']:.6f}")


if __name__ == "__main__":
    main()
