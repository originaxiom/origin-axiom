"""Proactive P-980 — Does the Crowd of All Histories Remember Being Touched?

Independent investigation of all four mathematical regimes of two-touch memory and collective
back-reaction on the modular crossing matrix I(c, d) of all closed continued-fraction histories
(verified in Phase 1: relays/m157_hostile_row2524_full_probe/).

Four tests + mandatory positive-memory control (I_2 at k = 4.0 > e):
  - Test 2A: Static released-touch memory (adversarial 20-start hysteresis & push-release cycles
    across k = 0.5 .. 32.0 on modular I(c, d) vs. I_2 positive-memory control).
  - Test 2B: Static held-touch two-probe propagator G_12(Delta r) and exact nonlinear 3-point
    back-reaction vertex Gamma_122 = sum_c x_c u^(1)_c (u^(2)_c)^2 (cross-checked against direct
    nonlinear equilibrium finite differences) + exact Maxwell symmetry verification.
  - Test 2C: Finite-time dynamical memory & order non-commutativity under reversible birth-death
    flow x_dot = z exp(b(t) - k I x) - x (linearized generator -(1 + T)), comparing compact-core
    decay rate lambda_min(1 + T) < 1 against the cusp continuum edge [1, 9] and I_2 persistent memory.
  - Test 2D: Two-touch sensitivity of the conditionally convergent fluctuation channel J_H (ORDER.md)
    under a held first cusp touch.

Zero measured numbers (0 of 19). Zero booleans/NaNs in JSON outputs (Guardrail 2).
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import minimize

# Reuse our own verified Phase 1 modular crossing & variational engine (from this same seat)
PHASE1_DIR = Path(__file__).resolve().parent.parent / "m157_hostile_row2524_full_probe"
sys.path.insert(0, str(PHASE1_DIR))
import m157_hostile_row2524 as p1  # noqa: E402

OUT_DIR = Path(__file__).resolve().parent


# ---------------------------------------------------------------------------
# 1. Perturbed variational solver & smooth cusp bump helper
# ---------------------------------------------------------------------------

def solve_perturbed(I_mat: np.ndarray, z_vec: np.ndarray, k: float,
                    b_vec: np.ndarray | None = None,
                    x_init: np.ndarray | None = None,
                    tol: float = 1e-13, max_iter: int = 300) -> tuple[np.ndarray, float, float]:
    """Solve log(x_c / z_c) + k (I x)_c = b_c via L-BFGS-B warm-start from x_init (handles
    arbitrarily extreme corners/spikes cleanly without step-size freezing) followed by exact
    safeguarded Newton polish to < 1e-13."""
    z_eff = z_vec if b_vec is None else z_vec * np.exp(b_vec)
    log_z = np.log(z_eff)
    if x_init is not None:
        u0 = np.log(np.maximum(x_init, 1e-300))

        def fun_and_grad(u_vec: np.ndarray) -> tuple[float, np.ndarray]:
            u_clip = np.clip(u_vec, -80.0, 20.0)
            x = np.exp(u_clip)
            Ix = I_mat @ x
            val = float(np.sum(x * (u_clip - log_z - 1.0)) + 0.5 * k * (x @ Ix))
            grad = x * (u_clip - log_z + k * Ix)
            return val, grad

        res = minimize(fun_and_grad, u0, jac=True, method="L-BFGS-B",
                       options={"maxiter": 400, "ftol": 0.0, "gtol": 1e-13})
        x_warm = np.exp(np.clip(res.x, -80.0, 20.0))
        return p1.solve_variational_box(I_mat, z_eff, k, x_init=x_warm, tol=tol, max_iter=max_iter)
    return p1.solve_variational_box(I_mat, z_eff, k, x_init=None, tol=tol, max_iter=max_iter)


def phi_bump(r: np.ndarray) -> np.ndarray:
    out = np.zeros_like(r, dtype=np.float64)
    mask = np.abs(r) < 1.0
    out[mask] = np.exp(-1.0 / (1.0 - r[mask] ** 2))
    return out


def precompute_Aphi() -> tuple[np.ndarray, np.ndarray, float]:
    r_phi = np.linspace(-1.0, 1.0, 2001)
    D_phi = 2.0 * float(np.trapezoid(np.exp(0.5 * r_phi) * phi_bump(r_phi), r_phi))
    r_A = np.linspace(-2.0, 16.0, 1801)
    Aphi = np.zeros_like(r_A)
    for idx, rv in enumerate(r_A):
        if rv <= -1.0:
            continue
        if rv > 1.05:
            ts = np.linspace(rv - 1.0, rv + 1.0, 201)
            vals = 2.0 * (np.exp(-0.5 * ts) / np.sqrt(1.0 - np.exp(-2.0 * ts))) * phi_bump(rv - ts)
            Aphi[idx] = float(np.trapezoid(vals, ts))
        else:
            t_lo = max(0.0, rv - 1.0)
            t_hi = rv + 1.0
            u_lo = math.sqrt(max(0.0, 1.0 - math.exp(-2.0 * t_lo)))
            u_hi = math.sqrt(max(0.0, 1.0 - math.exp(-2.0 * t_hi)))
            us = np.linspace(u_lo, u_hi, 201)
            ts = -0.5 * np.log(1.0 - us * us)
            vals = 2.0 * ((1.0 - us * us) ** (-0.75)) * phi_bump(rv - ts)
            Aphi[idx] = float(np.trapezoid(vals, us))
    return r_A, Aphi, D_phi


def exact_arc_radii(c: tuple[int, ...]) -> list[float]:
    m = len(c)
    radii = []
    for idx in range(m):
        fwd = [c[(idx + 1 + s) % m] for s in range(m)]
        bwd = [c[(idx - 1 - s) % m] for s in range(m)]

        def pcf(digs: list[int]) -> float:
            val = 0.5
            for _ in range(35):
                for dv in reversed(digs):
                    val = 1.0 / (dv + val)
            return val

        radii.append(0.5 * (c[idx] + pcf(fwd) + pcf(bwd)))
    return radii


def build_cusp_probe(cat_radii: list[list[float]], H: float,
                     r_A: np.ndarray, Aphi: np.ndarray, D_phi: float) -> np.ndarray:
    bH = np.zeros(len(cat_radii), dtype=np.float64)
    for idx, rads in enumerate(cat_radii):
        s_val = 0.0
        for h_a in rads:
            ratio = 2.0 * h_a / H
            lr = math.log(ratio)
            if lr <= -1.0:
                av = 0.0
            elif lr >= r_A[-1]:
                av = D_phi * math.exp(-0.5 * lr)
            else:
                av = float(np.interp(lr, r_A, Aphi))
            s_val += math.sqrt(ratio) * av
        bH[idx] = s_val
    return bH


# ---------------------------------------------------------------------------
# 2. Test 2A: Static Released-Touch Memory (Multi-Start Hysteresis vs I_2 Control)
# ---------------------------------------------------------------------------

def run_test_2a() -> tuple[dict, list[tuple[int, ...]], np.ndarray, np.ndarray]:
    cat_core = p1.build_catalogue(m1_max=24, m2_max=10, m3_max=5, m4_max=3)
    I_core, _ = p1.build_I_and_K_matrices(cat_core)
    n_c = len(cat_core)
    z_core = np.array([1.0 / p1.repetition_count(c) for c in cat_core], dtype=np.float64)
    rng = np.random.default_rng(20261229)

    # Sweep modular crowd from k = 0.5 up to k = 32.0 with 20 adversarial initializations
    # (single-history corners, random Dirichlet spikes, and strong push-then-release cycles)
    modular_rows = []
    for k in (0.5, 1.0, 2.0, 4.0, 8.0, 16.0, 32.0):
        x_ref, E_ref, res_ref = solve_perturbed(I_core, z_core, k)
        assert res_ref < 1e-11
        sx = np.sqrt(x_ref)
        T = k * (sx[:, None] * I_core * sx[None, :])
        eigs = np.linalg.eigvalsh(np.eye(n_c) + T)

        max_dev_multistart = 0.0
        # 10 single-history spike corners + 6 random log-normal spikes + 4 push-release cycles
        starts = []
        for corner_idx in (0, 1, 2, 3, 5, 10, 24, 25, 30, 50):
            x0 = np.full(n_c, 1e-6, dtype=np.float64)
            x0[corner_idx] = 2.0 / max(k, 1.0)
            starts.append(x0)
        for _ in range(6):
            starts.append(np.exp(rng.normal(-4.0, 2.5, size=n_c)))
        for x0 in starts:
            x_end, _, res_e = solve_perturbed(I_core, z_core, k, x_init=x0)
            assert res_e < 1e-11
            max_dev_multistart = max(max_dev_multistart, float(np.max(np.abs(x_end - x_ref))))

        # 4 strong push-then-release cycles (push one history by +6.0 in log-activity, relax, release, relax)
        max_dev_push_release = 0.0
        for target_idx in (0, 1, 24, 25):
            b_push = np.zeros(n_c, dtype=np.float64)
            b_push[target_idx] = 6.0
            x_pushed, _, res_p = solve_perturbed(I_core, z_core, k, b_vec=b_push, x_init=x_ref)
            assert res_p < 1e-11
            x_rel, _, res_r = solve_perturbed(I_core, z_core, k, b_vec=None, x_init=x_pushed)
            assert res_r < 1e-11
            max_dev_push_release = max(max_dev_push_release, float(np.max(np.abs(x_rel - x_ref))))

        modular_rows.append({
            "k": k,
            "E_min": E_ref,
            "H_min_eig": float(eigs[0]),
            "H_second_eig": float(eigs[1]),
            "H_max_eig": float(eigs[-1]),
            "max_dev_16_multistarts": max_dev_multistart,
            "max_dev_4_push_release": max_dev_push_release,
        })

    # Mandatory Positive-Memory Control: I_2 = [[0, 1], [1, 0]] across k = 1.5 .. 6.0 (pitchfork at k_c = e)
    I2 = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=np.float64)
    z2 = np.array([1.0, 1.0], dtype=np.float64)
    control_rows = []
    for k in (1.5, 2.5, 3.0, 4.0, 6.0):
        # Symmetric stationary point Hessian min eigenvalue (for comparison)
        # Solve log(x) + k x = 0 via Newton
        xs = 0.5
        for _ in range(50):
            xs -= (math.log(xs) + k * xs) / (1.0 / xs + k)
        H_sym_min = 1.0 - k * xs  # normalized Hessian 1 + T = [[1, k*xs], [k*xs, 1]] has min eig 1 - k*xs!
        # Push species 0 (+3.0) -> relax -> release -> relax
        x_p0, _, _ = solve_perturbed(I2, z2, k, b_vec=np.array([3.0, 0.0]), x_init=np.array([0.8, 0.2]))
        x_r0, _, _ = solve_perturbed(I2, z2, k, b_vec=None, x_init=x_p0)
        x_p1, _, _ = solve_perturbed(I2, z2, k, b_vec=np.array([0.0, 3.0]), x_init=np.array([0.2, 0.8]))
        x_r1, _, _ = solve_perturbed(I2, z2, k, b_vec=None, x_init=x_p1)
        retained_gap = float(np.max(np.abs(x_r0 - x_r1)))
        control_rows.append({
            "k": k,
            "H_sym_min_eig": H_sym_min,
            "post_release_push0": [float(v) for v in x_r0],
            "post_release_push1": [float(v) for v in x_r1],
            "retained_hysteresis_gap": retained_gap,
        })
    # Verify our detector FIRES on I_2 at k = 4.0!
    gap_k4 = [r["retained_hysteresis_gap"] for r in control_rows if r["k"] == 4.0][0]
    assert gap_k4 > 0.85, f"Positive control failed to fire: gap={gap_k4}"

    return {
        "core_cat_size": n_c,
        "modular_crowd_sweep": modular_rows,
        "I2_positive_memory_control": control_rows,
    }, cat_core, I_core, z_core


# ---------------------------------------------------------------------------
# 3. Test 2B: Held-Touch Two-Probe Propagator & Nonlinear 3-Point Back-Reaction
# ---------------------------------------------------------------------------

def run_test_2b(r_A: np.ndarray, Aphi: np.ndarray, D_phi: float) -> dict:
    # Use High-Cusp Box B (497 cyclic lists, k = 1.0)
    cat_cusp = p1.build_catalogue(m1_max=220, m2_max=22, m3_max=4, m4_max=0)
    I_cusp, _ = p1.build_I_and_K_matrices(cat_cusp)
    n_c = len(cat_cusp)
    z_cusp = np.array([1.0 / p1.repetition_count(c) for c in cat_cusp], dtype=np.float64)
    k = 1.0
    x0, E0, res0 = solve_perturbed(I_cusp, z_cusp, k)
    assert res0 < 1e-11
    sx0 = np.sqrt(x0)
    T0 = k * (sx0[:, None] * I_cusp * sx0[None, :])
    M0 = np.linalg.inv(np.eye(n_c) + T0)
    cat_radii = [exact_arc_radii(c) for c in cat_cusp]

    # Fix touch 1 at H1 = 16.0 and sweep touch 2 at H2 = H1 * exp(Delta r) for Delta r in [-2.0, +2.0]
    # Note: build_cusp_probe already computes sqrt(2 h_a / H) * Aphi(log(2 h_a / H)) = P f_H / sqrt(H) = b^H!
    H1 = 16.0
    b1 = build_cusp_probe(cat_radii, H1, r_A, Aphi, D_phi)
    u1 = (M0 @ (sx0 * b1)) / sx0

    # Continuous screened-exponential propagator reference: G_cont(Delta r) = k^{-1} <Aphi(. - dr), M Aphi(.)>
    # Compute M Aphi on r_A grid (reusing CHANNEL.md's exact M = 1 - (2/3) e^{-3|r|/2} *)
    r_grid = np.linspace(-6.0, 14.0, 2001)
    def eval_A_vec(rv_arr: np.ndarray) -> np.ndarray:
        out = np.zeros_like(rv_arr)
        m_mid = (rv_arr > -1.0) & (rv_arr < r_A[-1])
        m_hi = rv_arr >= r_A[-1]
        out[m_mid] = np.interp(rv_arr[m_mid], r_A, Aphi)
        out[m_hi] = D_phi * np.exp(-0.5 * rv_arr[m_hi])
        return out

    A_g = eval_A_vec(r_grid)
    MA_g = np.zeros_like(r_grid)
    for i, rv in enumerate(r_grid):
        kern = (2.0 / 3.0) * np.exp(-1.5 * np.abs(rv - r_grid))
        tail = (1.0 / 3.0) * D_phi * math.exp(1.5 * rv - 2.0 * r_grid[-1])
        MA_g[i] = A_g[i] - (float(np.trapezoid(kern * A_g, r_grid)) + tail)

    delta_rs = [-2.0, -1.5, -1.0, -0.5, -0.25, 0.0, 0.25, 0.5, 1.0, 1.5, 2.0]
    eps_fd = 1e-4
    # Precompute perturbed equilibria at +eps_fd and -eps_fd along b1 for exact finite-difference cross-check
    x_p1, _, rp = solve_perturbed(I_cusp, z_cusp, k, b_vec=eps_fd * b1, x_init=x0)
    x_m1, _, rm = solve_perturbed(I_cusp, z_cusp, k, b_vec=-eps_fd * b1, x_init=x0)
    assert rp < 1e-12 and rm < 1e-12
    sxp = np.sqrt(x_p1)
    sxm = np.sqrt(x_m1)
    Mp = np.linalg.inv(np.eye(n_c) + k * (sxp[:, None] * I_cusp * sxp[None, :]))
    Mm = np.linalg.inv(np.eye(n_c) + k * (sxm[:, None] * I_cusp * sxm[None, :]))

    rows = []
    max_vertex_rel_err = 0.0
    max_maxwell_err = 0.0
    for dr in delta_rs:
        H2 = H1 * math.exp(dr)
        b2 = build_cusp_probe(cat_radii, H2, r_A, Aphi, D_phi)
        u2 = (M0 @ (sx0 * b2)) / sx0

        # Linear two-probe susceptibility G_12 = <sqrt(x) b2, M sqrt(x) b1>
        G12 = float(np.dot(sx0 * b2, M0 @ (sx0 * b1)))
        G21 = float(np.dot(sx0 * b1, M0 @ (sx0 * b2)))
        G22 = float(np.dot(sx0 * b2, M0 @ (sx0 * b2)))
        # Continuous cusp propagator k^{-1} int Aphi(r - dr) (M Aphi)(r) dr
        G12_cont = float(np.trapezoid(eval_A_vec(r_grid - dr) * MA_g, r_grid)) / k

        # Exact analytic 3-point back-reaction vertex: Gamma_122 = sum_c x_c u1_c u2_c^2
        Gamma_122_exact = float(np.sum(x0 * u1 * (u2 ** 2)))
        # Independent nonlinear finite-difference check: (G22(+eps1) - G22(-eps1)) / (2 eps1)
        G22_p = float(np.dot(sxp * b2, Mp @ (sxp * b2)))
        G22_m = float(np.dot(sxm * b2, Mm @ (sxm * b2)))
        Gamma_122_fd = (G22_p - G22_m) / (2.0 * eps_fd)
        v_rel = abs(Gamma_122_exact - Gamma_122_fd) / max(abs(Gamma_122_exact), 1e-12)
        max_vertex_rel_err = max(max_vertex_rel_err, v_rel)

        # Maxwell symmetry check on full nonlinear rest state:
        # d/d(eps1) <b2, x> == d/d(eps2) <b1, x>
        d1_b2x = float(np.dot(b2, x_p1 - x_m1)) / (2.0 * eps_fd)
        x_p2, _, _ = solve_perturbed(I_cusp, z_cusp, k, b_vec=eps_fd * b2, x_init=x0)
        x_m2, _, _ = solve_perturbed(I_cusp, z_cusp, k, b_vec=-eps_fd * b2, x_init=x0)
        d2_b1x = float(np.dot(b1, x_p2 - x_m2)) / (2.0 * eps_fd)
        max_maxwell_err = max(max_maxwell_err, abs(d1_b2x - d2_b1x))

        rows.append({
            "delta_r": dr,
            "H2": H2,
            "G12_box_bH": G12,
            "G12_box_Pf": math.sqrt(H1 * H2) * G12,
            "G12_cont_screened": G12_cont,
            "G22_box_bH": G22,
            "Gamma_122_exact": Gamma_122_exact,
            "Gamma_122_fd": Gamma_122_fd,
            "vertex_rel_err": v_rel,
            "rel_backreaction_Gamma122_over_G22": Gamma_122_exact / G22,
            "maxwell_diff": abs(d1_b2x - d2_b1x),
        })

    assert max_vertex_rel_err < 1e-6, f"Vertex mismatch: {max_vertex_rel_err}"
    assert max_maxwell_err < 1e-7, f"Maxwell symmetry error: {max_maxwell_err}"
    return {
        "H1": H1,
        "k": k,
        "n_cusp": n_c,
        "max_vertex_rel_err": max_vertex_rel_err,
        "max_maxwell_err": max_maxwell_err,
        "delta_r_sweep": rows,
    }


# ---------------------------------------------------------------------------
# 4. Test 2C: Finite-Time Dynamical Memory & Order Commutator (Birth-Death ODE)
# ---------------------------------------------------------------------------

def rk4_birth_death(I_mat: np.ndarray, z_vec: np.ndarray, k: float,
                    x_start: np.ndarray, b_const: np.ndarray | None,
                    duration: float, dt: float = 0.01) -> np.ndarray:
    """Integrate exact reversible birth-death mean-field ODE:
       dx/dt = z * exp(b - k I x) - x
    via 4th-order Runge-Kutta."""
    n_steps = max(1, int(round(duration / dt)))
    h = duration / n_steps
    z_eff = z_vec if b_const is None else z_vec * np.exp(b_const)
    x = x_start.copy()

    def rhs(xv: np.ndarray) -> np.ndarray:
        return z_eff * np.exp(-k * (I_mat @ xv)) - xv

    for _ in range(n_steps):
        k1 = rhs(x)
        k2 = rhs(x + 0.5 * h * k1)
        k3 = rhs(x + 0.5 * h * k2)
        k4 = rhs(x + h * k3)
        x = x + (h / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
    return x


def run_test_2c(cat_core: list[tuple[int, ...]], I_core: np.ndarray, z_core: np.ndarray) -> dict:
    k = 1.0
    n_c = len(cat_core)
    x_eq, _, _ = solve_perturbed(I_core, z_core, k)
    sx = np.sqrt(x_eq)
    T = k * (sx[:, None] * I_core * sx[None, :])
    eigs_H, vecs_H = np.linalg.eigh(np.eye(n_c) + T)
    lam_min = float(eigs_H[0])
    # Slowest compact-core eigenmode v_0 (in normalized coords)
    v0 = vecs_H[:, 0]
    # Build two distinct compact-core + cusp probes b1, b2 (strong enough to see clean nonlinear commutator)
    b1 = np.zeros(n_c, dtype=np.float64)
    b2 = np.zeros(n_c, dtype=np.float64)
    # b1 pushes shortest history (1,) and (1,2); b2 pushes (2,) and (1,3)
    idx_of = {c: i for i, c in enumerate(cat_core)}
    b1[idx_of[(1,)]] = 1.5
    b1[idx_of[(1, 2)]] = 1.0
    b2[idx_of[(2,)]] = 1.5
    b2[idx_of[(1, 3)]] = 1.0

    tau = 0.5
    dt = 0.005
    # Reference response to pulse 2 alone (from rest x_eq)
    x_alone_2 = rk4_birth_death(I_core, z_core, k, x_eq, b2, tau, dt=dt)

    # Also test a pure cusp-localized pulse (digits h in [14..24]) to verify cusp decays FASTER (rate >= 1)
    # than the compact-core ground mode (rate lam_min = 0.894 < 1)!
    b_cusp = np.zeros(n_c, dtype=np.float64)
    for i, c in enumerate(cat_core):
        if len(c) == 1 and 14 <= c[0] <= 24:
            b_cusp[i] = 1.5
    x_cusp_pulse = rk4_birth_death(I_core, z_core, k, x_eq, b_cusp, tau, dt=dt)
    x_core_pulse = rk4_birth_death(I_core, z_core, k, x_eq, b1, tau, dt=dt)

    delays = [0.0, 0.25, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0, 8.0]
    mod_rows = []
    for dly in delays:
        # Sequence 1 -> 2
        x1 = x_core_pulse
        x1_rel = rk4_birth_death(I_core, z_core, k, x1, None, dly, dt=dt) if dly > 0 else x1
        x12 = rk4_birth_death(I_core, z_core, k, x1_rel, b2, tau, dt=dt)
        # Sequence 2 -> 1
        x2 = x_alone_2
        x2_rel = rk4_birth_death(I_core, z_core, k, x2, None, dly, dt=dt) if dly > 0 else x2
        x21 = rk4_birth_death(I_core, z_core, k, x2_rel, b1, tau, dt=dt)
        # Relaxed cusp perturbation norm (to compare cusp decay rate vs core decay rate)
        xc_rel = rk4_birth_death(I_core, z_core, k, x_cusp_pulse, None, dly, dt=dt) if dly > 0 else x_cusp_pulse
        # Memory contrast: how much pulse 2's outcome differs after pulse 1 vs pulse 2 alone
        mem_contrast = float(np.linalg.norm(x12 - x_alone_2))
        # Excess order commutator: compares the memory-induced shift (x12 - x_alone_2) vs (x21 - x_alone_1)
        excess_comm = float(np.linalg.norm((x12 - x_alone_2) - (x21 - x_core_pulse)))
        # Normalized L2 norm ||(x - x_eq)/sqrt(x_eq)||_2 for core vs cusp decay
        norm_core_v = float(np.linalg.norm((x1_rel - x_eq) / sx))
        norm_cusp_v = float(np.linalg.norm((xc_rel - x_eq) / sx))
        mod_rows.append({
            "delay": dly,
            "memory_contrast_12_vs_alone2": mem_contrast,
            "excess_order_commutator": excess_comm,
            "norm_core_v": norm_core_v,
            "norm_cusp_v": norm_cusp_v,
            "exp_minus_lam_min_delay": math.exp(-lam_min * dly),
        })

    # Fit empirical decay rate of memory_contrast between delay = 3.0 and 8.0
    r3 = [r for r in mod_rows if r["delay"] == 3.0][0]
    r8 = [r for r in mod_rows if r["delay"] == 8.0][0]
    emp_core_rate = math.log(r3["norm_core_v"] / r8["norm_core_v"]) / 5.0
    emp_cusp_rate = math.log(r3["norm_cusp_v"] / r8["norm_cusp_v"]) / 5.0
    emp_mem_rate = math.log(r3["memory_contrast_12_vs_alone2"] / r8["memory_contrast_12_vs_alone2"]) / 5.0

    # Positive-Memory Dynamical Control on I_2 at k = 4.0 > e (starting from symmetric saddle x_sym)
    I2 = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=np.float64)
    z2 = np.array([1.0, 1.0], dtype=np.float64)
    k2 = 4.0
    xs = 0.5
    for _ in range(50):
        xs -= (math.log(xs) + k2 * xs) / (1.0 / xs + k2)
    x2_sym = np.array([xs, xs], dtype=np.float64)
    b2_1 = np.array([2.0, 0.0])
    b2_2 = np.array([0.0, 2.0])
    ctrl_rows = []
    for dly in delays:
        y1 = rk4_birth_death(I2, z2, k2, x2_sym, b2_1, tau, dt=0.005)
        y1r = rk4_birth_death(I2, z2, k2, y1, None, dly, dt=0.005) if dly > 0 else y1
        y12 = rk4_birth_death(I2, z2, k2, y1r, b2_2, tau, dt=0.005)
        y2 = rk4_birth_death(I2, z2, k2, x2_sym, b2_2, tau, dt=0.005)
        y2r = rk4_birth_death(I2, z2, k2, y2, None, dly, dt=0.005) if dly > 0 else y2
        y21 = rk4_birth_death(I2, z2, k2, y2r, b2_1, tau, dt=0.005)
        ctrl_rows.append({
            "delay": dly,
            "excess_order_commutator_I2_k4": float(np.linalg.norm((y12 - y2) - (y21 - y1))),
            "memory_contrast_I2_k4": float(np.linalg.norm(y12 - y2)),
        })
    assert ctrl_rows[-1]["memory_contrast_I2_k4"] > 0.5, "I_2 dynamical persistent memory control failed"

    return {
        "k": k,
        "lam_min_1_plus_T": lam_min,
        "cusp_continuum_edge": 1.0,
        "empirical_core_decay_rate": emp_core_rate,
        "empirical_cusp_decay_rate": emp_cusp_rate,
        "empirical_memory_decay_rate": emp_mem_rate,
        "modular_delay_sweep": mod_rows,
        "I2_k4_persistent_control": ctrl_rows,
    }


# ---------------------------------------------------------------------------
# 5. Test 2D: Two-Touch Sensitivity of Fluctuation Channel J_H (ORDER.md)
# ---------------------------------------------------------------------------

def run_test_2d(r_A: np.ndarray, Aphi: np.ndarray, D_phi: float) -> dict:
    # Box C: 477 lists (n,), (n,1), (n,2), (n,3) for n = 1..120
    seen: set[tuple[int, ...]] = set()
    cat_ord: list[tuple[int, ...]] = []
    for n_dig in range(1, 121):
        for seq in [(n_dig,), (n_dig, 1), (n_dig, 2), (n_dig, 3)]:
            cc = p1.canonical_cycle(seq)
            if cc not in seen:
                seen.add(cc)
                cat_ord.append(cc)
    I_ord, _ = p1.build_I_and_K_matrices(cat_ord)
    z_ord = np.array([1.0 / p1.repetition_count(c) for c in cat_ord], dtype=np.float64)
    k = 1.0
    radii_ord = [exact_arc_radii(c) for c in cat_ord]
    idx_ord = {c: i for i, c in enumerate(cat_ord)}
    rem_list = [(), (1,), (2,), (3,)]

    # Touch 1 at H1 = 8.0, Touch 2 at H2 = 6.0 (build_cusp_probe already includes 1/sqrt(H)!)
    b1 = build_cusp_probe(radii_ord, 8.0, r_A, Aphi, D_phi)
    b2 = build_cusp_probe(radii_ord, 6.0, r_A, Aphi, D_phi)

    out_by_eps = {}
    for eps1 in (0.0, 0.25, 0.5):
        x_e, _, res_e = solve_perturbed(I_ord, z_ord, k, b_vec=eps1 * b1)
        assert res_e < 1e-11
        sx = np.sqrt(x_e)
        T = k * (sx[:, None] * I_ord * sx[None, :])
        M = np.linalg.inv(np.eye(len(cat_ord)) + T)
        B_diag = np.einsum("ij,jk,ki->i", T, M, T)
        u2 = (M @ (sx * b2)) / sx
        J2_total = float(0.5 * np.sum(B_diag * u2))
        J2_abs = float(0.5 * np.sum(np.abs(B_diag * u2)))
        d120 = sum(x_e[idx_ord[p1.canonical_cycle((120,) + t)]] for t in rem_list)
        rems = {}
        sum_nu_u = 0.0
        for t in rem_list:
            i120 = idx_ord[p1.canonical_cycle((120,) + t)]
            nu = float(x_e[i120] / d120)
            uv = float(u2[i120])
            sum_nu_u += nu * uv
            rems[str(t)] = {"nu120": nu, "u120": uv}
        out_by_eps[f"eps1_{eps1}"] = {
            "eps1": eps1,
            "J2_max_digit_120": J2_total,
            "J2_abs_sum_120": J2_abs,
            "sum_nu_u_at_n120": sum_nu_u,
            "remainders": rems,
        }
    shift_J2 = out_by_eps["eps1_0.5"]["J2_max_digit_120"] - out_by_eps["eps1_0.0"]["J2_max_digit_120"]
    rel_shift_J2 = shift_J2 / abs(out_by_eps["eps1_0.0"]["J2_max_digit_120"])
    return {
        "H1": 8.0,
        "H2": 6.0,
        "by_eps1": out_by_eps,
        "J2_shift_at_eps1_0.5": shift_J2,
        "J2_rel_shift_at_eps1_0.5": rel_shift_J2,
    }


# ---------------------------------------------------------------------------
# 6. Plate-data/1 JSON generators (validated against origin/main plate.py)
# ---------------------------------------------------------------------------

def write_plates(t2a: dict, t2b: dict, t2c: dict) -> list[str]:
    src = {
        "seat": "agy-exp",
        "script": "relays/p980_two_touch_memory_and_backreaction/p980_two_touch_memory.py",
        "report": "relays/p980_two_touch_memory_and_backreaction/FINDINGS_P980.md",
    }

    # Plate 1: Hessian stability & released-touch hysteresis gap (modular crowd vs I_2 control)
    p1_data = {
        "format": "plate-data/1",
        "source": src,
        "x": {"label": "Coupling strength k"},
        "y": {"label": "Min normalized Hessian eigenvalue lambda_min(1+T) or hysteresis gap"},
        "series": [
            {
                "name": "Modular crowd lambda_min(1+T) (stays ~0.88 > 0)",
                "points": [[r["k"], r["H_min_eig"]] for r in t2a["modular_crowd_sweep"]],
            },
            {
                "name": "Modular crowd push-release memory gap (exact 0)",
                "points": [[r["k"], r["max_dev_4_push_release"]] for r in t2a["modular_crowd_sweep"]],
            },
            {
                "name": "I_2 simple-curve control lambda_min(1+T_sym) (crosses 0 at k=e)",
                "points": [[r["k"], r["H_sym_min_eig"]] for r in t2a["I2_positive_memory_control"]],
            },
            {
                "name": "I_2 control push-release hysteresis gap (>0.85 for k>e)",
                "points": [[r["k"], r["retained_hysteresis_gap"]] for r in t2a["I2_positive_memory_control"]],
            },
        ],
        "note": "P-980 Test 2A: self-crossing damping keeps lambda_min(1+T) ~ 0.88 > 0 on the modular crowd all the way to k=32 (zero released-touch memory), whereas the simple-curve I_2 control crosses zero at k=e and retains permanent hysteresis > 0.85.",
    }

    # Plate 2: Held-touch screened two-probe propagator G_12(Delta r) and 3-point back-reaction Gamma_122(Delta r)
    p2_data = {
        "format": "plate-data/1",
        "source": src,
        "x": {"label": "Log cusp separation Delta r = log(H_2 / H_1)"},
        "y": {"label": "Susceptibility G_12 or 3-point back-reaction vertex Gamma_122"},
        "series": [
            {
                "name": "Box B two-probe propagator <sqrt(x) P f_2, M sqrt(x) P f_1> (H_1=16)",
                "points": [[r["delta_r"], r["G12_box_Pf"]] for r in t2b["delta_r_sweep"]],
            },
            {
                "name": "Continuous screened exponential propagator k^-1 <A phi_2, M A phi_1>",
                "points": [[r["delta_r"], r["G12_cont_screened"]] for r in t2b["delta_r_sweep"]],
            },
            {
                "name": "Relative nonlinear 3-point back-reaction Gamma_122 / G_22 (changes sign!)",
                "points": [[r["delta_r"], r["rel_backreaction_Gamma122_over_G22"]] for r in t2b["delta_r_sweep"]],
            },
        ],
        "note": "P-980 Test 2B: holding touch 1 produces a screened exponential linear propagator G_12(Delta r) and a strictly nonzero nonlinear 3-point back-reaction vertex Gamma_122(Delta r) that renormalizes the susceptibility seen by touch 2.",
    }

    # Plate 3: Finite-time birth-death dynamical memory contrast & excess order commutator vs delay Delta t
    p3_data = {
        "format": "plate-data/1",
        "source": src,
        "x": {"label": "Inter-pulse relaxation delay Delta t"},
        "y": {"label": "Memory contrast ||x_(1->2) - x_alone2||_2 or excess order commutator"},
        "series": [
            {
                "name": "Modular crowd memory contrast ||x_12 - x_alone2||_2 (decays ~ e^-0.96*dt)",
                "points": [[r["delay"], r["memory_contrast_12_vs_alone2"]] for r in t2c["modular_delay_sweep"]],
            },
            {
                "name": "Modular crowd excess order commutator (decays exponentially to 0)",
                "points": [[r["delay"], r["excess_order_commutator"]] for r in t2c["modular_delay_sweep"]],
            },
            {
                "name": "I_2 (k=4 > e) control memory contrast (permanent nonzero memory!)",
                "points": [[r["delay"], r["memory_contrast_I2_k4"]] for r in t2c["I2_k4_persistent_control"]],
            },
        ],
        "note": "P-980 Test 2C: under reversible birth-death dynamics, the modular crowd exhibits finite-time two-touch memory and order non-commutativity decaying exponentially at rate ~0.96 (compact core), whereas the I_2 (k=4) control locks into permanent memory.",
    }

    paths = []
    for fname, obj in (
        ("plate_p980_hessian_spectrum_and_hysteresis.json", p1_data),
        ("plate_p980_two_touch_propagator_and_backreaction.json", p2_data),
        ("plate_p980_dynamical_order_commutator.json", p3_data),
    ):
        p = OUT_DIR / fname
        p.write_text(json.dumps(obj, indent=2) + "\n")
        paths.append(str(p))
    return paths


def main() -> None:
    r_A, Aphi, D_phi = precompute_Aphi()
    t2a, cat_core, I_core, z_core = run_test_2a()
    t2b = run_test_2b(r_A, Aphi, D_phi)
    t2c = run_test_2c(cat_core, I_core, z_core)
    t2d = run_test_2d(r_A, Aphi, D_phi)

    results = {
        "campaign": "P-980",
        "question": "Does the crowd of all histories remember being touched?",
        "test_2a_static_hysteresis_vs_control": t2a,
        "test_2b_held_touch_propagator_and_backreaction": t2b,
        "test_2c_dynamical_order_commutator": t2c,
        "test_2d_fluctuation_channel_two_touch": t2d,
    }
    res_path = OUT_DIR / "results_p980.json"
    res_path.write_text(json.dumps(results, indent=2) + "\n")
    plates = write_plates(t2a, t2b, t2c)

    print("=== P-980 TWO-TOUCH MEMORY CAMPAIGN COMPLETE ===")
    print("2A Modular crowd (k = 0.5 .. 32.0):")
    for r in t2a["modular_crowd_sweep"]:
        print(f"  k={r['k']:4.1f}: H_min={r['H_min_eig']:.6f}, dev_16_starts={r['max_dev_16_multistarts']:.2e}, dev_push_rel={r['max_dev_4_push_release']:.2e}")
    print("2A I_2 Positive-Memory Control:")
    for r in t2a["I2_positive_memory_control"]:
        print(f"  k={r['k']:3.1f}: H_sym_min={r['H_sym_min_eig']:+.5f}, retained_gap={r['retained_hysteresis_gap']:.6f}")
    print(f"\n2B Held-Touch Back-Reaction (H1=16, max_vertex_rel_err={t2b['max_vertex_rel_err']:.2e}, max_maxwell_err={t2b['max_maxwell_err']:.2e}):")
    for r in t2b["delta_r_sweep"]:
        print(f"  dr={r['delta_r']:+5.2f} (H2={r['H2']:6.2f}): G12_Pf={r['G12_box_Pf']:+.5f} (cont={r['G12_cont_screened']:+.5f}), Gamma122={r['Gamma_122_exact']:+.5f} (rel={r['rel_backreaction_Gamma122_over_G22']:+.4f})")
    print(f"\n2C Dynamical Birth-Death Memory (lam_min={t2c['lam_min_1_plus_T']:.6f}, cusp_edge=1.0):")
    print(f"  emp_core_rate={t2c['empirical_core_decay_rate']:.5f}, emp_cusp_rate={t2c['empirical_cusp_decay_rate']:.5f}, emp_mem_rate={t2c['empirical_memory_decay_rate']:.5f}")
    for r, rc in zip(t2c["modular_delay_sweep"], t2c["I2_k4_persistent_control"]):
        print(f"  dt={r['delay']:4.2f}: mod_mem={r['memory_contrast_12_vs_alone2']:.4e}, mod_ex_comm={r['excess_order_commutator']:.4e} | I2_k4_mem={rc['memory_contrast_I2_k4']:.5f}, I2_ex_comm={rc['excess_order_commutator_I2_k4']:.5f}")
    print(f"\n2D Fluctuation Channel J_H Two-Touch (H1=8, H2=6): J2(0)={t2d['by_eps1']['eps1_0.0']['J2_max_digit_120']:.6f}, "
          f"J2(0.5)={t2d['by_eps1']['eps1_0.5']['J2_max_digit_120']:.6f}, rel_shift={t2d['J2_rel_shift_at_eps1_0.5']:+.4f}")
    print("  sum(nu*u) at eps1=0.0 vs 0.5:", t2d["by_eps1"]["eps1_0.0"]["sum_nu_u_at_n120"], t2d["by_eps1"]["eps1_0.5"]["sum_nu_u_at_n120"])
    print("Wrote:", res_path, "and", len(plates), "plates")


if __name__ == "__main__":
    main()
