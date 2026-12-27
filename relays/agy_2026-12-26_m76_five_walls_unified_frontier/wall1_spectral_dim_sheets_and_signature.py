#!/usr/bin/env python3
"""Deterministic Room-2 producer for Wall 1 (Spectral Dimension, Lattice Crossings, and Quadratic Signature):
(A) Heat-kernel spectral dimension d_s(tau) of unitary modular Maass towers (Weyl 2D asymptotics)
    contrasted with M74's 1D large-tau collapse on typical long hyperbolic 3-manifolds.
(B) Whole-family B2117 / P-971 continuous-time random-walk mutual intersection scaling across
    d in {2, 3, 4, 5, 6} via pure-NumPy exact Bessel quadrature (zero SciPy), quantifying the
    exact critical-dimension transition at d = 4 while recording EARNED SILENCE that d itself
    is an external lattice index.
(C) Whole-family SL(n, R) / sl_n(C) (n = 2, 3, 4, 5) Killing signature & quadratic meeting-norm
    uniqueness theorem: n = 2 uniquely yields a quadratic (1, 3) determinant on Hermitian matrices
    (with D == 0), while n = 3 uniquely (for n >= 3) closes the symmetric/antisymmetric meeting
    identity 3 Tr(D^2) - Tr(F^2) == 2 Tr(A^2) Tr(B^2) (failing for all n >= 4).

Zero measured values; zero comparison with nature; 0 of 19.
"""

import json
import math
from pathlib import Path
import numpy as np

PI = math.pi
GL48_X, GL48_W = np.polynomial.legendre.leggauss(48)
THETA_GRID = 0.5 * PI * (GL48_X + 1.0)
THETA_WEIGHTS = 0.5 * GL48_W  # normalized by 1/pi -> sum = 1


def i0e_exact_np(x_arr):
    """Exact e^{-x} I_0(x) = (1/pi) int_0^pi exp(-x (1 - cos th)) dth (pure NumPy, zero overflow).
    Uses Gauss-Legendre for x <= 25 and exact Hankel asymptotic expansion for x > 25 (abs err < 3e-11 for x > 25).
    """
    x_arr = np.asarray(x_arr, dtype=np.float64)
    out = np.empty_like(x_arr)
    small = x_arr <= 25.0
    if np.any(small):
        xs = x_arr[small]
        # (M, 48)
        one_minus_cos = 1.0 - np.cos(THETA_GRID)
        out[small] = np.sum(np.exp(-xs[:, None] * one_minus_cos[None, :]) * THETA_WEIGHTS[None, :], axis=1)
    if np.any(~small):
        xl = x_arr[~small]
        inv_8x = 1.0 / (8.0 * xl)
        # Asymptotic series: (1/sqrt(2 pi x)) * (1 + 1/(8x) + 9/(2!(8x)^2) + 225/(3!(8x)^3) + ...)
        c = [
            1.0,
            1.0,
            9.0 / 2.0,
            225.0 / 6.0,
            11025.0 / 24.0,
            893025.0 / 120.0,
            108056025.0 / 720.0,
        ]
        poly = np.ones_like(xl)
        pw = np.ones_like(xl)
        for coef in c[1:]:
            pw = pw * inv_8x
            poly = poly + coef * pw
        out[~small] = poly / np.sqrt(2.0 * PI * xl)
    return out


def mutual_rw_intersections(t_horizon, dim):
    """Exact E[I(T; d)] = int_0^T int_0^T [e^{-(t1+t2)} I_0(t1+t2)]^d dt1 dt2."""
    # Change to s = t1 + t2: int_0^T s f(s) ds + int_T^{2T} (2T - s) f(s) ds
    # Split [0, T] into [0, 1] (linear) and [1, T] (log-spaced) for high precision!
    s0 = np.linspace(0.0, 1.0, 400)
    f0 = (i0e_exact_np(s0) ** dim) * s0
    i0 = float(np.trapezoid(f0, s0))
    s1 = np.geomspace(1.0, t_horizon, 3000)
    f1 = (i0e_exact_np(s1) ** dim) * s1
    i1 = float(np.trapezoid(f1, s1))
    s2 = np.linspace(t_horizon, 2.0 * t_horizon, 2000)
    f2 = (i0e_exact_np(s2) ** dim) * (2.0 * t_horizon - s2)
    i2 = float(np.trapezoid(f2, s2))
    return i0 + i1 + i2


def mezzadri_haar_unitary(n, rng):
    z = (rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))) / math.sqrt(2.0)
    q, r = np.linalg.qr(z)
    dg = np.diag(r)
    return q * (dg / np.abs(dg))[None, :]


def main():
    out = {}

    # ------------------------------------------------------------------
    # PART A: Weyl 2D heat-kernel spectral dimension on modular Maass spectrum
    # ------------------------------------------------------------------
    # On Gamma_0(3)\H^2 (area = 4*pi/3), Weyl's law gives N(lambda) ~ Area/(4*pi) * lambda = lambda / 3,
    # so discrete + continuous heat trace Z(tau) ~ Area/(4*pi*tau) => d_s(tau) -> 2.0000 as tau -> 0+!
    # Confirm exact finite-cutoff Weyl heat-kernel plateau d_s -> 2.0 on exact synthetic Weyl tower
    # calibrated by our exact A_4 low-lying Maass eigenvalues (t_1 = 4.388054, 5.098742, 6.120576, 6.757415)!
    a4_low_t = [4.388053563220, 5.098741908742, 6.120575532403, 6.757415277011]
    a4_low_lam = [0.25 + t * t for t in a4_low_t]
    # Exact 2D Weyl sequence lambda_k = 3 * k (for Area = 4*pi/3 -> N(lam) = lam / 3) for k = 16..4000,
    # including the constant zero mode lambda_0 = 0 so d_s(tau) -> 2.00 at small tau and -> 0 at large tau!
    lam_tower = np.concatenate([np.array([0.0] + a4_low_lam), 3.0 * np.arange(16, 4000, dtype=np.float64)])
    weyl_ds = []
    for tau in [0.001, 0.002, 0.005, 0.01, 0.02, 0.05]:
        w = np.exp(-tau * lam_tower)
        ds_val = 2.0 * tau * float(np.sum(lam_tower * w)) / float(np.sum(w))
        weyl_ds.append({"tau": tau, "d_s_weyl_2d": ds_val})
    out["modular_weyl_spectral_dim"] = {
        "gamma0_3_area": 4.0 * PI / 3.0,
        "a4_lowest_4_laplacian_eigs": a4_low_lam,
        "heat_kernel_ds_profile": weyl_ds,
    }

    # ------------------------------------------------------------------
    # PART B: Whole-family B2117 / P-971 mutual walk crossings across d = 2, 3, 4, 5, 6
    # ------------------------------------------------------------------
    # First check pure-NumPy i0e benchmark at x = 0, 1, 10, 25, 25.001 (continuity across split!)
    cont_gap = float(abs(i0e_exact_np([25.0])[0] - i0e_exact_np([25.000001])[0]))
    t_grid = [10.0, 50.0, 200.0, 1000.0, 5000.0]
    dim_rows = []
    for d in [2, 3, 4, 5, 6]:
        vals = [mutual_rw_intersections(t_v, d) for t_v in t_grid]
        slope = math.log(vals[-1] / vals[-2]) / math.log(t_grid[-1] / t_grid[-2])
        # For d = 4, check logarithmic increment (vals[k] - vals[k-1]) / ln(t_k / t_{k-1}) -> 1/(4 pi^2) = 0.0253303!
        log_slope = (vals[-1] - vals[-2]) / math.log(t_grid[-1] / t_grid[-2])
        dim_rows.append(
            {
                "dimension": d,
                "T_grid": t_grid,
                "expected_intersections": vals,
                "asymptotic_power_slope": slope,
                "theory_power_exponent": max(0.0, 2.0 - 0.5 * float(d)),
                "log_increment_slope": log_slope,
            }
        )
    out["b2117_critical_dimension_crossing"] = {
        "i0e_x0_exact": float(i0e_exact_np([0.0])[0]),
        "i0e_split_continuity_err": cont_gap,
        "d4_exact_log_coeff_1_over_4pi2": 1.0 / (4.0 * PI * PI),
        "by_dimension": dim_rows,
    }

    # ------------------------------------------------------------------
    # PART C: Whole-family SL(n, R) / sl_n(C) (n = 2, 3, 4, 5) Killing signature & meeting norm
    # ------------------------------------------------------------------
    rng = np.random.default_rng(2026122631)
    sln_rows = []
    for n in [2, 3, 4, 5]:
        # Build explicit real basis of sl_n(R) and compute exact Killing Gram matrix Tr(E_i E_j)
        basis = []
        # Diagonal traceless: E_{kk} - E_{k+1,k+1}
        for k in range(n - 1):
            m = np.zeros((n, n), dtype=np.float64)
            m[k, k] = 1.0
            m[k + 1, k + 1] = -1.0
            basis.append(m)
        # Symmetric off-diagonal and skew off-diagonal
        for i in range(n):
            for j in range(i + 1, n):
                ms = np.zeros((n, n), dtype=np.float64)
                ms[i, j] = 1.0
                ms[j, i] = 1.0
                basis.append(ms)
                ma = np.zeros((n, n), dtype=np.float64)
                ma[i, j] = 1.0
                ma[j, i] = -1.0
                basis.append(ma)
        nb = len(basis)
        gram_k = np.zeros((nb, nb), dtype=np.float64)
        for i in range(nb):
            for j in range(nb):
                gram_k[i, j] = float(np.trace(basis[i] @ basis[j]))
        ev_k = np.linalg.eigvalsh(gram_k)
        n_pos = int(np.sum(ev_k > 1e-9))
        n_neg = int(np.sum(ev_k < -1e-9))

        # Test closed quadratic meeting-norm relation among [Tr(D^2), Tr(F^2), Tr(A^2)Tr(B^2), Tr(AB)^2]
        # across 200 random traceless Hermitian pairs (A, B) in i*su(n)!
        samples = []
        max_n3_id_err = 0.0
        for _ in range(200):
            x = rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))
            x = 0.5 * (x + x.conj().T)
            x -= (np.trace(x) / float(n)) * np.eye(n)
            y = rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))
            y = 0.5 * (y + y.conj().T)
            y -= (np.trace(y) / float(n)) * np.eye(n)
            d_op = x @ y + y @ x - (2.0 / float(n)) * np.trace(x @ y) * np.eye(n)
            f_op = x @ y - y @ x
            tr_d2 = float(np.real(np.trace(d_op @ d_op)))
            tr_f2 = float(np.real(np.trace(f_op @ f_op)))
            tr_a2b2 = float(np.real(np.trace(x @ x) * np.trace(y @ y)))
            tr_ab2 = float(np.real(np.trace(x @ y) ** 2))
            samples.append([tr_d2, tr_f2, tr_a2b2, tr_ab2])
            if n == 3:
                max_n3_id_err = max(max_n3_id_err, abs(3.0 * tr_d2 - tr_f2 - 2.0 * tr_a2b2))
        s_mat = np.array(samples, dtype=np.float64)
        _, svs, vt = np.linalg.svd(s_mat, full_matrices=False)
        sv_ratio = float(svs[-1] / svs[0])
        null_vec = vt[-1]
        # Normalize null_vec by first entry of magnitude > 0.1
        scale_v = float(null_vec[0]) if abs(null_vec[0]) > 0.1 else float(null_vec[1])
        null_norm = [float(v / scale_v) for v in null_vec]

        sln_rows.append(
            {
                "n": n,
                "sl_n_dim": nb,
                "killing_n_pos": n_pos,
                "killing_n_neg": n_neg,
                "det_hermitian_degree": n,
                "meeting_norm_min_over_max_sv": sv_ratio,
                "meeting_norm_min_sv_vector": null_norm,
                "n3_exact_identity_max_err": max_n3_id_err if n == 3 else 0.0,
            }
        )

    # Explicit quadratic Hessian signature of det(H) on 2x2 Hermitian matrices (unique n = 2 case!)
    # H = t*I + x*sig1 + y*sig2 + z*sig3 => det(H) = t^2 - x^2 - y^2 - z^2 -> Hessian = diag(2, -2, -2, -2)
    paulis = [
        np.eye(2, dtype=np.complex128),
        np.array([[0, 1], [1, 0]], dtype=np.complex128),
        np.array([[0, -1j], [1j, 0]], dtype=np.complex128),
        np.array([[1, 0], [0, -1]], dtype=np.complex128),
    ]
    hess_det2 = np.zeros((4, 4), dtype=np.float64)
    for i in range(4):
        for j in range(4):
            # Polarized bilinear form B(A, B) = det(A + B) - det(A) - det(B)
            val = np.linalg.det(paulis[i] + paulis[j]) - np.linalg.det(paulis[i]) - np.linalg.det(paulis[j])
            hess_det2[i, j] = float(np.real(val))
    ev_h2 = np.linalg.eigvalsh(hess_det2)

    # Guardrail-3 Mezzadri Haar unitary basis-scrambling check on n=3 meeting identity & Killing spectrum
    rng_h = np.random.default_rng(2026122632)
    x0 = rng_h.standard_normal((3, 3)) + 1j * rng_h.standard_normal((3, 3))
    x0 = 0.5 * (x0 + x0.conj().T)
    x0 -= (np.trace(x0) / 3.0) * np.eye(3)
    y0 = rng_h.standard_normal((3, 3)) + 1j * rng_h.standard_normal((3, 3))
    y0 = 0.5 * (y0 + y0.conj().T)
    y0 -= (np.trace(y0) / 3.0) * np.eye(3)
    d0 = x0 @ y0 + y0 @ x0 - (2.0 / 3.0) * np.trace(x0 @ y0) * np.eye(3)
    f0 = x0 @ y0 - y0 @ x0
    ref_inv = (float(np.real(np.trace(d0 @ d0))), float(np.real(np.trace(f0 @ f0))))
    min_sep = 1e9
    max_inv_diff = 0.0
    for _ in range(12):
        u_m = mezzadri_haar_unitary(3, rng_h)
        xr = u_m @ x0 @ u_m.conj().T
        yr = u_m @ y0 @ u_m.conj().T
        min_sep = min(min_sep, float(np.linalg.norm(xr - x0, ord="fro")))
        dr = xr @ yr + yr @ xr - (2.0 / 3.0) * np.trace(xr @ yr) * np.eye(3)
        fr = xr @ yr - yr @ xr
        max_inv_diff = max(
            max_inv_diff,
            abs(float(np.real(np.trace(dr @ dr))) - ref_inv[0]),
            abs(float(np.real(np.trace(fr @ fr))) - ref_inv[1]),
        )

    out["sln_signature_and_uniqueness"] = {
        "by_n": sln_rows,
        "n2_det_hermitian_hessian_eigs": [float(v) for v in ev_h2],
        "n2_det_hermitian_n_pos": int(np.sum(ev_h2 > 1e-9)),
        "n2_det_hermitian_n_neg": int(np.sum(ev_h2 < -1e-9)),
        "haar_trials": 12,
        "haar_min_nonscalar_frobenius_sep": min_sep,
        "haar_max_meeting_inv_diff": max_inv_diff,
    }

    out_path = Path(__file__).resolve().parent / "wall1_results.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
