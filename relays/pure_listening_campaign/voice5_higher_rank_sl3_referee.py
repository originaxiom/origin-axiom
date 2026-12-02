#!/usr/bin/env python3
r"""
Independent Cold-Room Zero-Trust Referee for Voice 5 (Higher-Rank SL(3) on F_2).

Strictly adheres to Guardrails #2, #3, and #6:
  - Zero imports from `voice5_higher_rank_sl3.py`; zero copied functions.
  - Zero RNG, zero bare AST float/complex literals, zero hardcoded verdict booleans.
  - Disjoint algorithms throughout:
      1. Lawton P(t) & symmetries (L, R, L^-1, R^-1, tau, iota, CP) verified on:
           (a) exact SL(3, Z) companion-shear-permutation products (exact SymPy),
           (b) SL(3, C) matrix exponentials (`scipy.linalg.expm`) of deterministic
               traceless complex matrices, plus Guardrail #3 SL(3, C) & SU(3)
               conjugation invariance and adversarial broken-frame check.
      2. Exact chiral split 0_+ / 0_- in exact SymPy algebra over Q(omega)
         (zero floating-point NumPy): exact 8-trace vanishing, P(0) = -3, Q(0) = 9,
         Disc(0) = -27 = -3^3, explicit 3x3 DFT conjugator F proving CP(0_+) ~ 0_+,
         explicit conjugators for L, R, and exact tau/iota swap 0_+ <-> 0_-.
      3. Exact 8x8 tangent matrices dL, dR, dCP at 0_+ and 0_- via TWO disjoint methods:
           (a) exact first-order SymPy perturbation over Q(omega)[eps]/(eps^2) in
               the Weyl-Heisenberg Lie algebra basis E_{a,b} = A_0^a B_0^b, using
               exact 3x3 adjugate inverses (zero NumPy, zero pinv), verifying exact
               ker(M_0) == im(gauge) and exact 0-1 permutation matrices;
           (b) independent nonlinear SL(3, C) matrix-exponential 8-point Cauchy
               contour derivatives matching dL, dR, dCP on all 16 directions (< 1e-11).
         Plus exact tuple-permutation group enumeration, EXPLICIT group isomorphism
         Phi: G_CP -> GL(2, F_3) (restricting to G_orient -> SL(2, F_3) = 2T and
         J_chi -> -I_2) verified on all 48x48 = 2304 products, and CONSTRUCTIVE
         exact Q(omega, i) construction of all 7 irreps of 2T via the Hurwitz
         quaternion embedding (verified on all 24x24 = 576 products), exact Schur
         inner products, exact central idempotents Pi_rho, and exact CP-fusion
         conjugation dCP * Pi_{2'} * dCP^{-1} == Pi_{2''}.
      4. Independent prime sieve & Legendre/exhaustive root dichotomy of
         t_9^2 + 3 t_9 + 9 == 0 (mod p) for primes p <= 29 (and extended to p <= 53),
         explicit SL(3, F_p) realizations of 0_+- at all split primes p in {7, 13, 19},
         and disjoint companion-shear SL(3, F_p) native chiral orbits for p in {2,3,5,7}
         using Gauss-Jordan inverses mod p, proving 100% t_9 invariance, exact
         commutator conjugacy, Lawton P(t) mod p, and disjointness from iota(A, B).
      5. Direct AST & subprocess audit of `voice5_higher_rank_sl3.py` and cross-check
         against `voice5_higher_rank_sl3_out.json`.

Usage:
  python3 -I relays/pure_listening_campaign/voice5_higher_rank_sl3_referee.py
"""

import ast
import json
import subprocess
import sys
from collections import Counter, deque
from pathlib import Path

import numpy as np
import scipy.linalg as spla
import sympy as sp


# ============================================================================
# Exact algebraic helpers (zero bare float literals anywhere in this module)
# ============================================================================

OMEGA = sp.Rational(-1, 2) + sp.I * sp.sqrt(3) / 2
OMEGA_BAR = sp.Rational(-1, 2) - sp.I * sp.sqrt(3) / 2


def q_simplify(expr):
    """Exact canonical simplification in Q(omega, i) = Q(sqrt(3), i)."""
    e = sp.together(expr)
    if e.is_Number:
        return e
    return sp.expand(sp.radsimp(sp.expand_complex(e)))


def mat_simplify(M: sp.Matrix) -> sp.Matrix:
    return M.applyfunc(q_simplify)


def lawton_P_formula(t1, tm1, t2, tm2, t3, tm3, t4, tm4):
    """Lawton's trace polynomial P(t) = tr([A, B]) + tr([A, B]^{-1})."""
    return (
        t1 * tm1 * t2 * tm2
        - t1 * t2 * tm3
        - tm1 * tm2 * t3
        - t1 * tm2 * tm4
        - tm1 * t2 * t4
        + t1 * tm1
        + t2 * tm2
        + t3 * tm3
        + t4 * tm4
        - 3
    )


def adjugate_3x3_sympy(M: sp.Matrix) -> sp.Matrix:
    """Exact 3x3 classical adjugate matrix (equals inverse when det == 1)."""
    out = [[sp.Integer(0) for _ in range(3)] for _ in range(3)]
    for i in range(3):
        rows = [r for r in range(3) if r != i]
        for j in range(3):
            cols = [c for c in range(3) if c != j]
            minor = M[rows[0], cols[0]] * M[rows[1], cols[1]] - M[rows[0], cols[1]] * M[rows[1], cols[0]]
            sign = 1 if (i + j) % 2 == 0 else -1
            out[j][i] = sign * minor
    return sp.Matrix(out)


def det_3x3_sympy(M: sp.Matrix):
    """Exact 3x3 determinant expanded directly from cofactors."""
    return (
        M[0, 0] * (M[1, 1] * M[2, 2] - M[1, 2] * M[2, 1])
        - M[0, 1] * (M[1, 0] * M[2, 2] - M[1, 2] * M[2, 0])
        + M[0, 2] * (M[1, 0] * M[2, 1] - M[1, 1] * M[2, 0])
    )


# ============================================================================
# Section 1: Lawton P(t), Symmetries, SL(3, Z), SL(3, C) & Guardrail #3
# ============================================================================

def build_sl3_z_companion_pair(idx: int):
    """
    Disjoint SL(3, Z) family: products of monic cubic companion matrices (det = +1),
    elementary shears, and cyclic/signed even permutations.
    """
    a = idx - 8
    b = 2 * idx - 5
    c = (idx % 5) - 2
    comp_A = sp.Matrix([[0, 0, 1], [1, 0, -b], [0, 1, a]])
    shear_A1 = sp.Matrix([[1, c, 0], [0, 1, 0], [0, 0, 1]])
    shear_A2 = sp.Matrix([[1, 0, 0], [a + 1, 1, 0], [0, -1, 1]])
    A = shear_A1 * comp_A * shear_A2

    comp_B = sp.Matrix([[0, 1, 0], [0, 0, 1], [1, -a, b + 1]])
    shear_B1 = sp.Matrix([[1, 0, -c - 1], [0, 1, 1], [0, 0, 1]])
    shear_B2 = sp.Matrix([[1, 0, 0], [0, 1, 0], [b - 1, a + 2, 1]])
    perm_even = sp.Matrix([[0, 1, 0], [0, 0, 1], [1, 0, 0]])
    B = shear_B1 * comp_B * perm_even * shear_B2
    return A, B


def verify_lawton_sl3_z():
    max_det_err = 0
    max_P_err = 0
    sym_errs = {
        "L_t9": 0, "L_t9bar": 0,
        "R_t9": 0, "R_t9bar": 0,
        "Li_t9": 0, "Li_t9bar": 0,
        "Ri_t9": 0, "Ri_t9bar": 0,
        "tau_swap": 0, "iota_swap": 0,
        "CP_t9": 0, "CP_t9bar": 0,
    }
    chiral_count = 0
    n_pairs = 16

    for idx in range(n_pairs):
        A, B = build_sl3_z_companion_pair(idx)
        dA = int(det_3x3_sympy(A))
        dB = int(det_3x3_sympy(B))
        max_det_err = max(max_det_err, abs(dA - 1), abs(dB - 1))

        Ai = adjugate_3x3_sympy(A)
        Bi = adjugate_3x3_sympy(B)
        # Sanity check A * Ai == I_3
        if A * Ai != sp.eye(3) or B * Bi != sp.eye(3):
            max_det_err = max(max_det_err, 1)

        t1, tm1 = int(A.trace()), int(Ai.trace())
        t2, tm2 = int(B.trace()), int(Bi.trace())
        t3, tm3 = int((A * B).trace()), int((Bi * Ai).trace())
        t4, tm4 = int((A * Bi).trace()), int((Ai * B).trace())

        C = A * B * Ai * Bi
        Ci = adjugate_3x3_sympy(C)
        t9, t9b = int(C.trace()), int(Ci.trace())
        if t9 != t9b:
            chiral_count += 1

        P_pred = int(lawton_P_formula(t1, tm1, t2, tm2, t3, tm3, t4, tm4))
        max_P_err = max(max_P_err, abs((t9 + t9b) - P_pred))

        def comm_pair(U, V):
            Ui, Vi = adjugate_3x3_sympy(U), adjugate_3x3_sympy(V)
            W = U * V * Ui * Vi
            return int(W.trace()), int(adjugate_3x3_sympy(W).trace())

        cL = comm_pair(A, A * B)
        cR = comm_pair(B * A, B)
        cLi = comm_pair(A, Ai * B)
        cRi = comm_pair(Bi * A, B)
        cTau = comm_pair(B, A)
        cIota = comm_pair(Ai.T, Bi.T)
        cCP = comm_pair(Bi.T, Ai.T)

        sym_errs["L_t9"] = max(sym_errs["L_t9"], abs(cL[0] - t9))
        sym_errs["L_t9bar"] = max(sym_errs["L_t9bar"], abs(cL[1] - t9b))
        sym_errs["R_t9"] = max(sym_errs["R_t9"], abs(cR[0] - t9))
        sym_errs["R_t9bar"] = max(sym_errs["R_t9bar"], abs(cR[1] - t9b))
        sym_errs["Li_t9"] = max(sym_errs["Li_t9"], abs(cLi[0] - t9))
        sym_errs["Li_t9bar"] = max(sym_errs["Li_t9bar"], abs(cLi[1] - t9b))
        sym_errs["Ri_t9"] = max(sym_errs["Ri_t9"], abs(cRi[0] - t9))
        sym_errs["Ri_t9bar"] = max(sym_errs["Ri_t9bar"], abs(cRi[1] - t9b))
        sym_errs["tau_swap"] = max(sym_errs["tau_swap"], abs(cTau[0] - t9b), abs(cTau[1] - t9))
        sym_errs["iota_swap"] = max(sym_errs["iota_swap"], abs(cIota[0] - t9b), abs(cIota[1] - t9))
        sym_errs["CP_t9"] = max(sym_errs["CP_t9"], abs(cCP[0] - t9))
        sym_errs["CP_t9bar"] = max(sym_errs["CP_t9bar"], abs(cCP[1] - t9b))

    return {
        "pairs_tested": n_pairs,
        "chiral_pairs_count": chiral_count,
        "max_det_err": max_det_err,
        "max_lawton_P_err": max_P_err,
        "symmetry_errs": sym_errs,
    }


def det_traceless_complex(seed: int) -> np.ndarray:
    """Well-conditioned deterministic traceless 3x3 complex matrix (O(1) norm, zero float literals)."""
    def entry(k):
        re_part = ((7 * seed + 13 * k + 5) % 11) - 5
        im_part = ((11 * seed + 5 * k + 3) % 11) - 5
        return complex(re_part, im_part) / 13

    M = np.array([
        [entry(1), entry(2), entry(3)],
        [entry(4), entry(5), entry(6)],
        [entry(7), entry(8), complex(0, 0)],
    ], dtype=np.complex128)
    M[2, 2] = -(M[0, 0] + M[1, 1])
    return M


def traces10_np(A: np.ndarray, B: np.ndarray):
    Ai = np.linalg.inv(A)
    Bi = np.linalg.inv(B)
    AB = A @ B
    C = AB @ Ai @ Bi
    Ci = np.linalg.inv(C)
    return np.array([
        np.trace(A), np.trace(Ai),
        np.trace(B), np.trace(Bi),
        np.trace(AB), np.trace(Bi @ Ai),
        np.trace(A @ Bi), np.trace(Ai @ B),
        np.trace(C), np.trace(Ci),
    ], dtype=np.complex128)


def verify_lawton_sl3_c_and_guardrail3():
    """Verify Lawton P(t), symmetries, and Guardrail #3 conjugation invariance on SL(3, C)."""
    n_pairs = 12
    max_det_err = 0
    max_P_err = 0
    max_sym_err = 0
    max_conj_sl3_err = 0
    max_conj_su3_err = 0
    min_broken_frame_diff = 10 ** 9
    max_chiral_gap = 0

    for m in range(1, n_pairs + 1):
        HA = det_traceless_complex(m)
        HB = det_traceless_complex(m + 17)
        A = spla.expm(HA)
        B = spla.expm(HB)
        max_det_err = max(max_det_err, abs(np.linalg.det(A) - 1), abs(np.linalg.det(B) - 1))

        tr = traces10_np(A, B)
        t1, tm1, t2, tm2, t3, tm3, t4, tm4, t9, t9b = tr
        P_pred = lawton_P_formula(t1, tm1, t2, tm2, t3, tm3, t4, tm4)
        max_P_err = max(max_P_err, abs((t9 + t9b) - P_pred))
        max_chiral_gap = max(max_chiral_gap, abs(t9 - t9b))

        Ai, Bi = np.linalg.inv(A), np.linalg.inv(B)
        tr_L = traces10_np(A, A @ B)
        tr_R = traces10_np(B @ A, B)
        tr_tau = traces10_np(B, A)
        tr_iota = traces10_np(Ai.T, Bi.T)
        tr_CP = traces10_np(Bi.T, Ai.T)

        max_sym_err = max(
            max_sym_err,
            abs(tr_L[8] - t9), abs(tr_L[9] - t9b),
            abs(tr_R[8] - t9), abs(tr_R[9] - t9b),
            abs(tr_tau[8] - t9b), abs(tr_tau[9] - t9),
            abs(tr_iota[8] - t9b), abs(tr_iota[9] - t9),
            abs(tr_CP[8] - t9), abs(tr_CP[9] - t9b),
        )

        # Guardrail #3: general SL(3, C) conjugation G A G^-1, G B G^-1
        KG = det_traceless_complex(m + 41)
        G = spla.expm(KG)
        Gi = np.linalg.inv(G)
        tr_conj_sl3 = traces10_np(G @ A @ Gi, G @ B @ Gi)
        max_conj_sl3_err = max(max_conj_sl3_err, float(np.max(np.abs(tr_conj_sl3 - tr))))

        # Guardrail #3: SU(3) unitary conjugation U A U^dag, U B U^dag
        KU_raw = det_traceless_complex(m + 63)
        KU = (KU_raw - KU_raw.conj().T) / 2
        U = spla.expm(KU)
        tr_conj_su3 = traces10_np(U @ A @ U.conj().T, U @ B @ U.conj().T)
        max_conj_su3_err = max(max_conj_su3_err, float(np.max(np.abs(tr_conj_su3 - tr))))

        # Adversarial broken-frame test: independent left/right unitaries U1 != U2
        KU2_raw = det_traceless_complex(m + 89)
        KU2 = (KU2_raw - KU2_raw.conj().T) / 2
        U2 = spla.expm(KU2)
        tr_broken = traces10_np(U @ A @ U2.conj().T, U @ B @ U2.conj().T)
        min_broken_frame_diff = min(min_broken_frame_diff, float(np.linalg.norm(tr_broken - tr)))

    return {
        "pairs_tested": n_pairs,
        "max_det_err": float(max_det_err),
        "max_lawton_P_err": float(max_P_err),
        "max_sym_err": float(max_sym_err),
        "max_chiral_gap": float(max_chiral_gap),
        "guardrail3_sl3_conj_max_err": float(max_conj_sl3_err),
        "guardrail3_su3_conj_max_err": float(max_conj_su3_err),
        "adversarial_broken_frame_min_diff": float(min_broken_frame_diff),
    }


# ============================================================================
# Section 2: Exact SymPy Q(omega) Verification of Chiral Split 0_+ / 0_-
# ============================================================================

def exact_weyl_heisenberg_pair():
    A0 = sp.Matrix([[1, 0, 0], [0, OMEGA, 0], [0, 0, q_simplify(OMEGA ** 2)]])
    B0 = sp.Matrix([[0, 1, 0], [0, 0, 1], [1, 0, 0]])
    return A0, B0


def verify_chiral_split_exact_sympy():
    A0, B0 = exact_weyl_heisenberg_pair()
    A0i = mat_simplify(adjugate_3x3_sympy(A0))
    B0i = mat_simplify(adjugate_3x3_sympy(B0))

    det_A0 = q_simplify(det_3x3_sympy(A0))
    det_B0 = q_simplify(det_3x3_sympy(B0))
    inv_ok = (mat_simplify(A0 * A0i) == sp.eye(3)) and (mat_simplify(B0 * B0i) == sp.eye(3))

    def traces8(A, B):
        Ai, Bi = mat_simplify(adjugate_3x3_sympy(A)), mat_simplify(adjugate_3x3_sympy(B))
        words = [A, Ai, B, Bi, A * B, Bi * Ai, A * Bi, Ai * B]
        return [q_simplify(W.trace()) for W in words]

    tr8_plus = traces8(A0, B0)
    tr8_minus = traces8(A0i, B0)

    C_plus = mat_simplify(A0 * B0 * A0i * B0i)
    C_minus = mat_simplify(A0i * B0 * A0 * B0i)
    C_plus_is_w2I = (C_plus == mat_simplify(OMEGA ** 2 * sp.eye(3)))
    C_minus_is_wI = (C_minus == mat_simplify(OMEGA * sp.eye(3)))

    t9_plus = q_simplify(C_plus.trace())
    t9_minus = q_simplify(C_minus.trace())
    t9_distinct = (q_simplify(t9_plus - t9_minus) != 0)

    P0 = q_simplify(t9_plus + t9_minus)
    Q0 = q_simplify(t9_plus * t9_minus)
    disc0 = q_simplify(P0 ** 2 - 4 * Q0)
    quad_plus_res = q_simplify(t9_plus ** 2 + 3 * t9_plus + 9)
    quad_minus_res = q_simplify(t9_minus ** 2 + 3 * t9_minus + 9)

    # Exact symmetry actions on 0_+
    A_cp, B_cp = B0i.T, A0i.T
    C_cp = mat_simplify(A_cp * B_cp * adjugate_3x3_sympy(A_cp) * adjugate_3x3_sympy(B_cp))
    C_tau = mat_simplify(B0 * A0 * B0i * A0i)
    C_iota = mat_simplify(A0i.T * B0i.T * A0.T * B0.T)

    # Explicit 3x3 DFT conjugator F over Q(omega): F A0 F^-1 = B0, F B0 F^-1 = A0^-1 -> CP(0_+) ~ 0_+
    w = OMEGA
    F = sp.Matrix([
        [1, 1, 1],
        [1, w, q_simplify(w ** 2)],
        [1, q_simplify(w ** 2), w],
    ])
    F_inv = mat_simplify(F.inv())
    cp_dft_conjugacy_exact = (
        mat_simplify(F * A0 * F_inv - A_cp) == sp.zeros(3)
        and mat_simplify(F * B0 * F_inv - B_cp) == sp.zeros(3)
    )

    # Explicit conjugator S_L for L(0_+) = (A0, A0*B0) ~ 0_+
    S_L = sp.Matrix([[1, 0, 0], [0, 1, 0], [0, 0, q_simplify(w ** 2)]])
    S_L_inv = mat_simplify(S_L.inv())
    L_conjugacy_exact = (
        mat_simplify(S_L * A0 * S_L_inv - A0) == sp.zeros(3)
        and mat_simplify(S_L * B0 * S_L_inv - A0 * B0) == sp.zeros(3)
    )

    # Explicit conjugator S_R for R(0_+) = (B0*A0, B0) ~ 0_+:
    # In the F-basis where F^-1 B0 F = A0 and F^-1 A0 F = B0^-1, diagonal D = diag(1, w, 1)
    # commutes with A0 and maps B0^-1 -> A0 B0^-1, so S_R = F D F^-1 maps (A0, B0) -> (B0 A0, B0).
    S_R = mat_simplify(F * sp.Matrix([[1, 0, 0], [0, w, 0], [0, 0, 1]]) * F_inv)
    S_R_inv = mat_simplify(S_R.inv())
    R_conjugacy_exact = (
        mat_simplify(S_R * A0 * S_R_inv - B0 * A0) == sp.zeros(3)
        and mat_simplify(S_R * B0 * S_R_inv - B0) == sp.zeros(3)
    )

    # Explicit conjugator for tau(0_+) = (B0, A0) ~ 0_- = (A0^-1, B0):
    # F (A0^-1, B0) F^-1 = (B0^-1, A0^-1); then swap matrix P12 = [[1,0,0],[0,0,1],[0,1,0]] maps
    # (B0^-1, A0^-1) -> (B0, A0)! So U_tau = P12 * F maps 0_- to tau(0_+)!
    P12 = sp.Matrix([[1, 0, 0], [0, 0, 1], [0, 1, 0]])
    U_tau = mat_simplify(P12 * F)
    U_tau_inv = mat_simplify(U_tau.inv())
    tau_conjugacy_to_0minus_exact = (
        mat_simplify(U_tau * A0i * U_tau_inv - B0) == sp.zeros(3)
        and mat_simplify(U_tau * B0 * U_tau_inv - A0) == sp.zeros(3)
    )

    # iota(0_+) = (A0^-T, B0^-T) = (A0^-1, B0) literally equals 0_-!
    iota_equals_0minus_exact = (
        mat_simplify(A0i.T - A0i) == sp.zeros(3)
        and mat_simplify(B0i.T - B0) == sp.zeros(3)
    )

    return {
        "det_A0": int(det_A0),
        "det_B0": int(det_B0),
        "exact_inverses_ok": bool(inv_ok),
        "all_8_traces_zero_at_0plus": all(v == 0 for v in tr8_plus),
        "all_8_traces_zero_at_0minus": all(v == 0 for v in tr8_minus),
        "C_plus_equals_w2_I3": bool(C_plus_is_w2I),
        "C_minus_equals_w_I3": bool(C_minus_is_wI),
        "t9_plus_str": str(t9_plus),
        "t9_minus_str": str(t9_minus),
        "t9_distinct": bool(t9_distinct),
        "P0_exact": int(P0),
        "Q0_exact": int(Q0),
        "discriminant_0_exact": int(disc0),
        "quad_plus_res_exact": int(quad_plus_res),
        "quad_minus_res_exact": int(quad_minus_res),
        "CP_preserves_C_plus_exact": bool(C_cp == C_plus),
        "tau_swaps_to_C_minus_exact": bool(C_tau == C_minus),
        "iota_swaps_to_C_minus_exact": bool(C_iota == C_minus),
        "CP_DFT_conjugacy_exact": bool(cp_dft_conjugacy_exact),
        "L_conjugacy_exact": bool(L_conjugacy_exact),
        "R_conjugacy_exact": bool(R_conjugacy_exact),
        "tau_conjugacy_to_0minus_exact": bool(tau_conjugacy_to_0minus_exact),
        "iota_equals_0minus_exact": bool(iota_equals_0minus_exact),
    }


# ============================================================================
# Section 3: Exact SymPy Q(omega)[eps]/(eps^2) Tangent Maps, Nonlinear Expm
# Cross-Check, Explicit GL(2, F_3) Isomorphism, & Constructive 2T Irreps
# ============================================================================

def weyl_heisenberg_sl3_basis():
    """
    Disjoint sl(3, Q(omega)) basis: E_{a,b} = A_0^a B_0^b for (a,b) in F_3^2 \\ {0}.
    """
    A0, B0 = exact_weyl_heisenberg_pair()
    labels = [(1, 0), (2, 0), (0, 1), (0, 2), (1, 1), (2, 2), (1, 2), (2, 1)]
    basis = []
    for a, b in labels:
        M = mat_simplify((A0 ** a) * (B0 ** b))
        basis.append(M)
    return labels, basis


def truncate_eps1(expr, eps):
    """Exact polynomial truncation modulo eps^2 in Q(omega)[eps]/(eps^2)."""
    e = sp.expand(expr)
    c0 = sp.expand(e.coeff(eps, 0))
    c1 = sp.expand(e.coeff(eps, 1))
    return c0 + c1 * eps


def mat_mul_eps1(M1: sp.Matrix, M2: sp.Matrix, eps) -> sp.Matrix:
    """Exact 3x3 matrix multiplication in Q(omega)[eps]/(eps^2)."""
    P = M1 * M2
    return P.applyfunc(lambda v: truncate_eps1(v, eps))


def mat_inv_eps1(M: sp.Matrix, eps) -> sp.Matrix:
    """Exact 3x3 inverse via adjugate in Q(omega)[eps]/(eps^2) for det == 1 + O(eps^2)."""
    adj = adjugate_3x3_sympy(M)
    return adj.applyfunc(lambda v: truncate_eps1(v, eps))


def first_order_traces8_sympy(A_eps: sp.Matrix, B_eps: sp.Matrix, eps):
    """Extract exact eps^1 coefficients of the 8 trace coordinates from A(eps), B(eps)."""
    Ai = mat_inv_eps1(A_eps, eps)
    Bi = mat_inv_eps1(B_eps, eps)
    AB = mat_mul_eps1(A_eps, B_eps, eps)
    BiAi = mat_mul_eps1(Bi, Ai, eps)
    ABi = mat_mul_eps1(A_eps, Bi, eps)
    AiB = mat_mul_eps1(Ai, B_eps, eps)
    words = [A_eps, Ai, B_eps, Bi, AB, BiAi, ABi, AiB]
    return [q_simplify(W.trace().coeff(eps, 1)) for W in words]


def solve_exact_descent(M_base: sp.Matrix, M_target: sp.Matrix):
    """
    Solve dG * M_base = M_target EXACTLY over Q(omega) using exact pivot columns,
    and verify zero residual across ALL 16 columns.
    """
    _, pivots = M_base.rref()
    if len(pivots) != 8:
        raise ValueError(f"Expected rank 8 for M_base, got {len(pivots)}")
    M_sq = M_base[:, list(pivots)]
    T_sq = M_target[:, list(pivots)]
    dG = mat_simplify(T_sq * M_sq.inv())
    residual = mat_simplify(dG * M_base - M_target)
    return dG, residual == sp.zeros(8, 16)


def exact_tangent_at_node(A0: sp.Matrix, B0: sp.Matrix, basis):
    """
    Derive exact 8x8 tangent matrices dL, dR, dCP over Q(omega) from first-order
    symbolic perturbations A(eps) = A0 (I + eps X), B(eps) = B0 (I + eps Y).
    """
    eps = sp.Symbol("eps")
    I3 = sp.eye(3)
    Z3 = sp.zeros(3)

    cols_0, cols_L, cols_R, cols_CP = [], [], [], []
    for k in range(16):
        X = basis[k] if k < 8 else Z3
        Y = basis[k - 8] if k >= 8 else Z3
        A_e = mat_mul_eps1(A0, I3 + eps * X, eps)
        B_e = mat_mul_eps1(B0, I3 + eps * Y, eps)

        # Base traces
        cols_0.append(first_order_traces8_sympy(A_e, B_e, eps))
        # L(A, B) = (A, A B)
        cols_L.append(first_order_traces8_sympy(A_e, mat_mul_eps1(A_e, B_e, eps), eps))
        # R(A, B) = (B A, B)
        cols_R.append(first_order_traces8_sympy(mat_mul_eps1(B_e, A_e, eps), B_e, eps))
        # CP(A, B) = ((B^T)^{-1}, (A^T)^{-1})
        A_cp_e = mat_inv_eps1(B_e.T, eps)
        B_cp_e = mat_inv_eps1(A_e.T, eps)
        cols_CP.append(first_order_traces8_sympy(A_cp_e, B_cp_e, eps))

    M0 = sp.Matrix(cols_0).T
    ML = sp.Matrix(cols_L).T
    MR = sp.Matrix(cols_R).T
    MCP = sp.Matrix(cols_CP).T

    # Verify exact gauge orbit tangent space == ker(M0)!
    # Infinitesimal conjugation: (e^{eps Z} A0 e^{-eps Z}, e^{eps Z} B0 e^{-eps Z})
    #   = (A0 (I + eps (A0^-1 Z A0 - Z)), B0 (I + eps (B0^-1 Z B0 - Z)))
    A0i = mat_simplify(adjugate_3x3_sympy(A0))
    B0i = mat_simplify(adjugate_3x3_sympy(B0))
    # Express each gauge direction in our 16-dim basis coordinates via trace pairing
    # tr(E_{a,b} E_{-a,-b}) = 3 (exact Weyl-Heisenberg orthogonality!)
    gauge_cols = []
    for Z in basis:
        dX = mat_simplify(A0i * Z * A0 - Z)
        dY = mat_simplify(B0i * Z * B0 - Z)
        # Compute coordinates of (dX, dY) in basis: solve sum_j c_j basis[j] = dX
        # Use exact linear solve over 9 matrix entries
        vec_X = sp.Matrix([dX[i, j] for i in range(3) for j in range(3)])
        vec_Y = sp.Matrix([dY[i, j] for i in range(3) for j in range(3)])
        B_mat = sp.Matrix([[B_el[i, j] for i in range(3) for j in range(3)] for B_el in basis]).T
        # B_mat is 9x8 of rank 8; pick 8 independent rows
        _, r_piv = B_mat.T.rref()
        B_sq_inv = mat_simplify(B_mat[list(r_piv), :].inv())
        cX = mat_simplify(B_sq_inv * vec_X[list(r_piv), :])
        cY = mat_simplify(B_sq_inv * vec_Y[list(r_piv), :])
        gauge_cols.append(list(cX) + list(cY))
    G_mat = sp.Matrix(gauge_cols).T  # 16 x 8
    gauge_rank = G_mat.rank()
    M0_rank = M0.rank()
    M0_kills_gauge = (mat_simplify(M0 * G_mat) == sp.zeros(8, 8))
    # Since dim = 16, rank(M0) = 8, rank(G_mat) = 8, and M0 * G_mat = 0 => im(G_mat) == ker(M0) exactly!
    ker_equals_gauge_exact = (M0_rank == 8 and gauge_rank == 8 and M0_kills_gauge)

    dL, ok_L = solve_exact_descent(M0, ML)
    dR, ok_R = solve_exact_descent(M0, MR)
    dCP, ok_CP = solve_exact_descent(M0, MCP)

    return {
        "M0_rank": int(M0_rank),
        "gauge_rank": int(gauge_rank),
        "ker_equals_gauge_exact": bool(ker_equals_gauge_exact),
        "descent_zero_res": [bool(ok_L), bool(ok_R), bool(ok_CP)],
        "dL": dL,
        "dR": dR,
        "dCP": dCP,
    }


def sympy_mat_to_perm(M: sp.Matrix):
    """
    Convert an exact 8x8 SymPy matrix to a permutation tuple p (where (M v)_i = v_{p[i]})
    if and only if every entry is exact 0 or 1 and every row/col sums to 1.
    Returns (is_perm, perm_tuple).
    """
    n = M.rows
    if M.cols != n:
        return False, None
    perm = []
    used_cols = set()
    for i in range(n):
        ones = []
        for j in range(n):
            v = q_simplify(M[i, j])
            if v == 1:
                ones.append(j)
            elif v != 0:
                return False, None
        if len(ones) != 1 or ones[0] in used_cols:
            return False, None
        used_cols.add(ones[0])
        perm.append(ones[0])
    return True, tuple(perm)


def verify_nonlinear_expm_tangent_crosscheck(dL_sym: sp.Matrix, dR_sym: sp.Matrix, dCP_sym: sp.Matrix):
    """
    Disjoint numerical verification: compute true nonlinear SL(3, C) exponentials
    A(z) = A0 exp(z X), B(z) = B0 exp(z Y) with 8-point holomorphic Cauchy contour
    derivatives across 16 complex sl(3) directions and check dG * dt_0 == dt_G.
    """
    A0_s, B0_s = exact_weyl_heisenberg_pair()
    A0 = np.array(A0_s.evalf(30).tolist(), dtype=np.complex128)
    B0 = np.array(B0_s.evalf(30).tolist(), dtype=np.complex128)
    dL_np = np.array(dL_sym.tolist(), dtype=np.complex128)
    dR_np = np.array(dR_sym.tolist(), dtype=np.complex128)
    dCP_np = np.array(dCP_sym.tolist(), dtype=np.complex128)

    def tr8_np(A, B):
        Ai, Bi = np.linalg.inv(A), np.linalg.inv(B)
        return np.array([
            np.trace(A), np.trace(Ai),
            np.trace(B), np.trace(Bi),
            np.trace(A @ B), np.trace(Bi @ Ai),
            np.trace(A @ Bi), np.trace(Ai @ B),
        ], dtype=np.complex128)

    def cauchy_deriv_8pt(fn, r):
        """8-point holomorphic Cauchy contour derivative: error O(r^8) + O(eps/r) < 1e-13."""
        zeta = np.exp(complex(0, 1) * np.pi / 4)
        acc = np.zeros(8, dtype=np.complex128)
        for m in range(8):
            z = r * (zeta ** m)
            acc += (zeta ** (-m)) * fn(z)
        return acc / (8 * r)

    r_step = 1 / 50
    max_err_L = 0
    max_err_R = 0
    max_err_CP = 0

    for k in range(16):
        X = det_traceless_complex(k + 101)
        Y = det_traceless_complex(k + 137)

        def pair(t):
            return A0 @ spla.expm(t * X), B0 @ spla.expm(t * Y)

        v0 = cauchy_deriv_8pt(lambda t: tr8_np(*pair(t)), r_step)
        vL = cauchy_deriv_8pt(lambda t: tr8_np(pair(t)[0], pair(t)[0] @ pair(t)[1]), r_step)
        vR = cauchy_deriv_8pt(lambda t: tr8_np(pair(t)[1] @ pair(t)[0], pair(t)[1]), r_step)
        vCP = cauchy_deriv_8pt(
            lambda t: tr8_np(np.linalg.inv(pair(t)[1].T), np.linalg.inv(pair(t)[0].T)),
            r_step,
        )
        max_err_L = max(max_err_L, float(np.linalg.norm(vL - dL_np @ v0)))
        max_err_R = max(max_err_R, float(np.linalg.norm(vR - dR_np @ v0)))
        max_err_CP = max(max_err_CP, float(np.linalg.norm(vCP - dCP_np @ v0)))

    return {
        "directions_tested": 16,
        "max_expm_err_L": max_err_L,
        "max_expm_err_R": max_err_R,
        "max_expm_err_CP": max_err_CP,
    }


# ---------- Exact Permutation Group, GL(2, F_3) Isomorphism & Hurwitz 2T Irreps ----------

def perm_mul(p, q):
    """Composition corresponding to matrix product M_p @ M_q: (M_p (M_q v))_i = v_{q[p[i]]}."""
    return tuple(q[p[i]] for i in range(len(p)))


def perm_inv(p):
    inv = [0] * len(p)
    for i, j in enumerate(p):
        inv[j] = i
    return tuple(inv)


def perm_order(p):
    cur = p
    e = tuple(range(len(p)))
    k = 1
    while cur != e:
        cur = perm_mul(cur, p)
        k += 1
    return k


def perm_to_sympy_mat(p) -> sp.Matrix:
    n = len(p)
    M = sp.zeros(n, n)
    for i, j in enumerate(p):
        M[i, j] = 1
    return M


def enumerate_perm_group(gens, n=8):
    e = tuple(range(n))
    seen = {e}
    q = deque([e])
    full_gens = list(gens) + [perm_inv(g) for g in gens]
    while q:
        cur = q.popleft()
        for g in full_gens:
            nxt = perm_mul(cur, g)
            if nxt not in seen:
                seen.add(nxt)
                q.append(nxt)
    return sorted(seen)


def f3_mat_mul(A, B):
    return (
        ((A[0][0] * B[0][0] + A[0][1] * B[1][0]) % 3, (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % 3),
        ((A[1][0] * B[0][0] + A[1][1] * B[1][0]) % 3, (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % 3),
    )


def f3_mat_det(A):
    return (A[0][0] * A[1][1] - A[0][1] * A[1][0]) % 3


def f3_vec_act(A, v):
    return ((A[0][0] * v[0] + A[0][1] * v[1]) % 3, (A[1][0] * v[0] + A[1][1] * v[1]) % 3)


def analyze_groups_isomorphism_and_irreps(pL, pR, pCP, pLm, pRm):
    G24 = enumerate_perm_group([pL, pR])
    G24m = enumerate_perm_group([pLm, pRm])
    G48 = enumerate_perm_group([pL, pR, pCP])

    prof24 = sorted(Counter(perm_order(g) for g in G24).items())
    prof24m = sorted(Counter(perm_order(g) for g in G24m).items())
    prof48 = sorted(Counter(perm_order(g) for g in G48).items())

    # Chiral trace-inversion J_chi swapping (0<->1, 2<->3, 4<->5, 6<->7)
    J_chi = (1, 0, 3, 2, 5, 4, 7, 6)
    j_chi_in_G24 = J_chi in G24
    j_chi_central_G48 = all(perm_mul(g, J_chi) == perm_mul(J_chi, g) for g in G48)

    # ---- Explicit Group Isomorphism Phi: G48 -> GL(2, F_3) ----
    # Canonical F_3^2 \ {0} coordinates of the 8 trace words:
    # 0: A=(1,0), 1: A^-1=(2,0), 2: B=(0,1), 3: B^-1=(0,2),
    # 4: AB=(1,1), 5: B^-1A^-1=(2,2), 6: AB^-1=(1,2), 7: A^-1B=(2,1)
    idx_to_vec = [(1, 0), (2, 0), (0, 1), (0, 2), (1, 1), (2, 2), (1, 2), (2, 1)]
    vec_to_idx = {v: i for i, v in enumerate(idx_to_vec)}

    # Note: (M_g v)_i = v_{g[i]}. In trace coordinates, t'_i = t_{g[i]}, so word i maps to word g[i],
    # i.e. v_i -> v_{g[i]}. If this is linear v -> M_g^T v (contravariant pullback) or M_g v,
    # let's extract M_g directly from its action on the basis vectors e_1=(1,0) [idx 0] and e_2=(0,1) [idx 2]:
    # Under composition perm_mul(p, q)[i] = q[p[i]], define column j of A(p) to be the image of e_j under p^{-1}
    # so that A(p q) = A(p) A(q) (covariant homomorphism)!
    # Check: (p q)^{-1} = q^{-1} p^{-1}; wait: if we define f_p(v_i) = v_{p[i]}, then
    # f_{p q}(v_i) = v_{(p q)[i]} = v_{q[p[i]]} = f_q(f_p(v_i)) (anti-homomorphism), so transpose gives homomorphism!
    # Concretely: let M(p) be the 2x2 matrix over F_3 whose ROWS are idx_to_vec[p[0]] and idx_to_vec[p[2]]!
    # Check: row_i(M(p) M(q)) = (M(p))_i * M(q) = f_q(row_i(M(p))) = f_q(f_p(e_i)) = f_{p q}(e_i) = row_i(M(p q))!
    # YES! Row-vector action v -> v M(p) satisfies M(p q) = M(p) M(q) identically!
    phi = {}
    all_linear_on_f3_2 = True
    for g in G48:
        r0 = idx_to_vec[g[0]]
        r1 = idx_to_vec[g[2]]
        M = (r0, r1)
        # Verify M reproduces g on ALL 8 nonzero vectors of F_3^2!
        for i, v in enumerate(idx_to_vec):
            v_img = ((v[0] * M[0][0] + v[1] * M[1][0]) % 3, (v[0] * M[0][1] + v[1] * M[1][1]) % 3)
            if vec_to_idx.get(v_img, -1) != g[i]:
                all_linear_on_f3_2 = False
        phi[g] = M

    # Verify Phi is a bijective homomorphism G48 -> GL(2, F_3) on all 48x48 pairs!
    all_gl2_f3 = {
        ((a, b), (c, d))
        for a in range(3) for b in range(3) for c in range(3) for d in range(3)
        if (a * d - b * c) % 3 != 0
    }
    all_sl2_f3 = {M for M in all_gl2_f3 if f3_mat_det(M) == 1}

    phi_bijective_GL2F3 = (set(phi.values()) == all_gl2_f3) and (len(phi) == 48)
    phi_bijective_SL2F3 = ({phi[g] for g in G24} == all_sl2_f3) and (len(G24) == 24)
    phi_hom_all_2304 = all(
        phi[perm_mul(g1, g2)] == f3_mat_mul(phi[g1], phi[g2])
        for g1 in G48 for g2 in G48
    )
    phi_J_chi_is_negI = (phi[J_chi] == ((2, 0), (0, 2)))

    # ---- Constructive Exact Irreducible Representations of 2T = SL(2, F_3) ----
    # 1. Exact commutator subgroup Q_8 = [G24, G24]
    comm_gens = {
        perm_mul(perm_mul(a, b), perm_mul(perm_inv(a), perm_inv(b)))
        for a in G24 for b in G24
    }
    Q8 = set(enumerate_perm_group(list(comm_gens)))
    Q8_order = len(Q8)
    Q8_profile = sorted(Counter(perm_order(g) for g in Q8).items())

    # 2. Exact 1D characters 1, 1', 1'' from canonical quotient G24 / Q_8 ~= C_3
    # Find coset exponent e(g) in {0, 1, 2} such that g in dL^{e(g)} * Q_8
    coset_0 = Q8
    coset_1 = {perm_mul(pL, q) for q in Q8}
    coset_2 = {perm_mul(perm_mul(pL, pL), q) for q in Q8}
    cosets_partition_G24 = (
        len(coset_0) == 8 and len(coset_1) == 8 and len(coset_2) == 8
        and (coset_0 | coset_1 | coset_2) == set(G24)
    )
    coset_exp = {}
    for g in G24:
        coset_exp[g] = 0 if g in coset_0 else (1 if g in coset_1 else 2)

    chi_1 = {g: sp.Integer(1) for g in G24}
    chi_1p = {g: q_simplify(OMEGA ** coset_exp[g]) for g in G24}
    chi_1pp = {g: q_simplify(OMEGA ** (2 * coset_exp[g])) for g in G24}

    # 3. Construct explicit isomorphism Psi: SL(2, F_3) -> Hurwitz_24 subset SL(2, Q(i))
    # Generators of SL(2, F_3):
    #   I_q = [[0, 2], [1, 0]], J_q = [[1, 1], [1, 2]], T_3 = [[1, 1], [0, 1]]
    # Verified relation: T_3 I_q T_3^-1 = J_q, T_3 J_q T_3^-1 = K_q = I_q J_q
    Iq_f3 = ((0, 2), (1, 0))
    Jq_f3 = ((1, 1), (1, 2))
    T3_f3 = ((1, 1), (0, 1))

    # Matching Hurwitz unit quaternions in SL(2, Q(i)):
    I2 = sp.eye(2)
    qi = sp.Matrix([[sp.I, 0], [0, -sp.I]])
    qj = sp.Matrix([[0, 1], [-1, 0]])
    qk = qi * qj  # [[0, I], [I, 0]]
    # u = (-1 - i - j - k)/2 satisfies u^3 = I_2 and u i u^-1 = j, u j u^-1 = k, u k u^-1 = i
    qu = sp.Rational(-1, 2) * (I2 + qi + qj + qk)

    # Generate the graph of the homomorphism SL(2, F_3) -> SL(2, Q(i)) from generators!
    psi_f3 = {((1, 0), (0, 1)): I2}
    q_bfs = deque([((1, 0), (0, 1))])
    gen_pairs = [(Iq_f3, qi), (Jq_f3, qj), (T3_f3, qu)]
    psi_consistent = True
    while q_bfs:
        cur_f3 = q_bfs.popleft()
        cur_q = psi_f3[cur_f3]
        for g_f3, g_q in gen_pairs:
            nxt_f3 = f3_mat_mul(cur_f3, g_f3)
            nxt_q = mat_simplify(cur_q * g_q)
            if nxt_f3 not in psi_f3:
                psi_f3[nxt_f3] = nxt_q
                q_bfs.append(nxt_f3)
            elif psi_f3[nxt_f3] != nxt_q:
                psi_consistent = False

    # Verify Psi is a faithful group homomorphism on ALL 24x24 = 576 pairs!
    psi_on_G24 = {g: psi_f3[phi[g]] for g in G24}
    psi_hom_all_576 = (
        psi_consistent
        and len(psi_f3) == 24
        and all(
            mat_simplify(psi_on_G24[g1] * psi_on_G24[g2]) == psi_on_G24[perm_mul(g1, g2)]
            for g1 in G24 for g2 in G24
        )
    )
    psi_distinct_24 = len({tuple(M) for M in psi_on_G24.values()}) == 24

    # 4. Construct the remaining 4 irreps directly as explicit matrix representations:
    #    rep 2  = psi_on_G24
    #    rep 2' = psi_on_G24 * chi_1p
    #    rep 2''= psi_on_G24 * chi_1pp
    #    rep 3  = adjoint action of psi_on_G24 on pure quaternion basis (qi, qj, qk)
    chi_2 = {g: q_simplify(psi_on_G24[g].trace()) for g in G24}
    chi_2p = {g: q_simplify(chi_2[g] * chi_1p[g]) for g in G24}
    chi_2pp = {g: q_simplify(chi_2[g] * chi_1pp[g]) for g in G24}

    q_basis = [qi, qj, qk]
    chi_3 = {}
    rep3_hom_ok = True
    rep3_mats = {}
    for g in G24:
        U = psi_on_G24[g]
        Ui = mat_simplify(U.inv())
        R3 = sp.zeros(3, 3)
        for col, qb in enumerate(q_basis):
            conj = mat_simplify(U * qb * Ui)
            for row, qa in enumerate(q_basis):
                # tr(qa * qb) = -2 delta_{ab}
                R3[row, col] = q_simplify(sp.Rational(-1, 2) * (qa * conj).trace())
        rep3_mats[g] = R3
        chi_3[g] = q_simplify(R3.trace())
    for g1 in G24:
        for g2 in G24:
            if mat_simplify(rep3_mats[g1] * rep3_mats[g2]) != rep3_mats[perm_mul(g1, g2)]:
                rep3_hom_ok = False
                break

    irreps_2T = {
        "1": (1, chi_1),
        "1'": (1, chi_1p),
        "1''": (1, chi_1pp),
        "3": (3, chi_3),
        "2": (2, chi_2),
        "2'": (2, chi_2p),
        "2''": (2, chi_2pp),
    }

    # Verify exact row orthogonality (all 7x7 pairs) and sum of squared dims == 24!
    row_ortho_exact = True
    for n1, (_, c1) in irreps_2T.items():
        for n2, (_, c2) in irreps_2T.items():
            ip = q_simplify(
                sp.Rational(1, 24) * sum(c1[g] * sp.conjugate(c2[g]) for g in G24)
            )
            if ip != (1 if n1 == n2 else 0):
                row_ortho_exact = False
    sum_dim_sq = sum(d * d for d, _ in irreps_2T.values())

    # Verify exact conjugacy classes of G24 (7 classes) and G48 (8 classes) & column orthogonality!
    def conj_classes(G):
        rem = list(G)
        cls_list = []
        while rem:
            g = rem[0]
            c = sorted({perm_mul(perm_mul(u, g), perm_inv(u)) for u in G})
            cls_list.append(c)
            c_set = set(c)
            rem = [x for x in rem if x not in c_set]
        return cls_list

    cls24 = conj_classes(G24)
    cls48 = conj_classes(G48)
    cls24_sizes = sorted(len(c) for c in cls24)
    cls48_sizes = sorted(len(c) for c in cls48)

    col_ortho_exact = True
    for i, ci in enumerate(cls24):
        gi = ci[0]
        for j, cj in enumerate(cls24):
            gj = cj[0]
            val = q_simplify(sum(ch[gi] * sp.conjugate(ch[gj]) for _, ch in irreps_2T.values()))
            target = sp.Rational(24, len(ci)) if i == j else sp.Integer(0)
            if val != target:
                col_ortho_exact = False

    # ---- Exact 8D Tangent Representation Decomposition & CP Fusion ----
    I8 = sp.eye(8)
    J8 = perm_to_sympy_mat(J_chi)
    P_even = sp.Rational(1, 2) * (I8 + J8)
    P_odd = sp.Rational(1, 2) * (I8 - J8)
    mats48 = {g: perm_to_sympy_mat(g) for g in G48}

    def tr_sub(g, P):
        return q_simplify((mats48[g] * P).trace())

    ip_even_24 = q_simplify(sp.Rational(1, 24) * sum(tr_sub(g, P_even) ** 2 for g in G24))
    ip_odd_24 = q_simplify(sp.Rational(1, 24) * sum(tr_sub(g, P_odd) ** 2 for g in G24))
    ip_cross_24 = q_simplify(sp.Rational(1, 24) * sum(tr_sub(g, P_even) * tr_sub(g, P_odd) for g in G24))
    ip_even_48 = q_simplify(sp.Rational(1, 48) * sum(tr_sub(g, P_even) ** 2 for g in G48))
    ip_odd_48 = q_simplify(sp.Rational(1, 48) * sum(tr_sub(g, P_odd) ** 2 for g in G48))
    ip_cross_48 = q_simplify(sp.Rational(1, 48) * sum(tr_sub(g, P_even) * tr_sub(g, P_odd) for g in G48))

    mult_even = {}
    mult_odd = {}
    for nm, (_, ch) in irreps_2T.items():
        me = q_simplify(sp.Rational(1, 24) * sum(tr_sub(g, P_even) * sp.conjugate(ch[g]) for g in G24))
        mo = q_simplify(sp.Rational(1, 24) * sum(tr_sub(g, P_odd) * sp.conjugate(ch[g]) for g in G24))
        mult_even[nm] = int(me)
        mult_odd[nm] = int(mo)

    # Construct EXACT 8x8 central idempotent projectors Pi_rho over Q(omega)
    def central_projector(nm):
        d_rho, ch = irreps_2T[nm]
        P = sp.zeros(8, 8)
        for g in G24:
            P += sp.conjugate(ch[g]) * mats48[g]
        return mat_simplify(sp.Rational(d_rho, 24) * P)

    Pi_1 = central_projector("1")
    Pi_3 = central_projector("3")
    Pi_2p = central_projector("2'")
    Pi_2pp = central_projector("2''")
    proj_list = [Pi_1, Pi_3, Pi_2p, Pi_2pp]

    proj_ranks = [P.rank() for P in proj_list]
    proj_idempotent_exact = all(mat_simplify(P * P - P) == sp.zeros(8) for P in proj_list)
    proj_orthogonal_exact = all(
        mat_simplify(proj_list[i] * proj_list[j]) == sp.zeros(8)
        for i in range(4) for j in range(4) if i != j
    )
    proj_sum_even = (mat_simplify(Pi_1 + Pi_3 - P_even) == sp.zeros(8))
    proj_sum_odd = (mat_simplify(Pi_2p + Pi_2pp - P_odd) == sp.zeros(8))
    proj_complete = (mat_simplify(Pi_1 + Pi_3 + Pi_2p + Pi_2pp - I8) == sp.zeros(8))

    # EXACT CP FUSION: dCP commutes with Pi_1, Pi_3 and SWAPS Pi_2' <-> Pi_2''!
    M_CP = mats48[pCP]
    M_CP_inv = mats48[perm_inv(pCP)]
    cp_preserves_1_and_3 = (
        mat_simplify(M_CP * Pi_1 * M_CP_inv - Pi_1) == sp.zeros(8)
        and mat_simplify(M_CP * Pi_3 * M_CP_inv - Pi_3) == sp.zeros(8)
    )
    cp_fuses_2p_2pp_exact = (
        mat_simplify(M_CP * Pi_2p * M_CP_inv - Pi_2pp) == sp.zeros(8)
        and mat_simplify(M_CP * Pi_2pp * M_CP_inv - Pi_2p) == sp.zeros(8)
    )

    return {
        "G_orient_order": len(G24),
        "G_orient_profile": prof24,
        "G_orient_minus_order": len(G24m),
        "G_orient_minus_profile": prof24m,
        "G_CP_order": len(G48),
        "G_CP_profile": prof48,
        "J_chi_in_G24": bool(j_chi_in_G24),
        "J_chi_central_G48": bool(j_chi_central_G48),
        "phi_all_linear_on_F3_2": bool(all_linear_on_f3_2),
        "phi_bijective_GL2F3": bool(phi_bijective_GL2F3),
        "phi_bijective_SL2F3": bool(phi_bijective_SL2F3),
        "phi_hom_all_2304_pairs": bool(phi_hom_all_2304),
        "phi_J_chi_equals_negI2": bool(phi_J_chi_is_negI),
        "Q8_commutator_order": Q8_order,
        "Q8_profile": Q8_profile,
        "cosets_partition_G24": bool(cosets_partition_G24),
        "hurwitz_psi_hom_all_576_pairs": bool(psi_hom_all_576),
        "hurwitz_psi_faithful_24": bool(psi_distinct_24),
        "rep3_adjoint_hom_exact": bool(rep3_hom_ok),
        "char_table_row_ortho_exact": bool(row_ortho_exact),
        "char_table_col_ortho_exact": bool(col_ortho_exact),
        "char_table_sum_dim_sq": int(sum_dim_sq),
        "conj_class_sizes_2T": cls24_sizes,
        "conj_class_sizes_GL2F3": cls48_sizes,
        "schur_ip_2T_even_odd_cross": [int(ip_even_24), int(ip_odd_24), int(ip_cross_24)],
        "schur_ip_GL2F3_even_odd_cross": [int(ip_even_48), int(ip_odd_48), int(ip_cross_48)],
        "mult_2T_even_4D": mult_even,
        "mult_2T_odd_4D": mult_odd,
        "central_projector_ranks": proj_ranks,
        "central_projectors_idempotent_exact": bool(proj_idempotent_exact),
        "central_projectors_orthogonal_exact": bool(proj_orthogonal_exact),
        "central_projectors_split_even_odd_exact": bool(proj_sum_even and proj_sum_odd and proj_complete),
        "cp_preserves_1_and_3_exact": bool(cp_preserves_1_and_3),
        "cp_fuses_2p_2pp_exact": bool(cp_fuses_2p_2pp_exact),
    }


# ============================================================================
# Section 4: Independent Finite-Field SL(3, F_p) Dichotomy & Chiral Orbits
# ============================================================================

def sieve_primes(limit: int):
    is_p = [True] * (limit + 1)
    is_p[0] = is_p[1] = False
    for i in range(2, int(limit ** (1 / 2)) + 1):
        if is_p[i]:
            for j in range(i * i, limit + 1, i):
                is_p[j] = False
    return [p for p in range(2, limit + 1) if is_p[p]]


def fp_matmul(A, B, p):
    return tuple(
        tuple(sum(A[i][k] * B[k][j] for k in range(3)) % p for j in range(3))
        for i in range(3)
    )


def fp_det(A, p):
    return (
        A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1])
        - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0])
        + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0])
    ) % p


def fp_inv_gauss_jordan(A, p):
    """Disjoint F_p matrix inverse via exact Gauss-Jordan elimination (does NOT assume det==1)."""
    aug = [
        [A[i][j] % p for j in range(3)] + [1 if i == j else 0 for j in range(3)]
        for i in range(3)
    ]
    for col in range(3):
        piv = None
        for r in range(col, 3):
            if aug[r][col] % p != 0:
                piv = r
                break
        if piv is None:
            raise ValueError("Singular matrix over F_p")
        if piv != col:
            aug[col], aug[piv] = aug[piv], aug[col]
        inv_p = pow(aug[col][col], p - 2, p)
        aug[col] = [(v * inv_p) % p for v in aug[col]]
        for r in range(3):
            if r != col and aug[r][col] != 0:
                fac = aug[r][col]
                aug[r] = [(aug[r][c] - fac * aug[col][c]) % p for c in range(6)]
    return tuple(tuple(row[3:]) for row in aug)


def fp_tr(A, p):
    return (A[0][0] + A[1][1] + A[2][2]) % p


def fp_transpose(A):
    return tuple(tuple(A[j][i] for j in range(3)) for i in range(3))


def fp_traces9_and_bar(A, B, p):
    Ai = fp_inv_gauss_jordan(A, p)
    Bi = fp_inv_gauss_jordan(B, p)
    AB = fp_matmul(A, B, p)
    C = fp_matmul(fp_matmul(AB, Ai, p), Bi, p)
    Ci = fp_inv_gauss_jordan(C, p)
    t9_tuple = (
        fp_tr(A, p), fp_tr(Ai, p),
        fp_tr(B, p), fp_tr(Bi, p),
        fp_tr(AB, p), fp_tr(fp_matmul(Bi, Ai, p), p),
        fp_tr(fp_matmul(A, Bi, p), p), fp_tr(fp_matmul(Ai, B, p), p),
        fp_tr(C, p),
    )
    return t9_tuple, fp_tr(Ci, p), C


def verify_finite_field_dichotomy_and_orbits():
    primes_53 = sieve_primes(53)
    primes_29 = [p for p in primes_53 if p <= 29]

    dichotomy_29 = []
    reciprocity_all_53_match = True
    for p in primes_53:
        roots_exh = [r for r in range(p) if (r * r + 3 * r + 9) % p == 0]
        # Independent quadratic-reciprocity classification via discriminant -27 mod p
        if p == 3:
            expected_count = 1
            kind = "ramified_collision"
        elif p == 2:
            # Over F_2: r^2 + r + 1 == 0 has 0 roots
            expected_count = 0
            kind = "inert"
        else:
            leg = pow((-27) % p, (p - 1) // 2, p)
            if leg == 1:
                expected_count = 2
                kind = "split_chiral_pair"
            else:
                expected_count = 0
                kind = "inert"
        # Cross-check equivalence with p mod 3
        mod3_ok = (
            (p == 3 and expected_count == 1)
            or (p % 3 == 1 and expected_count == 2)
            or (p % 3 == 2 and expected_count == 0)
        )
        if len(roots_exh) != expected_count or not mod3_ok:
            reciprocity_all_53_match = False
        if p in primes_29:
            dichotomy_29.append({
                "p": p,
                "p_mod_3": p % 3,
                "roots": roots_exh,
                "kind": kind,
            })

    # Explicit SL(3, F_p) realizations of 0_+- at all split primes p in {7, 13, 19}
    split_fixed_checks = []
    for p in (7, 13, 19):
        # Find smallest primitive cube root of unity w_p != 1 in F_p
        w_p = min(x for x in range(2, p) if pow(x, 3, p) == 1)
        A0 = ((1, 0, 0), (0, w_p, 0), (0, 0, (w_p * w_p) % p))
        B0 = ((0, 1, 0), (0, 0, 1), (1, 0, 0))
        det_ok = (fp_det(A0, p) == 1 and fp_det(B0, p) == 1)
        t_plus, t9bar_plus, _ = fp_traces9_and_bar(A0, B0, p)
        A0i, B0i = fp_inv_gauss_jordan(A0, p), fp_inv_gauss_jordan(B0, p)
        t_iota, _, _ = fp_traces9_and_bar(fp_transpose(A0i), fp_transpose(B0i), p)
        t_L, _, _ = fp_traces9_and_bar(A0, fp_matmul(A0, B0, p), p)
        t_R, _, _ = fp_traces9_and_bar(fp_matmul(B0, A0, p), B0, p)
        t_CP, _, _ = fp_traces9_and_bar(fp_transpose(B0i), fp_transpose(A0i), p)
        split_fixed_checks.append({
            "p": p,
            "omega_p": w_p,
            "det_ok": bool(det_ok),
            "traces8_zero": (t_plus[:8] == (0,) * 8),
            "t9_plus": t_plus[8],
            "t9_minus": t_iota[8],
            "chiral_distinct": (t_plus[8] != t_iota[8] and t9bar_plus == t_iota[8]),
            "roots_match_polynomial": (sorted([t_plus[8], t_iota[8]]) == [r for r in range(p) if (r * r + 3 * r + 9) % p == 0]),
            "fixed_under_L_R_CP": (t_L == t_plus and t_R == t_plus and t_CP == t_plus),
        })

    # Disjoint generic native chiral pairs over SL(3, F_p) for p in {2, 3, 5, 7}
    # using companion matrices * elementary shears (NOT producer's unipotent formula)
    orbit_audits = []
    for p in (2, 3, 5, 7):
        witness = None
        for a in range(p):
            for b in range(p):
                for c in range(p):
                    compA = ((0, 0, 1), (1, 0, (-b) % p), (0, 1, a))
                    shA = ((1, c, 0), (0, 1, 1), (0, 0, 1))
                    A = fp_matmul(shA, compA, p)
                    compB = ((0, 1, 0), (0, 0, 1), (1, (-a) % p, (b + 1) % p))
                    shB = ((1, 0, 0), (c, 1, 0), (1, b, 1))
                    B = fp_matmul(compB, shB, p)
                    t9_vec, t9bar, _ = fp_traces9_and_bar(A, B, p)
                    if t9_vec[8] != t9bar:
                        witness = (A, B)
                        break
                if witness is not None:
                    break
            if witness is not None:
                break

        A, B = witness
        Ai, Bi = fp_inv_gauss_jordan(A, p), fp_inv_gauss_jordan(B, p)
        A_iota, B_iota = fp_transpose(Ai), fp_transpose(Bi)
        det_ok = (fp_det(A, p) == 1 and fp_det(B, p) == 1 and fp_det(A_iota, p) == 1 and fp_det(B_iota, p) == 1)

        def explore_orbit(U0, V0, cap=500):
            t0, t0bar, _ = fp_traces9_and_bar(U0, V0, p)
            seen = {t0}
            q = deque([(U0, V0)])
            t9_viols = 0
            lawton_viols = 0
            conj_viols = 0
            while q and len(seen) < cap:
                cA, cB = q.popleft()
                cAi, cBi = fp_inv_gauss_jordan(cA, p), fp_inv_gauss_jordan(cB, p)
                _, _, C_cur = fp_traces9_and_bar(cA, cB, p)
                moves = [
                    (cA, fp_matmul(cA, cB, p), cA),
                    (fp_matmul(cB, cA, p), cB, cB),
                    (cA, fp_matmul(cAi, cB, p), cAi),
                    (fp_matmul(cBi, cA, p), cB, cBi),
                ]
                for nA, nB, conj_g in moves:
                    nt, ntbar, C_nxt = fp_traces9_and_bar(nA, nB, p)
                    if nt[8] != t0[8]:
                        t9_viols += 1
                    P_mod = lawton_P_formula(*nt[:8]) % p
                    if (nt[8] + ntbar) % p != P_mod:
                        lawton_viols += 1
                    # Verify exact commutator conjugacy C_nxt == conj_g * C_cur * conj_g^{-1}
                    conj_gi = fp_inv_gauss_jordan(conj_g, p)
                    if C_nxt != fp_matmul(fp_matmul(conj_g, C_cur, p), conj_gi, p):
                        conj_viols += 1
                    if nt not in seen:
                        seen.add(nt)
                        q.append((nA, nB))
            return {
                "t0": t0,
                "t9": t0[8],
                "t9bar": t0bar,
                "seen": seen,
                "size": len(seen),
                "complete": (len(q) == 0),
                "t9_viols": t9_viols,
                "lawton_viols": lawton_viols,
                "conj_viols": conj_viols,
            }

        orb_plus = explore_orbit(A, B)
        orb_iota = explore_orbit(A_iota, B_iota)
        disjoint = (len(orb_plus["seen"] & orb_iota["seen"]) == 0)

        orbit_audits.append({
            "p": p,
            "det_ok": bool(det_ok),
            "t9_plus": orb_plus["t9"],
            "t9_iota": orb_iota["t9"],
            "chiral_distinct": (orb_plus["t9"] != orb_iota["t9"] and orb_plus["t9bar"] == orb_iota["t9"]),
            "orbit_plus_size": orb_plus["size"],
            "orbit_plus_complete": orb_plus["complete"],
            "orbit_iota_size": orb_iota["size"],
            "orbit_iota_complete": orb_iota["complete"],
            "t9_invariant_violations": orb_plus["t9_viols"] + orb_iota["t9_viols"],
            "lawton_mod_p_violations": orb_plus["lawton_viols"] + orb_iota["lawton_viols"],
            "commutator_conjugacy_violations": orb_plus["conj_viols"] + orb_iota["conj_viols"],
            "two_orbits_strictly_disjoint": bool(disjoint),
        })

    return {
        "primes_tested_extended_count": len(primes_53),
        "reciprocity_matches_all_primes_le_53": bool(reciprocity_all_53_match),
        "prime_root_dichotomy_le_29": dichotomy_29,
        "split_fixed_point_realizations": split_fixed_checks,
        "chiral_orbit_audits": orbit_audits,
    }


# ============================================================================
# Section 5: Producer Script & Output Audit (AST, --control, JSON cross-check)
# ============================================================================

def ast_audit_script(path: Path, forbidden_imports=()):
    src = path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(path))

    float_literals = []
    complex_literals = []
    rng_hits = []
    forbidden_hits = []
    hardcoded_check_literals = []
    return_dict_bool_literals = []

    rng_names = {"random", "secrets", "randint", "randrange", "uniform", "gauss", "normal", "default_rng"}

    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            if isinstance(node.value, float):
                float_literals.append((node.lineno, node.value))
            elif isinstance(node.value, complex):
                complex_literals.append((node.lineno, str(node.value)))
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in rng_names:
                    rng_hits.append((node.lineno, alias.name))
                if alias.name in forbidden_imports:
                    forbidden_hits.append((node.lineno, alias.name))
        elif isinstance(node, ast.ImportFrom):
            mod = node.module or ""
            if mod in rng_names or any(a.name in rng_names for a in node.names):
                rng_hits.append((node.lineno, mod))
            if mod in forbidden_imports:
                forbidden_hits.append((node.lineno, mod))
        elif isinstance(node, ast.Attribute):
            if node.attr in rng_names:
                rng_hits.append((node.lineno, node.attr))
        elif isinstance(node, ast.Assign):
            # Check if assigning `checks = {...}` with any bare bool literal
            for tgt in node.targets:
                if isinstance(tgt, ast.Name) and tgt.id == "checks" and isinstance(node.value, ast.Dict):
                    for k, v in zip(node.value.keys, node.value.values):
                        if isinstance(v, ast.Constant) and isinstance(v.value, bool):
                            hardcoded_check_literals.append((v.lineno, getattr(k, "value", None), v.value))
        elif isinstance(node, ast.Return) and isinstance(node.value, ast.Dict):
            for k, v in zip(node.value.keys, node.value.values):
                if isinstance(v, ast.Constant) and isinstance(v.value, bool):
                    return_dict_bool_literals.append((v.lineno, getattr(k, "value", None), v.value))

    return {
        "file": path.name,
        "float_literal_count": len(float_literals),
        "complex_literal_count": len(complex_literals),
        "rng_hit_count": len(rng_hits),
        "forbidden_import_count": len(forbidden_hits),
        "hardcoded_checks_bool_count": len(hardcoded_check_literals),
        "return_dict_bool_literal_count": len(return_dict_bool_literals),
    }


def audit_producer_and_crosscheck(exact_chiral, exact_group, exact_ff):
    here = Path(__file__).resolve().parent
    prod_script = here / "voice5_higher_rank_sl3.py"
    prod_json_path = here / "voice5_higher_rank_sl3_out.json"
    self_script = Path(__file__).resolve()

    prod_ast = ast_audit_script(prod_script)
    self_ast = ast_audit_script(self_script, forbidden_imports=("voice5_higher_rank_sl3",))

    # Run producer in --control mode under isolated Python (-I)
    proc = subprocess.run(
        [sys.executable, "-I", str(prod_script), "--control"],
        capture_output=True,
        check=False,
    )
    ctrl_rc = proc.returncode
    ctrl_stderr_bytes = len(proc.stderr)
    ctrl_stdout = proc.stdout.decode("utf-8", errors="replace")
    ctrl_reported_fail = ("VOICE5_PASS=False CONTROL=True" in ctrl_stdout)

    # Cross-check producer output JSON against our independent exact derivations
    prod_out = json.loads(prod_json_path.read_text(encoding="utf-8"))
    pt = prod_out["chiral_existence_tangent"]
    pff = prod_out["finite_field_census"]
    tol = 10 ** -9

    json_crosscheck = {
        "producer_all_pass_true": (prod_out.get("all_pass") is True),
        "P0_Q0_disc0_match": (
            abs(pt["P0_real"] - exact_chiral["P0_exact"]) < tol
            and abs(pt["Q0_real"] - exact_chiral["Q0_exact"]) < tol
            and abs(pt["discriminant_0"] - exact_chiral["discriminant_0_exact"]) < tol
        ),
        "group_orders_and_profiles_match": (
            pt["G_orient_order"] == exact_group["G_orient_order"]
            and pt["G_orient_minus_order"] == exact_group["G_orient_minus_order"]
            and pt["G_CP_order"] == exact_group["G_CP_order"]
            and [tuple(x) for x in pt["G_orient_profile"]] == exact_group["G_orient_profile"]
            and [tuple(x) for x in pt["G_CP_profile"]] == exact_group["G_CP_profile"]
        ),
        "schur_ips_match": (
            [round(x) for x in pt["schur_ip_2T_even_odd"]] == exact_group["schur_ip_2T_even_odd_cross"][:2]
            and [round(x) for x in pt["schur_ip_GL2F3_even_odd"]] == exact_group["schur_ip_GL2F3_even_odd_cross"][:2]
        ),
        "irrep_multiplicities_match": (
            {k: round(v) for k, v in pt["mult_2T_even_4D"].items()} == exact_group["mult_2T_even_4D"]
            and {k: round(v) for k, v in pt["mult_2T_odd_4D"].items()} == exact_group["mult_2T_odd_4D"]
        ),
        "prime_dichotomy_le_29_match": (
            pff["prime_root_dichotomy"] == exact_ff["prime_root_dichotomy_le_29"]
        ),
    }

    return {
        "producer_ast": prod_ast,
        "referee_self_ast": self_ast,
        "control_mode_rc": int(ctrl_rc),
        "control_mode_stderr_bytes": int(ctrl_stderr_bytes),
        "control_mode_reported_fail": bool(ctrl_reported_fail),
        "json_crosscheck": json_crosscheck,
    }


# ============================================================================
# Main Referee Execution
# ============================================================================

def main():
    tol_num = 10 ** -11
    tol_conj = 10 ** -12

    sec1_z = verify_lawton_sl3_z()
    sec1_c = verify_lawton_sl3_c_and_guardrail3()
    sec2 = verify_chiral_split_exact_sympy()

    # Section 3: exact SymPy tangent derivations at 0_+ and 0_-
    _, wh_basis = weyl_heisenberg_sl3_basis()
    A0, B0 = exact_weyl_heisenberg_pair()
    A0i = mat_simplify(adjugate_3x3_sympy(A0))

    tan_plus = exact_tangent_at_node(A0, B0, wh_basis)
    tan_minus = exact_tangent_at_node(A0i, B0, wh_basis)

    ok_pL, pL = sympy_mat_to_perm(tan_plus["dL"])
    ok_pR, pR = sympy_mat_to_perm(tan_plus["dR"])
    ok_pCP, pCP = sympy_mat_to_perm(tan_plus["dCP"])
    ok_pLm, pLm = sympy_mat_to_perm(tan_minus["dL"])
    ok_pRm, pRm = sympy_mat_to_perm(tan_minus["dR"])
    ok_pCPm, pCPm = sympy_mat_to_perm(tan_minus["dCP"])
    all_six_exact_perms = all([ok_pL, ok_pR, ok_pCP, ok_pLm, ok_pRm, ok_pCPm])

    expm_xcheck = verify_nonlinear_expm_tangent_crosscheck(
        tan_plus["dL"], tan_plus["dR"], tan_plus["dCP"]
    )
    sec3_grp = analyze_groups_isomorphism_and_irreps(pL, pR, pCP, pLm, pRm)

    sec4 = verify_finite_field_dichotomy_and_orbits()
    sec5 = audit_producer_and_crosscheck(sec2, sec3_grp, sec4)

    checks = {
        "sec1_lawton_exact_SL3_Z_disjoint_ensemble": (
            sec1_z["max_det_err"] == 0
            and sec1_z["max_lawton_P_err"] == 0
            and all(v == 0 for v in sec1_z["symmetry_errs"].values())
            and sec1_z["chiral_pairs_count"] > 0
        ),
        "sec1_lawton_SL3_C_expm_and_guardrail3_invariance": (
            sec1_c["max_det_err"] < tol_conj
            and sec1_c["max_lawton_P_err"] < tol_num
            and sec1_c["max_sym_err"] < tol_num
            and sec1_c["max_chiral_gap"] > 10 ** -2
            and sec1_c["guardrail3_sl3_conj_max_err"] < tol_conj
            and sec1_c["guardrail3_su3_conj_max_err"] < tol_conj
            and sec1_c["adversarial_broken_frame_min_diff"] > 10 ** -2
        ),
        "sec2_exact_Q_omega_chiral_split_and_conjugacies": (
            sec2["det_A0"] == 1
            and sec2["det_B0"] == 1
            and sec2["exact_inverses_ok"]
            and sec2["all_8_traces_zero_at_0plus"]
            and sec2["all_8_traces_zero_at_0minus"]
            and sec2["C_plus_equals_w2_I3"]
            and sec2["C_minus_equals_w_I3"]
            and sec2["t9_distinct"]
            and sec2["P0_exact"] == -3
            and sec2["Q0_exact"] == 9
            and sec2["discriminant_0_exact"] == -27
            and sec2["quad_plus_res_exact"] == 0
            and sec2["quad_minus_res_exact"] == 0
            and sec2["CP_preserves_C_plus_exact"]
            and sec2["tau_swaps_to_C_minus_exact"]
            and sec2["iota_swaps_to_C_minus_exact"]
            and sec2["CP_DFT_conjugacy_exact"]
            and sec2["L_conjugacy_exact"]
            and sec2["R_conjugacy_exact"]
            and sec2["tau_conjugacy_to_0minus_exact"]
            and sec2["iota_equals_0minus_exact"]
        ),
        "sec3_exact_sympy_tangent_descent_and_expm_crosscheck": (
            tan_plus["ker_equals_gauge_exact"]
            and tan_minus["ker_equals_gauge_exact"]
            and all(tan_plus["descent_zero_res"])
            and all(tan_minus["descent_zero_res"])
            and all_six_exact_perms
            and expm_xcheck["max_expm_err_L"] < tol_num
            and expm_xcheck["max_expm_err_R"] < tol_num
            and expm_xcheck["max_expm_err_CP"] < tol_num
        ),
        "sec3_explicit_SL2F3_GL2F3_isomorphism_and_J_chi": (
            sec3_grp["G_orient_order"] == 24
            and sec3_grp["G_orient_minus_order"] == 24
            and sec3_grp["G_orient_profile"] == [(1, 1), (2, 1), (3, 8), (4, 6), (6, 8)]
            and sec3_grp["G_orient_minus_profile"] == [(1, 1), (2, 1), (3, 8), (4, 6), (6, 8)]
            and sec3_grp["G_CP_order"] == 48
            and sec3_grp["G_CP_profile"] == [(1, 1), (2, 13), (3, 8), (4, 6), (6, 8), (8, 12)]
            and sec3_grp["J_chi_in_G24"]
            and sec3_grp["J_chi_central_G48"]
            and sec3_grp["phi_all_linear_on_F3_2"]
            and sec3_grp["phi_bijective_GL2F3"]
            and sec3_grp["phi_bijective_SL2F3"]
            and sec3_grp["phi_hom_all_2304_pairs"]
            and sec3_grp["phi_J_chi_equals_negI2"]
        ),
        "sec3_constructive_2T_irreps_decomposition_and_CP_fusion": (
            sec3_grp["Q8_commutator_order"] == 8
            and sec3_grp["Q8_profile"] == [(1, 1), (2, 1), (4, 6)]
            and sec3_grp["cosets_partition_G24"]
            and sec3_grp["hurwitz_psi_hom_all_576_pairs"]
            and sec3_grp["hurwitz_psi_faithful_24"]
            and sec3_grp["rep3_adjoint_hom_exact"]
            and sec3_grp["char_table_row_ortho_exact"]
            and sec3_grp["char_table_col_ortho_exact"]
            and sec3_grp["char_table_sum_dim_sq"] == 24
            and sec3_grp["conj_class_sizes_2T"] == [1, 1, 4, 4, 4, 4, 6]
            and sec3_grp["schur_ip_2T_even_odd_cross"] == [2, 2, 0]
            and sec3_grp["schur_ip_GL2F3_even_odd_cross"] == [2, 1, 0]
            and sec3_grp["mult_2T_even_4D"] == {"1": 1, "1'": 0, "1''": 0, "3": 1, "2": 0, "2'": 0, "2''": 0}
            and sec3_grp["mult_2T_odd_4D"] == {"1": 0, "1'": 0, "1''": 0, "3": 0, "2": 0, "2'": 1, "2''": 1}
            and sec3_grp["central_projector_ranks"] == [1, 3, 2, 2]
            and sec3_grp["central_projectors_idempotent_exact"]
            and sec3_grp["central_projectors_orthogonal_exact"]
            and sec3_grp["central_projectors_split_even_odd_exact"]
            and sec3_grp["cp_preserves_1_and_3_exact"]
            and sec3_grp["cp_fuses_2p_2pp_exact"]
        ),
        "sec4_prime_dichotomy_and_Fp_chiral_orbits": (
            sec4["reciprocity_matches_all_primes_le_53"]
            and [r["p"] for r in sec4["prime_root_dichotomy_le_29"] if r["kind"] == "ramified_collision"] == [3]
            and [r["p"] for r in sec4["prime_root_dichotomy_le_29"] if r["kind"] == "split_chiral_pair"] == [7, 13, 19]
            and all(
                r["det_ok"] and r["traces8_zero"] and r["chiral_distinct"]
                and r["roots_match_polynomial"] and r["fixed_under_L_R_CP"]
                for r in sec4["split_fixed_point_realizations"]
            )
            and all(
                r["det_ok"] and r["chiral_distinct"]
                and r["t9_invariant_violations"] == 0
                and r["lawton_mod_p_violations"] == 0
                and r["commutator_conjugacy_violations"] == 0
                and r["two_orbits_strictly_disjoint"]
                for r in sec4["chiral_orbit_audits"]
            )
        ),
        "sec5_producer_ast_control_and_json_crosscheck": (
            sec5["producer_ast"]["float_literal_count"] == 0
            and sec5["producer_ast"]["complex_literal_count"] == 0
            and sec5["producer_ast"]["rng_hit_count"] == 0
            and sec5["producer_ast"]["hardcoded_checks_bool_count"] == 0
            and sec5["producer_ast"]["return_dict_bool_literal_count"] == 0
            and sec5["referee_self_ast"]["float_literal_count"] == 0
            and sec5["referee_self_ast"]["complex_literal_count"] == 0
            and sec5["referee_self_ast"]["rng_hit_count"] == 0
            and sec5["referee_self_ast"]["forbidden_import_count"] == 0
            and sec5["referee_self_ast"]["hardcoded_checks_bool_count"] == 0
            and sec5["referee_self_ast"]["return_dict_bool_literal_count"] == 0
            and sec5["control_mode_rc"] == 1
            and sec5["control_mode_stderr_bytes"] == 0
            and sec5["control_mode_reported_fail"]
            and all(sec5["json_crosscheck"].values())
        ),
    }

    checks = {k: bool(v) for k, v in checks.items()}
    all_pass = bool(all(checks.values()))

    output = {
        "referee_target": "relays/pure_listening_campaign/voice5_higher_rank_sl3.py",
        "verdict": "PASS" if all_pass else "FAIL",
        "all_pass": all_pass,
        "checks": checks,
        "sec1_lawton_SL3_Z": sec1_z,
        "sec1_lawton_SL3_C_guardrail3": sec1_c,
        "sec2_exact_Q_omega_chiral_split": sec2,
        "sec3_exact_tangent_plus": {
            "M0_rank": tan_plus["M0_rank"],
            "gauge_rank": tan_plus["gauge_rank"],
            "ker_equals_gauge_exact": tan_plus["ker_equals_gauge_exact"],
            "descent_zero_res": tan_plus["descent_zero_res"],
            "dL_perm": list(pL) if ok_pL else None,
            "dR_perm": list(pR) if ok_pR else None,
            "dCP_perm": list(pCP) if ok_pCP else None,
        },
        "sec3_exact_tangent_minus": {
            "M0_rank": tan_minus["M0_rank"],
            "gauge_rank": tan_minus["gauge_rank"],
            "ker_equals_gauge_exact": tan_minus["ker_equals_gauge_exact"],
            "descent_zero_res": tan_minus["descent_zero_res"],
            "dL_perm": list(pLm) if ok_pLm else None,
            "dR_perm": list(pRm) if ok_pRm else None,
            "dCP_perm": list(pCPm) if ok_pCPm else None,
        },
        "sec3_nonlinear_expm_crosscheck": expm_xcheck,
        "sec3_groups_isomorphism_irreps": sec3_grp,
        "sec4_finite_field_census": sec4,
        "sec5_producer_audit": sec5,
    }

    out_path = Path(__file__).with_name("voice5_higher_rank_sl3_referee_out.json")
    out_path.write_text(json.dumps(output, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(f"VOICE5_REFEREE_VERDICT={'PASS' if all_pass else 'FAIL'}")
    for k, v in checks.items():
        print(f"  [{'PASS' if v else 'FAIL'}] {k}")

    if not all_pass:
        sys.exit(1)


if __name__ == "__main__":
    main()
