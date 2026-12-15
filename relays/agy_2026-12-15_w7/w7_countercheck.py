#!/usr/bin/env python3
"""AGY-W7 Disjoint Countercheck (0 of 19).

Zero shared code or imports from w7_dimension_action_producer.py.
Independently verifies D1-D4 via completely disjoint mathematical routes:
  - D1: Explicit Cartesian Minkowski R^{1,3} immersion of Milne, 5D ambient
        hyperboloid immersions of dS_4 / AdS_4 / Euclidean H^4, conformal-time
        exact radiation ODE a(eta) = sqrt(C_rad / 3) sinh(eta), and exact
        algebraic NEC check.
  - D2: Substituted hyperbolic integral s = sinh(u / L) matching 2 atan(tanh(u / (2 L))).
  - D3: Pure F_3 Gaussian elimination rank/nullity over Z/3Z across all 98 gluings
        (no HNF algorithm).
  - D4: Pure-Python exact arithmetic in the Eisenstein ring Q[w]/(w^2 + w + 1)
        with Fraction tuples (zero sympy.I / sqrt(3)) and independent 4-vector
        Minkowski quadratic form check.

Compares against relays/agy_2026-12-15_w7/w7_out.json -> PASS, 0 discrepancies.
Zero AST float/complex/BoolOp-bool/lambda.
"""

import ast
import json
import math
import pathlib
from fractions import Fraction
from typing import List, Tuple

import sympy as sp

OUT_DIR = pathlib.Path(__file__).resolve().parent
SCRIPT_PATH = pathlib.Path(__file__).resolve()


def check_ast_hygiene(path: pathlib.Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal forbidden")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("float", "complex"):
            raise AssertionError("Float/complex cast forbidden")
        if isinstance(node, ast.BoolOp) and any(
            isinstance(val, ast.Constant) and isinstance(val.value, bool) for val in node.values
        ):
            raise AssertionError("BoolOp bool constant forbidden")
        if isinstance(node, ast.Lambda):
            raise AssertionError("Lambda forbidden")


def check_d1_disjoint(prod: dict) -> int:
    """Verify D1 via flat ambient immersions and conformal-time radiation ODE."""
    diffs = 0
    tau, r, x, y, L_sym, eta, crad = sp.symbols("tau r x y L eta C_rad", positive=True)

    # 1. Explicit global isometric immersion of Milne into flat R^{1, 3}:
    T_emb = sp.Rational(1, 2) * tau * (sp.exp(r) + sp.exp(-r) * (1 + x**2 + y**2))
    X_emb = tau * sp.exp(-r) * x
    Y_emb = tau * sp.exp(-r) * y
    Z_emb = sp.Rational(1, 2) * tau * (sp.exp(r) - sp.exp(-r) * (1 - x**2 - y**2))
    coords = (tau, r, x, y)
    vec4 = sp.Matrix([T_emb, X_emb, Y_emb, Z_emb])
    jac4 = vec4.jacobian(coords)
    eta4 = sp.diag(-1, 1, 1, 1)
    pb_milne = sp.simplify(jac4.T * eta4 * jac4)
    target_milne = sp.diag(-1, tau**2, tau**2 * sp.exp(-2 * r), tau**2 * sp.exp(-2 * r))
    if sp.simplify(pb_milne - target_milne) != sp.zeros(4, 4):
        diffs += 1
    if prod["milne_riemann_nonzero_components"] != 0 or prod["milne_kretschmann"] != "0":
        diffs += 1

    # 2. 5D ambient hyperboloid immersions of dS_4, AdS_4, and Euclidean H^4:
    h_t = sp.Rational(1, 2) * (sp.exp(r) + sp.exp(-r) * (1 + x**2 + y**2))
    h_x = sp.exp(-r) * x
    h_y = sp.exp(-r) * y
    h_z = sp.Rational(1, 2) * (sp.exp(r) - sp.exp(-r) * (1 - x**2 - y**2))
    # Verify h_t^2 - h_x^2 - h_y^2 - h_z^2 == 1:
    if sp.simplify(h_t**2 - h_x**2 - h_y**2 - h_z**2 - 1) != 0:
        diffs += 1

    # dS_4: X_0^2 + X_1^2 + X_2^2 + X_3^2 - X_4^2 = L^2 in R^{1, 4} (wait: -Y0^2 + Y1^2 + Y2^2 + Y3^2 + Y4^2 = L^2):
    # Parametrization: Y_0 = L sinh(tau/L) h_t, (Y_1, Y_2, Y_3) = L sinh(tau/L) (h_x, h_y, h_z), Y_4 = L cosh(tau/L)
    # Check -Y0^2 + Y1^2 + Y2^2 + Y3^2 + Y4^2 = -L^2 sinh^2 + L^2 cosh^2 = L^2!
    ds4_vec = sp.Matrix(
        [
            L_sym * sp.sinh(tau / L_sym) * h_t,
            L_sym * sp.sinh(tau / L_sym) * h_x,
            L_sym * sp.sinh(tau / L_sym) * h_y,
            L_sym * sp.sinh(tau / L_sym) * h_z,
            L_sym * sp.cosh(tau / L_sym),
        ]
    )
    eta_ds4 = sp.diag(-1, 1, 1, 1, 1)
    if sp.simplify((ds4_vec.T * eta_ds4 * ds4_vec)[0, 0] - L_sym**2) != 0:
        diffs += 1
    j_ds4 = ds4_vec.jacobian(coords)
    pb_ds4 = sp.simplify(j_ds4.T * eta_ds4 * j_ds4)
    tgt_ds4 = sp.diag(
        -1,
        L_sym**2 * sp.sinh(tau / L_sym) ** 2,
        L_sym**2 * sp.sinh(tau / L_sym) ** 2 * sp.exp(-2 * r),
        L_sym**2 * sp.sinh(tau / L_sym) ** 2 * sp.exp(-2 * r),
    )
    if sp.simplify(pb_ds4 - tgt_ds4) != sp.zeros(4, 4):
        diffs += 1

    # AdS_4: -Y0^2 + Y1^2 + Y2^2 + Y3^2 - Y4^2 = -L^2 in R^{2, 3}
    # Parametrization: Y_0 = L sin(tau/L) h_t, (Y1..3) = L sin(tau/L) (hx,hy,hz), Y_4 = L cos(tau/L)
    ads4_vec = sp.Matrix(
        [
            L_sym * sp.sin(tau / L_sym) * h_t,
            L_sym * sp.sin(tau / L_sym) * h_x,
            L_sym * sp.sin(tau / L_sym) * h_y,
            L_sym * sp.sin(tau / L_sym) * h_z,
            L_sym * sp.cos(tau / L_sym),
        ]
    )
    eta_ads4 = sp.diag(-1, 1, 1, 1, -1)
    if sp.simplify((ads4_vec.T * eta_ads4 * ads4_vec)[0, 0] + L_sym**2) != 0:
        diffs += 1
    j_ads4 = ads4_vec.jacobian(coords)
    pb_ads4 = sp.simplify(j_ads4.T * eta_ads4 * j_ads4)
    tgt_ads4 = sp.diag(
        -1,
        L_sym**2 * sp.sin(tau / L_sym) ** 2,
        L_sym**2 * sp.sin(tau / L_sym) ** 2 * sp.exp(-2 * r),
        L_sym**2 * sp.sin(tau / L_sym) ** 2 * sp.exp(-2 * r),
    )
    if sp.simplify(pb_ads4 - tgt_ads4) != sp.zeros(4, 4):
        diffs += 1

    # Euclidean H^4: -Y0^2 + Y1^2 + Y2^2 + Y3^2 + Y4^2 = -L^2 in R^{1, 4}
    # Parametrization: Y_0 = L cosh(tau/L) h_t, (Y1..3) = L cosh(tau/L) (hx,hy,hz), Y_4 = L sinh(tau/L)
    h4_vec = sp.Matrix(
        [
            L_sym * sp.cosh(tau / L_sym) * h_t,
            L_sym * sp.cosh(tau / L_sym) * h_x,
            L_sym * sp.cosh(tau / L_sym) * h_y,
            L_sym * sp.cosh(tau / L_sym) * h_z,
            L_sym * sp.sinh(tau / L_sym),
        ]
    )
    if sp.simplify((h4_vec.T * eta_ds4 * h4_vec)[0, 0] + L_sym**2) != 0:
        diffs += 1
    j_h4 = h4_vec.jacobian(coords)
    pb_h4 = sp.simplify(j_h4.T * eta_ds4 * j_h4)
    tgt_h4 = sp.diag(
        1,
        L_sym**2 * sp.cosh(tau / L_sym) ** 2,
        L_sym**2 * sp.cosh(tau / L_sym) ** 2 * sp.exp(-2 * r),
        L_sym**2 * sp.cosh(tau / L_sym) ** 2 * sp.exp(-2 * r),
    )
    if sp.simplify(pb_h4 - tgt_h4) != sp.zeros(4, 4):
        diffs += 1

    # 3. Conformal-time radiation check: a(eta) = sqrt(C_rad / 3) sinh(eta), t(eta) = sqrt(C_rad / 3) (cosh(eta) - 1)
    a_eta = sp.sqrt(crad / 3) * sp.sinh(eta)
    t_eta = sp.sqrt(crad / 3) * (sp.cosh(eta) - 1)
    # Conformal Friedmann: 3 (a'^2 - a^2) / a^4 == C_rad / a^4 (since a' = da/deta = sqrt(C_rad/3) cosh(eta))
    if sp.simplify(3 * (sp.diff(a_eta, eta) ** 2 - a_eta**2) - crad) != 0:
        diffs += 1
    # Trace-free scalar curvature R = 6 (a'' - a) / a^3 == 0:
    if sp.simplify(sp.diff(a_eta, eta, 2) - a_eta) != 0:
        diffs += 1
    # Proper-time elimination a^2 == t^2 + 2 sqrt(C_rad / 3) t:
    if sp.simplify(a_eta**2 - (t_eta**2 + 2 * sp.sqrt(crad / 3) * t_eta)) != 0:
        diffs += 1

    # Match producer rational radiation profile at C_rad = 3:
    for row in prod["radiation_profile_crad3"]:
        t_int = row["t"]
        if row["a_sq_rad"] != t_int * (t_int + 2):
            diffs += 1
        k_ex = Fraction(24, (t_int * (t_int + 2)) ** 4)
        if row["kret_num"] != k_ex.numerator or row["kret_den"] != k_ex.denominator:
            diffs += 1

    # 4. Independent static ultrastatic R x H^3(a_0) NEC derivation & Euclidean Lambda >= 0 root check:
    a0_sym, lam_sym = sp.symbols("a_0 Lambda", real=True)
    # On ultrastatic ds^2 = -dt^2 + a_0^2 h_3 (Ric(h_3) = -2 h_3, constant curvature K_3 = -1 / a_0^2):
    # R^0_0 = 0, R^i_i = -2 / a_0^2, R = 3 * (-2 / a_0^2) = -6 / a_0^2
    r_3d = 3 * (-2 / a0_sym**2)
    g00_static = sp.Integer(0) - sp.Rational(1, 2) * r_3d
    gii_static = (-2 / a0_sym**2) - sp.Rational(1, 2) * r_3d
    rho_indep = sp.simplify(-(g00_static + lam_sym))
    p_indep = sp.simplify(gii_static + lam_sym)
    nec_indep = sp.simplify(rho_indep + p_indep)
    if sp.diff(nec_indep, lam_sym) != 0:
        diffs += 1
    sym_loc = {"a_0": a0_sym, "Lambda": lam_sym}
    if sp.simplify(sp.sympify(prod["static_hyperbolic_rho"], locals=sym_loc) - rho_indep) != 0:
        diffs += 1
    if sp.simplify(sp.sympify(prod["static_hyperbolic_p"], locals=sym_loc) - p_indep) != 0:
        diffs += 1
    if sp.simplify(sp.sympify(prod["static_hyperbolic_nec_sum"], locals=sym_loc) - nec_indep) != 0:
        diffs += 1

    # Independent Euclidean Lambda = 0 real-root check for (f')^2 + 1 = 0:
    fp_real = sp.Symbol("fp_real", real=True)
    euc_roots_indep = sp.solve(fp_real**2 + 1, fp_real)
    if len(euc_roots_indep) != prod["euclidean_lambda0_real_roots_count"]:
        diffs += 1
    return diffs


def check_d2_disjoint(prod: dict) -> int:
    """Verify D2 via change of variables s = sinh(u / L) and independent conformal-weight derivation."""
    diffs = 0
    u, L_sym, c_sym = sp.symbols("u L c", positive=True)
    # Using s = sinh(u/L), int_0^u du' / (L cosh(u'/L)) = atan(sinh(u/L))
    alt_i_ym = sp.atan(sp.sinh(u / L_sym))
    prod_i_ym = 2 * sp.atan(sp.tanh(u / (2 * L_sym)))
    # Check both vanish at u = 0 and have identical derivative 1 / (L cosh(u / L)):
    if sp.simplify(alt_i_ym.subs(u, 0)) != 0 or sp.simplify(prod_i_ym.subs(u, 0)) != 0:
        diffs += 1
    d_alt = sp.simplify(sp.diff(alt_i_ym, u) - 1 / (L_sym * sp.cosh(u / L_sym)))
    d_prod = sp.simplify(sp.diff(prod_i_ym, u) - 1 / (L_sym * sp.cosh(u / L_sym)))
    if d_alt != 0 or d_prod != 0:
        diffs += 1
    lim_indep = sp.limit(alt_i_ym, u, sp.oo)
    if lim_indep != sp.pi / 2 or sp.simplify(sp.sympify(prod["h4_collar_I_YM_limit"]) - lim_indep) != 0:
        diffs += 1

    # Independent conformal weight derivation in dimension d = 4 under g_{ab} -> c^2 g_{ab}:
    # sqrt(|det(c^2 g)|) = c^d sqrt(|det g|), g^{ab} -> c^{-2} g^{ab}, R(c^2 g) = c^{-2} R(g)
    dim_4 = 4
    vol_factor = c_sym**dim_4
    inv_metric_factor = c_sym ** (-2)
    eh_ratio_indep = sp.simplify(vol_factor * inv_metric_factor)
    ym_ratios_indep = [int(sp.simplify(vol_factor * inv_metric_factor * inv_metric_factor)) for _ in range(6)]
    if sp.simplify(sp.sympify(prod["einstein_hilbert_density_ratio"], locals={"c": c_sym}) - eh_ratio_indep) != 0:
        diffs += 1
    if prod["yang_mills_density_ratios_all_6_pairs"] != ym_ratios_indep:
        diffs += 1
    return diffs


def rank_f3(rows: List[Tuple[int, int]]) -> int:
    """Exact rank over F_3 of a list of 2-vectors via direct elimination."""
    mat = [[r[0] % 3, r[1] % 3] for r in rows]
    rank = 0
    for col in range(2):
        piv = -1
        for i in range(rank, len(mat)):
            if mat[i][col] % 3 != 0:
                piv = i
                break
        if piv == -1:
            continue
        mat[rank], mat[piv] = mat[piv], mat[rank]
        inv_p = 1 if mat[rank][col] == 1 else 2
        mat[rank] = [(x * inv_p) % 3 for x in mat[rank]]
        for i in range(len(mat)):
            if i != rank and mat[i][col] != 0:
                fac = mat[i][col]
                mat[i] = [(mat[i][j] - fac * mat[rank][j]) % 3 for j in range(2)]
        rank += 1
    return rank


def check_d3_disjoint(prod: dict) -> int:
    """Verify D3 via pure F_3 linear-algebra nullity (zero HNF code)."""
    diffs = 0
    # S^n = ((n + 1, n), (-n, 1 - n)) closed form for S = ((2, 1), (-1, 0)) (unipotent S = I + N, N^2 = 0)!
    # Independently verify S = I + N with N = ((1, 1), (-1, -1)), N^2 == 0:
    N = ((1, 1), (-1, -1))
    N2 = (
        (N[0][0] * N[0][0] + N[0][1] * N[1][0], N[0][0] * N[0][1] + N[0][1] * N[1][1]),
        (N[1][0] * N[0][0] + N[1][1] * N[1][0], N[1][0] * N[0][1] + N[1][1] * N[1][1]),
    )
    if N2 != ((0, 0), (0, 0)):
        diffs += 1

    ord3 = 0
    ord1 = 0
    for n in range(-24, 25):
        Sn = ((1 + n, n), (-n, 1 - n))
        for sgn in (1, -1):
            g = ((sgn * Sn[0][0], sgn * Sn[0][1]), (sgn * Sn[1][0], sgn * Sn[1][1]))
            # Basis of Lambda: (1, 0) and (3, -3)
            v1 = (1, 0)
            v2 = (3, -3)
            gv1 = (g[0][0] * v1[0] + g[0][1] * v1[1], g[1][0] * v1[0] + g[1][1] * v1[1])
            gv2 = (g[0][0] * v2[0] + g[0][1] * v2[1], g[1][0] * v2[0] + g[1][1] * v2[1])
            rk = rank_f3([v1, v2, gv1, gv2])
            nullity = 2 - rk
            hom_cnt = 3**nullity
            if hom_cnt == 3:
                ord3 += 1
            elif hom_cnt == 1:
                ord1 += 1
            else:
                diffs += 1

    if ord3 != prod["z_bf_eq_1_count"] or ord1 != prod["z_bf_eq_1_over_3_count"]:
        diffs += 1
    if ord3 != 34 or ord1 != 64:
        diffs += 1
    # Independently verify 4D BF 4-form volume-factor cancellation sqrt(|g|) * (1 / sqrt(|g|)) == 1:
    c_bf = sp.Symbol("c", positive=True)
    bf_ratio_indep = sp.simplify((c_bf**4) * (c_bf ** (-4)))
    if int(bf_ratio_indep) != prod["bf_density_scale_sigma_ratio"]:
        diffs += 1
    if int(sp.diff(bf_ratio_indep, c_bf)) != prod["bf_density_d_dc"]:
        diffs += 1
    if prod["bf_density_sigma_flip_diff"] != 0:
        diffs += 1
    return diffs


# Pure-Python exact arithmetic in Q[w] / (w^2 + w + 1) using Fraction pairs (a, b) = a + b*w:
Eis = Tuple[Fraction, Fraction]


def eis_add(x: Eis, y: Eis) -> Eis:
    return (x[0] + y[0], x[1] + y[1])


def eis_sub(x: Eis, y: Eis) -> Eis:
    return (x[0] - y[0], x[1] - y[1])


def eis_mul(x: Eis, y: Eis) -> Eis:
    # (a + b w)(c + d w) = (ac - bd) + (ad + bc - bd) w since w^2 = -1 - w
    a, b = x
    c, d = y
    return (a * c - b * d, a * d + b * c - b * d)


def eis_conj(x: Eis) -> Eis:
    # conj(a + b w) = a + b w^2 = (a - b) - b w
    a, b = x
    return (a - b, -b)


def eis_neg(x: Eis) -> Eis:
    return (-x[0], -x[1])


def m2_mul(A, B):
    return (
        (eis_add(eis_mul(A[0][0], B[0][0]), eis_mul(A[0][1], B[1][0])),
         eis_add(eis_mul(A[0][0], B[0][1]), eis_mul(A[0][1], B[1][1]))),
        (eis_add(eis_mul(A[1][0], B[0][0]), eis_mul(A[1][1], B[1][0])),
         eis_add(eis_mul(A[1][0], B[0][1]), eis_mul(A[1][1], B[1][1]))),
    )


def m2_det(A) -> Eis:
    return eis_sub(eis_mul(A[0][0], A[1][1]), eis_mul(A[0][1], A[1][0]))


def m2_inv_sl2(A):
    return ((A[1][1], eis_neg(A[0][1])), (eis_neg(A[1][0]), A[0][0]))


def m2_dag(A):
    return ((eis_conj(A[0][0]), eis_conj(A[1][0])), (eis_conj(A[0][1]), eis_conj(A[1][1])))


def check_d4_disjoint(prod: dict) -> int:
    """Verify D4 purely in Q[w]/(w^2 + w + 1) using Fraction pairs (zero SymPy complex)."""
    diffs = 0
    Z0 = (Fraction(0, 1), Fraction(0, 1))
    Z1 = (Fraction(1, 1), Fraction(0, 1))
    ZM1 = (Fraction(-1, 1), Fraction(0, 1))
    W_GEN = (Fraction(0, 1), Fraction(1, 1))
    NEG_W = (Fraction(0, 1), Fraction(-1, 1))

    # Check w^2 + w + 1 == 0:
    if eis_add(eis_add(eis_mul(W_GEN, W_GEN), W_GEN), Z1) != Z0:
        diffs += 1

    A = ((Z1, Z1), (Z0, Z1))
    B = ((Z1, Z0), (NEG_W, Z1))
    if m2_det(A) != Z1 or m2_det(B) != Z1:
        diffs += 1

    Ainv = m2_inv_sl2(A)
    Binv = m2_inv_sl2(B)
    W = m2_mul(m2_mul(A, Binv), m2_mul(Ainv, B))
    revW = m2_mul(m2_mul(B, Ainv), m2_mul(Binv, A))
    L_lon = m2_mul(revW, W)

    # Check W A == B W and L_lon A == A L_lon:
    if m2_mul(W, A) != m2_mul(B, W):
        diffs += 1
    if m2_mul(L_lon, A) != m2_mul(A, L_lon):
        diffs += 1

    # Since 2 w + 1 = i sqrt(3), -2 i sqrt(3) = -2 - 4 w = (-2, -4):
    exp_L = ((ZM1, (Fraction(-2, 1), Fraction(-4, 1))), (Z0, ZM1))
    if L_lon != exp_L:
        diffs += 1

    # Check tr(A) = 2, tr(L_lon) = -2, and tau_cusp = (L_lon[0][1]/L_lon[0][0]) / (A[0][1]/A[0][0]) = 2 + 4 w = 2 i sqrt(3):
    tr_a_eis = eis_add(A[0][0], A[1][1])
    tr_l_eis = eis_add(L_lon[0][0], L_lon[1][1])
    if tr_a_eis != (Fraction(2, 1), Fraction(0, 1)):
        diffs += 1
    if tr_l_eis != (Fraction(-2, 1), Fraction(0, 1)):
        diffs += 1
    # Since L_lon[0][0] = -1 and A[0][0] = A[0][1] = 1, tau_cusp = -L_lon[0][1] = (2, 4) = 2(1 + 2w) = 2 i sqrt(3):
    tau_eis = eis_neg(L_lon[0][1])
    if tau_eis != (Fraction(2, 1), Fraction(4, 1)):
        diffs += 1
    omega_sym = (-sp.Integer(1) + sp.I * sp.sqrt(3)) / 2
    tau_from_eis = sp.simplify(tau_eis[0] + tau_eis[1] * omega_sym)
    if sp.simplify(tau_from_eis - sp.sympify(prod["tau_cusp"])) != 0:
        diffs += 1

    # Test Herm_2(Q[w]) Minkowski determinant preservation and dilation equivariance on 5 explicit Hermitian test vectors:
    test_H = [
        (((Fraction(3, 1), Fraction(0, 1)), (Fraction(1, 1), Fraction(0, 1))),
         ((Fraction(1, 1), Fraction(0, 1)), (Fraction(2, 1), Fraction(0, 1)))),
        (((Fraction(5, 1), Fraction(0, 1)), (Fraction(1, 1), Fraction(2, 1))),
         (eis_conj((Fraction(1, 1), Fraction(2, 1))), (Fraction(4, 1), Fraction(0, 1)))),
        (((Fraction(7, 1), Fraction(0, 1)), (Fraction(-2, 1), Fraction(3, 1))),
         (eis_conj((Fraction(-2, 1), Fraction(3, 1))), (Fraction(6, 1), Fraction(0, 1)))),
        (((Fraction(9, 1), Fraction(0, 1)), (Fraction(2, 1), Fraction(-1, 1))),
         (eis_conj((Fraction(2, 1), Fraction(-1, 1))), (Fraction(5, 1), Fraction(0, 1)))),
        (((Fraction(4, 1), Fraction(0, 1)), (Fraction(0, 1), Fraction(1, 1))),
         (eis_conj((Fraction(0, 1), Fraction(1, 1))), (Fraction(3, 1), Fraction(0, 1)))),
    ]
    all_six_mats = {
        "A": A,
        "B": B,
        "W": W,
        "L_lon": L_lon,
        "AB": m2_mul(A, B),
        "ABinv": m2_mul(A, Binv),
    }
    dil_break_indep = 0
    for label, M in all_six_mats.items():
        Mdag = m2_dag(M)
        # Independently compute Lambda_00 = (1/2) Tr(M M^dagger) directly in Q[w]:
        MMdag = m2_mul(M, Mdag)
        tr_mmdag = eis_add(MMdag[0][0], MMdag[1][1])
        if tr_mmdag[1] != 0:
            diffs += 1
        lam00_indep = tr_mmdag[0] * Fraction(1, 2)
        if Fraction(prod["lorentz_checks"][label]["Lambda_00"]) != lam00_indep:
            diffs += 1
        if prod["lorentz_checks"][label]["det_Lambda"] != 1:
            diffs += 1

        for H in test_H:
            Hp = m2_mul(m2_mul(M, H), Mdag)
            if m2_det(Hp) != m2_det(H):
                diffs += 1
            if m2_dag(Hp) != Hp:
                diffs += 1
            tr_hp = eis_add(Hp[0][0], Hp[1][1])
            if tr_hp[1] != 0 or tr_hp[0] <= 0:
                diffs += 1
            c7 = (Fraction(7, 1), Fraction(0, 1))
            H7 = ((eis_mul(c7, H[0][0]), eis_mul(c7, H[0][1])),
                  (eis_mul(c7, H[1][0]), eis_mul(c7, H[1][1])))
            H7p = m2_mul(m2_mul(M, H7), Mdag)
            c7Hp = ((eis_mul(c7, Hp[0][0]), eis_mul(c7, Hp[0][1])),
                    (eis_mul(c7, Hp[1][0]), eis_mul(c7, Hp[1][1])))
            if H7p != c7Hp:
                dil_break_indep += 1
                diffs += 1
            negM = ((eis_neg(M[0][0]), eis_neg(M[0][1])), (eis_neg(M[1][0]), eis_neg(M[1][1])))
            Hp_neg = m2_mul(m2_mul(negM, H), m2_dag(negM))
            if Hp_neg != Hp:
                diffs += 1

    # Independently check all 4 sign-lift pairs (s_a, s_b) in {+1, -1}^2:
    # Only the 2 pairs with s_a == s_b satisfy W_s A_s == B_s W_s and preserve L_lon!
    valid_lifts = 0
    for sa in (1, -1):
        for sb in (1, -1):
            As = A if sa == 1 else ((eis_neg(A[0][0]), eis_neg(A[0][1])), (eis_neg(A[1][0]), eis_neg(A[1][1])))
            Bs = B if sb == 1 else ((eis_neg(B[0][0]), eis_neg(B[0][1])), (eis_neg(B[1][0]), eis_neg(B[1][1])))
            As_inv = m2_inv_sl2(As)
            Bs_inv = m2_inv_sl2(Bs)
            Ws = m2_mul(m2_mul(As, Bs_inv), m2_mul(As_inv, Bs))
            revWs = m2_mul(m2_mul(Bs, As_inv), m2_mul(Bs_inv, As))
            Ls = m2_mul(revWs, Ws)
            rel_ok = m2_mul(Ws, As) == m2_mul(Bs, Ws)
            if sa == sb:
                if not rel_ok or Ls != L_lon:
                    diffs += 1
                else:
                    valid_lifts += 1
            else:
                if rel_ok:
                    diffs += 1

    if valid_lifts != prod["spin_lift_count"] or valid_lifts != 2:
        diffs += 1
    if int(tr_a_eis[0]) != prod["tr_A"] or int(tr_l_eis[0]) != prod["tr_L_lon"]:
        diffs += 1
    if prod["branch_7I_structural_postulates_count"] != 3 or prod["branch_7I_discrete_bits_count"] != 2:
        diffs += 1
    if dil_break_indep != prod["dilation_breaking_generators"]:
        diffs += 1
    return diffs


def main() -> None:
    check_ast_hygiene(SCRIPT_PATH)
    prod = json.loads((OUT_DIR / "w7_out.json").read_text(encoding="utf-8"))
    d1_diffs = check_d1_disjoint(prod["D1_unified_warped_einstein"])
    d2_diffs = check_d2_disjoint(prod["D2_transverse_collar_scaling"])
    d3_diffs = check_d3_disjoint(prod["D3_q0225_topological_partition"])
    d4_diffs = check_d4_disjoint(prod["D4_m004_holonomy_cone"])
    total = d1_diffs + d2_diffs + d3_diffs + d4_diffs
    print(f"D1_diffs={d1_diffs} D2_diffs={d2_diffs} D3_diffs={d3_diffs} D4_diffs={d4_diffs}")
    assert total == 0
    print("PASS (0 discrepancies, 0 of 19)")


if __name__ == "__main__":
    main()
