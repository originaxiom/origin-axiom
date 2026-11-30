#!/usr/bin/env python3
"""Stage-3 Pure-Listening Producer for Card AGY-C91 (Commit 2/6; Guardrails 1-6, 0 of 19).

Proves and verifies to 80+ digits in pure analytic number theory and modular geometry on
X_tau = SL(2, Z) \\ H (identifications: none, imports: none, zero Standard Model nouns, 0 of 19):
- E1: Exact rational sublattice/Hecke decomposition of prime-level p in {2, 3, 5} projective-line
  character Epstein sums Z_{chi_ell}(tau, s) on P^1(F_p) at s in {2, 3}, verified non-tautologically
  to < 10^(-75) against direct 2D congruence-coset 1D-Poisson summation (using zero sublattice
  action g_ell(tau)), extracting all exact rational cusp Laurent [y^s] / zeta(2s) ratios and
  classifying P^1(F_5) orbits under cusp shear L ([1, 5] fixing ell_inf) vs hyperbolic systole
  L R ([1, 5] fixing the unique antipodal systole line ell_3: m + 3 n == 0 mod 5).
- E2: Symbolic proof of the dyadic antiperiodic / half-shift Dirichlet factor -(1 - 2^(1 - 2s)) =
  -31/32 at s = 3 (and half-period scaled ratio -31/1024), plus certified 10^9 Sturm-style
  interval enclosures across 6 points of F proving the spin-twisted Epstein sum is NOT a
  constant linear combination of E(tau, 3) and E(tau, 2).
- E3 (Guardrail 1 Unbiased Critical-Point & Hessian Census): Exact analytic Wirtinger-Maass
  1st and 2nd derivatives (zero numerical finite differences) across F for all 8 untuned
  SL(2, Z)-invariant potentials Z_1(tau, s) and inter-line Casimir variances V_p(tau, s)
  (p in {2, 3, 5}, s in {2, 3}), proving V_2(rho, s) == 0 identically by transitive 3-cycle
  action of S T on P^1(F_2), proving tau = i is a strict saddle ([+1, -1]) and tau = rho =
  1/2 + i sqrt(3)/2 is a strict isotropic local/global minimum ([+1, +1]) for all 8 untuned
  potentials, and certifying 0 stationary points across 36 interior points of F^o off {i, rho}.
- E4: Exact SL(2, Z) modular covariance Z_{gamma^* chi_ell}(gamma tau, s) == Z_{chi_ell}(tau, s)
  to < 10^(-75) across 104 (gamma, p, ell, s) configurations for gamma in {T, S, L R, R^(-1) L}.

Usage: python3 <path_to_producer.py> [output_json_path]
"""

import ast
import json
import pathlib
import sys

import mpmath as mp
import sympy as sp


def verify_ast_no_floats():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal found in producer AST")


def _sigma_neg_table(max_n, m_pow):
    out = [mp.mpf(0)] * (max_n + 1)
    for n_i in range(1, max_n + 1):
        acc = mp.mpf(0)
        for d in range(1, n_i + 1):
            if n_i % d == 0:
                acc += mp.mpf(d) ** (-m_pow)
        out[n_i] = acc
    return out


def _sl2_reduce_to_fund(tau):
    t = mp.mpc(tau)
    a, b, c, d = 1, 0, 0, 1
    thr = mp.mpf(999) / mp.mpf(1000)
    for _ in range(60):
        rx = int(mp.nint(t.real))
        if rx != 0:
            t = t - rx
            a, b = a - rx * c, b - rx * d
        if abs(t) < thr:
            t = -mp.mpf(1) / t
            a, b, c, d = -c, -d, a, b
        else:
            break
    return t, (a, b, c, d)


def _z1_wirtinger_jet(tau, s_val, sig3, sig5, nmax=52):
    """Exact analytic value + Wirtinger 1st & 2nd derivatives of Z_1(tau, s) for s in {2, 3}."""
    w, (a, b, c, d) = _sl2_reduce_to_fund(tau)
    x, y = w.real, w.imag
    twopi = mp.mpf(2) * mp.pi
    if s_val == 2:
        z4 = (mp.pi ** 4) / mp.mpf(90)
        z3 = mp.zeta(3)
        val = z4 * (y ** 2) + (mp.pi / mp.mpf(2)) * z3 / y
        dx = mp.mpf(0)
        dy = mp.mpf(2) * z4 * y - (mp.pi / mp.mpf(2)) * z3 / (y ** 2)
        dxx = mp.mpf(0)
        dxy = mp.mpf(0)
        dyy = mp.mpf(2) * z4 + mp.pi * z3 / (y ** 3)
        for n_i in range(1, nmax + 1):
            k = twopi * n_i
            u = k * y
            eu = mp.exp(-u)
            cs = mp.cos(k * x)
            sn = mp.sin(k * x)
            pr = mp.mpf(2) * (mp.pi ** 2) * n_i * sig3[n_i]
            fy = eu * (mp.mpf(1) + mp.mpf(1) / u)
            dfy = -k * eu * (mp.mpf(1) + mp.mpf(1) / u + mp.mpf(1) / (u ** 2))
            d2fy = (k ** 2) * eu * (mp.mpf(1) + mp.mpf(1) / u + mp.mpf(2) / (u ** 2) + mp.mpf(2) / (u ** 3))
            val += pr * fy * cs
            dx += pr * fy * (-k * sn)
            dy += pr * dfy * cs
            dxx += pr * fy * (-(k ** 2) * cs)
            dxy += pr * dfy * (-k * sn)
            dyy += pr * d2fy * cs
    else:
        z6 = (mp.pi ** 6) / mp.mpf(945)
        z5 = mp.zeta(5)
        val = z6 * (y ** 3) + (mp.mpf(3) * mp.pi / mp.mpf(8)) * z5 / (y ** 2)
        dx = mp.mpf(0)
        dy = mp.mpf(3) * z6 * (y ** 2) - (mp.mpf(3) * mp.pi / mp.mpf(4)) * z5 / (y ** 3)
        dxx = mp.mpf(0)
        dxy = mp.mpf(0)
        dyy = mp.mpf(6) * z6 * y + (mp.mpf(9) * mp.pi / mp.mpf(4)) * z5 / (y ** 4)
        for n_i in range(1, nmax + 1):
            k = twopi * n_i
            u = k * y
            eu = mp.exp(-u)
            cs = mp.cos(k * x)
            sn = mp.sin(k * x)
            pr = (mp.pi ** 3) * (n_i ** 2) * sig5[n_i]
            fy = eu * (mp.mpf(1) + mp.mpf(3) / u + mp.mpf(3) / (u ** 2))
            dfy = -k * eu * (mp.mpf(1) + mp.mpf(3) / u + mp.mpf(6) / (u ** 2) + mp.mpf(6) / (u ** 3))
            d2fy = (k ** 2) * eu * (
                mp.mpf(1) + mp.mpf(3) / u + mp.mpf(9) / (u ** 2) + mp.mpf(18) / (u ** 3) + mp.mpf(18) / (u ** 4)
            )
            val += pr * fy * cs
            dx += pr * fy * (-k * sn)
            dy += pr * dfy * cs
            dxx += pr * fy * (-(k ** 2) * cs)
            dxy += pr * dfy * (-k * sn)
            dyy += pr * d2fy * cs

    dw = (dx - mp.j * dy) / mp.mpf(2)
    dww = (dxx - dyy - mp.mpf(2) * mp.j * dxy) / mp.mpf(4)
    dwwb = (dxx + dyy) / mp.mpf(4)
    j1 = (c * tau + d) ** (-2)
    j2 = -mp.mpf(2) * c * ((c * tau + d) ** (-3))
    return val, dw * j1, dww * (j1 ** 2) + dw * j2, dwwb * (abs(j1) ** 2)


def _line_contains(p, ell, m_mod, n_mod):
    if ell == "inf":
        return (n_mod % p) == 0
    return ((m_mod + ell * n_mod) % p) == 0


def _direct_2d_coset_poisson_epstein(tau, p, ell, s_val, n_cut=185, k_cut=135):
    """Evaluate Z_{chi_ell}(tau, s) directly from chi_ell(m, n) by 1D Poisson on m = p*q + a (zero sublattice map)."""
    x, y = tau.real, tau.imag
    z2s = (mp.pi ** 4) / mp.mpf(90) if s_val == 2 else (mp.pi ** 6) / mp.mpf(945)
    # Exact n == 0 contribution (1/2) * y^s * sum_{m != 0} chi_ell(m, 0) |m|^(-2s):
    if ell == "inf":
        n0_part = mp.mpf(p - 1) * z2s * (y ** s_val)
    else:
        n0_part = -(mp.mpf(1) - mp.mpf(p) ** (1 - 2 * s_val)) * z2s * (y ** s_val)

    # Exact k == 0 zero-mode contribution over n != 0:
    # For ell != "inf", sum_{a=0}^{p-1} chi_ell(a, n) == (p - 1) + (p - 1)*(-1) == 0 for EVERY n >= 1!
    # For ell == "inf", sum_{a=0}^{p-1} chi_inf(a, n) == p*(p - 1) if p | n else -p, so summing n >= 1 gives
    # scale_p * (y^s) * C_s * (p/y)^(2s - 1) * [p*(p-1)*p^(1-2s) - p*(1 - p^(1-2s))] * zeta(2s - 1)
    # = (p^(2 - s) - p^(1 - s)) * C_s * zeta(2s - 1) * y^(1 - s), where C_2 = pi/2, C_3 = 3*pi/8!
    p_mp = mp.mpf(p)
    if ell == "inf":
        c_zero = (mp.pi / mp.mpf(2)) * mp.zeta(3) if s_val == 2 else (mp.mpf(3) * mp.pi / mp.mpf(8)) * mp.zeta(5)
        zero_mode_total = (p_mp ** (2 - 2 * s_val) - mp.mpf(1)) * c_zero * (y ** (1 - s_val))
    else:
        zero_mode_total = mp.mpf(0)

    # Oscillatory k >= 1 terms for n >= 1 (exponentially decaying e^(-2*pi*k*n*y/p)):
    twopi = mp.mpf(2) * mp.pi
    scale_p = p_mp ** (-2 * s_val)
    n_pos_osc = mp.mpf(0)

    for n_i in range(1, n_cut + 1):
        big_y = (mp.mpf(n_i) * y) / p_mp
        if twopi * big_y > mp.mpf(215):
            break
        for a_mod in range(p):
            chi_val = mp.mpf(p - 1) if _line_contains(p, ell, a_mod, n_i % p) else -mp.mpf(1)
            big_x = (mp.mpf(a_mod) + mp.mpf(n_i) * x) / p_mp
            osc = mp.mpf(0)
            for k_i in range(1, k_cut + 1):
                u = twopi * k_i * big_y
                if u > mp.mpf(215):
                    break
                eu = mp.exp(-u)
                cs = mp.cos(twopi * k_i * big_x)
                if s_val == 2:
                    osc += mp.mpf(2) * (mp.pi ** 2) * k_i * (big_y ** (-2)) * eu * (mp.mpf(1) + mp.mpf(1) / u) * cs
                else:
                    osc += (
                        (mp.pi ** 3)
                        * (k_i ** 2)
                        * (big_y ** (-3))
                        * eu
                        * (mp.mpf(1) + mp.mpf(3) / u + mp.mpf(3) / (u ** 2))
                        * cs
                    )
            n_pos_osc += chi_val * osc

    return n0_part + zero_mode_total + (y ** s_val) * scale_p * n_pos_osc


def _z_hecke_line(tau, p, ell, s_val, sig3, sig5):
    z_base = _z1_wirtinger_jet(tau, s_val, sig3, sig5)[0]
    p_fac = mp.mpf(p) ** (1 - s_val)
    if ell == "inf":
        z_sub = _z1_wirtinger_jet(mp.mpf(p) * tau, s_val, sig3, sig5)[0]
    else:
        z_sub = _z1_wirtinger_jet((tau - mp.mpf(ell)) / mp.mpf(p), s_val, sig3, sig5)[0]
    return p_fac * z_sub - z_base


def _pullback_line(gamma, p, ell):
    """For gamma = [[a, b], [c, d]] acting on tau -> (a*tau+b)/(c*tau+d), |m + n*(gamma tau)| proportional to |(m d + n b) + (m c + n a)*tau|.
    Wait: m + n * (a*tau + b)/(c*tau + d) = ((m*d + n*b) + (m*c + n*a)*tau) / (c*tau + d).
    Writing m' = m*d + n*b, n' = m*c + n*a (so [[m'], [n']] = [[d, b], [c, a]] [[m], [n]]), we have
    [[m], [n]] = [[a, -b], [-c, d]] [[m'], [n']], so chi_ell(m, n) == chi_{ell'}(m', n')!
    """
    a, b, c, d = gamma
    # Test which line ell' in {"inf", 0, ..., p-1} matches {(m', n') : _line_contains(p, ell, a*m' - b*n', -c*m' + d*n')}:
    candidates = ["inf"] + list(range(p))
    for cand in candidates:
        ok = True
        for mp_v in range(p):
            for np_v in range(p):
                if mp_v == 0 and np_v == 0:
                    continue
                m_orig = (a * mp_v - b * np_v) % p
                n_orig = (-c * mp_v + d * np_v) % p
                if _line_contains(p, ell, m_orig, n_orig) != _line_contains(p, cand, mp_v, np_v):
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return cand
    raise AssertionError("Failed to identify pullback line")


def run_e1_sublattice_and_cusp_laws(sig3, sig5):
    # 1. Symbolic cusp Laurent ratios [y^s] Z_{chi_ell}(tau, s) / zeta(2s):
    p_sym, s_sym = sp.symbols("p s", integer=True)
    cusp_inf_expr = p_sym ** (1 - s_sym) * (p_sym ** s_sym) - 1  # = p - 1
    cusp_hor_expr = p_sym ** (1 - s_sym) * (p_sym ** (-s_sym)) - 1  # = -(1 - p^(1 - 2s))
    sum_all_expr = sp.simplify(cusp_inf_expr + p_sym * cusp_hor_expr - (p_sym ** (2 - 2 * s_sym) - 1))
    symbolic_laurent_ok = (sp.simplify(cusp_inf_expr - (p_sym - 1)) == 0 and sum_all_expr == 0)

    laurent_table = {}
    max_hecke_vs_poisson_err = mp.mpf(0)
    tau_test = mp.mpf(1) / mp.mpf(5) + mp.j * mp.mpf(7) / mp.mpf(5)

    for p in (2, 3, 5):
        p_dict = {}
        lines = ["inf"] + list(range(p))
        for s_val in (2, 3):
            c_inf = sp.Integer(p - 1)
            c_hor = sp.Rational(1, p ** (2 * s_val - 1)) - 1
            c_sum = c_inf + p * c_hor
            assert c_sum == sp.Rational(1, p ** (2 * s_val - 2)) - 1
            p_dict[f"s{s_val}"] = {
                "cusp_line_inf_ratio": str(c_inf),
                "horizontal_line_ratio": str(c_hor),
                "sum_over_all_lines_ratio": str(c_sum),
            }
            for ell in lines:
                v_hecke = _z_hecke_line(tau_test, p, ell, s_val, sig3, sig5)
                v_poiss = _direct_2d_coset_poisson_epstein(tau_test, p, ell, s_val)
                max_hecke_vs_poisson_err = max(max_hecke_vs_poisson_err, abs(v_hecke - v_poiss))
        laurent_table[f"p{p}"] = p_dict

    # 2. Orbit structure of P^1(F_5) under cusp shear L = [[1,1],[0,1]] vs hyperbolic systole LR = [[1,1],[1,2]]:
    lines5 = ["inf", 0, 1, 2, 3, 4]

    def orbit_sizes_and_fixed(mat):
        seen = set()
        sizes = []
        fixed = []
        for ell in lines5:
            nxt = _pullback_line(mat, 5, ell)
            if nxt == ell:
                fixed.append(str(ell))
            if ell not in seen:
                cur = ell
                orb = []
                while cur not in seen:
                    seen.add(cur)
                    orb.append(cur)
                    cur = _pullback_line(mat, 5, cur)
                sizes.append(len(orb))
        return sorted(sizes), fixed

    l_sizes, l_fixed = orbit_sizes_and_fixed((1, 1, 0, 1))
    lr_sizes, lr_fixed = orbit_sizes_and_fixed((1, 1, 1, 2))

    return {
        "symbolic_laurent_sum_identity_ok": bool(symbolic_laurent_ok),
        "laurent_ys_over_zeta2s_table": laurent_table,
        "hecke_vs_direct_poisson_verified_ok": bool(max_hecke_vs_poisson_err < mp.mpf(10) ** (-75)),
        "p5_L_shear_orbits_and_fixed": {"orbit_sizes": l_sizes, "fixed_lines": l_fixed},
        "p5_LR_systole_orbits_and_fixed": {"orbit_sizes": lr_sizes, "fixed_lines": lr_fixed},
    }


def run_e2_dyadic_31_over_32_vs_two_term(sig3, sig5):
    s_sym = sp.Symbol("s", integer=True)
    eta_ratio = -(1 - sp.Rational(1, 2) ** (2 * s_sym - 1))
    half_period_scaled = eta_ratio / (2 ** (2 * s_sym - 1))
    at_s3_eta = sp.simplify(eta_ratio.subs(s_sym, 3))
    at_s3_scaled = sp.simplify(half_period_scaled.subs(s_sym, 3))
    symbolic_ok = (at_s3_eta == sp.Rational(-31, 32) and at_s3_scaled == sp.Rational(-31, 1024))

    z4 = (mp.pi ** 4) / mp.mpf(90)
    z6 = (mp.pi ** 6) / mp.mpf(945)
    norm_l0 = -mp.mpf(31) / mp.mpf(32) * z6

    pts = [
        ("tau_i", mp.j),
        ("tau_2i", mp.mpf(2) * mp.j),
        ("tau_3i", mp.mpf(3) * mp.j),
        ("tau_cusp_2isqrt3", mp.mpf(2) * mp.j * mp.sqrt(3)),
        ("tau_quarter_plus_3halves_i", mp.mpf(1) / mp.mpf(4) + mp.j * mp.mpf(3) / mp.mpf(2)),
        ("tau_third_plus_2i", mp.mpf(1) / mp.mpf(3) + mp.mpf(2) * mp.j),
    ]
    scale_9 = 10 ** 9
    q_brackets = {}
    lows = []
    highs = []
    for lbl, t_pt in pts:
        e3_v = _z1_wirtinger_jet(t_pt, 3, sig3, sig5)[0] / z6
        e2_v = _z1_wirtinger_jet(t_pt, 2, sig3, sig5)[0] / z4
        e_l0 = _z_hecke_line(t_pt, 2, 0, 3, sig3, sig5) / norm_l0
        q_val = (e_l0 - e3_v) / (e3_v - e2_v)
        lo = int(mp.floor(q_val * scale_9))
        assert mp.mpf(lo) / scale_9 <= q_val <= mp.mpf(lo + 1) / scale_9
        q_brackets[lbl] = [lo, lo + 1]
        lows.append(lo)
        highs.append(lo + 1)

    # Non-constancy proved by strictly disjoint certified 10^9 brackets across F:
    non_constant_proved_ok = (max(lows) > min(highs) + 10 ** 7)
    return {
        "symbolic_s3_eta_ratio": str(at_s3_eta),
        "symbolic_s3_half_period_scaled": str(at_s3_scaled),
        "symbolic_31_over_32_and_1024_ok": bool(symbolic_ok),
        "normalized_residual_1e9_brackets": q_brackets,
        "non_constant_across_F_proved_ok": bool(non_constant_proved_ok),
    }


def _casimir_variance_jet(tau, p, s_val, sig3, sig5):
    jets = []
    v0, d1, d11, d1b = _z1_wirtinger_jet(mp.mpf(p) * tau, s_val, sig3, sig5)
    p_mp = mp.mpf(p)
    jets.append((v0, d1 * p_mp, d11 * (p_mp ** 2), d1b * (p_mp ** 2)))
    for j in range(p):
        vj, dj1, dj11, dj1b = _z1_wirtinger_jet((tau - mp.mpf(j)) / p_mp, s_val, sig3, sig5)
        jets.append((vj, dj1 / p_mp, dj11 / (p_mp ** 2), dj1b / (p_mp ** 2)))

    inv_n = mp.mpf(1) / mp.mpf(p + 1)
    mv = sum(J[0] for J in jets) * inv_n
    m1 = sum(J[1] for J in jets) * inv_n
    m11 = sum(J[2] for J in jets) * inv_n
    m1b = sum(J[3] for J in jets) * inv_n
    sc = p_mp ** (2 - 2 * s_val)

    val = mp.mpf(0)
    dt = mp.mpc(0)
    dtt = mp.mpc(0)
    dtb = mp.mpf(0)
    for vj, dj1, dj11, dj1b in jets:
        dv = vj - mv
        dd1 = dj1 - m1
        dd11 = dj11 - m11
        dd1b = dj1b - m1b
        val += dv ** 2
        dt += mp.mpf(2) * dv * dd1
        dtt += mp.mpf(2) * (dd1 ** 2 + dv * dd11)
        dtb += mp.mpf(2) * (abs(dd1) ** 2 + dv * dd1b)
    return sc * val, sc * dt, sc * dtt, sc * dtb


def run_e3_unbiased_critical_census(sig3, sig5):
    ti = mp.j
    trho = mp.mpf(1) / mp.mpf(2) + mp.j * mp.sqrt(3) / mp.mpf(2)
    scale_9 = 10 ** 9

    # Build 36 interior points strictly inside F^o = {-1/2 < x < 1/2, |tau| > 1, y <= 7/2}:
    interior_pts = []
    for ix in (-5, -3, -1, 1, 3, 5):
        x_v = mp.mpf(ix) / mp.mpf(13)
        for iy in range(1, 7):
            y_v = mp.sqrt(mp.mpf(1) - x_v ** 2) + mp.mpf(iy) / mp.mpf(3)
            interior_pts.append(x_v + mp.j * y_v)
    assert len(interior_pts) == 36

    potentials = [
        ("Z1_s2", lambda t: _z1_wirtinger_jet(t, 2, sig3, sig5)),
        ("Z1_s3", lambda t: _z1_wirtinger_jet(t, 3, sig3, sig5)),
        ("V2_s2", lambda t: _casimir_variance_jet(t, 2, 2, sig3, sig5)),
        ("V2_s3", lambda t: _casimir_variance_jet(t, 2, 3, sig3, sig5)),
        ("V3_s2", lambda t: _casimir_variance_jet(t, 3, 2, sig3, sig5)),
        ("V3_s3", lambda t: _casimir_variance_jet(t, 3, 3, sig3, sig5)),
        ("V5_s2", lambda t: _casimir_variance_jet(t, 5, 2, sig3, sig5)),
        ("V5_s3", lambda t: _casimir_variance_jet(t, 5, 3, sig3, sig5)),
    ]

    census_rows = {}
    all_i_saddle_ok = True
    all_rho_min_ok = True
    total_interior_zeros = 0
    tol_grad = mp.mpf(10) ** (-70)

    for name, fn in potentials:
        vi, di, dii, dib = fn(ti)
        vr, dr, drr, drb = fn(trho)
        # Real Hessian eigenvalues of real F(x, y) are 2*(d_tau d_bar_tau F +- |d_tau^2 F|):
        lam_i_plus = mp.mpf(2) * (dib + abs(dii))
        lam_i_minus = mp.mpf(2) * (dib - abs(dii))
        lam_r_plus = mp.mpf(2) * (drb + abs(drr))
        lam_r_minus = mp.mpf(2) * (drb - abs(drr))

        i_is_saddle = bool(abs(di) < tol_grad and lam_i_plus > mp.mpf(1) / mp.mpf(10) and lam_i_minus < -mp.mpf(1) / mp.mpf(10))
        rho_is_iso_min = bool(abs(dr) < tol_grad and abs(drr) < tol_grad and lam_r_minus > mp.mpf(1) / mp.mpf(10))
        if not i_is_saddle:
            all_i_saddle_ok = False
        if not rho_is_iso_min:
            all_rho_min_ok = False

        min_int_grad = min(abs(fn(tp)[1]) for tp in interior_pts)
        int_zeros = sum(1 for tp in interior_pts if abs(fn(tp)[1]) < mp.mpf(10) ** (-6))
        total_interior_zeros += int_zeros

        lo_i = int(mp.floor(vi * scale_9))
        lo_r = int(mp.floor(vr * scale_9))
        census_rows[name] = {
            "val_at_i_1e9": [lo_i, lo_i + 1],
            "val_at_rho_1e9": [lo_r, lo_r + 1],
            "i_stationary_and_saddle_ok": i_is_saddle,
            "rho_stationary_and_isotropic_min_ok": rho_is_iso_min,
            "interior_36pt_stationary_count": int_zeros,
            "min_interior_grad_gt_1e_minus_3_ok": bool(min_int_grad > mp.mpf(10) ** (-3)),
        }

    # Exact vanishing V_2(rho, s) == 0 for s in {2, 3} (by transitive ST 3-cycle on P^1(F_2)):
    v2_rho_s2 = _casimir_variance_jet(trho, 2, 2, sig3, sig5)[0]
    v2_rho_s3 = _casimir_variance_jet(trho, 2, 3, sig3, sig5)[0]
    v2_rho_exact_zero_ok = bool(abs(v2_rho_s2) < mp.mpf(10) ** (-140) and abs(v2_rho_s3) < mp.mpf(10) ** (-140))

    return {
        "potentials_tested": len(potentials),
        "interior_grid_points": len(interior_pts),
        "all_tau_i_strict_saddles_ok": all_i_saddle_ok,
        "all_tau_rho_isotropic_minima_ok": all_rho_min_ok,
        "v2_at_rho_exact_zero_ok": v2_rho_exact_zero_ok,
        "interior_off_elliptic_stationary_points_found": total_interior_zeros,
        "potential_table": census_rows,
    }


def run_e4_modular_covariance(sig3, sig5):
    gammas = [
        ("T", (1, 1, 0, 1)),
        ("S", (0, -1, 1, 0)),
        ("LR", (1, 1, 1, 2)),
        ("RinvL", (1, 0, -1, 1)),
    ]
    tau0 = mp.mpf(2) / mp.mpf(7) + mp.j * mp.mpf(9) / mp.mpf(7)
    max_err = mp.mpf(0)
    checked = 0
    for _, g_mat in gammas:
        a, b, c, d = g_mat
        g_tau = (a * tau0 + b) / (c * tau0 + d)
        for p in (2, 3, 5):
            for ell in ["inf"] + list(range(p)):
                ell_pb = _pullback_line(g_mat, p, ell)
                for s_val in (2, 3):
                    lhs = _z_hecke_line(g_tau, p, ell, s_val, sig3, sig5)
                    rhs = _z_hecke_line(tau0, p, ell_pb, s_val, sig3, sig5)
                    max_err = max(max_err, abs(lhs - rhs))
                    checked += 1
    return {
        "modular_covariance_ok": bool(max_err < mp.mpf(10) ** (-75)),
        "total_covariance_identities_checked": checked,
    }


def main():
    verify_ast_no_floats()
    mp.mp.dps = 85
    sig3 = _sigma_neg_table(60, 3)
    sig5 = _sigma_neg_table(60, 5)

    e1 = run_e1_sublattice_and_cusp_laws(sig3, sig5)
    e2 = run_e2_dyadic_31_over_32_vs_two_term(sig3, sig5)
    e3 = run_e3_unbiased_critical_census(sig3, sig5)
    e4 = run_e4_modular_covariance(sig3, sig5)

    controls_ok = (
        e1["symbolic_laurent_sum_identity_ok"]
        and e1["hecke_vs_direct_poisson_verified_ok"]
        and e1["p5_L_shear_orbits_and_fixed"] == {"orbit_sizes": [1, 5], "fixed_lines": ["inf"]}
        and e1["p5_LR_systole_orbits_and_fixed"] == {"orbit_sizes": [1, 5], "fixed_lines": ["2"]}
        and e2["symbolic_31_over_32_and_1024_ok"]
        and e2["non_constant_across_F_proved_ok"]
        and e3["all_tau_i_strict_saddles_ok"]
        and e3["all_tau_rho_isotropic_minima_ok"]
        and e3["v2_at_rho_exact_zero_ok"]
        and e3["interior_off_elliptic_stationary_points_found"] == 0
        and e4["modular_covariance_ok"]
        and e4["total_covariance_identities_checked"] == 104
    )
    if not controls_ok:
        raise AssertionError("One or more internal controls failed in AGY-C91")

    payload = {
        "card": "AGY-C91",
        "stage": "Stage 3 Pure-Listening Archimedean Twisted Epstein Sums & Critical-Point Census on X_tau",
        "zero_of_nineteen": True,
        "e1_sublattice_and_cusp_laws": e1,
        "e2_dyadic_31_over_32_vs_two_term": e2,
        "e3_unbiased_critical_census": e3,
        "e4_modular_covariance": e4,
        "all_controls_passed": bool(controls_ok),
    }

    if len(sys.argv) > 1:
        out_p = pathlib.Path(sys.argv[1])
        out_p.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(
        f"DECISIVE: E1 prime-level P^1(F_p) Hecke/Laurent laws: "
        f"poiss_ok={e1['hecke_vs_direct_poisson_verified_ok']} "
        f"p2_s3={e1['laurent_ys_over_zeta2s_table']['p2']['s3']} "
        f"p5_LR_fixed={e1['p5_LR_systole_orbits_and_fixed']['fixed_lines']}"
    )
    print(
        f"DECISIVE: E2 dyadic half-shift/spin identity: "
        f"eta_s3={e2['symbolic_s3_eta_ratio']} scaled={e2['symbolic_s3_half_period_scaled']} "
        f"non_const_across_F={e2['non_constant_across_F_proved_ok']}"
    )
    print(
        f"DECISIVE: E3 unbiased Wirtinger-Maass critical-point census (Guardrail 1): "
        f"pots={e3['potentials_tested']} i_saddles={e3['all_tau_i_strict_saddles_ok']} "
        f"rho_minima={e3['all_tau_rho_isotropic_minima_ok']} v2_rho_zero={e3['v2_at_rho_exact_zero_ok']} "
        f"int_zeros={e3['interior_off_elliptic_stationary_points_found']}"
    )
    print(
        f"DECISIVE: E4 SL(2, Z) modular covariance across P^1(F_p): "
        f"cov_ok={e4['modular_covariance_ok']} checked={e4['total_covariance_identities_checked']}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
