"""Card M156 — Independent Hostile Audit of relays/claims/physical_crossing_source/PROOF.md (row 2482).

Zero-trust reconstruction from scratch (never imports producer verify.py).
Pure mathematics of crossing-weighted integer Gibbs ensembles and geodesic currents
on closed hyperbolic surfaces. Zero measured numbers (0 of 19).

Sections audited:
  - Part A (Sections 2-4): Exact insertion identities (even and odd diagonal, both self_term
    conventions), tilted cumulant identities, explicit negative mixed covariance, small-k shifts.
  - Part B (Section 5): Direct exact lattice summation for N R_N(a) -> r(a) and
    N(m - x) -> H^{-1} r (inside and outside the displayed bound, non-simple diagonal shift,
    exact 3-term saddle matrix identity, and full phase-boundary / breakdown map on I_2 and I_3).
  - Part C (Section 6): Explicit Schottky/genus-2 hyperbolic surface construction for
    primitive approximation t_j c_j -> c (simple and non-simple targets, exact lengths,
    exact endpoint-linking intersection counts, exact smooth automorphic scalar periods),
    Exact Test + additive-constant refutation, First-Order Test + L^inf lower bound,
    universal j/N order-of-limits crossover collapse, and Section 6 singular counterexample.
  - Part D (Section 7): Infinite-list no-go at z_c = 1 vs. bare length-damped boundary beta > 1.
"""

from __future__ import annotations

import json
import math
from collections import deque
from fractions import Fraction
from pathlib import Path
import mpmath as mp
import numpy as np


OUT_DIR = Path(__file__).resolve().parent


# ---------------------------------------------------------------------------
# 1. Exact deterministic rest equation & Hessian utilities
# ---------------------------------------------------------------------------

def solve_rest(I: np.ndarray, k: float, x0: np.ndarray | None = None,
               tol: float = 1e-14, max_iter: int = 20000) -> np.ndarray:
    """Solve log(x) + k I x = 0 via damped Newton with positivity safeguard."""
    D = I.shape[0]
    x = np.ones(D, dtype=float) * 0.5 if x0 is None else np.array(x0, dtype=float).copy()
    x = np.maximum(x, 1e-12)
    for _ in range(max_iter):
        res = np.log(x) + k * (I @ x)
        if np.max(np.abs(res)) < tol:
            break
        H = np.diag(1.0 / x) + k * I
        try:
            step = np.linalg.solve(H, -res)
        except np.linalg.LinAlgError:
            # Fallback to fixed-point damping near singular Hessian
            x = 0.5 * x + 0.5 * np.exp(-k * (I @ x))
            continue
        alpha = 1.0
        while np.any(x + alpha * step <= 0.0) and alpha > 1e-12:
            alpha *= 0.5
        # Line search on ||res||^2
        r0 = float(np.dot(res, res))
        while alpha > 1e-10:
            xn = x + alpha * step
            rn = np.log(xn) + k * (I @ xn)
            if float(np.dot(rn, rn)) < r0:
                x = xn
                break
            alpha *= 0.5
        else:
            x = 0.5 * x + 0.5 * np.exp(-k * (I @ x))
    return x


def energy_E(I: np.ndarray, k: float, x: np.ndarray) -> float:
    x = np.asarray(x, dtype=float)
    ent = np.where(x > 0.0, x * (np.log(np.maximum(x, 1e-300)) - 1.0), 0.0)
    return float(np.sum(ent) + 0.5 * k * (x @ I @ x))


def hessian_H(I: np.ndarray, k: float, x: np.ndarray) -> np.ndarray:
    return np.diag(1.0 / x) + k * I


def log_factorials(M: int) -> np.ndarray:
    return np.array([math.lgamma(n + 1) for n in range(M + 1)], dtype=float)


# ---------------------------------------------------------------------------
# 2. Exact finite-N lattice summation (2D exact & 3D analytic-n2 exact)
# ---------------------------------------------------------------------------

def exact_gibbs_2d(I: np.ndarray, k: float, N: int, probes: list[np.ndarray],
                   self_term: bool = False, M: int | None = None) -> dict:
    """Exact 2D lattice sum for D=2 species with certified tail bound."""
    assert I.shape == (2, 2)
    if M is None:
        M = max(int(3.6 * N) + 70, 120)
    n = np.arange(M + 1, dtype=float)
    lf = log_factorials(M)
    n0 = n[:, None]
    n1 = n[None, :]
    d0, d1 = float(I[0, 0]), float(I[1, 1])
    off = float(I[0, 1])
    quad = d0 * n0 * n0 + d1 * n1 * n1 + 2.0 * off * n0 * n1
    lin = 0.0 if self_term else (d0 * n0 + d1 * n1)
    logw = (n0 + n1) * math.log(N) - lf[:, None] - lf[None, :] - (k / (2.0 * N)) * (quad - lin)
    lw_max = float(np.max(logw))
    w = np.exp(logw - lw_max)
    Z_shift = float(np.sum(w))
    logZ = lw_max + math.log(Z_shift)
    p = w / Z_shift

    # Certified upper bound on omitted tail max(n0, n1) > M using exact nonnegative interaction:
    # For n0 > M: cross term suppresses n1 by exp(-k * off * (M+1) / N);
    # and for n0 >= M+1, self-interaction gives exp(-k*d0*(M+1)*M/(2N)) (or (M+1)^2 if self_term).
    lam0_self = N * (1.0 if self_term else math.exp(k * d0 / (2.0 * N)))
    lam1_self = N * (1.0 if self_term else math.exp(k * d1 / (2.0 * N)))
    lam0_opp = lam0_self * math.exp(-k * off * (M + 1) / N)
    lam1_opp = lam1_self * math.exp(-k * off * (M + 1) / N)
    quad_sup0 = (k * d0 / (2.0 * N)) * ((M + 1) ** 2 if self_term else (M + 1) * M)
    quad_sup1 = (k * d1 / (2.0 * N)) * ((M + 1) ** 2 if self_term else (M + 1) * M)

    def log_tail_1d(lam: float) -> float:
        r = lam / (M + 2.0)
        assert r < 0.85, f"Truncation M={M} too small for lam={lam}"
        return (M + 1) * math.log(lam) - math.lgamma(M + 2) - math.log(1.0 - r)

    log_t0 = log_tail_1d(N) - quad_sup0 + lam1_opp
    log_t1 = log_tail_1d(N) - quad_sup1 + lam0_opp
    log_tail_bound = max(log_t0, log_t1) + math.log(2.0)
    rel_tail_bound = math.exp(max(-700.0, log_tail_bound - logZ))

    m0 = float(np.sum(p * n0)) / N
    m1 = float(np.sum(p * n1)) / N
    m = np.array([m0, m1], dtype=float)
    cov = np.array([
        [float(np.sum(p * (n0 / N - m0) ** 2)), float(np.sum(p * (n0 / N - m0) * (n1 / N - m1)))],
        [float(np.sum(p * (n0 / N - m0) * (n1 / N - m1))), float(np.sum(p * (n1 / N - m1) ** 2))],
    ], dtype=float)

    probe_out = []
    for a in probes:
        a = np.asarray(a, dtype=float)
        X = (k / N) * (a[0] * n0 + a[1] * n1)
        EX = float(k * np.dot(a, m))
        # Log-sum-exp for W(a) = E[exp(-X)]
        lx = logw - X
        lx_max = float(np.max(lx))
        logW = lx_max + math.log(float(np.sum(np.exp(lx - lx_max)))) - logZ
        F_val = -logW
        R_val = logW + EX
        probe_out.append({
            "a": [float(v) for v in a],
            "EX": EX,
            "F": F_val,
            "R": R_val,
            "NR": N * R_val,
        })

    return {
        "N": int(N),
        "M": int(M),
        "logZ": logZ,
        "rel_tail_bound": rel_tail_bound,
        "m": [float(v) for v in m],
        "N_cov": [[float(N * cov[i, j]) for j in range(2)] for i in range(2)],
        "probes": probe_out,
    }


def exact_gibbs_I3_analytic_n2(k: float, N: int, probes: list[np.ndarray],
                               M: int | None = None) -> dict:
    """Exact infinite sum over n2 in closed form + exact 2D sum over (n1, n3) for I_3.

    I_3 = [[0, 1, 2], [1, 0, 1], [2, 1, 0]].
    Because I_3[1,1] = 0, conditional on (n1, n3), n2 is exact Poisson(N * exp(-k*(n1+n3)/N)).
    """
    if M is None:
        M = max(int(3.6 * N) + 70, 120)
    n = np.arange(M + 1, dtype=float)
    lf = log_factorials(M)
    n1 = n[:, None]
    n3 = n[None, :]
    lam2 = N * np.exp(-(k / N) * (n1 + n3))
    logw = (n1 + n3) * math.log(N) - lf[:, None] - lf[None, :] - (2.0 * k / N) * n1 * n3 + lam2
    lw_max = float(np.max(logw))
    w = np.exp(logw - lw_max)
    Z_shift = float(np.sum(w))
    logZ = lw_max + math.log(Z_shift)
    p = w / Z_shift

    # Certified tail bound for max(n1, n3) > M:
    # For n1 >= M+1: lam2 <= N*exp(-k*(M+1)/N) and sum_{n3} (N^{n3}/n3!) exp(-2k(M+1)n3/N) = exp(N*exp(-2k(M+1)/N)).
    r = N / (M + 2.0)
    assert r < 0.85
    log_t1 = (M + 1) * math.log(N) - math.lgamma(M + 2) - math.log(1.0 - r)
    log_other = N * math.exp(-k * (M + 1) / N) + N * math.exp(-2.0 * k * (M + 1) / N)
    log_tail_bound = log_t1 + log_other + math.log(2.0)
    rel_tail_bound = math.exp(max(-700.0, log_tail_bound - logZ))

    m1 = float(np.sum(p * n1)) / N
    m2 = float(np.sum(p * lam2)) / N
    m3 = float(np.sum(p * n3)) / N
    m = np.array([m1, m2, m3], dtype=float)

    # Exact full 3x3 covariance of y = n/N using law of total covariance for n2|(n1,n3)
    y1 = n1 / N
    y3 = n3 / N
    mu2 = lam2 / N  # E[y2 | n1, n3]
    var2_cond = lam2 / (N * N)  # Var(y2 | n1, n3)
    cov = np.zeros((3, 3), dtype=float)
    cov[0, 0] = float(np.sum(p * (y1 - m1) ** 2))
    cov[2, 2] = float(np.sum(p * (y3 - m3) ** 2))
    cov[0, 2] = cov[2, 0] = float(np.sum(p * (y1 - m1) * (y3 - m3)))
    cov[0, 1] = cov[1, 0] = float(np.sum(p * (y1 - m1) * (mu2 - m2)))
    cov[2, 1] = cov[1, 2] = float(np.sum(p * (y3 - m3) * (mu2 - m2)))
    cov[1, 1] = float(np.sum(p * ((mu2 - m2) ** 2 + var2_cond)))

    probe_out = []
    for a in probes:
        a = np.asarray(a, dtype=float)
        # Sum_{n2>=0} (N^{n2}/n2!) exp(-k n2 (n1+n3+a2)/N) = exp(N exp(-k(n1+n3+a2)/N))
        lam2_tilt = N * np.exp(-(k / N) * (n1 + n3 + a[1]))
        logw_tilt = ((n1 + n3) * math.log(N) - lf[:, None] - lf[None, :]
                     - (2.0 * k / N) * n1 * n3
                     - (k / N) * (a[0] * n1 + a[2] * n3)
                     + lam2_tilt)
        lt_max = float(np.max(logw_tilt))
        logW = lt_max + math.log(float(np.sum(np.exp(logw_tilt - lt_max)))) - logZ
        EX = float(k * np.dot(a, m))
        F_val = -logW
        R_val = logW + EX
        probe_out.append({
            "a": [float(v) for v in a],
            "EX": EX,
            "F": F_val,
            "R": R_val,
            "NR": N * R_val,
        })

    return {
        "N": int(N),
        "M": int(M),
        "logZ": logZ,
        "rel_tail_bound": rel_tail_bound,
        "m": [float(v) for v in m],
        "N_cov": [[float(N * cov[i, j]) for j in range(3)] for i in range(3)],
        "probes": probe_out,
    }


def brute_force_gibbs_3d(I: np.ndarray, k: float, N: int, probes: list[np.ndarray],
                         M: int = 55) -> dict:
    """Brute-force 3D sum on [0, M]^3 to cross-check analytic-n2 reduction."""
    n = np.arange(M + 1, dtype=float)
    lf = log_factorials(M)
    n0 = n[:, None, None]
    n1 = n[None, :, None]
    n2 = n[None, None, :]
    d = np.diag(I)
    quad = (I[0, 0] * n0 * n0 + I[1, 1] * n1 * n1 + I[2, 2] * n2 * n2
            + 2.0 * I[0, 1] * n0 * n1 + 2.0 * I[0, 2] * n0 * n2 + 2.0 * I[1, 2] * n1 * n2)
    lin = d[0] * n0 + d[1] * n1 + d[2] * n2
    logw = (n0 + n1 + n2) * math.log(N) - lf[:, None, None] - lf[None, :, None] - lf[None, None, :] - (k / (2.0 * N)) * (quad - lin)
    lw_max = float(np.max(logw))
    w = np.exp(logw - lw_max)
    Z_shift = float(np.sum(w))
    logZ = lw_max + math.log(Z_shift)
    p = w / Z_shift
    m = [float(np.sum(p * arr)) / N for arr in (n0, n1, n2)]
    R_vals = []
    for a in probes:
        X = (k / N) * (a[0] * n0 + a[1] * n1 + a[2] * n2)
        lx = logw - X
        lx_max = float(np.max(lx))
        logW = lx_max + math.log(float(np.sum(np.exp(lx - lx_max)))) - logZ
        R_vals.append(logW + float(k * np.dot(a, m)))
    return {"logZ": logZ, "m": m, "R": R_vals}


# ---------------------------------------------------------------------------
# 3. Part A: Sections 2-4 hostile checks (exact rational + tilted + odd diag)
# ---------------------------------------------------------------------------

def run_part_a() -> dict:
    # A1. Exact rational insertion identities for BOTH even-diagonal and odd-diagonal matrices,
    # both self_term=False and self_term=True (using exact rational q = exp(-k/(2N)) = 1/2 so
    # half-integer self-energies are exact Fractions, exposing verify.py's // 2 assumption!).
    q = Fraction(1, 2)  # represents exp(-k/(2N)), so exp(-k/N) = q^2 = 1/4
    matrices = {
        "I3_simple": ((0, 1, 2), (1, 0, 1), (2, 1, 0)),
        "I3_even_diag": ((2, 1, 2), (1, 0, 1), (2, 1, 0)),
        "I3_odd_diag": ((1, 1, 2), (1, 3, 1), (2, 1, 0)),
    }
    insertion_checks = {}
    for name, mat in matrices.items():
        D = 3
        for self_term in (False, True):
            max_single_err = 0
            max_double_err = 0
            # Shells through degree 7 (exact rational)
            layers = []
            for deg in range(8):
                shell = []
                for n0 in range(deg + 1):
                    for n1 in range(deg + 1 - n0):
                        n2 = deg - n0 - n1
                        n = (n0, n1, n2)
                        # Twice the energy exponent in units of k/(2N):
                        # pair_2 = n^T I n - d.n  (or n^T I n if self_term)
                        quad = sum(mat[i][j] * n[i] * n[j] for i in range(D) for j in range(D))
                        e2 = quad if self_term else quad - sum(mat[i][i] * n[i] for i in range(D))
                        w = (q ** e2) / (math.factorial(n0) * math.factorial(n1) * math.factorial(n2))
                        shell.append((n, w))
                layers.append(shell)
            for i in range(D):
                extra2 = mat[i][i] if self_term else 0
                for deg in range(1, 8):
                    lhs = sum(w * n[i] for n, w in layers[deg])
                    rhs = sum(w * (q ** (2 * sum(mat[i][r] * n[r] for r in range(D)) + extra2))
                              for n, w in layers[deg - 1])
                    if lhs != rhs:
                        max_single_err += 1
                    if deg >= 2:
                        for j in range(D):
                            lhs2 = sum(w * n[i] * (n[j] - (1 if i == j else 0)) for n, w in layers[deg])
                            shift2 = extra2 + (mat[j][j] if self_term else 0) + 2 * mat[i][j]
                            rhs2 = sum(
                                w * (q ** (2 * sum((mat[i][r] + mat[j][r]) * n[r] for r in range(D)) + shift2))
                                for n, w in layers[deg - 2]
                            )
                            if lhs2 != rhs2:
                                max_double_err += 1
            insertion_checks[f"{name}_self_{int(self_term)}"] = {
                "single_mismatches": max_single_err,
                "double_mismatches": max_double_err,
            }
            assert max_single_err == 0 and max_double_err == 0

    # A2. Check tilted covariance identity D_b D_c R(a) = Cov_{pi_a}(X_b, X_c) and explicit
    # negative mixed entry on I_3 at k = 0.6, N = 10.
    I3 = np.array([[0, 1, 2], [1, 0, 1], [2, 1, 0]], dtype=float)
    k_t, N_t = 0.6, 10
    a0 = np.array([0.0, 1.0, 2.0])
    b_vec = np.array([1.0, 0.0, 0.0])  # probes species 1 alone
    c_vec = np.array([0.0, 0.0, 1.0])  # probes species 3 alone (strongly repulsive with species 1, I_13 = 2)

    def R_of(a_vec: np.ndarray) -> float:
        return exact_gibbs_I3_analytic_n2(k_t, N_t, [a_vec], M=80)["probes"][0]["R"]

    eps = 1e-4
    # Second mixed finite difference of R(a0 + eps_b b + eps_c c)
    d2R = (R_of(a0 + eps * b_vec + eps * c_vec)
           - R_of(a0 + eps * b_vec - eps * c_vec)
           - R_of(a0 - eps * b_vec + eps * c_vec)
           + R_of(a0 - eps * b_vec - eps * c_vec)) / (4.0 * eps * eps)

    # Direct exact covariance Cov_{pi_{a0}}(X_b, X_c) under tilted state pi_{a0}
    M = 80
    n = np.arange(M + 1, dtype=float)
    lf = log_factorials(M)
    n1 = n[:, None]
    n3 = n[None, :]
    lam2_tilt = N_t * np.exp(-(k_t / N_t) * (n1 + n3 + a0[1]))
    lw = ((n1 + n3) * math.log(N_t) - lf[:, None] - lf[None, :]
          - (2.0 * k_t / N_t) * n1 * n3
          - (k_t / N_t) * (a0[0] * n1 + a0[2] * n3) + lam2_tilt)
    w = np.exp(lw - float(np.max(lw)))
    p_tilt = w / float(np.sum(w))
    Xb = (k_t / N_t) * n1
    Xc = (k_t / N_t) * n3
    EXb = float(np.sum(p_tilt * Xb))
    EXc = float(np.sum(p_tilt * Xc))
    cov_bc_tilt = float(np.sum(p_tilt * (Xb - EXb) * (Xc - EXc)))

    # A3. Verify R(2a) - 2 R(a) = log(1 + Var(e^{-X_a}) / W(a)^2) and integral identity
    # R(a) = int_0^1 (1-t) Var_{pi_{ta}}(X_a) dt via 32-point Gauss-Legendre quadrature
    gl_x, gl_w = np.polynomial.legendre.leggauss(32)
    t_nodes = 0.5 * (gl_x + 1.0)
    t_weights = 0.5 * gl_w
    integral_R = 0.0
    for t_val, w_val in zip(t_nodes, t_weights):
        a_t = t_val * a0
        lam2_t = N_t * np.exp(-(k_t / N_t) * (n1 + n3 + a_t[1]))
        lwt = ((n1 + n3) * math.log(N_t) - lf[:, None] - lf[None, :]
               - (2.0 * k_t / N_t) * n1 * n3
               - (k_t / N_t) * (a_t[0] * n1 + a_t[2] * n3) + lam2_t)
        pt = np.exp(lwt - float(np.max(lwt)))
        pt /= float(np.sum(pt))
        # Exact Var_{pi_{ta}}(X_{a0}) using conditional Poisson variance of n2
        mu_X = (k_t / N_t) * (a0[0] * n1 + a0[1] * lam2_t + a0[2] * n3)
        var_X_cond = ((k_t / N_t) * a0[1]) ** 2 * lam2_t
        EX_t = float(np.sum(pt * mu_X))
        var_t = float(np.sum(pt * ((mu_X - EX_t) ** 2 + var_X_cond)))
        integral_R += float(w_val) * (1.0 - float(t_val)) * var_t
    R_direct = R_of(a0)
    R_2a = R_of(2.0 * a0)
    W_a = math.exp(R_direct - float(k_t * np.dot(a0, exact_gibbs_I3_analytic_n2(k_t, N_t, [a0], M=80)["m"])))
    W_2a = math.exp(R_2a - float(2.0 * k_t * np.dot(a0, exact_gibbs_I3_analytic_n2(k_t, N_t, [a0], M=80)["m"])))
    lap_gap_lhs = R_2a - 2.0 * R_direct
    lap_gap_rhs = math.log(W_2a / (W_a * W_a))

    # A4. Small-k check: compare self_term=False (O(k^2/N)) vs self_term=True (O(k/N)) on diagonal matrix
    I_ns = np.array([[2.0, 2.0], [2.0, 0.0]])
    k_small = 1e-3
    x_small = solve_rest(I_ns, k_small)
    res_no_self = exact_gibbs_2d(I_ns, k_small, 20, [I_ns[0]], self_term=False, M=120)
    res_with_self = exact_gibbs_2d(I_ns, k_small, 20, [I_ns[0]], self_term=True, M=120)
    m_diff_no_self = np.array(res_no_self["m"]) - x_small
    m_diff_with_self = np.array(res_with_self["m"]) - x_small
    # Under self_term=True, m_0 - x_0 = -k d_0 / (2N) + O(k^2) = -1e-3 * 2 / 40 = -5e-5!
    expected_ok_shift = -k_small * I_ns[0, 0] / (2.0 * 20.0)

    return {
        "insertion_checks": insertion_checks,
        "tilted_negative_mixed_cov": {
            "d2R_fd": d2R,
            "cov_bc_tilted_exact": cov_bc_tilt,
            "abs_diff": abs(d2R - cov_bc_tilt),
            "sign_is_negative": -1 if cov_bc_tilt < 0.0 else 1,
        },
        "integral_R_identity": {
            "R_direct": R_direct,
            "R_quadrature": integral_R,
            "abs_diff": abs(R_direct - integral_R),
        },
        "double_lap_identity": {
            "R_2a_minus_2R_a": lap_gap_lhs,
            "log_W2a_over_Wa2": lap_gap_rhs,
            "abs_diff": abs(lap_gap_lhs - lap_gap_rhs),
        },
        "small_k_self_term_order_shift": {
            "k": k_small,
            "N": 20,
            "m0_minus_x0_no_self": float(m_diff_no_self[0]),
            "m0_minus_x0_with_self": float(m_diff_with_self[0]),
            "predicted_minus_k_d0_over_2N": expected_ok_shift,
            "ratio_with_self_to_prediction": float(m_diff_with_self[0] / expected_ok_shift),
        },
    }


# ---------------------------------------------------------------------------
# 4. Part B: Section 5 hostile verification (fixed-k, large-N & breakdown map)
# ---------------------------------------------------------------------------

def run_part_b() -> dict:
    I3 = np.array([[0.0, 1.0, 2.0], [1.0, 0.0, 1.0], [2.0, 1.0, 0.0]])
    # Cross-check analytic-n2 reduction against brute-force 3D sum at N=10, k=0.4
    probes_I3 = [
        np.array([0.0, 1.0, 2.0]),  # a_1
        np.array([1.0, 0.0, 1.0]),  # a_2
        np.array([2.0, 1.0, 0.0]),  # a_3
        np.array([1.0, 1.0, 1.0]),  # external probe 1
        np.array([3.0, 0.0, 1.0]),  # external probe 2
        np.array([1.0, 4.0, 2.0]),  # external probe 3
    ]
    bf_check = brute_force_gibbs_3d(I3, 0.4, 10, probes_I3, M=45)
    an_check = exact_gibbs_I3_analytic_n2(0.4, 10, probes_I3, M=80)
    bf_err_logZ = abs(bf_check["logZ"] - an_check["logZ"])
    bf_err_m = float(np.max(np.abs(np.array(bf_check["m"]) - np.array(an_check["m"]))))
    bf_err_R = float(np.max(np.abs(np.array(bf_check["R"]) - np.array([p["R"] for p in an_check["probes"]]))))
    assert bf_err_logZ < 1e-12 and bf_err_m < 1e-12 and bf_err_R < 1e-12

    # B1. I3 convergence across k in {0.2, 0.4, 1.0} and N in {20, 40, 80, 160, 320}
    # Note: displayed sufficient bound k * max_i sum_j I_ij < 1 is k < 1/3;
    # sharp global-convexity bound on (0,1]^3 is k < 1/(-lam_min(I3)) = 1/2.
    eig_I3 = np.linalg.eigvalsh(I3)
    N_list_I3 = [20, 40, 80, 160, 320]
    sec5_I3 = {}
    for k in (0.2, 0.4, 1.0):
        x = solve_rest(I3, k)
        H = hessian_H(I3, k, x)
        Hinv = np.linalg.inv(H)
        eig_H = np.linalg.eigvalsh(H)
        # Verify exact 3-term direct saddle matrix identity:
        # 0.5 * (Hinv_ii / x_i^2 - 1/x_i + k d_i) == 0.5 * k^2 * (I Hinv I)_ii
        r_vec = np.array([0.5 * k * k * float(I3[i] @ Hinv @ I3[i]) for i in range(3)])
        saddle_vec = np.array([0.5 * (Hinv[i, i] / (x[i] ** 2) - 1.0 / x[i] + k * I3[i, i]) for i in range(3)])
        saddle_identity_err = float(np.max(np.abs(r_vec - saddle_vec)))
        assert saddle_identity_err < 1e-13
        dm_pred = Hinv @ r_vec
        r_probes = [0.5 * k * k * float(a @ Hinv @ a) for a in probes_I3]

        rows = []
        for N in N_list_I3:
            res = exact_gibbs_I3_analytic_n2(k, N, probes_I3)
            assert res["rel_tail_bound"] < 1e-13
            m_N = np.array(res["m"])
            dm_N = N * (m_N - x)
            NR_list = [p["NR"] for p in res["probes"]]
            rel_err_R = [abs(NR_list[idx] - r_probes[idx]) / r_probes[idx] for idx in range(len(probes_I3))]
            N_times_rem_R = [N * (NR_list[idx] - r_probes[idx]) for idx in range(len(probes_I3))]
            rem_dm = dm_N - dm_pred
            rows.append({
                "N": N,
                "rel_tail_bound": res["rel_tail_bound"],
                "NR_probes": NR_list,
                "max_rel_err_NR": max(rel_err_R),
                "N_times_rem_NR_a1": N_times_rem_R[0],
                "N_times_rem_NR_ext1": N_times_rem_R[3],
                "N_dm": [float(v) for v in dm_N],
                "max_abs_err_Ndm": float(np.max(np.abs(rem_dm))),
                "N_times_rem_Ndm_0": float(N * rem_dm[0]),
            })
        sec5_I3[f"k_{k}"] = {
            "k": k,
            "x": [float(v) for v in x],
            "H_min_eig": float(eig_H[0]),
            "r_probes": r_probes,
            "N_dm_pred": [float(v) for v in dm_pred],
            "saddle_identity_err": saddle_identity_err,
            "rows": rows,
        }

    # B2. Non-simple catalogues d_i > 0: self_term=False vs self_term=True up to N=400
    ns_cases = {
        "I_fig8_simple": (np.array([[2.0, 2.0], [2.0, 0.0]]), 0.5),
        "I_asym_nonsimple": (np.array([[2.0, 1.0], [1.0, 4.0]]), 0.6),
        "I_odd_diag_alg": (np.array([[1.0, 1.0], [1.0, 0.0]]), 0.7),
    }
    N_list_2d = [25, 50, 100, 200, 400]
    sec5_nonsimple = {}
    for name, (Imat, k) in ns_cases.items():
        x = solve_rest(Imat, k)
        H = hessian_H(Imat, k, x)
        Hinv = np.linalg.inv(H)
        d_vec = np.diag(Imat)
        r_vec = np.array([0.5 * k * k * float(Imat[i] @ Hinv @ Imat[i]) for i in range(2)])
        saddle_vec = np.array([0.5 * (Hinv[i, i] / (x[i] ** 2) - 1.0 / x[i] + k * d_vec[i]) for i in range(2)])
        saddle_err = float(np.max(np.abs(r_vec - saddle_vec)))
        assert saddle_err < 1e-13
        dm_pred_false = Hinv @ r_vec
        dm_pred_true = Hinv @ (r_vec - 0.5 * k * d_vec)
        probes_2d = [Imat[0], Imat[1], np.array([1.0, 2.0])]
        r_probes = [0.5 * k * k * float(a @ Hinv @ a) for a in probes_2d]

        case_res = {
            "k": k,
            "x": [float(v) for v in x],
            "r_probes": r_probes,
            "saddle_identity_err": saddle_err,
            "dm_pred_self_false": [float(v) for v in dm_pred_false],
            "dm_pred_self_true": [float(v) for v in dm_pred_true],
            "self_false": [],
            "self_true": [],
        }
        for self_term, key, dm_pred in ((False, "self_false", dm_pred_false),
                                        (True, "self_true", dm_pred_true)):
            for N in N_list_2d:
                res = exact_gibbs_2d(Imat, k, N, probes_2d, self_term=self_term)
                assert res["rel_tail_bound"] < 1e-13
                m_N = np.array(res["m"])
                dm_N = N * (m_N - x)
                NR_list = [p["NR"] for p in res["probes"]]
                case_res[key].append({
                    "N": N,
                    "NR_probes": NR_list,
                    "max_rel_err_NR": max(abs(NR_list[i] - r_probes[i]) / r_probes[i] for i in range(3)),
                    "N_dm": [float(v) for v in dm_N],
                    "max_abs_err_Ndm": float(np.max(np.abs(dm_N - dm_pred))),
                    "N_times_rem_Ndm_0": float(N * (dm_N[0] - dm_pred[0])),
                })
        sec5_nonsimple[name] = case_res

    # B3. Hostile Breakdown Map on I_2 = [[0,1],[1,0]] (pitchfork at k_c = e) and I_3 (metastability at large k)
    I2 = np.array([[0.0, 1.0], [1.0, 0.0]])
    k_c_I2 = math.e
    N_bif = [20, 40, 80, 160, 320, 400]
    a_I2 = [np.array([0.0, 1.0])]
    bif_I2 = {}
    for label, k in (("sub_1.5", 1.5), ("near_2.5", 2.5), ("crit_e", k_c_I2), ("super_3.5", 3.5), ("super_4.5", 4.5)):
        # Symmetric stationary point x_sym satisfies log(x) + k x = 0
        x_sym = solve_rest(I2, k, x0=np.array([0.5, 0.5]))
        H_sym = hessian_H(I2, k, x_sym)
        eig_sym = np.linalg.eigvalsh(H_sym)
        r_pred = None
        if eig_sym[0] > 1e-10:
            r_pred = 0.5 * k * k * float(a_I2[0] @ np.linalg.inv(H_sym) @ a_I2[0])
        asym_min = None
        if k > k_c_I2 + 1e-6:
            x_a = solve_rest(I2, k, x0=np.array([0.95, 0.05]))
            asym_min = [float(v) for v in x_a]
        rows = []
        for N in N_bif:
            res = exact_gibbs_2d(I2, k, N, a_I2, self_term=False)
            NR = res["probes"][0]["NR"]
            R = res["probes"][0]["R"]
            rows.append({
                "N": N,
                "m0": res["m"][0],
                "R": R,
                "NR": NR,
                "NR_over_sqrtN": NR / math.sqrt(N),
                "NR_over_N": NR / N,
            })
        bif_I2[label] = {
            "k": k,
            "x_sym": [float(v) for v in x_sym],
            "H_sym_min_eig": float(eig_sym[0]),
            "r_pred_if_pd": r_pred if r_pred is not None else -1.0,
            "asym_min_if_super": asym_min if asym_min is not None else [],
            "rows": rows,
        }

    # Map I_3 stationary landscape across k = 0.5 .. 8.0 to detect metastable local minima
    I3_landscape = []
    for k in (0.5, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 8.0):
        x_sym = solve_rest(I3, k, x0=np.array([0.2, 0.8, 0.2]))
        E_sym = energy_E(I3, k, x_sym)
        H_sym_eig = float(np.linalg.eigvalsh(hessian_H(I3, k, x_sym))[0])
        # Start near the asymmetric local minimum (1, e^{-k}, e^{-2k}) with damped fixed-point first
        # so we only converge to a genuine local minimum (never a saddle!)
        x_try = np.array([0.99, math.exp(-k), math.exp(-2.0 * k)], dtype=float)
        for _ in range(400):
            x_try = 0.8 * x_try + 0.2 * np.exp(-k * (I3 @ x_try))
        x_try = solve_rest(I3, k, x0=x_try)
        H_try_eig = float(np.linalg.eigvalsh(hessian_H(I3, k, x_try))[0])
        is_distinct_min = (float(np.linalg.norm(x_try - x_sym)) > 1e-4) and (H_try_eig > 0.0)
        E_asym = energy_E(I3, k, x_try) if is_distinct_min else E_sym
        H_asym_eig = H_try_eig if is_distinct_min else H_sym_eig
        I3_landscape.append({
            "k": k,
            "x_sym": [float(v) for v in x_sym],
            "E_sym": E_sym,
            "H_sym_min_eig": H_sym_eig,
            "has_metastable_asym": 1 if is_distinct_min else 0,
            "x_asym": [float(v) for v in x_try] if is_distinct_min else [],
            "E_asym_minus_E_sym": float(E_asym - E_sym),
            "H_asym_min_eig": H_asym_eig,
            "exp_minus_k_scale": math.exp(-k),
        })

    # Demonstrate metastable finite-N delay on I_3 at k = 5.0 (where delta_E ~ 0.0056 so N must exceed ~180)
    k_meta = 5.0
    x_meta = solve_rest(I3, k_meta, x0=np.array([0.01, 0.99, 0.01]))
    H_meta = hessian_H(I3, k_meta, x_meta)
    r_meta_a1 = 0.5 * k_meta * k_meta * float(I3[0] @ np.linalg.inv(H_meta) @ I3[0])
    meta_rows = []
    for N in (20, 40, 80, 160, 320):
        res = exact_gibbs_I3_analytic_n2(k_meta, N, [I3[0]], M=max(int(2.4 * N) + 60, 100))
        meta_rows.append({
            "N": N,
            "m": res["m"],
            "NR_a1": res["probes"][0]["NR"],
            "r_pred_a1": r_meta_a1,
            "ratio_NR_over_r": res["probes"][0]["NR"] / r_meta_a1,
        })

    return {
        "brute_force_3d_crosscheck_N10": {
            "err_logZ": bf_err_logZ,
            "err_m": bf_err_m,
            "err_R": bf_err_R,
        },
        "I3_eigenvalues": [float(v) for v in eig_I3],
        "I3_displayed_bound_k": 1.0 / 3.0,
        "I3_sharp_convex_bound_k": 1.0 / (-float(eig_I3[0])),
        "sec5_I3": sec5_I3,
        "sec5_nonsimple": sec5_nonsimple,
        "bifurcation_I2": bif_I2,
        "I3_landscape": I3_landscape,
        "I3_metastable_k5": meta_rows,
    }


# ---------------------------------------------------------------------------
# 5. Part C: Section 6 — Explicit Schottky/genus-2 hyperbolic surface witness,
#    primitive approximation, Exact Test, First-Order Test, j/N crossover,
#    and singular counterexample
# ---------------------------------------------------------------------------

def mp_mat_mul(X: list[list[mp.mpf]], Y: list[list[mp.mpf]]) -> list[list[mp.mpf]]:
    return [
        [X[0][0] * Y[0][0] + X[0][1] * Y[1][0], X[0][0] * Y[0][1] + X[0][1] * Y[1][1]],
        [X[1][0] * Y[0][0] + X[1][1] * Y[1][0], X[1][0] * Y[0][1] + X[1][1] * Y[1][1]],
    ]


def sl2_word_mp(word: str, gens_mp: dict[str, list[list[mp.mpf]]]) -> list[list[mp.mpf]]:
    M = [[mp.mpf(1), mp.mpf(0)], [mp.mpf(0), mp.mpf(1)]]
    for ch in word:
        M = mp_mat_mul(M, gens_mp[ch])
    return M


def hyp_length_mp(M: list[list[mp.mpf]]) -> mp.mpf:
    tr = abs(M[0][0] + M[1][1])
    assert tr > mp.mpf(2) + mp.mpf("1e-12"), f"Matrix not hyperbolic: |tr|={tr}"
    return 2 * mp.acosh(tr / 2)


def axis_endpoints_mp(M: list[list[mp.mpf]]) -> tuple[mp.mpf | None, mp.mpf | None]:
    """Return attracting and repelling fixed points (u_plus, u_minus) on R U {inf};
    None denotes infinity. Computed in high-precision mpmath with Vieta formula."""
    a, b, c, d = M[0][0], M[0][1], M[1][0], M[1][1]
    tr = a + d
    if tr < 0:
        a, b, c, d, tr = -a, -b, -c, -d, -tr
    if abs(c) < mp.mpf("1e-80") * max(mp.mpf(1), abs(a), abs(d)):
        fp = b / (d - a)
        return (None, fp) if a > d else (fp, None)
    disc = mp.sqrt(max(mp.mpf(0), (a - d) * (a - d) + 4 * b * c))
    diff = a - d
    if diff >= 0:
        u_plus = (diff + disc) / (2 * c)
        u_minus = (-b / c) / u_plus
    else:
        u_minus = (diff - disc) / (2 * c)
        u_plus = (-b / c) / u_minus
    return u_plus, u_minus


def mobius_mp(M: list[list[mp.mpf]], z: mp.mpc) -> mp.mpc:
    return (M[0][0] * z + M[0][1]) / (M[1][0] * z + M[1][1])


def mobius_real_mp(M: list[list[mp.mpf]], x: mp.mpf | None) -> mp.mpf | None:
    if x is None:
        return None if abs(M[1][0]) < mp.mpf("1e-80") else M[0][0] / M[1][0]
    denom = M[1][0] * x + M[1][1]
    if abs(denom) < mp.mpf("1e-80"):
        return None
    return (M[0][0] * x + M[0][1]) / denom


def schottky_intersection_count(word1: str, word2: str,
                                gens_mp: dict[str, list[list[mp.mpf]]]) -> int:
    """Exact geometric intersection number i(c1, c2) on the Schottky free group <A, B>
    by pure hyperbolic geometry in H^2 using 120-digit mpmath arithmetic."""
    inv = {"A": "a", "a": "A", "B": "b", "b": "B"}

    def cyclically_reduce(w: str) -> str:
        st: list[str] = []
        for ch in w:
            if st and st[-1] == inv[ch]:
                st.pop()
            else:
                st.append(ch)
        while len(st) >= 2 and st[0] == inv[st[-1]]:
            st.pop()
            st.pop(0)
        return "".join(st)

    w1 = cyclically_reduce(word1)
    w2 = cyclically_reduce(word2)
    if len(w1) > len(w2):
        w1, w2 = w2, w1
    M1 = sl2_word_mp(w1, gens_mp)
    ell1 = hyp_length_mp(M1)
    u_plus, u_minus = axis_endpoints_mp(M1)

    if u_plus is None:
        assert u_minus is not None
        P = [[mp.mpf(1), -u_minus], [mp.mpf(0), mp.mpf(1)]]
    elif u_minus is None:
        P = [[mp.mpf(0), mp.mpf(-1)], [mp.mpf(1), -u_plus]]
    else:
        if u_minus < u_plus:
            P = [[mp.mpf(1), -u_minus], [mp.mpf(-1), u_plus]]
        else:
            P = [[mp.mpf(-1), u_minus], [mp.mpf(1), -u_plus]]
        sdet = mp.sqrt(abs(P[0][0] * P[1][1] - P[0][1] * P[1][0]))
        P = [[P[0][0] / sdet, P[0][1] / sdet], [P[1][0] / sdet, P[1][1] / sdet]]

    prefixes = [[[mp.mpf(1), mp.mpf(0)], [mp.mpf(0), mp.mpf(1)]]]
    cur = prefixes[0]
    for ch in w1[:-1]:
        cur = mp_mat_mul(cur, gens_mp[ch])
        prefixes.append(cur)

    lifts2_fd = []
    L2 = len(w2)
    for s_idx in range(L2):
        rot = w2[s_idx:] + w2[:s_idx]
        lifts2_fd.append(axis_endpoints_mp(sl2_word_mp(rot, gens_mp)))

    unique_crossings: list[tuple[mp.mpf, mp.mpf]] = []
    tol_dup = mp.mpf("1e-50")
    for pref in prefixes:
        P_pref = mp_mat_mul(P, pref)
        for v1, v2 in lifts2_fd:
            a = mobius_real_mp(P_pref, v1)
            b = mobius_real_mp(P_pref, v2)
            if a is None or b is None:
                continue
            if a * b >= -mp.mpf("1e-80"):
                continue
            neg_end = a if a < b else b
            pos_end = b if a < b else a
            ln_neg = mp.log(-neg_end)
            ln_pos = mp.log(pos_end)
            s_raw = mp.mpf("0.5") * (ln_neg + ln_pos)
            s_mod = s_raw - ell1 * mp.floor(s_raw / ell1)
            eta = mp.mpf("0.5") * (ln_pos - ln_neg)
            is_dup = False
            for es, ee in unique_crossings:
                ds = abs(s_mod - es)
                if ell1 - ds < ds:
                    ds = ell1 - ds
                if ds < tol_dup and abs(eta - ee) < tol_dup:
                    is_dup = True
                    break
            if not is_dup:
                unique_crossings.append((s_mod, eta))
    return len(unique_crossings)


def hyp_dist_cosh(z1: complex, z2: complex) -> float:
    return 1.0 + (abs(z1 - z2) ** 2) / (2.0 * z1.imag * z2.imag)


def geodesic_period_integral(M_mp: list[list[mp.mpf]], ell_mp: mp.mpf,
                             gens_mp: dict[str, list[list[mp.mpf]]],
                             ell_A: float, ell_B: float,
                             orbit_pts: list[complex]) -> float:
    """Compute int_c p(z) ds along one fundamental period of the closed geodesic of M_mp,
    using cancellation-free 120-digit mpmath axis tracing + exact Schottky reduction into F."""
    u_plus, u_minus = axis_endpoints_mp(M_mp)
    ell = float(ell_mp)

    if u_plus is None:
        assert u_minus is not None

        def gamma_pt(s: float) -> mp.mpc:
            return mp.mpc(u_minus, mp.exp(mp.mpf(s)))
    elif u_minus is None:

        def gamma_pt(s: float) -> mp.mpc:
            return mp.mpc(u_plus, mp.exp(mp.mpf(-s)))
    else:
        # Map w = i * exp(s) onto the geodesic from u_minus (s=-inf) to u_plus (s=+inf)
        # via z(s) = (u_minus + u_plus * e^{2s})/(1 + e^{2s}) + i * (|u_plus - u_minus| * e^s)/(1 + e^{2s})
        # Unit hyperbolic speed: |dz/ds| / Im(z) == 1 identically!
        span = abs(u_plus - u_minus)

        def gamma_pt(s: float) -> mp.mpc:
            es = mp.exp(mp.mpf(s))
            e2s = es * es
            denom = 1 + e2s
            re = (u_minus + u_plus * e2s) / denom
            im = (span * es) / denom
            return mp.mpc(re, im)

    # Verify orientation: M_mp(gamma_pt(0)) == gamma_pt(+ell_mp) or gamma_pt(-ell_mp)
    z0_ax = gamma_pt(mp.mpf(0))
    zm = mobius_mp(M_mp, z0_ax)
    zp = gamma_pt(ell_mp)
    zn = gamma_pt(-ell_mp)
    tol_ax = mp.mpf("1e-30") * max(mp.mpf(1), abs(zm), abs(zp))
    if abs(zm - zp) < tol_ax:
        s_sign = 1.0
    else:
        assert abs(zm - zn) < tol_ax, f"Geodesic parameterization mismatch: err+={abs(zm-zp)}, err-={abs(zm-zn)}"
        s_sign = -1.0

    r_A_in = mp.exp(-mp.mpf(ell_A) / 2)
    r_A_out = mp.exp(mp.mpf(ell_A) / 2)
    c_B = 1 / mp.tanh(mp.mpf(ell_B) / 2)
    r_B = 1 / mp.sinh(mp.mpf(ell_B) / 2)
    A, a_inv, B, b_inv = gens_mp["A"], gens_mp["a"], gens_mp["B"], gens_mp["b"]

    def reduce_to_fd(z: mp.mpc) -> complex:
        for _ in range(1000):
            az = abs(z)
            if az < r_A_in:
                z = mobius_mp(A, z)
            elif az > r_A_out:
                z = mobius_mp(a_inv, z)
            elif abs(z - c_B) < r_B:
                z = mobius_mp(b_inv, z)
            elif abs(z + c_B) < r_B:
                z = mobius_mp(B, z)
            else:
                break
        return complex(float(z.real), float(z.imag))

    def eval_p(z: mp.mpc) -> float:
        zf = reduce_to_fd(z)
        val = 0.0
        for pt in orbit_pts:
            cd = hyp_dist_cosh(zf, pt)
            if cd < 20.0:
                val += math.exp(-2.0 * cd)
        return val

    n_panels = max(4, int(math.ceil(ell / 0.6)))
    gl_x, gl_w = np.polynomial.legendre.leggauss(12)
    total = 0.0
    h = ell / n_panels
    for idx in range(n_panels):
        s0 = idx * h
        for gx, gw in zip(gl_x, gl_w):
            s = s0 + 0.5 * h * (float(gx) + 1.0)
            total += 0.5 * h * float(gw) * eval_p(gamma_pt(s_sign * s))
    return total


def run_part_c() -> dict:
    mp.mp.dps = 120
    # C1. Explicit Schottky hyperbolic one-holed torus embedded in closed genus-2 surface S_2
    ell_A = 2.4
    ell_B = 2.8
    eA = mp.exp(mp.mpf(ell_A) / 2)
    emA = mp.exp(-mp.mpf(ell_A) / 2)
    chB = mp.cosh(mp.mpf(ell_B) / 2)
    shB = mp.sinh(mp.mpf(ell_B) / 2)
    A_mp = [[eA, mp.mpf(0)], [mp.mpf(0), emA]]
    a_mp = [[emA, mp.mpf(0)], [mp.mpf(0), eA]]
    B_mp = [[chB, shB], [shB, chB]]
    b_mp = [[chB, -shB], [-shB, chB]]
    gens_mp = {"A": A_mp, "a": a_mp, "B": B_mp, "b": b_mp}

    comm = sl2_word_mp("ABab", gens_mp)
    tr_comm = float(comm[0][0] + comm[1][1])
    assert tr_comm < -2.0, "Boundary cuff must be hyperbolic"
    ell_boundary = float(hyp_length_mp(comm))

    # Verify I_3 intersection matrix of the 3 simple curves A=(1,0), B=(0,1), AB^2=(1,2)
    cat_words = ["A", "B", "ABB"]
    I_geom = [[schottky_intersection_count(w1, w2, gens_mp) for w2 in cat_words] for w1 in cat_words]
    assert I_geom == [[0, 1, 2], [1, 0, 1], [2, 1, 0]], f"Unexpected I_geom: {I_geom}"

    # Precompute Gamma_0-orbit of off-axis basepoint z0 = 0.3 + 1.4j up to word length 4
    z0_mp = mp.mpc("0.3", "1.4")
    inv_map = {"A": "a", "a": "A", "B": "b", "b": "B"}
    orbit_pts: list[complex] = []
    q_bfs = deque([("", [[mp.mpf(1), mp.mpf(0)], [mp.mpf(0), mp.mpf(1)]])])
    while q_bfs:
        w_str, M_cur = q_bfs.popleft()
        pt_mp = mobius_mp(M_cur, z0_mp)
        orbit_pts.append(complex(float(pt_mp.real), float(pt_mp.imag)))
        if len(w_str) < 4:
            for ch in ("A", "a", "B", "b"):
                if w_str and inv_map[w_str[-1]] == ch:
                    continue
                q_bfs.append((w_str + ch, mp_mat_mul(M_cur, gens_mp[ch])))

    # C1a. Simple primitive approximating sequence c_j = A^j B -> c = A
    ell_c_mp = hyp_length_mp(A_mp)
    ell_c = float(ell_c_mp)
    per_c = geodesic_period_integral(A_mp, ell_c_mp, gens_mp, ell_A, ell_B, orbit_pts)
    row_c = [schottky_intersection_count("A", cw, gens_mp) for cw in cat_words]
    simple_seq = []
    for j in (1, 2, 4, 8, 16, 32):
        w_j = "A" * j + "B"
        M_j = sl2_word_mp(w_j, gens_mp)
        ell_j_mp = hyp_length_mp(M_j)
        ell_j = float(ell_j_mp)
        t_j = ell_c / ell_j
        row_j = [schottky_intersection_count(w_j, cw, gens_mp) for cw in cat_words]
        assert row_j == [1, j, 2 * j - 1], f"Row mismatch at j={j}: {row_j}"
        self_int_j = schottky_intersection_count(w_j, w_j, gens_mp)
        assert self_int_j == 0, f"c_j should be simple, got self_int={self_int_j}"
        per_j = geodesic_period_integral(M_j, ell_j_mp, gens_mp, ell_A, ell_B, orbit_pts)
        simple_seq.append({
            "j": j,
            "ell_j": ell_j,
            "t_j": t_j,
            "row_j": row_j,
            "t_j_row_j": [t_j * v for v in row_j],
            "row_max_err": max(abs(t_j * row_j[m] - row_c[m]) for m in range(3)),
            "period_j": per_j,
            "t_j_period_j": t_j * per_j,
            "period_abs_err": abs(t_j * per_j - per_c),
        })

    # C1b. Non-simple primitive target w = A B B a b (homology (0, 1) -> primitive!)
    # and primitive approximating sequence w_j = w^j A (homology (1, j) -> primitive!)
    w_ns = "ABBab"
    M_ns = sl2_word_mp(w_ns, gens_mp)
    ell_ns_mp = hyp_length_mp(M_ns)
    ell_ns = float(ell_ns_mp)
    self_int_ns = schottky_intersection_count(w_ns, w_ns, gens_mp)
    assert self_int_ns > 0, "w_ns must be genuinely non-simple"
    row_ns = [schottky_intersection_count(w_ns, cw, gens_mp) for cw in cat_words]
    per_ns = geodesic_period_integral(M_ns, ell_ns_mp, gens_mp, ell_A, ell_B, orbit_pts)
    nonsimple_seq = []
    for j in (1, 2, 4, 8, 12):
        wj = (w_ns * j) + "A"
        Mj = sl2_word_mp(wj, gens_mp)
        ell_j_mp = hyp_length_mp(Mj)
        ell_j = float(ell_j_mp)
        t_j = ell_ns / ell_j
        row_j = [schottky_intersection_count(wj, cw, gens_mp) for cw in cat_words]
        per_j = geodesic_period_integral(Mj, ell_j_mp, gens_mp, ell_A, ell_B, orbit_pts)
        nonsimple_seq.append({
            "j": j,
            "ell_j": ell_j,
            "t_j": t_j,
            "row_j": row_j,
            "t_j_row_j": [t_j * v for v in row_j],
            "row_max_err": max(abs(t_j * row_j[m] - row_ns[m]) for m in range(3)),
            "period_j": per_j,
            "t_j_period_j": t_j * per_j,
            "period_abs_err": abs(t_j * per_j - per_ns),
        })

    # C2. Exact Test, First-Order Test, and Order-of-Limits Non-Commutativity Crossover on I_3 (k=0.4)
    I3 = np.array([[0.0, 1.0, 2.0], [1.0, 0.0, 1.0], [2.0, 1.0, 0.0]])
    k_c2 = 0.4
    x_c2 = solve_rest(I3, k_c2)
    H_c2 = hessian_H(I3, k_c2, x_c2)
    Hinv_c2 = np.linalg.inv(H_c2)
    a1 = np.array([0.0, 1.0, 2.0])
    r_c_val = 0.5 * k_c2 * k_c2 * float(a1 @ Hinv_c2 @ a1)
    r_vec_c2 = np.array([0.5 * k_c2 * k_c2 * float(I3[i] @ Hinv_c2 @ I3[i]) for i in range(3)])
    dm_c2 = Hinv_c2 @ r_vec_c2  # H^{-1} r

    # Analytical universal scaling master curve G(alpha) = Psi(alpha) / (alpha^2 r(a1))
    # where Phi(alpha) = min_{y >= 0} (E(y) + k alpha a1.y) - E(x), Psi(alpha) = k alpha (a1.x) - Phi(alpha).
    E_x0 = energy_E(I3, k_c2, x_c2)
    a1_dot_x = float(np.dot(a1, x_c2))
    alpha_grid = [0.05, 0.1, 0.2, 0.35, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0, 8.0, 10.0]
    master_curve = []
    for alpha in alpha_grid:
        # Minimizer satisfies log(y_i) + k (I y)_i + k alpha a1_i = 0
        y = x_c2.copy()
        for _ in range(5000):
            res = np.log(y) + k_c2 * (I3 @ y) + k_c2 * alpha * a1
            if np.max(np.abs(res)) < 1e-14:
                break
            Ht = np.diag(1.0 / y) + k_c2 * I3
            step = np.linalg.solve(Ht, -res)
            s_a = 1.0
            while np.any(y + s_a * step <= 0.0):
                s_a *= 0.5
            y = y + s_a * step
        Phi = energy_E(I3, k_c2, y) + k_c2 * alpha * float(np.dot(a1, y)) - E_x0
        Psi = k_c2 * alpha * a1_dot_x - Phi
        G_val = Psi / (alpha * alpha * r_c_val)
        master_curve.append({
            "alpha": alpha,
            "Phi": Phi,
            "Psi": Psi,
            "G_master": G_val,
            "asymp_large_alpha": (k_c2 * a1_dot_x) / (r_c_val * alpha),
        })

    # Exact finite-N crossover along c_j = A^j B (row (1, j, 2j-1)) for N in {10, 20, 40, 80}
    crossover_by_N = {}
    exact_test_summary = {}
    for N in (10, 20, 40, 80):
        # Choose j values spanning j/N from ~0.05 to 10
        j_set = sorted(set(
            [1, 2, 3, 5, 8, 12, 20, 30, 50, 80, 120, 200, 1000, 4000]
            + [max(1, int(round(alpha * N))) for alpha in (0.1, 0.25, 0.5, 1.0, 1.5, 2.0, 3.0, 5.0, 8.0)]
        ))
        probe_list = [a1] + [np.array([1.0, float(j), float(2 * j - 1)]) for j in j_set]
        res = exact_gibbs_I3_analytic_n2(k_c2, N, probe_list)
        assert res["rel_tail_bound"] < 1e-13
        p_c = res["probes"][0]
        F_c = p_c["F"]
        R_c = p_c["R"]
        EX_c = p_c["EX"]
        logZ = res["logZ"]
        F_ceil_exact = logZ - N * math.exp(-k_c2 / N)
        pts = []
        for idx, j in enumerate(j_set):
            pj = res["probes"][idx + 1]
            aj = np.array([1.0, float(j), float(2 * j - 1)])
            rj = 0.5 * k_c2 * k_c2 * float(aj @ Hinv_c2 @ aj)
            delta1_j = rj - k_c2 * float(np.dot(aj, dm_c2))
            # Exact hyperbolic length of c_j = A^j B:
            # Using analytic asymptotics/matrix trace without overflow for j up to 640:
            # tr(A^j B) = 2 cosh(j*ell_A/2) cosh(ell_B/2), so ell_j = 2 arccosh(cosh(j*ell_A/2)*cosh(ell_B/2))
            log_half_tr = 0.5 * j * ell_A + math.log(0.5 * (1.0 + math.exp(-j * ell_A)) * math.cosh(0.5 * ell_B))
            # arccosh(e^u) = u + log(1 + sqrt(1 - e^{-2u}))
            u = log_half_tr
            ell_j = 2.0 * (u + math.log(1.0 + math.sqrt(max(0.0, 1.0 - math.exp(-2.0 * u)))))
            t_j = ell_c / ell_j
            pts.append({
                "j": j,
                "j_over_N": j / float(N),
                "t_j": t_j,
                "F_j": pj["F"],
                "F_j_over_logZ": pj["F"] / logZ,
                "t_j_F_j": t_j * pj["F"],
                "t_j_R_j": t_j * pj["R"],
                "t_j_R_j_minus_R_c": t_j * pj["R"] - R_c,
                "r_j": rj,
                "t_j2_r_j": (t_j ** 2) * rj,
                "t_j2_delta1_j": (t_j ** 2) * delta1_j,
                "NR_j_over_r_j": pj["NR"] / rj,
                "Linf_p_lower_bound": rj / ell_j,
            })
        crossover_by_N[f"N_{N}"] = pts
        # Also verify non-constancy of F_N on the 3 catalogue curves (rules out constant offset beta!)
        res_cat = exact_gibbs_I3_analytic_n2(k_c2, N, [I3[0], I3[1], I3[2]])
        exact_test_summary[f"N_{N}"] = {
            "logZ": logZ,
            "F_ceil_exact_logZ_minus_N_exp_minus_k_over_N": F_ceil_exact,
            "F_c_species1": F_c,
            "F_species2": res_cat["probes"][1]["F"],
            "F_max_at_jmax": pts[-1]["F_j"],
            "F_max_minus_F_ceil": pts[-1]["F_j"] - F_ceil_exact,
            "R_c": R_c,
            "EX_c": EX_c,
            "t_j_R_j_minus_R_c_at_jmax": pts[-1]["t_j_R_j_minus_R_c"],
            "gap_err_vs_Fc": abs(pts[-1]["t_j_R_j_minus_R_c"] - F_c),
        }

    # C3. Section 6 singular counterexample:
    # mu = 0 with prob 1 - eps^2, mu = L / eps with prob eps^2
    # Exact R_eps(c) = eps * ell(c) + log(1 - eps^2 * (1 - exp(-ell(c)/eps)))
    singular_rows = []
    for eps in (0.2, 0.1, 0.05, 0.01, 0.001):
        F_c = -math.log(1.0 - eps * eps * (1.0 - math.exp(-ell_c / eps)))
        R_c_s = eps * ell_c - F_c
        # Along c_j with ell_j -> inf: F_j -> -log(1 - eps^2), so t_j F_j -> 0 and t_j R_j -> eps * ell_c > R_c_s!
        ell_big = 200.0 * ell_c
        t_big = ell_c / ell_big
        F_big = -math.log(1.0 - eps * eps * (1.0 - math.exp(-ell_big / eps)))
        R_big = eps * ell_big - F_big
        singular_rows.append({
            "eps": eps,
            "R_c_over_eps": R_c_s / eps,
            "ell_c": ell_c,
            "first_coeff_err": abs(R_c_s / eps - ell_c),
            "F_c_positive": F_c,
            "t_big_R_big_minus_R_c": t_big * R_big - R_c_s,
            "exact_gap_vs_Fc": abs((t_big * R_big - R_c_s) - F_c),
        })

    return {
        "surface": {
            "ell_A": ell_A,
            "ell_B": ell_B,
            "tr_commutator": tr_comm,
            "ell_boundary": ell_boundary,
            "I_geom_verified": I_geom,
        },
        "simple_approx_c_eq_A": {
            "ell_c": ell_c,
            "row_c": row_c,
            "period_c": per_c,
            "sequence": simple_seq,
        },
        "nonsimple_approx_w_eq_ABBab": {
            "word": w_ns,
            "self_int_Bonahon": self_int_ns,
            "ell_w": ell_ns,
            "row_w": row_ns,
            "period_w": per_ns,
            "sequence": nonsimple_seq,
        },
        "crossover_k04": {
            "r_c": r_c_val,
            "master_curve": master_curve,
            "exact_test_summary": exact_test_summary,
            "by_N": crossover_by_N,
        },
        "singular_counterexample": singular_rows,
    }


# ---------------------------------------------------------------------------
# 6. Part D: Section 7 infinite-list boundary (z_c = 1 no-go vs beta > 1)
# ---------------------------------------------------------------------------

def run_part_d() -> dict:
    """Contrast divergent equal-activity singleton sum (Section 7 no-go) with convergent
    length-damped bare activity z_c = exp(-beta * ell(c)) on a closed hyperbolic surface
    using the Prime Geodesic Theorem pi(L) ~ e^L / L (h_top = 1).
    """
    # Explicit partial sums over primitive lengths modeled by exact Schottky spectrum up to word length 10
    ell_A, ell_B = 2.4, 2.8
    A = np.array([[math.exp(0.5 * ell_A), 0.0], [0.0, math.exp(-0.5 * ell_A)]])
    a_inv = np.array([[math.exp(-0.5 * ell_A), 0.0], [0.0, math.exp(0.5 * ell_A)]])
    chB, shB = math.cosh(0.5 * ell_B), math.sinh(0.5 * ell_B)
    B = np.array([[chB, shB], [shB, chB]])
    b_inv = np.array([[chB, -shB], [-shB, chB]])
    gens = {"A": A, "a": a_inv, "B": B, "b": b_inv}
    inv_map = {"A": "a", "a": "A", "B": "b", "b": "B"}

    # Enumerate distinct unoriented primitive cyclically reduced words up to length 8
    seen: set[str] = set()
    prim_lengths: list[float] = []

    def canonical_unoriented(w: str) -> str:
        L = len(w)
        rots = [w[i:] + w[:i] for i in range(L)]
        w_inv = "".join(inv_map[ch] for ch in reversed(w))
        rots += [w_inv[i:] + w_inv[:i] for i in range(L)]
        return min(rots)

    def is_primitive_word(w: str) -> bool:
        L = len(w)
        for d in range(1, L):
            if L % d == 0 and w[:d] * (L // d) == w:
                return False
        return True

    def dfs(w: str, M: np.ndarray, max_len: int) -> None:
        if len(w) >= 1 and w[0] != inv_map[w[-1]]:
            if is_primitive_word(w):
                canon = canonical_unoriented(w)
                if canon not in seen:
                    seen.add(canon)
                    tr = abs(float(np.trace(M)))
                    prim_lengths.append(2.0 * math.acosh(0.5 * tr))
        if len(w) == max_len:
            return
        for ch in ("A", "a", "B", "b"):
            if w and inv_map[w[-1]] == ch:
                continue
            dfs(w + ch, M @ gens[ch], max_len)

    dfs("", np.eye(2), 8)
    prim_lengths.sort()
    # On this Schottky handle (delta < 1), check partial singleton sums Z_1(L) = sum_{ell <= L} exp(-beta * ell)
    # and compare beta = 0 (Section 7 equal activity: diverges linearly with count!) vs beta = 1.2 (convergent).
    cutoffs = [4.0, 6.0, 8.0, 10.0, 12.0, 14.0]
    rows = []
    for L in cutoffs:
        sub = [ell for ell in prim_lengths if ell <= L]
        rows.append({
            "L_max": L,
            "count_primitives_beta0": len(sub),
            "sum_beta_0.5": float(sum(math.exp(-0.5 * ell) for ell in sub)),
            "sum_beta_1.2": float(sum(math.exp(-1.2 * ell) for ell in sub)),
            "sum_beta_1.5": float(sum(math.exp(-1.5 * ell) for ell in sub)),
        })
    return {
        "total_enumerated_primitives_len_le_8": len(prim_lengths),
        "shortest_length": prim_lengths[0],
        "cutoff_sums": rows,
        "closed_surface_critical_beta": 1.0,
    }


# ---------------------------------------------------------------------------
# 7. Plate-data/1 JSON generators (validated against origin/main plate.py)
# ---------------------------------------------------------------------------

def write_plates(part_b: dict, part_c: dict) -> list[str]:
    script_ref = "relays/m156_hostile_crossing_source/m156_hostile_crossing_source.py"
    report_ref = "relays/m156_hostile_crossing_source/FINDINGS_M156.md"
    src = {"seat": "agy-exp", "script": script_ref, "report": report_ref}

    # Plate 1: Section 5 O(1/N) convergence across couplings (inside & outside bound) and non-simple self_term
    p1_series = []
    for key, name in (("k_0.2", "I3 k=0.2 (inside k*d_max<1)"),
                      ("k_0.4", "I3 k=0.4 (between 1/3 and 1/2)"),
                      ("k_1.0", "I3 k=1.0 (beyond global convexity)")):
        pts = [[r["N"], r["max_rel_err_NR"]] for r in part_b["sec5_I3"][key]["rows"]]
        p1_series.append({"name": name, "points": pts})
    for key, name in (("self_false", "Non-simple (2,2;2,0) k=0.5, no self"),
                      ("self_true", "Non-simple (2,2;2,0) k=0.5, with self")):
        pts = [[r["N"], r["max_rel_err_NR"]] for r in part_b["sec5_nonsimple"]["I_fig8_simple"][key]]
        p1_series.append({"name": name, "points": pts})

    plate1 = {
        "format": "plate-data/1",
        "source": src,
        "x": {"label": "Scale parameter N"},
        "y": {"label": "Max relative error |N R_N(a)/r(a) - 1|"},
        "series": p1_series,
        "note": "M156 Section 5 convergence: max relative error |N R_N(a)/r(a) - 1| decays as O(1/N) across all unique-minimum H > 0 regimes, inside and outside the displayed bound k*max_i sum_j I_ij < 1, and under both self-energy conventions.",
    }

    # Plate 2: Section 5 phase-boundary breakdown on I_2 = [[0,1],[1,0]] (pitchfork at k_c = e)
    p2_series = []
    for key, name in (("sub_1.5", "I2 k=1.5 (unique min, plateaus to r)"),
                      ("near_2.5", "I2 k=2.5 (near pitchfork, large r)"),
                      ("crit_e", "I2 k=e (zero mode, diverges ~ N^1/2)"),
                      ("super_3.5", "I2 k=3.5 (two minima, diverges ~ N)")):
        pts = [[r["N"], r["NR"]] for r in part_b["bifurcation_I2"][key]["rows"]]
        p2_series.append({"name": name, "points": pts})
    p2_series.append({
        "name": "I3 k=1.0 (unique min, plateaus to r)",
        "points": [[r["N"], r["NR_probes"][0]] for r in part_b["sec5_I3"]["k_1.0"]["rows"]],
    })

    plate2 = {
        "format": "plate-data/1",
        "source": src,
        "x": {"label": "Scale parameter N"},
        "y": {"label": "Scaled cumulant excess N R_N(a_1)"},
        "series": p2_series,
        "note": "M156 Section 5 breakdown map on I2 = [[0,1],[1,0]] across pitchfork k_c = e: unique minimum plateaus to r(a_1), zero mode diverges as N^(1/2), and competing minima diverge linearly as N.",
    }

    # Plate 3: Section 6 order-of-limits non-commutativity collapse N R_N(c_j)/r(c_j) vs j/N
    p3_series = [
        {
            "name": "Saddle-shift master curve G(j/N)",
            "points": [[m["alpha"], m["G_master"]] for m in part_c["crossover_k04"]["master_curve"]],
        }
    ]
    for N in (10, 20, 40, 80):
        pts = [[pt["j_over_N"], pt["NR_j_over_r_j"]]
               for pt in part_c["crossover_k04"]["by_N"][f"N_{N}"]
               if 0.04 <= pt["j_over_N"] <= 10.5]
        p3_series.append({"name": f"Exact lattice sum N={N}", "points": pts})

    plate3 = {
        "format": "plate-data/1",
        "source": src,
        "x": {"label": "Rescaled primitive index alpha = j / N"},
        "y": {"label": "Ratio N R_N(c_j) / r(c_j)"},
        "series": p3_series,
        "note": "M156 Section 6 non-commutativity crossover along simple primitives c_j = A^j B on I3 (k=0.4): N R_N(c_j)/r(c_j) collapses onto the universal saddle-shift curve G(j/N), confirming Section 5 holds for j << N and turns affine-linear (~N/j) for j >> N.",
    }

    paths = []
    for fname, obj in (
        ("plate_m156_sec5_convergence.json", plate1),
        ("plate_m156_sec5_bifurcation.json", plate2),
        ("plate_m156_sec6_crossover.json", plate3),
    ):
        p = OUT_DIR / fname
        p.write_text(json.dumps(obj, indent=2) + "\n")
        paths.append(str(p))
    return paths


def main() -> None:
    part_a = run_part_a()
    part_b = run_part_b()
    part_c = run_part_c()
    part_d = run_part_d()

    results = {
        "card": "M156",
        "target": "origin/audit/physical-bridge-2026-09-05:relays/claims/physical_crossing_source/PROOF.md",
        "row": 2482,
        "part_a_sections_2_to_4": part_a,
        "part_b_section_5": part_b,
        "part_c_section_6": part_c,
        "part_d_section_7": part_d,
    }
    res_path = OUT_DIR / "results_m156.json"
    res_path.write_text(json.dumps(results, indent=2) + "\n")
    plates = write_plates(part_b, part_c)

    # Concise stdout summary
    print("=== M156 HOSTILE AUDIT COMPLETE ===")
    print("Part A tilted negative mixed cov:", part_a["tilted_negative_mixed_cov"])
    print("Part A integral R err:", part_a["integral_R_identity"]["abs_diff"])
    print("Part A small-k self_term shift ratio:", part_a["small_k_self_term_order_shift"]["ratio_with_self_to_prediction"])
    print("Part B 3D brute-force crosscheck errs:", part_b["brute_force_3d_crosscheck_N10"])
    for k_key, blk in part_b["sec5_I3"].items():
        r_last = blk["rows"][-1]
        print(f"Part B I3 {k_key}: N=320 max_rel_err_NR={r_last['max_rel_err_NR']:.3e}, "
              f"max_abs_err_Ndm={r_last['max_abs_err_Ndm']:.3e}, saddle_id_err={blk['saddle_identity_err']:.2e}")
    for ns_name, blk in part_b["sec5_nonsimple"].items():
        rf = blk["self_false"][-1]
        rt = blk["self_true"][-1]
        print(f"Part B {ns_name} N=400: self=F err_NR={rf['max_rel_err_NR']:.3e} err_Ndm={rf['max_abs_err_Ndm']:.3e} | "
              f"self=T err_NR={rt['max_rel_err_NR']:.3e} err_Ndm={rt['max_abs_err_Ndm']:.3e}")
    for b_key, blk in part_b["bifurcation_I2"].items():
        r0, r1 = blk["rows"][0], blk["rows"][-1]
        print(f"Part B I2 {b_key} (k={blk['k']:.4f}, H_min={blk['H_sym_min_eig']:.4f}): "
              f"N=20 NR={r0['NR']:.4f} -> N=400 NR={r1['NR']:.4f} (NR/sqrtN={r1['NR_over_sqrtN']:.4f}, NR/N={r1['NR_over_N']:.4f})")
    print("Part B I3 metastable k=5 ratios NR/r:", [(r["N"], round(r["ratio_NR_over_r"], 4)) for r in part_b["I3_metastable_k5"]])
    print("Part C simple seq j=64 row_err, period_err:",
          part_c["simple_approx_c_eq_A"]["sequence"][-1]["row_max_err"],
          part_c["simple_approx_c_eq_A"]["sequence"][-1]["period_abs_err"])
    print("Part C nonsimple seq j=24 self_int, row_err, period_err:",
          part_c["nonsimple_approx_w_eq_ABBab"]["self_int_Bonahon"],
          part_c["nonsimple_approx_w_eq_ABBab"]["sequence"][-1]["row_max_err"],
          part_c["nonsimple_approx_w_eq_ABBab"]["sequence"][-1]["period_abs_err"])
    print("Part C exact test N=80 gap_err_vs_Fc:", part_c["crossover_k04"]["exact_test_summary"]["N_80"]["gap_err_vs_Fc"])
    print("Part C singular eps=0.001 err:", part_c["singular_counterexample"][-1]["first_coeff_err"],
          part_c["singular_counterexample"][-1]["exact_gap_vs_Fc"])
    print("Wrote:", res_path, "and", len(plates), "plates")


if __name__ == "__main__":
    main()
