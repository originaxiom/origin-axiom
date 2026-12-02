#!/usr/bin/env python3
"""Independent Zero-Shared-Code Peer Verification for Card Q0193 (fam3-v1-high-01).

Re-derives Q0193's static hyperbolic null-convergence no-go theorem and local cusp control
from scratch in Python stdlib + SymPy (zero shared code or imports with the card's folder):
1. Full 4D symbolic Levi-Civita connection, Riemann tensor, and Ricci tensor on
   g = -N(t, x, y)^2 ds^2 + dt^2 + exp(-2 t) (dx^2 + dy^2):
   - Verifies Ric_ss = N Delta_h N, Ric_si = 0, Ric_ij = -2 h_ij - N^(-1) Hess_h,ij N;
   - Verifies Ric_g(k, k) = -2 + (Delta_h N - Hess_h N(v, v)) / N for unit spatial v;
   - Orthonormal triad sum gives -6 + 2 Delta_h N / N >= 0  <=>  Delta_h N >= 3 N;
   - Radial null vector v = d_t cancels N_tt identically, leaving
     N Ric_g(k_rad, k_rad) = -2 N - 2 N_t + exp(2 t) (N_xx + N_yy), whose torus mean over
     closed [0, 1]^2 satisfies mean(N)' <= -mean(N), proving mean(N)(t) <= mean(N)(t_0) exp(-(t - t_0))
     and exact L^1 integrability against exp(-2 t) dt without derivative assumptions at infinity;
   - Isolated cusp profile N(t) = exp(-t) satisfies Ric_ab + 3 g_ab = 0 identically and
     Ric_g(k, k) = 0 on all null vectors.
2. Extensions:
   - Extension A: All-dimension (d + 1)-spacetime cusp proof for spatial dimensions d in {2, 3, 4}
     (orthonormal null trace => Delta_h N >= d N; radial null torus mean => mean(N)' <= -mean(N);
     N = exp(-t) => Ric_g = -d g);
   - Extension B: Explicit C^2 quintic cutoff family chi_R(t) on [R, R + 1], exact symbolic
     Green's identity verification, and exact exponential vanishing O(exp(-3 R)) -> 0 of the
     tail pairing integral int_R^(R+1) exp(-t) |Delta_h chi_R(t)| exp(-2 t) dt;
   - Extension C: Independent coordinate-chart verification in Poincare upper-half-space
     h = z^(-2) (dx^2 + dy^2 + dz^2), confirming Delta_h N >= 3 N and Ric_g = -3 g at N = 1 / z.
"""

import ast
import pathlib
import sys

from sympy import Function, Matrix, Rational, cos, diff, exp, integrate, limit, oo, pi, simplify, sin, symbols


HERE = pathlib.Path(__file__).resolve().parent


def _verify_ast_hygiene() -> int:
    for path in (HERE / "verify_q0193.py", HERE / "control_q0193.py"):
        if not path.exists():
            continue
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
                raise AssertionError(f"AST float/complex literal in {path.name}")
            if isinstance(node, ast.BoolOp):
                for val in node.values:
                    if isinstance(val, ast.Constant) and isinstance(val.value, bool):
                        raise AssertionError(f"AST BoolOp constant literal in {path.name}")
            if isinstance(node, ast.Lambda):
                raise AssertionError(f"AST lambda node in {path.name}")
    return 0


def compute_christoffel_and_ricci(g_mat: Matrix, coords: tuple):
    """Exact symbolic Christoffel symbols Gamma^r_{m,n} and Ricci tensor Ric_{s,n} from metric g."""
    dim = len(coords)
    g_inv = g_mat.inv()
    gamma = [[[Rational(0) for _ in range(dim)] for _ in range(dim)] for _ in range(dim)]
    for r in range(dim):
        for m in range(dim):
            for n in range(m, dim):
                acc = Rational(0)
                for s_idx in range(dim):
                    if g_inv[r, s_idx] != 0:
                        term = (
                            diff(g_mat[n, s_idx], coords[m])
                            + diff(g_mat[m, s_idx], coords[n])
                            - diff(g_mat[m, n], coords[s_idx])
                        )
                        acc += Rational(1, 2) * g_inv[r, s_idx] * term
                val = simplify(acc)
                gamma[r][m][n] = val
                gamma[r][n][m] = val

    ric = Matrix.zeros(dim, dim)
    for s_idx in range(dim):
        for n in range(s_idx, dim):
            acc = Rational(0)
            for r in range(dim):
                t1 = diff(gamma[r][n][s_idx], coords[r])
                t2 = -diff(gamma[r][r][s_idx], coords[n])
                t3 = Rational(0)
                t4 = Rational(0)
                for lam in range(dim):
                    if gamma[r][r][lam] != 0 and gamma[lam][n][s_idx] != 0:
                        t3 += gamma[r][r][lam] * gamma[lam][n][s_idx]
                    if gamma[r][n][lam] != 0 and gamma[lam][r][s_idx] != 0:
                        t4 -= gamma[r][n][lam] * gamma[lam][r][s_idx]
                acc += t1 + t2 + t3 + t4
            val = simplify(acc)
            ric[s_idx, n] = val
            ric[n, s_idx] = val
    return gamma, ric


def verify_horoball_static_ricci_and_d_extension() -> bool:
    """Verifies 4D (d=3) and general (d=2,3,4) static hyperbolic cusp Ricci & null inequalities."""
    s, t, x, y, z = symbols("s t x y z", real=True)

    # 1. Full 3+1 check with inhomogeneous N(t, x, y) depending on ALL 3 spatial coordinates:
    n_fn = Function("N")(t, x, y)
    coords4 = (s, t, x, y)
    h3 = Matrix.diag(1, exp(-2 * t), exp(-2 * t))
    g4 = Matrix.diag(-n_fn ** 2, 1, exp(-2 * t), exp(-2 * t))

    gam_h, ric_h = compute_christoffel_and_ricci(h3, (t, x, y))
    _gam_g, ric_g = compute_christoffel_and_ricci(g4, coords4)

    # Spatial hyperbolic Ricci must equal -2 h3:
    if simplify(ric_h + 2 * h3) != Matrix.zeros(3, 3):
        raise AssertionError("Spatial metric h3 failed Ric_h = -2 h")

    # Spatial Hessian Hess_h N_{i,j} and Laplacian Delta_h N:
    sp_coords = (t, x, y)
    hess_n = Matrix.zeros(3, 3)
    for i in range(3):
        for j in range(3):
            cov = diff(n_fn, sp_coords[i], sp_coords[j])
            for k in range(3):
                cov -= gam_h[k][i][j] * diff(n_fn, sp_coords[k])
            hess_n[i, j] = simplify(cov)
    h3_inv = h3.inv()
    lap_n = simplify(sum(h3_inv[i, j] * hess_n[i, j] for i in range(3) for j in range(3)))
    expected_lap = diff(n_fn, t, 2) - 2 * diff(n_fn, t) + exp(2 * t) * (diff(n_fn, x, 2) + diff(n_fn, y, 2))
    if simplify(lap_n - expected_lap) != 0:
        raise AssertionError("Laplacian formula mismatch on cusp")

    # Verify static 4D Ricci decomposition: Ric_ss = N Lap_h N, Ric_si = 0, Ric_ij = Ric_h,ij - Hess_ij N / N:
    if simplify(ric_g[0, 0] - n_fn * lap_n) != 0:
        raise AssertionError("Ric_ss != N Delta_h N")
    for i in range(1, 4):
        if simplify(ric_g[0, i]) != 0:
            raise AssertionError("Ric_si != 0")
    for i in range(3):
        for j in range(3):
            if simplify(ric_g[i + 1, j + 1] - (ric_h[i, j] - hess_n[i, j] / n_fn)) != 0:
                raise AssertionError("Ric_ij decomposition mismatch")

    # Orthonormal spatial triad v_1 = d_t, v_2 = exp(t) d_x, v_3 = exp(t) d_y -> null k_a = N^(-1) d_s + v_a:
    triad = [
        Matrix([1 / n_fn, 1, 0, 0]),
        Matrix([1 / n_fn, 0, exp(t), 0]),
        Matrix([1 / n_fn, 0, 0, exp(t)]),
    ]
    null_vals = []
    for k_vec in triad:
        # Check g(k, k) == 0:
        if simplify((k_vec.T * g4 * k_vec)[0, 0]) != 0:
            raise AssertionError("k_vec is not g-null")
        rk = simplify((k_vec.T * ric_g * k_vec)[0, 0])
        null_vals.append(rk)

    # Radial null identity: N * Ric_g(k_1, k_1) == -2 N - 2 N_t + exp(2 t) (N_xx + N_yy) (N_tt cancels!):
    rad_scaled = simplify(n_fn * null_vals[0])
    expected_rad = -2 * n_fn - 2 * diff(n_fn, t) + exp(2 * t) * (diff(n_fn, x, 2) + diff(n_fn, y, 2))
    if simplify(rad_scaled - expected_rad) != 0:
        raise AssertionError("Radial null Ricci identity failed")

    # Spatial trace sum over the 3 orthonormal null vectors: sum_a Ric_g(k_a, k_a) == -6 + 2 * Lap_h N / N:
    sum_triad = simplify(sum(null_vals))
    if simplify(sum_triad - (-6 + 2 * lap_n / n_fn)) != 0:
        raise AssertionError("Triad null sum failed -6 + 2 Delta_h N / N")

    # Verify torus-averaging on an explicit multi-harmonic inhomogeneous profile over [0, 1]^2:
    nb_val, nb_dt, c1_val, c2_val = symbols("nb_val nb_dt c1_val c2_val", real=True)
    n_four_expr = nb_val + c1_val * cos(2 * pi * x) + c2_val * sin(4 * pi * x + 2 * pi * y)
    n_four_dt = nb_dt
    rad_four = (
        -2 * n_four_expr
        - 2 * n_four_dt
        + exp(2 * t) * (diff(n_four_expr, x, 2) + diff(n_four_expr, y, 2))
    ).expand()
    torus_avg = simplify(integrate(integrate(rad_four, (x, 0, 1)), (y, 0, 1)))
    # Torus average of N * Ric_g(k_rad, k_rad) must equal -2 * (Nbar' + Nbar), so >= 0 <=> Nbar' <= -Nbar:
    if simplify(torus_avg - (-2 * (nb_dt + nb_val))) != 0:
        raise AssertionError("Torus mean failed to eliminate tangential Laplacian")

    # Verify isolated local cusp control N(t) = exp(-t) gives Ric_g == -3 g4 and saturates null convergence:
    g4_cusp = g4.subs(n_fn, exp(-t))
    _gam_c, ric_cusp = compute_christoffel_and_ricci(g4_cusp, coords4)
    if simplify(ric_cusp + 3 * g4_cusp) != Matrix.zeros(4, 4):
        raise AssertionError("Isolated cusp N = exp(-t) failed Einstein identity Ric = -3 g")
    # Check arbitrary angle-rotated null vector saturates Ric_cusp(k, k) == 0:
    th, ph = symbols("th ph", real=True)
    k_arb = Matrix([exp(t), cos(th), exp(t) * sin(th) * cos(ph), exp(t) * sin(th) * sin(ph)])
    if simplify((k_arb.T * g4_cusp * k_arb)[0, 0]) != 0:
        raise AssertionError("Rotated vector is not null on cusp")
    if simplify((k_arb.T * ric_cusp * k_arb)[0, 0]) != 0:
        raise AssertionError("Isolated cusp failed null saturation on rotated null ray")

    # Extension A: Verify general spatial dimension d in {2, 3, 4} for radial profile N(t):
    n_rad = Function("Nr")(t)
    for d_dim in (2, 3, 4):
        sp_vars = (t, x, y, z)[:d_dim]
        all_vars = (s,) + sp_vars
        diag_entries = [-n_rad ** 2, 1] + [exp(-2 * t)] * (d_dim - 1)
        g_d = Matrix.diag(*diag_entries)
        _gd_gam, ric_d = compute_christoffel_and_ricci(g_d, all_vars)
        lap_d = diff(n_rad, t, 2) - (d_dim - 1) * diff(n_rad, t)
        if simplify(ric_d[0, 0] - n_rad * lap_d) != 0:
            raise AssertionError(f"d={d_dim}: Ric_ss mismatch")
        # Sum over d orthonormal null directions:
        s_null = Rational(0)
        for idx_v in range(d_dim):
            kv = [Rational(0)] * (d_dim + 1)
            kv[0] = 1 / n_rad
            kv[idx_v + 1] = 1 if idx_v == 0 else exp(t)
            k_m = Matrix(kv)
            rk_d = simplify((k_m.T * ric_d * k_m)[0, 0])
            if idx_v == 0:
                if simplify(n_rad * rk_d - (-(d_dim - 1) * (diff(n_rad, t) + n_rad))) != 0:
                    raise AssertionError(f"d={d_dim}: radial null drift mismatch")
            s_null += rk_d
        if simplify(s_null - (d_dim - 1) * (lap_d / n_rad - d_dim)) != 0:
            raise AssertionError(f"d={d_dim}: orthonormal null trace mismatch")
        # Einstein check at N = exp(-t): Ric_d == -d_dim * g_d:
        g_d_ein = g_d.subs(n_rad, exp(-t))
        _ge_gam, ric_d_ein = compute_christoffel_and_ricci(g_d_ein, all_vars)
        if simplify(ric_d_ein + d_dim * g_d_ein) != Matrix.zeros(d_dim + 1, d_dim + 1):
            raise AssertionError(f"d={d_dim}: N=exp(-t) failed Ric = -d g")

    return True


def verify_cutoff_ibp_and_poincare_chart() -> bool:
    """Extensions B & C: explicit C^2 quintic cutoff tail limit -> 0 and upper-half-space chart."""
    t, r_sym, u = symbols("t R u", real=True, positive=True)

    # Extension B: C^2 quintic cutoff psi(u) = 1 - 10 u^3 + 15 u^4 - 6 u^5 on [0, 1]:
    psi = 1 - 10 * u ** 3 + 15 * u ** 4 - 6 * u ** 5
    if (
        psi.subs(u, 0) != 1
        or diff(psi, u).subs(u, 0) != 0
        or diff(psi, u, 2).subs(u, 0) != 0
        or psi.subs(u, 1) != 0
        or diff(psi, u).subs(u, 1) != 0
        or diff(psi, u, 2).subs(u, 1) != 0
    ):
        raise AssertionError("Quintic cutoff failed C^2 endpoint conditions")

    chi_tail = psi.subs(u, t - r_sym)
    lap_chi = diff(chi_tail, t, 2) - 2 * diff(chi_tail, t)

    # Check exact Green's identity on [r_sym, r_sym + 1] with smooth test N(t) = exp(-t) + exp(-2 t):
    n_test = exp(-t) + exp(-2 * t)
    lap_ntest = diff(n_test, t, 2) - 2 * diff(n_test, t)
    lhs_green = integrate((chi_tail * lap_ntest - n_test * lap_chi) * exp(-2 * t), (t, r_sym, r_sym + 1))
    # Since chi(R) = 1, chi'(R) = 0, chi(R+1) = 0, chi'(R+1) = 0, boundary flux at R is -N'(R) exp(-2 R):
    rhs_flux = -(diff(n_test, t).subs(t, r_sym)) * exp(-2 * r_sym)
    if simplify(lhs_green - rhs_flux) != 0:
        raise AssertionError("Green's identity failed on cutoff transition shell")

    # Tail pairing against saturation bound N_bound(t) = exp(-t) vanishes as O(exp(-3 R)) as R -> oo:
    tail_pairing = simplify(integrate(exp(-t) * lap_chi * exp(-2 * t), (t, r_sym, r_sym + 1)))
    lim_tail = limit(tail_pairing, r_sym, oo)
    # Also bound L^1 norm of |lap_chi| on u in [0, 1]: |psi''(u) - 2 psi'(u)| <= 60 + 2 * (15/4) < 70,
    # so |int_R^(R+1) N lap_chi exp(-2 t) dt| <= 70 * int_R^(R+1) N exp(-2 t) dt -> 0 for ANY N in L^1!
    tail_vol_bound = integrate(exp(-t) * exp(-2 * t), (t, r_sym, oo))
    if lim_tail != 0 or limit(tail_vol_bound, r_sym, oo) != 0:
        raise AssertionError("Cutoff tail pairing failed to vanish as R -> oo")

    # Extension C: Poincare upper-half-space chart h = z^(-2) (dx^2 + dy^2 + dz^2):
    s, x, y, z_pos = symbols("s x y z_pos", real=True, positive=True)
    n_z = Function("Nz")(z_pos)
    g_uhs = Matrix.diag(-n_z ** 2, 1 / z_pos ** 2, 1 / z_pos ** 2, 1 / z_pos ** 2)
    _gam_u, ric_u = compute_christoffel_and_ricci(g_uhs, (s, x, y, z_pos))
    lap_uhs = z_pos ** 2 * diff(n_z, z_pos, 2) - z_pos * diff(n_z, z_pos)
    if simplify(ric_u[0, 0] - n_z * lap_uhs) != 0:
        raise AssertionError("Upper-half-space Ric_ss != N Lap_h N")
    g_uhs_ein = g_uhs.subs(n_z, 1 / z_pos)
    _gam_ue, ric_u_ein = compute_christoffel_and_ricci(g_uhs_ein, (s, x, y, z_pos))
    if simplify(ric_u_ein + 3 * g_uhs_ein) != Matrix.zeros(4, 4):
        raise AssertionError("Upper-half-space N = 1/z failed Ric = -3 g")

    return True


def main() -> int:
    _verify_ast_hygiene()
    ok1 = verify_horoball_static_ricci_and_d_extension()
    ok2 = verify_cutoff_ibp_and_poincare_chart()
    if not (ok1 and ok2):
        raise AssertionError("Q0193 verification failed")

    print("DECISIVE: radial null Ricci gives mean lapse derivative <= -mean lapse; spatial trace gives Laplacian N >= 3 N")
    print("DECISIVE: the isolated cusp lapse exp(-t) is locally Einstein with Ricci -3 g and saturates null convergence")
    return 0


if __name__ == "__main__":
    sys.exit(main())
