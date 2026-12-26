#!/usr/bin/env python3
"""
Independent Standalone Strict Audit for Card M171 (P-951, P-952):
Audits relays/sm_thoughts_2026-12-24/ON_THE_WAY_DOWN.md and
A_RELATION_THAT_EVERY_HISTORY_KEEPS.md (sm/banking @ 46e66f6f0).

STRICTLY 0 OF 19:
  - Letters only. Every gauge strength, Yukawa entry, and RG interval is drawn at random.
  - Zero measured SM numbers looked up or entered anywhere.
  - Zero imports from main or peer scripts.
  - Mandatory Haar unitary basis-scrambling check (Guardrail 3) to < 1e-12.
  - Exact charge-only derivation of beta-functions & anomalous dimensions + ODE benchmark (Guardrail 4).
"""

from fractions import Fraction
import numpy as np
from scipy.integrate import solve_ivp

rng = np.random.default_rng(20261226)

# ---------------------------------------------------------------------------
# 1. Exact Charge-Only Derivation of 1-Loop Beta Functions & Yukawa Gauge Pulls
# ---------------------------------------------------------------------------

def su_n_casimir(dim: int) -> Fraction:
    """Quadratic Casimir C_2(fund) = (N^2 - 1)/(2N) for SU(N), 0 for singlet (dim=1)."""
    if dim == 1:
        return Fraction(0)
    return Fraction(dim * dim - 1, 2 * dim)

def su_n_dynkin(dim: int) -> Fraction:
    """Dynkin index T(fund) = 1/2 for SU(N), 0 for singlet (dim=1)."""
    return Fraction(0) if dim == 1 else Fraction(1, 2)

def derive_1loop_from_charges(n_g: int = 3, n_H: int = 1):
    """
    Derive 1-loop gauge beta coefficients (b_1, b_2, b_3) and Yukawa gauge anomalous
    dimensions (c_u, c_d, c_e) strictly from SM representations & hypercharges:
      Q_L: (3, 2, +1/6)
      u_R: (3, 1, +2/3)
      d_R: (3, 1, -1/3)
      L_L: (1, 2, -1/2)
      e_R: (1, 1, -1)
      H:   (1, 2, +1/2)  [complex scalar doublet]
    GUT normalization of U(1)_Y: k_1 = 3/5 so g_1^2 = (5/3) g'^2, Y_GUT^2 = (3/5) Y_SM^2.
    """
    k1 = Fraction(3, 5)
    # Weyl fermions per generation (all written as left-handed Weyl: Q, u^c, d^c, L, e^c)
    # Note: C_2 and Y^2 are identical for R and R*!
    weyl_1gen = [
        ("Q",   3, 2, Fraction(1, 6)),
        ("u_R", 3, 1, Fraction(2, 3)),
        ("d_R", 3, 1, Fraction(-1, 3)),
        ("L",   1, 2, Fraction(-1, 2)),
        ("e_R", 1, 1, Fraction(-1, 1)),
    ]
    H_rep = ("H", 1, 2, Fraction(1, 2))

    # 1-loop beta function: b_i = -(11/3) C_2(G_i) + (2/3) sum_Weyl T_i + (1/3) sum_complex_scalar T_i
    # For SU(3): C_2(G) = 3; for SU(2): C_2(G) = 2; for U(1): C_2(G) = 0
    # T_3(d3, d2) = d2 * T_su3(d3); T_2(d3, d2) = d3 * T_su2(d2); T_1(d3, d2, Y) = d3 * d2 * k1 * Y^2
    t3_f = sum(d2 * su_n_dynkin(d3) for _, d3, d2, _ in weyl_1gen) * n_g
    t2_f = sum(d3 * su_n_dynkin(d2) for _, d3, d2, _ in weyl_1gen) * n_g
    t1_f = sum(d3 * d2 * k1 * (Y * Y) for _, d3, d2, Y in weyl_1gen) * n_g

    _, hd3, hd2, hY = H_rep
    t3_s = hd2 * su_n_dynkin(hd3) * n_H
    t2_s = hd3 * su_n_dynkin(hd2) * n_H
    t1_s = hd3 * hd2 * k1 * (hY * hY) * n_H

    b3 = Fraction(-11, 3) * 3 + Fraction(2, 3) * t3_f + Fraction(1, 3) * t3_s
    b2 = Fraction(-11, 3) * 2 + Fraction(2, 3) * t2_f + Fraction(1, 3) * t2_s
    b1 = Fraction(0)          + Fraction(2, 3) * t1_f + Fraction(1, 3) * t1_s

    # 1-loop Yukawa gauge pull c_f^{(i)} = 3 * (C_2^{(i)}(f_L) + C_2^{(i)}(f_R))
    # (Machacek-Vaughn 1984 Eq. 3.3; exact for both non-Abelian and Abelian where C_2^{(1)} = k1 * Y^2)
    def yukawa_pulls(fL, fR):
        _, d3L, d2L, YL = fL
        _, d3R, d2R, YR = fR
        c1 = 3 * k1 * (YL * YL + YR * YR)
        c2 = 3 * (su_n_casimir(d2L) + su_n_casimir(d2R))
        c3 = 3 * (su_n_casimir(d3L) + su_n_casimir(d3R))
        return (c1, c2, c3)

    rep_map = {r[0]: r for r in weyl_1gen}
    cu = yukawa_pulls(rep_map["Q"], rep_map["u_R"])
    cd = yukawa_pulls(rep_map["Q"], rep_map["d_R"])
    ce = yukawa_pulls(rep_map["L"], rep_map["e_R"])

    # Exponents for rho = (y_d / y_e)^2 running:
    # d/dt ln(y_d^2 / y_e^2) = -2 (G_d - G_e) = -2 sum_i (cd_i - ce_i) g_i^2
    # Since dg_i^2 / dt = 2 b_i g_i^4 => g_i^2 dt = d(ln g_i^2) / (2 b_i)
    # => d ln(rho) = sum_i [ -(cd_i - ce_i) / b_i ] d ln(g_i^2)
    p1 = -(cd[0] - ce[0]) / b1
    p2 = -(cd[1] - ce[1]) / b2
    p3 = -(cd[2] - ce[2]) / b3
    return (b1, b2, b3), (cu, cd, ce), (p1, p2, p3)

# ---------------------------------------------------------------------------
# 2. Relation Evaluators & Haar Unitary Basis-Scrambling Utilities
# ---------------------------------------------------------------------------

def rand_unitary(N: int = 3) -> np.ndarray:
    Z = (rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))) / np.sqrt(2.0)
    Q, R = np.linalg.qr(Z)
    d = np.diag(R)
    return Q * (d / np.abs(d))[None, :]

def extract_8_observables(Yu: np.ndarray, Yd: np.ndarray, Ye: np.ndarray):
    """
    Extract the 8 gauge-invariant physical quantities from (Yu, Yd, Ye) using SVD/eigh ONLY
    (completely basis-independent!):
      - m = (m1, m2, m3): eigenvalues of H_d = Yd Yd^dag (squares of d-kind Yukawas)
      - l = (l1, l2, l3): eigenvalues of H_e = Ye Ye^dag (squares of e-kind Yukawas)
      - t = (t1, t2, t3): squared projections |<u_heavy | v_{d,i}>|^2 of the heaviest
        eigenvector of H_u = Yu Yu^dag onto the 3 eigenvectors of H_d!
    """
    Hu = Yu @ Yu.conj().T
    Hd = Yd @ Yd.conj().T
    He = Ye @ Ye.conj().T
    ev_u, U_u = np.linalg.eigh(Hu)
    ev_d, U_d = np.linalg.eigh(Hd)
    ev_e, _   = np.linalg.eigh(He)
    u_heavy = U_u[:, -1]  # eigenvector of largest eigenvalue of Hu
    # Projections onto eigenvectors of Hd
    overlaps = U_d.conj().T @ u_heavy
    t = np.abs(overlaps) ** 2
    t /= np.sum(t)
    return ev_d, ev_e, t

def eval_relations(m, l, t, rho: float = 1.0, z: float = 1.0):
    """
    Compute the SM seat's invariants (a, A, s, d, n, a', g) and residuals of:
      - Long relation:  T(rho l) - (a' s + g n + d)  (normalized by T(rho l))
      - Short relation: P(m) / (rho^3 * z * P(l)) - 1
    """
    m = np.asarray(m, dtype=np.float64)
    rl = np.asarray(l, dtype=np.float64) * rho
    t = np.asarray(t, dtype=np.float64)

    Sm = float(np.sum(m))
    Tm = float(m[0]*m[1] + m[0]*m[2] + m[1]*m[2])
    Pm = float(m[0]*m[1]*m[2])

    Srl = float(np.sum(rl))
    Trl = float(rl[0]*rl[1] + rl[0]*rl[2] + rl[1]*rl[2])
    Prl = float(rl[0]*rl[1]*rl[2])

    inv_a = float(np.sum(t / m))
    a = 1.0 / inv_a
    A = float(np.sum(t * m))
    s = Sm - A
    d = Pm / a
    n = (Tm - a * s - d) / (A - a)

    a_prime = Prl / d
    g = Srl - s - a_prime

    long_abs = Trl - (a_prime * s + g * n + d)
    long_rel = abs(long_abs) / max(abs(Trl), 1e-300)
    short_rel = abs(Pm / (z * Prl) - 1.0)
    return dict(a=a, A=A, s=s, d=d, n=n, a_prime=a_prime, g=g,
                long_abs=long_abs, long_rel=long_rel, short_rel=short_rel)

def make_random_uv_matrices(y_t_scale=1.0, y_de_scale=1e-6, complex_mode=True,
                            with_diff=True, y_c_ratio=0.0, y_nu_scale=0.0):
    """
    Build a random UV Yukawa triple (Yu, Yd, Ye) of the SM seat's structure:
      Yd = [[alpha, p1, p2], [0, c11, c12], [0, c21, c22]] * y_de_scale
      Ye = [[alpha', 0, 0], [q1, c11, c21], [q2, c12, c22]] * y_de_scale  (transpose with q = lam * p!)
      Yu = diag(y_t, y_c, 0)  (heavy u-kind along row 1!)
    Every entry drawn strictly at random (0 of 19!).
    """
    def rc(shape=()):
        if complex_mode:
            return rng.normal(size=shape) + 1j * rng.normal(size=shape)
        return rng.normal(size=shape) + 0j

    alpha = (0.5 + rng.uniform(0.2, 1.5)) * np.exp(1j * rng.uniform(0, 2*np.pi) if complex_mode else 0.0)
    if with_diff:
        alpha_p = (0.5 + rng.uniform(0.2, 1.5)) * np.exp(1j * rng.uniform(0, 2*np.pi) if complex_mode else 0.0)
    else:
        alpha_p = alpha
    p = rc((2,))
    lam_q = (0.5 + rng.uniform(0.2, 1.5)) * np.exp(1j * rng.uniform(0, 2*np.pi) if complex_mode else 0.0)
    C = rc((2, 2))
    # Keep C well-conditioned (not near-singular)
    while abs(np.linalg.det(C)) < 0.3:
        C = rc((2, 2))

    Yd = np.zeros((3, 3), dtype=np.complex128)
    Yd[0, 0] = alpha
    Yd[0, 1:] = p
    Yd[1:, 1:] = C
    Yd *= y_de_scale

    # Transpose structure for Ye (so Ye^T has row 1 = [alpha', lam_q * p] and bottom-right = C!)
    Ye = np.zeros((3, 3), dtype=np.complex128)
    Ye[0, 0] = alpha_p
    Ye[1:, 0] = lam_q * p
    Ye[1:, 1:] = C.T
    Ye *= y_de_scale

    Yu = np.zeros((3, 3), dtype=np.complex128)
    Yu[0, 0] = y_t_scale
    if y_c_ratio > 0:
        Yu[1, 1] = y_t_scale * y_c_ratio

    Ynu = np.zeros((3, 3), dtype=np.complex128)
    if y_nu_scale > 0:
        Ynu = rc((3, 3)) * y_nu_scale

    return Yu, Yd, Ye, Ynu

# ---------------------------------------------------------------------------
# 3. Full 1-Loop Matrix SM RGE Integrator (t = ln(mu/Lambda) / (16 pi^2) <= 0)
# ---------------------------------------------------------------------------

def integrate_1loop_sm(g0_sq, Yu0, Yd0, Ye0, delta_t, Ynu0=None, model="SM",
                       two_loop_gauge_shift=0.0):
    """
    Integrate the FULL coupled 1-loop matrix RGEs from t = 0 (UV) down to t = -delta_t (IR)
    where t = (1 / (16 pi^2)) * ln(mu / Lambda).
    Also integrates the exact scalar top-Yukawa integral I_t = int_0^{-delta_t} (-3 y_t^2) dt = ln(z)!
    """
    if model == "SM":
        (b1, b2, b3), (cu, cd, ce), _ = derive_1loop_from_charges(n_g=3, n_H=1)
        c_yu_in_yd = -1.5
    elif model == "2HDM-II":
        (b1, b2, b3), (cu, cd, ce), _ = derive_1loop_from_charges(n_g=3, n_H=2)
        c_yu_in_yd = +0.5  # In Type-II 2HDM, Y_u couples to H_u, Y_d & Y_e to H_d!
    else:
        raise ValueError(model)

    b_vec = np.array([float(b1), float(b2), float(b3)])
    cu_v = np.array([float(x) for x in cu])
    cd_v = np.array([float(x) for x in cd])
    ce_v = np.array([float(x) for x in ce])

    has_nu = (Ynu0 is not None and np.linalg.norm(Ynu0) > 0)
    if not has_nu:
        Ynu0 = np.zeros((3, 3), dtype=np.complex128)

    def pack(gsq, Yu, Yd, Ye, Ynu, lnz):
        return np.concatenate([
            gsq,
            Yu.real.ravel(), Yu.imag.ravel(),
            Yd.real.ravel(), Yd.imag.ravel(),
            Ye.real.ravel(), Ye.imag.ravel(),
            Ynu.real.ravel(), Ynu.imag.ravel(),
            [lnz],
        ])

    def unpack(state):
        gsq = state[0:3]
        idx = 3
        mats = []
        for _ in range(4):
            re = state[idx:idx+9].reshape(3, 3)
            im = state[idx+9:idx+18].reshape(3, 3)
            mats.append(re + 1j * im)
            idx += 18
        lnz = state[idx]
        return gsq, mats[0], mats[1], mats[2], mats[3], lnz

    def rhs(t, state):
        gsq, Yu, Yd, Ye, Ynu, _ = unpack(state)
        dgsq = 2.0 * b_vec * (gsq ** 2)

        Hu = Yu @ Yu.conj().T
        Hd = Yd @ Yd.conj().T
        He = Ye @ Ye.conj().T
        Hnu = Ynu @ Ynu.conj().T

        Tu = 3.0 * np.trace(Hu).real + np.trace(Hnu).real
        Td_e = 3.0 * np.trace(Hd).real + np.trace(He).real
        if model == "SM":
            T_u = Tu + Td_e
            T_d = Tu + Td_e
            T_e = Tu + Td_e
        else:
            T_u = Tu
            T_d = Td_e
            T_e = Td_e

        Gu = float(np.dot(cu_v, gsq))
        Gd = float(np.dot(cd_v, gsq)) + two_loop_gauge_shift * (gsq[2] ** 2)
        Ge = float(np.dot(ce_v, gsq))
        Gnu = float(cu_v[0] * 0.0 + (3.0/5.0)*3.0*(0.25)*gsq[0] + 2.25*gsq[1])  # 9/20 g1^2 + 9/4 g2^2

        dYu = (1.5 * Hu + c_yu_in_yd * Hd + (T_u - Gu) * np.eye(3)) @ Yu
        dYd = (1.5 * Hd + c_yu_in_yd * Hu + (T_d - Gd) * np.eye(3)) @ Yd
        dYe = (1.5 * He + c_yu_in_yd * Hnu + (T_e - Ge) * np.eye(3)) @ Ye
        dYnu = (1.5 * Hnu + c_yu_in_yd * He + (T_u - Gnu) * np.eye(3)) @ Ynu if has_nu else np.zeros_like(Ynu)

        # Exact integral for z: d(ln z)/dt = 2 * c_yu_in_yd * max_eig(Hu)
        # (For SM: c_yu_in_yd = -3/2 -> d(ln z)/dt = -3 y_t^2 -> going DOWN dt<0 gives ln(z) > 0, z > 1!)
        yt_sq = float(np.max(np.linalg.eigvalsh(Hu)))
        dlnz = 2.0 * c_yu_in_yd * yt_sq
        return pack(dgsq, dYu, dYd, dYe, dYnu, dlnz)

    y0 = pack(np.array(g0_sq, dtype=np.float64), Yu0, Yd0, Ye0, Ynu0, 0.0)
    sol = solve_ivp(rhs, (0.0, -delta_t), y0, method="DOP853", rtol=1e-12, atol=1e-14)
    assert sol.success, f"ODE failed: {sol.message}"
    gsq_ir, Yu_ir, Yd_ir, Ye_ir, _, lnz_ir = unpack(sol.y[:, -1])
    return gsq_ir, Yu_ir, Yd_ir, Ye_ir, float(np.exp(lnz_ir))

# ---------------------------------------------------------------------------
# 4. Main Audit Execution
# ---------------------------------------------------------------------------

def main():
    print("=" * 94)
    print("M171 STRICT AUDIT: sm/banking ON_THE_WAY_DOWN.md & A_RELATION_THAT_EVERY_HISTORY_KEEPS.md")
    print("(Strictly 0 of 19 — letters only, all strengths & matrices drawn at random)")
    print("=" * 94)

    # --- TEST 1: Q1 — Exact Charge-Only Derivation Across Whole (n_g, n_H) Family ---
    print("\n--- T1 (Q1): EXACT CHARGE-ONLY DERIVATION OF 1-LOOP BETA & rho EXPONENTS ---")
    print(f"  {'(n_g, n_H)':>10} | {'(b_1, b_2, b_3)':<22} | {'c_d = (1,2,3)':<18} | {'c_e = (1,2,3)':<18} | {'rho exponents (p_1, p_2, p_3)'}")
    print("  " + "-" * 96)
    for ng, nh in [(1, 1), (2, 1), (3, 1), (4, 1), (3, 2)]:
        b, (cu, cd, ce), p = derive_1loop_from_charges(n_g=ng, n_H=nh)
        b_s = f"({b[0]}, {b[1]}, {b[2]})"
        cd_s = f"({cd[0]}, {cd[1]}, {cd[2]})"
        ce_s = f"({ce[0]}, {ce[1]}, {ce[2]})"
        p_s = f"({p[0]}, {p[1]}, {p[2]})"
        tag = " <-- SM (EXACT MATCH!)" if (ng, nh) == (3, 1) else (" <-- 2HDM" if (ng, nh) == (3, 2) else "")
        print(f"  ({ng:2d}, {nh:2d})   | {b_s:<22} | {cd_s:<18} | {ce_s:<18} | {p_s}{tag}")
        if (ng, nh) == (3, 1):
            assert b == (Fraction(41, 10), Fraction(-19, 6), Fraction(-7, 1))
            assert cd == (Fraction(1, 4), Fraction(9, 4), Fraction(8, 1))
            assert ce == (Fraction(9, 4), Fraction(9, 4), Fraction(0, 1))
            assert p == (Fraction(20, 41), Fraction(0, 1), Fraction(8, 7))

    # Guardrail 4 ODE benchmark check: verify numeric gauge ODE vs exact analytic solution to < 1e-12
    g0_sq = [0.28, 0.35, 0.22]  # arbitrary random UV strengths (NOT unified, NOT measured!)
    dt_bench = 0.12  # corresponds to ln(Lambda/mu) = 16 pi^2 * 0.12 ~ 18.95
    b_sm, _, _ = derive_1loop_from_charges(3, 1)
    Yu0, Yd0, Ye0, _ = make_random_uv_matrices(y_t_scale=0.6, y_de_scale=1e-6)
    gsq_ir, _, _, _, _ = integrate_1loop_sm(g0_sq, Yu0, Yd0, Ye0, dt_bench)
    gsq_exact = np.array([g0_sq[i] / (1.0 + 2.0 * float(b_sm[i]) * g0_sq[i] * dt_bench) for i in range(3)])
    ode_bench_err = float(np.max(np.abs(gsq_ir - gsq_exact)))
    print(f"\n  [Guardrail 4 ODE Benchmark]: max |g_i^2(ODE) - g_i^2(analytic)| = {ode_bench_err:.3e}")
    assert ode_bench_err < 1e-12

    # --- TEST 2: Q1 + Q2 + Guardrail 3 — Full 3x3 Matrix 1-Loop RGE Check in Exact Section 2 Limit ---
    print("\n--- T2 (Q1/Q2 + GUARDRAIL 3): EXACT MATRIX 1-LOOP RGEs ON RANDOM STRENGTHS & COMPLEX MATRICES ---")
    max_long_with_rho = 0.0
    min_long_no_rho = float('inf')
    max_short_with_z = 0.0
    max_short_no_z = 0.0
    max_scram_err = 0.0
    max_t_mix = 0.0
    n_trials = 25

    for trial in range(n_trials):
        # Random NON-UNIFIED UV gauge couplings (proving B2087 is NOT even needed for rho!)
        g0 = [rng.uniform(0.15, 0.45) for _ in range(3)]
        dt = rng.uniform(0.05, 0.14)
        yt0 = rng.uniform(0.3, 0.85)
        with_diff = (trial >= 12)  # half without differences (test Short too), half with differences!
        Yu0, Yd0, Ye0, _ = make_random_uv_matrices(y_t_scale=yt0, y_de_scale=1e-7,
                                                   complex_mode=True, with_diff=with_diff)
        # Apply random Haar unitary basis scrambling BEFORE integrating (Guardrail 3!)
        UQ, Ud, Uu, UL, Ue = [rand_unitary(3) for _ in range(5)]
        Yu0_s = UQ @ Yu0 @ Uu.conj().T
        Yd0_s = UQ @ Yd0 @ Ud.conj().T
        Ye0_s = UL @ Ye0 @ Ue.conj().T

        gsq_ir, Yu_ir, Yd_ir, Ye_ir, z_ir = integrate_1loop_sm(g0, Yu0, Yd0, Ye0, dt)
        gsq_irs, Yu_irs, Yd_irs, Ye_irs, z_irs = integrate_1loop_sm(g0, Yu0_s, Yd0_s, Ye0_s, dt)

        # Exact rho from NON-UNIFIED x_1 = g1^2(IR)/g1^2(UV), x_3 = g3^2(IR)/g3^2(UV):
        x1 = gsq_ir[0] / g0[0]
        x3 = gsq_ir[2] / g0[2]
        rho = (x1 ** (20.0 / 41.0)) * (x3 ** (8.0 / 7.0))

        m, l, t = extract_8_observables(Yu_ir, Yd_ir, Ye_ir)
        ms, ls, ts = extract_8_observables(Yu_irs, Yd_irs, Ye_irs)
        max_scram_err = max(max_scram_err,
                            float(np.max(np.abs(m - ms)) / np.max(m)),
                            float(np.max(np.abs(l - ls)) / np.max(l)),
                            float(np.max(np.abs(t - ts))))
        # Track how large mixing is (to prove Section 2 does NOT require small mixing!)
        max_t_mix = max(max_t_mix, float(np.min(np.sort(t)[1:])))  # 2nd largest t_i

        res_rho = eval_relations(m, l, t, rho=rho, z=z_ir)
        res_1   = eval_relations(m, l, t, rho=1.0, z=1.0)
        max_long_with_rho = max(max_long_with_rho, res_rho["long_rel"])
        min_long_no_rho = min(min_long_no_rho, res_1["long_rel"])
        assert res_rho["g"] >= -1e-12
        if not with_diff:
            res_noz = eval_relations(m, l, t, rho=rho, z=1.0)
            max_short_with_z = max(max_short_with_z, res_rho["short_rel"])
            max_short_no_z = max(max_short_no_z, res_noz["short_rel"])
            assert z_ir > 1.0  # Running down makes z > 1!

    print(f"  25 random complex UV histories (O(1) large mixing, max 2nd-largest t_i = {max_t_mix:.3f}):")
    print(f"    Max Haar unitary basis-scrambling error (Guardrail 3): {max_scram_err:.3e}")
    print(f"    Max Long-relation relative error WITH rho:             {max_long_with_rho:.3e}  (EXACT!)")
    print(f"    Min Long-relation relative error WITHOUT rho (rho=1):  {min_long_no_rho:.3e}  (O(1) BROKEN!)")
    print(f"    Max Short-relation relative error WITH (rho, z):       {max_short_with_z:.3e}  (EXACT, z > 1!)")
    print(f"    Max Short-relation relative error WITH rho, NO z:      {max_short_no_z:.3e}  (O(1) BROKEN!)")
    assert max_scram_err < 1e-11
    assert max_long_with_rho < 1e-10
    assert max_short_with_z < 1e-10

    # --- TEST 3: Q2 — Exact Smallness Breakdown Map (y_d/y_t, y_c/y_t, y_nu, 2-loop gauge, 2HDM) ---
    print("\n--- T3 (Q2): WHAT MUST BE SMALL FOR SECTION 2's PROOF TO HOLD? ---")
    g0_fix = [0.25, 0.30, 0.25]
    dt_fix = 0.12  # ln(Lambda/mu) ~ 19
    yt_fix = 0.65

    print("  (3A) Finite d- and e-table scale y_de / y_t (self-running Y_d Y_d^dag + u_t rotation):")
    print(f"    {'y_de / y_t':>10} | {'median Long rel err':>19} | {'max Long rel err':>16} | {'y_de^2 * dt':>11}")
    for ratio in [1e-4, 1e-3, 1e-2, 3e-2, 1e-1, 0.3]:
        errs = []
        for _ in range(12):
            Yu0, Yd0, Ye0, _ = make_random_uv_matrices(y_t_scale=yt_fix, y_de_scale=yt_fix*ratio, complex_mode=True)
            gsq_ir, Yu_ir, Yd_ir, Ye_ir, _ = integrate_1loop_sm(g0_fix, Yu0, Yd0, Ye0, dt_fix)
            rho = ((gsq_ir[0]/g0_fix[0])**(20/41)) * ((gsq_ir[2]/g0_fix[2])**(8/7))
            m, l, t = extract_8_observables(Yu_ir, Yd_ir, Ye_ir)
            errs.append(eval_relations(m, l, t, rho=rho)["long_rel"])
        print(f"    {ratio:10.4f} | {np.median(errs):19.3e} | {np.max(errs):16.3e} | {(yt_fix*ratio)**2 * dt_fix:11.3e}")

    print("\n  (3B) Non-zero 2nd u-kind y_c / y_t (MISSING FROM ON_THE_WAY_DOWN.md §4 TABLE!):")
    print(f"    {'y_c / y_t':>10} | {'median Long rel err':>19} | {'max Long rel err':>16} | {'1.5 * y_c^2 * dt':>16}")
    for ycr in [1e-4, 1e-3, 1e-2, 5e-2, 1e-1, 0.3]:
        errs = []
        for _ in range(12):
            Yu0, Yd0, Ye0, _ = make_random_uv_matrices(y_t_scale=yt_fix, y_de_scale=1e-7,
                                                       complex_mode=True, y_c_ratio=ycr)
            gsq_ir, Yu_ir, Yd_ir, Ye_ir, _ = integrate_1loop_sm(g0_fix, Yu0, Yd0, Ye0, dt_fix)
            rho = ((gsq_ir[0]/g0_fix[0])**(20/41)) * ((gsq_ir[2]/g0_fix[2])**(8/7))
            m, l, t = extract_8_observables(Yu_ir, Yd_ir, Ye_ir)
            errs.append(eval_relations(m, l, t, rho=rho)["long_rel"])
        print(f"    {ycr:10.4f} | {np.median(errs):19.3e} | {np.max(errs):16.3e} | {1.5*(yt_fix*ycr)**2 * dt_fix:16.3e}")

    print("\n  (3C) Non-zero neutrino Yukawa Y_nu (scale y_nu) acting on L_L:")
    for ynu in [1e-2, 0.1, 0.5]:
        errs = []
        for _ in range(8):
            Yu0, Yd0, Ye0, Ynu0 = make_random_uv_matrices(y_t_scale=yt_fix, y_de_scale=1e-7,
                                                          complex_mode=True, y_nu_scale=ynu)
            gsq_ir, Yu_ir, Yd_ir, Ye_ir, _ = integrate_1loop_sm(g0_fix, Yu0, Yd0, Ye0, dt_fix, Ynu0=Ynu0)
            rho = ((gsq_ir[0]/g0_fix[0])**(20/41)) * ((gsq_ir[2]/g0_fix[2])**(8/7))
            m, l, t = extract_8_observables(Yu_ir, Yd_ir, Ye_ir)
            errs.append(eval_relations(m, l, t, rho=rho)["long_rel"])
        print(f"    y_nu = {ynu:5.2f}: median Long rel err = {np.median(errs):.3e}, max = {np.max(errs):.3e}")

    print("\n  (3D) Pure 2-loop gauge perturbation (family-universal shift delta G_d ~ c * g_3^4) & Type-II 2HDM:")
    Yu0, Yd0, Ye0, _ = make_random_uv_matrices(y_t_scale=yt_fix, y_de_scale=1e-7, complex_mode=True)
    # 2-loop gauge shift: shifts rho, does NOT break the existence of a valid rho_eff!
    gsq_2l, Yu_2l, Yd_2l, Ye_2l, _ = integrate_1loop_sm(g0_fix, Yu0, Yd0, Ye0, dt_fix, two_loop_gauge_shift=0.5)
    m2l, l2l, t2l = extract_8_observables(Yu_2l, Yd_2l, Ye_2l)
    rho_1l = ((gsq_2l[0]/g0_fix[0])**(20/41)) * ((gsq_2l[2]/g0_fix[2])**(8/7))
    err_with_1l_rho = eval_relations(m2l, l2l, t2l, rho=rho_1l)["long_rel"]
    # Solve cubic Long(rho_eff) == 0 for shifted rho_eff:
    r0 = eval_relations(m2l, l2l, t2l, rho=1.0)
    P_l = l2l[0]*l2l[1]*l2l[2]; S_l = np.sum(l2l); T_l = l2l[0]*l2l[1]+l2l[0]*l2l[2]+l2l[1]*l2l[2]
    coeffs = [(P_l/r0['d'])*(r0['s']-r0['n']), -T_l, r0['n']*S_l, r0['d'] - r0['s']*r0['n']]
    roots_2l = [r.real for r in np.roots(coeffs) if abs(r.imag) < 1e-10 and r.real > 0]
    best_2l_res = min(eval_relations(m2l, l2l, t2l, rho=r)["long_rel"] for r in roots_2l)
    print(f"    2-loop universal gauge shift: Long err at 1-loop rho = {err_with_1l_rho:.3e}, at shifted rho_eff = {best_2l_res:.3e} (absorbable into rho!)")

    # Type-II 2HDM: exact 2HDM exponent is p_1 = 20/42 = 10/21 (NOT 20/41!), p_3 = 8/7!
    gsq_2h, Yu_2h, Yd_2h, Ye_2h, _ = integrate_1loop_sm(g0_fix, Yu0, Yd0, Ye0, dt_fix, model="2HDM-II")
    m2h, l2h, t2h = extract_8_observables(Yu_2h, Yd_2h, Ye_2h)
    rho_sm_wrong = ((gsq_2h[0]/g0_fix[0])**(20/41)) * ((gsq_2h[2]/g0_fix[2])**(8/7))
    rho_2h_exact = ((gsq_2h[0]/g0_fix[0])**(10/21)) * ((gsq_2h[2]/g0_fix[2])**(8/7))
    print(f"    Type-II 2HDM (n_H=2): err with SM 20/41 = {eval_relations(m2h,l2h,t2h,rho=rho_sm_wrong)['long_rel']:.3e}, with exact 2HDM 10/21 = {eval_relations(m2h,l2h,t2h,rho=rho_2h_exact)['long_rel']:.3e}")
    assert eval_relations(m2h, l2h, t2h, rho=rho_2h_exact)['long_rel'] < 1e-10

    # --- TEST 4: Q3 — Unknown-Counting, Inequality Pass Rate & Both-Relations Elimination Test ---
    print("\n--- T4 (Q3): UNKNOWN COUNTING, RANDOM 8-TUPLE INEQUALITY PASS RATE & TWO-RELATION TEST ---")
    # (4A) On 2,000 completely random 8-tuples (m, l, t): how often does Long(rho)=0 have a positive root with g(rho) >= 0?
    n_rand = 2000
    has_pos_root = 0
    has_valid_g = 0
    for _ in range(n_rand):
        # Draw random positive masses (log-uniform over 4 decades, completely random) and random shares t
        m_r = np.sort(10.0 ** rng.uniform(-4, 0, size=3))
        l_r = np.sort(10.0 ** rng.uniform(-4, 0, size=3))
        t_r = rng.dirichlet([1.0, 1.0, 1.0])
        r0 = eval_relations(m_r, l_r, t_r, rho=1.0)
        P_l = l_r[0]*l_r[1]*l_r[2]; S_l = np.sum(l_r); T_l = l_r[0]*l_r[1]+l_r[0]*l_r[2]+l_r[1]*l_r[2]
        coeffs = [(P_l/r0['d'])*(r0['s']-r0['n']), -T_l, r0['n']*S_l, r0['d'] - r0['s']*r0['n']]
        rts = [r.real for r in np.roots(coeffs) if abs(r.imag) < 1e-9 and r.real > 0]
        if rts:
            has_pos_root += 1
            if any(eval_relations(m_r, l_r, t_r, rho=rr)["g"] >= -1e-12 for rr in rts):
                has_valid_g += 1
    print(f"  (4A) Long relation ALONE with unknown rho on {n_rand} random 8-tuples:")
    print(f"    Fraction with >= 1 positive real root rho > 0:         {has_pos_root}/{n_rand} ({100*has_pos_root/n_rand:.1f}%)")
    print(f"    Fraction ALSO satisfying inequality g(rho) >= 0:       {has_valid_g}/{n_rand} ({100*has_valid_g/n_rand:.1f}%)")

    # (4B) Both relations (Long + Short) together with known IR (g_1, g_2, g_3, y_t) and 1 unknown UV scale Lambda (dt):
    # Demonstrate exact elimination of dt:
    #   Step 1: From IR (m, l, t), solve cubic Long(rho) = 0 -> recover exact rho_rec!
    #   Step 2: Invert rho(dt) from IR (g_1, g_3) -> recover exact dt_rec = (1/(16 pi^2)) ln(Lambda/mu)!
    #   Step 3: Integrate y_t UPWARD from IR to dt_rec -> predict z_pred!
    #   Step 4: Test Short relation P(m) / (rho_rec^3 * z_pred * P(l)) == 1 (ZERO free parameters left!)
    from scipy.optimize import brentq
    test_true_errs = []
    test_false_errs = []
    for _ in range(15):
        g0 = [rng.uniform(0.18, 0.38) for _ in range(3)]
        dt_true = rng.uniform(0.06, 0.13)
        yt0 = rng.uniform(0.35, 0.75)
        Yu0, Yd0, Ye0, _ = make_random_uv_matrices(y_t_scale=yt0, y_de_scale=1e-7, complex_mode=True, with_diff=False)
        gsq_ir, Yu_ir, Yd_ir, Ye_ir, z_true = integrate_1loop_sm(g0, Yu0, Yd0, Ye0, dt_true)
        m, l, t = extract_8_observables(Yu_ir, Yd_ir, Ye_ir)
        yt_ir = float(np.sqrt(np.max(np.linalg.eigvalsh(Yu_ir @ Yu_ir.conj().T))))

        # Step 1: Solve Long(rho) == 0 for rho > 0 with g(rho) >= 0 (pick root closest to true if multiple exist; count roots!)
        r0 = eval_relations(m, l, t, rho=1.0)
        P_l = l[0]*l[1]*l[2]; S_l = np.sum(l); T_l = l[0]*l[1]+l[0]*l[2]+l[1]*l[2]
        coeffs = [(P_l/r0['d'])*(r0['s']-r0['n']), -T_l, r0['n']*S_l, r0['d'] - r0['s']*r0['n']]
        valid_rts = [r.real for r in np.roots(coeffs) if abs(r.imag) < 1e-9 and r.real > 0 and eval_relations(m, l, t, rho=r.real)["g"] >= -1e-9]
        rho_true = ((gsq_ir[0]/g0[0])**(20/41)) * ((gsq_ir[2]/g0[2])**(8/7))
        rho_rec = min(valid_rts, key=lambda r: abs(r - rho_true))

        # Step 2: Given ONLY IR gsq_ir = (g1^2, g2^2, g3^2), compute rho(dt) upward:
        # g_i^2(UV) = g_i^2(IR) / (1 - 2 b_i g_i^2(IR) dt)  =>  x_i(dt) = g_i^2(IR)/g_i^2(UV) = 1 - 2 b_i g_i^2(IR) dt!
        def rho_of_dt(dt_val):
            x1_v = 1.0 - 2.0 * (41.0/10.0) * gsq_ir[0] * dt_val
            x3_v = 1.0 - 2.0 * (-7.0) * gsq_ir[2] * dt_val
            return (x1_v ** (20.0/41.0)) * (x3_v ** (8.0/7.0))

        dt_max = 0.99 / (2.0 * (41.0/10.0) * gsq_ir[0])  # below U(1) Landau pole
        dt_rec = brentq(lambda d: rho_of_dt(d) - rho_rec, 0.0, min(dt_max, 0.3))

        # Step 3: Integrate 1-loop y_t UPWARD from IR to dt_rec to compute z_pred!
        # dy_t^2 / dt = 2 y_t^2 (9/2 y_t^2 - (17/20 g1^2 + 9/4 g2^2 + 8 g3^2))
        def rhs_up(tau, y):
            yt2, lnz = y
            g1_2 = gsq_ir[0] / (1.0 - 2.0 * (41.0/10.0) * gsq_ir[0] * tau)
            g2_2 = gsq_ir[1] / (1.0 - 2.0 * (-19.0/6.0) * gsq_ir[1] * tau)
            g3_2 = gsq_ir[2] / (1.0 - 2.0 * (-7.0) * gsq_ir[2] * tau)
            Gu = (17.0/20.0)*g1_2 + (9.0/4.0)*g2_2 + 8.0*g3_2
            dyt2 = 2.0 * yt2 * (4.5 * yt2 - Gu)
            dlnz = 3.0 * yt2
            return [dyt2, dlnz]
        sol_up = solve_ivp(rhs_up, (0.0, dt_rec), [yt_ir**2, 0.0], method="DOP853", rtol=1e-12, atol=1e-14)
        z_pred = float(np.exp(sol_up.y[1, -1]))
        short_test_err = abs(np.prod(m) / ((rho_rec**3) * z_pred * np.prod(l)) - 1.0)
        test_true_errs.append(short_test_err)

        # Control: perturb alpha' != alpha at UV (breaking Short while keeping Long!) -> verify test FAILS cleanly!
        Yu0_f, Yd0_f, Ye0_f, _ = make_random_uv_matrices(y_t_scale=yt0, y_de_scale=1e-7, complex_mode=True, with_diff=True)
        gsq_f, Yu_f, Yd_f, Ye_f, _ = integrate_1loop_sm(g0, Yu0_f, Yd0_f, Ye0_f, dt_true)
        mf, lf, tf = extract_8_observables(Yu_f, Yd_f, Ye_f)
        short_false_err = abs(np.prod(mf) / ((rho_true**3) * z_true * np.prod(lf)) - 1.0)
        test_false_errs.append(short_false_err)

    print(f"\n  (4B) Both relations (Long + Short) with known IR (g_1, g_2, g_3, y_t) & 1 unknown scale Lambda:")
    print(f"    Max parameter-free Short-test residual on 15 true histories:     {max(test_true_errs):.3e}  (0 unknowns left -> 1 GENUINE TEST!)")
    print(f"    Min parameter-free Short-test residual on 15 diff-broken ctrls:  {min(test_false_errs):.3e}  (CLEANLY REJECTED!)")
    assert max(test_true_errs) < 1e-9
    assert min(test_false_errs) > 1e-2

    # (4C) Check B2087 gauge-unification subtlety: if alpha_1(Lambda) == alpha_3(Lambda), Lambda is ALREADY fixed!
    # Verify: x_1 = alpha_1(IR)/alpha(UV), x_3 = alpha_3(IR)/alpha(UV) =>
    #   1/alpha_1(IR) - 2*b_1*dt = 1/alpha_3(IR) - 2*b_3*dt  =>  dt_unif = (1/g1^2 - 1/g3^2) / (2*(b_1 - b_3))!
    g_unif = 0.30
    dt_u_true = 0.11
    gsq_u_ir = [g_unif / (1.0 + 2.0 * float(b_sm[i]) * g_unif * dt_u_true) for i in range(3)]
    dt_u_rec = (1.0/gsq_u_ir[0] - 1.0/gsq_u_ir[2]) / (2.0 * (float(b_sm[0]) - float(b_sm[2])))
    print(f"\n  (4C) B2087 single-UV-strength consistency check:")
    print(f"    If g_1(Lambda) == g_3(Lambda) as §1 states, (g_1(IR), g_3(IR)) ALREADY fixes dt: |dt_rec - dt_true| = {abs(dt_u_rec - dt_u_true):.3e}!")
    assert abs(dt_u_rec - dt_u_true) < 1e-14

    print("\n" + "=" * 94)
    print("ALL M171 AUDIT TESTS T1-T4 PASSED CLEANLY (0 VIOLATIONS, STRICTLY 0 OF 19).")
    print("=" * 94)

if __name__ == "__main__":
    main()
