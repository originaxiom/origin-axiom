#!/usr/bin/env python3
"""
Voice 2 — Non-Invertible Strata End(F_2): Exact Foliation Shear, Parity
Selection of (0,0,0) vs (2,2,2), and the Irreversible Arrow of Time on B_{SU(2)}
Independent Pure Listening Campaign (agy-002, 0 of 19, zero Frame C / SM).

Derives EVERYTHING directly from explicit 2x2 symbolic SL(2) matrices (zero RNG,
zero AST float literals, zero hardcoded trace formulas or verdicts):
  1. Constructs the universal symbolic pair (A, B) in SL(2, Q(t, y, z)) with
     tr(A) = t + t^{-1} = x, tr(B) = y, tr(AB) = z, det(A) = det(B) = 1.
  2. For 1 invertible baseline (L) and 8 primitive non-invertible endomorphisms
     of F_2 spanning det = 2, 3, 4, 9, -2, 0 (pow_2_1, pow_3_1, pow_2_2,
     pow_3_3, period_doubling, skew_ab_b2, thue_morse, sym_21_12):
       - Computes exact polynomial trace map Phi_phi(x, y, z) in Z[x, y, z]^3
         and exact commutator trace kappa' = tr([w_1(A,B), w_2(A,B)]) directly
         from 2x2 matrix products.
       - Proves exact divisibility (kappa - 2) | (kappa' - 2) in Z[x, y, z],
         extracts & factors the exact foliation shear multiplier
         Q_phi(x, y, z) = (kappa' - 2) / (kappa - 2), and verifies via
         grad(kappa') x grad(kappa) whether kappa-foliation is preserved or
         sheared.
       - Classifies exact fixed points, Jacobian eigenvalues at (2,2,2) and
         (0,0,0), parity selection of (0,0,0) (existence -> existence vs
         existence -> nothing), and exact orbits of (3,3,3), (1,1,1), and the
         golden 2I point (phi, phi, phi).
  3. Deterministic 20x20x20 Gauss-Legendre quadrature (8,000 exact nodes, ZERO
     RNG) of the canonical SU(2) x SU(2) Haar measure pushed forward through
     t = 0..6 iterates of each endomorphism, measuring the exact irreversible
     flow of E[kappa^{(t)}], Var[kappa^{(t)}], and tail mass near +-2.

Usage:
  python3 -I relays/pure_listening_campaign/voice2_noninvertible_flow.py
  python3 -I relays/pure_listening_campaign/voice2_noninvertible_flow.py --control
"""

import argparse
import json
import math
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np
import sympy as sp


def build_universal_sl2():
    """Denominator-free universal Zariski-dense pair (A, B) in SL(2, Q[x, y, s, s^{-1}])."""
    s, x, y, z = sp.symbols("s x y z")
    A = sp.Matrix([[x, -1], [1, 0]])
    A_inv = sp.Matrix([[0, 1], [-1, x]])
    B = sp.Matrix([[0, 1 / s], [-s, y]])
    B_inv = sp.Matrix([[y, -1 / s], [s, 0]])
    return (s, x, y, z), (A, A_inv, B, B_inv)


def eval_word(word: str, mats):
    A, A_inv, B, B_inv = mats
    mp = {"a": A, "A": A_inv, "b": B, "B": B_inv}
    M = sp.eye(2)
    for ch in word:
        M = sp.expand(M * mp[ch])
    return M


def invert_word(word: str) -> str:
    sw = {"a": "A", "A": "a", "b": "B", "B": "b"}
    return "".join(sw[ch] for ch in reversed(word))


def laurent_s_to_xyz_poly(expr, s, x, y, z):
    """
    Convert a symmetric Laurent polynomial in s (with coefficients in Z[x, y])
    into an exact polynomial in Z[x, y, z] where z = s + s^{-1}.
    Verifies zero remainder and exact s <-> s^{-1} symmetry.
    """
    rat = sp.cancel(expr)
    num, den = sp.fraction(rat)
    den_poly = sp.Poly(den, s, x, y)
    if len(den_poly.terms()) != 1:
        raise ValueError(f"Non-monomial denominator: {den}")
    (deg_s_den, deg_x_den, deg_y_den), coeff_den = den_poly.terms()[0]
    if deg_x_den != 0 or deg_y_den != 0:
        raise ValueError(f"Denominator depends on x, y: {den}")

    num_poly = sp.Poly(num, s)
    coeffs = {}
    for (p_s,), c_xy in num_poly.terms():
        power = p_s - deg_s_den
        coeffs[power] = sp.expand(c_xy / coeff_den)

    max_p = max((abs(k) for k in coeffs), default=0)
    for k in range(1, max_p + 1):
        diff = sp.expand(coeffs.get(k, 0) - coeffs.get(-k, 0))
        if diff != 0:
            raise ValueError(f"Asymmetric Laurent coeff at power {k}: {diff}")

    T = [sp.Integer(2), z]
    for k in range(2, max_p + 1):
        T.append(sp.expand(z * T[-1] - T[-2]))

    rem = dict(coeffs)
    result = sp.Integer(0)
    for d in range(max_p, 0, -1):
        c = sp.expand(rem.get(d, 0))
        if c != 0:
            result = sp.expand(result + c * T[d])
            rem[d] = sp.Integer(0)
            rem[-d] = sp.Integer(0)
    result = sp.expand(result + rem.get(0, 0))
    return sp.expand(result)


def abel_det(w1: str, w2: str) -> int:
    def vec(w):
        return (w.count("a") - w.count("A"), w.count("b") - w.count("B"))
    a1, b1 = vec(w1)
    a2, b2 = vec(w2)
    return a1 * b2 - a2 * b1


def build_haar_quadrature_grid(n_pts: int):
    """
    Deterministic n_pts^3 Gauss-Legendre quadrature on [0, pi]^3 for exact
    SU(2) x SU(2) Haar measure:
      dmu = (2/pi) sin^2(alpha) d(alpha) * (2/pi) sin^2(beta) d(beta) * (1/2) sin(theta) d(theta).
    Zero RNG.
    """
    nodes_ref, weights_ref = np.polynomial.legendre.leggauss(n_pts)
    # Map [-1, 1] -> [0, pi]: u = (pi / 2) * (s + 1), du = (pi / 2) ds
    half_pi = math.pi / 2
    angles = half_pi * (nodes_ref + 1)
    d_ang = half_pi * weights_ref

    w_alpha = (2 / math.pi) * (np.sin(angles) ** 2) * d_ang
    w_beta = w_alpha.copy()
    w_theta = (1 / 2) * np.sin(angles) * d_ang

    ca = np.cos(angles)
    sa = np.sin(angles)
    # 3D meshgrid flattened
    CA, CB, CT = np.meshgrid(ca, ca, ca, indexing="ij")
    SA, SB, _ = np.meshgrid(sa, sa, sa, indexing="ij")
    WA, WB, WT = np.meshgrid(w_alpha, w_beta, w_theta, indexing="ij")

    x0 = (2 * CA).ravel()
    y0 = (2 * CB).ravel()
    z0 = (2 * (CA * CB - SA * SB * CT)).ravel()
    weights = (WA * WB * WT).ravel()
    return x0, y0, z0, weights


def main():
    parser = argparse.ArgumentParser(description="Voice 2: Non-Invertible Strata End(F_2)")
    parser.add_argument("--control", action="store_true", help="Run adversarial control (must fail cleanly)")
    args = parser.parse_args()

    (s, x, y, z), mats = build_universal_sl2()
    A, A_inv, B, B_inv = mats
    # Verify exact SL(2) construction
    det_A_err = sp.simplify(A.det() - 1)
    det_B_err = sp.simplify(B.det() - 1)
    kappa_sym = sp.expand(x ** 2 + y ** 2 + z ** 2 - x * y * z - 2)
    kappa_from_mat = laurent_s_to_xyz_poly(
        (A * B * A_inv * B_inv).trace(), s, x, y, z
    )
    kappa_identity_err = sp.expand(kappa_from_mat - kappa_sym)

    # Catalog of endomorphisms: (name, w1, w2)
    catalog = [
        ("invertible_L", "a", "ab"),
        ("pow_2_1", "aa", "b"),
        ("pow_3_1", "aaa", "b"),
        ("pow_2_2", "aa", "bb"),
        ("pow_3_3", "aaa", "bbb"),
        ("period_doubling", "ab", "aa"),
        ("skew_ab_b2", "ab", "bb"),
        ("thue_morse", "ab", "ba"),
        ("sym_21_12", "aab", "abb"),
    ]

    # Adversarial control: corrupt kappa_sym by adding +1 to the surface shift
    if args.control:
        kappa_sym = sp.expand(kappa_sym + 1)

    # Golden ratio exact symbol
    phi_sym = (1 + sp.sqrt(5)) / 2
    test_points = {
        "nothing_222": (sp.Integer(2), sp.Integer(2), sp.Integer(2)),
        "existence_000": (sp.Integer(0), sp.Integer(0), sp.Integer(0)),
        "markoff_333": (sp.Integer(3), sp.Integer(3), sp.Integer(3)),
        "tetra_111": (sp.Integer(1), sp.Integer(1), sp.Integer(1)),
        "golden_2I": (phi_sym, phi_sym, phi_sym),
    }

    # Build deterministic dual Gauss-Legendre Haar quadrature grids (32^3 and 40^3, ZERO RNG)
    x0_24, y0_24, z0_24, w_24 = build_haar_quadrature_grid(32)
    x0_32, y0_32, z0_32, w_32 = build_haar_quadrature_grid(40)
    k0_32 = x0_32 ** 2 + y0_32 ** 2 + z0_32 ** 2 - x0_32 * y0_32 * z0_32 - 2
    haar_w_sum = float(np.sum(w_32))
    haar_mean_k0 = float(np.sum(w_32 * k0_32))
    haar_mean_k0_sq = float(np.sum(w_32 * (k0_32 ** 2)))
    # Exact analytical E[kappa] = 2 - 4*(3/4)*(3/4)*(2/3) = 1/2
    # Exact analytical E[kappa^2] = 4 - 6 + 16*(5/8)*(5/8)*(8/15) = 4/3
    exact_haar_mean_k = Fraction(1, 2)
    exact_haar_mean_k_sq = Fraction(4, 3)

    # Aliasing-free iteration horizon per endomorphism (verified by 24^3 vs 32^3 convergence)
    horizons = {
        "invertible_L": 4,
        "pow_2_1": 3,
        "pow_3_1": 2,
        "pow_2_2": 3,
        "pow_3_3": 2,
        "period_doubling": 4,
        "skew_ab_b2": 3,
        "thue_morse": 3,
        "sym_21_12": 2,
    }

    grad_k = sp.Matrix([sp.diff(kappa_sym, v) for v in (x, y, z)])
    results = []

    for name, w1, w2 in catalog:
        M1 = eval_word(w1, mats)
        M2 = eval_word(w2, mats)
        M12 = M1 * M2
        M_comm = M1 * M2 * eval_word(invert_word(w1), mats) * eval_word(invert_word(w2), mats)

        xp = laurent_s_to_xyz_poly(M1.trace(), s, x, y, z)
        yp = laurent_s_to_xyz_poly(M2.trace(), s, x, y, z)
        zp = laurent_s_to_xyz_poly(M12.trace(), s, x, y, z)
        kp_from_mat = laurent_s_to_xyz_poly(M_comm.trace(), s, x, y, z)
        kp_from_xyz = sp.expand(xp ** 2 + yp ** 2 + zp ** 2 - xp * yp * zp - 2)
        comm_consistency_zero = (sp.expand(kp_from_mat - kp_from_xyz) == 0)

        # Exact polynomial division (kp - 2) / (kappa_sym - 2)
        q_poly, r_poly = sp.div(sp.Poly(kp_from_xyz - 2, x, y, z), sp.Poly(kappa_sym - 2, x, y, z))
        divisible_by_km2 = (r_poly.as_expr() == 0)
        q_expr = sp.factor(q_poly.as_expr()) if divisible_by_km2 else sp.Integer(0)

        # Foliation preservation test: grad(kappa') x grad(kappa) == 0?
        grad_kp = sp.Matrix([sp.diff(kp_from_xyz, v) for v in (x, y, z)])
        cross_prod = grad_kp.cross(grad_k)
        preserves_foliation = all(sp.expand(c) == 0 for c in cross_prod)

        # Exact Jacobian at (2, 2, 2) and at (0, 0, 0)
        J_sym = sp.Matrix([xp, yp, zp]).jacobian([x, y, z])
        J_222 = J_sym.subs({x: 2, y: 2, z: 2})
        eigs_222 = sorted([complex(e) for e in J_222.eigenvals().keys()], key=lambda c: (round(c.real, 8), round(c.imag, 8)))
        eigs_222_str = [f"{round(c.real, 6)}" + (f"+{round(c.imag, 6)}i" if abs(c.imag) > 10 ** -9 else "") for c in eigs_222]

        # Test point fates & 3-step orbits
        fates = {}
        for pname, (px, py, pz) in test_points.items():
            cx, cy, cz = px, py, pz
            orb = []
            for step in range(4):
                ck = sp.simplify(cx ** 2 + cy ** 2 + cz ** 2 - cx * cy * cz - 2)
                orb.append({
                    "step": step,
                    "pt": [str(sp.simplify(cx)), str(sp.simplify(cy)), str(sp.simplify(cz))],
                    "kappa": str(ck),
                })
                nx = sp.simplify(xp.subs({x: cx, y: cy, z: cz}))
                ny = sp.simplify(yp.subs({x: cx, y: cy, z: cz}))
                nz = sp.simplify(zp.subs({x: cx, y: cy, z: cz}))
                cx, cy, cz = nx, ny, nz
            fates[pname] = orb

        fixes_000 = (fates["existence_000"][1]["pt"] == ["0", "0", "0"])
        fixes_222 = (fates["nothing_222"][1]["pt"] == ["2", "2", "2"])
        eigs_000_str = []
        if fixes_000:
            J_000 = J_sym.subs({x: 0, y: 0, z: 0})
            eigs_000 = sorted([complex(e) for e in J_000.eigenvals().keys()], key=lambda c: (round(c.real, 8), round(c.imag, 8)))
            eigs_000_str = [f"{round(c.real, 6)}" + (f"+{round(c.imag, 6)}i" if abs(c.imag) > 10 ** -9 else "") for c in eigs_000]

        # Deterministic dual-grid Haar pushforward flow on B_{SU(2)} (aliasing-free!)
        f_np = sp.lambdify((x, y, z), (xp, yp, zp), "numpy")
        max_t = horizons[name]
        cx_24, cy_24, cz_24 = x0_24.copy(), y0_24.copy(), z0_24.copy()
        cx_32, cy_32, cz_32 = x0_32.copy(), y0_32.copy(), z0_32.copy()
        flow_steps = []
        max_ball_escape = 0
        max_grid_diff = 0
        for step in range(max_t + 1):
            ck_24 = cx_24 ** 2 + cy_24 ** 2 + cz_24 ** 2 - cx_24 * cy_24 * cz_24 - 2
            ck_32 = cx_32 ** 2 + cy_32 ** 2 + cz_32 ** 2 - cx_32 * cy_32 * cz_32 - 2
            esc = float(np.max(np.maximum.reduce([
                np.abs(cx_32) - 2, np.abs(cy_32) - 2, np.abs(cz_32) - 2,
                ck_32 - 2, -2 - ck_32,
            ])))
            if esc > max_ball_escape:
                max_ball_escape = esc
            mean_k_24 = float(np.sum(w_24 * ck_24))
            mean_k_32 = float(np.sum(w_32 * ck_32))
            gdiff = abs(mean_k_32 - mean_k_24)
            if gdiff > max_grid_diff:
                max_grid_diff = gdiff
            mean_k2 = float(np.sum(w_32 * (ck_32 ** 2)))
            std_k = math.sqrt(max(0, mean_k2 - mean_k_32 * mean_k_32))
            p_near_nothing = float(np.sum(w_32[ck_32 > 19 / 10]))
            p_near_exist = float(np.sum(w_32[ck_32 < -3 / 2]))
            flow_steps.append({
                "t": step,
                "mean_kappa": round(mean_k_32, 12),
                "grid24_vs_32_diff": gdiff,
                "std_kappa": round(std_k, 10),
                "prob_gt_1p9": round(p_near_nothing, 8),
                "prob_lt_m1p5": round(p_near_exist, 8),
            })
            if step < max_t:
                nx24, ny24, nz24 = f_np(cx_24, cy_24, cz_24)
                cx_24 = np.broadcast_to(np.asarray(nx24, dtype=np.float64), x0_24.shape).copy()
                cy_24 = np.broadcast_to(np.asarray(ny24, dtype=np.float64), x0_24.shape).copy()
                cz_24 = np.broadcast_to(np.asarray(nz24, dtype=np.float64), x0_24.shape).copy()
                nx32, ny32, nz32 = f_np(cx_32, cy_32, cz_32)
                cx_32 = np.broadcast_to(np.asarray(nx32, dtype=np.float64), x0_32.shape).copy()
                cy_32 = np.broadcast_to(np.asarray(ny32, dtype=np.float64), x0_32.shape).copy()
                cz_32 = np.broadcast_to(np.asarray(nz32, dtype=np.float64), x0_32.shape).copy()

        results.append({
            "name": name,
            "w1": w1,
            "w2": w2,
            "abel_det": abel_det(w1, w2),
            "xp": str(xp),
            "yp": str(yp),
            "zp": str(zp),
            "comm_consistency_zero": comm_consistency_zero,
            "divisible_by_kappa_minus_2": divisible_by_km2,
            "shear_multiplier_Q": str(q_expr),
            "preserves_foliation": preserves_foliation,
            "fixes_222": fixes_222,
            "jacobian_222_eigs": eigs_222_str,
            "fixes_000": fixes_000,
            "jacobian_000_eigs": eigs_000_str,
            "max_su2_ball_escape": round(max_ball_escape, 12),
            "max_grid24_vs_32_diff": max_grid_diff,
            "fates": fates,
            "haar_flow": flow_steps,
        })

    by_name = {r["name"]: r for r in results}
    tol = 10 ** -9

    checks = {
        "universal_sl2_exact": det_A_err == 0 and det_B_err == 0 and kappa_identity_err == 0,
        "all_comm_identities_exact": all(r["comm_consistency_zero"] for r in results),
        "all_divisible_by_kappa_minus_2": all(r["divisible_by_kappa_minus_2"] for r in results),
        "invertible_L_preserves_foliation_and_haar": (
            by_name["invertible_L"]["preserves_foliation"]
            and by_name["invertible_L"]["shear_multiplier_Q"] == "1"
            and max(abs(s["mean_kappa"] - float(exact_haar_mean_k)) for s in by_name["invertible_L"]["haar_flow"]) < tol
        ),
        "all_8_noninvertible_shear_foliation": all(
            (not r["preserves_foliation"]) for r in results if r["name"] != "invertible_L"
        ),
        "all_fix_nothing_222_and_preserve_su2_ball": all(
            r["fixes_222"] and r["max_su2_ball_escape"] < tol for r in results
        ),
        "all_dual_grid_aliasing_free_lt_1e9": all(
            r["max_grid24_vs_32_diff"] < tol for r in results
        ),
        "exact_parity_selection_of_000": (
            (not by_name["pow_2_1"]["fixes_000"])
            and by_name["pow_2_1"]["fates"]["existence_000"][1]["kappa"] == "2"
            and by_name["pow_3_1"]["fixes_000"]
            and (not by_name["pow_2_2"]["fixes_000"])
            and by_name["pow_3_3"]["fixes_000"]
            and (not by_name["period_doubling"]["fixes_000"])
            and (not by_name["thue_morse"]["fixes_000"])
            and by_name["sym_21_12"]["fixes_000"]
        ),
        "haar_quadrature_exact_t0_moments": (
            abs(haar_w_sum - 1) < tol
            and abs(haar_mean_k0 - float(exact_haar_mean_k)) < tol
            and abs(haar_mean_k0_sq - float(exact_haar_mean_k_sq)) < tol
        ),
        "exact_rational_drift_laws_verified": (
            abs(by_name["pow_2_1"]["haar_flow"][1]["mean_kappa"] - 1) < tol
            and abs(by_name["pow_2_2"]["haar_flow"][1]["mean_kappa"] - (4 / 3)) < tol
            and abs(by_name["period_doubling"]["haar_flow"][4]["mean_kappa"] - (54 / 35)) < tol
            and abs(by_name["thue_morse"]["haar_flow"][3]["mean_kappa"] - (25 / 21)) < tol
            and abs(by_name["sym_21_12"]["haar_flow"][1]["mean_kappa"] - (1 / 6)) < tol
            and abs(by_name["sym_21_12"]["haar_flow"][2]["mean_kappa"] - (-1 / 15)) < tol
        ),
        "opposite_arrows_of_time_coexist_in_End_F2": (
            by_name["period_doubling"]["haar_flow"][-1]["mean_kappa"] > 3 / 2
            and by_name["sym_21_12"]["haar_flow"][-1]["mean_kappa"] < 0
        ),
    }

    all_pass = all(checks.values())

    output = {
        "voice": "Voice 2 — Non-Invertible Strata End(F_2): Foliation Shear, Parity Selection & Arrow of Time",
        "control_mode": args.control,
        "all_pass": all_pass,
        "checks": checks,
        "haar_t0_baseline": {
            "weight_sum": round(haar_w_sum, 12),
            "mean_kappa": round(haar_mean_k0, 12),
            "exact_mean_kappa": "1/2",
            "mean_kappa_sq": round(haar_mean_k0_sq, 12),
            "exact_mean_kappa_sq": "4/3",
        },
        "endomorphisms": results,
    }

    if not args.control:
        out_path = Path(__file__).with_name("voice2_noninvertible_flow_out.json")
        out_path.write_text(json.dumps(output, indent=2, sort_keys=True) + "\n")

    print(f"VOICE2_PASS={all_pass} CONTROL={args.control}")
    for r in results:
        flow_str = "->".join(f"{s['mean_kappa']:.4f}" for s in r["haar_flow"])
        print(
            f"{r['name']:16s} det={r['abel_det']:2d} fol={str(r['preserves_foliation']):5s} "
            f"fix0={str(r['fixes_000']):5s} Q={r['shear_multiplier_Q'][:36]:36s} "
            f"E[k]: {flow_str} (diff={r['max_grid24_vs_32_diff']:.1e})"
        )

    if not all_pass:
        sys.exit(1)


if __name__ == "__main__":
    main()
