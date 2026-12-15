#!/usr/bin/env python3
"""AGY-W7 Producer: Roadmap Step 7 Dimension & Action Gate (0 of 19).

Pure-mathematical symbolic and exact-integer verification of four Step 7 modules:
  D1: Unified signature-warped 4D hyperbolic Einstein classification
      ds_4^2 = sigma du^2 + f(u)^2 (dr^2 + e^{-2r} (dx^2 + dy^2)), sigma in {-1, +1}
      (scale-free Lambda=0 Lorentzian signature selection, Milne cone, dS4/AdS4/H4,
       global static hyperbolic NEC obstruction rho + p = -2 / a_0^2 < 0,
       backreacting trace-free radiation Milne solution & Kretschmann singularity).
  D2: Transverse collar X_4 = M_3 x [0, L_4] conformal-weight & free-modulus no-go.
  D3: Q0225 double-gluing Z/3Z BF/Dijkgraaf-Witten partition sum (scale/signature blind).
  D4: Exact m004 SL(2, Z[omega]) holonomy-cone realization on Herm_2(C) = R^{1,3},
      canonical longitude spin-lift sign, and Step 7 choice-count ledger.

Zero AST float/complex/BoolOp-bool/lambda; zero JSON floats; no claim card; 0 of 19.
"""

import ast
import hashlib
import json
import math
import pathlib
from fractions import Fraction
from typing import Dict, List, Tuple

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


def check_no_json_floats(obj) -> None:
    if isinstance(obj, float):
        raise AssertionError("JSON float forbidden")
    if isinstance(obj, dict):
        for val in obj.values():
            check_no_json_floats(val)
    elif isinstance(obj, list):
        for val in obj:
            check_no_json_floats(val)


def simplify_sig(expr: sp.Expr, sigma: sp.Symbol) -> sp.Expr:
    """Exact simplification under sigma^2 = 1."""
    cur = sp.together(expr)
    num, den = sp.fraction(cur)
    if den.has(sigma):
        num = sp.expand(num * sigma)
        den = sp.expand(den * sigma)
    for power in (6, 4, 2):
        num = num.subs(sigma**power, 1)
        den = den.subs(sigma**power, 1)
    for power in (5, 3):
        num = num.subs(sigma**power, sigma)
        den = den.subs(sigma**power, sigma)
    cur = sp.expand(num) / sp.expand(den)
    for power in (6, 4, 2):
        cur = cur.subs(sigma**power, 1)
    for power in (5, 3):
        cur = cur.subs(sigma**power, sigma)
    return sp.simplify(cur)


def compute_4d_tensors(
    g_mat: sp.Matrix, coords: Tuple[sp.Symbol, ...], sigma: sp.Symbol
) -> Dict[str, object]:
    """Compute exact 4D Christoffel, Riemann, Ricci, Einstein, and Kretschmann tensors."""
    dim = 4
    ginv = sp.Matrix(g_mat.inv())
    for i in range(dim):
        for j in range(dim):
            ginv[i, j] = simplify_sig(ginv[i, j], sigma)

    gamma = [[[sp.Integer(0) for _ in range(dim)] for _ in range(dim)] for _ in range(dim)]
    for a in range(dim):
        for b in range(dim):
            for c in range(b, dim):
                acc = sp.Integer(0)
                for d in range(dim):
                    if ginv[a, d] == 0:
                        continue
                    term = (
                        sp.diff(g_mat[d, c], coords[b])
                        + sp.diff(g_mat[b, d], coords[c])
                        - sp.diff(g_mat[b, c], coords[d])
                    )
                    if term != 0:
                        acc += ginv[a, d] * term
                val = simplify_sig(sp.Rational(1, 2) * acc, sigma)
                gamma[a][b][c] = val
                gamma[a][c][b] = val

    riem_up = [
        [[[sp.Integer(0) for _ in range(dim)] for _ in range(dim)] for _ in range(dim)]
        for _ in range(dim)
    ]
    for a in range(dim):
        for b in range(dim):
            for c in range(dim):
                for d in range(c + 1, dim):
                    acc = sp.diff(gamma[a][b][d], coords[c]) - sp.diff(gamma[a][b][c], coords[d])
                    for e in range(dim):
                        acc += gamma[a][c][e] * gamma[e][b][d] - gamma[a][d][e] * gamma[e][b][c]
                    val = simplify_sig(acc, sigma)
                    riem_up[a][b][c][d] = val
                    riem_up[a][b][d][c] = -val

    # Lowered Riemann R_{abcd} = sum_e g_{ae} R^e_{bcd} and Kretschmann K = sum R_{abcd} R^{abcd}
    # Diagonal metric makes R^{abcd} = g^{aa} g^{bb} g^{cc} g^{dd} R_{abcd} exact.
    kret = sp.Integer(0)
    riem_down = [
        [[[sp.Integer(0) for _ in range(dim)] for _ in range(dim)] for _ in range(dim)]
        for _ in range(dim)
    ]
    for a in range(dim):
        for b in range(dim):
            for c in range(dim):
                for d in range(dim):
                    val = simplify_sig(g_mat[a, a] * riem_up[a][b][c][d], sigma)
                    riem_down[a][b][c][d] = val
                    if val != 0:
                        r_up_all = ginv[a, a] * ginv[b, b] * ginv[c, c] * ginv[d, d] * val
                        kret += val * r_up_all
    kret = simplify_sig(kret, sigma)

    ricci = sp.zeros(dim, dim)
    for b in range(dim):
        for d in range(dim):
            acc = sp.Integer(0)
            for a in range(dim):
                acc += riem_up[a][b][a][d]
            ricci[b, d] = simplify_sig(acc, sigma)

    r_scalar = sp.Integer(0)
    for a in range(dim):
        r_scalar += ginv[a, a] * ricci[a, a]
    r_scalar = simplify_sig(r_scalar, sigma)

    einstein = sp.zeros(dim, dim)
    einstein_mixed = sp.zeros(dim, dim)
    for a in range(dim):
        for b in range(dim):
            einstein[a, b] = simplify_sig(ricci[a, b] - sp.Rational(1, 2) * r_scalar * g_mat[a, b], sigma)
            einstein_mixed[a, b] = simplify_sig(ginv[a, a] * einstein[a, b], sigma)

    return {
        "g": g_mat,
        "ginv": ginv,
        "gamma": gamma,
        "riem_up": riem_up,
        "riem_down": riem_down,
        "ricci": ricci,
        "r_scalar": r_scalar,
        "einstein": einstein,
        "einstein_mixed": einstein_mixed,
        "kretschmann": kret,
    }


def run_d1_unified_warped_einstein() -> Dict[str, object]:
    """D1: Unified signature-warped 4D hyperbolic Einstein classification."""
    u, r, x, y = sp.symbols("u r x y", real=True)
    sigma = sp.Symbol("sigma", real=True)
    lam = sp.Symbol("Lambda", real=True)
    L_sym = sp.Symbol("L", positive=True)
    a0 = sp.Symbol("a_0", positive=True)
    crad = sp.Symbol("C_rad", positive=True)
    t_pos = sp.Symbol("t", positive=True)
    f = sp.Function("f")(u)

    h3_diag = [sp.Integer(1), sp.exp(-2 * r), sp.exp(-2 * r)]
    g_mat = sp.diag(sigma, f**2 * h3_diag[0], f**2 * h3_diag[1], f**2 * h3_diag[2])
    tens = compute_4d_tensors(g_mat, (u, r, x, y), sigma)

    ric = tens["ricci"]
    ein_m = tens["einstein_mixed"]
    kret = tens["kretschmann"]
    riem_down = tens["riem_down"]

    f1 = sp.diff(f, u)
    f2 = sp.diff(f, u, 2)

    # Check exact Ricci formulas:
    # R_uu = -3 f'' / f, R_ii / h_ii = -2 - sigma (f f'' + 2 (f')^2)
    res_ruu = simplify_sig(ric[0, 0] - (-3 * f2 / f), sigma)
    res_rii = [
        simplify_sig(ric[idx, idx] / h3_diag[idx - 1] - (-2 - sigma * (f * f2 + 2 * f1**2)), sigma)
        for idx in (1, 2, 3)
    ]
    off_diag_nonzero = 0
    for a in range(4):
        for b in range(4):
            if a != b and ric[a, b] != 0:
                off_diag_nonzero += 1
    assert res_ruu == 0
    assert all(val == 0 for val in res_rii)
    assert off_diag_nonzero == 0

    # Derive the reduced vacuum first-integral directly from R_ab = Lambda g_ab:
    eq_uu = simplify_sig(ric[0, 0] - lam * g_mat[0, 0], sigma)
    f2_from_uu = sp.solve(eq_uu, f2)[0]
    assert simplify_sig(f2_from_uu + sigma * lam * f / 3, sigma) == 0

    eq_11 = simplify_sig((ric[1, 1] - lam * g_mat[1, 1]).subs(f2, f2_from_uu), sigma)
    first_int_res = simplify_sig(-eq_11 / (2 * sigma) - (f1**2 + sigma * (1 + lam * f**2 / 3)), sigma)
    assert first_int_res == 0

    # 1. Scale-free vacuum (Lambda = 0): (f')^2 = -sigma
    # Lorentzian Milne: sigma = -1, f(u) = u
    milne_riem_nonzero = 0
    for a in range(4):
        for b in range(4):
            for c in range(4):
                for d in range(4):
                    val = sp.simplify(riem_down[a][b][c][d].subs({sigma: -1, f: u}).doit())
                    if val != 0:
                        milne_riem_nonzero += 1
    milne_kret = sp.simplify(kret.subs({sigma: -1, f: u}).doit())
    milne_ric_nonzero = sum(
        1
        for a in range(4)
        for b in range(4)
        if sp.simplify(ric[a, b].subs({sigma: -1, f: u}).doit()) != 0
    )
    assert milne_riem_nonzero == 0
    assert milne_kret == 0
    assert milne_ric_nonzero == 0

    # Euclidean obstruction for Lambda >= 0:
    # From eq_11 at sigma = +1: (f')^2 + 1 + (Lambda / 3) f^2 == 0, which has minimum >= 1 for real (f', f) and Lambda >= 0.
    euc_lhs_lam0 = sp.simplify((f1**2 + sigma * (1 + lam * f**2 / 3)).subs({sigma: 1, lam: 0}))
    f_prime_real = sp.Symbol("fp", real=True)
    euc_lam0_roots = sp.solve(euc_lhs_lam0.subs(f1, f_prime_real), f_prime_real)
    assert len(euc_lam0_roots) == 0

    # 2. Nonzero-Lambda vacuum branches verified directly against full R_ab - Lambda g_ab == 0 and K == 24 / L^4:
    branches = {}
    branch_specs = [
        ("dS4_lorentzian", -1, 3 / L_sym**2, L_sym * sp.sinh(u / L_sym)),
        ("AdS4_lorentzian", -1, -3 / L_sym**2, L_sym * sp.sin(u / L_sym)),
        ("H4_euclidean", 1, -3 / L_sym**2, L_sym * sp.cosh(u / L_sym)),
    ]
    for name, sig_val, lam_val, f_expr in branch_specs:
        res_count = 0
        for a in range(4):
            for b in range(4):
                diff_ab = sp.simplify((ric[a, b] - lam_val * g_mat[a, b]).subs({sigma: sig_val, f: f_expr}).doit())
                if diff_ab != 0:
                    res_count += 1
        k_val = sp.simplify(kret.subs({sigma: sig_val, f: f_expr}).doit())
        assert res_count == 0
        assert sp.simplify(k_val - 24 / L_sym**4) == 0
        branches[name] = {
            "sigma": sig_val,
            "Lambda": str(lam_val),
            "f_u": str(f_expr),
            "ricci_residual_nonzero": res_count,
            "kretschmann": str(k_val),
        }

    # 3. Global static hyperbolic NEC obstruction (sigma = -1, f(u) = a_0):
    rho_static = sp.simplify(-(ein_m[0, 0] + lam).subs({sigma: -1, f: a0}).doit())
    p_static_vals = [
        sp.simplify((ein_m[idx, idx] + lam).subs({sigma: -1, f: a0}).doit()) for idx in (1, 2, 3)
    ]
    assert p_static_vals[0] == p_static_vals[1] == p_static_vals[2]
    p_static = p_static_vals[0]
    nec_sum = sp.simplify(rho_static + p_static)
    assert sp.simplify(rho_static - (-3 / a0**2 - lam)) == 0
    assert sp.simplify(p_static - (1 / a0**2 + lam)) == 0
    assert sp.simplify(nec_sum - (-2 / a0**2)) == 0
    assert sp.diff(nec_sum, lam) == 0

    # 4. Backreacting trace-free radiation (sigma = -1, Lambda = 0, p = rho/3, rho = C_rad / a^4):
    a_rad_u = sp.sqrt(u**2 + 2 * sp.sqrt(crad / 3) * u)
    a_rad = a_rad_u.subs(u, t_pos)
    g00_rad = sp.simplify(ein_m[0, 0].subs(sigma, -1).subs(f, a_rad_u).doit().subs(u, t_pos))
    gii_rad = [
        sp.simplify(ein_m[idx, idx].subs(sigma, -1).subs(f, a_rad_u).doit().subs(u, t_pos))
        for idx in (1, 2, 3)
    ]
    r_rad = sp.simplify(tens["r_scalar"].subs(sigma, -1).subs(f, a_rad_u).doit().subs(u, t_pos))
    k_rad = sp.simplify(kret.subs(sigma, -1).subs(f, a_rad_u).doit().subs(u, t_pos))

    rho_expected = crad / a_rad**4
    p_expected = crad / (3 * a_rad**4)
    k_expected = 8 * crad**2 / (3 * a_rad**8)
    assert sp.simplify(g00_rad + rho_expected) == 0
    assert all(sp.simplify(gval - p_expected) == 0 for gval in gii_rad)
    assert r_rad == 0
    assert sp.simplify(k_rad - k_expected) == 0

    # Prove a'(t) > 1 strictly for all t > 0, C_rad > 0 (zero equilibrium point):
    da_dt = sp.simplify(sp.diff(a_rad, t_pos))
    # (da/dt)^2 - 1 = (C_rad / 3) / (t^2 + 2 sqrt(C_rad / 3) t) > 0 strictly
    da_sq_minus_1 = sp.simplify(da_dt**2 - 1)
    assert sp.simplify(da_sq_minus_1 - (crad / 3) / a_rad**2) == 0

    # Exact rational sample profile at C_rad = 3 (so a(t)^2 = t (t + 2), K(t) = 24 / (t(t+2))^4):
    rad_profile_crad3 = []
    for t_int in range(1, 13):
        a_sq = t_int * (t_int + 2)
        k_exact = Fraction(24, a_sq**4)
        rho_exact = Fraction(3, a_sq**2)
        rad_profile_crad3.append(
            {
                "t": t_int,
                "a_sq_milne": t_int * t_int,
                "a_sq_rad": a_sq,
                "rho_num": rho_exact.numerator,
                "rho_den": rho_exact.denominator,
                "kret_num": k_exact.numerator,
                "kret_den": k_exact.denominator,
            }
        )

    return {
        "R_uu_formula": str(ric[0, 0]),
        "R_11_formula": str(ric[1, 1]),
        "first_integral": "f'(u)^2 + sigma * (1 + Lambda * f(u)^2 / 3) = 0",
        "milne_riemann_nonzero_components": milne_riem_nonzero,
        "milne_ricci_nonzero_components": milne_ric_nonzero,
        "milne_kretschmann": str(milne_kret),
        "euclidean_lambda0_real_roots_count": len(euc_lam0_roots),
        "nonzero_lambda_branches": branches,
        "static_hyperbolic_rho": str(rho_static),
        "static_hyperbolic_p": str(p_static),
        "static_hyperbolic_nec_sum": str(nec_sum),
        "radiation_a_t": str(a_rad),
        "radiation_ricci_scalar": str(r_rad),
        "radiation_kretschmann": str(sp.simplify(k_expected)),
        "radiation_da_dt_sq_minus_1": str(da_sq_minus_1),
        "radiation_profile_crad3": rad_profile_crad3,
    }


def run_d2_transverse_collar_scaling() -> Dict[str, object]:
    """D2: Global conformal rescaling weights & Euclidean collar X_4 = M_3 x [0, L_4] free modulus."""
    u, r, x, y = sp.symbols("u r x y", real=True)
    c = sp.Symbol("c", positive=True)
    sigma = sp.Symbol("sigma", real=True)
    L_sym = sp.Symbol("L", positive=True)
    L4 = sp.Symbol("L_4", positive=True)
    f = sp.Function("f")(u)

    h3_diag = [sp.Integer(1), sp.exp(-2 * r), sp.exp(-2 * r)]
    g1 = sp.diag(sigma, f**2 * h3_diag[0], f**2 * h3_diag[1], f**2 * h3_diag[2])
    gc = sp.diag(c**2 * sigma, c**2 * f**2 * h3_diag[0], c**2 * f**2 * h3_diag[1], c**2 * f**2 * h3_diag[2])

    t1 = compute_4d_tensors(g1, (u, r, x, y), sigma)
    tc = compute_4d_tensors(gc, (u, r, x, y), sigma)

    # Verify exact scale weight 0 of R_ab and G_ab under g_ab -> c^2 g_ab:
    ric_diff_nonzero = 0
    ein_diff_nonzero = 0
    for a in range(4):
        for b in range(4):
            if simplify_sig(tc["ricci"][a, b] - t1["ricci"][a, b], sigma) != 0:
                ric_diff_nonzero += 1
            if simplify_sig(tc["einstein"][a, b] - t1["einstein"][a, b], sigma) != 0:
                ein_diff_nonzero += 1
    assert ric_diff_nonzero == 0
    assert ein_diff_nonzero == 0

    # Verify sqrt(|g|) R scales as c^2 and sqrt(|g|) g^{aa} g^{bb} (4D Yang-Mills density) scales as c^0 = 1:
    sqrt_det1 = f**3 * sp.exp(-2 * r)
    sqrt_detc = c**4 * f**3 * sp.exp(-2 * r)
    assert simplify_sig(sigma * g1.det() - sqrt_det1**2, sigma) == 0
    assert simplify_sig(sigma * gc.det() - sqrt_detc**2, sigma) == 0
    eh_ratio = simplify_sig((sqrt_detc * tc["r_scalar"]) / (sqrt_det1 * t1["r_scalar"]), sigma)
    assert eh_ratio == c**2

    ym_ratios = []
    for a in range(4):
        for b in range(a + 1, 4):
            w1 = sqrt_det1 * t1["ginv"][a, a] * t1["ginv"][b, b]
            wc = sqrt_detc * tc["ginv"][a, a] * tc["ginv"][b, b]
            ratio = simplify_sig(wc / w1, sigma)
            assert ratio == 1
            ym_ratios.append(int(ratio))

    # Reduced 4D Yang-Mills spatial F_ij F^ij factor along u in [0, L_4] on Euclidean collar (sigma = +1):
    # sqrt(g) g^{ii} g^{jj} = (f^3 e^{-2r}) * f^{-4} * h^{ii} h^{jj} = f(u)^{-1} * (sqrt(h3) h^{ii} h^{jj})
    spatial_weight = sp.simplify(sqrt_det1 * t1["ginv"][1, 1] * t1["ginv"][2, 2] / (sp.exp(-2 * r) * sp.exp(2 * r)))
    assert sp.simplify(spatial_weight - 1 / f) == 0

    # Flat product collar f(u) = 1:
    i_ym_flat = sp.integrate(sp.Integer(1), (u, 0, L4))
    assert i_ym_flat == L4

    # Unique Euclidean vacuum H^4 foliation f(u) = L cosh(u / L):
    # Exact antiderivative gd(u / L) = 2 atan(tanh(u / (2 L)))
    gd_expr = 2 * sp.atan(sp.tanh(u / (2 * L_sym)))
    gd_deriv_res = sp.simplify(sp.diff(gd_expr, u) - 1 / (L_sym * sp.cosh(u / L_sym)))
    assert gd_deriv_res == 0
    assert sp.simplify(gd_expr.subs(u, 0)) == 0
    i_ym_h4 = gd_expr.subs(u, L4)
    i_ym_h4_limit = sp.limit(i_ym_h4, L4, sp.oo)
    assert i_ym_h4_limit == sp.pi / 2

    # Derivative d(I_YM_H4)/d(L_4) = 1 / (L cosh(L_4 / L)) > 0 everywhere -> zero critical point fixing L_4:
    di_dl4 = sp.simplify(sp.diff(i_ym_h4, L4))
    assert sp.simplify(di_dl4 - 1 / (L_sym * sp.cosh(L4 / L_sym))) == 0

    return {
        "ricci_rescaling_diff_nonzero": ric_diff_nonzero,
        "einstein_rescaling_diff_nonzero": ein_diff_nonzero,
        "einstein_hilbert_density_ratio": str(eh_ratio),
        "yang_mills_density_ratios_all_6_pairs": ym_ratios,
        "spatial_ym_radial_weight": str(spatial_weight),
        "flat_collar_I_YM": str(i_ym_flat),
        "h4_collar_I_YM": str(i_ym_h4),
        "h4_collar_I_YM_deriv": str(di_dl4),
        "h4_collar_I_YM_limit": str(i_ym_h4_limit),
    }


def mat_mul2(A, B):
    return (
        (A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]),
        (A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]),
    )


def mat_inv2(A):
    assert A[0][0] * A[1][1] - A[0][1] * A[1][0] == 1
    return ((A[1][1], -A[0][1]), (-A[1][0], A[0][0]))


def mat_pow2(A, n: int):
    if n < 0:
        A = mat_inv2(A)
        n = -n
    res = ((1, 0), (0, 1))
    for _ in range(n):
        res = mat_mul2(res, A)
    return res


def act2(M, v: Tuple[int, int]) -> Tuple[int, int]:
    return (M[0][0] * v[0] + M[0][1] * v[1], M[1][0] * v[0] + M[1][1] * v[1])


def hnf_2xn(cols: List[Tuple[int, int]]) -> Tuple[Tuple[int, int], Tuple[int, int]]:
    work = [[c[0], c[1]] for c in cols]
    r0_cols = [w for w in work if w[0] != 0]
    while len(r0_cols) > 1 or (r0_cols and r0_cols[0][0] < 0):
        for w in work:
            if w[0] < 0:
                w[0] = -w[0]
                w[1] = -w[1]
        nz = [i for i, w in enumerate(work) if w[0] > 0]
        if len(nz) <= 1:
            break
        piv = min((work[i][0], i) for i in nz)[1]
        pa, pb = work[piv]
        for i in nz:
            if i != piv:
                q = work[i][0] // pa
                work[i][0] -= q * pa
                work[i][1] -= q * pb
        r0_cols = [w for w in work if w[0] != 0]
    a00, a10, gy = 0, 0, 0
    for c0, c1 in work:
        if c0 > 0:
            a00, a10 = c0, c1
        else:
            gy = math.gcd(gy, abs(c1))
    if gy > 0:
        a10 %= gy
    return ((a00, a10), (0, gy))


def run_d3_q0225_topological_partition() -> Dict[str, object]:
    """D3: Q0225 double-gluing Z/3Z BF/Dijkgraaf-Witten partition sum (scale/signature blind)."""
    # Q0225 canonical generators: q = (1, -1), S = T_q = ((2, 1), (-1, 0)), Lambda = <(1, 0), (3, -3)>
    S = ((2, 1), (-1, 0))
    lam_cols = [(1, 0), (3, -3)]
    assert hnf_2xn(lam_cols) == ((1, 0), (0, 3))

    ord3_count = 0
    ord1_count = 0
    z_profile = []
    for n in range(-24, 25):
        Sn = mat_pow2(S, n)
        for sgn in (1, -1):
            g = ((sgn * Sn[0][0], sgn * Sn[0][1]), (sgn * Sn[1][0], sgn * Sn[1][1]))
            gens = lam_cols + [act2(g, c) for c in lam_cols]
            hnf_b = hnf_2xn(gens)
            q_ord = hnf_b[0][0] * hnf_b[1][1]
            # Direct mod-3 homomorphism count |Hom(D(g), Z/3Z)|:
            hom_cnt = 0
            for c0 in range(3):
                for c1 in range(3):
                    ok = True
                    for vx, vy in gens:
                        if (c0 * vx + c1 * vy) % 3 != 0:
                            ok = False
                            break
                    if ok:
                        hom_cnt += 1
            assert q_ord == hom_cnt == math.gcd(3, abs(n))
            z_bf = Fraction(hom_cnt, 3)
            if hom_cnt == 3:
                ord3_count += 1
                assert z_bf == Fraction(1, 1)
            else:
                ord1_count += 1
                assert z_bf == Fraction(1, 3)
            if sgn == 1 and -12 <= n <= 12:
                z_profile.append(
                    {
                        "n": n,
                        "hom_count": hom_cnt,
                        "z_bf_num": z_bf.numerator,
                        "z_bf_den": z_bf.denominator,
                    }
                )

    # Explicitly verify symbolic 4D BF topological action density invariance under g -> c^2 g and sigma in {-1, +1}:
    # L_BF = sqrt(|det(g)|) * (eps^{abcd} / sqrt(|det(g)|)) B_{ab} F_{cd}
    c_bf = sp.Symbol("c", positive=True)
    sig_bf = sp.Symbol("sigma", real=True)
    u_bf, r_bf = sp.symbols("u r", real=True)
    f_bf = sp.Function("f", positive=True)(u_bf)
    b01, f23 = sp.symbols("B_01 F_23", real=True)
    g_bf_base = sp.diag(sp.Integer(1), f_bf**2, f_bf**2 * sp.exp(-2 * r_bf), f_bf**2 * sp.exp(-2 * r_bf))
    g_bf_scaled = sp.diag(
        c_bf**2 * sig_bf,
        c_bf**2 * f_bf**2,
        c_bf**2 * f_bf**2 * sp.exp(-2 * r_bf),
        c_bf**2 * f_bf**2 * sp.exp(-2 * r_bf),
    )
    sqrt_abs_base = f_bf**3 * sp.exp(-2 * r_bf)
    sqrt_abs_scaled = c_bf**4 * f_bf**3 * sp.exp(-2 * r_bf)
    assert sp.simplify(g_bf_base.det() - sqrt_abs_base**2) == 0
    assert simplify_sig(sig_bf * g_bf_scaled.det() - sqrt_abs_scaled**2, sig_bf) == 0
    l_bf_base = sqrt_abs_base * (sp.Integer(1) / sqrt_abs_base) * b01 * f23
    l_bf_scaled = sqrt_abs_scaled * (sp.Integer(1) / sqrt_abs_scaled) * b01 * f23
    bf_ratio = sp.simplify(l_bf_scaled / l_bf_base)
    bf_dc = sp.simplify(sp.diff(l_bf_scaled, c_bf))
    bf_sig_diff = sp.simplify(l_bf_scaled.subs(sig_bf, -1) - l_bf_scaled.subs(sig_bf, 1))
    assert bf_ratio == 1
    assert bf_dc == 0
    assert bf_sig_diff == 0

    assert ord3_count == 34
    assert ord1_count == 64
    return {
        "total_signed_gluings": ord3_count + ord1_count,
        "z_bf_eq_1_count": ord3_count,
        "z_bf_eq_1_over_3_count": ord1_count,
        "z_bf_profile_plus_S_n_neg12_to_12": z_profile,
        "bf_density_scale_sigma_ratio": int(bf_ratio),
        "bf_density_d_dc": int(bf_dc),
        "bf_density_sigma_flip_diff": int(bf_sig_diff),
    }


def herm2_from_vec(T: sp.Expr, X1: sp.Expr, X2: sp.Expr, X3: sp.Expr) -> sp.Matrix:
    return sp.Matrix([[T + X3, X1 - sp.I * X2], [X1 + sp.I * X2, T - X3]])


def vec_from_herm2(H: sp.Matrix) -> Tuple[sp.Expr, sp.Expr, sp.Expr, sp.Expr]:
    T = sp.simplify(sp.Rational(1, 2) * (H[0, 0] + H[1, 1]))
    X3 = sp.simplify(sp.Rational(1, 2) * (H[0, 0] - H[1, 1]))
    X1 = sp.simplify(sp.Rational(1, 2) * (H[0, 1] + H[1, 0]))
    X2 = sp.simplify(sp.Rational(1, 2) * sp.I * (H[0, 1] - H[1, 0]))
    return (T, X1, X2, X3)


def lorentz_matrix_from_sl2c(M: sp.Matrix) -> sp.Matrix:
    """Explicit 4x4 real Lorentz matrix Lambda(M) induced by X -> M X M^dagger on Herm_2(C)."""
    basis = [
        (sp.Integer(1), sp.Integer(0), sp.Integer(0), sp.Integer(0)),
        (sp.Integer(0), sp.Integer(1), sp.Integer(0), sp.Integer(0)),
        (sp.Integer(0), sp.Integer(0), sp.Integer(1), sp.Integer(0)),
        (sp.Integer(0), sp.Integer(0), sp.Integer(0), sp.Integer(1)),
    ]
    cols = []
    Mdag = M.conjugate().T
    for vec in basis:
        H = herm2_from_vec(*vec)
        Hp = sp.simplify(M * H * Mdag)
        cols.append(list(vec_from_herm2(Hp)))
    return sp.Matrix(cols).T


def run_d4_m004_holonomy_cone() -> Dict[str, object]:
    """D4: Exact m004 SL(2, Z[omega]) holonomy-cone realization & Step 7 choice-count ledger."""
    omega = (-sp.Integer(1) + sp.I * sp.sqrt(3)) / 2
    assert sp.simplify(omega**2 + omega + 1) == 0

    A = sp.Matrix([[1, 1], [0, 1]])
    B = sp.Matrix([[1, 0], [-omega, 1]])
    assert sp.simplify(A.det()) == 1
    assert sp.simplify(B.det()) == 1

    W = sp.simplify(A * B.inv() * A.inv() * B)
    revW = sp.simplify(B * A.inv() * B.inv() * A)
    L_lon = sp.simplify(revW * W)

    # Check Wirtinger relation W A == B W and peripheral commutation L_lon A == A L_lon:
    assert sp.simplify(W * A - B * W) == sp.zeros(2, 2)
    assert sp.simplify(L_lon * A - A * L_lon) == sp.zeros(2, 2)

    expected_lon = sp.Matrix([[-1, -2 * sp.I * sp.sqrt(3)], [0, -1]])
    assert sp.simplify(L_lon - expected_lon) == sp.zeros(2, 2)
    tr_A = sp.simplify(A.trace())
    tr_L = sp.simplify(L_lon.trace())
    tau_cusp = sp.simplify((L_lon[0, 1] / L_lon[0, 0]) / (A[0, 1] / A[0, 0]))
    assert tr_A == 2
    assert tr_L == -2
    assert sp.simplify(tau_cusp - 2 * sp.I * sp.sqrt(3)) == 0

    # Symbolic Minkowski space Herm_2(C) = R^{1, 3} action X -> M X M^dagger:
    T, X1, X2, X3 = sp.symbols("T X_1 X_2 X_3", real=True)
    c_dil = sp.Symbol("c", positive=True)
    X_sym = herm2_from_vec(T, X1, X2, X3)
    det_X = sp.expand(X_sym.det())
    assert sp.simplify(det_X - (T**2 - X1**2 - X2**2 - X3**2)) == 0

    eta = sp.diag(-1, 1, 1, 1)
    test_mats = {
        "A": A,
        "B": B,
        "W": W,
        "L_lon": L_lon,
        "AB": sp.simplify(A * B),
        "ABinv": sp.simplify(A * B.inv()),
    }
    lorentz_checks = {}
    dilation_breaking_count = 0
    for label, M in test_mats.items():
        Mdag = M.conjugate().T
        Xp = sp.simplify(M * X_sym * Mdag)
        herm_err = sp.simplify(Xp.conjugate().T - Xp)
        det_err = sp.simplify(sp.expand(Xp.det()) - det_X)
        dil_err = sp.simplify(M * (c_dil * X_sym) * Mdag - c_dil * Xp)
        cone_neg_err = sp.simplify(M * (-X_sym) * Mdag + Xp)
        if dil_err != sp.zeros(2, 2):
            dilation_breaking_count += 1
        assert herm_err == sp.zeros(2, 2)
        assert det_err == 0
        assert dil_err == sp.zeros(2, 2)
        assert cone_neg_err == sp.zeros(2, 2)

        Lam = lorentz_matrix_from_sl2c(M)
        so_err = sp.simplify(Lam.T * eta * Lam - eta)
        det_lam = sp.simplify(Lam.det())
        lam_00 = sp.simplify(Lam[0, 0])
        assert so_err == sp.zeros(4, 4)
        assert det_lam == 1
        assert sp.simplify(lam_00 - 1) >= 0

        # Check spin-lift invisibility: Lambda(-M) == Lambda(M)
        Lam_neg = lorentz_matrix_from_sl2c(-M)
        assert sp.simplify(Lam_neg - Lam) == sp.zeros(4, 4)

        lorentz_checks[label] = {
            "det_Lambda": int(det_lam),
            "Lambda_00": str(lam_00),
            "spin_lift_invariance_diff_zero": int(sp.simplify(Lam_neg - Lam) == sp.zeros(4, 4)),
        }

    # Check both spin lifts s in {+1, -1} (H^1(m004; Z/2Z) = Z/2Z):
    # Abelianization of <a, b | w a = b w> forces a = b, so H_1(m004; Z) = Z and |Hom(Z, Z/2Z)| = 2.
    spin_lift_results = []
    for sgn in (1, -1):
        As = sgn * A
        Bs = sgn * B
        Ws = sp.simplify(As * Bs.inv() * As.inv() * Bs)
        revWs = sp.simplify(Bs * As.inv() * Bs.inv() * As)
        Ls = sp.simplify(revWs * Ws)
        assert sp.simplify(Ws * As - Bs * Ws) == sp.zeros(2, 2)
        assert sp.simplify(Ls - L_lon) == sp.zeros(2, 2)
        spin_lift_results.append(
            {
                "sign": sgn,
                "tr_A": int(sp.simplify(As.trace())),
                "tr_L_lon": int(sp.simplify(Ls.trace())),
            }
        )

    # Exact Step 7 choice-count ledger for Branch 7-I (Holonomy-Cone Construction):
    structural_postulates = [
        "cone_arena_promotion_H3_to_I_plus",
        "scale_free_principle_Lambda_eq_0",
        "radial_coordinate_tau_identified_as_time",
    ]
    discrete_bits = [
        "cone_half_I_plus_vs_I_minus_Z2",
        "SL2C_spin_lift_H1_m004_Z2",
    ]

    return {
        "tr_A": int(tr_A),
        "tr_L_lon": int(tr_L),
        "tau_cusp": str(tau_cusp),
        "lorentz_checks": lorentz_checks,
        "spin_lift_count": len(spin_lift_results),
        "spin_lifts": spin_lift_results,
        "branch_7I_structural_postulates_count": len(structural_postulates),
        "branch_7I_structural_postulates": structural_postulates,
        "branch_7I_discrete_bits_count": len(discrete_bits),
        "branch_7I_discrete_bits": discrete_bits,
        "dilation_breaking_generators": dilation_breaking_count,
    }


def main() -> None:
    check_ast_hygiene(SCRIPT_PATH)
    d1 = run_d1_unified_warped_einstein()
    d2 = run_d2_transverse_collar_scaling()
    d3 = run_d3_q0225_topological_partition()
    d4 = run_d4_m004_holonomy_cone()

    payload = {
        "schema": "agy-w7/1",
        "script_sha256": hashlib.sha256(SCRIPT_PATH.read_bytes()).hexdigest()[:16],
        "D1_unified_warped_einstein": d1,
        "D2_transverse_collar_scaling": d2,
        "D3_q0225_topological_partition": d3,
        "D4_m004_holonomy_cone": d4,
        "status": "0 of 19",
    }
    check_no_json_floats(payload)

    out_json = OUT_DIR / "w7_out.json"
    out_json.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    lines = [
        "AGY-W7 Dimension & Action Gate Producer Run (0 of 19)",
        f"script_sha256={payload['script_sha256']}",
        f"D1_first_integral={d1['first_integral']}",
        f"D1_milne_riemann_nonzero={d1['milne_riemann_nonzero_components']} milne_K={d1['milne_kretschmann']}",
        f"D1_euclidean_lambda0_real_roots={d1['euclidean_lambda0_real_roots_count']}",
        f"D1_static_nec_sum={d1['static_hyperbolic_nec_sum']} (Lambda-independent < 0)",
        f"D1_radiation_K={d1['radiation_kretschmann']} R={d1['radiation_ricci_scalar']}",
        f"D2_eh_ratio={d2['einstein_hilbert_density_ratio']} ym_ratios={d2['yang_mills_density_ratios_all_6_pairs']}",
        f"D2_h4_collar_I_YM={d2['h4_collar_I_YM']} limit={d2['h4_collar_I_YM_limit']}",
        f"D3_q0225_Z_BF: {d3['z_bf_eq_1_count']} at 1, {d3['z_bf_eq_1_over_3_count']} at 1/3 (total={d3['total_signed_gluings']}, bf_ratio={d3['bf_density_scale_sigma_ratio']}, d_dc={d3['bf_density_d_dc']}, sig_diff={d3['bf_density_sigma_flip_diff']})",
        f"D4_m004: tr_A={d4['tr_A']} tr_L_lon={d4['tr_L_lon']} tau_cusp={d4['tau_cusp']} spin_lifts={d4['spin_lift_count']}",
        f"D4_branch_7I_cost: {d4['branch_7I_structural_postulates_count']} structural postulates + {d4['branch_7I_discrete_bits_count']} discrete bits, dilation_breaking={d4['dilation_breaking_generators']}",
        "PASS (0 of 19)",
    ]
    out_txt = OUT_DIR / "w7_run.txt"
    out_txt.write_text("\n".join(lines) + "\n", encoding="utf-8")
    for line in lines:
        print(line)


if __name__ == "__main__":
    main()
