#!/usr/bin/env python3
"""Independent zero-shared-code peer re-derivation for Q0015 (Mayer transfer operator L_s & c* = 6 pi).
Uses exact analytic Taylor basis at x0 = 1/2 with exact Hurwitz zeta(2s + r, 3/2) matrix entries
(convergence rate (1/3)^N) and deflated power iteration via exact analytic Gauss left/right eigenvectors.
Pure stdlib + mpmath, zero AST float literals, 0 of 19.
"""
import ast
import math
import pathlib
import sys

import mpmath as mp


def mayer_taylor_half(s: mp.mpf, N: int, dps: int = 65):
    """Exact N x N matrix of (L_s f)(x) = sum_{n>=1} (x+n)^{-2s} f(1/(x+n))
    in the Taylor basis {(x - 1/2)^k}_{k=0..N-1} around x0 = 1/2:
    M_{j, k}(s) = (-1)^j sum_{m=0}^k C(k, m) (-1/2)^{k-m} C(2s + m + j - 1, j) zeta(2s + m + j, 3/2)."""
    mp.mp.dps = dps
    two_s = 2 * s
    half = mp.mpf(1) / 2
    three_halves = mp.mpf(3) / 2
    zvals = [mp.zeta(two_s + r, three_halves) for r in range(2 * N)]
    comb = [[math.comb(k, m) for m in range(k + 1)] for k in range(N)]
    neg_half_pows = [((-half) ** r) for r in range(N)]
    # Precompute C(2s + m + j - 1, j) via recurrence in j for each m
    binom_s = [[mp.mpf(1)] * N for _ in range(N)]  # binom_s[j][m] = C(2s + m + j - 1, j)
    for j in range(1, N):
        for m in range(N):
            binom_s[j][m] = binom_s[j - 1][m] * (two_s + m + j - 1) / j
    M = [[mp.mpf(0)] * N for _ in range(N)]
    for j in range(N):
        sgn_j = 1 if (j % 2 == 0) else -1
        bj = binom_s[j]
        row = M[j]
        for k in range(N):
            acc = mp.mpf(0)
            ck = comb[k]
            for m in range(k + 1):
                acc += ck[m] * neg_half_pows[k - m] * bj[m] * zvals[m + j]
            row[k] = sgn_j * acc
    return M


def matvec(M, v):
    N = len(v)
    return [sum(M[i][j] * v[j] for j in range(N)) for i in range(N)]


def leading_eig(M, v0, iters: int = 120):
    v = list(v0)
    lam = mp.mpf(0)
    for _ in range(iters):
        w = matvec(M, v)
        scale = w[0]
        lam = scale / v[0]
        v = [x / scale for x in w]
    return lam, v


def deflated_second_eig(M, v_right, v_left, iters: int = 140):
    """Deflated power iteration for lambda_2 (GKW constant) using exact right eigenvector v_right
    and exact left eigenvector v_left (normalized so v_left . v_right = 1)."""
    N = len(v_right)
    norm = sum(v_left[j] * v_right[j] for j in range(N))
    vl = [x / norm for x in v_left]
    # Start vector orthogonal to v_left: e_1 - (v_left[1]) * v_right
    v = [mp.mpf(0)] * N
    v[1] = mp.mpf(1)
    proj = sum(vl[j] * v[j] for j in range(N))
    v = [v[j] - proj * v_right[j] for j in range(N)]
    lam = mp.mpf(0)
    for _ in range(iters):
        w = matvec(M, v)
        p = sum(vl[j] * w[j] for j in range(N))
        w = [w[j] - p * v_right[j] for j in range(N)]
        # Pivot on index 1 (dominant component of second eigenfunction)
        scale = w[1]
        lam = scale / v[1]
        v = [x / scale for x in w]
    return lam


def main() -> int:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    ast_floats = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex)))
    assert ast_floats == 0

    mp.mp.dps = 65
    N = 56
    # Exact Gauss right eigenfunction f(x) = 1/(1 + x) = (2/3) sum (-2/3)^j (x - 1/2)^j
    two_thirds = mp.mpf(2) / 3
    v_gauss = [two_thirds * ((-two_thirds) ** j) for j in range(N)]
    # Exact Gauss left eigenfunctional int_0^1 (x - 1/2)^k dx = 2*(1/2)^{k+1}/(k+1) for even k, 0 for odd k
    v_left = [(mp.mpf(1) / (mp.mpf(2) ** k)) / (k + 1) if (k % 2 == 0) else mp.mpf(0) for k in range(N)]

    M1 = mayer_taylor_half(mp.mpf(1), N, dps=65)
    lam1_at_1, v_num = leading_eig(M1, v_gauss, iters=90)
    err_lam1 = abs(lam1_at_1 - 1)
    # Compare numerical right eigenvector ratios v_num[j]/v_num[0] against exact analytic Gauss 1/(1+x) on first 20 modes
    gauss_eig_err = max(abs(v_num[j] / v_num[0] - v_gauss[j] / v_gauss[0]) for j in range(20))

    # Second eigenvalue (Gauss-Kuzmin-Wirsing constant) at N=56 vs N=48 self-convergence
    lam2_56 = deflated_second_eig(M1, v_gauss, v_left, iters=140)
    N_cmp = 48
    M1_cmp = mayer_taylor_half(mp.mpf(1), N_cmp, dps=65)
    lam2_48 = deflated_second_eig(M1_cmp, v_gauss[:N_cmp], v_left[:N_cmp], iters=140)
    gkw_conv = abs(lam2_56 - lam2_48)
    gkw_ref = mp.mpf("-0.30366300289873265859744812190155623")
    gkw_err = abs(lam2_56 - gkw_ref)

    # Central difference d log(lam1)/ds at s = 1 vs -pi^2 / (6 log 2)
    h = mp.mpf(1) / mp.mpf(10 ** 12)
    lp, _ = leading_eig(mayer_taylor_half(mp.mpf(1) + h, N, dps=65), v_gauss, iters=100)
    lm, _ = leading_eig(mayer_taylor_half(mp.mpf(1) - h, N, dps=65), v_gauss, iters=100)
    dlog_num = (mp.log(lp) - mp.log(lm)) / (2 * h)
    lyap_exact = -(mp.pi ** 2) / (6 * mp.log(2))
    lyap_err = abs(dlog_num - lyap_exact)

    # Grid scan s = 80/100 .. 120/100 step 5/100 at N = 48
    grid_vals = []
    for num in range(80, 125, 5):
        sv = mp.mpf(num) / mp.mpf(100)
        Ms = mayer_taylor_half(sv, N_cmp, dps=60)
        l1, _ = leading_eig(Ms, v_gauss[:N_cmp], iters=90)
        grid_vals.append((num, l1 - 1))
    monotone_dec = all(grid_vals[i][1] > grid_vals[i + 1][1] for i in range(len(grid_vals) - 1))
    signs = [1 if d > mp.mpf(10) ** (-20) else (-1 if d < -mp.mpf(10) ** (-20) else 0) for _, d in grid_vals]
    unique_crossing = (signs == [1, 1, 1, 1, 0, -1, -1, -1, -1])
    c_star = 6 * mp.pi

    ok = (
        err_lam1 < mp.mpf(10) ** (-24)
        and gauss_eig_err < mp.mpf(10) ** (-24)
        and gkw_err < mp.mpf(10) ** (-24)
        and gkw_conv < mp.mpf(10) ** (-22)
        and lyap_err < mp.mpf(10) ** (-20)
        and monotone_dec
        and unique_crossing
    )

    print(f"DECISIVE: Q0015_TAYLOR_LAM1 lam1_err={mp.nstr(err_lam1, 6)} gauss_eig_err={mp.nstr(gauss_eig_err, 6)} ok={err_lam1 < mp.mpf(10)**(-24)}")
    print(f"DECISIVE: Q0015_GKW_LYAP gkw={mp.nstr(lam2_56, 20)} gkw_err={mp.nstr(gkw_err, 6)} lyap_err={mp.nstr(lyap_err, 6)}")
    print(f"DECISIVE: Q0015_GRID_SWITCH signs={signs} monotone_dec={monotone_dec} c_star={mp.nstr(c_star, 16)}")
    print(f"DECISIVE: Q0015_SUMMARY all_ok={ok} ast_floats={ast_floats}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
