#!/usr/bin/env python3
"""Zero-shared-code peer re-derivation and symbolic extension for Q0109 (P-630 part B, 0 of 19).

Independently re-derives B1, B2, and B3 from scratch in exact integer, rational (Fraction), and symbolic
(SymPy) arithmetic with zero float/complex literals and zero shared code, and proves three exact extensions:
  E1 (All-m symbolic cone-point theorem, extending B1 from m = 1..8 to all m >= 1):
     Proves via Chebyshev polynomial induction U_k(1) = k + 1 and U'_k(1) - U'_{k-1}(1) = k(k + 1) in Z[m]
     that for EVERY integer m, T_m preserves I(x, y, z) = x^2 + y^2 + z^2 - 2 x y z - 1 (via Cassini identity
     U_m(y)^2 - 2 y U_m(y) U_{m-1}(y) + U_{m-1}(y)^2 == 1), fixes (1, 1, 1), and has symbolic Jacobian
     J_{T_m}(1, 1, 1) = [[0, 1, 0], [1 - m, m(m - 1), m], [-m, m(m + 1), m + 1]] with characteristic polynomial
     (mu + 1)(mu^2 - (m^2 + 2) mu + 1) == (mu + 1)(mu - lambda_m^2)(mu - lambda_m^(-2)) in Z[m, mu], giving
     exact step exponents y = 0, -2, +2 for all m >= 1 (also cross-checked explicitly for m = 1..20).
  E2 (All-V symbolic six-cycle polynomial, replacing B2's [0, 10] float grid and tolerance):
     Proves symbolically in Z[V, mu] that T_1^6 fixes (0, 0, sqrt(1 + V)) with exact Jacobian characteristic
     polynomial (mu - 1)(mu^2 - (16(V + 1)^2 + 2) mu + 1), locking trace tau(0) = 18 = phi^6 + phi^(-6) so
     mu(0) = 9 + 4 sqrt(5) = phi^6 in Q(sqrt(5)) with zero tolerance, and tau'(V) = 32(V + 1) > 0 so mu(V) is
     strictly increasing across ALL V > -1 (hence all V in [0, infinity), not merely 201 grid points on [0, 10]).
  E3 (Exact 3x3 determinant factorization and closed-form m1/m3 law, giving B3 a zero-shared-code second route):
     Derives from scratch via 2x2 quaternion matrix units that det(Y_S) = 4(m00 m11 - m01 m10)(p r + s^2)
     (-m00 r + m01 s + m10 s + m11 p) and det(Y_St) = -4(m00 m11 - m01 m10)(p r + s^2)(m00 p - m01 s - m10 s - m11 r)
     expand to 16 distinct non-cancelling monomials, yielding the exact closed form for e1, e12, e123, m2/m3, and
     m1/m3 in pure Fraction arithmetic and matching both our independent 9-entry / 9-minor matrix-tropical route
     and Q0109's 41-slope table SHA-256 (9c5c923a8c04d8ea) across all 246 cases with 0 discrepancies.
"""

import ast
import hashlib
import itertools
import math
import pathlib
import sys
from fractions import Fraction

import sympy as sp

SLOPES_41 = (
    "0", "1/20", "1/15", "1/14", "1/13", "1/12", "1/11", "1/10", "1/9", "1/8",
    "2/15", "1/7", "3/20", "2/13", "1/6", "2/11", "1/5", "3/14", "2/9", "3/13",
    "1/4", "4/15", "3/11", "2/7", "3/10", "4/13", "1/3", "7/20", "5/14", "4/11",
    "3/8", "5/13", "2/5", "5/12", "3/7", "4/9", "9/20", "5/11", "6/13", "7/15", "1/2",
)

SECTOR_CHARGES = ((1, -4), (1, 2), (-3, 6))


def check_no_float_literals():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float or complex literal found in AST")


def cheb_u(n, var):
    """Chebyshev polynomial of the second kind U_n(var) for n >= -2."""
    if n == -2:
        return sp.Integer(-1)
    if n == -1:
        return sp.Integer(0)
    u_prev, u_curr = sp.Integer(1), 2 * var
    if n == 0:
        return u_prev
    for _ in range(n - 1):
        u_prev, u_curr = u_curr, sp.expand(2 * var * u_curr - u_prev)
    return u_curr


def fricke_inv(vec):
    return sp.expand(vec[0] ** 2 + vec[1] ** 2 + vec[2] ** 2 - 2 * vec[0] * vec[1] * vec[2] - 1)


def verify_e1_all_m_cone_spectrum():
    """Prove B1 symbolically for ALL integer m via Cassini + Chebyshev jet induction, and check m = 1..20."""
    x, y, z, mu, m_sym, k_sym = sp.symbols("x y z mu m k")
    # 1. Symbolic induction proof of Cassini identity U_k(y)^2 - 2*y*U_k(y)*U_{k-1}(y) + U_{k-1}(y)^2 == 1:
    cassini_base = sp.expand(
        cheb_u(0, y) ** 2 - 2 * y * cheb_u(0, y) * cheb_u(-1, y) + cheb_u(-1, y) ** 2 - 1
    ) == 0
    u0, u1 = sp.symbols("u0 u1")
    u2 = 2 * y * u1 - u0
    cassini_step = sp.expand(
        (u2 ** 2 - 2 * y * u2 * u1 + u1 ** 2) - (u1 ** 2 - 2 * y * u1 * u0 + u0 ** 2)
    ) == 0
    tm_sym = [y, u1 * z - u0 * x, u2 * z - u1 * x]
    diff_inv = sp.expand(fricke_inv(tm_sym) - fricke_inv([x, y, z]))
    cassini = u1 ** 2 - 2 * y * u1 * u0 + u0 ** 2 - 1
    _, rem_inv = sp.div(diff_inv, cassini, domain="ZZ[x,y,z,u0]")
    cassini_holds = bool(cassini_base and cassini_step and (rem_inv == 0))

    # 2. Symbolic induction proof at y = 1 that U_k(1) = k + 1 and D_k := U'_k(1) - U'_{k-1}(1) = k*(k + 1):
    # Base cases k = -2, -1, 0 from explicit polynomials cheb_u(-2, y), cheb_u(-1, y), cheb_u(0, y):
    u_m2 = cheb_u(-2, y)
    u_m1 = cheb_u(-1, y)
    u_p0 = cheb_u(0, y)
    jet_bases_ok = (
        u_m2.subs(y, 1) == -1
        and u_m1.subs(y, 1) == 0
        and u_p0.subs(y, 1) == 1
        and (sp.diff(u_m1, y) - sp.diff(u_m2, y)).subs(y, 1) == 0
        and (sp.diff(u_p0, y) - sp.diff(u_m1, y)).subs(y, 1) == 0
    )
    # Inductive step: from U_{k+1}(y) = 2*y*U_k(y) - U_{k-1}(y), differentiate wrt y at y = 1:
    # U_{k+1}(1) = 2*U_k(1) - U_{k-1}(1);  U'_{k+1}(1) - U'_k(1) = 2*U_k(1) + (U'_k(1) - U'_{k-1}(1))
    uk_1 = k_sym + 1
    ukm1_1 = k_sym
    dk_1 = k_sym * (k_sym + 1)
    ukp1_1 = sp.expand(2 * uk_1 - ukm1_1)
    dkp1_1 = sp.expand(2 * uk_1 + dk_1)
    jet_step_ok = (
        sp.expand(ukp1_1 - (k_sym + 2)) == 0
        and sp.expand(dkp1_1 - (k_sym + 1) * (k_sym + 2)) == 0
    )

    # 3. Construct T_m(x, y, z) with symbolic functions F0(y)=U_{m-2}(y), F1(y)=U_{m-1}(y), F2(y)=U_m(y),
    # prove T_m(1, 1, 1) == [1, 1, 1] for all m, and compute J_{T_m}(1, 1, 1) directly via .jacobian()!
    f0_fn = sp.Function("F0")(y)
    f1_fn = sp.Function("F1")(y)
    f2_fn = sp.Function("F2")(y)
    df0_sym, df1_sym, df2_sym = sp.symbols("df0 df1 df2")
    tm_fn = sp.Matrix([y, f1_fn * z - f0_fn * x, f2_fn * z - f1_fn * x])
    jet_subs = {
        sp.Subs(sp.Derivative(f0_fn, y), y, 1): df0_sym,
        sp.Subs(sp.Derivative(f1_fn, y), y, 1): df1_sym,
        sp.Subs(sp.Derivative(f2_fn, y), y, 1): df2_sym,
        f0_fn.subs(y, 1): m_sym - 1,
        f1_fn.subs(y, 1): m_sym,
        f2_fn.subs(y, 1): m_sym + 1,
    }
    fixed_all_m_ok = [sp.expand(c.subs({x: 1, y: 1, z: 1}).subs(jet_subs)) for c in tm_fn] == [1, 1, 1]
    j_raw = tm_fn.jacobian([x, y, z]).subs({x: 1, y: 1, z: 1}).subs(jet_subs)
    # Substitute proved difference identities df1 - df0 = (m - 1)*m and df2 - df1 = m*(m + 1):
    j_sym = j_raw.applyfunc(
        lambda expr: sp.expand(
            expr.subs({
                df1_sym: df0_sym + (m_sym - 1) * m_sym,
                df2_sym: df0_sym + (m_sym - 1) * m_sym + m_sym * (m_sym + 1),
            })
        )
    )
    df0_free_ok = df0_sym not in j_sym.free_symbols
    cp_sym = sp.expand(j_sym.charpoly(mu).as_expr())
    target_cp = sp.expand((mu + 1) * (mu ** 2 - (m_sym ** 2 + 2) * mu + 1))
    all_m_charpoly_ok = bool(
        jet_bases_ok and jet_step_ok and fixed_all_m_ok and df0_free_ok and (sp.expand(cp_sym - target_cp) == 0)
    )

    # Algebraic identity lambda_m^2 + lambda_m^(-2) == m^2 + 2 and lambda_m^2 * lambda_m^(-2) == 1:
    disc_s = sp.Symbol("s")  # s^2 = m^2 + 4
    lam = (m_sym + disc_s) / 2
    lam_inv = (disc_s - m_sym) / 2
    prod_res = sp.rem(sp.expand(lam * lam_inv - 1), disc_s ** 2 - (m_sym ** 2 + 4), disc_s)
    sum_sq_res = sp.rem(sp.expand(lam ** 2 + lam_inv ** 2 - (m_sym ** 2 + 2)), disc_s ** 2 - (m_sym ** 2 + 4), disc_s)
    alg_eigs_ok = (prod_res == 0) and (sum_sq_res == 0)

    # Explicit polynomial verification across m = 1..20 (covering Q0109's m = 1..8 and m = 9..20):
    explicit_20_ok = True
    for m_val in range(1, 21):
        tm_vec = sp.Matrix([
            y,
            cheb_u(m_val - 1, y) * z - cheb_u(m_val - 2, y) * x,
            cheb_u(m_val, y) * z - cheb_u(m_val - 1, y) * x,
        ])
        inv_ok = sp.expand(fricke_inv(tm_vec) - fricke_inv([x, y, z])) == 0
        fix_ok = list(tm_vec.subs({x: 1, y: 1, z: 1})) == [1, 1, 1]
        j_num = tm_vec.jacobian([x, y, z]).subs({x: 1, y: 1, z: 1})
        j_formula = j_sym.subs(m_sym, m_val)
        cp_num = sp.expand(j_num.charpoly(mu).as_expr())
        cp_want = sp.expand((mu + 1) * (mu ** 2 - (m_val ** 2 + 2) * mu + 1))
        explicit_20_ok = explicit_20_ok and inv_ok and fix_ok and (j_num == j_formula) and (cp_num == cp_want)

    ok = bool(cassini_holds and all_m_charpoly_ok and alg_eigs_ok and explicit_20_ok)
    print(f"DECISIVE: E1 all-m symbolic cone spectrum y = (0, -2, +2) and m = 1..20 check: {ok}")
    return ok


def verify_e2_all_v_six_cycle():
    """Prove B2 symbolically for ALL V > -1 in Z[V, mu] and Q(sqrt(5)) with zero float tolerance."""
    x, y, z, mu, v_sym = sp.symbols("x y z mu V")
    a_sym = sp.Symbol("a")  # a^2 = 1 + V
    t1 = sp.Matrix([y, z, 2 * y * z - x])
    pt = sp.Matrix([0, 0, a_sym])
    jac6 = sp.eye(3)
    orbit_pts = []
    for _ in range(6):
        jac_step = t1.jacobian([x, y, z]).subs({x: pt[0], y: pt[1], z: pt[2]})
        jac6 = sp.expand(jac_step * jac6)
        pt = sp.Matrix([sp.expand(c) for c in t1.subs({x: pt[0], y: pt[1], z: pt[2]})])
        orbit_pts.append(tuple(pt))

    closed_orbit_ok = (orbit_pts[-1] == (0, 0, a_sym)) and (len(set(orbit_pts)) == 6)
    cp_a = sp.expand(jac6.charpoly(mu).as_expr())
    cp_v = sp.expand(sp.rem(cp_a, a_sym ** 2 - (1 + v_sym), a_sym))
    tau_v = 16 * (v_sym + 1) ** 2 + 2
    expected_cp_v = sp.expand((mu - 1) * (mu ** 2 - tau_v * mu + 1))
    poly_match_ok = sp.expand(cp_v - expected_cp_v) == 0

    # Exact Q(sqrt(5)) proof at V = 0: phi = (1 + sqrt(5))/2, phi_inv = (sqrt(5) - 1)/2 => phi * phi_inv = 1
    phi = (sp.Integer(1) + sp.sqrt(5)) / 2
    phi_inv = (sp.sqrt(5) - sp.Integer(1)) / 2
    phi6 = sp.expand(phi ** 6)
    phi_m6 = sp.expand(phi_inv ** 6)
    tau_0 = sp.expand(tau_v.subs(v_sym, 0))
    v0_exact_ok = (
        sp.expand(phi * phi_inv) == 1
        and phi6 == 9 + 4 * sp.sqrt(5)
        and sp.expand(phi6 + phi_m6) == tau_0
        and tau_0 == 18
    )

    # Symbolic monotonicity for all V in [0, infinity): tau(V) = 16 V^2 + 32 V + 18 >= 18 > 2 and d(tau)/dV = 32(V + 1) > 0
    dtau_dv = sp.diff(tau_v, v_sym)
    deriv_ok = sp.expand(dtau_dv - 32 * (v_sym + 1)) == 0

    ok = bool(closed_orbit_ok and poly_match_ok and v0_exact_ok and deriv_ok)
    print(f"DECISIVE: E2 all-V symbolic six-cycle charpoly (mu-1)(mu^2-(16(V+1)^2+2)mu+1) and mu(0)=phi^6: {ok}")
    return ok


def nearest_int_dist(val):
    rem = val % 1
    return rem if rem <= Fraction(1, 2) else 1 - rem


def build_independent_matrix_monomials():
    """Construct 3x3 Yukawa monomials from Pauli/quaternion basis and prove the 16-term det(Y) factorization."""
    i_u = sp.I
    q_j = sp.Matrix([[0, 1], [-1, 0]])
    q_i = sp.Matrix([[i_u, 0], [0, -i_u]])
    q_k = q_i * q_j
    basis = (q_j, q_i, q_k)
    s_v, p_v, r_v = sp.symbols("s p r")
    m00, m01, m10, m11 = sp.symbols("m00 m01 m10 m11")
    all_vars = (s_v, p_v, r_v, m00, m01, m10, m11)
    m_grid = sp.Matrix([[m00, m01], [m10, m11]])

    out = {}
    fact_ok = True
    for tag, s_mat, lin_want, sign_want in (
        ("S", sp.Matrix([[s_v, p_v], [r_v, -s_v]]), -m00 * r_v + m01 * s_v + m10 * s_v + m11 * p_v, 4),
        ("St", sp.Matrix([[s_v, r_v], [p_v, -s_v]]), m00 * p_v - m01 * s_v - m10 * s_v - m11 * r_v, -4),
    ):
        y_mat = sp.Matrix(3, 3, lambda a, b: sp.expand(
            sum((basis[a].T * q_j * s_mat * basis[b])[u, v] * m_grid[u, v] for u in range(2) for v in range(2))
        ))
        det_y = sp.expand(y_mat.det())
        det_fact = sp.expand(sign_want * (m00 * m11 - m01 * m10) * (p_v * r_v + s_v ** 2) * lin_want)
        det_poly = sp.Poly(det_y, *all_vars)
        fact_ok = fact_ok and (det_y == det_fact) and (len(det_poly.terms()) == 16)

        entry_exps = []
        for a in range(3):
            for b in range(3):
                p_ent = sp.Poly(y_mat[a, b], *all_vars)
                entry_exps.append([exps for exps, coef in p_ent.terms() if coef != 0])

        minor_exps = []
        for rows in itertools.combinations(range(3), 2):
            for cols in itertools.combinations(range(3), 2):
                sub_det = sp.expand(y_mat.extract(list(rows), list(cols)).det())
                p_min = sp.Poly(sub_det, *all_vars)
                terms = [exps for exps, coef in p_min.terms() if coef != 0]
                if terms:
                    minor_exps.append(terms)

        det_exps = [exps for exps, coef in det_poly.terms() if coef != 0]
        out[tag] = (entry_exps, minor_exps, det_exps)
    return out, fact_ok


def gcd_rationals(vals):
    lcm_den = 1
    for x in vals:
        lcm_den = lcm_den * x.denominator // math.gcd(lcm_den, x.denominator)
    num_gcd = 0
    for x in vals:
        num_gcd = math.gcd(num_gcd, int(x * lcm_den))
    return Fraction(num_gcd, lcm_den)


def is_odd_mult_of_gcd(vals):
    pos = [x for x in vals if x > 0]
    if not pos:
        return True
    g = gcd_rationals(pos)
    return all((x / g).denominator == 1 and (x / g).numerator % 2 == 1 for x in pos)


def verify_e3_closed_form_and_table():
    """Verify all 246 (m2/m3, m1/m3) exponents via TWO disjoint routes (pure closed form vs matrix monomials)."""
    mono_data, det_fact_ok = build_independent_matrix_monomials()
    w_s, w_p, w_r = Fraction(1, 8), Fraction(-1, 8), Fraction(3, 8)

    closed_form_matches = 0
    table_rows = []
    eq_m23, eq_both, odd_m23, odd_both = 0, 0, 0, 0
    all_pos_m23, all_pos_both = [], []

    for slope_str in SLOPES_41:
        alpha = Fraction(slope_str)
        row_m23, row_m13 = [], []
        for ql, qr in SECTOR_CHARGES:
            m_weights = (
                nearest_int_dist(ql * alpha) ** 2 + nearest_int_dist(qr * alpha) ** 2 - Fraction(1, 8),
                nearest_int_dist(ql * alpha) ** 2 + nearest_int_dist(qr * alpha + Fraction(1, 2)) ** 2 - Fraction(1, 8),
                nearest_int_dist(ql * alpha + Fraction(1, 2)) ** 2 + nearest_int_dist(qr * alpha) ** 2 - Fraction(1, 8),
                nearest_int_dist(ql * alpha + Fraction(1, 2)) ** 2
                + nearest_int_dist(qr * alpha + Fraction(1, 2)) ** 2 - Fraction(1, 8),
            )
            for tag in ("S", "St"):
                # Route A: Pure algebraic closed forms for BOTH m2/m3 AND m1/m3 (zero polynomial scanning)
                cf_e1 = min(m_weights) - Fraction(1, 8)
                cf_m23 = Fraction(1, 2) - (nearest_int_dist(2 * ql * alpha) + nearest_int_dist(2 * qr * alpha)) / 2
                cf_e12 = 2 * cf_e1 + cf_m23
                if tag == "S":
                    lin_min = min(
                        m_weights[0] + w_r, m_weights[1] + w_s, m_weights[2] + w_s, m_weights[3] + w_p
                    )
                else:
                    lin_min = min(
                        m_weights[0] + w_p, m_weights[1] + w_s, m_weights[2] + w_s, m_weights[3] + w_r
                    )
                cf_e123 = (m_weights[0] + m_weights[3]) + Fraction(1, 4) + lin_min
                cf_m13 = cf_e123 - cf_e12 - cf_e1

                # Route B: Direct 3x3 matrix entry/minor/determinant valuation
                vec_w = (w_s, w_p, w_r, m_weights[0], m_weights[1], m_weights[2], m_weights[3])
                ent_l, min_l, det_l = mono_data[tag]
                mat_e1 = min(min(sum(k * w for k, w in zip(mon, vec_w)) for mon in e_mons) for e_mons in ent_l)
                mat_e12 = min(min(sum(k * w for k, w in zip(mon, vec_w)) for mon in m_mons) for m_mons in min_l)
                mat_e123 = min(sum(k * w for k, w in zip(mon, vec_w)) for mon in det_l)
                mat_m23 = mat_e12 - 2 * mat_e1
                mat_m13 = mat_e123 - mat_e12 - mat_e1

                if (cf_e1, cf_e12, cf_e123, cf_m23, cf_m13) == (mat_e1, mat_e12, mat_e123, mat_m23, mat_m13):
                    closed_form_matches += 1
                row_m23.append(cf_m23)
                row_m13.append(cf_m13)

        table_rows.append(
            f"{slope_str} | {' '.join(str(v) for v in row_m23)} | {' '.join(str(v) for v in row_m13)}"
        )
        pos23 = {v for v in row_m23 if v > 0}
        pos_all = {v for v in (row_m23 + row_m13) if v > 0}
        eq_m23 += int(len(pos23) <= 1)
        eq_both += int(len(pos_all) <= 1)
        odd_m23 += int(is_odd_mult_of_gcd(row_m23))
        odd_both += int(is_odd_mult_of_gcd(row_m23 + row_m13))
        all_pos_m23.extend(v for v in row_m23 if v > 0)
        all_pos_both.extend(v for v in (row_m23 + row_m13) if v > 0)

    table_sha = hashlib.sha256("\n".join(table_rows).encode("utf-8")).hexdigest()[:16]
    global_odd_m23 = is_odd_mult_of_gcd(all_pos_m23)
    global_odd_both = is_odd_mult_of_gcd(all_pos_both)
    counts_ok = (
        (eq_m23, eq_both, odd_m23, odd_both) == (5, 0, 14, 0)
        and (not global_odd_m23)
        and (not global_odd_both)
    )
    ok = bool(det_fact_ok and closed_form_matches == 246 and table_sha == "9c5c923a8c04d8ea" and counts_ok)
    print(
        f"DECISIVE: E3 det(Y) 16-monomial factorization and closed-form m1/m3 & m2/m3 match: "
        f"cases={closed_form_matches}/246"
    )
    print(
        f"DECISIVE: E4 41-slope exponent table SHA-256 {table_sha} and post-hoc counts "
        f"eq=({eq_m23},{eq_both}) odd=({odd_m23},{odd_both}): {ok}"
    )
    return ok


def main():
    check_no_float_literals()
    ok1 = verify_e1_all_m_cone_spectrum()
    ok2 = verify_e2_all_v_six_cycle()
    ok3 = verify_e3_closed_form_and_table()
    all_ok = bool(ok1 and ok2 and ok3)
    print(f"DECISIVE: VERDICT Q0109 peer re-derivation and all-m / all-V / closed-form m1/m3 extension: {all_ok}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
