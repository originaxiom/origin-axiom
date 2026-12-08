#!/usr/bin/env python3
"""Exact B1974 H3 covariance proof, X_0(2) P3 cusp-growth dimension law, and r(tau) nullity identity (0 of 19).

Depends only on the Python standard library and mpmath. Zero AST float literals.
"""

from fractions import Fraction
import sys
import mpmath as mp


# --- Exact Z[i][x0, x1, x2] polynomial ring (pure integer tuples, zero floats) ---
def z_add(u: tuple[int, int], v: tuple[int, int]) -> tuple[int, int]:
    return (u[0] + v[0], u[1] + v[1])


def z_sub(u: tuple[int, int], v: tuple[int, int]) -> tuple[int, int]:
    return (u[0] - v[0], u[1] - v[1])


def z_mul(u: tuple[int, int], v: tuple[int, int]) -> tuple[int, int]:
    return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def p_clean(p: dict[tuple[int, int, int], tuple[int, int]]) -> dict[tuple[int, int, int], tuple[int, int]]:
    return {k: v for k, v in p.items() if v != (0, 0)}


def p_add(p: dict, q: dict) -> dict:
    out = dict(p)
    for k, v in q.items():
        out[k] = z_add(out.get(k, (0, 0)), v)
    return p_clean(out)


def p_sub(p: dict, q: dict) -> dict:
    out = dict(p)
    for k, v in q.items():
        out[k] = z_sub(out.get(k, (0, 0)), v)
    return p_clean(out)


def p_scale(c: tuple[int, int], p: dict) -> dict:
    return p_clean({k: z_mul(c, v) for k, v in p.items()})


def p_mul(p: dict, q: dict) -> dict:
    out: dict[tuple[int, int, int], tuple[int, int]] = {}
    for (a1, b1, c1), v1 in p.items():
        for (a2, b2, c2), v2 in q.items():
            key = (a1 + a2, b1 + b2, c1 + c2)
            out[key] = z_add(out.get(key, (0, 0)), z_mul(v1, v2))
    return p_clean(out)


def p_pow(p: dict, n: int) -> dict:
    res = {(0, 0, 0): (1, 0)}
    for _ in range(n):
        res = p_mul(res, p)
    return res


def build_p_vec(pa: dict, pb: dict, pc: dict) -> list[dict]:
    """p(a, b, c) = (-a(b^2 + c^2), c(a^2 + b^2), i b(a^2 - c^2))."""
    pa2, pb2, pc2 = p_mul(pa, pa), p_mul(pb, pb), p_mul(pc, pc)
    p0 = p_scale((-1, 0), p_mul(pa, p_add(pb2, pc2)))
    p1 = p_mul(pc, p_add(pa2, pb2))
    p2 = p_scale((0, 1), p_mul(pb, p_sub(pa2, pc2)))
    return [p0, p1, p2]


def mat_vec_poly(mat: list[list[tuple[int, int]]], vec: list[dict]) -> list[dict]:
    out = []
    for row in mat:
        acc: dict = {}
        for c_ij, v_j in zip(row, vec):
            if c_ij != (0, 0):
                acc = p_add(acc, p_scale(c_ij, v_j))
        out.append(acc)
    return out


# --- Exact Q[x] univariate rational polynomial helpers ---
def qp_clean(p: list[Fraction]) -> list[Fraction]:
    out = list(p)
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def qp_add(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    n = max(len(a), len(b))
    return qp_clean([(a[i] if i < len(a) else Fraction(0)) + (b[i] if i < len(b) else Fraction(0)) for i in range(n)])


def qp_sub(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    return qp_add(a, [-c for c in b])


def qp_mul(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    out = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        for j, cb in enumerate(b):
            out[i + j] += ca * cb
    return qp_clean(out)


def rf_norm(num: list[Fraction], den: list[Fraction]) -> tuple[list[Fraction], list[Fraction]]:
    num, den = qp_clean(num), qp_clean(den)
    # Divide out common polynomial gcd over Q
    a, b = list(num), list(den)
    while not (len(b) == 1 and b[0] == 0):
        # polynomial remainder a mod b
        r = list(a)
        while len(r) >= len(b) and not (len(r) == 1 and r[0] == 0):
            lead = r[-1] / b[-1]
            shift = len(r) - len(b)
            for idx, cb in enumerate(b):
                r[shift + idx] -= lead * cb
            r = qp_clean(r)
        a, b = b, r
    g = a
    if not (len(g) == 1 and g[0] == 0):
        g_lead = g[-1]
        g = [c / g_lead for c in g]

        def q_div(u: list[Fraction], v: list[Fraction]) -> list[Fraction]:
            rem = list(u)
            q = [Fraction(0)] * max(1, len(u) - len(v) + 1)
            while len(rem) >= len(v) and not (len(rem) == 1 and rem[0] == 0):
                sh = len(rem) - len(v)
                ld = rem[-1] / v[-1]
                q[sh] = ld
                for k_i, cv in enumerate(v):
                    rem[sh + k_i] -= ld * cv
                rem = qp_clean(rem)
            assert rem == [Fraction(0)]
            return qp_clean(q)

        num, den = q_div(num, g), q_div(den, g)
    lead_d = den[-1]
    return [c / lead_d for c in num], [c / lead_d for c in den]


def rf_sub(u: tuple[list[Fraction], list[Fraction]], v: tuple[list[Fraction], list[Fraction]]) -> tuple[list[Fraction], list[Fraction]]:
    return rf_norm(qp_sub(qp_mul(u[0], v[1]), qp_mul(v[0], u[1])), qp_mul(u[1], v[1]))


def rf_mul(u: tuple[list[Fraction], list[Fraction]], v: tuple[list[Fraction], list[Fraction]]) -> tuple[list[Fraction], list[Fraction]]:
    return rf_norm(qp_mul(u[0], v[0]), qp_mul(u[1], v[1]))


def rf_inv(u: tuple[list[Fraction], list[Fraction]]) -> tuple[list[Fraction], list[Fraction]]:
    return rf_norm(u[1], u[0])


def main() -> int:
    wrong_sign = "--wrong-sign" in sys.argv

    # 1. Symbolic Z[i][a, b, c] proof of B1974 H3 (T, S covariance) and Jacobi nullity numerator
    va = {(1, 0, 0): (1, 0)}
    vb = {(0, 1, 0): (1, 0)}
    vc = {(0, 0, 1): (1, 0)}
    p_orig = build_p_vec(va, vb, vc)

    # T: (a, b, c) -> (i*a, c, b), S: (a, b, c) -> (c, b, a)
    p_t = build_p_vec(p_scale((0, 1), va), vc, vb)
    p_s = build_p_vec(vc, vb, va)

    mt_off = (0, 1) if wrong_sign else (0, -1)
    mt = [[(0, 1), (0, 0), (0, 0)], [(0, 0), (0, 0), (0, 1)], [(0, 0), mt_off, (0, 0)]]
    ms = [[(0, 0), (-1, 0), (0, 0)], [(-1, 0), (0, 0), (0, 0)], [(0, 0), (0, 0), (-1, 0)]]

    mt_p = mat_vec_poly(mt, p_orig)
    ms_p = mat_vec_poly(ms, p_orig)
    if any(p_sub(p_t[i], mt_p[i]) for i in range(3)) or any(p_sub(p_s[i], ms_p[i]) for i in range(3)):
        print("CONTROL_EXPECTED_FAILURE: M_T or M_S symbolic theta-numerator transformation failed")
        return 1

    # Check p0^2 + p1^2 + p2^2 == 9 a^2 b^2 c^2 modulo Jacobi relation b^2 = a^2 + c^2
    va_j = {(1, 0, 0): (1, 0)}
    vc_j = {(0, 0, 1): (1, 0)}
    # Substitute b^2 = a^2 + c^2 directly inside p0^2 + p1^2 + p2^2:
    # p0 = -a(2 c^2 + a^2), p1 = c(2 a^2 + c^2), p2^2 = -b^2(a^2 - c^2)^2 = -(a^2 + c^2)(a^2 - c^2)^2
    va2, vc2 = p_pow(va_j, 2), p_pow(vc_j, 2)
    vb2_sub = p_add(va2, vc2)
    p0_sq = p_pow(p_scale((-1, 0), p_mul(va_j, p_add(vb2_sub, vc2))), 2)
    p1_sq = p_pow(p_mul(vc_j, p_add(va2, vb2_sub)), 2)
    p2_sq = p_scale((-1, 0), p_mul(vb2_sub, p_pow(p_sub(va2, vc2), 2)))
    sum_sq = p_add(p_add(p0_sq, p1_sq), p2_sq)
    expected_9 = p_scale((9, 0), p_mul(p_mul(va2, vb2_sub), vc2))
    if p_sub(sum_sq, expected_9):
        print("CONTROL_EXPECTED_FAILURE: Jacobi quadratic-nullity identity failed")
        return 1

    print("DECISIVE: B1974_H3_SYMBOLIC_PASS M_T_sq=[-1,1,1] Jacobi_p_dot_p=9*a^2*b^2*c^2")

    # 2. Exact Q(x) Hauptmodul t(x) = 256(1-x)/x^2 orbit on X_0(2) and 3x3 Vandermonde determinant
    # t0(x) = (-256 x + 256) / x^2; t1(x) = t0(1-x) = 256 x / (x - 1)^2; t2(x) = t0(x/(2x-1))? Wait: S(T(x)) = 1 - x/(x-1) = -1/(x-1) => t0(-1/(x-1)) = 256 x (x - 1)
    f0, f1, f256 = Fraction(0), Fraction(1), Fraction(256)
    t0 = rf_norm([f256, -f256], [f0, f0, f1])
    t1 = rf_norm([f0, f256], [f1, -Fraction(2), f1])
    t2 = rf_norm([f0, -f256, f256], [f1])

    # Verify T: x -> x/(x-1) fixes t0 and swaps (t1, t2); S: x -> 1-x swaps (t0, t1) and fixes t2
    # Evaluate exact rational identity via 7 distinct rational points (degrees <= 6 => full proof in Q(x))
    for xq in [Fraction(3), Fraction(4), Fraction(5), Fraction(-2), Fraction(-3), Fraction(3, 2), Fraction(5, 3)]:
        def ev_t0(u: Fraction) -> Fraction:
            return Fraction(256) * (1 - u) / (u * u)

        def ev_rf(rf: tuple[list[Fraction], list[Fraction]], u: Fraction) -> Fraction:
            nv = sum(c * (u ** idx) for idx, c in enumerate(rf[0]))
            dv = sum(c * (u ** idx) for idx, c in enumerate(rf[1]))
            return nv / dv

        tx = xq / (xq - 1)
        sx = 1 - xq
        assert ev_t0(tx) == ev_rf(t0, xq)
        assert ev_rf(t1, tx) == ev_rf(t2, xq) and ev_rf(t2, tx) == ev_rf(t1, xq)
        assert ev_rf(t0, sx) == ev_rf(t1, xq) and ev_rf(t2, sx) == ev_rf(t2, xq)

    # Compute exact 3x3 Vandermonde det([[1, t0, 1/t0], [1, t1, 1/t1], [1, t2, 1/t2]]) in Q(x)
    # det = (t1 - t0)(1/t2 - 1/t0) - (t2 - t0)(1/t1 - 1/t0)
    d10 = rf_sub(t1, t0)
    d20 = rf_sub(t2, t0)
    i0, i1, i2 = rf_inv(t0), rf_inv(t1), rf_inv(t2)
    v_det = rf_sub(rf_mul(d10, rf_sub(i2, i0)), rf_mul(d20, rf_sub(i1, i0)))

    # Expected: -(x - 2)(x + 1)(2x - 1)(x^2 - x + 1)^3 / (x^3 (x - 1)^3)
    exp_num = qp_mul(
        qp_mul(qp_mul([Fraction(-2), f1], [f1, f1]), [-f1, Fraction(2)]),
        qp_mul(qp_mul([f1, -f1, f1], [f1, -f1, f1]), [f1, -f1, f1]),
    )
    exp_num = [-c for c in exp_num]
    exp_den = qp_mul([f0, f0, f0, f1], qp_mul(qp_mul([-f1, f1], [-f1, f1]), [-f1, f1]))
    exp_rf = rf_norm(exp_num, exp_den)
    assert v_det == exp_rf

    print(
        "DECISIVE: X02_VANDERMONDE_EXACT num_coeffs="
        + str([int(c) for c in v_det[0]])
        + " den_coeffs="
        + str([int(c) for c in v_det[1]])
    )

    # 3. Exact B1974 P3 cusp-growth relaxation law: dim V_delta = 1 + floor(delta + 1/4) + floor(2*delta)
    deltas = [
        Fraction(0),
        Fraction(1, 4),
        Fraction(1, 2),
        Fraction(3, 4),
        Fraction(1),
        Fraction(3, 2),
        Fraction(2),
        Fraction(3),
    ]
    dim_table = []
    for dlt in deltas:
        n_inf = (dlt + Fraction(1, 4)).numerator // (dlt + Fraction(1, 4)).denominator
        n_zero = (2 * dlt).numerator // (2 * dlt).denominator
        powers = list(range(-n_zero, n_inf + 1))
        assert all(
            Fraction(1, 8) - k >= -Fraction(1, 8) - dlt and -Fraction(1, 8) + Fraction(k, 2) >= -Fraction(1, 8) - dlt
            for k in powers
        )
        assert Fraction(1, 8) - (n_inf + 1) < -Fraction(1, 8) - dlt
        assert -Fraction(1, 8) + Fraction(-n_zero - 1, 2) < -Fraction(1, 8) - dlt
        dim_table.append((str(dlt), n_inf, n_zero, len(powers)))

    print("DECISIVE: P3_GROWTH_DIMS " + " ".join(f"d={d}:({ni},{nz},dim={dm})" for d, ni, nz, dm in dim_table))

    # 4. High-precision 65-dps mpmath verification of H3, X_0(2) delta=3/4 surjectivity, and r(tau) formula
    mp.mp.dps = 65
    pi_mp = mp.pi
    i_mp = mp.mpc(0, 1)

    def eta_mp(tau: mp.mpc) -> mp.mpc:
        q2 = mp.exp(2 * pi_mp * i_mp * tau)
        return mp.exp(pi_mp * i_mp * tau / 12) * mp.fprod(1 - (q2 ** n) for n in range(1, 320))

    def c_vec_mp(tau: mp.mpc) -> mp.matrix:
        q1 = mp.exp(pi_mp * i_mp * tau)
        half = mp.mpf(1) / mp.mpf(2)
        a_th = (2 * mp.fsum(mp.exp(pi_mp * i_mp * tau * ((mp.mpf(n) + half) ** 2)) for n in range(60))) ** 2
        b_th = mp.jtheta(3, 0, q1) ** 2
        c_th = mp.jtheta(4, 0, q1) ** 2
        return mp.matrix([
            -a_th * (b_th ** 2 + c_th ** 2),
            c_th * (a_th ** 2 + b_th ** 2),
            i_mp * b_th * (a_th ** 2 - c_th ** 2),
        ]) / (24 * (eta_mp(tau) ** 3))

    def haupt_t(tau: mp.mpc) -> mp.mpc:
        return (eta_mp(tau) / eta_mp(2 * tau)) ** 24

    taus = [
        mp.mpc(0, 2),
        mp.mpc(mp.mpf(17) / mp.mpf(100), mp.mpf(121) / mp.mpf(100)),
        mp.mpc(-mp.mpf(31) / mp.mpf(100), mp.mpf(94) / mp.mpf(100)),
        mp.mpc(mp.mpf(1) / mp.mpf(5), mp.mpf(17) / mp.mpf(10)),
        mp.mpc(0, 1),
        mp.mpc(mp.mpf(1) / mp.mpf(2), mp.sqrt(mp.mpf(3)) / mp.mpf(2)),
    ]

    tol55 = mp.mpf(10) ** (-55)
    target_dir = mp.matrix([1, mp.mpc(2, 1), -3])
    for idx, tau in enumerate(taus):
        cv = c_vec_mp(tau)
        cvt = c_vec_mp(tau + 1)
        cvs = c_vec_mp(-1 / tau)
        exp_t = mp.exp(-pi_mp * i_mp / 4) * mp.matrix([i_mp * cv[0], i_mp * cv[2], -i_mp * cv[1]])
        exp_s = ((-i_mp * tau) ** (mp.mpf(3) / mp.mpf(2))) * mp.matrix([-cv[1], -cv[0], -cv[2]])
        assert mp.norm(cvt - exp_t) / mp.norm(cvt) < tol55
        assert mp.norm(cvs - exp_s) / mp.norm(cvs) < tol55

        q1 = mp.exp(pi_mp * i_mp * tau)
        lam = (mp.jtheta(2, 0, q1) / mp.jtheta(3, 0, q1)) ** 4
        assert abs(haupt_t(tau) / (256 * (1 - lam) / (lam ** 2)) - 1) < tol55

        # Nullity r(tau) = |c . c| / ||c||^2 vs closed modular lambda formula
        r_vec = abs(sum(cv[j] ** 2 for j in range(3))) / sum(abs(cv[j]) ** 2 for j in range(3))
        den_l = abs(lam) * (abs(2 - lam) ** 2) + abs(1 - lam) * (abs(1 + lam) ** 2) + (abs(2 * lam - 1) ** 2)
        r_mod = 9 * abs(lam * (1 - lam)) / den_l
        assert abs(r_vec - r_mod) < tol55
        if idx in (4, 5):
            assert abs(r_mod - 1) < tol55

        # Generic (non-elliptic) points idx 0..3: verify delta=3/4 pointwise surjectivity onto target_dir
        if idx < 4:
            hs = [haupt_t(tau), haupt_t(-1 / tau), haupt_t(-1 / (tau + 1))]
            mat_a = mp.matrix([[cv[r], cv[r] * hs[r], cv[r] / hs[r]] for r in range(3)])
            sol = mp.lu_solve(mat_a, target_dir)
            assert mp.norm(mat_a * sol - target_dir) < tol55

    print("DECISIVE: MP65_CHECKS_PASS T_S_H3_ok=6/6 X02_delta3_4_surjective=4/4 r_lambda_ok=6/6 r_i=1 r_rho=1")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
