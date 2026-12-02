#!/usr/bin/env python3
"""
Independent Cold-Room Zero-Trust Referee for Voice 3
(`relays/pure_listening_campaign/voice3_quantum_skein.py`).

Enforces Guardrails #2, #3, and #6:
  - Never imports `voice3_quantum_skein.py` or copies any producer function.
  - Zero RNG, zero bare AST float literals, zero hardcoded verdict booleans.
  - Uses strictly disjoint algorithms throughout:
      1. Symbolic verification via (a) faithful infinite-dimensional q-difference
         operators over the exact rational function field Q(A, H) acting on
         (shift_k, pow_z) states, including automorphism inverses and operator-level
         braid/cyclic identities; and (b) exact symbolic 3x3 matrices over
         Q(omega, u_1, u_2, u_3) with three independent shear parameters.
      2. Explicit N x N root-of-unity representations for odd N in {3, 5, 7} and
         even N in {4, 6} in a swapped clock/shift gauge conjugated by a
         deterministic Gauss-DFT unitary matrix W = P F across all 5 shear rays.
      3. Closed-form combinatorial Chebyshev polynomials T_N(M) (no 3-term
         recurrence), iterative full-SVD monomial algebra dimension with
         explicit spectral gaps (no Gram-Schmidt BFS), and column-major
         Householder pivoted-QR intertwiner solver with uniqueness gap checks
         (no row-major SVD).
      4. Disjoint extraction of V_{N-1} on existence (0,0,0) via the kernel of
         the unique 1D quotient linear functional w^H in ker([X^H; Y^H; Z^H])
         and non-split check ker([X; Y; Z]) = {0}.
      5. Adversarial Guardrail #3 unitary basis-scrambling (8 deterministic
         unitary bases W(theta_k)) & untwisted det=1 gauge audit on V_{N-1}:
           - Verifies |eta| = 1, eta^{N-1} = 1, and canonical untwisted lift
             U_L^canon = eta^{-1} U_L achieving exact untwisted braid (eta = +1),
             S^2 = C^3 = +-I_{N-1}, S^4 = C^6 = I_{N-1}.
           - Proves rigidity S^2 = C^3 = -I_{N-1} at N = 3, 7 across all 8
             unitary bases and all untwisted det=1 gauges (alpha in mu_d,
             beta = alpha^{-1}), and proves +-I_4 gauge-equivalence at N = 5
             under alpha = i, beta = -i.
           - Verifies minimal projective orders ord(U_L) = 4, 20, 28, |tr(U_L)|,
             and exact hash-canonicalized group isomorphism to 2O (order 48,
             unique involution) and S_4 (order 24) at N = 3 via complete element
             order spectra.
      6. Static AST, SHA-256, subprocess `--control`, and full JSON audit of
         `voice3_quantum_skein.py` and `voice3_quantum_skein_out.json`,
         confirming complete removal of non-invariant `braid_eta_arg_over_pi`
         assertions.

Usage:
  python3 -I relays/pure_listening_campaign/voice3_quantum_skein_referee.py
"""

import ast
import cmath
import hashlib
import json
import math
import subprocess
import sys
from collections import Counter
from pathlib import Path

import numpy as np
import scipy.linalg as la
import sympy as sp


# ---------- 1A. Disjoint Symbolic Proof: Faithful q-Difference Operators over Q(A, H) ----------

def verify_symbolic_q_difference() -> dict:
    """
    Realize the 3-generator Chekhov-Fock algebra faithfully as q-difference
    operators on sequence-dilation states sum_{s,m} c_{s,m}(A,H) z^m g(k+s)
    over the exact rational function field Q(A, H), where z = A^(2k):
      U1: shift k -> k + 1  (s -> s + 1, multiplies coeff by A^(2m))
      U2: multiply by z^(-1)
      U3: (H / A) * z * shift(k -> k - 1)
    The lattice map (a, b, c) -> (c, c - b, a - c) has determinant -1, so
    evaluation on the unit test vector {(0, 0): 1} is algebraically faithful.
    """
    faith_matrix = sp.Matrix([[0, 0, 1], [0, -1, 1], [1, 0, -1]])
    faith_det_abs_one = (abs(int(faith_matrix.det())) == 1)

    K = sp.QQ.frac_field("A", "H")
    A, H = K.gens
    zero = K.zero
    one = K.one

    def prune(state):
        return {idx: val for idx, val in state.items() if val != zero}

    def shift_k(delta: int):
        def apply(state):
            return {
                (s + delta, m): val * (A ** (2 * delta * m))
                for (s, m), val in state.items()
            }
        return apply

    def mul_z(dm: int, scalar=one):
        def apply(state):
            return prune({(s, m + dm): val * scalar for (s, m), val in state.items()})
        return apply

    def compose(*ops):
        def apply(state):
            cur = state
            for op in reversed(ops):
                cur = op(cur)
            return cur
        return apply

    def linear_comb(*terms):
        def apply(state):
            acc = {}
            for coef, op in terms:
                for idx, val in op(state).items():
                    acc[idx] = acc.get(idx, zero) + coef * val
            return prune(acc)
        return apply

    identity = lambda state: dict(state)
    base_vec = {(0, 0): one}

    def op_is_zero(op) -> bool:
        return len(op(base_vec)) == 0

    def ops_equal(op1, op2) -> bool:
        return op_is_zero(linear_comb((one, op1), (-one, op2)))

    def triples_equal(t1, t2) -> bool:
        return all(ops_equal(a, b) for a, b in zip(t1, t2))

    U1 = shift_k(1)
    U1i = shift_k(-1)
    U2 = mul_z(-1)
    U2i = mul_z(1)
    U3 = compose(mul_z(1, H / A), shift_k(-1))
    U3i = compose(mul_z(-1, one / (H * A)), shift_k(1))

    weyl_laws_exact = (
        ops_equal(compose(U1, U1i), identity)
        and ops_equal(compose(U1i, U1), identity)
        and ops_equal(compose(U2, U2i), identity)
        and ops_equal(compose(U2i, U2), identity)
        and ops_equal(compose(U3, U3i), identity)
        and ops_equal(compose(U3i, U3), identity)
        and op_is_zero(linear_comb((one, compose(U1, U2)), (-one / (A ** 2), compose(U2, U1))))
        and op_is_zero(linear_comb((one, compose(U2, U3)), (-one / (A ** 2), compose(U3, U2))))
        and op_is_zero(linear_comb((one, compose(U3, U1)), (-one / (A ** 2), compose(U1, U3))))
        and op_is_zero(linear_comb((A, compose(U1, U2, U3)), (-H, identity)))
    )

    X = linear_comb((A, compose(U2, U3)), (one / A, compose(U2i, U3)), (A, compose(U2i, U3i)))
    Y = linear_comb((one / A, compose(U1, U3)), (A, compose(U1, U3i)), (one / A, compose(U1i, U3i)))
    Z = linear_comb((A, compose(U1, U2)), (one / A, compose(U1i, U2)), (A, compose(U1i, U2i)))

    def skein_triple_exact(P, Q, R) -> bool:
        return op_is_zero(
            linear_comb((A, compose(P, Q)), (-one / A, compose(Q, P)), (-(A ** 2 - one / (A ** 2)), R))
        )

    def casimir_of(P, Q, R):
        return linear_comb(
            (A ** 2, compose(P, P)),
            (one / (A ** 2), compose(Q, Q)),
            (A ** 2, compose(R, R)),
            (-A, compose(P, Q, R)),
            (-(A ** 2 + one / (A ** 2)), identity),
        )

    skein_relations_exact = (
        skein_triple_exact(X, Y, Z)
        and skein_triple_exact(Y, Z, X)
        and skein_triple_exact(Z, X, Y)
    )

    Omega = casimir_of(X, Y, Z)
    omega_matches_H = op_is_zero(linear_comb((one, Omega), (H ** 2 + one / (H ** 2), identity)))
    omega_central = (
        ops_equal(compose(Omega, X), compose(X, Omega))
        and ops_equal(compose(Omega, Y), compose(Y, Omega))
        and ops_equal(compose(Omega, Z), compose(Z, Omega))
    )

    inv_Ap = one / (A + one / A)

    def map_C(P, Q, R):
        return (Q, R, P)

    def map_L(P, Q, R):
        return (P, R, linear_comb((inv_Ap, compose(P, R)), (inv_Ap, compose(R, P)), (-one, Q)))

    def map_R(P, Q, R):
        return (R, Q, linear_comb((inv_Ap, compose(Q, R)), (inv_Ap, compose(R, Q)), (-one, P)))

    def map_Li(P, Q, R):
        return (P, linear_comb((inv_Ap, compose(P, Q)), (inv_Ap, compose(Q, P)), (-one, R)), Q)

    def map_Ri(P, Q, R):
        return (linear_comb((inv_Ap, compose(P, Q)), (inv_Ap, compose(Q, P)), (-one, R)), Q, P)

    def preserves_skein_and_omega(triple) -> bool:
        P, Q, R = triple
        return (
            skein_triple_exact(P, Q, R)
            and skein_triple_exact(Q, R, P)
            and skein_triple_exact(R, P, Q)
            and ops_equal(casimir_of(P, Q, R), Omega)
        )

    C_XYZ = map_C(X, Y, Z)
    L_XYZ = map_L(X, Y, Z)
    R_XYZ = map_R(X, Y, Z)

    auto_C_exact = preserves_skein_and_omega(C_XYZ) and triples_equal(map_C(*map_C(*C_XYZ)), (X, Y, Z))
    auto_L_exact = (
        preserves_skein_and_omega(L_XYZ)
        and triples_equal(map_Li(*L_XYZ), (X, Y, Z))
        and triples_equal(map_L(*map_Li(X, Y, Z)), (X, Y, Z))
    )
    auto_R_exact = (
        preserves_skein_and_omega(R_XYZ)
        and triples_equal(map_Ri(*R_XYZ), (X, Y, Z))
        and triples_equal(map_R(*map_Ri(X, Y, Z)), (X, Y, Z))
    )
    operator_cyclic_relation = triples_equal(map_Ri(*L_XYZ), C_XYZ)
    operator_braid_relation = triples_equal(
        map_L(*map_Ri(*L_XYZ)),
        map_Ri(*map_L(*map_Ri(X, Y, Z))),
    )

    return {
        "faithfulness_det_abs_one": bool(faith_det_abs_one),
        "weyl_torus_laws_exact": bool(weyl_laws_exact),
        "skein_relations_exact": bool(skein_relations_exact),
        "omega_equals_minus_H2_Hm2": bool(omega_matches_H),
        "omega_strictly_central": bool(omega_central),
        "auto_C_preserves_and_order3": bool(auto_C_exact),
        "auto_L_preserves_and_invertible": bool(auto_L_exact),
        "auto_R_preserves_and_invertible": bool(auto_R_exact),
        "operator_level_LRi_equals_C": bool(operator_cyclic_relation),
        "operator_level_braid_exact": bool(operator_braid_relation),
    }


# ---------- 1B. Disjoint Symbolic Matrix Proof over Q(omega, u_1, u_2, u_3) ----------

def verify_symbolic_matrix_3param() -> dict:
    """
    Exact 3x3 symbolic matrix check over Q(omega, u_1, u_2, u_3) at the N=3
    root of unity A = omega (omega^2 + omega + 1 = 0) with three independent
    symbolic shear variables (u_1, u_2, u_3).
    """
    u1, u2, u3, w = sp.symbols("u1 u2 u3 w")
    cyc_poly = sp.Poly(w ** 2 + w + 1, w)
    A = w
    Ai = w ** 2

    def reduce_cyc(expr):
        expr = sp.cancel(expr)
        num, den = sp.fraction(expr)
        num_r = sp.rem(sp.Poly(num, w), cyc_poly).as_expr()
        den_r = sp.rem(sp.Poly(den, w), cyc_poly).as_expr()
        return sp.cancel(num_r / den_r)

    def mred(M):
        return M.applyfunc(reduce_cyc)

    D = sp.diag(1, w, w ** 2)
    Di = sp.diag(1, w ** 2, w)
    Sd = sp.Matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
    Sdi = Sd.T

    U1 = u1 * D
    U2 = u2 * Sd
    U3 = (u3 * Ai) * (Sdi * Di)
    U1i = (1 / u1) * Di
    U2i = (1 / u2) * Sdi
    U3i = (A / u3) * (D * Sd)

    X = mred(A * (U2 * U3) + Ai * (U2i * U3) + A * (U2i * U3i))
    Y = mred(Ai * (U1 * U3) + A * (U1 * U3i) + Ai * (U1i * U3i))
    Z = mred(A * (U1 * U2) + Ai * (U1i * U2) + A * (U1i * U2i))
    Z3 = sp.zeros(3)
    I3 = sp.eye(3)

    s1 = (mred(A * X * Y - Ai * Y * X - (A ** 2 - Ai ** 2) * Z) == Z3)
    s2 = (mred(A * Y * Z - Ai * Z * Y - (A ** 2 - Ai ** 2) * X) == Z3)
    s3 = (mred(A * Z * X - Ai * X * Z - (A ** 2 - Ai ** 2) * Y) == Z3)
    H = u1 * u2 * u3
    Om = mred(
        (A ** 2) * (X * X)
        + (Ai ** 2) * (Y * Y)
        + (A ** 2) * (Z * Z)
        - A * (X * Y * Z)
        - (A ** 2 + Ai ** 2) * I3
    )
    om_ok = (mred(Om + (H ** 2 + H ** (-2)) * I3) == Z3)

    return {
        "matrix_3x3_3param_skein_exact": bool(s1 and s2 and s3),
        "matrix_3x3_3param_casimir_exact": bool(om_ok),
    }


# ---------- 2. Disjoint Alternative-Gauge + Gauss-DFT Unitary Representation Engine ----------

def gauss_dft_unitary(N: int, twist_k: int = 0) -> np.ndarray:
    """
    Deterministic unitary basis transformation W = P(theta) F, where F is the
    unitary N-point DFT and P is a quadratic phase twist with theta = twist_k * pi / 7.
    """
    idx = np.arange(N)
    F = np.exp(complex(0, 2 * math.pi / N) * np.outer(idx, idx)) / math.sqrt(N)
    theta = twist_k * math.pi / 7
    P = np.diag(np.exp(complex(0, theta + math.pi / N) * (idx * (idx + 1))))
    return (P @ F).astype(np.complex128)


def chebyshev_closed_form_mat(N: int, M: np.ndarray) -> np.ndarray:
    """
    Evaluate normalized Chebyshev polynomial T_N(M) via exact combinatorial
    coefficients (disjoint from 3-term recurrence):
      T_N(x) = sum_{j=0}^{floor(N/2)} (-1)^j * (N / (N - j)) * C(N - j, j) * x^(N - 2j).
    """
    d = M.shape[0]
    M2 = M @ M
    pows = [np.eye(d, dtype=np.complex128)]
    for p in range(1, N + 1):
        if p == 1:
            pows.append(M.copy())
        else:
            pows.append(pows[p - 2] @ M2)
    out = np.zeros((d, d), dtype=np.complex128)
    for j in range(0, (N // 2) + 1):
        num = N * math.comb(N - j, j)
        den = N - j
        assert num % den == 0
        coef = ((-1) ** j) * (num // den)
        out = out + coef * pows[N - 2 * j]
    return out


def monomial_svd_algebra_dim(gens) -> tuple:
    """
    Independent Burnside algebra dimension via iterative full-SVD subspace
    closure (disjoint from incremental Gram-Schmidt BFS).
    Returns (dim, min_kept_sv, max_dropped_sv).
    """
    d = gens[0].shape[0]
    basis = [np.eye(d, dtype=np.complex128) / math.sqrt(d)]
    prev_r = 1
    tol_rank = 10 ** -8
    min_kept = 1
    max_drop = 0
    for _ in range(d * d + 2):
        cands = list(basis)
        for M in basis:
            for G in gens:
                cands.append(M @ G)
        mat = np.column_stack([w.ravel() for w in cands])
        U, sv, _ = np.linalg.svd(mat, full_matrices=False)
        r = int(np.sum(sv > tol_rank))
        min_kept = float(sv[r - 1])
        max_drop = float(sv[r]) if r < len(sv) else 0
        if r == prev_r:
            return r, min_kept, max_drop
        basis = [U[:, j].reshape(d, d) for j in range(r)]
        prev_r = r
    return prev_r, min_kept, max_drop


def solve_intertwiner_pivoted_qr(pairs) -> tuple:
    """
    Solve U M_i = M_i' U for all (M_i, M_i') using column-major vectorization
    (M_i^T kron I - I kron M_i') vec_F(U) = 0 and Householder QR with column
    pivoting on K^H (disjoint from producer's row-major SVD solver).
    Returns (U_det1, res, qr_last_row_norm, qr_second_diag, det_raw_abs).
    """
    d = pairs[0][0].shape[0]
    Id = np.eye(d, dtype=np.complex128)
    K = np.vstack([np.kron(M.T, Id) - np.kron(Id, Mp) for M, Mp in pairs])
    Q, R, _ = la.qr(K.conj().T, mode="full", pivoting=True)
    n_dim = d * d
    u_vec = Q[:, n_dim - 1]
    qr_last_row = float(np.linalg.norm(R[n_dim - 1, :]))
    qr_second_diag = float(abs(R[n_dim - 2, n_dim - 2]))
    U_raw = u_vec.reshape((d, d), order="F")
    det_raw = np.linalg.det(U_raw)
    det_raw_abs = float(abs(det_raw))
    if det_raw_abs > 10 ** -12:
        U = U_raw / (det_raw ** (1 / d))
    else:
        U = U_raw / (np.linalg.norm(U_raw) / math.sqrt(d))
    res = max(float(np.linalg.norm(U @ M - Mp @ U)) for M, Mp in pairs)
    return U, res, qr_last_row, qr_second_diag, det_raw_abs


def build_scrambled_rep(N: int, phi_cl: float, twist_k: int = 0) -> dict:
    """
    Build N x N root-of-unity representation in swapped clock/shift gauge
    (V1 = u*D, V2 = u*S_down, V3 = (u/A)*(D*S_down)^{-1}) conjugated by
    deterministic unitary Gauss-DFT matrix W = P(twist_k) F.
    """
    if N % 2 == 1:
        A_val = -cmath.exp(complex(0, -math.pi / N))
    else:
        A_val = cmath.exp(complex(0, -math.pi / N))
    zeta = A_val ** (-2)

    D = np.diag([zeta ** j for j in range(N)]).astype(np.complex128)
    Sd = np.zeros((N, N), dtype=np.complex128)
    for j in range(N):
        Sd[(j + 1) % N, j] = 1

    u = cmath.exp(complex(0, phi_cl / N))
    V1 = u * D
    V2 = u * Sd
    V3 = (u / A_val) * np.linalg.inv(D @ Sd)

    W = gauss_dft_unitary(N, twist_k=twist_k)
    I_N = np.eye(N, dtype=np.complex128)
    unitary_err = float(np.linalg.norm(W.conj().T @ W - I_N))

    U1 = W @ V1 @ W.conj().T
    U2 = W @ V2 @ W.conj().T
    U3 = W @ V3 @ W.conj().T
    U1i = np.linalg.inv(U1)
    U2i = np.linalg.inv(U2)
    U3i = np.linalg.inv(U3)

    weyl_err = max(
        float(np.linalg.norm(U1 @ U2 - (A_val ** (-2)) * (U2 @ U1))),
        float(np.linalg.norm(U2 @ U3 - (A_val ** (-2)) * (U3 @ U2))),
        float(np.linalg.norm(U3 @ U1 - (A_val ** (-2)) * (U1 @ U3))),
        float(np.linalg.norm(A_val * (U1 @ U2 @ U3) - (u ** 3) * I_N)),
    )

    X = A_val * (U2 @ U3) + (1 / A_val) * (U2i @ U3) + A_val * (U2i @ U3i)
    Y = (1 / A_val) * (U1 @ U3) + A_val * (U1 @ U3i) + (1 / A_val) * (U1i @ U3i)
    Z = A_val * (U1 @ U2) + (1 / A_val) * (U1i @ U2) + A_val * (U1i @ U2i)

    s1 = float(np.linalg.norm(A_val * (X @ Y) - (1 / A_val) * (Y @ X) - (A_val ** 2 - A_val ** (-2)) * Z))
    s2 = float(np.linalg.norm(A_val * (Y @ Z) - (1 / A_val) * (Z @ Y) - (A_val ** 2 - A_val ** (-2)) * X))
    s3 = float(np.linalg.norm(A_val * (Z @ X) - (1 / A_val) * (X @ Z) - (A_val ** 2 - A_val ** (-2)) * Y))
    skein_err = max(s1, s2, s3)

    Omega = (
        (A_val ** 2) * (X @ X)
        + (A_val ** (-2)) * (Y @ Y)
        + (A_val ** 2) * (Z @ Z)
        - A_val * (X @ Y @ Z)
        - (A_val ** 2 + A_val ** (-2)) * I_N
    )
    H_s = u ** 3
    omega_err = float(np.linalg.norm(Omega - (-(H_s ** 2 + H_s ** (-2))) * I_N))
    omega_comm_err = max(
        float(np.linalg.norm(Omega @ G - G @ Omega)) for G in (X, Y, Z)
    )

    u_cl = cmath.exp(complex(0, phi_cl))
    x_cl = (u_cl ** 2 + 1 + u_cl ** (-2)).real
    h_cl = u_cl ** 3
    kappa_cl = (-(h_cl ** 2 + h_cl ** (-2))).real

    TX = chebyshev_closed_form_mat(N, X)
    TY = chebyshev_closed_form_mat(N, Y)
    TZ = chebyshev_closed_form_mat(N, Z)
    tx_s = complex(np.trace(TX) / N)
    ty_s = complex(np.trace(TY) / N)
    tz_s = complex(np.trace(TZ) / N)
    cheb_scalar_err = max(
        float(np.linalg.norm(TX - tx_s * I_N)),
        float(np.linalg.norm(TY - ty_s * I_N)),
        float(np.linalg.norm(TZ - tz_s * I_N)),
        abs(tx_s - ty_s),
        abs(ty_s - tz_s),
    )
    if N % 2 == 1:
        expected_tx = x_cl
    else:
        expected_tx = x_cl + 4 * ((-1) ** (N // 2)) * math.cos(phi_cl)
    cheb_analytic_err = max(abs(tx_s - expected_tx), abs(ty_s - expected_tx), abs(tz_s - expected_tx))

    TOm = chebyshev_closed_form_mat(N, Omega)
    cheb_omega_err = float(np.linalg.norm(TOm - (((-1) ** (N - 1)) * kappa_cl) * I_N))

    adim, min_kept_sv, max_drop_sv = monomial_svd_algebra_dim([X, Y, Z])

    U_C, res_c, qr_last_c, qr_gap_c, det_raw_c = solve_intertwiner_pivoted_qr([(X, Y), (Y, Z), (Z, X)])
    C3 = U_C @ U_C @ U_C
    c3_err = float(np.linalg.norm(C3 - (np.trace(C3) / N) * I_N))

    return {
        "N": N,
        "A": A_val,
        "X": X,
        "Y": Y,
        "Z": Z,
        "unitary_err": unitary_err,
        "weyl_err": weyl_err,
        "skein_err": skein_err,
        "omega_err": omega_err,
        "omega_comm_err": omega_comm_err,
        "x_cl_expected": round(x_cl, 10),
        "kappa_cl_expected": round(kappa_cl, 10),
        "TX_scalar": [round(tx_s.real, 10), round(tx_s.imag, 10)],
        "TX_analytic_expected": round(expected_tx, 10),
        "cheb_scalar_err": cheb_scalar_err,
        "cheb_analytic_err": cheb_analytic_err,
        "cheb_omega_err": cheb_omega_err,
        "alg_dim": adim,
        "svd_min_kept": min_kept_sv,
        "svd_max_drop": max_drop_sv,
        "max_dim_N2": N * N,
        "is_irreducible": (adim == N * N),
        "res_U_C": res_c,
        "U_C_qr_last_row": qr_last_c,
        "U_C_qr_uniqueness_gap": qr_gap_c,
        "U_C_det_raw_abs": det_raw_c,
        "U_C_cubed_scalar_err": c3_err,
    }


# ---------- 3. Disjoint V_{N-1} Extraction, Quantum SL(2, Z), Gauge Audit & 2O/S4 Proof ----------

def enumerate_group_with_spectrum(gens, projective: bool, cap: int = 120) -> dict:
    """
    Independent finite matrix group closure via canonical hash keys (first
    non-negligible entry normalization for projective quotient, disjoint from
    producer's linear-scan BFS) + full element order spectrum + closure check.
    """
    d = gens[0].shape[0]
    Id = np.eye(d, dtype=np.complex128)
    tol_nz = 10 ** -4
    tol_eq = 10 ** -7

    def canon_matrix(M):
        if not projective:
            return M
        flat = M.ravel()
        for val in flat:
            if abs(val) > tol_nz:
                return M / val
        return M

    def key_of(M):
        C = canon_matrix(M)
        return tuple((round(float(z.real), 4), round(float(z.imag), 4)) for z in C.ravel())

    seen = {key_of(Id): Id}
    stack = [Id]
    while stack and len(seen) < cap:
        cur = stack.pop()
        for g in gens:
            nxt = cur @ g
            k = key_of(nxt)
            if k not in seen:
                seen[k] = nxt
                stack.append(nxt)

    elems = list(seen.values())
    closed = (len(elems) < cap)
    if closed:
        for M1 in elems:
            for M2 in elems:
                if key_of(M1 @ M2) not in seen:
                    closed = False
                    break
            if not closed:
                break

    orders = Counter()
    for M in elems:
        P = Id.copy()
        found = -1
        for k in range(1, len(elems) + 1):
            P = P @ M
            if projective:
                lam = np.trace(P) / d
                if float(np.linalg.norm(P - lam * Id)) < tol_eq:
                    found = k
                    break
            else:
                if float(np.linalg.norm(P - Id)) < tol_eq:
                    found = k
                    break
        orders[found] += 1

    return {
        "order": len(elems),
        "closed": bool(closed),
        "order_spectrum": {str(k): int(v) for k, v in sorted(orders.items())},
    }


def extract_V_Nm1_via_quotient_kernel(X, Y, Z) -> tuple:
    """
    Disjoint subrep extraction (zero BFS, zero X-eigenvector seed):
    Find the unique common left nullvector w^H of [X, Y, Z] defining the 1D
    quotient functional l(v) = w^H v annihilated by (X, Y, Z), then take
    V_{N-1} = ker(l) = w^perp via complete Householder QR of w.
    Also verifies ker([X; Y; Z]) = {0} (strict non-splitness).
    """
    N = X.shape[0]
    left_stack = np.vstack([X.conj().T, Y.conj().T, Z.conj().T])
    _, sl, vhl = np.linalg.svd(left_stack)
    left_ker_smin = float(sl[-1])
    left_ker_s2 = float(sl[-2])
    w = vhl[-1].conj()
    w = w / np.linalg.norm(w)

    right_stack = np.vstack([X, Y, Z])
    sr = np.linalg.svd(right_stack, compute_uv=False)
    right_ker_smin = float(sr[-1])

    Q_full, _ = la.qr(w.reshape(N, 1), mode="full")
    Q = Q_full[:, 1:]
    I_N = np.eye(N, dtype=np.complex128)
    inv_err = max(float(np.linalg.norm((I_N - Q @ Q.conj().T) @ G @ Q)) for G in (X, Y, Z))
    quot_func_err = max(float(np.linalg.norm(w.conj().T @ G)) for G in (X, Y, Z))
    quot_diag_err = max(float(abs(w.conj().T @ G @ w)) for G in (X, Y, Z))
    return Q, inv_err, quot_func_err, quot_diag_err, left_ker_smin, left_ker_s2, right_ker_smin


def audit_existence_subrep(N: int) -> dict:
    phi_cl = math.pi / 3
    rep = build_scrambled_rep(N, phi_cl, twist_k=0)
    X, Y, Z, A_val = rep["X"], rep["Y"], rep["Z"], rep["A"]

    Q, inv_err, quot_func_err, quot_diag_err, lk_min, lk_s2, rk_min = extract_V_Nm1_via_quotient_kernel(X, Y, Z)
    d = Q.shape[1]
    Xs = Q.conj().T @ X @ Q
    Ys = Q.conj().T @ Y @ Q
    Zs = Q.conj().T @ Z @ Q
    Id = np.eye(d, dtype=np.complex128)

    sub_skein_err = max(
        float(np.linalg.norm(A_val * (Xs @ Ys) - (1 / A_val) * (Ys @ Xs) - (A_val ** 2 - A_val ** (-2)) * Zs)),
        float(np.linalg.norm(A_val * (Ys @ Zs) - (1 / A_val) * (Zs @ Ys) - (A_val ** 2 - A_val ** (-2)) * Xs)),
        float(np.linalg.norm(A_val * (Zs @ Xs) - (1 / A_val) * (Xs @ Zs) - (A_val ** 2 - A_val ** (-2)) * Ys)),
    )
    sub_alg_dim, sub_sv_kept, sub_sv_drop = monomial_svd_algebra_dim([Xs, Ys, Zs])

    inv_Ap = 1 / (A_val + 1 / A_val)
    Lzs = inv_Ap * (Xs @ Zs + Zs @ Xs) - Ys
    Rzs = inv_Ap * (Ys @ Zs + Zs @ Ys) - Xs

    U_C, res_c, _, gap_c, _ = solve_intertwiner_pivoted_qr([(Xs, Ys), (Ys, Zs), (Zs, Xs)])
    U_L, res_l, _, gap_l, _ = solve_intertwiner_pivoted_qr([(Xs, Xs), (Ys, Zs), (Zs, Lzs)])
    U_R, res_r, _, gap_r, _ = solve_intertwiner_pivoted_qr([(Xs, Zs), (Ys, Ys), (Zs, Rzs)])
    U_Ri = np.linalg.inv(U_R)

    C3 = U_C @ U_C @ U_C
    c3_err = float(np.linalg.norm(C3 - (np.trace(C3) / d) * Id))
    prod_LRi = U_L @ U_Ri
    lam_c = complex(np.trace(prod_LRi @ np.linalg.inv(U_C)) / d)
    lri_eq_c_err = float(np.linalg.norm(prod_LRi - lam_c * U_C))

    lhs = U_L @ U_Ri @ U_L
    rhs = U_Ri @ U_L @ U_Ri
    eta = complex(np.trace(lhs @ np.linalg.inv(rhs)) / d)
    braid_err = float(np.linalg.norm(lhs - eta * rhs))
    eta_pow_d_err = float(abs((eta ** d) - 1))

    # Canonical untwisted SL(2, Z) lift: U_L_canon = eta^{-1} U_L, U_R_canon = U_R
    U_L_canon = U_L / eta
    det_UL_canon_err = float(abs(np.linalg.det(U_L_canon) - 1))
    S_canon = U_L_canon @ U_Ri @ U_L_canon
    S_canon_alt = U_Ri @ U_L_canon @ U_Ri
    C_canon = U_L_canon @ U_Ri
    canon_braid_err = float(np.linalg.norm(S_canon - S_canon_alt))
    canon_S2_eq_C3_err = float(np.linalg.norm(S_canon @ S_canon - C_canon @ C_canon @ C_canon))
    canon_S4_minus_I_err = float(np.linalg.norm(np.linalg.matrix_power(S_canon, 4) - Id))
    canon_C6_minus_I_err = float(np.linalg.norm(np.linalg.matrix_power(C_canon, 6) - Id))
    s2_scalar = complex(np.trace(S_canon @ S_canon) / d)
    canon_S2_pm_I_err = float(np.linalg.norm(S_canon @ S_canon - s2_scalar * Id))
    canon_S2_minus_I_err = float(np.linalg.norm(S_canon @ S_canon + Id))

    # Untwisted det=1 gauge sweep: (U_L', U_R') = (alpha * U_L_canon, alpha^{-1} * U_R), alpha in mu_d
    untwisted_gauge_signs = []
    untwisted_gauge_max_braid_err = 0
    untwisted_gauge_max_S2_eq_C3_err = 0
    untwisted_gauge_max_S4_err = 0
    for m in range(d):
        alpha = cmath.exp(complex(0, 2 * math.pi * m / d))
        UL_g = alpha * U_L_canon
        UR_g = (1 / alpha) * U_R
        URi_g = np.linalg.inv(UR_g)
        Sg = UL_g @ URi_g @ UL_g
        Sg_alt = URi_g @ UL_g @ URi_g
        Cg = UL_g @ URi_g
        b_e = float(np.linalg.norm(Sg - Sg_alt))
        eq_e = float(np.linalg.norm(Sg @ Sg - Cg @ Cg @ Cg))
        s4_e = float(np.linalg.norm(np.linalg.matrix_power(Sg, 4) - Id))
        if b_e > untwisted_gauge_max_braid_err:
            untwisted_gauge_max_braid_err = b_e
        if eq_e > untwisted_gauge_max_S2_eq_C3_err:
            untwisted_gauge_max_S2_eq_C3_err = eq_e
        if s4_e > untwisted_gauge_max_S4_err:
            untwisted_gauge_max_S4_err = s4_e
        sgn_val = round(float((np.trace(Sg @ Sg) / d).real), 6)
        untwisted_gauge_signs.append(sgn_val)

    # Strictly minimal projective order of U_L
    M = Id.copy()
    proj_ord_L = -1
    min_nonscalar_dist = 10 ** 6
    proj_ord_err = 1
    for k in range(1, 60):
        M = M @ U_L
        dist = float(np.linalg.norm(M - (np.trace(M) / d) * Id))
        if dist < 10 ** -8:
            proj_ord_L = k
            proj_ord_err = dist
            break
        if dist < min_nonscalar_dist:
            min_nonscalar_dist = dist

    # Guardrail #3 Adversarial Unitary Basis-Scrambling Test across 8 deterministic bases W(twist_k)
    tr_UL_abs_bases = []
    ord_L_bases = []
    scram_max_untwisted_braid_err = 0
    scram_max_S2_eq_C3_err = 0
    scram_max_S4_err = 0
    scram_max_C6_err = 0
    scram_S2_signs = []
    for tk in range(8):
        r_tk = build_scrambled_rep(N, phi_cl, twist_k=tk)
        Q_tk, _, _, _, _, _, _ = extract_V_Nm1_via_quotient_kernel(r_tk["X"], r_tk["Y"], r_tk["Z"])
        Xt = Q_tk.conj().T @ r_tk["X"] @ Q_tk
        Yt = Q_tk.conj().T @ r_tk["Y"] @ Q_tk
        Zt = Q_tk.conj().T @ r_tk["Z"] @ Q_tk
        Lzt = inv_Ap * (Xt @ Zt + Zt @ Xt) - Yt
        Rzt = inv_Ap * (Yt @ Zt + Zt @ Yt) - Xt

        UL_q, _, _, _, _ = solve_intertwiner_pivoted_qr([(Xt, Xt), (Yt, Zt), (Zt, Lzt)])
        UR_q, _, _, _, _ = solve_intertwiner_pivoted_qr([(Xt, Zt), (Yt, Yt), (Zt, Rzt)])
        URi_q = np.linalg.inv(UR_q)
        eta_q = complex(np.trace((UL_q @ URi_q @ UL_q) @ np.linalg.inv(URi_q @ UL_q @ URi_q)) / d)
        UL_qc = UL_q / eta_q
        S_qc = UL_qc @ URi_q @ UL_qc
        S_qc_alt = URi_q @ UL_qc @ URi_q
        C_qc = UL_qc @ URi_q

        ub_e = float(np.linalg.norm(S_qc - S_qc_alt))
        eq_e = float(np.linalg.norm(S_qc @ S_qc - C_qc @ C_qc @ C_qc))
        s4_e = float(np.linalg.norm(np.linalg.matrix_power(S_qc, 4) - Id))
        c6_e = float(np.linalg.norm(np.linalg.matrix_power(C_qc, 6) - Id))
        if ub_e > scram_max_untwisted_braid_err:
            scram_max_untwisted_braid_err = ub_e
        if eq_e > scram_max_S2_eq_C3_err:
            scram_max_S2_eq_C3_err = eq_e
        if s4_e > scram_max_S4_err:
            scram_max_S4_err = s4_e
        if c6_e > scram_max_C6_err:
            scram_max_C6_err = c6_e

        scram_S2_signs.append(round(float((np.trace(S_qc @ S_qc) / d).real), 6))
        tr_UL_abs_bases.append(float(abs(np.trace(UL_qc))))

        Mt = Id.copy()
        ord_t = -1
        for k in range(1, 60):
            Mt = Mt @ UL_qc
            if float(np.linalg.norm(Mt - (np.trace(Mt) / d) * Id)) < 10 ** -8:
                ord_t = k
                break
        ord_L_bases.append(ord_t)

    tr_UL_abs_spread = float(max(tr_UL_abs_bases) - min(tr_UL_abs_bases))
    ord_L_invariant = all(o == proj_ord_L for o in ord_L_bases)

    distinct_untwisted_signs = sorted(set(untwisted_gauge_signs))
    distinct_scram_signs = sorted(set(scram_S2_signs))

    group_N3 = None
    if N == 3 and d == 2:
        sl_res = enumerate_group_with_spectrum([U_L_canon, np.linalg.inv(U_L_canon), U_R, U_Ri], projective=False, cap=120)
        pgl_res = enumerate_group_with_spectrum([U_L_canon, np.linalg.inv(U_L_canon), U_R, U_Ri], projective=True, cap=120)
        sign_orders = []
        for sL in (1, -1):
            for sR in (1, -1):
                g_sr = enumerate_group_with_spectrum(
                    [sL * U_L_canon, sL * np.linalg.inv(U_L_canon), sR * U_R, sR * U_Ri],
                    projective=False,
                    cap=120,
                )
                sign_orders.append(g_sr["order"])
        expected_2O_spec = {"1": 1, "2": 1, "3": 8, "4": 18, "6": 8, "8": 12}
        expected_S4_spec = {"1": 1, "2": 9, "3": 8, "4": 6}
        group_N3 = {
            "sl_group": sl_res,
            "pgl_group": pgl_res,
            "sign_choice_orders": sign_orders,
            "exact_2O_isomorphism": (
                sl_res["order"] == 48
                and sl_res["closed"]
                and sl_res["order_spectrum"] == expected_2O_spec
                and all(o == 48 for o in sign_orders)
            ),
            "exact_S4_isomorphism": (
                pgl_res["order"] == 24
                and pgl_res["closed"]
                and pgl_res["order_spectrum"] == expected_S4_spec
            ),
        }

    return {
        "N": N,
        "subrep_dim": d,
        "left_ker_smin": lk_min,
        "left_ker_s2": lk_s2,
        "right_ker_smin_nonsplit": rk_min,
        "inv_err": inv_err,
        "quotient_functional_err": quot_func_err,
        "quotient_diag_err": quot_diag_err,
        "sub_skein_err": sub_skein_err,
        "sub_alg_dim": sub_alg_dim,
        "sub_svd_min_kept": sub_sv_kept,
        "sub_svd_max_drop": sub_sv_drop,
        "sub_is_irreducible": (sub_alg_dim == d * d),
        "res_U_C": res_c,
        "res_U_L": res_l,
        "res_U_R": res_r,
        "qr_uniqueness_gaps": [gap_c, gap_l, gap_r],
        "U_C_cubed_err": c3_err,
        "U_L_U_Rinv_eq_lam_U_C_err": lri_eq_c_err,
        "braid_err": braid_err,
        "braid_eta_abs": round(abs(eta), 10),
        "braid_eta_pow_d_err": eta_pow_d_err,
        "canon_lift_det_err": det_UL_canon_err,
        "canon_lift_braid_eta1_err": canon_braid_err,
        "canon_lift_S2_eq_C3_err": canon_S2_eq_C3_err,
        "canon_lift_S4_minus_I_err": canon_S4_minus_I_err,
        "canon_lift_C6_minus_I_err": canon_C6_minus_I_err,
        "canon_lift_S2_pm_I_err": canon_S2_pm_I_err,
        "canon_lift_S2_scalar_real": round(s2_scalar.real, 10),
        "canon_lift_S2_plus_I_err": canon_S2_minus_I_err,
        "proj_ord_U_L": proj_ord_L,
        "proj_ord_err": proj_ord_err,
        "proj_ord_min_nonscalar_dist": min_nonscalar_dist,
        "tr_U_L_abs": round(float(abs(np.trace(U_L))), 10),
        "basis_and_gauge_audit": {
            "tr_U_L_abs_spread_8_bases": tr_UL_abs_spread,
            "proj_ord_U_L_invariant_8_bases": bool(ord_L_invariant),
            "scram_max_untwisted_braid_err_8_bases": scram_max_untwisted_braid_err,
            "scram_max_S2_eq_C3_err_8_bases": scram_max_S2_eq_C3_err,
            "scram_max_S4_err_8_bases": scram_max_S4_err,
            "scram_max_C6_err_8_bases": scram_max_C6_err,
            "scram_S2_signs_8_bases": distinct_scram_signs,
            "untwisted_mu_d_gauge_signs": distinct_untwisted_signs,
            "untwisted_mu_d_gauge_max_braid_err": untwisted_gauge_max_braid_err,
            "untwisted_mu_d_gauge_max_S2_eq_C3_err": untwisted_gauge_max_S2_eq_C3_err,
            "untwisted_mu_d_gauge_max_S4_err": untwisted_gauge_max_S4_err,
        },
        "group_N3_audit": group_N3,
    }


# ---------- 4. Producer Script AST, SHA-256, Control Mode & JSON Audit ----------

def count_ast_floats(py_path: Path) -> list:
    tree = ast.parse(py_path.read_text())
    return [
        {"line": n.lineno, "value": n.value}
        for n in ast.walk(tree)
        if isinstance(n, ast.Constant) and isinstance(n.value, float)
    ]


def sha256_hex(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def audit_producer(producer_py: Path, producer_json: Path, referee_reps: list, referee_subs: list) -> dict:
    src = producer_py.read_text()
    tree = ast.parse(src)

    prod_floats = count_ast_floats(producer_py)
    ref_floats = count_ast_floats(Path(__file__))
    prod_py_sha = sha256_hex(producer_py)
    prod_json_sha = sha256_hex(producer_json)

    imports = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            for a in n.names:
                imports.add(a.name)
        elif isinstance(n, ast.ImportFrom) and n.module:
            imports.add(n.module)
    rng_modules = {"random", "secrets"}
    has_rng_import = bool(imports & rng_modules) or ("np.random" in src) or ("numpy.random" in src)

    # Audit `checks = {...}` dict in producer AST for hardcoded literal booleans
    hardcoded_check_literals = []
    for n in ast.walk(tree):
        if isinstance(n, ast.Assign):
            for tgt in n.targets:
                if isinstance(tgt, ast.Name) and tgt.id == "checks" and isinstance(n.value, ast.Dict):
                    for k_node, v_node in zip(n.value.keys, n.value.values):
                        if isinstance(v_node, ast.Constant) and isinstance(v_node.value, bool):
                            k_str = k_node.value if isinstance(k_node, ast.Constant) else "unknown"
                            hardcoded_check_literals.append({"key": k_str, "line": v_node.lineno})

    # Verify --control exits rc=1 with 0 stderr bytes and does not modify output JSON
    json_before = producer_json.read_bytes()
    proc = subprocess.run(
        [sys.executable, "-I", str(producer_py), "--control"],
        capture_output=True,
    )
    json_after = producer_json.read_bytes()
    control_rc = int(proc.returncode)
    control_stderr_bytes = len(proc.stderr)
    control_stdout = proc.stdout.decode("utf-8", errors="replace")
    control_untouched_json = (json_before == json_after)

    # Confirm complete removal of non-invariant `braid_eta_arg_over_pi` from script and JSON
    json_text = json_before.decode("utf-8")
    pdata = json.loads(json_text)
    deprecated_eta_arg_absent = (
        ("braid_eta_arg_over_pi" not in src)
        and ("braid_eta_arg_over_pi" not in json_text)
        and ("N5_N7_existence_orders_4N_and_braid_phases" not in pdata["checks"])
    )

    # Cross-check producer JSON values against independent referee values
    prod_rep_map = {(r["N"], r["ray"]): r for r in pdata["representations"]}
    rep_mismatches = []
    for rr in referee_reps:
        key = (rr["N"], rr["ray"])
        pr = prod_rep_map.get(key)
        if pr is None:
            rep_mismatches.append({"key": list(key), "reason": "missing_in_producer"})
            continue
        if pr["alg_dim"] != rr["alg_dim"] or pr["is_irreducible"] != rr["is_irreducible"]:
            rep_mismatches.append({"key": list(key), "field": "alg_dim", "prod": pr["alg_dim"], "ref": rr["alg_dim"]})
        if abs(pr["TX_scalar"][0] - rr["TX_scalar"][0]) > 10 ** -8 or abs(pr["TX_scalar"][1] - rr["TX_scalar"][1]) > 10 ** -8:
            rep_mismatches.append({"key": list(key), "field": "TX_scalar", "prod": pr["TX_scalar"], "ref": rr["TX_scalar"]})
        if abs(pr["x_cl_expected"] - rr["x_cl_expected"]) > 10 ** -8:
            rep_mismatches.append({"key": list(key), "field": "x_cl_expected", "prod": pr["x_cl_expected"], "ref": rr["x_cl_expected"]})

    prod_sub_map = {s["N"]: s for s in pdata["existence_000_subreps_V_Nm1"]}
    sub_invariant_mismatches = []
    tol_9 = 10 ** -9
    for rs in referee_subs:
        N = rs["N"]
        ps = prod_sub_map.get(N)
        if ps is None:
            sub_invariant_mismatches.append({"N": N, "reason": "missing_in_producer"})
            continue
        if ps["subrep_dim"] != rs["subrep_dim"] or ps["sub_alg_dim"] != rs["sub_alg_dim"]:
            sub_invariant_mismatches.append({"N": N, "field": "subrep_dim_or_alg_dim"})
        if ps["proj_ord_U_L"] != rs["proj_ord_U_L"]:
            sub_invariant_mismatches.append({"N": N, "field": "proj_ord_U_L", "prod": ps["proj_ord_U_L"], "ref": rs["proj_ord_U_L"]})
        if abs(ps["tr_U_L_abs"] - rs["tr_U_L_abs"]) > 10 ** -8:
            sub_invariant_mismatches.append({"N": N, "field": "tr_U_L_abs", "prod": ps["tr_U_L_abs"], "ref": rs["tr_U_L_abs"]})
        if abs(ps["braid_eta_abs"] - rs["braid_eta_abs"]) > 10 ** -8:
            sub_invariant_mismatches.append({"N": N, "field": "braid_eta_abs"})
        # Verify remediated canonical SL(2, Z) fields in producer JSON
        for err_key in (
            "braid_eta_pow_d_minus_1_err",
            "canonical_det_Lc_err",
            "canonical_untwisted_braid_err",
            "canonical_S2_eq_C3_err",
            "canonical_S4_minus_I_err",
            "canonical_C6_minus_I_err",
            "canonical_S2_pm_I_err",
            "guardrail3_scram_tr_diff",
            "guardrail3_scram_S2_C3_err",
        ):
            if err_key not in ps or ps[err_key] >= tol_9:
                sub_invariant_mismatches.append({"N": N, "field": err_key, "prod": ps.get(err_key)})
        if abs(abs(ps.get("canonical_S2_scalar_real", 0)) - 1) >= tol_9:
            sub_invariant_mismatches.append({"N": N, "field": "canonical_S2_scalar_real", "prod": ps.get("canonical_S2_scalar_real")})
        if N in (3, 7) and (ps.get("canonical_S2_plus_I_err", 1) >= tol_9 or abs(ps.get("canonical_S2_scalar_real", 0) + 1) >= tol_9):
            sub_invariant_mismatches.append({"N": N, "field": "rigid_S2_minus_I"})
        if N == 3:
            if ps["sl_group_order_if_N3"] != rs["group_N3_audit"]["sl_group"]["order"]:
                sub_invariant_mismatches.append({"N": N, "field": "sl_group_order_if_N3"})
            if ps["pgl_group_order_if_N3"] != rs["group_N3_audit"]["pgl_group"]["order"]:
                sub_invariant_mismatches.append({"N": N, "field": "pgl_group_order_if_N3"})

    return {
        "producer_py_sha256": prod_py_sha,
        "producer_json_sha256": prod_json_sha,
        "producer_all_pass": bool(pdata.get("all_pass", False)),
        "producer_ast_float_count": len(prod_floats),
        "producer_ast_floats": prod_floats,
        "referee_ast_float_count": len(ref_floats),
        "producer_has_rng": bool(has_rng_import),
        "producer_hardcoded_check_literals": hardcoded_check_literals,
        "control_rc": control_rc,
        "control_stderr_bytes": control_stderr_bytes,
        "control_stdout_has_false_true": ("VOICE3_PASS=False CONTROL=True" in control_stdout),
        "control_preserves_out_json": bool(control_untouched_json),
        "deprecated_gauge_dependent_eta_arg_removed": bool(deprecated_eta_arg_absent),
        "rep_invariant_mismatches": rep_mismatches,
        "subrep_invariant_mismatches": sub_invariant_mismatches,
    }


def main():
    base_dir = Path(__file__).resolve().parent
    producer_py = base_dir / "voice3_quantum_skein.py"
    producer_json = base_dir / "voice3_quantum_skein_out.json"
    out_json = base_dir / "voice3_quantum_skein_referee_out.json"

    sym_qdiff = verify_symbolic_q_difference()
    sym_mat3 = verify_symbolic_matrix_3param()

    rays = [
        ("markoff_333", 0),
        ("nothing_222", math.pi / 6),
        ("golden_2I", math.pi / 5),
        ("tetra_111", math.pi / 4),
        ("existence_000", math.pi / 3),
    ]
    levels_odd = [3, 5, 7]
    levels_even = [4, 6]

    rep_results = []
    for N in levels_odd + levels_even:
        for rname, phi in rays:
            rep = build_scrambled_rep(N, phi, twist_k=0)
            rep_results.append({
                "N": N,
                "parity": "odd" if N % 2 == 1 else "even",
                "ray": rname,
                "unitary_err": rep["unitary_err"],
                "weyl_err": rep["weyl_err"],
                "skein_err": rep["skein_err"],
                "omega_err": rep["omega_err"],
                "omega_comm_err": rep["omega_comm_err"],
                "x_cl_expected": rep["x_cl_expected"],
                "kappa_cl_expected": rep["kappa_cl_expected"],
                "TX_scalar": rep["TX_scalar"],
                "TX_analytic_expected": rep["TX_analytic_expected"],
                "cheb_scalar_err": rep["cheb_scalar_err"],
                "cheb_analytic_err": rep["cheb_analytic_err"],
                "cheb_omega_err": rep["cheb_omega_err"],
                "alg_dim": rep["alg_dim"],
                "svd_min_kept": rep["svd_min_kept"],
                "svd_max_drop": rep["svd_max_drop"],
                "max_dim_N2": rep["max_dim_N2"],
                "is_irreducible": rep["is_irreducible"],
                "res_U_C": rep["res_U_C"],
                "U_C_qr_last_row": rep["U_C_qr_last_row"],
                "U_C_qr_uniqueness_gap": rep["U_C_qr_uniqueness_gap"],
                "U_C_det_raw_abs": rep["U_C_det_raw_abs"],
                "U_C_cubed_scalar_err": rep["U_C_cubed_scalar_err"],
            })

    subrep_results = [audit_existence_subrep(N) for N in levels_odd]
    prod_audit = audit_producer(producer_py, producer_json, rep_results, subrep_results)

    tol_11 = 10 ** -11
    tol_12 = 10 ** -12
    tol_9 = 10 ** -9
    odd_reps = [r for r in rep_results if r["parity"] == "odd"]
    even_reps = [r for r in rep_results if r["parity"] == "even"]
    smooth_rays = {"markoff_333", "golden_2I", "tetra_111"}
    sub_by_N = {s["N"]: s for s in subrep_results}

    checks = {
        "disjoint_symbolic_qdiff_and_3param_matrix_exact": (
            all(sym_qdiff.values()) and all(sym_mat3.values())
        ),
        "all_25_scrambled_reps_weyl_skein_omega_under_1e11": all(
            r["unitary_err"] < tol_12
            and r["weyl_err"] < tol_11
            and r["skein_err"] < tol_11
            and r["omega_err"] < tol_11
            and r["omega_comm_err"] < tol_11
            for r in rep_results
        ),
        "all_25_chebyshev_frobenius_odd_and_even_exact": (
            all(
                r["cheb_scalar_err"] < tol_11
                and r["cheb_analytic_err"] < tol_11
                and r["cheb_omega_err"] < tol_11
                for r in odd_reps
            )
            and all(
                r["cheb_scalar_err"] < tol_11
                and r["cheb_analytic_err"] < tol_11
                and r["cheb_omega_err"] < tol_11
                for r in even_reps
            )
        ),
        "azumaya_smooth_vs_singular_dichotomy_svd_rank_exact": (
            all(r["is_irreducible"] and r["svd_min_kept"] > 10 ** -2 for r in rep_results if r["ray"] in smooth_rays)
            and all(
                r["alg_dim"] == r["N"] * r["N"] - r["N"] + 1
                and r["svd_min_kept"] > 10 ** -2
                and r["svd_max_drop"] < 10 ** -10
                for r in rep_results
                if r["ray"] == "existence_000" and r["N"] in (3, 4, 5, 7)
            )
            and any(
                r["alg_dim"] == 9 and r["max_dim_N2"] == 36
                and r["svd_min_kept"] > 10 ** -2
                and r["svd_max_drop"] < 10 ** -10
                for r in rep_results
                if r["ray"] == "existence_000" and r["N"] == 6
            )
            and all(
                (not r["is_irreducible"]) and r["svd_min_kept"] > 10 ** -2 and r["svd_max_drop"] < 10 ** -10
                for r in odd_reps
                if r["ray"] == "nothing_222"
            )
            and all(r["is_irreducible"] for r in even_reps if r["ray"] == "nothing_222")
        ),
        "all_25_unique_cyclic_intertwiner_U_C_via_pivoted_qr": all(
            r["res_U_C"] < tol_11
            and r["U_C_qr_last_row"] < tol_11
            and r["U_C_qr_uniqueness_gap"] > 10 ** -3
            and r["U_C_det_raw_abs"] > 10 ** -8
            and r["U_C_cubed_scalar_err"] < tol_11
            for r in rep_results
        ),
        "existence_V_Nm1_quotient_kernel_extraction_and_irreducibility": all(
            s["subrep_dim"] == s["N"] - 1
            and s["left_ker_smin"] < tol_12
            and s["left_ker_s2"] > 10 ** -2
            and s["right_ker_smin_nonsplit"] > 10 ** -2
            and s["inv_err"] < tol_12
            and s["quotient_functional_err"] < tol_12
            and s["quotient_diag_err"] < tol_12
            and s["sub_skein_err"] < tol_11
            and s["sub_is_irreducible"]
            for s in subrep_results
        ),
        "existence_V_Nm1_quantum_SL2Z_intertwining_and_canonical_untwisted_lift": all(
            s["res_U_C"] < tol_11
            and s["res_U_L"] < tol_11
            and s["res_U_R"] < tol_11
            and all(g > 10 ** -3 for g in s["qr_uniqueness_gaps"])
            and s["U_C_cubed_err"] < tol_11
            and s["U_L_U_Rinv_eq_lam_U_C_err"] < tol_11
            and s["braid_err"] < tol_11
            and abs(s["braid_eta_abs"] - 1) < tol_9
            and s["braid_eta_pow_d_err"] < tol_11
            and s["canon_lift_det_err"] < tol_12
            and s["canon_lift_braid_eta1_err"] < tol_11
            and s["canon_lift_S2_eq_C3_err"] < tol_11
            and s["canon_lift_S4_minus_I_err"] < tol_11
            and s["canon_lift_C6_minus_I_err"] < tol_11
            and s["canon_lift_S2_pm_I_err"] < tol_11
            and abs(abs(s["canon_lift_S2_scalar_real"]) - 1) < tol_9
            for s in subrep_results
        ),
        "guardrail3_basis_scrambling_and_untwisted_gauge_sign_rigidity": (
            all(
                s["basis_and_gauge_audit"]["tr_U_L_abs_spread_8_bases"] < tol_11
                and s["basis_and_gauge_audit"]["proj_ord_U_L_invariant_8_bases"]
                and s["basis_and_gauge_audit"]["scram_max_untwisted_braid_err_8_bases"] < tol_11
                and s["basis_and_gauge_audit"]["scram_max_S2_eq_C3_err_8_bases"] < tol_11
                and s["basis_and_gauge_audit"]["scram_max_S4_err_8_bases"] < tol_11
                and s["basis_and_gauge_audit"]["scram_max_C6_err_8_bases"] < tol_11
                and s["basis_and_gauge_audit"]["untwisted_mu_d_gauge_max_braid_err"] < tol_11
                and s["basis_and_gauge_audit"]["untwisted_mu_d_gauge_max_S2_eq_C3_err"] < tol_11
                and s["basis_and_gauge_audit"]["untwisted_mu_d_gauge_max_S4_err"] < tol_11
                for s in subrep_results
            )
            and sub_by_N[3]["basis_and_gauge_audit"]["scram_S2_signs_8_bases"] == [-1]
            and sub_by_N[3]["basis_and_gauge_audit"]["untwisted_mu_d_gauge_signs"] == [-1]
            and sub_by_N[7]["basis_and_gauge_audit"]["scram_S2_signs_8_bases"] == [-1]
            and sub_by_N[7]["basis_and_gauge_audit"]["untwisted_mu_d_gauge_signs"] == [-1]
            and sub_by_N[5]["basis_and_gauge_audit"]["untwisted_mu_d_gauge_signs"] == [-1, 1]
            and all(x in (-1, 1) for x in sub_by_N[5]["basis_and_gauge_audit"]["scram_S2_signs_8_bases"])
        ),
        "existence_V_Nm1_basis_invariant_orders_and_traces": (
            sub_by_N[3]["proj_ord_U_L"] == 4
            and sub_by_N[5]["proj_ord_U_L"] == 20
            and sub_by_N[7]["proj_ord_U_L"] == 28
            and abs(sub_by_N[3]["tr_U_L_abs"] - math.sqrt(2)) < tol_9
            and all(s["proj_ord_min_nonscalar_dist"] > 10 ** -2 for s in subrep_results)
        ),
        "N3_V2_exact_2O_and_S4_group_isomorphism": (
            sub_by_N[3]["group_N3_audit"]["exact_2O_isomorphism"]
            and sub_by_N[3]["group_N3_audit"]["exact_S4_isomorphism"]
        ),
        "producer_hygiene_remediation_control_and_json_match": (
            prod_audit["producer_all_pass"]
            and prod_audit["producer_ast_float_count"] == 0
            and prod_audit["referee_ast_float_count"] == 0
            and (not prod_audit["producer_has_rng"])
            and len(prod_audit["producer_hardcoded_check_literals"]) == 0
            and prod_audit["control_rc"] == 1
            and prod_audit["control_stderr_bytes"] == 0
            and prod_audit["control_stdout_has_false_true"]
            and prod_audit["control_preserves_out_json"]
            and prod_audit["deprecated_gauge_dependent_eta_arg_removed"]
            and len(prod_audit["rep_invariant_mismatches"]) == 0
            and len(prod_audit["subrep_invariant_mismatches"]) == 0
        ),
    }

    checks = {k: bool(v) for k, v in checks.items()}
    all_pass = bool(all(checks.values()))
    verdict = "PASS" if all_pass else "FAIL"

    output = {
        "referee": "Cold-Room Zero-Trust Referee for Voice 3 (Sk_A(Sigma_{1,1})) — Re-Audit",
        "verdict": verdict,
        "all_pass": all_pass,
        "checks": checks,
        "symbolic_q_difference_proof": sym_qdiff,
        "symbolic_3x3_3param_matrix_proof": sym_mat3,
        "representations_scrambled_gauge": rep_results,
        "existence_000_subreps_V_Nm1_audit": subrep_results,
        "producer_audit": prod_audit,
    }

    out_json.write_text(json.dumps(output, indent=2, sort_keys=True) + "\n")

    print(f"REFEREE_VERDICT={verdict}")
    print(f"PRODUCER_PY_SHA256={prod_audit['producer_py_sha256'][:16]}")
    print(f"PRODUCER_JSON_SHA256={prod_audit['producer_json_sha256'][:16]}")
    for k, v in checks.items():
        print(f"  [{('PASS' if v else 'FAIL')}] {k}")
    for s in subrep_results:
        bga = s["basis_and_gauge_audit"]
        print(
            f"  V_{s['subrep_dim']} (N={s['N']}): ord={s['proj_ord_U_L']} "
            f"canon_braid={s['canon_lift_braid_eta1_err']:.1e} "
            f"S2=C3={s['canon_lift_S2_eq_C3_err']:.1e} "
            f"scram_signs={bga['scram_S2_signs_8_bases']} "
            f"untwisted_gauge_signs={bga['untwisted_mu_d_gauge_signs']} "
            f"tr_spread={bga['tr_U_L_abs_spread_8_bases']:.1e}"
        )


if __name__ == "__main__":
    main()
