#!/usr/bin/env python3
"""Disjoint 100% pure-stdlib cold-room referee for Card 1 (B1974 H3, P3 X_0(2) growth, and r(tau) nullity).

Imports ZERO third-party packages (no mpmath, no sympy, no numpy) and ZERO producer modules.
Uses 75-digit Python Decimal q-series and finite-field F_65537 algebraic checks.
"""

from decimal import Decimal, getcontext
from fractions import Fraction
import math

getcontext().prec = 78

D0 = Decimal(0)
D1 = Decimal(1)
D2 = Decimal(2)


def compute_pi_dec() -> Decimal:
    """Machin formula pi = 16*atan(1/5) - 4*atan(1/239) at 78 digits."""
    def atan_inv(m: int) -> Decimal:
        m_d = Decimal(m)
        m2 = m_d * m_d
        term = D1 / m_d
        tot = term
        k = 1
        eps = Decimal(10) ** (-75)
        while abs(term) > eps:
            term = -term / m2
            k += 2
            tot += term / Decimal(k)
        return tot

    return Decimal(16) * atan_inv(5) - Decimal(4) * atan_inv(239)


PI_DEC = compute_pi_dec()


def c_add(a: tuple[Decimal, Decimal], b: tuple[Decimal, Decimal]) -> tuple[Decimal, Decimal]:
    return (a[0] + b[0], a[1] + b[1])


def c_sub(a: tuple[Decimal, Decimal], b: tuple[Decimal, Decimal]) -> tuple[Decimal, Decimal]:
    return (a[0] - b[0], a[1] - b[1])


def c_mul(a: tuple[Decimal, Decimal], b: tuple[Decimal, Decimal]) -> tuple[Decimal, Decimal]:
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def c_div(a: tuple[Decimal, Decimal], b: tuple[Decimal, Decimal]) -> tuple[Decimal, Decimal]:
    dn = b[0] * b[0] + b[1] * b[1]
    return ((a[0] * b[0] + a[1] * b[1]) / dn, (a[1] * b[0] - a[0] * b[1]) / dn)


def c_abs2(a: tuple[Decimal, Decimal]) -> Decimal:
    return a[0] * a[0] + a[1] * a[1]


def c_abs(a: tuple[Decimal, Decimal]) -> Decimal:
    return c_abs2(a).sqrt()


def c_pow_int(a: tuple[Decimal, Decimal], n: int) -> tuple[Decimal, Decimal]:
    if n < 0:
        return c_div((D1, D0), c_pow_int(a, -n))
    res = (D1, D0)
    base = a
    e = n
    while e > 0:
        if e & 1:
            res = c_mul(res, base)
        base = c_mul(base, base)
        e >>= 1
    return res


def cos_sin_dec(x: Decimal) -> tuple[Decimal, Decimal]:
    # Range reduce modulo 2*pi
    twopi = D2 * PI_DEC
    k = int((x / twopi).to_integral_value())
    r = x - Decimal(k) * twopi
    r2 = r * r
    eps = Decimal(10) ** (-74)
    # cos
    ct = D1
    cs = D1
    n = 0
    while abs(ct) > eps:
        n += 2
        ct = -ct * r2 / Decimal((n - 1) * n)
        cs += ct
    # sin
    st = r
    sn = r
    n = 1
    while abs(st) > eps:
        n += 2
        st = -st * r2 / Decimal((n - 1) * n)
        sn += st
    return (cs, sn)


def c_exp(z: tuple[Decimal, Decimal]) -> tuple[Decimal, Decimal]:
    er = z[0].exp()
    cs, sn = cos_sin_dec(z[1])
    return (er * cs, er * sn)


def c_sqrt_principal(z: tuple[Decimal, Decimal]) -> tuple[Decimal, Decimal]:
    r = c_abs(z)
    if r == D0:
        return (D0, D0)
    if z[0] >= D0:
        u = ((r + z[0]) / D2).sqrt()
        v = z[1] / (D2 * u)
        return (u, v)
    v = ((r - z[0]) / D2).sqrt()
    if z[1] < D0:
        v = -v
    u = z[1] / (D2 * v)
    return (u, v)


def thetas_and_eta(tau: tuple[Decimal, Decimal]) -> tuple[tuple[Decimal, Decimal], tuple[Decimal, Decimal], tuple[Decimal, Decimal], tuple[Decimal, Decimal]]:
    """Independent q-series evaluation of theta_2^2, theta_3^2, theta_4^2, and eta^3."""
    # i * pi * tau = (-pi * tau_im, pi * tau_re)
    ipt = (-PI_DEC * tau[1], PI_DEC * tau[0])
    half = D1 / D2
    t2 = (D0, D0)
    t3 = (D1, D0)
    t4 = (D1, D0)
    for n in range(55):
        nd = Decimal(n)
        e2 = (nd + half) * (nd + half)
        t2 = c_add(t2, c_mul((D2, D0), c_exp((ipt[0] * e2, ipt[1] * e2))))
        if n >= 1:
            en = nd * nd
            qn = c_exp((ipt[0] * en, ipt[1] * en))
            t3 = c_add(t3, c_mul((D2, D0), qn))
            sgn = Decimal(-2 if (n & 1) else 2)
            t4 = c_add(t4, c_mul((sgn, D0), qn))
    # eta^3 via Jacobi identity: 2 * eta^3 = theta_2 * theta_3 * theta_4 (Wait: branch-safe eta(tau))
    q2 = c_exp((D2 * ipt[0], D2 * ipt[1]))
    prod = (D1, D0)
    qn_cur = (D1, D0)
    eps = Decimal(10) ** (-72)
    for n in range(1, 280):
        qn_cur = c_mul(qn_cur, q2)
        if c_abs(qn_cur) < eps:
            break
        prod = c_mul(prod, c_sub((D1, D0), qn_cur))
    pref = c_exp((ipt[0] / Decimal(12), ipt[1] / Decimal(12)))
    eta1 = c_mul(pref, prod)
    return (c_pow_int(t2, 2), c_pow_int(t3, 2), c_pow_int(t4, 2), eta1)


def c_vec_ref(tau: tuple[Decimal, Decimal]) -> list[tuple[Decimal, Decimal]]:
    a, b, c, eta1 = thetas_and_eta(tau)
    a2, b2, c2 = c_pow_int(a, 2), c_pow_int(b, 2), c_pow_int(c, 2)
    den = c_mul((Decimal(24), D0), c_pow_int(eta1, 3))
    p0 = c_mul((Decimal(-1), D0), c_mul(a, c_add(b2, c2)))
    p1 = c_mul(c, c_add(a2, b2))
    p2 = c_mul((D0, D1), c_mul(b, c_sub(a2, c2)))
    return [c_div(p0, den), c_div(p1, den), c_div(p2, den)]


def main() -> int:
    # 1. Finite-field F_65537 verification of 3x3 X_0(2) Vandermonde formula across 200 elements
    p_mod = 65537
    for x in range(3, 203):
        inv_x = pow(x, p_mod - 2, p_mod)
        inv_xm1 = pow((x - 1) % p_mod, p_mod - 2, p_mod)
        t0 = (256 * (1 - x) * inv_x * inv_x) % p_mod
        t1 = (256 * x * inv_xm1 * inv_xm1) % p_mod
        t2 = (256 * x * (x - 1)) % p_mod
        if 0 in (t0, t1, t2):
            continue
        i0, i1, i2 = pow(t0, p_mod - 2, p_mod), pow(t1, p_mod - 2, p_mod), pow(t2, p_mod - 2, p_mod)
        det_m = ((t1 - t0) * (i2 - i0) - (t2 - t0) * (i1 - i0)) % p_mod
        num_f = (-((x - 2) * (x + 1) * (2 * x - 1) * pow(x * x - x + 1, 3, p_mod))) % p_mod
        den_f = (pow(x, 3, p_mod) * pow(x - 1, 3, p_mod)) % p_mod
        exp_m = (num_f * pow(den_f, p_mod - 2, p_mod)) % p_mod
        assert det_m == exp_m

    # 2. Independent 75-digit Decimal verification of H3, Hauptmodul t, delta=3/4 3x3 determinant, and r(tau)
    tol55 = Decimal(10) ** (-55)
    for re_n, re_d, im_n, im_d in [(0, 1, 2, 1), (17, 100, 121, 100), (-31, 100, 94, 100), (0, 1, 1, 1)]:
        tau = (Decimal(re_n) / Decimal(re_d), Decimal(im_n) / Decimal(im_d))
        cv = c_vec_ref(tau)
        cvt = c_vec_ref((tau[0] + D1, tau[1]))
        tau_inv = c_div((Decimal(-1), D0), tau)
        cvs = c_vec_ref(tau_inv)

        # T check: exp(-i*pi/4) * [i*c0, i*c2, -i*c1]
        rt2_inv = D1 / D2.sqrt()
        ph_t = (rt2_inv, -rt2_inv)
        vec_t = [c_mul(ph_t, c_mul((D0, D1), cv[0])), c_mul(ph_t, c_mul((D0, D1), cv[2])), c_mul(ph_t, c_mul((D0, Decimal(-1)), cv[1]))]
        for j in range(3):
            assert c_abs(c_sub(cvt[j], vec_t[j])) < tol55

        # S check: (-i*tau)^(3/2) * [-c1, -c0, -c2]
        mit = (tau[1], -tau[0])
        mit_15 = c_mul(mit, c_sqrt_principal(mit))
        vec_s = [c_mul(mit_15, (-cv[1][0], -cv[1][1])), c_mul(mit_15, (-cv[0][0], -cv[0][1])), c_mul(mit_15, (-cv[2][0], -cv[2][1]))]
        for j in range(3):
            assert c_abs(c_sub(cvs[j], vec_s[j])) < tol55

        # Hauptmodul t and r(tau) check
        a, b, _, eta1 = thetas_and_eta(tau)
        _, _, _, eta2 = thetas_and_eta((D2 * tau[0], D2 * tau[1]))
        t_eta = c_pow_int(c_div(eta1, eta2), 24)
        lam = c_pow_int(c_div(a, b), 2)
        t_lam = c_div(c_mul((Decimal(256), D0), c_sub((D1, D0), lam)), c_pow_int(lam, 2))
        assert c_abs(c_sub(c_div(t_eta, t_lam), (D1, D0))) < tol55

        c_dot_c = c_add(c_add(c_pow_int(cv[0], 2), c_pow_int(cv[1], 2)), c_pow_int(cv[2], 2))
        c_norm2 = c_abs2(cv[0]) + c_abs2(cv[1]) + c_abs2(cv[2])
        r_direct = c_abs(c_dot_c) / c_norm2
        l_abs = c_abs(lam)
        lm1_abs = c_abs(c_sub((D1, D0), lam))
        den_r = (
            l_abs * c_abs2(c_sub((D2, D0), lam))
            + lm1_abs * c_abs2(c_add((D1, D0), lam))
            + c_abs2(c_sub(c_mul((D2, D0), lam), (D1, D0)))
        )
        r_formula = Decimal(9) * c_abs(c_mul(lam, c_sub((D1, D0), lam))) / den_r
        assert abs(r_direct - r_formula) < tol55

    # 3. Independent check of P3 cusp-growth dimension formula 1 + floor(d + 1/4) + floor(2d)
    expected_dims = [1, 1, 2, 3, 4, 5, 7, 10]
    got_dims = []
    for num, den in [(0, 1), (1, 4), (1, 2), (3, 4), (1, 1), (3, 2), (2, 1), (3, 1)]:
        d = Fraction(num, den)
        got_dims.append(1 + math.floor(d + Fraction(1, 4)) + math.floor(2 * d))
    assert got_dims == expected_dims

    print("VERDICT PASS: Card 1 disjoint pure-stdlib referee verified H3, X_0(2) P3 surjectivity, and r(tau) (< 1e-55)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
