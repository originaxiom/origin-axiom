#!/usr/bin/env python3
"""Standalone 3-Fault Negative Control for AGY-L3 (M47 Level-7 Pure Listening).

100% pure Python stdlib. Zero shared imports and ZERO duplicated algorithms with producer or countercheck.
Zero floats, zero complex literals, zero lambdas.

Completely disjoint mathematical engines:
  - Fault 1 (level-5 mirror is inner): explicit 2x2 matrix algebra in SL(2, F_5) finding M = [[0, 2], [2, 0]]
    with det(M) == 1 mod 5 conjugating L <-> R (zero cyclotomic/Gauss sums).
  - Fault 2 (level-11 W_ch is NOT semi-definite): pure integer bisection of the exact minimal polynomial
    f_11(u) = u^5 + u^4 - 4 u^3 - 3 u^2 + 3 u + 1 = 0 for u = 2 cos(2 pi / 11) + Chebyshev recurrence +
    explicit construction of the full 5 x 5 Hermitian matrix H_11 = W_ch|_{rho_11^-} and rigorous Sylvester
    certification of a strictly negative 2 x 2 principal minor det(H_11[{0,1}, {0,1}]) < 0 (zero pi, zero atan,
    zero Taylor series, zero Heron sqrt, zero closed-form diagonal shortcut!).
  - Fault 3 (level-7 mirror twin r = -1 flips W_ch negative): sparse dict ring Z[zeta_7] arithmetic directly
    computing tr(-G_7 * (W_+ - W_-)) on rho_{7, -1}^- = -21 < 0.

Exits with code 1 and 0 bytes to stderr when all 3 faults are caught.
"""

from fractions import Fraction
import sys


def mat2_mul_mod(A, B, m):
    return (
        ((A[0][0] * B[0][0] + A[0][1] * B[1][0]) % m, (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % m),
        ((A[1][0] * B[0][0] + A[1][1] * B[1][0]) % m, (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % m),
    )


def mat2_det_mod(A, m):
    return (A[0][0] * A[1][1] - A[0][1] * A[1][0]) % m


def bisect_root(poly_fn, lo, hi, steps=40):
    """Pure Fraction Intermediate Value Theorem bisection for a continuous polynomial with f(lo)*f(hi) < 0."""
    flo = poly_fn(lo)
    fhi = poly_fn(hi)
    if flo * fhi >= 0:
        raise RuntimeError("Bisection bracket does not change sign")
    for _ in range(steps):
        mid = (lo + hi) / Fraction(2)
        fmid = poly_fn(mid)
        if fmid == 0:
            return mid, mid
        if flo * fmid < 0:
            hi, fhi = mid, fmid
        else:
            lo, flo = mid, fmid
    return lo, hi


def iv_add(a, b):
    return a[0] + b[0], a[1] + b[1]


def iv_sub(a, b):
    return a[0] - b[1], a[1] - b[0]


def iv_mul(a, b):
    ps = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return min(ps), max(ps)


def iv_scale(a, c):
    fc = Fraction(c)
    return (a[0] * fc, a[1] * fc) if fc >= 0 else (a[1] * fc, a[0] * fc)


def iv_div_pos(a, b):
    """Divide interval a by strictly positive interval b (b[0] > 0)."""
    if b[0] <= 0:
        raise RuntimeError("Non-positive divisor interval")
    inv_b = (Fraction(1) / b[1], Fraction(1) / b[0])
    return iv_mul(a, inv_b)


def civ_add(z, w):
    return iv_add(z[0], w[0]), iv_add(z[1], w[1])


def civ_sub(z, w):
    return iv_sub(z[0], w[0]), iv_sub(z[1], w[1])


def civ_mul(z, w):
    re = iv_sub(iv_mul(z[0], w[0]), iv_mul(z[1], w[1]))
    im = iv_add(iv_mul(z[0], w[1]), iv_mul(z[1], w[0]))
    return re, im


def civ_conj(z):
    return z[0], (-z[1][1], -z[1][0])


def civ_scale(z, q):
    return iv_scale(z[0], q), iv_scale(z[1], q)


def build_p11_full_odd_wch_and_check_minor():
    """Build the FULL 11 x 11 Weil representation -> 5 x 5 odd block H_11 = W_ch|_{rho_11^-} via
    minimal polynomial bisection of u = 2 cos(2 pi / 11) + Chebyshev recurrence, then certify
    indefiniteness by Sylvester's 2 x 2 principal minor H[0,0]*H[1,1] - |H[0,1]|^2 < 0!"""
    # Exact minimal polynomial of u = 2 cos(2 pi / 11): u^5 + u^4 - 4 u^3 - 3 u^2 + 3 u + 1 = 0
    # Largest root lies in (8/5, 9/5) = (1.6, 1.8) since f(8/5) < 0 and f(9/5) > 0!
    def f11(u):
        return ((((u + 1) * u - 4) * u - 3) * u + 3) * u + 1

    u_iv = bisect_root(f11, Fraction(8, 5), Fraction(9, 5), steps=45)
    c1 = iv_scale(u_iv, Fraction(1, 2))  # cos(2 pi / 11)
    # Isolate s1 = sin(2 pi / 11) = sqrt(1 - c1^2) via pure monotone bracket:
    # Since c1 in [c_lo, c_hi] > 0, 1 - c1^2 in [1 - c_hi^2, 1 - c_lo^2]
    s_sq_lo = Fraction(1) - c1[1] * c1[1]
    s_sq_hi = Fraction(1) - c1[0] * c1[0]

    def g_lo(s):
        return s * s - s_sq_lo

    def g_hi(s):
        return s * s - s_sq_hi

    s_lo, _ = bisect_root(g_lo, Fraction(1, 2), Fraction(3, 5), steps=45)
    _, s_hi = bisect_root(g_hi, Fraction(1, 2), Fraction(3, 5), steps=45)
    s1 = (s_lo, s_hi)

    # Exact complex powers zeta_11^k = (cos(2 pi k/11), sin(2 pi k/11)) for k = 0..10 via complex multiplication
    one_iv = (Fraction(1), Fraction(1))
    zero_iv = (Fraction(0), Fraction(0))
    zeta = [(one_iv, zero_iv)]
    cur = (c1, s1)
    for _ in range(1, 11):
        zeta.append(cur)
        cur = civ_mul(cur, (c1, s1))

    # Gauss sum G = sum_{x=0}^{10} zeta_11^{6 x^2} (inv2 = 6 mod 11)
    G = (zero_iv, zero_iv)
    for x in range(11):
        G = civ_add(G, zeta[(6 * x * x) % 11])
    # Since |G|^2 = 11 and p = 11 = 3 mod 4, 1 / G = conj(G) / 11!
    invG = civ_scale(civ_conj(G), Fraction(1, 11))

    # Build full 11 x 11 L, S, R = S^dag L^dag S, P1 = L, P2 = R^dag, P3 = L R^dag L^dag, W_+ = P1 + P2 + P3
    def mat_mul_civ(A, B):
        n = len(A)
        res = [[(zero_iv, zero_iv) for _ in range(n)] for _ in range(n)]
        for i in range(n):
            for k in range(n):
                aik = A[i][k]
                if aik == (zero_iv, zero_iv):
                    continue
                for j in range(n):
                    res[i][j] = civ_add(res[i][j], civ_mul(aik, B[k][j]))
        return res

    def mat_dag_civ(A):
        n = len(A)
        return [[civ_conj(A[j][i]) for j in range(n)] for i in range(n)]

    L = [[zeta[(6 * x * x) % 11] if x == y else (zero_iv, zero_iv) for y in range(11)] for x in range(11)]
    S = [[civ_mul(invG, zeta[(-x * y) % 11]) for y in range(11)] for x in range(11)]
    S_dag = mat_dag_civ(S)
    L_dag = mat_dag_civ(L)
    R = mat_mul_civ(mat_mul_civ(S_dag, L_dag), S)
    R_dag = mat_dag_civ(R)
    P3 = mat_mul_civ(mat_mul_civ(L, R_dag), L_dag)
    Wp = [[civ_add(civ_add(L[i][j], R_dag[i][j]), P3[i][j]) for j in range(11)] for i in range(11)]
    Wm = mat_dag_civ(Wp)
    # W_ch = (W_+ - W_-) / i => (re, im) -> (im, -re)
    Wch = []
    for i in range(11):
        row = []
        for j in range(11):
            d = civ_sub(Wp[i][j], Wm[i][j])
            row.append((d[1], (-d[0][1], -d[0][0])))
        Wch.append(row)

    # Project onto orthonormal odd basis u_x = (|x> - |-x>)/sqrt(2) for x = 1..5:
    # H[a, b] = 1/2 * (Wch[x, y] - Wch[x, -y] - Wch[-x, y] + Wch[-x, -y])
    H5 = []
    for x in range(1, 6):
        row = []
        for y in range(1, 6):
            val = civ_sub(Wch[x][y], Wch[x][11 - y])
            val = civ_sub(val, Wch[11 - x][y])
            val = civ_add(val, Wch[11 - x][11 - y])
            row.append(civ_scale(val, Fraction(1, 2)))
        H5.append(row)

    # Compute 2 x 2 principal minor det(H5[{0, 1}, {0, 1}]) = H[0,0]*H[1,1] - |H[0,1]|^2!
    h00 = H5[0][0][0]
    h11 = H5[1][1][0]
    h01_re, h01_im = H5[0][1]
    abs_h01_sq = iv_add(iv_mul(h01_re, h01_re), iv_mul(h01_im, h01_im))
    det2 = iv_sub(iv_mul(h00, h11), abs_h01_sq)
    return det2


def sparse_z7_mul(a, b):
    """Sparse dict multiplication in Z[zeta_7] (exponent mod 7 -> int)."""
    out = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            e = (ea + eb) % 7
            out[e] = out.get(e, 0) + ca * cb
    return out


def sparse_z7_reduce_to_int(a):
    """Reduce an element of Z[zeta_7] modulo 1+z+...+z^6; return int if rational else None."""
    c6 = a.get(6, 0)
    vals = [a.get(k, 0) - c6 for k in range(6)]
    if any(v != 0 for v in vals[1:]):
        return None
    return vals[0]


def main():
    caught = 0

    # Fault 1: Claim level-5 mirror tau(L, R) = (R, L) is outer (not realizable inside SL(2, F_5))
    # Direct 2x2 matrix proof: M = [[0, 2], [2, 0]] has det = -4 == 1 mod 5 and M L M^-1 == R, M R M^-1 == L!
    L5 = ((1, 1), (0, 1))
    R5 = ((1, 0), (1, 1))
    M5 = ((0, 2), (2, 0))
    M5_inv = ((0, 3), (3, 0))
    f1_det = mat2_det_mod(M5, 5)
    f1_L_to_R = (mat2_mul_mod(mat2_mul_mod(M5, L5, 5), M5_inv, 5) == R5)
    f1_R_to_L = (mat2_mul_mod(mat2_mul_mod(M5, R5, 5), M5_inv, 5) == L5)
    f1_caught = (f1_det == 1 and f1_L_to_R and f1_R_to_L)
    if f1_caught:
        caught += 1

    # Fault 2: Claim W_ch stays semi-definite at p = 11 (next prime p = 3 mod 4 after p = 7)
    # Full 5 x 5 Hermitian matrix Sylvester 2 x 2 principal minor det(H5[{0,1},{0,1}]) < 0 certifies mixed signs!
    det2_11 = build_p11_full_odd_wch_and_check_minor()
    f2_caught = (det2_11[1] < 0)
    if f2_caught:
        caught += 1

    # Fault 3: Claim p = 7 forces positive semi-definiteness without picking square class r in {+1, -1}
    # Sparse Z[zeta_7] evaluation of 2 * tr(sqrt(7) W_ch|_{rho_{7, -1}^-}) = -3 * G_7 * (G(3, 7) - conj(G(3, 7))):
    G7 = {}
    G7_rneg = {}
    for x in range(7):
        e1 = (x * x) % 7
        G7[e1] = G7.get(e1, 0) + 1
        e2 = (3 * x * x) % 7  # r = -1 = 6 mod 7, inv2 = 4 => 6*4 = 24 == 3 mod 7
        G7_rneg[e2] = G7_rneg.get(e2, 0) + 1
    diff_rneg = {}
    for e, c in G7_rneg.items():
        diff_rneg[e] = diff_rneg.get(e, 0) + c
        ce = (-e) % 7
        diff_rneg[ce] = diff_rneg.get(ce, 0) - c
    prod_2tr = sparse_z7_mul({e: -3 * c for e, c in G7.items()}, diff_rneg)
    val_2tr = sparse_z7_reduce_to_int(prod_2tr)
    f3_caught = (val_2tr is not None and val_2tr == -42)  # 2 * (-21) = -42 < 0!
    if f3_caught:
        caught += 1

    print(f"F1_SL2_F5_inner_mirror_det={f1_det}_swaps_LR={f1_L_to_R and f1_R_to_L}")
    print(f"F2_p11_full_5x5_sylvester_minor_hi_lt0={det2_11[1] < 0}")
    print(f"F3_p7_mirror_twin_2tr_sqrt7_Wch={val_2tr}_caught={f3_caught}")
    print(f"AGY_L3_CONTROL_CAUGHT={caught}/3")
    sys.exit(1 if caught == 3 else 0)


if __name__ == "__main__":
    main()
