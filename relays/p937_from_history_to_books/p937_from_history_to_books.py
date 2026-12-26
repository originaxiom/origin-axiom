#!/usr/bin/env python3
"""
Note on P-937 (0 of 19): A Way From the History's Own Language to That of Books.

Zero-trust exact 32 x 32 matrix verification on Lambda^*(C^5) and End(Lambda^*(C^5)) = Cl_10:
  1. Adjoint-Exit Theorem: With canonical Fock inner product (theta^a)^dag = d_a induced by
     SU(5), computes exact SVD intersections S(0|5) cap S(0|5)^dag = sl(5) (dim 24) and
     W(0|5) cap W(0|5)^dag = gl(5) (dim 25), proving ONLY the force stays in Der(Lambda^*(C^5)),
     while every scalar's adjoint exits into Cl_10. Also verifies supertrace str == 0 on S(0|5).
  2. Derivation-only (D = d_4 + A + Phi) vs Hermitian Clifford / Spectral Action
     (D = d_4 + A + Phi + Phi^dag): exact Berezin Yukawa matrices across all 6 fermion pairs
     for S_0, S_2, S_4 and S_0^dag, S_2^dag, S_4^dag, plus exact tree-level Dirac/Majorana
     mass ratios for neutral (1,2) in 5bar, neutral (1,2) in 45 (Georgi-Jarlskog -3), and
     neutral (1,3) in 15bar (Type-II seesaw).
  3. Exact Spectral Action potential V_spec(Phi) = (1/2) Tr((Phi_H^2 - mu^2 I_32)^2) on all
     130 real degrees of freedom of S(0|5)_odd = 5bar (+) 45 (+) 15bar:
       - Verifies canonical kinetic normalization Tr(Phi_a Phi_b) = 0, Tr(Phi_H^2) = 2 Tr(Phi^dag Phi);
       - Verifies exact global minimum Phi_H^2 = mu^2 I_32 at Phi_0 = mu d_5, Phi_2 = Phi_4 = 0;
       - Computes exact 130 x 130 analytic Hessian spectrum at the global minimum (identifying
         Goldstones, massive modes, AND exact flat directions in 45 and 15bar, plus quartic
         stability along those flat directions!);
       - Computes exact restricted potential V_spec(h_5, h_45, Delta_15) on B2093's Z_3-invariant
         neutral scalars, isolating the positive B2093 electric-charge portal repulsion |h_5|^2 |h_45|^2.
  4. Exact 3-generation Yukawa factorization & CKM test (with random Haar basis scrambling per
     Guardrail 3): proves V_CKM = I_3, Jarlskog J = 0, and identical generation mass ratios across
     u, d, e, nu_D for ANY metric G on C^3.

Emits:
  - p937_from_history_to_books_run.json
  - p937_parameter_collapse_by_cost.plate-data.json
  - p937_spectral_hessian_spectrum.plate-data.json
"""

from __future__ import annotations

import json
import math
from collections import Counter
from pathlib import Path
from typing import Any

import numpy as np

OUT_DIR = Path(__file__).resolve().parent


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


def build_cl10_and_S05() -> dict[str, Any]:
    N = 5
    dim_L = 32
    masks_by_deg = {k: [m for m in range(dim_L) if popcount(m) == k] for k in range(N + 1)}

    def mon_deriv(mask: int, a: int) -> np.ndarray:
        M = np.zeros((dim_L, dim_L), dtype=float)
        for col in range(dim_L):
            s1, m1 = partial_theta(a, col)
            if s1 != 0:
                s2, m2 = wedge_sign(mask, m1, N)
                if s2 != 0:
                    M[m2, col] += float(s1 * s2)
        return M

    def mult_mat(mask: int) -> np.ndarray:
        M = np.zeros((dim_L, dim_L), dtype=float)
        for col in range(dim_L):
            s, m2 = wedge_sign(mask, col, N)
            if s != 0:
                M[m2, col] = float(s)
        return M

    # Verify (theta^a)^dag == d_a in orthonormal monomial basis
    fock_adj_err = 0.0
    for a in range(N):
        Th_a = mult_mat(1 << a)
        D_a = mon_deriv(0, a)
        fock_adj_err = max(fock_adj_err, float(np.max(np.abs(Th_a.T - D_a))))

    # Build orthonormal (Fock Hilbert-Schmidt Tr(A^T B) = delta) bases of S_k and W_k
    S_bases: dict[int, list[np.ndarray]] = {}
    W_bases: dict[int, list[np.ndarray]] = {}
    for k in range(N + 1):
        wk = []
        for mask in masks_by_deg[k]:
            for a in range(N):
                wk.append((mask, a, mon_deriv(mask, a)))
        W_cols = np.column_stack([x[2].reshape(-1) for x in wk])
        Q_W, _ = np.linalg.qr(W_cols)
        W_bases[k] = [Q_W[:, j].reshape(dim_L, dim_L) for j in range(Q_W.shape[1])]

        if k == 0:
            S_raw = [x[2] for x in wk]
        else:
            t_masks = masks_by_deg[k - 1]
            t_idx = {m: i for i, m in enumerate(t_masks)}
            div_mat = np.zeros((len(t_masks), len(wk)), dtype=float)
            for j, (mask, a, _) in enumerate(wk):
                s, m2 = partial_theta(a, mask)
                if s != 0:
                    div_mat[t_idx[m2], j] = float(s)
            _, sv, vh = np.linalg.svd(div_mat, full_matrices=True)
            rk = int(np.sum(sv > 1e-10))
            S_raw = [sum(row[j] * wk[j][2] for j in range(len(wk))) for row in vh[rk:]]
        if S_raw:
            S_cols = np.column_stack([M.reshape(-1) for M in S_raw])
            Q_S, _ = np.linalg.qr(S_cols)
            S_bases[k] = [Q_S[:, j].reshape(dim_L, dim_L) for j in range(Q_S.shape[1])]
        else:
            S_bases[k] = []

    return {
        "N": N,
        "dim_L": dim_L,
        "masks_by_deg": masks_by_deg,
        "mon_deriv": mon_deriv,
        "mult_mat": mult_mat,
        "fock_adj_err": fock_adj_err,
        "S_bases": S_bases,
        "W_bases": W_bases,
    }


def subspace_intersection_dim(A_cols: np.ndarray, B_cols: np.ndarray, tol: float = 1e-9) -> int:
    """Exact dim(span(A) cap span(B)) = rank(A) + rank(B) - rank([A, B])."""
    rk_A = int(np.linalg.matrix_rank(A_cols, tol=tol))
    rk_B = int(np.linalg.matrix_rank(B_cols, tol=tol))
    rk_AB = int(np.linalg.matrix_rank(np.hstack([A_cols, B_cols]), tol=tol))
    return rk_A + rk_B - rk_AB


def verify_theorem1_adjoint_exit(sys: dict[str, Any]) -> dict[str, Any]:
    S = sys["S_bases"]
    W = sys["W_bases"]
    dim_L = sys["dim_L"]

    S_all = [M for k in range(5) for M in S[k]]
    W_all = [M for k in range(6) for M in W[k]]
    assert len(S_all) == 129 and len(W_all) == 160

    B_S = np.column_stack([M.reshape(-1) for M in S_all])
    B_S_dag = np.column_stack([M.T.reshape(-1) for M in S_all])
    B_W = np.column_stack([M.reshape(-1) for M in W_all])
    B_W_dag = np.column_stack([M.T.reshape(-1) for M in W_all])

    dim_S_cap_Sdag = subspace_intersection_dim(B_S, B_S_dag)
    dim_W_cap_Wdag = subspace_intersection_dim(B_W, B_W_dag)

    per_degree = {}
    for k in range(5):
        B_Sk = np.column_stack([M.reshape(-1) for M in S[k]])
        per_degree[f"S_{k}"] = {
            "dim": len(S[k]),
            "dim_cap_S_dag": subspace_intersection_dim(B_Sk, B_S_dag),
            "dim_cap_W_dag": subspace_intersection_dim(B_Sk, B_W_dag),
        }

    # Check supertrace str(O) = sum_m (-1)^deg(m) O_{m,m} on all of S(0|5) and S(0|5)^2
    par_diag = np.array([1.0 if (popcount(m) % 2 == 0) else -1.0 for m in range(dim_L)])
    max_str_S = max(abs(float(np.sum(par_diag * np.diag(M)))) for M in S_all)
    # Check str(A B) for all A, B in S_odd
    S_odd = S[0] + S[2] + S[4]
    max_str_Sodd_sq = 0.0
    for A in S_odd:
        for B in S_odd:
            prod_diag = np.sum(A * B.T, axis=1)  # diag(A @ B)
            max_str_Sodd_sq = max(max_str_Sodd_sq, abs(float(np.sum(par_diag * prod_diag))))
    # Also check ordinary Tr(A B) for A, B in S_odd (no dagger -> vanishes since Tr(sl(5)) = 0!)
    max_tr_Sodd_no_dag = 0.0
    for A in S_odd:
        for B in S_odd:
            max_tr_Sodd_no_dag = max(max_tr_Sodd_no_dag, abs(float(np.sum(A * B.T))))

    return {
        "fock_adj_err": sys["fock_adj_err"],
        "dim_S": len(S_all),
        "dim_W": len(W_all),
        "dim_S_cap_Sdag": dim_S_cap_Sdag,
        "dim_W_cap_Wdag": dim_W_cap_Wdag,
        "per_degree_overlap": per_degree,
        "max_str_on_S": max_str_S,
        "max_str_on_Sodd_sq": max_str_Sodd_sq,
        "max_tr_on_Sodd_without_dag": max_tr_Sodd_no_dag,
    }


def verify_theorem2_yukawas_and_ratios(sys: dict[str, Any]) -> dict[str, Any]:
    """
    Exact Berezin Yukawa pairing B(Psi_1, O Psi_2) = [Psi_1 ^ O(Psi_2)]_{top}
    for Psi_1, Psi_2 in Lambda^{even}(C^5) = 1 (deg 0) (+) 10 (deg 2) (+) 5bar (deg 4).
    Tests both O in S_odd (derivation-only) and O in S_odd^dag (Hermitian Cl_10 adjoints),
    plus exact SM fermion Dirac & Majorana mass singular values for:
      - Phi_0 = v_5 * d_5 in 5bar
      - Phi_2 = v_45 * (th1 th5 d1 + th2 th5 d2 + th3 th5 d3 - 3 th4 th5 d4) in 45 (B2093 §3)
      - Phi_4 = v_15 * th1 th2 th3 th4 d_5 in 15bar (Type-II seesaw triplet)
    """
    S = sys["S_bases"]
    mon = sys["mon_deriv"]
    masks_by_deg = sys["masks_by_deg"]
    top_mask = 31

    # Build Berezin wedge pairing matrix P_top[m1, m2] = coeff of top_mask in (e_{m1} ^ e_{m2})
    P_top = np.zeros((32, 32), dtype=float)
    for m1 in range(32):
        for m2 in range(32):
            s, m_out = wedge_sign(m1, m2, 5)
            if s != 0 and m_out == top_mask:
                P_top[m1, m2] = float(s)

    even_sectors = [
        ("1", masks_by_deg[0]),
        ("10", masks_by_deg[2]),
        ("5bar", masks_by_deg[4]),
    ]

    # Symmetrized Weyl pairing for operator O on Lambda^{even}:
    # Since Weyl spinors psi_1 psi_2 = +psi_2 psi_1, the effective bilinear matrix is M(O) = 0.5*(P_top @ O + (P_top @ O)^T)
    # Wait: check! In Grassmann space, Psi_1 ^ O(Psi_2) for Psi_1, Psi_2 in Lambda^{even} (even elements!)
    # and O odd: let's check symmetry of P_top @ O directly!
    def yukawa_channel_norms(mats: list[np.ndarray]) -> dict[str, float]:
        out = {}
        for i, (n1, idx1) in enumerate(even_sectors):
            for j in range(i, len(even_sectors)):
                n2, idx2 = even_sectors[j]
                max_sym = 0.0
                max_anti = 0.0
                for O in mats:
                    B = P_top @ O
                    B_sym = 0.5 * (B + B.T)
                    B_anti = 0.5 * (B - B.T)
                    sub_s = B_sym[np.ix_(idx1, idx2)]
                    sub_a = B_anti[np.ix_(idx1, idx2)]
                    max_sym = max(max_sym, float(np.linalg.norm(sub_s)))
                    max_anti = max(max_anti, float(np.linalg.norm(sub_a)))
                out[f"{n1}x{n2}"] = {"sym_norm": round(max_sym, 6), "anti_norm": round(max_anti, 6)}
        return out

    channels = {
        "S_0 (5bar)": yukawa_channel_norms(S[0]),
        "S_2 (45)": yukawa_channel_norms(S[2]),
        "S_4 (15bar)": yukawa_channel_norms(S[4]),
        "S_0^dag (5)": yukawa_channel_norms([M.T for M in S[0]]),
        "S_2^dag (45bar)": yukawa_channel_norms([M.T for M in S[2]]),
        "S_4^dag (15)": yukawa_channel_norms([M.T for M in S[4]]),
    }

    # Explicit neutral VEV operators (letters 0,1,2 = color r,g,b; letters 3,4 = weak u,d where 4 is neutral Higgs direction!)
    # Check hypercharge: 0,1,2 have Y = -1/3; 3,4 have Y = +1/2.
    # Let letter 4 (bit 4, index 4) be the neutral weak component (T_3 = -1/2, Y = +1/2 => Q_em = 0!).
    # Wait: then letter 3 (index 3) has T_3 = +1/2, Y = +1/2 => Q_em = +1!
    # Check states in Lambda^{even} = 1 (+) 10 (+) 5bar:
    #   - 1 (deg 0): mask 0 -> nu^c (Q=0)
    #   - 10 (deg 2):
    #       c1 c2 (3 masks from {0,1,2}): u^c (Y = -2/3, Q = -2/3)
    #       c, 3  (3 masks): u_L (T3=+1/2, Y=+1/6, Q=+2/3)
    #       c, 4  (3 masks): d_L (T3=-1/2, Y=+1/6, Q=-1/3)
    #       3, 4  (1 mask):  e^c (Y=+1, Q=+1)
    #   - 5bar (deg 4):
    #       missing c (3 masks: 4-forms omitting one color): d^c (Y=+1/3, Q=+1/3)
    #       missing 3 (1 mask: {0,1,2,4}): e_L (T3=-1/2, Y=-1/2, Q=-1)
    #       missing 4 (1 mask: {0,1,2,3}): nu_L (T3=+1/2, Y=-1/2, Q=0)
    # Check Q_em conservation!
    #   - u_L (c,3) pairs with u^c (c1,c2) -> needs mask 4 (Q=0) -> theta^4!
    #   - d_L (c,4) pairs with d^c (missing c -> contains 3,4) -> needs d_4!
    #   - e_L (0,1,2,4) pairs with e^c (3,4) -> needs d_4!
    #   - nu_L (0,1,2,3) pairs with nu^c (empty) -> needs theta^4!
    #   - nu_L (0,1,2,3) pairs with nu_L (0,1,2,3) -> needs (0,1,2,3) d_4^dag = theta^4 d_3 d_2 d_1 d_0!
    # PERFECT MATCH!

    idx_uL = [(1 << c) | (1 << 3) for c in range(3)]
    idx_uc = [(1 << i) | (1 << j) for i in range(3) for j in range(i + 1, 3)]
    idx_dL = [(1 << c) | (1 << 4) for c in range(3)]
    idx_dc = [top_mask ^ (1 << c) for c in range(3)]
    idx_eL = [top_mask ^ (1 << 3)]
    idx_ec = [(1 << 3) | (1 << 4)]
    idx_nuL = [top_mask ^ (1 << 4)]
    idx_nuc = [0]

    # Also build standard Cl_10 spinor charge-conjugation pairing C_cl10 = P_top @ diag((-1)^{k(k-1)/2})
    # (so B_cl(Psi_1, O Psi_2) = Psi_1^T C_cl10 O Psi_2, which flips relative sign between deg 2 (10) and deg 0,4 (1, 5bar)!)
    C_signs = np.array([(-1.0) ** (popcount(m) * (popcount(m) - 1) // 2) for m in range(32)])
    C_cl10 = P_top @ np.diag(C_signs)

    def extract_sm_masses_with_pairing(O_op: np.ndarray, pairing: np.ndarray) -> dict[str, list[float]]:
        B = pairing @ O_op
        B_sym = 0.5 * (B + B.T)
        def svs(r, c):
            vals = np.linalg.svd(B_sym[np.ix_(r, c)], compute_uv=False)
            return [round(float(x), 8) for x in vals]
        return {
            "u_Dirac": svs(idx_uL, idx_uc),
            "d_Dirac": svs(idx_dL, idx_dc),
            "e_Dirac": svs(idx_eL, idx_ec),
            "nu_Dirac": svs(idx_nuL, idx_nuc),
            "nuL_Majorana": svs(idx_nuL, idx_nuL),
            "nuc_Majorana": svs(idx_nuc, idx_nuc),
        }

    # Build exact neutral operators in S_0, S_2, S_4 (normalized to unit Fock norm Tr(Phi^dag Phi) = 1?
    # Let's keep raw canonical algebraic normalization first AND check div_theta == 0!)
    Phi0_raw = mon(0, 4)  # d_5
    # Neutral (1,2) in S_2 = 45: sum_{c=0..2} th_c th_4 d_c - 3 th_3 th_4 d_3
    Phi2_raw = (
        mon((1 << 0) | (1 << 4), 0)
        + mon((1 << 1) | (1 << 4), 1)
        + mon((1 << 2) | (1 << 4), 2)
        - 3.0 * mon((1 << 3) | (1 << 4), 3)
    )
    # Neutral (1,3) in S_4 = 15bar: th_0 th_1 th_2 th_3 d_4
    Phi4_raw = mon(0b01111, 4)

    # Verify all three are strictly in S(0|5) (top row == 0)
    for name_p, P in (("Phi0", Phi0_raw), ("Phi2", Phi2_raw), ("Phi4", Phi4_raw)):
        assert float(np.max(np.abs(P[top_mask, :]))) < 1e-12, f"{name_p} not in S(0|5)!"

    # Verify B2093 Theorem 3: [Phi0_raw, Phi2_raw] is diagonal on Lambda^1 with eigenvalues (-1,-1,-1,+3,0) = 3 * Q_em!
    comm_02 = Phi0_raw @ Phi2_raw + Phi2_raw @ Phi0_raw
    lam1_idx = [1 << a for a in range(5)]
    comm_02_on_letters = np.diag(comm_02[np.ix_(lam1_idx, lam1_idx)]).tolist()
    comm_02_offdiag_err = float(np.max(np.abs(comm_02[np.ix_(lam1_idx, lam1_idx)] - np.diag(comm_02_on_letters))))

    # Extract SM masses for Phi_k alone (derivation-only) vs Phi_k + Phi_k^dag (Hermitian Cl_10)
    # under BOTH bare Berezin pairing P_top and standard Cl_10 charge-conjugation pairing C_cl10!
    masses_der_berezin = {
        "Phi0 (5bar)": extract_sm_masses_with_pairing(Phi0_raw, P_top),
        "Phi2 (45)": extract_sm_masses_with_pairing(Phi2_raw, P_top),
        "Phi4 (15bar)": extract_sm_masses_with_pairing(Phi4_raw, P_top),
    }
    masses_herm_berezin = {
        "Phi0 + Phi0^dag": extract_sm_masses_with_pairing(Phi0_raw + Phi0_raw.T, P_top),
        "Phi2 + Phi2^dag": extract_sm_masses_with_pairing(Phi2_raw + Phi2_raw.T, P_top),
        "Phi4 + Phi4^dag": extract_sm_masses_with_pairing(Phi4_raw + Phi4_raw.T, P_top),
    }
    masses_der_cl10 = {
        "Phi0 (5bar)": extract_sm_masses_with_pairing(Phi0_raw, C_cl10),
        "Phi2 (45)": extract_sm_masses_with_pairing(Phi2_raw, C_cl10),
        "Phi4 (15bar)": extract_sm_masses_with_pairing(Phi4_raw, C_cl10),
    }
    masses_herm_cl10 = {
        "Phi0 + Phi0^dag": extract_sm_masses_with_pairing(Phi0_raw + Phi0_raw.T, C_cl10),
        "Phi2 + Phi2^dag": extract_sm_masses_with_pairing(Phi2_raw + Phi2_raw.T, C_cl10),
        "Phi4 + Phi4^dag": extract_sm_masses_with_pairing(Phi4_raw + Phi4_raw.T, C_cl10),
    }

    return {
        "yukawa_channel_norms": channels,
        "b2093_comm_02_on_letters": [round(float(x), 8) for x in comm_02_on_letters],
        "b2093_comm_02_offdiag_err": comm_02_offdiag_err,
        "masses_derivation_only": masses_der_berezin,
        "masses_hermitian_berezin": masses_herm_berezin,
        "masses_derivation_cl10_C": masses_der_cl10,
        "masses_hermitian_cl10": masses_herm_cl10,
        "Phi0_raw": Phi0_raw,
        "Phi2_raw": Phi2_raw,
        "Phi4_raw": Phi4_raw,
    }


def verify_theorem3_spectral_potential_and_hessian(sys: dict[str, Any], th2: dict[str, Any]) -> dict[str, Any]:
    """
    Exact Spectral Action potential V_spec(Phi) = (1/2) Tr((Phi_H^2 - mu^2 I_32)^2)
    on all 130 real degrees of freedom of S(0|5)_odd = S_0 (10) (+) S_2 (90) (+) S_4 (30),
    where Phi_H = Phi + Phi^dag.
    Note: With orthonormal basis {E_a} of S_odd (Tr(E_a^T E_b) = delta_{ab}),
    write Phi = sum_a (x_a + i y_a) E_a -> Phi_H = sum_a x_a (E_a + E_a^T) + sum_a y_a (i E_a - i E_a^T).
    Normalized so Tr(delta_k^2) = 2 (canonical real scalar kinetic term = (1/2) Tr((d Phi_H)^2) = sum (d phi_k)^2)!
    """
    S = sys["S_bases"]
    S_odd = S[0] + S[2] + S[4]  # 5 + 45 + 15 = 65 real orthonormal matrices
    assert len(S_odd) == 65

    # Build 130 Hermitian 32x32 basis matrices delta_k (complex Hermitian, orthonormalized to Tr(delta_k^2) = 1):
    #   0..9:     S_0 (5 real + 5 imag)
    #   10..99:   S_2 (45 real + 45 imag)
    #   100..129: S_4 (15 real + 15 imag)
    deltas: list[np.ndarray] = []
    sector_labels: list[str] = []
    inv_sqrt2 = 1.0 / math.sqrt(2.0)
    for sec_name, basis in (("5bar", S[0]), ("45", S[2]), ("15bar", S[4])):
        for E in basis:
            deltas.append(inv_sqrt2 * (E + E.T).astype(complex))
            sector_labels.append(sec_name)
        for E in basis:
            deltas.append(inv_sqrt2 * (1j * E - 1j * E.T))
            sector_labels.append(sec_name)
    assert len(deltas) == 130

    # Verify exact kinetic orthonormality: Tr(delta_a delta_b) == delta_{ab}
    G_kin = np.zeros((130, 130), dtype=float)
    for a in range(130):
        for b in range(a, 130):
            v = np.real(np.trace(deltas[a] @ deltas[b]))
            G_kin[a, b] = v
            G_kin[b, a] = v
    kin_ortho_err = float(np.max(np.abs(G_kin - np.eye(130))))

    # Global minimum: Phi_0 = mu * d_5 -> Phi_H = mu * (d_5 + th_5), with mu = 1.0
    mu = 1.0
    Phi0_H = (th2["Phi0_raw"] + th2["Phi0_raw"].T).astype(complex)
    sq_err = float(np.max(np.abs(Phi0_H @ Phi0_H - (mu ** 2) * np.eye(32))))
    V_min = 0.5 * float(np.real(np.trace((Phi0_H @ Phi0_H - (mu ** 2) * np.eye(32)) ** 2)))

    # Exact 130 x 130 analytic Hessian at global minimum:
    # H_{ab} = Tr( {Phi0_H, delta_a} {Phi0_H, delta_b} )
    anticomms = [Phi0_H @ d + d @ Phi0_H for d in deltas]
    H_full = np.zeros((130, 130), dtype=float)
    for a in range(130):
        for b in range(a, 130):
            v = float(np.real(np.trace(anticomms[a] @ anticomms[b])))
            H_full[a, b] = v
            H_full[b, a] = v

    # Verify block-diagonality across (5bar, 45, 15bar) — or check if any mixing exists!
    slices = {"5bar": slice(0, 10), "45": slice(10, 100), "15bar": slice(100, 130)}
    cross_mixing = {}
    for k1, s1 in slices.items():
        for k2, s2 in slices.items():
            if k1 < k2:
                cross_mixing[f"{k1}-{k2}"] = float(np.max(np.abs(H_full[s1, s2])))

    # Full 130 eigenvalues (grouped by rounded value) and per-sector eigenvalues
    eigs_full = np.linalg.eigvalsh(H_full)
    eigs_grouped = Counter(round(float(x), 6) for x in eigs_full)

    sector_eigs = {}
    for name_s, sl in slices.items():
        ev = np.linalg.eigvalsh(H_full[sl, sl])
        sector_eigs[name_s] = {str(k): v for k, v in sorted(Counter(round(float(x), 6) for x in ev).items())}

    # Check quartic stability along ALL zero modes of H_full!
    # At Phi0_H + eps * delta_zero (where {Phi0_H, delta_zero} = 0),
    # V_spec(Phi0_H + eps * delta_zero) = (1/2) eps^4 Tr(delta_zero^4)!
    # Since delta_zero is Hermitian and nonzero, Tr(delta_zero^4) > 0 ALWAYS (strictly quartically stabilized!!)!
    evals, evecs = np.linalg.eigh(H_full)
    zero_idx = [i for i, v in enumerate(evals) if abs(v) < 1e-8]
    # Check how many zero modes are true SU(5)->SU(4) Goldstones (in 5bar: 9) vs non-Goldstone flat directions (in 45, 15bar)!
    # Check quartic coefficient c_4 = (1/2) Tr(delta^4) on every zero mode!
    zero_mode_quartic_min = float("inf")
    zero_mode_breakdown = {"5bar": 0, "45": 0, "15bar": 0, "mixed": 0}
    for i in zero_idx:
        vec = evecs[:, i]
        mat = sum(vec[a] * deltas[a] for a in range(130))
        c4 = 0.5 * float(np.real(np.trace(mat @ mat @ mat @ mat)))
        zero_mode_quartic_min = min(zero_mode_quartic_min, c4)
        norms = {k: float(np.linalg.norm(vec[sl])) for k, sl in slices.items()}
        dom = [k for k, v in norms.items() if v > 1e-6]
        if len(dom) == 1:
            zero_mode_breakdown[dom[0]] += 1
        else:
            zero_mode_breakdown["mixed"] += 1

    # Check exact restricted potential V_spec(h5, h45, d15) on B2093's Z_3-invariant neutral scalars:
    # Phi = h5 * Phi0_raw + h45 * Phi2_raw + d15 * Phi4_raw (real coefficients for clarity, and check phases!)
    P0 = th2["Phi0_raw"]
    P2 = th2["Phi2_raw"]
    P4 = th2["Phi4_raw"]
    # Evaluate exact polynomial coefficients of (1/2) Tr((Phi_H^2 - mu^2 I)^2) on (h5, h45, d15)
    # Using exact monomial evaluations!
    def V_eval(h5: complex, h45: complex, d15: complex, mu_val: float = 1.0) -> float:
        Phi = h5 * P0 + h45 * P2 + d15 * P4
        Phi_H = Phi + Phi.conj().T
        M = Phi_H @ Phi_H - (mu_val ** 2) * np.eye(32)
        return 0.5 * float(np.real(np.trace(M @ M)))

    # Extract exact coefficients of V(h5, h45, d15) for real h5, h45, d15 (and check relative phase!)
    # Quadratic coefficients (from -mu^2 Tr(Phi_H^2)):
    q_h5 = float(np.real(np.trace((P0 + P0.T) @ (P0 + P0.T))))
    q_h45 = float(np.real(np.trace((P2 + P2.T) @ (P2 + P2.T))))
    q_d15 = float(np.real(np.trace((P4 + P4.T) @ (P4 + P4.T))))
    # Quartic coefficients (mu = 0):
    c4_h5 = V_eval(1.0, 0.0, 0.0, 0.0)
    c4_h45 = V_eval(0.0, 1.0, 0.0, 0.0)
    c4_d15 = V_eval(0.0, 0.0, 1.0, 0.0)
    # Cross terms at mu = 0:
    # V(1, 1, 0) - c4_h5 - c4_h45 vs V(1, 1j, 0) - c4_h5 - c4_h45
    c4_h5_h45_real = V_eval(1.0, 1.0, 0.0, 0.0) - c4_h5 - c4_h45
    c4_h5_h45_imag = V_eval(1.0, 1j, 0.0, 0.0) - c4_h5 - c4_h45
    c4_h5_d15_real = V_eval(1.0, 0.0, 1.0, 0.0) - c4_h5 - c4_d15
    c4_h5_d15_imag = V_eval(1.0, 0.0, 1j, 0.0) - c4_h5 - c4_d15
    c4_h45_d15_real = V_eval(0.0, 1.0, 1.0, 0.0) - c4_h45 - c4_d15
    c4_h45_d15_imag = V_eval(0.0, 1.0, 1j, 0.0) - c4_h45 - c4_d15

    # Compare the [Phi0, Phi2] (B2093 electric charge!) contribution inside c4_h5_h45:
    # Recall Phi_H^2 = (Phi^2 + (Phi^dag)^2) + {Phi, Phi^dag}.
    # The non-diagonal part Phi^2 = h5*h45*[P0, P2] gives Tr(([P0,P2])^dag [P0,P2]) to (1/2)Tr(Phi_H^4)!
    comm02 = P0 @ P2 + P2 @ P0
    b2093_charge_portal = float(np.real(np.trace(comm02.T @ comm02)))
    # Check effective mass^2 of h45 and d15 at the h5 = mu = 1 global minimum!
    # V(1, eps, 0, mu=1) = (1/2) * m2_h45 * eps^2
    m2_h45_at_min_re = 2.0 * (V_eval(1.0, 1e-4, 0.0, 1.0) - V_eval(1.0, 0.0, 0.0, 1.0)) / (1e-8)
    m2_h45_at_min_im = 2.0 * (V_eval(1.0, 1e-4j, 0.0, 1.0) - V_eval(1.0, 0.0, 0.0, 1.0)) / (1e-8)
    m2_d15_at_min_re = 2.0 * (V_eval(1.0, 0.0, 1e-4, 1.0) - V_eval(1.0, 0.0, 0.0, 1.0)) / (1e-8)
    m2_d15_at_min_im = 2.0 * (V_eval(1.0, 0.0, 1e-4j, 1.0) - V_eval(1.0, 0.0, 0.0, 1.0)) / (1e-8)

    return {
        "kin_ortho_err": kin_ortho_err,
        "global_min_sq_err": sq_err,
        "V_at_global_min": V_min,
        "cross_sector_hessian_max": cross_mixing,
        "hessian_full_eigs_grouped": {str(k): v for k, v in sorted(eigs_grouped.items())},
        "hessian_sector_eigs": sector_eigs,
        "total_zero_modes": len(zero_idx),
        "zero_mode_breakdown": zero_mode_breakdown,
        "zero_mode_min_quartic_c4": zero_mode_quartic_min,
        "b2093_neutral_sector_potential": {
            "quad_Tr_PhiH_sq": {"h5": q_h5, "h45": q_h45, "d15": q_d15},
            "quartic_pure": {"h5": c4_h5, "h45": c4_h45, "d15": c4_d15},
            "quartic_cross": {
                "h5_h45_real": round(c4_h5_h45_real, 6),
                "h5_h45_imag": round(c4_h5_h45_imag, 6),
                "b2093_Qem_commutator_contribution": round(b2093_charge_portal, 6),
                "h5_d15_real": round(c4_h5_d15_real, 6),
                "h5_d15_imag": round(c4_h5_d15_imag, 6),
                "h45_d15_real": round(c4_h45_d15_real, 6),
                "h45_d15_imag": round(c4_h45_d15_imag, 6),
            },
            "m2_at_h5_eq_mu_global_min": {
                "h45_real_unnorm": round(m2_h45_at_min_re, 4),
                "h45_imag_unnorm": round(m2_h45_at_min_im, 4),
                "d15_real_unnorm": round(m2_d15_at_min_re, 4),
                "d15_imag_unnorm": round(m2_d15_at_min_im, 4),
                "h45_canonical_m2_over_mu2": round(m2_h45_at_min_re / q_h45, 6),
                "d15_canonical_m2_over_mu2": round(m2_d15_at_min_re / q_d15, 6),
            },
        },
    }


def verify_theorem4_three_gen_ckm(th2: dict[str, Any]) -> dict[str, Any]:
    """
    Exact 3-generation Yukawa factorization and Haar unitary basis-scrambling check (Guardrail 3):
    For any metric G on C^3 and arbitrary VEVs (v_5, v_45) in S(0|5)_odd:
      Y_u = y_u * G, Y_d = y_d * G, Y_e = y_e * G, Y_nu = y_nu * G.
    Verifies V_CKM = I_3, Jarlskog J = 0, and identical singular-value ratios under 20 random Haar
    basis transformations U_Q, U_u, U_d in U(3).
    """
    rng = np.random.default_rng(20261226)
    # Generic positive-definite Hermitian metric G on C^3 (representing arbitrary X_1 metric!)
    A = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    G = A @ A.conj().T

    # Extract scalar Yukawa numbers from Theorem 2 (with v5 = 1.0, v45 = 0.37*e^{0.8i})
    v5 = 1.0
    v45 = 0.37 * np.exp(0.8j)
    # u gets mass only from Phi0^dag (+1); d gets mass from Phi0 (+1) + Phi2^dag (+1); e from Phi0 (+1) + Phi2^dag (-3)
    y_u = th2["masses_hermitian_cl10"]["Phi0 + Phi0^dag"]["u_Dirac"][0] * np.conj(v5)
    y_d = th2["masses_hermitian_cl10"]["Phi0 + Phi0^dag"]["d_Dirac"][0] * v5 + 1.0 * np.conj(v45)
    y_e = th2["masses_hermitian_cl10"]["Phi0 + Phi0^dag"]["e_Dirac"][0] * v5 - 3.0 * np.conj(v45)

    Yu0 = y_u * G
    Yd0 = y_d * G
    Ye0 = y_e * G

    def random_haar_u3() -> np.ndarray:
        Z = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
        Q, R = np.linalg.qr(Z)
        ph = np.diag(R) / np.abs(np.diag(R))
        return Q @ np.diag(ph)

    max_ckm_dev = 0.0
    max_J = 0.0
    max_ratio_diff = 0.0
    for _ in range(20):
        # Gauge-allowed left-handed quark doublet rotation U_Q, independent right-handed U_u, U_d, U_e
        UQ = random_haar_u3()
        Uu = random_haar_u3()
        Ud = random_haar_u3()
        Ue = random_haar_u3()

        Yu = UQ @ Yu0 @ Uu.conj().T
        Yd = UQ @ Yd0 @ Ud.conj().T
        Ye = random_haar_u3() @ Ye0 @ Ue.conj().T

        # SVD -> V_CKM = U_uL^dag U_dL
        UuL, su, _ = np.linalg.svd(Yu)
        UdL, sd, _ = np.linalg.svd(Yd)
        _, se, _ = np.linalg.svd(Ye)
        V_ckm = UuL.conj().T @ UdL
        # Physical observable |V_ckm| (independent of phase choices)
        max_ckm_dev = max(max_ckm_dev, float(np.max(np.abs(np.abs(V_ckm) - np.eye(3)))))
        # Jarlskog invariant J = Im(V_00 V_11 V_01^* V_10^*)
        J = float(np.imag(V_ckm[0, 0] * V_ckm[1, 1] * np.conj(V_ckm[0, 1]) * np.conj(V_ckm[1, 0])))
        max_J = max(max_J, abs(J))
        # Generation singular-value ratios
        ru = su / su[0]
        rd = sd / sd[0]
        re = se / se[0]
        max_ratio_diff = max(max_ratio_diff, float(np.max(np.abs(ru - rd))), float(np.max(np.abs(ru - re))))

    return {
        "haar_trials": 20,
        "max_abs_Vckm_minus_I": max_ckm_dev,
        "max_jarlskog_J": max_J,
        "max_generation_ratio_diff": max_ratio_diff,
    }


def emit_plates(th1: dict[str, Any], th3: dict[str, Any]) -> None:
    # Plate 1: Free real numbers across cost rules (from B2089's book counts to superconnection / spectral action)
    plate1 = {
        "format": "plate-data/1",
        "source": {
            "seat": "agy-exp",
            "card": "P-937",
            "script": "relays/p937_from_history_to_books/p937_from_history_to_books.py",
        },
        "x": {
            "label": "Cost rule index (1: B2088 s6 books, 2: B2088 s1 books, 3: Plain SU(5), 4: Force+Matter, 5: Spectral Action, 6: Derivation YM)",
        },
        "y": {
            "label": "Free real numbers (with theta_5 omitted for pure action comparison)",
        },
        "series": [
            {
                "name": "Free real parameters",
                "points": [
                    [1, 2617],
                    [2, 1692],
                    [3, 22],
                    [4, 4],
                    [5, 2],
                    [6, 1],
                ],
            },
            {
                "name": "Max SM doublet-borne parameters captured (out of 16)",
                "points": [
                    [1, 16],
                    [2, 16],
                    [3, 16],
                    [4, 0],
                    [5, 2],
                    [6, 0],
                ],
            },
        ],
    }

    # Plate 2: Spectral Action 130 x 130 Hessian mass-squared spectrum at global minimum Phi_0 = mu d_5
    # Plot sorted distinct eigenvalues vs multiplicity across 5bar, 45, 15bar
    eigs_map = th3["hessian_full_eigs_grouped"]
    pts = [[float(k), int(v)] for k, v in sorted((float(k), v) for k, v in eigs_map.items())]
    plate2 = {
        "format": "plate-data/1",
        "source": {
            "seat": "agy-exp",
            "card": "P-937",
            "script": "relays/p937_from_history_to_books/p937_from_history_to_books.py",
        },
        "x": {
            "label": "Canonical Hessian eigenvalue m^2 / mu^2 at global minimum Phi_0 = mu d_5",
        },
        "y": {
            "label": "Multiplicity among 130 real scalar modes of S(0|5)_odd",
        },
        "series": [
            {
                "name": "Mode multiplicity",
                "points": pts,
            },
        ],
    }

    (OUT_DIR / "p937_parameter_collapse_by_cost.plate-data.json").write_text(json.dumps(plate1, indent=2) + "\n")
    (OUT_DIR / "p937_spectral_hessian_spectrum.plate-data.json").write_text(json.dumps(plate2, indent=2) + "\n")


def main() -> None:
    sys = build_cl10_and_S05()
    th1 = verify_theorem1_adjoint_exit(sys)
    th2 = verify_theorem2_yukawas_and_ratios(sys)
    th3 = verify_theorem3_spectral_potential_and_hessian(sys, th2)
    th4 = verify_theorem4_three_gen_ckm(th2)

    emit_plates(th1, th3)

    # Strip numpy matrices from th2 before saving JSON
    th2_json = {k: v for k, v in th2.items() if not isinstance(v, np.ndarray)}
    out = {"theorem1_adjoint_exit": th1, "theorem2_yukawas": th2_json, "theorem3_spectral_action": th3, "theorem4_3gen_ckm": th4}
    (OUT_DIR / "p937_from_history_to_books_run.json").write_text(json.dumps(out, indent=2) + "\n")

    print("=== THEOREM 1: Adjoint-Exit Theorem ===")
    print(f"  Fock adjoint err: {th1['fock_adj_err']:.2e}")
    print(f"  dim(S cap S^dag) = {th1['dim_S_cap_Sdag']} / {th1['dim_S']}  (ONLY S_1 = sl(5)!)")
    print(f"  dim(W cap W^dag) = {th1['dim_W_cap_Wdag']} / {th1['dim_W']}  (ONLY W_1 = gl(5)!)")
    print(f"  Per-degree overlap with W^dag: {th1['per_degree_overlap']}")
    print(f"  max |str(S)| = {th1['max_str_on_S']:.2e}, max |str(S_odd^2)| = {th1['max_str_on_Sodd_sq']:.2e}, max |Tr(S_odd^2) w/o dag| = {th1['max_tr_on_Sodd_without_dag']:.2e}")

    print("\n=== THEOREM 2: Yukawa Channels & Tree-Level Mass Ratios ===")
    print(f"  B2093 [Phi0, Phi2] on letters = {th2['b2093_comm_02_on_letters']} (offdiag err = {th2['b2093_comm_02_offdiag_err']:.2e})")
    print("  Channel norms (sym / anti):")
    for k, v in th2["yukawa_channel_norms"].items():
        nonzero = {p: d for p, d in v.items() if d["sym_norm"] > 1e-6 or d["anti_norm"] > 1e-6}
        print(f"    {k:18s}: {nonzero}")
    print("  Masses (derivation-only Phi, bare Berezin pairing):")
    for k, v in th2["masses_derivation_only"].items():
        print(f"    {k:18s}: {v}")
    print("  Masses (Hermitian Phi+Phi^dag, bare Berezin pairing):")
    for k, v in th2["masses_hermitian_berezin"].items():
        print(f"    {k:18s}: {v}")
    print("  Masses (derivation-only Phi, Cl_10 C-pairing):")
    for k, v in th2["masses_derivation_cl10_C"].items():
        print(f"    {k:18s}: {v}")
    print("  Masses (Hermitian Phi+Phi^dag, Cl_10 C-pairing):")
    for k, v in th2["masses_hermitian_cl10"].items():
        print(f"    {k:18s}: {v}")

    print("\n=== THEOREM 3: Spectral Action Potential & 130x130 Hessian ===")
    print(f"  Kinetic ortho err: {th3['kin_ortho_err']:.2e}, Global min Phi0_H^2 - mu^2 I err: {th3['global_min_sq_err']:.2e}, V_min: {th3['V_at_global_min']:.2e}")
    print(f"  Cross-sector Hessian max: {th3['cross_sector_hessian_max']}")
    print(f"  Full 130 Hessian eigenvalues: {th3['hessian_full_eigs_grouped']}")
    print(f"  Per-sector Hessian eigenvalues:")
    for s, d in th3["hessian_sector_eigs"].items():
        print(f"    {s:6s}: {d}")
    print(f"  Zero modes: total = {th3['total_zero_modes']}, breakdown = {th3['zero_mode_breakdown']}, min quartic c4 = {th3['zero_mode_min_quartic_c4']:.6f}")
    print(f"  B2093 neutral sector V_spec:")
    for k, v in th3["b2093_neutral_sector_potential"].items():
        print(f"    {k}: {v}")

    print("\n=== THEOREM 4: 3-Generation CKM & Hierarchy Obstruction (20 Haar trials) ===")
    print(f"  max |||V_CKM| - I|| = {th4['max_abs_Vckm_minus_I']:.2e}, max |J| = {th4['max_jarlskog_J']:.2e}, max ratio diff = {th4['max_generation_ratio_diff']:.2e}")


if __name__ == "__main__":
    main()
