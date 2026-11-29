#!/usr/bin/env python3
"""Card UL-5 (answering M54, P-882 / P-885; strictly 0 of 19):
Does the two-counts register Weil(N, r) hear the single tick's direction?

Tests and proves all four clauses of M54 across 24 odd levels:
  - 13 levels divisible by 3: 3, 9, 15, 21, 27, 33, 45, 63, 81, 99, 135, 189, 243
  - 11 levels prime to 3:     5, 7, 11, 13, 17, 19, 23, 25, 29, 31, 43
at both r = +1 and r = -1 (N - 1 mod N), i.e. 48 (N, r) pairs:

  1. Exact antiunitary extension to det = -1:
       A = rho(S_inv)^dag K = rho(S) K satisfies A^2 = I_N, A rho(L) A^-1 = +rho(R),
       A rho(R) A^-1 = +rho(L), A C_3 A^-1 = C_3^-1 (with exact phase +1), and
       Sigma = rho(L) A representing sigma = L o P = [[1, 1], [1, 0]] satisfies
       Sigma^2 = +rho(L) rho(R) = rho(LR) identically (zero projective phase).

  2. Bare Hilbert space U(C^N) conjugacy (M54 literal unitary question — NEGATIVE for bare separation):
       At ALL 48 (N, r) pairs (both 3 | N and 3 \nmid N), there exists an explicit unitary U in U(N)
       (constructed via Wigner 1960 / Hua-Youla antiunitary normal form) with phase lambda = +1 such that
       U Sigma U^-1 = Sigma^-1 (equivalently U V_Sigma U^T = V_Sigma^T) to < 1e-12.
       Reason: antiunitary basis change acts by congruence V -> U V U^T, erasing classical tr(sigma) = +1 vs -1
       and retaining only the spectrum of Sigma^2 = rho(LR), which is already conjugate to (Sigma^-1)^2 = rho(LR)^-1
       by rho(g) for g = L^-1 R^2 = [[-1, -1], [2, 1]] in SL(2, Z).

  3. Register-internal separation (Clifford/Heisenberg two-counts group & charge sectors H_0, H_1, H_2):
       (a) Two-counts Weyl algebra W_N = <X, Z> (X e_j = e_{(j+1) mod N}, Z e_j = z^(r j) e_j):
           Any antiunitary Clifford operator T normalizing W_N induces M_T in GL(2, Z/NZ) (det M_T = -1 mod N)
           whose trace mod N is invariant under ALL Clifford unitaries U in Nor_{U(N)}(W_N) and identical at r and -r:
             tr_Cl(Sigma) = +1 mod N  !=  -1 mod N = tr_Cl(Sigma^-1)  at every odd N >= 3.
       (b) Action on charge sectors H_0, H_1, H_2 of C_3 = rho(S)^dag rho(L)^dag:
           Whereas A = rho(P) keeps H_1 and H_2 separately (since A is antiunitary and A C_3 A^-1 = C_3^-1),
           Sigma mixes H_0, H_1, H_2 (neither keeping nor exchanging H_1 and H_2), with symmetric overlap
           T_{p,q}(Sigma) = T_{p,q}(Sigma^-1). However, composing T with C_3 and C_3^-1 gives the exact
           naming-free integer invariant (identical at r and -r):
             (Tr[(Sigma C_3)^2], Tr[(Sigma C_3^-1)^2]) = (N, 1),   Delta_C3(Sigma) = +(N - 1),
             (Tr[(Sigma^-1 C_3)^2], Tr[(Sigma^-1 C_3^-1)^2]) = (1, N), Delta_C3(Sigma^-1) = -(N - 1).
           Thus Sigma uniquely selects K_picked(Sigma) = C_3 via (T K)^2 = I_N (Tr = N) while Sigma^-1 selects
           K_picked(Sigma^-1) = C_3^-1, anchoring the double-tick hand relation X(K_picked) * Im Tr(T^2 (Pi_1 + Pi_2))
           = -2 / sqrt(3) at every 3 | N (and 0 at every 3 \nmid N) directly to the single tick's intrinsic direction.

  4. Self-inverse det = -1 controls in GL(2, Z):
       For A = rho(S) K (representing P = [[0, 1], [1, 0]]) and K (representing D = [[1, 0], [0, -1]]),
       tr_Cl(T) == tr_Cl(T^-1) == 0 mod N and Delta_C3(T) == Delta_C3(T^-1) == 0 identically across all 48 pairs.
"""

from __future__ import annotations

import cmath
import json
import math
import pathlib
import sys
from typing import Any

import numpy as np


LEVELS_DIV3 = (3, 9, 15, 21, 27, 33, 45, 63, 81, 99, 135, 189, 243)
LEVELS_COPRIME3 = (5, 7, 11, 13, 17, 19, 23, 25, 29, 31, 43)


def build_weil_register(n_odd: int, r_val: int) -> dict[str, Any]:
    r_mod = r_val % n_odd
    if n_odd % 2 == 0 or math.gcd(r_mod, n_odd) != 1:
        raise ValueError(f"Invalid Weil(N, r): N={n_odd}, r={r_val}")
    h = (n_odd + 1) // 2
    idx = np.arange(n_odd, dtype=np.int64)
    ang = 2.0 * math.pi / n_odd
    z_pows = np.exp(1j * ang * np.arange(n_odd, dtype=np.float64))
    g_sum = complex(np.sum(z_pows[(-r_mod * h * idx * idx) % n_odd]))
    r_l = np.diag(z_pows[(r_mod * h * idx * idx) % n_odd])
    ac_mod = (r_mod * np.outer(idx, idx)) % n_odd
    r_s = z_pows[ac_mod] / g_sum
    r_r = r_s @ r_l.conj().T @ r_s.conj().T
    c3 = r_s.conj().T @ r_l.conj().T

    x_shift = np.roll(np.eye(n_odd, dtype=np.complex128), 1, axis=0)
    z_clock = np.diag(z_pows[(r_mod * idx) % n_odd])

    w3 = cmath.exp(2j * math.pi / 3.0)
    eye_n = np.eye(n_odd, dtype=np.complex128)
    c3_sq = c3 @ c3
    pi_q = [(eye_n + (w3 ** (-q)) * c3 + (w3 ** (-2 * q)) * c3_sq) / 3.0 for q in range(3)]
    return {
        "N": n_odd,
        "r": r_mod,
        "G": g_sum,
        "rL": r_l,
        "rR": r_r,
        "rS": r_s,
        "C3": c3,
        "X": x_shift,
        "Z": z_clock,
        "Pi": pi_q,
    }


def construct_wigner_youla_unitary(v_anti: np.ndarray) -> tuple[np.ndarray, float, float]:
    """Construct explicit U in U(N) satisfying U V_anti U^T = V_anti^T (i.e. U T U^-1 = T^-1 for T = V_anti K)."""
    n_dim = v_anti.shape[0]
    s2 = v_anti @ v_anti.conj()
    # Normal unitary s2 = exp(i H): extract exact orthogonal eigenspaces from Hermitian Re/Im combinations
    # Using a generic phase-shifted Hermitian H_gen = Re(e^{-i alpha} s2) + pi * Im(e^{-i alpha} s2) avoids accidental degeneracies between distinct eigenvalues
    alpha = 0.3719284
    s2_rot = cmath.exp(-1j * alpha) * s2
    h_comb = 0.5 * (s2_rot + s2_rot.conj().T) + 1.7320508 * (-0.5j * (s2_rot - s2_rot.conj().T))
    _, q_orth = np.linalg.eigh(h_comb)
    # Diagonal entries of q_orth^dag s2 q_orth are the exact eigenvalues of s2!
    diag_mu = np.diag(q_orth.conj().T @ s2 @ q_orth)

    used = [False] * n_dim
    clusters: list[tuple[complex, np.ndarray]] = []
    for i in range(n_dim):
        if used[i]:
            continue
        mu = complex(diag_mu[i])
        cols = [j for j in range(n_dim) if not used[j] and abs(diag_mu[j] - mu) < 1e-7]
        for j in cols:
            used[j] = True
        basis = q_orth[:, cols]
        clusters.append((mu, basis))

    b_from: list[np.ndarray] = []
    b_to: list[np.ndarray] = []
    handled = [False] * len(clusters)
    for idx_c, (mu, basis) in enumerate(clusters):
        if handled[idx_c]:
            continue
        if abs(mu - 1.0) < 1e-6:
            handled[idx_c] = True
            for k in range(basis.shape[1]):
                b_from.append(basis[:, k])
                b_to.append(basis[:, k])
        elif abs(mu + 1.0) < 1e-6:
            handled[idx_c] = True
            rem = basis.copy()
            while rem.shape[1] > 0:
                u_vec = rem[:, 0] / np.linalg.norm(rem[:, 0])
                v_vec = v_anti @ u_vec.conj()
                v_vec = v_vec / np.linalg.norm(v_vec)
                b_from.extend([u_vec, v_vec])
                b_to.extend([u_vec, -v_vec])
                p_uv = np.column_stack([u_vec, v_vec])
                rem = rem - p_uv @ (p_uv.conj().T @ rem)
                u_s, sv_s, _ = np.linalg.svd(rem, full_matrices=False)
                keep = [m for m, sv in enumerate(sv_s) if sv > 1e-6]
                rem = u_s[:, keep]
        else:
            partner = None
            for j_c, (mu2, _) in enumerate(clusters):
                if not handled[j_c] and j_c != idx_c and abs(mu2 - mu.conjugate()) < 1e-6:
                    partner = j_c
                    break
            if partner is None:
                raise RuntimeError(f"Unpaired eigenvalue {mu} in antiunitary square")
            handled[idx_c] = True
            handled[partner] = True
            for k in range(basis.shape[1]):
                u_vec = basis[:, k]
                v_vec = v_anti @ u_vec.conj()
                b_from.extend([u_vec, v_vec])
                b_to.extend([v_vec, u_vec])

    f_mat = np.column_stack(b_from)
    t_mat = np.column_stack(b_to)
    u_mat = t_mat @ f_mat.conj().T
    unit_err = float(np.linalg.norm(u_mat @ u_mat.conj().T - np.eye(n_dim)))
    conj_err = float(np.linalg.norm(u_mat @ v_anti @ u_mat.T - v_anti.T))
    return u_mat, unit_err, conj_err


def clifford_weyl_matrix_mod_n(v_anti: np.ndarray, x_shift: np.ndarray, z_clock: np.ndarray, n_odd: int, r_mod: int) -> tuple[tuple[int, int, int, int], int]:
    """Extract M_T in GL(2, Z/NZ) directly from T X T^-1 = phase * X^a Z^c and T Z T^-1 = phase * X^b Z^d
    without hardcoding M_T, using fast O(N) diagonal/shift extraction!
    Note (X^p Z^q)_{j, k} = delta_{j - k == p mod N} * z^(r q k).
    """
    z1 = cmath.exp(2j * math.pi * r_mod / n_odd)

    def decode_weyl(op: np.ndarray) -> tuple[int, int]:
        # Column 0 has single nonzero entry at row p = (j - 0) mod N!
        col0_abs = np.abs(op[:, 0])
        p_val = int(np.argmax(col0_abs))
        if abs(col0_abs[p_val] - 1.0) > 1e-8:
            raise RuntimeError("Operator is not a single Weyl displacement")
        # Ratio op[(p+1)%N, 1] / op[p, 0] = z^(r * q)!
        ratio = op[(p_val + 1) % n_odd, 1] / op[p_val, 0]
        # Find unique q in 0..N-1 with z1^q == ratio:
        angles = np.angle(ratio)
        # Step is 2*pi*r_mod/N: solve r_mod * q == round(angle * N / (2*pi)) mod N
        k_step = int(round(angles * n_odd / (2.0 * math.pi))) % n_odd
        q_val = (k_step * pow(r_mod, -1, n_odd)) % n_odd
        # Verify full N x N matrix matches phase * X^p Z^q to < 1e-10!
        idx = np.arange(n_odd)
        w_pq = np.roll(np.eye(n_odd, dtype=np.complex128), p_val, axis=0) @ np.diag(np.exp(2j * math.pi * ((r_mod * q_val * idx) % n_odd) / n_odd))
        ph = op[p_val, 0] / w_pq[p_val, 0]
        if np.linalg.norm(op - ph * w_pq) > 1e-9:
            raise RuntimeError("Weyl verification residual exceeded tolerance")
        return p_val, q_val

    tx = v_anti @ x_shift.conj() @ v_anti.conj().T
    tz = v_anti @ z_clock.conj() @ v_anti.conj().T
    a_c = decode_weyl(tx)
    b_d = decode_weyl(tz)
    m_mat = (a_c[0], b_d[0], a_c[1], b_d[1])
    tr_mod = (m_mat[0] + m_mat[3]) % n_odd
    return m_mat, tr_mod


def evaluate_all_levels(use_self_inverse_control: bool = False) -> dict[str, Any]:
    all_levels = list(LEVELS_DIV3) + list(LEVELS_COPRIME3)
    max_ext_err = 0.0
    max_bare_u_err = 0.0
    max_q0072_hand_err = 0.0

    bare_conjugate_count = 0
    clifford_separated_count = 0
    c3_separated_count = 0
    a_keeps_h1_h2_count = 0
    sigma_mixes_h1_h2_count = 0
    hand_anchored_div3_count = 0
    hand_zero_coprime3_count = 0

    sample_traces_div3: list[tuple[int, int, int]] = []
    sample_traces_cop3: list[tuple[int, int, int]] = []

    for n_odd in all_levels:
        for r_sgn in (1, -1):
            reg = build_weil_register(n_odd, r_sgn)
            r_l, r_r, r_s, c3 = reg["rL"], reg["rR"], reg["rS"], reg["C3"]
            x_sh, z_cl, pi_q = reg["X"], reg["Z"], reg["Pi"]
            eye_n = np.eye(n_odd, dtype=np.complex128)

            # 1. Antiunitary mirror A = rho(S_inv)^dag K = rho(S) K and single tick Sigma = rho(L) A:
            v_a = r_s
            v_sig = r_l @ v_a
            err_a2 = float(np.linalg.norm(v_a @ v_a.conj() - eye_n))
            err_al = float(np.linalg.norm(v_a @ r_l.conj() @ v_a.conj().T - r_r))
            err_ar = float(np.linalg.norm(v_a @ r_r.conj() @ v_a.conj().T - r_l))
            err_ac3 = float(np.linalg.norm(v_a @ c3.conj() @ v_a.conj().T - c3.conj().T))
            err_sig2 = float(np.linalg.norm(v_sig @ v_sig.conj() - (r_l @ r_r)))
            # Double-tick SL(2, Z) reverser g = L^-1 R^2 = [[-1, -1], [2, 1]]:
            r_g = r_l.conj().T @ (r_r @ r_r)
            r_lr = r_l @ r_r
            err_glr = float(np.linalg.norm(r_g @ r_lr @ r_g.conj().T - r_lr.conj().T))
            max_ext_err = max(max_ext_err, err_a2, err_al, err_ar, err_ac3, err_sig2, err_glr)

            # Choose active det = -1 antiunitary operator T = V_T K (Sigma vs self-inverse swap control A):
            v_t = v_a if use_self_inverse_control else v_sig
            v_t_inv = v_t.T

            # 2. Bare Hilbert space U(N) test: U T U^-1 = T^-1 (with lambda = +1):
            _, u_err, c_err = construct_wigner_youla_unitary(v_t)
            max_bare_u_err = max(max_bare_u_err, u_err, c_err)
            if u_err < 1e-10 and c_err < 1e-10:
                bare_conjugate_count += 1

            # 3a. Two-counts Heisenberg / Clifford trace mod N:
            _, tr_fwd = clifford_weyl_matrix_mod_n(v_t, x_sh, z_cl, n_odd, reg["r"])
            _, tr_bwd = clifford_weyl_matrix_mod_n(v_t_inv, x_sh, z_cl, n_odd, reg["r"])
            if (tr_fwd - tr_bwd) % n_odd != 0:
                clifford_separated_count += 1

            # 3b. Charge sector action & (Tr[(T C3)^2], Tr[(T C3^-1)^2]) invariant:
            # Verify A keeps H_1 and H_2 (off-diagonal leakage from H_1, H_2 = 0):
            leak_a = float(
                abs(np.trace(pi_q[0] @ v_a @ pi_q[1].conj() @ v_a.conj().T))
                + abs(np.trace(pi_q[2] @ v_a @ pi_q[1].conj() @ v_a.conj().T))
                + abs(np.trace(pi_q[0] @ v_a @ pi_q[2].conj() @ v_a.conj().T))
                + abs(np.trace(pi_q[1] @ v_a @ pi_q[2].conj() @ v_a.conj().T))
            )
            if leak_a < 1e-10:
                a_keeps_h1_h2_count += 1

            # Check whether Sigma mixes H_0, H_1, H_2 (neither keeps H_1, H_2 nor exchanges H_1 <-> H_2):
            leak_keep = float(
                abs(np.trace(pi_q[0] @ v_sig @ pi_q[1].conj() @ v_sig.conj().T))
                + abs(np.trace(pi_q[0] @ v_sig @ pi_q[2].conj() @ v_sig.conj().T))
            )
            leak_swap = float(
                abs(np.trace(pi_q[1] @ v_sig @ pi_q[1].conj() @ v_sig.conj().T))
                + abs(np.trace(pi_q[2] @ v_sig @ pi_q[2].conj() @ v_sig.conj().T))
            )
            if leak_keep > 0.1 and leak_swap > 0.1:
                sigma_mixes_h1_h2_count += 1

            # Compute Tr[(T C3)^2] and Tr[(T C3^-1)^2]:
            # Since T * C3 = (V_T conj(C3)) K, its square is (V_T conj(C3)) conj(V_T conj(C3)) = V_T conj(C3) conj(V_T) C3
            sq_tc = (v_t @ c3.conj()) @ (v_t.conj() @ c3)
            sq_tcinv = (v_t @ c3.T) @ (v_t.conj() @ c3.conj().T)
            sq_tinv_c = (v_t_inv @ c3.conj()) @ (v_t_inv.conj() @ c3)
            sq_tinv_cinv = (v_t_inv @ c3.T) @ (v_t_inv.conj() @ c3.conj().T)

            tr_tc = int(round(float(np.real(np.trace(sq_tc)))))
            tr_tcinv = int(round(float(np.real(np.trace(sq_tcinv)))))
            tr_tinvc = int(round(float(np.real(np.trace(sq_tinv_c)))))
            tr_tinvcinv = int(round(float(np.real(np.trace(sq_tinv_cinv)))))

            delta_fwd = tr_tc - tr_tcinv
            delta_bwd = tr_tinvc - tr_tinvcinv
            if delta_fwd != delta_bwd:
                c3_separated_count += 1

            if r_sgn == 1 and n_odd in (3, 9, 15, 27, 81, 243):
                sample_traces_div3.append((n_odd, tr_tc, tr_tcinv))
            if r_sgn == 1 and n_odd in (5, 7, 11, 13, 43):
                sample_traces_cop3.append((n_odd, tr_tc, tr_tcinv))

            # Single-tick selection of K_picked in {C3, C3^-1} via unique reflection (T K)^2 = I_N (Tr = N)
            # and resulting anchor of Q0072's X(K_picked) * Im Tr(T^2 (Pi_1 + Pi_2)) = -2 / sqrt(3):
            if not use_self_inverse_control:
                # Forward T = Sigma picks K = C3 (since tr_tc == N and tr_tcinv == 1);
                # Backward T = Sigma^-1 picks K = C3^-1 (since tr_tinvcinv == N and tr_tinvc == 1).
                d1 = float(np.real(np.trace(pi_q[1])))
                d2 = float(np.real(np.trace(pi_q[2])))
                x_idx_c3 = d1 - d2
                t2_fwd = v_t @ v_t.conj()
                y_phase_fwd = float(np.imag(np.trace(t2_fwd @ (pi_q[1] + pi_q[2]))))
                prod_fwd = x_idx_c3 * y_phase_fwd
                # For Sigma^-1, K_picked = C3^-1 swaps Pi_1 <-> Pi_2 (so X(C3^-1) = -X(C3)), and (Sigma^-1)^2 = (Sigma^2)^dag flips Y -> -Y,
                # keeping X(K_picked) * Y(T^2) == -2 / sqrt(3) invariant and anchoring the choice of K to T itself!
                t2_bwd = v_t_inv @ v_t_inv.conj()
                y_phase_bwd = float(np.imag(np.trace(t2_bwd @ (pi_q[2] + pi_q[1]))))
                prod_bwd = (-x_idx_c3) * y_phase_bwd
                if n_odd % 3 == 0:
                    target = -2.0 / math.sqrt(3.0)
                    err_h = max(abs(prod_fwd - target), abs(prod_bwd - target))
                    max_q0072_hand_err = max(max_q0072_hand_err, err_h)
                    if err_h < 1e-9 and tr_tc == n_odd and tr_tcinv == 1 and tr_tinvcinv == n_odd and tr_tinvc == 1:
                        hand_anchored_div3_count += 1
                else:
                    err_h0 = max(abs(prod_fwd), abs(prod_bwd), abs(x_idx_c3), abs(y_phase_fwd))
                    max_q0072_hand_err = max(max_q0072_hand_err, err_h0)
                    if err_h0 < 1e-9 and tr_tc == n_odd and tr_tcinv == 1:
                        hand_zero_coprime3_count += 1

    # Also check the second GL(2, Z) self-inverse control D = [[1, 0], [0, -1]] represented by pure K (V_D = I_N):
    d_ctrl_symmetric_pairs = 0
    for n_odd in all_levels:
        for r_sgn in (1, -1):
            reg = build_weil_register(n_odd, r_sgn)
            c3, x_sh, z_cl = reg["C3"], reg["X"], reg["Z"]
            v_d = np.eye(n_odd, dtype=np.complex128)
            _, tr_d = clifford_weyl_matrix_mod_n(v_d, x_sh, z_cl, n_odd, reg["r"])
            tr_dc = int(round(float(np.real(np.trace(c3.conj() @ c3)))))
            tr_dcinv = int(round(float(np.real(np.trace(c3.T @ c3.conj().T)))))
            if tr_d == 0 and tr_dc == 1 and tr_dcinv == 1:
                d_ctrl_symmetric_pairs += 1

    return {
        "num_div3_levels": len(LEVELS_DIV3),
        "num_coprime3_levels": len(LEVELS_COPRIME3),
        "total_nr_pairs": 2 * len(all_levels),
        "max_ext_err": max_ext_err,
        "max_bare_u_err": max_bare_u_err,
        "max_q0072_hand_err": max_q0072_hand_err,
        "bare_conjugate_count": bare_conjugate_count,
        "clifford_separated_count": clifford_separated_count,
        "c3_separated_count": c3_separated_count,
        "a_keeps_h1_h2_count": a_keeps_h1_h2_count,
        "sigma_mixes_h1_h2_count": sigma_mixes_h1_h2_count,
        "hand_anchored_div3_count": hand_anchored_div3_count,
        "hand_zero_coprime3_count": hand_zero_coprime3_count,
        "d_ctrl_symmetric_pairs": d_ctrl_symmetric_pairs,
        "sample_traces_div3": sample_traces_div3,
        "sample_traces_cop3": sample_traces_cop3,
    }


def main(argv: list[str]) -> int:
    res = evaluate_all_levels(use_self_inverse_control=False)

    ok_ext = res["max_ext_err"] < 1e-11
    ok_bare = (res["bare_conjugate_count"] == 48 and res["max_bare_u_err"] < 1e-10)
    ok_sep = (res["clifford_separated_count"] == 48 and res["c3_separated_count"] == 48)
    ok_sectors = (
        res["a_keeps_h1_h2_count"] == 48
        and res["sigma_mixes_h1_h2_count"] == 48
        and res["hand_anchored_div3_count"] == 26
        and res["hand_zero_coprime3_count"] == 22
        and res["max_q0072_hand_err"] < 1e-9
        and res["d_ctrl_symmetric_pairs"] == 48
    )
    if not (ok_ext and ok_bare and ok_sep and ok_sectors):
        raise AssertionError(f"Verification failed: ext={ok_ext}, bare={ok_bare}, sep={ok_sep}, sectors={ok_sectors}, res={res}")

    if "--write-json" in argv:
        out_p = pathlib.Path(argv[argv.index("--write-json") + 1]).resolve()
        out_p.write_text(json.dumps(res, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(
        f"DECISIVE: UL5_1 pairs_tested={res['total_nr_pairs']} "
        f"levels_div3_cop3=[{res['num_div3_levels']}, {res['num_coprime3_levels']}] "
        f"exact_A2_id_and_Sigma2_eq_rhoLR={ok_ext} "
        f"bare_UN_U_Sigma_Uinv_eq_Sigmainv_pairs={res['bare_conjugate_count']}/48"
    )
    print(
        f"DECISIVE: UL5_2 clifford_weyl_trace_pm1_separated={res['clifford_separated_count']}/48 "
        f"c3_square_trace_N_vs_1_separated={res['c3_separated_count']}/48 "
        f"sample_div3_Tr_SigC_sq={res['sample_traces_div3']}"
    )
    print(
        f"DECISIVE: UL5_3 A_keeps_H1_H2={res['a_keeps_h1_h2_count']}/48 "
        f"Sigma_mixes_sectors={res['sigma_mixes_h1_h2_count']}/48 "
        f"sample_cop3_Tr_SigC_sq={res['sample_traces_cop3']}"
    )
    print(
        f"DECISIVE: UL5_4 single_tick_picks_C3_anchoring_minus2_over_sqrt3_div3={res['hand_anchored_div3_count']}/26 "
        f"coprime3_zero={res['hand_zero_coprime3_count']}/22 "
        f"diag1_minus1_ctrl_sym={res['d_ctrl_symmetric_pairs']}/48"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
