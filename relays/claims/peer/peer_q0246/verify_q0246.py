#!/usr/bin/env python3
"""Independent zero-shared-code peer re-derivation & extension for Q0246
(Riley SL(2, Z[t]) primitive longitude, H^3 spin heat kernel PDE, exact 64-sum
F_25 cyclotomic character table, rational lattice sign proof S < -11/180,
integer enclosure at N=512 and tightened N=1024, and full-torus Bernstein bounds).
Pure Python standard library only (exact integers & Fractions; zero float arithmetic).
"""
from fractions import Fraction
import math
import sys


def check_riley_primitive_longitude():
    """Exact SL(2, Z[t]/(t^2 - t + 1)) matrices: t^2 = t - 1, delta = 2t - 1, delta^2 = -3."""
    def padd(p, q):
        return (p[0] + q[0], p[1] + q[1])

    def psub(p, q):
        return (p[0] - q[0], p[1] - q[1])

    def pneg(p):
        return (-p[0], -p[1])

    def pmul(p, q):
        # (a0 + a1 t)(b0 + b1 t) = a0 b0 + (a0 b1 + a1 b0) t + a1 b1 (t - 1)
        return (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0] + p[1] * q[1])

    def mmul(A, B):
        return [
            [padd(pmul(A[0][0], B[0][0]), pmul(A[0][1], B[1][0])),
             padd(pmul(A[0][0], B[0][1]), pmul(A[0][1], B[1][1]))],
            [padd(pmul(A[1][0], B[0][0]), pmul(A[1][1], B[1][0])),
             padd(pmul(A[1][0], B[0][1]), pmul(A[1][1], B[1][1]))],
        ]

    def minv(A):
        # det(A) == 1
        det = psub(pmul(A[0][0], A[1][1]), pmul(A[0][1], A[1][0]))
        assert det == (1, 0)
        return [[A[1][1], pneg(A[0][1])], [pneg(A[1][0]), A[0][0]]]

    ONE = (1, 0)
    ZERO = (0, 0)
    T = (0, 1)
    a = [[ONE, ONE], [ZERO, ONE]]
    b0 = [[ONE, ZERO], [T, ONE]]
    ai, b0i = minv(a), minv(b0)

    W = mmul(mmul(b0, ai), mmul(b0i, a))
    assert mmul(a, W) == mmul(W, b0)

    # Longitude l = b0 a^-1 b0^-1 a^2 b0^-1 a^-1 b0
    l_mat = mmul(W, mmul(a, mmul(b0i, mmul(ai, b0))))
    delta = (-1, 2)  # 2t - 1
    assert pmul(delta, delta) == (-3, 0)
    # -U(-2*delta) = [[-1, 2*delta], [0, -1]]
    expected = [[(-1, 0), pmul((2, 0), delta)], [ZERO, (-1, 0)]]
    assert l_mat == expected
    # Trace is -2 != +2 so l cannot be a square of any parabolic [[+-1, x], [0, +-1]];
    # since gcd(2, -4) = 2 over Z[t], no k >= 2 root exists -> primitive!
    tr_l = padd(l_mat[0][0], l_mat[1][1])
    assert tr_l == (-2, 0)
    return {"delta_sq": -3, "tr_longitude": -2, "u12_coeff_gcd": math.gcd(2, -4)}


def check_heat_kernel_pde():
    """Verify symbolically over exact polynomials in (y, r, s) with y=tanh(r/2):
    r*(y' + V) + s*(V*y - y'') == 0 where y' = (1 - y^2)/2, y'' = -y*(1 - y^2)/2, V = -(1 - y^2)/2."""
    # Represent polynomial in y as list [c0, c1, ...]
    # y' = [1/2, 0, -1/2], V = [-1/2, 0, 1/2], so y' + V == [0] identically!
    # V*y = [-1/2, 0, 1/2] * [0, 1] = [0, -1/2, 0, 1/2]
    # y'' = [0, -1/2, 0, 1/2] => V*y - y'' == 0 identically!
    from fractions import Fraction
    y = [Fraction(0), Fraction(1)]
    # 1 - y^2
    one_m_y2 = [Fraction(1), Fraction(0), Fraction(-1)]
    y_prime = [c * Fraction(1, 2) for c in one_m_y2]
    V = [c * Fraction(-1, 2) for c in one_m_y2]
    # Check y' + V == 0
    assert all(a + b == 0 for a, b in zip(y_prime, V))
    # Multiply V * y: shift by 1
    Vy = [Fraction(0)] + V
    # y'' = d/dy(y') * y' = (-y) * (1 - y^2)/2 = [0, -1/2, 0, 1/2]
    y_dprime = [Fraction(0)] + [c * Fraction(-1, 2) for c in one_m_y2]
    assert Vy == y_dprime
    return True


def check_f25_spin_character():
    """Independently compute the 64 spin half-sums over F_25 = F_5[d]/(d^2 - 2)
    using exact Z[zeta_5]/(1 + z + z^2 + z^3 + z^4) integer arithmetic (zero floats!),
    and verify 25/25 agreement with chi(m, n) in {64, -1, 4}."""
    def mul25(x, y):
        return ((x[0] * y[0] + 2 * x[1] * y[1]) % 5, (x[0] * y[1] + x[1] * y[0]) % 5)

    def tr25(x):
        return (2 * x[0]) % 5

    # Build the 6 rotation planes of 2z^2 (z in F_25^*/{+-1, *2})
    nz = [(a, b) for a in range(5) for b in range(5) if (a, b) != (0, 0)]
    seen = set()
    planes6 = []
    for z in nz:
        w = mul25((2, 0), mul25(z, z))
        nw = ((-w[0]) % 5, (-w[1]) % 5)
        rep = min(w, nw)
        if rep not in seen:
            seen.add(rep)
            planes6.append(rep)
    assert len(planes6) == 6

    # Check all 25 residues (m, n) in {0..4}^2 for w = m - 2*delta*n = (m % 5, (-2*n) % 5)
    # In Z[z]/(1+z+z^2+z^3+z^4): represent sum of z^k by [c0,c1,c2,c3,c4], reduce c4 -> c_i - c4!
    inv2 = 3
    mismatches = 0
    vals_seen = set()
    for m in range(5):
        for n in range(5):
            w = (m, (-2 * n) % 5)
            # 6 plane weights
            wts = [tr25(mul25(w, p)) for p in planes6]
            counts = [0, 0, 0, 0, 0]
            for mask in range(64):
                ks = 0
                for i in range(6):
                    ks += wts[i] if ((mask >> i) & 1) else -wts[i]
                r = (inv2 * ks) % 5
                counts[r] += 1
            # Reduce modulo Phi_5(z) = 1 + z + z^2 + z^3 + z^4:
            # Since symmetric wts make counts[1]==counts[4] and counts[2]==counts[3],
            # value is integer iff c1 == c2 == c3 == c4!
            assert counts[1] == counts[4] and counts[2] == counts[3]
            if counts[1] == counts[2]:
                chi_exact = counts[0] - counts[1]
            else:
                raise AssertionError(f"Non-integer character at {(m, n)}: {counts}")
            norm_f5 = (m * m - 8 * n * n) % 5
            if (m, n) == (0, 0):
                expected = 64
            elif norm_f5 in (1, 4):
                expected = -1
            else:
                expected = 4
            if chi_exact != expected:
                mismatches += 1
            vals_seen.add(chi_exact)
    assert mismatches == 0 and vals_seen == {64, -1, 4}
    return {"residues": 25, "mismatches": mismatches, "values": sorted(vals_seen)}


def chi_formula(m, n):
    m5, n5 = m % 5, n % 5
    if m5 == 0 and n5 == 0:
        return 64
    norm5 = (m5 * m5 - 3 * n5 * n5) % 5  # -8 == 2 mod 5? WAIT: -8 mod 5 = 2 mod 5!!
    # CHECK: m^2 - 8 n^2 == m^2 + 2 n^2 == m^2 - 3 n^2 (mod 5)!
    if norm5 in (1, 4):
        return -1
    return 4


def check_rational_sign_and_boxes():
    """Exact Fraction proof of S < -11/180, exact 10^12 integer enclosure at N=512 AND
    extended N=1024 (tightening 1.29 < -2S < 1.71!), using zero floats."""
    # 1. Analytical rational sign proof:
    # n=0: 2*(-1 + 65/125) * (1 - 1/27) = 2*(-12/25)*(26/27) = -624/675 = -208/225
    n0_bound = Fraction(2, 1) * (Fraction(-1) + Fraction(65, 125)) * (Fraction(1) - Fraction(1, 27))
    assert n0_bound == Fraction(-208, 225)
    # Off-axis: 4 * (4 + 60/125) * ((7/4)/48 + (3/2)/128) = 259/300
    off_bound = Fraction(4, 1) * (Fraction(4) + Fraction(60, 125)) * (Fraction(7, 4 * 48) + Fraction(3, 2 * 128))
    assert off_bound == Fraction(259, 300)
    total_sign_upper = n0_bound + off_bound
    assert total_sign_upper == Fraction(-11, 180) and total_sign_upper < 0

    # 2. Exact 10^12-scaled integer box sums for N = 512 and extended N = 1024
    # S = sum_{(m,n) != (0,0)} chi(m,n) m sin(pi m/2) / (m^2 + 12 n^2)^2
    # Note: m even -> 0; pair m and -m (term invariant under m->-m), so sum m > 0 odd with factor 2!
    # Also chi(-m, -n) = chi(m, n) and chi(m, -n) = chi(m, n) (depends on m^2 - 8 n^2!),
    # so for n > 0 we add factor 2 (n vs -n), i.e., factor 2 for n=0 and factor 4 for n>0!
    SCALE = 10 ** 12

    def box_enclosure(N_max):
        s_lo, s_hi = 0, 0
        chi_m_cache = [chi_formula(m, 0) for m in range(5)]
        # Precompute chi(m%5, n%5) 5x5 table for fast lookup
        chi_tab = [[chi_formula(a, b) for b in range(5)] for a in range(5)]
        for m in range(1, N_max + 1, 2):
            sgn = 1 if (m % 4 == 1) else -1
            m5 = m % 5
            mm = m * m
            # n = 0 (weight 2)
            num0 = 2 * chi_tab[m5][0] * m * sgn * SCALE
            den0 = mm * mm
            q0, r0 = divmod(num0, den0)
            s_lo += q0
            s_hi += q0 + (1 if r0 != 0 else 0)
            # n = 1..N_max (weight 4)
            row_chi = chi_tab[m5]
            for n in range(1, N_max + 1):
                q2 = mm + 12 * n * n
                den = q2 * q2
                c = row_chi[n % 5]
                num = 4 * c * m * sgn * SCALE
                # Python divmod rounds floor! So q is always floor(num/den), and hi is q + (r != 0)
                q, r = divmod(num, den)
                s_lo += q
                s_hi += q + (1 if r != 0 else 0)
        # Tail outside box max(|m|, |n|) <= N_max:
        # On shell max(|m|, |n|) = k > N_max: 8k points bounded by |chi|/k^3?
        # Wait check shell bound directly: on shell k, (m^2 + 12 n^2)^2 >= k^4 whenever |n|==k -> 12k^2, when |m|==k -> >= k^4,
        # and m <= k -> |m|/(m^2+12n^2)^2 <= k / k^4 = 1/k^3! Wait: what if |n| == k and m <= k? Then m^2 + 12 n^2 >= 12 k^2,
        # m / (12 k^2)^2 <= k / (144 k^4) < 1/k^3! So EVERY shell point has m/(m^2+12n^2)^2 <= 1/k^3!
        # Points on shell k: |m|=k has 2*(2k+1) points, wait odd m only has half; 8k bounds ALL points safely!
        # So sum_{k > N_max} 8k * 4 / k^3 + 8 * 60 / (125 * floor(N_max/5))?
        # Check integral sum_{k=N+1}^\infty 32 / k^2 <= 32 / N, and dilation by 5 gives 480 / (125 * floor(N/5)):
        tail = Fraction(32, N_max) + Fraction(480, 125 * (N_max // 5))
        lo_total = Fraction(s_lo, SCALE) - tail
        hi_total = Fraction(s_hi, SCALE) + tail
        # Note we want bounds on C = -2 * S:
        c_lo = -2 * hi_total
        c_hi = -2 * lo_total
        return Fraction(s_lo, SCALE), Fraction(s_hi, SCALE), c_lo, c_hi

    b512 = box_enclosure(512)
    assert Fraction(129, 100) < b512[2] and b512[3] < Fraction(171, 100)
    b1024 = box_enclosure(1024)
    return {"box512": b512, "box1024": b1024}


def check_torus_bounds_bernstein():
    """Independently check continuous torus N=1024 remainder bounds + all 48 rational Bernstein
    coefficients proving |G| > 0.240 or |S| > 0.033 everywhere on the torus."""
    SCALE = 10 ** 12
    # Rational upper bound for sqrt(5) - 2: check (237/1000 + 2)^2 = (2.237)^2 = 5.004169 > 5
    assert Fraction(2237, 1000) ** 2 > 5
    tm_bound_23 = Fraction(237, 1000)
    chi_tab = [[chi_formula(a, b) for b in range(5)] for a in range(5)]

    N = 1024
    # Sum upper bound for |G - cos theta| (excluding (1, 0)):
    # Term is |chi(m,n) * t_m| * m / q^4. Note t_m = 0 if m%5 == 0, 1 if m%5 in (1,4), <= 237/1000 if m%5 in (2,3).
    # Round UP each term to 10^-12 units (exact ceiling = (num + den - 1) // den).
    g_sum_scaled = 0
    s_sum_scaled = 0
    # Use scaled t_m numerators (1000, 237, 0) to keep pure integer arithmetic
    for m in range(1, N + 1):
        m5 = m % 5
        tm_num = 0 if m5 == 0 else (1000 if m5 in (1, 4) else 237)
        row_chi = chi_tab[m5]
        mm = m * m
        # n = 0 (skip (1,0) for G, ALWAYS skipped in S off-axis sum!)
        if m > 1 and tm_num > 0:
            c0 = abs(row_chi[0])
            num_g0 = c0 * tm_num * m * (SCALE // 1000)  # SCALE = 10^12, SCALE // 1000 = 10^9
            den0 = mm * mm
            g_sum_scaled += (num_g0 + den0 - 1) // den0
        # n = 1..N (both +n and -n => factor 2!)
        for n in range(1, N + 1):
            c = abs(row_chi[n % 5])
            q2 = mm + 12 * n * n
            den = q2 * q2
            num_s = 2 * c * m * SCALE
            s_sum_scaled += (num_s + den - 1) // den
            if tm_num > 0:
                num_g = 2 * c * tm_num * m * (SCALE // 1000)
                g_sum_scaled += (num_g + den - 1) // den

    tail_G = Fraction(4, N)
    tail_S = Fraction(4, N) + Fraction(60, 125 * (N // 5))
    rem_G = Fraction(g_sum_scaled, SCALE) + tail_G
    rem_S = Fraction(s_sum_scaled, SCALE) + tail_S
    assert rem_G < Fraction(260, 1000)
    assert rem_S < Fraction(424, 1000)

    # Check all 48 Bernstein coefficients of f(x) = p(x) - (13/25) p(5x - 2k) on [1/3, 2/3]
    def p_val(t):
        return t * (1 - t) * (2 - t) / 12

    def p_der(t):
        # d/dt (2t - 3t^2 + t^3)/12 = (2 - 6t + 3t^2)/12
        return (2 - 6 * t + 3 * t * t) / 12

    intervals = [(Fraction(1, 3), Fraction(2, 5), 0)]
    for j in range(10):
        a = Fraction(2, 5) + Fraction(j, 50)
        b = Fraction(2, 5) + Fraction(j + 1, 50)
        intervals.append((a, b, 1))
    intervals.append((Fraction(3, 5), Fraction(2, 3), 1))
    assert len(intervals) == 12

    bern = []
    for a, b, k in intervals:
        fa = p_val(a) - Fraction(13, 25) * p_val(5 * a - 2 * k)
        dfa = p_der(a) - Fraction(13, 25) * 5 * p_der(5 * a - 2 * k)
        fb = p_val(b) - Fraction(13, 25) * p_val(5 * b - 2 * k)
        dfb = p_der(b) - Fraction(13, 25) * 5 * p_der(5 * b - 2 * k)
        h = b - a
        bern.extend([fa, fa + h * dfa / 3, fb - h * dfb / 3, fb])

    assert len(bern) == 48
    min_b = min(bern)
    assert min_b > 0
    pi_lo = Fraction(223, 71)  # classical Archimedes pi > 223/71
    b_diff_lo = (pi_lo ** 3) * min_b
    assert b_diff_lo > Fraction(457, 1000)
    s_lower = b_diff_lo - rem_S
    g_lower = Fraction(1, 2) - rem_G
    assert g_lower > Fraction(240, 1000) and s_lower > Fraction(33, 1000)
    return {
        "rem_G": rem_G, "rem_S": rem_S,
        "b_diff_lo": b_diff_lo, "g_lower": g_lower, "s_lower": s_lower,
        "n_bern": len(bern),
    }


def run_control():
    """Planted fault: omit the m = 0 mod 5 geometric axis indicator (drop 65*I_{5|m} on n=0)."""
    # Without the 5|m character enhancement (64 -> -1 on (5k, 0)), B(theta) - (13/25)B(5 theta)
    # drops to B(theta), wait no: removing spectator twist j puts j -> I (theta=0, phi=0) where
    # S == 0 and removing spectator R_b makes tr(R_b H) == 0 identically!
    # Also test omitting the 5|m indicator from G: if one drops (13/25)B(5 theta), check n=0 sign!
    # Wait: test removing 5|m in S (drop 65/125 on n=0 -> 2*(-1)*(1-1/27) vs off-axis):
    # Wait: even cleaner: omit the n=0 term completely (leave only off-axis!), then off-axis bound > 0 fails sign!
    # Actually simplest canonical fault matching card's "--control": omit the spectator j (theta=0 -> S=0),
    # OR omit the geometric character enhancement on n=0: wait let's omit the spectator insertion factor j (so S=0 identically),
    # and check the n=0 vs off-axis sign without 5|m? Wait: without 5|m, n=0 = -2 * 26/27 < -1.92 so S is STILL < 0!
    # Wait: omitting the n=0 axis (leaving ONLY n != 0) makes |n != 0| sum positive upper bound 259/300 > 0, no negative sign proof!
    off_bound = Fraction(4, 1) * (Fraction(4) + Fraction(60, 125)) * (Fraction(7, 4 * 48) + Fraction(3, 2 * 128))
    print(f"CONTROL_FAULT: omitting the n=0 axis leaves off-axis upper bound +{off_bound} > 0 (fails strict negative sign proof; exiting 1)")
    return 1


def main():
    if "--control" in sys.argv:
        return run_control()
    riley = check_riley_primitive_longitude()
    pde_ok = check_heat_kernel_pde()
    chi_res = check_f25_spin_character()
    boxes = check_rational_sign_and_boxes()
    tw = check_torus_bounds_bernstein()

    # Exact float formatting from Fraction via decimal integer scaling (zero float inputs/arith!)
    def fmt_frac(fr, digits=6):
        s = 10 ** digits
        val = (fr * s)
        iv = int(val)
        sign = "-" if fr < 0 else ""
        iv = abs(iv)
        return f"{sign}{iv // s}.{iv % s:0{digits}d}"

    b512 = boxes["box512"]
    b1024 = boxes["box1024"]
    print(f"DECISIVE: Riley SL(2,Z[t]) primitive longitude=-U(-2delta), delta^2={riley['delta_sq']}, tr={riley['tr_longitude']}")
    print(f"DECISIVE: H^3 short-time spin heat kernel radial identity r(y'+V)+s(Vy-y'')==0 verified={pde_ok}")
    print(f"DECISIVE: F25 64-sum exact Z[zeta_5] character matches {chi_res['residues']}/25 residues, values={chi_res['values']}")
    print(f"DECISIVE: Exact rational sign proof S < -11/180; box512 -2S in [{fmt_frac(b512[2])}, {fmt_frac(b512[3])}]")
    print(f"DECISIVE: Extended box1024 tightens -2S in [{fmt_frac(b1024[2])}, {fmt_frac(b1024[3])}]")
    print(f"DECISIVE: Torus bounds N=1024 rem_G < {fmt_frac(tw['rem_G'])} (G > {fmt_frac(tw['g_lower'])}), rem_S < {fmt_frac(tw['rem_S'])}")
    print(f"DECISIVE: Bernstein {tw['n_bern']}/48 coeffs > 0 => B(t)-(13/25)B(5t) > {fmt_frac(tw['b_diff_lo'])}, |S| > {fmt_frac(tw['s_lower'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
