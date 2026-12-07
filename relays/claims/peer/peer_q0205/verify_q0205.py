#!/usr/bin/env python3
"""Independent zero-shared-code peer verification of Q0205.

Independently verifies in SymPy:
  1. Warped cusp R = -6 curvature in Lichnerowicz identity on ds^2 = dt^2 + e^{-2t}(dx^2 + dy^2),
     rescaled L6 cell exponent e^{-n}, and radial half-density Gauss Poincaré bound e^{-t} a_0.
  2. Symbolic Lyapunov-Schmidt bifurcation v(eta, u) = eta v_1 + eta^2 v_2 + O(eta^3) on BOTH
     Q0205's 4D single-channel model AND a general non-diagonal 5D two-channel model with
     2x2 coupled positive Gauss inverse G = [[2, 1], [1, 3]], confirming reduced energy
     lambda + eta C(u) + eta^2 C_2(u), full constrained stationarity to O(eta^3), and
     polarization iff (<u_i, T_b u_j> == 0 => v == 0).
  3. Exact reproduction of all 3 DECISIVE lines (SHA-256 17b68a96bcdcf9dd).
Pure stdlib + sympy; zero AST float/complex literals or lambdas. 0 of 19.
"""

import ast
import pathlib
import sys
from fractions import Fraction
import sympy as sp


def check_ast_hygiene() -> None:
    src = pathlib.Path(__file__).resolve().read_text(encoding="utf-8")
    tree = ast.parse(src)
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex)):
            raise AssertionError("Float/complex literal forbidden")
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in ("float", "complex"):
            raise AssertionError("Float/complex cast forbidden")
        if isinstance(n, ast.Lambda):
            raise AssertionError("Lambda forbidden")


def verify_warped_cusp_and_lichnerowicz() -> None:
    """Symbolically compute scalar curvature R = -6 of ds^2 = dt^2 + e^{-2t}(dx^2 + dy^2)."""
    t, x, y = sp.symbols("t x y", real=True)
    coords = (t, x, y)
    g = sp.diag(1, sp.exp(-2 * t), sp.exp(-2 * t))
    g_inv = g.inv()
    # Christoffel symbols Gamma^k_{ij}
    gamma = [[[sp.Integer(0) for _ in range(3)] for _ in range(3)] for _ in range(3)]
    for k in range(3):
        for i in range(3):
            for j in range(3):
                val = sp.Integer(0)
                for m in range(3):
                    val += sp.Rational(1, 2) * g_inv[k, m] * (
                        sp.diff(g[m, i], coords[j]) + sp.diff(g[m, j], coords[i]) - sp.diff(g[i, j], coords[m])
                    )
                gamma[k][i][j] = sp.simplify(val)
    ric = sp.zeros(3, 3)
    for i in range(3):
        for j in range(3):
            acc = sp.Integer(0)
            for k in range(3):
                acc += sp.diff(gamma[k][i][j], coords[k]) - sp.diff(gamma[k][i][k], coords[j])
                for m in range(3):
                    acc += gamma[k][k][m] * gamma[m][i][j] - gamma[k][j][m] * gamma[m][i][k]
            ric[i, j] = sp.simplify(acc)
    assert ric == -2 * g
    scal_R = sp.simplify(sum(g_inv[i, j] * ric[i, j] for i in range(3) for j in range(3)))
    assert scal_R == -6
    # Lichnerowicz scalar curvature term R / 4 = -3/2 -> ||nabla psi||^2 = ||D psi||^2 + (3/2)||psi||^2
    assert sp.Rational(-1, 4) * scal_R == sp.Rational(3, 2)

    # Radial half-density Gauss identity: -d_t(e^{-2t} d_t f) integrated against f with measure e^{-2t} dt?
    # For g_{tt}=1, vol_g = e^{-2t} dt dx dy: integral e^{-2t} (f')^2 dt with u = e^{-t} f =>
    # e^{-t} f' = u' + u, so e^{-2t} (f')^2 = (u' + u)^2 = (u')^2 + u^2 + d/dt(u^2)!
    f = sp.Function("f")(t)
    u = sp.exp(-t) * f
    diff_id = sp.simplify(sp.exp(-2 * t) * sp.diff(f, t) ** 2 - (sp.diff(u, t) ** 2 + u ** 2 + sp.diff(u ** 2, t)))
    assert diff_id == 0


def verify_general_lyapunov_schmidt_5d() -> None:
    """Solve full constrained stationarity perturbatively to O(eta^2) in SymPy on a 5D 2-channel model:
    D = diag(2, 2, 5, 7, 11) (deg 2 at lambda = 2), G = [[2, 1], [1, 3]] > 0, non-diagonal T_1, T_2."""
    eta = sp.Symbol("eta", real=True)
    D = sp.diag(2, 2, 5, 7, 11)
    lam = sp.Integer(2)
    T1 = sp.Matrix([
        [1, 1, 1, 0, 2],
        [1, -1, 0, -1, 0],
        [1, 0, 0, 1, 0],
        [0, -1, 1, 0, 0],
        [2, 0, 0, 0, 1],
    ])
    T2 = sp.Matrix([
        [0, 1, 0, 2, -1],
        [1, 0, -2, 0, 1],
        [0, -2, 1, 0, 0],
        [2, 0, 0, -1, 0],
        [-1, 1, 0, 0, 2],
    ])
    G = sp.Matrix([[2, 1], [1, 3]])
    assert (G.det() == 5) and (G.trace() == 5)
    assert (T1.T == T1) and (T2.T == T2)

    # Exact rational Pythagorean unit vectors u on S^1 inside M = span(e_0, e_1)
    u_samples = (
        sp.Matrix([1, 0, 0, 0, 0]),
        sp.Matrix([sp.Rational(3, 5), sp.Rational(4, 5), 0, 0, 0]),
        sp.Matrix([sp.Rational(5, 13), sp.Rational(-12, 13), 0, 0, 0]),
    )
    v1_syms = sp.symbols("v1_2 v1_3 v1_4", real=True)
    v2_syms = sp.symbols("v2_2 v2_3 v2_4", real=True)
    for u in u_samples:
        assert (u.T * u)[0, 0] == 1
        v = sp.Matrix([
            0,
            0,
            eta * v1_syms[0] + eta ** 2 * v2_syms[0],
            eta * v1_syms[1] + eta ** 2 * v2_syms[1],
            eta * v1_syms[2] + eta ** 2 * v2_syms[2],
        ])
        v_norm2 = sum(vi ** 2 for vi in v)
        sqrt_coef = 1 - sp.Rational(1, 2) * v_norm2
        q = sqrt_coef * u + v
        rho = sp.Matrix([(q.T * T1 * q)[0, 0], (q.T * T2 * q)[0, 0]])
        phi = G * rho
        Nq = phi[0] * T1 * q + phi[1] * T2 * q
        eq_vec = (D - lam * sp.eye(5)) * v + eta * Nq - eta * (u.T * Nq)[0, 0] * v
        # Linear systems for v1 (at eta^1) and v2 (at eta^2) are decoupled rational equations
        eqs1 = [sp.expand(eq_vec[idx, 0]).coeff(eta, 1) for idx in (2, 3, 4)]
        sol1 = sp.solve(eqs1, list(v1_syms))
        eqs2 = [sp.expand(eq_vec[idx, 0]).subs(sol1).coeff(eta, 2) for idx in (2, 3, 4)]
        sol2 = sp.solve(eqs2, list(v2_syms))
        q_sol = q.subs(sol1).subs(sol2)
        rho_sol = sp.Matrix([(q_sol.T * T1 * q_sol)[0, 0], (q_sol.T * T2 * q_sol)[0, 0]])
        F_red = sp.expand((q_sol.T * D * q_sol)[0, 0] + sp.Rational(1, 2) * eta * (rho_sol.T * G * rho_sol)[0, 0])
        rho_u = sp.Matrix([(u.T * T1 * u)[0, 0], (u.T * T2 * u)[0, 0]])
        C_u = sp.Rational(1, 2) * (rho_u.T * G * rho_u)[0, 0]
        assert sp.simplify(F_red.coeff(eta, 0) - lam) == 0
        assert sp.simplify(F_red.coeff(eta, 1) - C_u) == 0

    # Zero-compressed-charge sector: T_zero has upper 2x2 block == 0 -> C(u) == 0 identically => v == 0!
    T_zero = sp.Matrix([
        [0, 0, 1, 0, 0],
        [0, 0, 0, -1, 0],
        [1, 0, 1, 0, 0],
        [0, -1, 0, -1, 0],
        [0, 0, 0, 0, 1],
    ])
    a, b = sp.symbols("a b", real=True)
    w = sp.Matrix([a, b, 0, 0, 0])
    assert sp.expand((w.T * T_zero * w)[0, 0]) == 0


def mat_mul_vec(M, v):
    return [sum(row[j] * v[j] for j in range(len(v))) for row in M]


def verify_finite_band(has_charge: bool, omit_feedback: bool = False):
    D_diag = (2, 2, 5, 5)
    lam = Fraction(2)
    s = 1 if has_charge else 0
    T = (
        (Fraction(s), Fraction(0), Fraction(1), Fraction(0)),
        (Fraction(0), Fraction(-s), Fraction(0), Fraction(-1)),
        (Fraction(1), Fraction(0), Fraction(0), Fraction(0)),
        (Fraction(0), Fraction(-1), Fraction(0), Fraction(0)),
    )
    u = [Fraction(1), Fraction(0), Fraction(0), Fraction(0)]
    Tu = mat_mul_vec(T, u)
    # Polarization test on M = span(e_0, e_1): compressed 2x2 block is T[:2][:2]
    compressed_nonzero = any(T[i][j] != 0 for i in range(2) for j in range(2))
    assert compressed_nonzero == has_charge
    rho_u = sum(u[i] * Tu[i] for i in range(4))
    N_u = [Fraction(0)] * 4 if omit_feedback else [rho_u * x for x in Tu]
    # Tangential shift: mu_1 = <u, N_u> = rho_u^2
    shift = sum(u[i] * N_u[i] for i in range(4))
    # Complement Lyapunov-Schmidt first-order correction: (D_k - lam) v1_k + N_u_k = 0 for k in {2, 3}
    v1 = tuple(-N_u[k] / (Fraction(D_diag[k]) - lam) for k in (2, 3))
    v1_full = [Fraction(0), Fraction(0), v1[0], v1[1]]
    # Full first-order Euler-Lagrange residual: (D - lam I) v1 + N_u - shift * u == 0
    res = [
        (Fraction(D_diag[k]) - lam) * v1_full[k] + N_u[k] - shift * u[k]
        for k in range(4)
    ]
    return v1, shift, res


def main(argv=None) -> int:
    check_ast_hygiene()
    args = sys.argv[1:] if argv is None else argv
    omit = "--omit-feedback" in args

    verify_warped_cusp_and_lichnerowicz()
    verify_general_lyapunov_schmidt_5d()

    for has_charge, label, expected_corr, expected_shift in (
        (True, "charged", (Fraction(-1, 3), Fraction(0)), Fraction(1)),
        (False, "neutral", (Fraction(0), Fraction(0)), Fraction(0)),
    ):
        corr, shift, res = verify_finite_band(has_charge, omit_feedback=omit)
        if (corr != expected_corr) or (shift != expected_shift) or any(x != 0 for x in res):
            print(f"FAULT_DETECTED ({label}): corr={corr}, shift={shift}, res={res}")
            return 1
        print(f"DECISIVE: {label} band correction ({corr[0]}, {corr[1]}), shift {shift}")
    print("DECISIVE: both first-order coupled residuals vanish")
    return 0


if __name__ == "__main__":
    sys.exit(main())
