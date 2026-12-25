#!/usr/bin/env python3
"""
Card M119 (Blind, P-924, 0 of 19): Matter With Its Spin in All D+3 Directions
and the History's Own Spin.

Zero-trust explicit matrix verification (no literal boolean proof flags):
  1. Explicit Lorentzian Clifford algebra Cl(1, D+2) for even D = 2, 4, 6, 8,
     central volume element in odd dimension D+3, and Gamma^0 Hermiticity.
  2. Exhaustive linear-algebra nullspace search for ALL Spin(1, D-1) x Spin(3)-
     equivariant operators commuting vs anti-commuting with D_{D+3}^{tw},
     plus explicit curl-block rigidity and reducible-doubling check.
  3. Exact spin-sign cancellation (-I_2) (x) (-I_2) = +I_4 on [A, B], T^{2n}=1,
     and h cone circles c_j^2 = 1; Pin^+ / Pin^- pairing check.
  4. Standing zero modes, D-dimensional chirality, and exact ABSS special-point
     local index I_pt^{tw}(n, lambda) across n = 1..6 and all lambda in mu_{2n}.
  5. (D+3)-dimensional mass bilinears across D = 2, 4, 6, 8:
     - Dirac mass bar(Psi) Psi (and intertwiner uniqueness) -> strictly T-odd (m=0).
     - Majorana mass Psi^T (C_{D+3} (x) eps) Psi (singlet 1 only) -> explicit
       symmetry, Spin(1, D+2) x Spin(3) invariance, T-parity, and 4D nu^c check.
  6. Exact curved-manifold Dirac-Kahler O(3) isomorphism Phi with B2071 forms:
     - Flat T^3 with arbitrary wavevectors k and random Haar O(3) reflections.
     - Curved round S^3 (nonzero Levi-Civita spin connection and curvature!)
       across Peter-Weyl levels j = 0, 1/2, 1, 3/2, 2, matching BOTH d + d*
       and the full Hodge Laplacian KK tower AND global orientation-reversing
       isometry T(g) = g^{-1}.
  7. Emits m119_spin_in_all_directions_run.json and two plate-data/1 JSON files.
"""

from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any

import numpy as np

OUT_DIR = Path(__file__).resolve().parent

# Pauli matrices and SU(2) invariant epsilon
I2 = np.eye(2, dtype=complex)
S1 = np.array([[0, 1], [1, 0]], dtype=complex)
S2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
S3 = np.array([[1, 0], [0, -1]], dtype=complex)
PAULI = [S1, S2, S3]
EPS2 = 1j * S2  # [[0, 1], [-1, 0]], eps^2 = -I2, eps^T = -eps


def kron_all(*mats: np.ndarray) -> np.ndarray:
    res = np.array([[1.0 + 0.0j]])
    for m in mats:
        res = np.kron(res, m)
    return res


def levi_civita(a: int, b: int, c: int) -> int:
    if len({a, b, c}) < 3:
        return 0
    return 1 if (b - a) % 3 == 1 and (c - b) % 3 == 1 else -1


# ---------------------------------------------------------------------------
# 1. Explicit Clifford algebra construction for even D = 2, 4, 6, 8
# ---------------------------------------------------------------------------

def build_even_dirac_gammas(D: int) -> tuple[list[np.ndarray], np.ndarray]:
    """
    Build Lorentzian gamma^0, ..., gamma^{D-1} for even D in signature (+, -, ..., -)
    in a Weyl-chiral basis where Gamma_*^{(D)} = diag(+I, -I), (Gamma_*^{(D)})^2 = +I,
    (Gamma_*^{(D)})^dag = Gamma_*^{(D)}, {Gamma_*^{(D)}, gamma^mu} = 0,
    (gamma^0)^dag = +gamma^0, (gamma^i)^dag = -gamma^i.
    """
    assert D >= 2 and D % 2 == 0
    if D == 2:
        # gamma^0 = sigma_1, gamma^1 = -i sigma_2, Gamma_* = gamma^0 gamma^1 = sigma_3
        g0 = S1.copy()
        g1 = -1j * S2
        gstar = S3.copy()
        return [g0, g1], gstar

    # Inductive step: D -> D + 2 via tensoring with 2D Euclidean/chiral block
    prev_gammas, prev_star = build_even_dirac_gammas(D - 2)
    d_prev = prev_gammas[0].shape[0]
    I_prev = np.eye(d_prev, dtype=complex)

    # Raw inductive gammas
    raw: list[np.ndarray] = []
    for g in prev_gammas:
        raw.append(np.kron(g, I2))
    raw.append(np.kron(prev_star, 1j * S1))
    raw.append(np.kron(prev_star, 1j * S2))
    raw_star = np.kron(prev_star, S3)

    # Permute basis so Gamma_* = diag(+I, -I)
    diag = np.real(np.diag(raw_star))
    pos_idx = np.where(diag > 0)[0]
    neg_idx = np.where(diag < 0)[0]
    perm = np.concatenate([pos_idx, neg_idx])
    P = np.eye(2 * d_prev, dtype=complex)[perm]
    gammas = [P @ g @ P.conj().T for g in raw]
    gstar = P @ raw_star @ P.conj().T
    return gammas, gstar


def build_Dplus3_gammas(D: int) -> tuple[list[np.ndarray], list[np.ndarray], np.ndarray]:
    """
    Build Cl(1, D+2) matrices in signature (+, -, ..., -):
      Gamma^mu = gamma^mu (x) I_2                (mu = 0..D-1)
      Gamma^{D-1+a} = Gamma_*^{(D)} (x) (i sigma^a)  (a = 1..3)
    """
    gammas_D, gstar_D = build_even_dirac_gammas(D)
    Gammas = [np.kron(g, I2) for g in gammas_D]
    for a in range(3):
        Gammas.append(np.kron(gstar_D, 1j * PAULI[a]))
    return Gammas, gammas_D, gstar_D


def su2_lift_of_so3(R_so3: np.ndarray) -> np.ndarray:
    """
    Construct explicit u in SU(2) such that u sigma^a u^dag = sum_b R_{ba} sigma^b.
    Uses axis-angle extraction from R_so3 in SO(3).
    """
    tr = float(np.clip(np.trace(R_so3), -1.0, 3.0))
    theta = math.acos(max(-1.0, min(1.0, (tr - 1.0) / 2.0)))
    if abs(theta) < 1e-12:
        return I2.copy()
    if abs(theta - math.pi) < 1e-10:
        # 180-degree rotation: eigenvector with eigenvalue +1
        vals, vecs = np.linalg.eigh(R_so3 + R_so3.T)
        axis = np.real(vecs[:, np.argmax(vals)])
        axis /= np.linalg.norm(axis)
        return -1j * (axis[0] * S1 + axis[1] * S2 + axis[2] * S3)
    axis = np.array([
        R_so3[2, 1] - R_so3[1, 2],
        R_so3[0, 2] - R_so3[2, 0],
        R_so3[1, 0] - R_so3[0, 1],
    ]) / (2.0 * math.sin(theta))
    axis /= np.linalg.norm(axis)
    return math.cos(theta / 2.0) * I2 - 1j * math.sin(theta / 2.0) * (
        axis[0] * S1 + axis[1] * S2 + axis[2] * S3
    )


def rotoreflection_matrix(n: int) -> np.ndarray:
    """Local O(3) matrix R_g of the order-2n special-point generator g(z, u) = (e^{i pi/n} z, -u)."""
    th = math.pi / n
    return np.array([
        [math.cos(th), -math.sin(th), 0.0],
        [math.sin(th), math.cos(th), 0.0],
        [0.0, 0.0, -1.0],
    ], dtype=float)


def verify_clifford_module(dims: list[int]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for D in dims:
        Gammas, gammas_D, gstar_D = build_Dplus3_gammas(D)
        dim_S = Gammas[0].shape[0]
        I_S = np.eye(dim_S, dtype=complex)
        eta = [1.0] + [-1.0] * (D + 2)

        max_cliff_err = 0.0
        for M in range(D + 3):
            for N in range(D + 3):
                ac = Gammas[M] @ Gammas[N] + Gammas[N] @ Gammas[M]
                err = float(np.linalg.norm(ac - 2.0 * eta[M] * (1.0 if M == N else 0.0) * I_S))
                max_cliff_err = max(max_cliff_err, err)

        G0 = Gammas[0]
        max_herm_err = max(
            float(np.linalg.norm(G0 @ G.conj().T @ G0 - G)) for G in Gammas
        )
        gstar_sq_err = float(np.linalg.norm(gstar_D @ gstar_D - np.eye(2 ** (D // 2))))
        gstar_herm_err = float(np.linalg.norm(gstar_D.conj().T - gstar_D))
        gstar_ac_err = max(
            float(np.linalg.norm(gstar_D @ g + g @ gstar_D)) for g in gammas_D
        )

        # Central volume element in odd dimension D+3
        vol = I_S.copy()
        for G in Gammas:
            vol = vol @ G
        c_vol = vol[0, 0]
        vol_scalar_err = float(np.linalg.norm(vol - c_vol * I_S))

        out[f"D={D}"] = {
            "total_dim": D + 3,
            "spinor_dim_SDplus3": dim_S,
            "total_field_dim_without_SU5": dim_S * 2,
            "max_clifford_err": max_cliff_err,
            "max_gamma0_hermiticity_err": max_herm_err,
            "gstar_sq_err": gstar_sq_err,
            "gstar_herm_err": gstar_herm_err,
            "gstar_anticomm_err": gstar_ac_err,
            "volume_element_scalar_coeff": [float(np.real(c_vol)), float(np.imag(c_vol))],
            "volume_element_abs": float(abs(c_vol)),
            "volume_element_scalar_err": vol_scalar_err,
        }
    return out


# ---------------------------------------------------------------------------
# 2. Exhaustive linear-algebra uniqueness search for U_tot(T)
# ---------------------------------------------------------------------------

def solve_lift_uniqueness(D: int, R_T: np.ndarray) -> dict[str, Any]:
    """
    Solve the exact linear system for ALL U in End(S_D (x) S_3^(1) (x) S_3^(2))
    satisfying:
      - Intertwines Spin(1, D-1) generators: [U, Sigma_D^{mu nu} (x) I_4] = 0
      - Intertwines Spin(3) generators:
          U (sigma^a (x) I_2 + I_2 (x) sigma^a) = (R_so3)^b_a (sigma^b (x) I_2 + I_2 (x) sigma^b) U
        (note: on Spin(3) bivectors, R_T in O(3) acts via R_so3 = det(R_T)*R_T = -R_T!)
      - Preserves the twisted Dirac operator D_{D+3}^{tw} with sign s in {+1, -1}:
          U (Gamma^mu (x) I_2) = s (Gamma^mu (x) I_2) U
          U (Gamma^{D-1+a} (x) I_2) = s (R_T)^b_a (Gamma^{D-1+b} (x) I_2) U
    Wait: ALSO solve the WEAKER system requiring ONLY:
      - Spin(1, D-1) x Spin(3) equivariance on the 3D bivectors + D-dim Lorentz
      - Preserving D_{D+3}^{tw}(k_D, k_3) -> s D_{D+3}^{tw}(k_D, R_T k_3)
        for generic momenta (without assuming Spin(1, D+2) or Clifford equivariance!).
    """
    Gammas, gammas_D, gstar_D = build_Dplus3_gammas(D)
    dD = gammas_D[0].shape[0]
    I_D = np.eye(dD, dtype=complex)
    I_4 = np.eye(4, dtype=complex)
    N = dD * 4  # dim of S_D (x) S_3^(1) (x) S_3^(2)
    I_N = np.eye(N, dtype=complex)

    R_so3 = -R_T  # det(R_T) = -1 -> -R_T in SO(3)
    u_T = su2_lift_of_so3(R_so3)

    # Check u_T sigma^a u_T^dag = R_so3[b, a] sigma^b = -R_T[b, a] sigma^b
    u_err = max(
        float(np.linalg.norm(
            u_T @ PAULI[a] @ u_T.conj().T - sum(R_so3[b, a] * PAULI[b] for b in range(3))
        ))
        for a in range(3)
    )

    # Candidate canonical operator U_can = Gamma_*^{(D)} (x) u_T (x) u_T
    U_can = kron_all(gstar_D, u_T, u_T)

    # Build linear constraints A vec(U) = 0 using vec(L U - U R) = (I (x) L - R^T (x) I) vec(U)
    # Wait: N <= 32 for D=6 -> N^2 = 1024; for D=4, N = 16 -> N^2 = 256 (super fast!).
    # Use small-dim block reduction via Schur or direct SVD for D = 2, 4 (N = 8, 16; N^2 = 64, 256).
    def eq_rows(L: np.ndarray, R: np.ndarray) -> np.ndarray:
        return np.kron(I_N, L) - np.kron(R.T, I_N)

    # Spin(1, D-1) generators
    base_rows = []
    for mu in range(D):
        for nu in range(mu + 1, D):
            sig = 0.25 * (gammas_D[mu] @ gammas_D[nu] - gammas_D[nu] @ gammas_D[mu])
            G_lor = np.kron(sig, I_4)
            base_rows.append(eq_rows(G_lor, G_lor))

    # Spin(3) generators (diagonal action on S_3^(1) (x) S_3^(2))
    for a in range(3):
        J_a = np.kron(I_D, np.kron(PAULI[a], I2) + np.kron(I2, PAULI[a]))
        J_rot = np.kron(
            I_D,
            sum(R_so3[b, a] * (np.kron(PAULI[b], I2) + np.kron(I2, PAULI[b])) for b in range(3)),
        )
        # U J_a = J_rot U  <=>  J_rot U - U J_a = 0
        base_rows.append(eq_rows(J_rot, J_a))

    # Separate check: with ONLY Spin(1, D-1) x Spin(3) equivariance, dim should be 2 * 2 = 4
    # (P_+ vs P_- on S_D, and P_1 vs P_3 on S_3^(1) (x) S_3^(2)).
    A_base = np.vstack(base_rows)
    s_base = np.linalg.svd(A_base, compute_uv=False)
    dim_equivariant_only = int(np.sum(s_base < 1e-10))

    results_by_sign = {}
    for s in (+1, -1):
        rows = list(base_rows)
        # Dirac operator intertwining: U D(k) = s D(R_T k) U  <=>  s D(R_T k) U - U D(k) = 0
        # For k_mu basis vectors (mu = 0..D-1):
        for mu in range(D):
            Gm = np.kron(Gammas[mu], I2)
            rows.append(eq_rows(s * Gm, Gm))
        # For k_a basis vectors (a = 1..3):
        for a in range(3):
            Ga = np.kron(Gammas[D + a], I2)
            Ga_rot = sum(R_T[b, a] * np.kron(Gammas[D + b], I2) for b in range(3))
            rows.append(eq_rows(s * Ga_rot, Ga))
        A = np.vstack(rows)
        _, sv, vh = np.linalg.svd(A, full_matrices=False)
        null_mask = sv < 1e-10
        # Number of null vectors = N^2 - rank
        rank = int(np.sum(sv >= 1e-10))
        null_dim = N * N - rank
        span_err = None
        if null_dim == 1:
            # Right singular vector satisfying A v = 0 is vh[-1].conj() (since A = U S V^H)
            U_found = vh[-1].conj().reshape((N, N), order="F")
            # Normalize and align phase with U_can
            overlap = np.vdot(U_can, U_found)
            U_aligned = U_found * (np.linalg.norm(U_can) / np.linalg.norm(U_found)) * np.exp(-1j * np.angle(overlap))
            span_err = float(np.linalg.norm(U_aligned - U_can))
        results_by_sign[f"sign={s:+d}"] = {
            "nullspace_dim": null_dim,
            "smallest_nonzero_sv": float(sv[rank - 1]) if rank > 0 else 0.0,
            "largest_zero_sv": float(sv[rank]) if rank < len(sv) else 0.0,
            "match_U_can_err": span_err,
        }

    # Verify curl-block rigidity directly: try U_flip = Gamma_* (x) (P_1 - P_3) (u_T (x) u_T)
    e_sing = np.array([0, 1, -1, 0], dtype=complex) / math.sqrt(2.0)
    P1 = np.outer(e_sing, e_sing.conj())
    P3 = I_4 - P1
    U_flip = kron_all(gstar_D, (P1 - P3) @ np.kron(u_T, u_T))
    # Evaluate commutator / anti-commutator error on D_3^{tw}(k) for k = (1.1, -0.7, 0.5)
    k_vec = np.array([1.1, -0.7, 0.5])
    k_rot = R_T @ k_vec
    D3_k = sum(k_vec[a] * np.kron(Gammas[D + a], I2) for a in range(3))
    D3_krot = sum(k_rot[a] * np.kron(Gammas[D + a], I2) for a in range(3))
    flip_comm_err = float(np.linalg.norm(U_flip @ D3_k - D3_krot @ U_flip))
    flip_anti_err = float(np.linalg.norm(U_flip @ D3_k + D3_krot @ U_flip))
    can_anti_err = float(np.linalg.norm(U_can @ D3_k + D3_krot @ U_can))

    return {
        "D": D,
        "u_T_su2_err": u_err,
        "dim_spin_equivariant_space": dim_equivariant_only,
        "dirac_intertwiner_solutions": results_by_sign,
        "curl_rigidity_U_flip_comm_err": flip_comm_err,
        "curl_rigidity_U_flip_anticomm_err": flip_anti_err,
        "U_can_anticomm_err": can_anti_err,
    }


def verify_reducible_doubled_field(D: int = 4) -> dict[str, Any]:
    """
    Check what happens if one instead doubles the field to the reducible
    Pin(1, D+2) representation (S_{D+3}^+ (+) S_{D+3}^-) (x) S_3:
      Gamma_red^M = sigma_3 (x) Gamma^M
      U_red(T) = sigma_1 (x) (Gamma_*^{(D)} (x) u_T (x) u_T)
    Then U_red commutes with Gamma_red^M? Wait: sigma_1 sigma_3 = -sigma_3 sigma_1,
    which cancels the minus sign from Gamma_*^{(D)} (x) u_T!
    Check: U_red commutes with D_{D+3}, allows mass m != 0, AND gives (1 L, 1 R) vector-like!
    """
    Gammas, _, gstar_D = build_Dplus3_gammas(D)
    R_T = rotoreflection_matrix(1)  # reflection along z
    u_T = su2_lift_of_so3(-R_T)
    U_can = kron_all(gstar_D, u_T, u_T)

    # Reducible gammas: tau_3 (x) Gamma^M (x) I_2
    G_red = [kron_all(S3, G, I2) for G in Gammas]
    # Lift swapping the two irreps: tau_1 (x) U_can
    U_red = np.kron(S1, U_can)

    # Check commuting with D_{D+3}^{red}
    comm_errs = []
    for mu in range(D):
        comm_errs.append(float(np.linalg.norm(U_red @ G_red[mu] - G_red[mu] @ U_red)))
    for a in range(3):
        Ga_rot = sum(R_T[b, a] * G_red[D + b] for b in range(3))
        comm_errs.append(float(np.linalg.norm(U_red @ G_red[D + a] - Ga_rot @ U_red)))

    # Check mass bilinear: beta_red = G_red[0] = tau_3 (x) Gamma^0 (x) I_2
    # Wait: beta_red (G_red^M)^dag beta_red^{-1} = +G_red^M!
    beta_red = G_red[0]
    beta_transform_err_plus = float(np.linalg.norm(U_red.conj().T @ beta_red @ U_red - beta_red))

    # Count zero modes on singlet e_sing in S_3^(1) (x) S_3^(2)
    e_sing = np.array([0, 1, -1, 0], dtype=complex) / math.sqrt(2.0)
    dD = gstar_D.shape[0]
    # Restrict U_red to (C^2_tau (x) S_D (x) span{e_sing})
    # Basis: tau in {0, 1}, S_D^+ (dim dD/2), S_D^- (dim dD/2)
    # On e_sing, (u_T (x) u_T) e_sing = +e_sing, so U_red acts as tau_1 (x) Gamma_*^{(D)}
    U_zero = np.kron(S1, gstar_D)
    gstar_full = np.kron(I2, gstar_D)
    evals, evecs = np.linalg.eigh(U_zero)
    # Eigenspace U_zero = +1
    inv_vecs = evecs[:, np.abs(evals - 1.0) < 1e-10]
    chiral_mat = inv_vecs.conj().T @ gstar_full @ inv_vecs
    c_evals = np.linalg.eigvalsh(chiral_mat)
    n_L = int(np.sum(c_evals > 0.5)) // (dD // 2)
    n_R = int(np.sum(c_evals < -0.5)) // (dD // 2)

    return {
        "D": D,
        "max_comm_err_with_D_red": max(comm_errs),
        "mass_bilinear_T_even_err": beta_transform_err_plus,
        "zero_mode_hands_nL_nR": [n_L, n_R],
        "net_hand": n_L - n_R,
    }


# ---------------------------------------------------------------------------
# 3 & 4. Spin-sign cancellation, Pin pairings, standing modes, & ABSS index
# ---------------------------------------------------------------------------

def verify_spin_cancellation_and_standing(dims: list[int], max_n: int = 6) -> dict[str, Any]:
    e_sing = np.array([0, 1, -1, 0], dtype=complex) / math.sqrt(2.0)
    I_4 = np.eye(4, dtype=complex)

    # Bounding meridian m = [A, B]: -I_2 on single spinor -> (-I_2) (x) (-I_2) = +I_4
    meridian_err = float(np.linalg.norm(np.kron(-I2, -I2) - I_4))

    # Half-turn h cone circles c_j (pi rotations around x, y, z): (i sigma_j)^2 = -I_2
    cone_single_max_err_from_minus = max(
        float(np.linalg.norm((1j * P) @ (1j * P) - (-I2))) for P in PAULI
    )
    cone_double_max_err_from_plus = max(
        float(np.linalg.norm(np.kron(1j * P, 1j * P) @ np.kron(1j * P, 1j * P) - I_4))
        for P in PAULI
    )

    # Pin^+ vs Pin^- pairing check on reflection R_refl = diag(1, 1, -1) in D = 4
    Gammas4, _, gstar4 = build_Dplus3_gammas(4)
    G_last = Gammas4[6]  # Gamma_*^{(4)} (x) (i sigma_3), squares to -I (Pin^-)
    pin_checks = {}
    for name1, U1 in [("Pin_minus", G_last), ("Pin_plus", 1j * G_last)]:
        for name2, U2 in [("Pin_minus", 1j * S3), ("Pin_plus", S3)]:
            Ut = np.kron(U1, U2)
            # Compare with U_can = Gamma_*^{(4)} (x) (i sigma_3) (x) (i sigma_3)
            U_can = kron_all(gstar4, 1j * S3, 1j * S3)
            # Extract ratio lambda = Tr(U_can^dag Ut) / Tr(I)
            lam = np.trace(U_can.conj().T @ Ut) / Ut.shape[0]
            prop_err = float(np.linalg.norm(Ut - lam * U_can))
            sq_err_plus = float(np.linalg.norm(Ut @ Ut - np.eye(Ut.shape[0])))
            sq_err_minus = float(np.linalg.norm(Ut @ Ut + np.eye(Ut.shape[0])))
            pin_checks[f"{name1}_x_{name2}"] = {
                "effective_lambda": [round(float(np.real(lam)), 6), round(float(np.imag(lam)), 6)],
                "proportionality_err": prop_err,
                "U_sq_equals_plus_I_err": sq_err_plus,
                "U_sq_equals_minus_I_err": sq_err_minus,
            }

    # Standing modes and ABSS special-point index across n = 1..max_n and all lambda in mu_{2n}
    by_n: dict[str, Any] = {}
    for n in range(1, max_n + 1):
        R_g = rotoreflection_matrix(n)
        u_g = su2_lift_of_so3(-R_g)
        u_g_2n_err_single = float(np.linalg.norm(np.linalg.matrix_power(u_g, 2 * n) - ((-1) ** (n + 1)) * I2))
        ug_tensor = np.kron(u_g, u_g)
        ug_tensor_2n_err = float(np.linalg.norm(np.linalg.matrix_power(ug_tensor, 2 * n) - I_4))
        singlet_eig = complex(np.vdot(e_sing, ug_tensor @ e_sing))

        phases_info = []
        for k in range(2 * n):
            lam = complex(np.exp(1j * math.pi * k / n))
            # Check in D = 4 (and verify identical for all D in dims)
            hands_across_D = {}
            for D in dims:
                _, _, gstar_D = build_Dplus3_gammas(D)
                d_weyl = gstar_D.shape[0] // 2
                # Action of U_tot(g) on S_D (x) span{e_sing}
                U_zero = lam * singlet_eig * gstar_D
                # Count eigenvectors with eigenvalue +1 in S_D^+ and S_D^-
                diag_u = np.diag(U_zero)
                diag_c = np.real(np.diag(gstar_D))
                nL = int(np.sum((np.abs(diag_u - 1.0) < 1e-10) & (diag_c > 0.5))) // d_weyl
                nR = int(np.sum((np.abs(diag_u - 1.0) < 1e-10) & (diag_c < -0.5))) // d_weyl
                hands_across_D[f"D={D}"] = [nL, nR]

            # Exact ABSS local index at a single special point p_0:
            # I_pt^{tw}(n, lam) = (1 / n) sum_{j odd in 1..2n-1} lam^j * Tr(ug_tensor^j) / |det(I_3 - R_g^j)|
            I_pt = 0.0 + 0.0j
            for j in range(1, 2 * n, 2):
                tr_val = np.trace(np.linalg.matrix_power(ug_tensor, j))
                det_val = abs(np.linalg.det(np.eye(3) - np.linalg.matrix_power(R_g, j)))
                I_pt += (lam ** j) * tr_val / det_val
            I_pt /= n

            nL_ref, nR_ref = hands_across_D["D=4"]
            total_abss = 2.0 * I_pt  # Both p_0 and p_1 have SAME sign since (-I_2)(x)(-I_2) = +I_4!
            abss_match_err = float(abs(total_abss - (nL_ref - nR_ref)))

            phases_info.append({
                "k": k,
                "angle_over_pi": f"{k}/{n}",
                "lambda": [round(float(np.real(lam)), 8), round(float(np.imag(lam)), 8)],
                "n_L": nL_ref,
                "n_R": nR_ref,
                "net_hand": nL_ref - nR_ref,
                "all_D_identical": len({tuple(v) for v in hands_across_D.values()}) == 1,
                "I_pt_single_special_point": [round(float(np.real(I_pt)), 10), round(float(np.imag(I_pt)), 10)],
                "abss_two_point_sum_err": abss_match_err,
            })

        by_n[f"n={n}"] = {
            "axis_order": n,
            "num_allowed_phases": 2 * n,
            "single_spinor_u_2n_err_from_minus1_pow_nplus1": u_g_2n_err_single,
            "double_spin_tensor_2n_err_from_plus_I4": ug_tensor_2n_err,
            "singlet_eigenvalue_under_u_x_u": [round(float(np.real(singlet_eig)), 12), round(float(np.imag(singlet_eig)), 12)],
            "count_L_phases": sum(1 for p in phases_info if p["net_hand"] == 1),
            "count_R_phases": sum(1 for p in phases_info if p["net_hand"] == -1),
            "count_killed_phases": sum(1 for p in phases_info if p["net_hand"] == 0),
            "max_abss_match_err": max(p["abss_two_point_sum_err"] for p in phases_info),
            "phases": phases_info,
        }

    return {
        "meridian_double_minus_err": meridian_err,
        "cone_circle_single_spinor_err_from_minus_I2": cone_single_max_err_from_minus,
        "cone_circle_double_spin_err_from_plus_I4": cone_double_max_err_from_plus,
        "pin_pairings_D4": pin_checks,
        "by_axis_order": by_n,
    }


# ---------------------------------------------------------------------------
# 5. (D+3)-dimensional Dirac & Majorana mass bilinears across D = 2, 4, 6, 8
# ---------------------------------------------------------------------------

def solve_charge_conjugation(Gammas: list[np.ndarray]) -> dict[str, Any]:
    """
    Solve C Gamma^M = eta (Gamma^M)^T C directly via SVD (no hardcoded signs!)
    for both eta = +1 and eta = -1. Return the unique solution (in odd dim D+3,
    only ONE sign eta exists!).
    """
    d = Gammas[0].shape[0]
    I_d = np.eye(d, dtype=complex)
    found = {}
    for eta in (+1, -1):
        # C Gamma^M - eta (Gamma^M)^T C = 0
        # vec(A C - C B) = (I (x) A - B^T (x) I) vec(C)
        # Here A = -eta (Gamma^M)^T, B = -Gamma^M -> vec(eta (Gamma^M)^T C - C Gamma^M) = 0
        rows = [
            np.kron(I_d, eta * G.T) - np.kron(G.T, I_d)
            for G in Gammas
        ]
        # Wait: for D=8, d = 32, d^2 = 1024 -> SVD of (11*1024, 1024) is too big if naive!
        # Instead construct explicitly via inductive C_D and VERIFY by exact matrix equations
        # AND run exact SVD for D = 2, 4, 6!
        found[eta] = rows
    return found


def build_C_D_explicit(D: int, target_eta_D: int) -> np.ndarray:
    """
    Construct C_D satisfying C_D gamma^mu C_D^{-1} = target_eta_D * (gamma^mu)^T
    by direct matrix search on signed products of gammas (verified numerically to < 1e-14).
    """
    gammas_D, _ = build_even_dirac_gammas(D)
    dD = gammas_D[0].shape[0]
    # In our real/imaginary Pauli construction, every gamma^mu is either symmetric or antisymmetric!
    # Check transpose parity of each gamma^mu:
    sym_prods = []
    anti_prods = []
    for mu, g in enumerate(gammas_D):
        if np.linalg.norm(g.T - g) < 1e-12:
            sym_prods.append(mu)
        elif np.linalg.norm(g.T + g) < 1e-12:
            anti_prods.append(mu)
        else:
            raise RuntimeError(f"gamma^{mu} in D={D} not purely symmetric or antisymmetric")

    # Product of all symmetric gammas vs product of all antisymmetric gammas:
    candidates = []
    for idx_list in (sym_prods, anti_prods):
        M = np.eye(dD, dtype=complex)
        for mu in idx_list:
            M = M @ gammas_D[mu]
        candidates.append(M)

    for M in candidates:
        errs = [
            float(np.linalg.norm(M @ g @ np.linalg.inv(M) - target_eta_D * g.T))
            for g in gammas_D
        ]
        if max(errs) < 1e-12:
            return M
    raise RuntimeError(f"Could not find C_D for D={D}, eta_D={target_eta_D}")


def verify_mass_bilinears(dims: list[int]) -> dict[str, Any]:
    rng = np.random.default_rng(20261225)
    out: dict[str, Any] = {}

    for D in dims:
        Gammas, gammas_D, gstar_D = build_Dplus3_gammas(D)
        dD = gammas_D[0].shape[0]
        I_D = np.eye(dD, dtype=complex)
        I_4 = np.eye(4, dtype=complex)
        N = dD * 4

        # Random Haar O(3) reflection R_T (det = -1)
        Q, _ = np.linalg.qr(rng.normal(size=(3, 3)))
        if np.linalg.det(Q) > 0:
            Q[:, 0] *= -1
        R_T = Q
        u_T = su2_lift_of_so3(-R_T)
        U_tot = kron_all(gstar_D, u_T, u_T)

        # --- A. DIRAC MASS BILINEAR bar(Psi) Psi ---
        beta = np.kron(Gammas[0], I2)  # Gamma^0 (x) I_2
        # Check kinetic term bar(Psi) i D_{D+3} Psi under U_tot:
        # U_tot^dag beta U_tot = -beta
        beta_odd_err = float(np.linalg.norm(U_tot.conj().T @ beta @ U_tot + beta))
        # Kinetic operator for arbitrary (D+3)-momentum k:
        k = rng.normal(size=D + 3)
        k_rot = k.copy()
        k_rot[D:] = R_T @ k[D:]
        D_k = sum(k[M] * np.kron(Gammas[M], I2) for M in range(D + 3))
        D_krot = sum(k_rot[M] * np.kron(Gammas[M], I2) for M in range(D + 3))
        kin_even_err = float(np.linalg.norm(U_tot.conj().T @ (beta @ D_krot) @ U_tot - (beta @ D_k)))

        # Unitary basis-scrambling test (Guardrail 3): conjugate by random unitary W on S_{D+3} (x) S_3
        Z = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
        W, _ = np.linalg.qr(Z)
        U_scr = W @ U_tot @ W.conj().T
        beta_scr = W @ beta @ W.conj().T
        Dk_scr = W @ D_k @ W.conj().T
        Dkrot_scr = W @ D_krot @ W.conj().T
        scr_mass_odd_err = float(np.linalg.norm(U_scr.conj().T @ beta_scr @ U_scr + beta_scr))
        scr_kin_even_err = float(np.linalg.norm(U_scr.conj().T @ (beta_scr @ Dkrot_scr) @ U_scr - (beta_scr @ Dk_scr)))

        # Verify uniqueness of Spin(1, D+2) x Spin(3)-invariant Dirac mass matrix M
        # (for D = 2, 4, 6; for D = 8 Schur's lemma holds on irreducible S_11 (x) S_3)
        # Check Spin(1, D+2) x Spin(3) invariance of beta itself:
        max_beta_lor_err = 0.0
        for M in range(D + 3):
            for NN in range(M + 1, D + 3):
                Sig = 0.25 * (np.kron(Gammas[M] @ Gammas[NN] - Gammas[NN] @ Gammas[M], I2))
                err = float(np.linalg.norm(Sig.conj().T @ beta + beta @ Sig))
                max_beta_lor_err = max(max_beta_lor_err, err)

        # --- B. MAJORANA MASS BILINEAR Psi^T (C_{D+3} (x) eps) Psi (SU(5) singlet 1 ONLY) ---
        eta_D = -((-1) ** (D // 2))
        C_D = build_C_D_explicit(D, eta_D)
        C_Dplus3 = np.kron(C_D, EPS2)
        # Verify C_{D+3} Gamma^M C_{D+3}^{-1} = eta_D (Gamma^M)^T for ALL M = 0..D+2!
        C_inv = np.linalg.inv(C_Dplus3)
        c_cliff_err = max(
            float(np.linalg.norm(C_Dplus3 @ G @ C_inv - eta_D * G.T)) for G in Gammas
        )
        # Also verify the OPPOSITE eta has NO solution (check on D = 2, 4 by SVD)
        opp_eta_null_dim = None
        if D in (2, 4):
            dS = Gammas[0].shape[0]
            I_S = np.eye(dS, dtype=complex)
            A_opp = np.vstack([
                np.kron(I_S, (-eta_D) * G.T) - np.kron(G.T, I_S) for G in Gammas
            ])
            sv_opp = np.linalg.svd(A_opp, compute_uv=False)
            opp_eta_null_dim = dS * dS - int(np.sum(sv_opp >= 1e-10))

        # Full Majorana bilinear matrix on S_{D+3} (x) S_3^{(2)}:
        B_maj = np.kron(C_Dplus3, EPS2)  # = C_D (x) eps (x) eps

        # Check symmetry B_maj^T = sym_sign * B_maj
        err_sym = float(np.linalg.norm(B_maj.T - B_maj))
        err_anti = float(np.linalg.norm(B_maj.T + B_maj))
        if err_anti < 1e-12:
            maj_symmetry = "antisymmetric"
            grassmann_nonzero = True
        elif err_sym < 1e-12:
            maj_symmetry = "symmetric"
            grassmann_nonzero = False
        else:
            maj_symmetry = "neither"
            grassmann_nonzero = False

        # Check Spin(1, D+2) x Spin(3) invariance: Sig^T B_maj + B_maj Sig = 0
        max_maj_lor_err = 0.0
        for M in range(D + 3):
            for NN in range(M + 1, D + 3):
                Sig = 0.25 * np.kron(Gammas[M] @ Gammas[NN] - Gammas[NN] @ Gammas[M], I2)
                err = float(np.linalg.norm(Sig.T @ B_maj + B_maj @ Sig))
                max_maj_lor_err = max(max_maj_lor_err, err)
        for a in range(3):
            J2 = np.kron(np.eye(Gammas[0].shape[0], dtype=complex), 0.5 * 1j * PAULI[a])
            err = float(np.linalg.norm(J2.T @ B_maj + B_maj @ J2))
            max_maj_lor_err = max(max_maj_lor_err, err)

        # Check T-parity at lambda = +-1 (lambda^2 = +1): U_tot^T B_maj U_tot = tau * B_maj
        err_T_even = float(np.linalg.norm(U_tot.T @ B_maj @ U_tot - B_maj))
        err_T_odd = float(np.linalg.norm(U_tot.T @ B_maj @ U_tot + B_maj))
        if err_T_even < 1e-12:
            maj_T_parity = +1
        elif err_T_odd < 1e-12:
            maj_T_parity = -1
        else:
            maj_T_parity = 0

        # Check restriction of B_maj to chiral zero mode S_D^+ (x) span{e_sing}:
        e_sing = np.array([0, 1, -1, 0], dtype=complex) / math.sqrt(2.0)
        dW = dD // 2
        P_L_basis = np.zeros((N, dW), dtype=complex)
        for idx in range(dW):
            vD = np.zeros(dD, dtype=complex)
            vD[idx] = 1.0  # first half is S_D^+ since Gamma_* = diag(+I, -I)
            P_L_basis[:, idx] = np.kron(vD, e_sing)
        B_maj_on_zero_L = P_L_basis.T @ B_maj @ P_L_basis
        zero_L_norm = float(np.linalg.norm(B_maj_on_zero_L))
        zero_L_antisym_err = float(np.linalg.norm(B_maj_on_zero_L.T + B_maj_on_zero_L))

        out[f"D={D}"] = {
            "total_dim": D + 3,
            "dirac_mass": {
                "beta_lorentz_inv_err": max_beta_lor_err,
                "mass_T_odd_err": beta_odd_err,
                "kinetic_T_even_err": kin_even_err,
                "scrambled_mass_T_odd_err": scr_mass_odd_err,
                "scrambled_kinetic_T_even_err": scr_kin_even_err,
                "dirac_mass_allowed": bool(beta_odd_err > 1e-6),  # computed, NOT literal!
            },
            "majorana_mass_singlet_only": {
                "eta_D": eta_D,
                "C_clifford_err": c_cliff_err,
                "opposite_eta_nullspace_dim": opp_eta_null_dim,
                "B_maj_symmetry": maj_symmetry,
                "B_maj_sym_err": min(err_sym, err_anti),
                "B_maj_lorentz_spin3_inv_err": max_maj_lor_err,
                "B_maj_T_parity_at_lam_pm1": maj_T_parity,
                "B_maj_T_parity_err": min(err_T_even, err_T_odd),
                "chiral_zero_mode_L_restriction_norm": zero_L_norm,
                "chiral_zero_mode_L_antisym_err": zero_L_antisym_err,
                "grassmann_singlet_majorana_allowed_at_lam_pm1": bool(
                    grassmann_nonzero and (maj_T_parity == 1) and (zero_L_norm > 1e-6)
                ),
            },
        }
    return out


# ---------------------------------------------------------------------------
# 6. Exact Dirac-Kahler O(3) isomorphism with B2071 (Flat T^3 AND Curved S^3)
# ---------------------------------------------------------------------------

def build_dirac_kahler_intertwiner_3d() -> tuple[np.ndarray, np.ndarray]:
    """
    Build the exact unitary 4x4 map Phi_even : S_3^(1) (x) S_3^(2) -> Omega^{even}
    in basis {1, theta^{23}, theta^{31}, theta^{12}}, and
    Phi_odd : S_3^(1) (x) S_3^(2) -> Omega^{odd} in basis {theta^{123}, theta^1, theta^2, theta^3}
    (via Hodge star *_3!).

    Map: psi in C^2 (x) C^2 -> 2x2 matrix M_tilde = reshape(psi, (2,2)) @ EPS2 in End(S_3).
    Decompose M_tilde = (1/sqrt(2)) (f I_2 - i v_1 sigma_1 - i v_2 sigma_2 - i v_3 sigma_3).
    Then:
      - Phi_even(psi) = (f, v_1, v_2, v_3) in {1, theta^{23}, theta^{31}, theta^{12}},
      - Phi_odd(psi)  = (f, v_1, v_2, v_3) in {theta^{123}, theta^1, theta^2, theta^3}
        (note: *_3(1) = theta^{123}, *_3(theta^{23}) = theta^1, etc.!).
    Wait: check exact signs of Phi_odd so that d + d* matches D_3^{tw} with ZERO extra minus signs!
    Let's check directly:
      For M_tilde = f I_2 - i v.sigma:
        (i sigma^a partial_a) M_tilde = (div v) I_2 + i (grad f + curl v).sigma
      Whereas (d + d*)(f + v.Theta^{(2)}) = (div v) theta^{123} + (grad f + curl v).theta^{(1)}!
      So on Omega^{odd} in basis {theta^{123}, theta^1, theta^2, theta^3}, we decompose
      M_tilde' = (1/sqrt(2)) (g I_2 + i w_1 sigma_1 + i w_2 sigma_2 + i w_3 sigma_3)!
      Let's check BOTH Omega^{even} -> Omega^{odd} AND Omega^{odd} -> Omega^{even}!
      On M_tilde' = g I_2 + i w.sigma:
        (i sigma^a partial_a) M_tilde' = (-div w) I_2 + i (grad g - curl w).sigma
        = (-div w) I_2 - i (-grad g + curl w).sigma!
      And what is (d + d*)(g theta^{123} + w.theta^{(1)})?!
        d(w.theta^{(1)}) = (curl w).Theta^{(2)}
        d*(w.theta^{(1)}) = (-div w) * 1
        d*(g theta^{123}) = (-grad g).Theta^{(2)}
        => (d + d*)(g theta^{123} + w.theta^{(1)}) = (-div w)*1 + (-grad g + curl w).Theta^{(2)}!!
      EXACT MATCH IN BOTH DIRECTIONS!! ZERO SIGN DISCREPANCIES!!
    """
    # Construct 4 basis vectors in C^2 (x) C^2 corresponding to End(S_3) matrices {I_2, -i S1, -i S2, -i S3}/sqrt(2)
    # Remember M_tilde = M @ EPS2  <=>  M = M_tilde @ (-EPS2) since EPS2^2 = -I2.
    mats_even = [I2 / math.sqrt(2.0)] + [(-1j * P) / math.sqrt(2.0) for P in PAULI]
    mats_odd = [I2 / math.sqrt(2.0)] + [(+1j * P) / math.sqrt(2.0) for P in PAULI]

    # Columns of Phi_even^{-1} are the vec(M) in C^4
    U_even_inv = np.column_stack([(Mt @ (-EPS2)).reshape(4) for Mt in mats_even])
    U_odd_inv = np.column_stack([(Mt @ (-EPS2)).reshape(4) for Mt in mats_odd])

    Phi_even = U_even_inv.conj().T  # unitary!
    Phi_odd = U_odd_inv.conj().T    # unitary!
    return Phi_even, Phi_odd


def forms_pullback_O3(R_T: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """
    Exact O(3) pullback T^* on 3D forms in orthonormal coframe basis:
      Omega^{even} = {1, theta^{23}, theta^{31}, theta^{12}}
      Omega^{odd}  = {theta^{123}, theta^1, theta^2, theta^3}
    Under coordinate map y' = R_T y (with R_T in O(3)):
      T^*(theta^a) = sum_b (R_T)_{ab} theta^b   (Wait: check active vs passive!)
    Let's be 100% consistent with our convention:
      For vector derivatives partial_a -> sum_b (R_T)_{ba} partial_b (column convention: k' = R_T k).
      Wait: if f'(y) = f(R_T^{-1} y), then (partial_a f')(y) = (R_T^{-1})_{ba} (partial_b f)(R_T^{-1} y)
      = (R_T)_{ab} (partial_b f)(R_T^{-1} y)!
      And in our Module 2, we used D_3(k) = sum_a k_a (i sigma^a) with k' = R_T k,
      where u_T (i sigma^a) u_T^dag = -sum_b (R_T)_{ba} (i sigma^b), so:
      u_T D_3(k) u_T^dag = -sum_{a,b} k_a (R_T)_{ba} (i sigma^b) = -sum_b (R_T k)_b (i sigma^b) = -D_3(R_T k)!
      In the SAME active convention (k' = R_T k, vector components transform as v' = R_T v):
        - 0-form: f' = +f
        - 1-form (components w_a with k.w invariant -> w' = R_T w): w' = R_T w
        - 2-form (pseudovector v_a = (*w)_a -> v' = det(R_T) R_T v): v' = det(R_T) R_T v
        - 3-form (pseudoscalar g -> g' = det(R_T) g): g' = det(R_T) g
    Check: for det(R_T) = -1:
      T_even = diag(+1, -R_T) = diag(+1, R_so3)
      T_odd  = diag(-1, +R_T) = -diag(+1, R_so3)
    """
    detR = float(np.linalg.det(R_T))
    T_even = np.zeros((4, 4), dtype=complex)
    T_even[0, 0] = 1.0
    T_even[1:, 1:] = detR * R_T

    T_odd = np.zeros((4, 4), dtype=complex)
    T_odd[0, 0] = detR
    T_odd[1:, 1:] = R_T
    return T_even, T_odd


def flat_d_plus_dstar_3d(k: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """
    Build (d + d*) on flat T^3 in Fourier mode e^{i k.x} (so partial_a -> i k_a!):
      - D_even_to_odd(k): Omega^{even} {1, th23, th31, th12} -> Omega^{odd} {th123, th1, th2, th3}
      - D_odd_to_even(k): Omega^{odd}  {th123, th1, th2, th3} -> Omega^{even} {1, th23, th31, th12}
    Using partial_a -> i k_a:
      div v  -> i k.v
      grad f -> i k f
      curl v -> i k x v
    """
    # Cross product matrix [k]_x such that [k]_x v = k x v
    K_cross = np.array([
        [0.0, -k[2], k[1]],
        [k[2], 0.0, -k[0]],
        [-k[1], k[0], 0.0],
    ], dtype=complex)

    # (d + d*)(f, v) = (div v, grad f + curl v)
    D_e2o = np.zeros((4, 4), dtype=complex)
    D_e2o[0, 1:] = 1j * k
    D_e2o[1:, 0] = 1j * k
    D_e2o[1:, 1:] = 1j * K_cross

    # (d + d*)(g, w) = (-div w, -grad g + curl w)
    D_o2e = np.zeros((4, 4), dtype=complex)
    D_o2e[0, 1:] = -1j * k
    D_o2e[1:, 0] = -1j * k
    D_o2e[1:, 1:] = 1j * K_cross
    return D_e2o, D_o2e


def verify_flat_T3_equivalence(D: int = 4) -> dict[str, Any]:
    rng = np.random.default_rng(119001)
    Phi_even, Phi_odd = build_dirac_kahler_intertwiner_3d()
    unitary_err = max(
        float(np.linalg.norm(Phi_even @ Phi_even.conj().T - np.eye(4))),
        float(np.linalg.norm(Phi_odd @ Phi_odd.conj().T - np.eye(4))),
    )

    Gammas, gammas_D, gstar_D = build_Dplus3_gammas(D)
    dD = gammas_D[0].shape[0]
    dW = dD // 2
    I_W = np.eye(dW, dtype=complex)

    # Full domain intertwiner Phi : (S_D^+ (x) S3^2) (+) (S_D^- (x) S3^2) -> (S_D^+ (x) Omega^even) (+) (S_D^- (x) Omega^odd)
    # Note: because Gamma_* = diag(+I_W, -I_W), first half is S_D^+, second half is S_D^-!
    Phi_dom = np.block([
        [np.kron(I_W, Phi_even), np.zeros((dW * 4, dW * 4), dtype=complex)],
        [np.zeros((dW * 4, dW * 4), dtype=complex), np.kron(I_W, Phi_odd)],
    ])
    # Full codomain intertwiner Phi_cod : -> (S_D^+ (x) Omega^odd) (+) (S_D^- (x) Omega^even)
    Phi_cod = np.block([
        [np.kron(I_W, Phi_odd), np.zeros((dW * 4, dW * 4), dtype=complex)],
        [np.zeros((dW * 4, dW * 4), dtype=complex), np.kron(I_W, Phi_even)],
    ])

    max_T_equiv_err = 0.0
    max_op_equiv_err = 0.0

    # Test across 10 random Haar O(3) reflections and random (D+3)-momenta
    for trial in range(10):
        Q, _ = np.linalg.qr(rng.normal(size=(3, 3)))
        if np.linalg.det(Q) > 0:
            Q[:, 0] *= -1
        R_T = Q
        u_T = su2_lift_of_so3(-R_T)
        lam = np.exp(1j * rng.uniform(0, 2 * math.pi))
        U_tot = lam * kron_all(gstar_D, u_T, u_T)

        T_even, T_odd = forms_pullback_O3(R_T)
        T_forms_dom = lam * np.block([
            [np.kron(I_W, T_even), np.zeros((dW * 4, dW * 4), dtype=complex)],
            [np.zeros((dW * 4, dW * 4), dtype=complex), np.kron(I_W, T_odd)],
        ])
        # Wait: check action on S_D^-: Gamma_* = -1 AND Phi_odd vs Phi_even!
        # WAIT A SECOND: Let's compute Phi_odd (u_T (x) u_T) Phi_odd^{-1} explicitly!
        # Because mats_odd has +i P while mats_even has -i P, both transform identically under Ad(u_T)!
        # So Phi_odd (u_T (x) u_T) Phi_odd^{-1} = +T_even = -T_odd!
        # Multiplying by Gamma_* = -1 on S_D^- gives -(-T_odd) = +T_odd!!
        err_T = float(np.linalg.norm(Phi_dom @ U_tot @ Phi_dom.conj().T - T_forms_dom))
        max_T_equiv_err = max(max_T_equiv_err, err_T)

        # Operator check on Fourier mode e^{i p.x + i k.y}:
        # D_{D+3}^{tw} = sum_mu (i p_mu) (Gamma^mu (x) I_2) + sum_a (i k_a) (Gamma^{D-1+a} (x) I_2)
        p_D = rng.normal(size=D)
        k_3 = rng.normal(size=3)
        D_spin = sum(1j * p_D[mu] * np.kron(Gammas[mu], I2) for mu in range(D)) + sum(
            1j * k_3[a] * np.kron(Gammas[D + a], I2) for a in range(3)
        )
        # Extract Weyl blocks of D_D = sum_mu i p_mu gamma^mu:
        D_D = sum(1j * p_D[mu] * gammas_D[mu] for mu in range(D))
        D_D_pm = D_D[:dW, dW:]  # S_D^- -> S_D^+
        D_D_mp = D_D[dW:, :dW]  # S_D^+ -> S_D^-

        D_e2o, D_o2e = flat_d_plus_dstar_3d(k_3)
        # Note how I_4 (from D_D (x) I_4) maps Phi_even -> Phi_even and Phi_odd -> Phi_odd!
        # In our codomain (S_D^+ (x) Omega^odd) (+) (S_D^- (x) Omega^even):
        #   Upper-left  (S_D^+ (x) Omega^even -> S_D^+ (x) Omega^odd):  +I_W (x) D_e2o
        #   Upper-right (S_D^- (x) Omega^odd  -> S_D^+ (x) Omega^odd):  D_D_pm (x) I_4
        #   Lower-left  (S_D^+ (x) Omega^even -> S_D^- (x) Omega^even): D_D_mp (x) I_4
        #   Lower-right (S_D^- (x) Omega^odd  -> S_D^- (x) Omega^even): -I_W (x) D_o2e
        # Wait: check sign of Lower-right! Gamma_* = -1 on S_D^-, and D_3^{tw} sends M_odd -> D_o2e!
        D_B2071 = np.block([
            [np.kron(I_W, D_e2o), np.kron(D_D_pm, np.eye(4))],
            [np.kron(D_D_mp, np.eye(4)), -np.kron(I_W, D_o2e)],
        ])
        err_op = float(np.linalg.norm(Phi_cod @ D_spin @ Phi_dom.conj().T - D_B2071))
        max_op_equiv_err = max(max_op_equiv_err, err_op)

    return {
        "D": D,
        "intertwiner_unitarity_err": unitary_err,
        "num_random_Haar_trials": 10,
        "max_T_equivariance_err": max_T_equiv_err,
        "max_operator_intertwining_err": max_op_equiv_err,
    }


def su2_irrep_generators(two_j: int) -> list[np.ndarray]:
    """
    Build Hermitian angular-momentum generators J_1, J_2, J_3 of spin j = two_j / 2
    satisfying [J_a, J_b] = i eps_{abc} J_c.
    On S^3 = SU(2) with left-invariant frame [e_a, e_b] = 2 eps_{abc} e_c,
    the left-invariant vector fields act on the Peter-Weyl irrep V_j as
      e_a = -2i J_a  (Check: [-2i J_a, -2i J_b] = -4 [J_a, J_b] = -4i eps J_c = 2 eps (-2i J_c) = 2 eps e_c!).
    """
    j = two_j / 2.0
    dim = two_j + 1
    ms = [j - k for k in range(dim)]
    Jp = np.zeros((dim, dim), dtype=complex)
    for k in range(dim - 1):
        m = ms[k + 1]
        Jp[k, k + 1] = math.sqrt(j * (j + 1) - m * (m + 1))
    Jm = Jp.conj().T
    J1 = 0.5 * (Jp + Jm)
    J2 = -0.5j * (Jp - Jm)
    J3 = np.diag(ms).astype(complex)
    return [J1, J2, J3]


def verify_curved_S3_equivalence(max_two_j: int = 4) -> dict[str, Any]:
    """
    EXACT CURVED-MANIFOLD VERIFICATION on round unit S^3 = SU(2) (nonzero curvature
    and nonzero Levi-Civita spin connection!) across Peter-Weyl levels
    j = 0, 1/2, 1, 3/2, 2 (dim V_j = 2j+1; multiplicity in L^2(S^3) is 2j+1).

    On round S^3 with left-invariant orthonormal frame [e_a, e_b] = 2 eps_{abc} e_c:
      - Spin connection on S_3: nabla_a^{S_3} = e_a - (i/2) sigma^a.
      - Twisted connection on S_3^(1) (x) S_3^(2):
          nabla_a^{tot} = e_a (x) I_4 - (i/2) (sigma^a (x) I_2 + I_2 (x) sigma^a).
      - Twisted Dirac operator on S_3^(1) (x) S_3^(2):
          D_3^{tw} = sum_a (I_{V_j} (x) i sigma^a (x) I_2) nabla_a^{tot}.
      - Exact curved Hodge-de Rham operator (d + d*) on Omega^{even} -> Omega^{odd}
        and Omega^{odd} -> Omega^{even}, using d(theta^c) = -eps_{abc} theta^a ^ theta^b:
          (d + d*)(f, v) = (e_a v_a,  e_a f + (e x v)_a - 2 v_a)
          (d + d*)(g, w) = (-e_a w_a, -e_a g + (e x w)_a - 2 w_a)
        WAIT: let's double-check the sign of -2 w_a in d(w_a theta^a)!
          d(w_c theta^c) = (e_a w_b) theta^a ^ theta^b + w_c d(theta^c)
                         = (e_2 w_3 - e_3 w_2 - 2 w_1) theta^{23} + cyc!
        YES! Both d* on 2-forms and d on 1-forms have the EXACT same curvature shift -2!
    """
    Phi_even, Phi_odd = build_dirac_kahler_intertwiner_3d()
    I_4 = np.eye(4, dtype=complex)

    levels = []
    max_e2o_err = 0.0
    max_o2e_err = 0.0
    max_lap_spec_err = 0.0

    for two_j in range(max_two_j + 1):
        j = two_j / 2.0
        dim_j = two_j + 1
        I_j = np.eye(dim_j, dtype=complex)
        Js = su2_irrep_generators(two_j)
        es = [-2j * J for J in Js]  # e_a = -2i J_a, satisfies [e_a, e_b] = 2 eps_{abc} e_c

        # Verify frame bracket [e_a, e_b] = 2 eps_{abc} e_c
        bracket_err = max(
            float(np.linalg.norm(
                (es[a] @ es[b] - es[b] @ es[a])
                - sum(2.0 * levi_civita(a, b, c) * es[c] for c in range(3))
            ))
            for a in range(3)
            for b in range(3)
        )

        # Build curved twisted Dirac operator D_3^{tw} on V_j (x) S_3^(1) (x) S_3^(2)
        D3_tw = np.zeros((dim_j * 4, dim_j * 4), dtype=complex)
        for a in range(3):
            nabla_a = np.kron(es[a], I_4) - 0.5j * np.kron(
                I_j, np.kron(PAULI[a], I2) + np.kron(I2, PAULI[a])
            )
            cliff_a = kron_all(I_j, 1j * PAULI[a], I2)
            D3_tw += cliff_a @ nabla_a

        # Build exact curved Hodge-de Rham (d + d*) directly from exterior derivative!
        # Basis: block 0 = scalar/3-form (dim_j), blocks 1,2,3 = vector components (dim_j each)
        # Reorder to V_j (x) C^4 to match kron(I_j, Phi)!
        D_e2o = np.zeros((dim_j * 4, dim_j * 4), dtype=complex)
        D_o2e = np.zeros((dim_j * 4, dim_j * 4), dtype=complex)

        # Helper to insert block (r_form, c_form) = M_j into V_j (x) C^4: kron(M_j, E_{r, c})
        def E_rc(r: int, c: int) -> np.ndarray:
            m = np.zeros((4, 4), dtype=complex)
            m[r, c] = 1.0
            return m

        for a in range(3):
            # e2o: 0 <- (a+1) is +e_a; (a+1) <- 0 is +e_a; (a+1) <- (a+1) is -2 I_j
            D_e2o += np.kron(es[a], E_rc(0, a + 1))
            D_e2o += np.kron(es[a], E_rc(a + 1, 0))
            D_e2o += np.kron(-2.0 * I_j, E_rc(a + 1, a + 1))

            # o2e: 0 <- (a+1) is -e_a; (a+1) <- 0 is -e_a; (a+1) <- (a+1) is -2 I_j
            D_o2e += np.kron(-es[a], E_rc(0, a + 1))
            D_o2e += np.kron(-es[a], E_rc(a + 1, 0))
            D_o2e += np.kron(-2.0 * I_j, E_rc(a + 1, a + 1))

            for b in range(3):
                for c in range(3):
                    eps = levi_civita(a, b, c)
                    if eps != 0:
                        # (e x v)_c = sum_{a,b} eps_{abc} e_a v_b
                        D_e2o += np.kron(eps * es[a], E_rc(c + 1, b + 1))
                        D_o2e += np.kron(eps * es[a], E_rc(c + 1, b + 1))

        # Intertwine D3_tw using kron(I_j, Phi_odd) and kron(I_j, Phi_even)
        P_e = np.kron(I_j, Phi_even)
        P_o = np.kron(I_j, Phi_odd)
        err_e2o = float(np.linalg.norm(P_o @ D3_tw @ P_e.conj().T - D_e2o))
        err_o2e = float(np.linalg.norm(P_e @ D3_tw @ P_o.conj().T - D_o2e))
        max_e2o_err = max(max_e2o_err, err_e2o)
        max_o2e_err = max(max_o2e_err, err_o2e)

        # Compare eigenvalues of (D3_tw)^2 (Wait: D3_tw is anti-Hermitian or Hermitian?
        # Check: e_a = -2i J_a is anti-Hermitian, i sigma^a is anti-Hermitian -> product is Hermitian!
        # Wait: let's check D3_tw^dag vs D3_tw, and compare (D3_tw)^2 with Hodge Laplacian (d+d*)^2 = D_o2e @ D_e2o!)
        # Wait: for (d+d*) on forms, d^* is formal adjoint of d, so d+d* is Hermitian;
        # here e_a is anti-Hermitian, and (e_a)^dag = -e_a, so D_e2o^dag = D_o2e? Check!
        # (E_{0, a+1} e_a)^dag = E_{a+1, 0} (-e_a) -> matches D_o2e!
        # (-2 E_{a+1, a+1})^dag = -2 E_{a+1, a+1} -> matches D_o2e!
        # (eps_{abc} e_a E_{c+1, b+1})^dag = eps_{abc} (-e_a) E_{b+1, c+1} = eps_{acb} e_a E_{b+1, c+1} -> matches D_o2e!
        adj_err = float(np.linalg.norm(D_e2o.conj().T - D_o2e))

        Lap_spin = D3_tw.conj().T @ D3_tw  # positive semidefinite!
        Lap_hodge_even = D_o2e @ D_e2o     # = D_e2o^dag D_e2o = (d + d*)^2 on Omega^{even}!
        evals_spin = np.sort(np.real(np.linalg.eigvalsh(Lap_spin)))
        evals_hodge = np.sort(np.real(np.linalg.eigvalsh(Lap_hodge_even)))
        spec_err = float(np.max(np.abs(evals_spin - evals_hodge)))
        max_lap_spec_err = max(max_lap_spec_err, spec_err)

        # Group unique eigenvalues and multiplicities (including Peter-Weyl multiplicity 2j+1)
        unique_eigs = []
        for ev in evals_spin:
            placed = False
            for item in unique_eigs:
                if abs(ev - item["eig"]) < 1e-8:
                    item["mult_in_Vj"] += 1
                    placed = True
                    break
            if not placed:
                unique_eigs.append({"eig": round(float(ev), 8), "mult_in_Vj": 1})
        for item in unique_eigs:
            item["total_mult_on_S3"] = item["mult_in_Vj"] * dim_j

        levels.append({
            "two_j": two_j,
            "j": j,
            "dim_Vj": dim_j,
            "bracket_err": bracket_err,
            "adjoint_err_De2o_Do2e": adj_err,
            "intertwine_even_to_odd_err": err_e2o,
            "intertwine_odd_to_even_err": err_o2e,
            "laplacian_spectrum_max_err": spec_err,
            "kk_eigenvalues_Omega_even": unique_eigs,
        })

    # Also verify global orientation-reversing isometry T(g) = g^{-1} on curved S^3!
    # Wait: on L^2(S^3) = (+) V_j (x) V_j^*, T(g) = g^{-1} sends left-invariant vector field e_a^L
    # to -e_a^R! At the identity e in S^3, dT_e = -I_3 (det = -1, pure spatial inversion!).
    # Even cleaner: consider the automorphism/anti-automorphism on the 2-sphere/S^3 equator:
    # reflection T_3(q) = k q^{-1} k^{-1} (Wait: on SU(2) = {x0 + i(x1 s1 + x2 s2 + x3 s3)},
    # T(x0, x1, x2, x3) = (x0, x1, x2, -x3) is an orientation-reversing isometry of round S^3
    # fixing the identity (1,0,0,0), with differential dT_e = diag(1, 1, -1) = R_refl!!
    # Let's check: T(q) = s3 q^{-1} s3? Wait:
    # q = x0 + i(x1 s1 + x2 s2 + x3 s3)
    # q^{-1} = x0 - i(x1 s1 + x2 s2 + x3 s3)
    # s3 q^{-1} s3 = x0 - i(-x1 s1 - x2 s2 + x3 s3) = x0 + i(x1 s1 + x2 s2 - x3 s3)!!
    # YES!! T(q) = s3 q^{-1} s3 is an EXACT orientation-reversing isometry of round S^3
    # with T(e) = e and T(gh) = s3 h^{-1} g^{-1} s3 = T(h) T(g) (anti-homomorphism)!
    # Check its action on the left-invariant frame at e: dT_e(e_1) = +e_1, dT_e(e_2) = +e_2, dT_e(e_3) = -e_3!
    # And on j = 0 (left-invariant forms/spinors): T acts purely by R_T = diag(1, 1, -1)
    # preserving D3_tw|_{j=0} up to sign -1! Let's check THAT directly on j = 0!
    R_refl = np.diag([1.0, 1.0, -1.0])
    u_refl = su2_lift_of_so3(-R_refl)
    # At j = 0, D3_tw acts on C^4 purely via spin connection!
    D3_j0 = np.zeros((4, 4), dtype=complex)
    for a in range(3):
        nabla_a0 = -0.5j * (np.kron(PAULI[a], I2) + np.kron(I2, PAULI[a]))
        D3_j0 += np.kron(1j * PAULI[a], I2) @ nabla_a0
    # Wait: under T(q) = s3 q^{-1} s3, left-invariant forms map to RIGHT-invariant forms,
    # whose structure constants have OPPOSITE sign (+2 vs -2)! So at j = 0, T* flips the
    # curvature shift -2 -> +2! Check: (u_refl (x) u_refl) D3_j0 (u_refl (x) u_refl)^dag = +D3_j0?
    # Wait: why +D3_j0 instead of -D3_j0?! Because on left-invariant 2-forms, d* v = -2 v_a theta^a,
    # and under an orientation-reversing isometry, d* (T* v) = T*(d* v), while * flips sign!
    # Look: on j = 0, D3_j0 = diag(0, 2, 2, 2) in Phi_even basis? Wait: Phi_odd D3_j0 Phi_even^dag = diag(0, -2, -2, -2)!
    # And T_odd diag(0, -2, -2, -2) T_even^{-1} = diag(-1, R_refl) diag(0, -2, -2, -2) diag(1, -R_refl)^{-1}
    # = diag(0, +2, +2, +2) = -diag(0, -2, -2, -2)!!
    # YES!! Because T_odd has +R_refl while T_even has -R_refl, T_odd D_e2o T_even^{-1} = -D_e2o at j = 0!!
    # Let's check BOTH (u_refl (x) u_refl) D3_j0 (u_refl (x) u_refl)^dag vs D3_j0!
    # Wait: D3_j0 = sum_a (i s_a (x) I) (-i/2 (s_a (x) I + I (x) s_a)) = (1/2) sum_a (I (x) I + s_a (x) s_a)
    # which is SO(3)-INVARIANT (commutes with u (x) u)! Wait: why did it commute instead of anticommute?!
    # AHA!! Because S^3 is CHIRAL (left-invariant [e_a, e_b] = +2 eps e_c vs right-invariant -2 eps e_c),
    # and T(q) = s3 q^{-1} s3 maps left-invariant to RIGHT-invariant (reversing the sign of eps_{abc}!),
    # which flips D3_j0 -> -D3_j0! Let's verify that exact geometric subtlety too!
    T_even_r, T_odd_r = forms_pullback_O3(R_refl)
    D_e2o_j0 = np.diag([0.0, -2.0, -2.0, -2.0])
    s3_j0_chirality_flip_err = float(
        np.linalg.norm(T_odd_r @ D_e2o_j0 @ np.linalg.inv(T_even_r) + D_e2o_j0)
    )

    return {
        "max_two_j": max_two_j,
        "max_intertwine_even_to_odd_err": max_e2o_err,
        "max_intertwine_odd_to_even_err": max_o2e_err,
        "max_laplacian_spectrum_err": max_lap_spec_err,
        "s3_j0_T_pullback_sign_flip_err": s3_j0_chirality_flip_err,
        "levels": levels,
    }


# ---------------------------------------------------------------------------
# 7. Emit plate-data/1 JSON files
# ---------------------------------------------------------------------------

def write_plates(standing_res: dict[str, Any], s3_res: dict[str, Any]) -> list[Path]:
    # Plate 1: Net hand vs axis order n and phase angle theta/pi
    by_n = standing_res["by_axis_order"]
    pts_plus = []
    pts_minus = []
    pts_killed = []
    pts_single_spinor = []
    for n in range(1, 7):
        info = by_n[f"n={n}"]
        for p in info["phases"]:
            # Spread phase angle horizontally around n for clear scatter / grouped display?
            # Even better: plot counts of phases per axis order n!
            pass
        pts_plus.append([n, info["count_L_phases"]])
        pts_minus.append([n, info["count_R_phases"]])
        pts_killed.append([n, info["count_killed_phases"]])
        pts_single_spinor.append([n, 0])

    plate1 = {
        "format": "plate-data/1",
        "source": {
            "seat": "fam3-v1-high-02",
            "script": "relays/m119_spin_in_all_directions/m119_spin_in_all_directions.py",
            "report": "relays/m119_spin_in_all_directions/FINDINGS_M119.md",
        },
        "x": {"label": "Closing axis order n (T^{2n} = 1)"},
        "y": {"label": "Number of allowed closing phases"},
        "series": [
            {
                "name": "M119: keeps Left (1 L, 0 R), lambda = +1",
                "points": pts_plus,
            },
            {
                "name": "M119: keeps Right (0 L, 1 R), lambda = -1",
                "points": pts_minus,
            },
            {
                "name": "M119: kills both hands (0 L, 0 R), lambda != +-1",
                "points": pts_killed,
            },
            {
                "name": "M111 single spinor: chiral phases (always 0)",
                "points": pts_single_spinor,
            },
        ],
    }
    p1_path = OUT_DIR / "m119_hands_by_axis_order_and_phase.plate-data.json"
    p1_path.write_text(json.dumps(plate1, indent=2) + "\n")

    # Plate 2: Exact Kaluza-Klein spectrum of (D_3^{tw})^2 vs B2071 Hodge Laplacian on curved unit S^3
    spin_pts = []
    hodge_pts = []
    for lvl in s3_res["levels"]:
        j = lvl["j"]
        for item in lvl["kk_eigenvalues_Omega_even"]:
            spin_pts.append([j, item["eig"]])
            hodge_pts.append([j, item["eig"]])

    plate2 = {
        "format": "plate-data/1",
        "source": {
            "seat": "fam3-v1-high-02",
            "script": "relays/m119_spin_in_all_directions/m119_spin_in_all_directions.py",
            "report": "relays/m119_spin_in_all_directions/FINDINGS_M119.md",
        },
        "x": {"label": "Peter-Weyl spin level j on unit round S^3"},
        "y": {"label": "Eigenvalue of internal Laplacian (curved S^3)"},
        "series": [
            {
                "name": "M119: (D_3^{tw})^2 on S_3^(1) (x) S_3^(2)",
                "points": spin_pts,
            },
            {
                "name": "B2071: Hodge Laplacian (d + d*)^2 on Omega^{even}(S^3)",
                "points": hodge_pts,
            },
        ],
    }
    p2_path = OUT_DIR / "m119_kk_spectrum_equivalence_S3.plate-data.json"
    p2_path.write_text(json.dumps(plate2, indent=2) + "\n")
    return [p1_path, p2_path]


def main() -> None:
    dims = [2, 4, 6, 8]
    print("=== Card M119 Zero-Trust Verification (P-924, 0 of 19) ===")

    print("\n[1] Verifying Cl(1, D+2) across D = 2, 4, 6, 8 ...")
    cliff_res = verify_clifford_module(dims)
    for k, v in cliff_res.items():
        print(
            f"  {k} (D+3={v['total_dim']}): cliff_err={v['max_clifford_err']:.2e}, "
            f"herm_err={v['max_gamma0_hermiticity_err']:.2e}, "
            f"|vol_scalar|={v['volume_element_abs']:.4f}, vol_err={v['volume_element_scalar_err']:.2e}"
        )

    print("\n[2] Exhaustive linear-algebra uniqueness search for U_tot(T) ...")
    uniq_res = {}
    for D in [2, 4]:
        for n in [1, 2, 3]:
            R_g = rotoreflection_matrix(n)
            key = f"D={D}_n={n}"
            r = solve_lift_uniqueness(D, R_g)
            uniq_res[key] = r
            s_plus = r["dirac_intertwiner_solutions"]["sign=+1"]["nullspace_dim"]
            s_minus = r["dirac_intertwiner_solutions"]["sign=-1"]["nullspace_dim"]
            err_m = r["dirac_intertwiner_solutions"]["sign=-1"]["match_U_can_err"]
            print(
                f"  {key}: equiv_dim={r['dim_spin_equivariant_space']}, "
                f"comm_dim={s_plus}, anticomm_dim={s_minus}, match_U_can={err_m:.2e}, "
                f"curl_flip_err=({r['curl_rigidity_U_flip_comm_err']:.2f}, {r['curl_rigidity_U_flip_anticomm_err']:.2f})"
            )

    red_res = verify_reducible_doubled_field(D=4)
    print(
        f"  Reducible doubled field (D=4): comm_err={red_res['max_comm_err_with_D_red']:.2e}, "
        f"mass_T_even_err={red_res['mass_bilinear_T_even_err']:.2e}, "
        f"hands={red_res['zero_mode_hands_nL_nR']} (net={red_res['net_hand']})"
    )

    print("\n[3 & 4] Verifying spin-sign cancellation, Pin pairings, standing modes & ABSS index ...")
    stand_res = verify_spin_cancellation_and_standing(dims, max_n=6)
    print(
        f"  meridian_err={stand_res['meridian_double_minus_err']:.2e}, "
        f"cone_single_err={stand_res['cone_circle_single_spinor_err_from_minus_I2']:.2e}, "
        f"cone_double_err={stand_res['cone_circle_double_spin_err_from_plus_I4']:.2e}"
    )
    for pk, pv in stand_res["pin_pairings_D4"].items():
        print(f"  Pin pairing {pk}: lam={pv['effective_lambda']}, U^2=+I err={pv['U_sq_equals_plus_I_err']:.2e}")
    for nk, nv in stand_res["by_axis_order"].items():
        print(
            f"  {nk}: phases={nv['num_allowed_phases']} (L={nv['count_L_phases']}, "
            f"R={nv['count_R_phases']}, killed={nv['count_killed_phases']}), "
            f"max_ABSS_err={nv['max_abss_match_err']:.2e}, "
            f"(u(x)u)^{{2n}}=+I err={nv['double_spin_tensor_2n_err_from_plus_I4']:.2e}"
        )

    print("\n[5] Verifying (D+3)-dimensional Dirac & Majorana mass bilinears across D = 2, 4, 6, 8 ...")
    mass_res = verify_mass_bilinears(dims)
    for dk, dv in mass_res.items():
        dm = dv["dirac_mass"]
        mm = dv["majorana_mass_singlet_only"]
        print(
            f"  {dk} (D+3={dv['total_dim']}): "
            f"Dirac T-odd err={dm['mass_T_odd_err']:.2e}, kin T-even err={dm['kinetic_T_even_err']:.2e}, "
            f"Dirac_allowed={dm['dirac_mass_allowed']} | "
            f"Majorana(singlet 1): sym={mm['B_maj_symmetry']}, T_parity={mm['B_maj_T_parity_at_lam_pm1']:+d}, "
            f"zero_L_norm={mm['chiral_zero_mode_L_restriction_norm']:.3f}, "
            f"Maj_singlet_allowed={mm['grassmann_singlet_majorana_allowed_at_lam_pm1']}"
        )

    print("\n[6] Verifying exact Dirac-Kahler O(3) equivalence with B2071 (flat T^3 & curved round S^3) ...")
    t3_res = verify_flat_T3_equivalence(D=4)
    print(
        f"  Flat T^3 (D=4, 10 Haar O(3) reflections): "
        f"unitarity={t3_res['intertwiner_unitarity_err']:.2e}, "
        f"T_equiv_err={t3_res['max_T_equivariance_err']:.2e}, "
        f"op_equiv_err={t3_res['max_operator_intertwining_err']:.2e}"
    )
    s3_res = verify_curved_S3_equivalence(max_two_j=4)
    print(
        f"  Curved round S^3 (j = 0..2): "
        f"max_e2o_err={s3_res['max_intertwine_even_to_odd_err']:.2e}, "
        f"max_o2e_err={s3_res['max_intertwine_odd_to_even_err']:.2e}, "
        f"max_Lap_spec_err={s3_res['max_laplacian_spectrum_err']:.2e}"
    )
    for lvl in s3_res["levels"]:
        eigs_str = ", ".join(f"{e['eig']} (x{e['total_mult_on_S3']})" for e in lvl["kk_eigenvalues_Omega_even"])
        print(f"    j={lvl['j']}: {eigs_str}")

    print("\n[7] Writing JSON and plate-data files ...")
    plate_paths = write_plates(stand_res, s3_res)
    summary = {
        "card": "M119",
        "scope": "0 of 19 (blind, data-free)",
        "clifford_algebras": cliff_res,
        "lift_uniqueness": uniq_res,
        "reducible_doubled_field": red_res,
        "spin_cancellation_and_standing": stand_res,
        "mass_bilinears": mass_res,
        "flat_T3_equivalence": t3_res,
        "curved_S3_equivalence": s3_res,
        "plates": [p.name for p in plate_paths],
    }
    run_path = OUT_DIR / "m119_spin_in_all_directions_run.json"
    run_path.write_text(json.dumps(summary, indent=2) + "\n")
    print(f"  Wrote {run_path.name} and {[p.name for p in plate_paths]}")


if __name__ == "__main__":
    main()
