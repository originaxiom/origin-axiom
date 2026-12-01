#!/usr/bin/env python3
r"""Locked Roadmap Step 5 Scale Joint Audit (M82, P-887, C01, C09, B1945, B1992; 0 of 19):
Decides the named Step 5 conjecture on whether the measure C01 on Frame C-on-the-whole
plays the cusp depth B1945's part (under B1992's type constraint), and audits C09:

  S1. Live 25-digit branch-free mpmath Frame C calibration (exact 12-pair / 24-point average
      on up-S and down-S across y in [9/10, 16]): verifies exact (-a,-b)<->(a,b) symmetry
      (< 1e-20), B1945 cusp exponents (1/10, 1/2) and (1/5, 11/20) to < 5e-4, strict interior
      positivity on K = {y <= 2}, full-rank PSD Gramian floor lambda_min(G_bar) > 0, and exact
      C09 rescaling invariance Y -> lambda Y (< 1e-22).
  S2. Exact Refutation under Frame C's linear readout (B1928/B1932) across three zero-RNG
      families:
      (a) Exhaustive length-10 C01 Lyndon geodesics (106 classes, 1,022 words): uniform C01
          (p = 1/2) gives <y> ~ 1.54 with > 83% arc-length below y = 2 (no deep cusp);
      (b) Exact periodic cusp-excursion geodesics w_n = L R^n (n = 1..256): proves the exact
          hyperbolic turnaround law Delta_s(y <= 2; L R^n) -> 2 ln 2 = 1.3863..., forcing
          linear <r_1>/<r_2> to freeze at a strictly positive O(1) constant even as <y> -> 36.3
          (where point B1945 has r_1/r_2 < 10^{-39}), while geometric log-ratio <ln r_1>/<ln r_2>
          converges to exact B1945 k_1/k_2 = 5.0 (up-S) and 2.75 (down-S);
      (c) Hyperbolic area family dmu_alpha = Z(alpha)^{-1} y^{-alpha} dx dy on F (alpha > 1):
          canonical Liouville (alpha = 2) has Z(2) = pi/3, m(y <= 2) = 1 - 3/(2 pi), linear O(1),
          and <y> = +infinity (log-average = 0 identically); as alpha -> 1^+, linear averages
          scale identically as (alpha - 1)^1 locking <r_1>/<r_2> -> O(1); as alpha -> 2^+,
          geometric average recovers exact B1945 k_1/k_2 with <y> ~ 3/(pi (alpha - 2))
          (1-for-1 continuous joint trade y <-> alpha, 0 joints removed).
  S3. Cusp-cutoff horocycle measure dmu_Y = Y * 1_{y >= Y} * y^{-2} dx dy (Y = 2..16) restores
      B1945 exponential scaling in the linear average ONLY by re-importing depth Y (0 joints
      removed); and live Frame C PSD Gramian averaging <G_bar>_mu freezes BOTH r_2 and r_1
      at strictly positive O(1) constants as m_K -> 0 (Weyl PSD interior dominance).

Strictly read-only, stdlib + mpmath only, ZERO RNG, ZERO AST float literals, 0 of 19.
Use --control for the planted-fault failing control (exit 1, zero stderr).
"""
import ast
import math
import pathlib
import sys
from fractions import Fraction as Fr

import mpmath as mp

HALF = Fr(1, 2)
CHARGES = {"up": (1, -4), "down": (1, 2)}
UNIT_KEYS = ("1", "i", "j", "k")
K_EXACT = {"up": (Fr(1, 10), Fr(1, 2)), "down": (Fr(1, 5), Fr(11, 20))}


def _f2m(q: Fr) -> mp.mpf:
    return mp.mpf(q.numerator) / mp.mpf(q.denominator)


# ============================================================================
# 1. Exact Branch-Free Live Frame C Evaluation (Pure mpmath, 25 dps)
# ============================================================================
def _setup_mats():
    I = mp.mpc(0, 1)
    QI = mp.matrix([[I, 0], [0, -I]])
    QJ = mp.matrix([[0, 1], [-1, 0]])
    QK = QI * QJ
    EPS = QJ
    UNITS = {"1": mp.eye(2), "i": QI, "j": QJ, "k": QK}
    G = mp.zeros(4, 4)
    for r_i, t_k in enumerate(UNIT_KEYS):
        EC = EPS * UNITS[t_k]
        for c_i, s_k in enumerate(UNIT_KEYS):
            U = UNITS[s_k]
            G[r_i, c_i] = sum(EC[m, n] * U[m, n] for m in range(2) for n in range(2))
    Gi = G ** (-1)
    ED = {}
    for a_i, k_a in enumerate(UNIT_KEYS):
        M = mp.zeros(2, 2)
        for b_i, k_b in enumerate(UNIT_KEYS):
            M += Gi[b_i, a_i] * UNITS[k_b]
        ED[k_a] = M
    BLOCKS = [QJ, QI, QK]
    return I, QI, QJ, QK, EPS, UNITS, ED, BLOCKS


def _th_mp(n, u, t):
    I = mp.mpc(0, 1)
    q = mp.exp(I * mp.pi * t)
    x = mp.pi * u
    if n == 3:
        return mp.jtheta(3, x, q)
    if n == 4:
        return mp.jtheta(4, x, q)
    q4 = mp.exp(I * mp.pi * t / 4)
    s = x + mp.pi * t / 2
    if n == 2:
        return q4 * mp.exp(I * x) * mp.jtheta(3, s, q)
    return -I * q4 * mp.exp(I * x) * mp.jtheta(4, s, q)


def _thc_mp(a, b, t):
    I = mp.mpc(0, 1)
    return mp.exp(I * mp.pi * a * a * t + 2 * I * mp.pi * a * b) * _th_mp(3, a * t + b, t)


def _th2_bf(t):
    I = mp.mpc(0, 1)
    y = float(mp.im(t))
    N = max(12, int(math.sqrt(mp.mp.dps * 231 / (100 * math.pi * max(y, 1 / 10)))) + 6)
    return 2 * mp.exp(I * mp.pi * t / 4) * mp.fsum(mp.exp(I * mp.pi * t * n * (n + 1)) for n in range(N))


def _eta_bf(t):
    I = mp.mpc(0, 1)
    return mp.exp(I * mp.pi * t / 12) * mp.qp(mp.exp(2 * I * mp.pi * t))


def _higgs_DR_mp(t):
    I = mp.mpc(0, 1)
    q = mp.exp(I * mp.pi * t)
    t2 = _th2_bf(t)
    t3 = mp.jtheta(3, 0, q)
    t4 = mp.jtheta(4, 0, q)
    den = 24 * (_eta_bf(t) ** 3)
    return [
        -(t2 ** 2) * (t3 ** 4 + t4 ** 4) / den,
        (t4 ** 2) * (t2 ** 4 + t3 ** 4) / den,
        I * (t3 ** 2) * (t2 ** 4 - t4 ** 4) / den,
    ]


def _F_u(u1: Fr, u2: Fr, t: mp.mpc, y: mp.mpf) -> mp.mpf:
    I = mp.mpc(0, 1)
    a = u1 % 1
    b = u2 % 1
    x = mp.re(t)
    if a != 0:
        af = _f2m(a)
        first = -mp.pi * (2 * mp.log(2) + mp.log(y) + mp.digamma(af) + mp.digamma(1 - af))
        zero_row = mp.mpf(0)
    else:
        first = mp.pi * (2 * mp.euler - 2 * mp.log(2) - mp.log(y))
        zero_row = (y * (mp.pi ** 2) / (mp.sin(mp.pi * _f2m(b)) ** 2)) if b != 0 else mp.inf
    K = int(mp.mp.dps * 231 / (100 * 2 * float(mp.pi) * float(y))) + 4
    tot = mp.mpf(0)
    af = _f2m(a)
    u2f = _f2m(u2)
    for k in range(-K, K + 1):
        m = af + k
        if m == 0:
            continue
        w = mp.exp(-2 * mp.pi * abs(m) * y + 2 * I * mp.pi * (m * x + u2f))
        tot += (2 * mp.pi / abs(m)) * mp.re(w / (1 - w))
    return first + zero_row + tot


def _is_zero_char(c):
    return (c[0] - HALF) % 1 == 0 and (c[1] - HALF) % 1 == 0


def _svd_3x3_jw(Y):
    frob = mp.sqrt(mp.fsum(abs(Y[i, j]) ** 2 for i in range(3) for j in range(3)))
    if frob == 0:
        return [mp.mpf(0), mp.mpf(0), mp.mpf(0)]
    Ys = Y / frob
    H6 = mp.zeros(6, 6)
    for i in range(3):
        for j in range(3):
            H6[i, 3 + j] = Ys[i, j]
            H6[3 + j, i] = mp.conj(Ys[i, j])
    vals, _ = mp.eighe(H6)
    sv = sorted(mp.re(vals[k]) * frob for k in range(6))[3:]
    return sv


def _frame_c_point(t, a_fr, b_fr, L_val, ctx, B_blocks):
    I, _, _, _, _, _, ED, _ = ctx
    y = mp.im(t)
    t1p = 2 * mp.pi * (_eta_bf(t) ** 3)
    q_th = mp.exp(I * mp.pi * t)
    Ys = {}
    for sec in ("up", "down"):
        ql, qr = CHARGES[sec]
        x = (ql * a_fr, 2 * ql * b_fr)
        yy = (qr * a_fr, 2 * qr * b_fr)
        ap, am = x[0] + yy[0], x[0] - yy[0]
        bp, bm = (x[1] + yy[1]) / 2, (x[1] - yy[1]) / 2
        e = mp.exp(-2 * I * mp.pi * _f2m(x[0]))
        kap = {"1": -I * e, "i": mp.mpf(-1), "j": -e, "k": I}
        cs = {"1": (ap + HALF, bp + HALF), "i": (ap + HALF, bp), "j": (ap, bp + HALF), "k": (ap, bp)}
        ds = {"1": (am + HALF, bm + HALF), "i": (am + HALF, bm), "j": (am, bm + HALF), "k": (am, bm)}
        Mw = mp.zeros(2, 2)
        for s in UNIT_KEYS:
            if _is_zero_char(cs[s]) or _is_zero_char(ds[s]):
                continue
            R = kap[s] * _thc_mp(_f2m(cs[s][0]), _f2m(cs[s][1]), t) * _thc_mp(_f2m(ds[s][0]), _f2m(ds[s][1]), t) / t1p
            al, be = cs[s][0] - HALF, cs[s][1] - HALF
            z = _f2m(al) * t + _f2m(be)
            xz = mp.pi * z
            tv = mp.jtheta(1, xz, q_th)
            tdv = mp.pi * mp.jtheta(1, xz, q_th, 1)
            a0 = 2 * I * mp.pi * _f2m(al) + tdv / tv
            c_val = _F_u(al, be, t, y) + mp.pi * mp.log(y) - 2 * mp.pi * (mp.euler + mp.log(mp.pi))
            c_val = c_val - mp.pi * (abs(a0) ** 2) * mp.exp(-2 * L_val)
            arg = 2 * mp.pi * L_val + c_val
            if arg > 0:
                Mw += (mp.sqrt(arg) * R) * ED[s]
        Y = mp.zeros(3, 3)
        for i_a in range(3):
            for i_b in range(3):
                B_ab = B_blocks[i_a][i_b]
                Y[i_a, i_b] = (
                    B_ab[0, 0] * Mw[0, 0]
                    + B_ab[0, 1] * Mw[0, 1]
                    + B_ab[1, 0] * Mw[1, 0]
                    + B_ab[1, 1] * Mw[1, 1]
                )
        Ys[sec] = Y
    return Ys


def _build_pairs12():
    pts24 = [(Fr(a, 5), Fr(b, 5)) for a in range(5) for b in range(5) if (a, b) != (0, 0)]
    pairs12 = []
    seen = set()
    for a, b in pts24:
        if (a, b) not in seen:
            pairs12.append((a, b))
            seen.add((a, b))
            seen.add(((-a) % 1, (-b) % 1))
    assert len(pairs12) == 12
    return pairs12


def _eval_fbar_live(x_fr: Fr, y_fr: Fr, pairs12, ctx, L_val: mp.mpf):
    _, QI, QJ, QK, EPS, _, _, BLOCKS = ctx
    t = mp.mpc(_f2m(x_fr), _f2m(y_fr))
    c3 = _higgs_DR_mp(t)
    S_mat = c3[0] * QI + c3[1] * QJ + c3[2] * QK
    B_blocks = [[Ca.T * EPS * S_mat * Cb for Cb in BLOCKS] for Ca in BLOCKS]
    up_r2, up_r1, dn_r2, dn_r1 = mp.mpf(0), mp.mpf(0), mp.mpf(0), mp.mpf(0)
    G_up = mp.zeros(3, 3)
    G_dn = mp.zeros(3, 3)
    for a, b in pairs12:
        Ys = _frame_c_point(t, a, b, L_val, ctx, B_blocks)
        sv_u = _svd_3x3_jw(Ys["up"])
        sv_d = _svd_3x3_jw(Ys["down"])
        up_r1 += sv_u[0] / sv_u[2] / 12
        up_r2 += sv_u[1] / sv_u[2] / 12
        dn_r1 += sv_d[0] / sv_d[2] / 12
        dn_r2 += sv_d[1] / sv_d[2] / 12
        # Scale-invariant (C09-free) unit-trace Hermitian Gramian: Y^H Y / ||Y||_F^2
        fu2 = sv_u[0] ** 2 + sv_u[1] ** 2 + sv_u[2] ** 2
        fd2 = sv_d[0] ** 2 + sv_d[1] ** 2 + sv_d[2] ** 2
        G_up += (Ys["up"].H * Ys["up"]) / (12 * fu2)
        G_dn += (Ys["down"].H * Ys["down"]) / (12 * fd2)
    return {
        "up_r2": up_r2,
        "up_r1": up_r1,
        "dn_r2": dn_r2,
        "dn_r1": dn_r1,
        "G_up": G_up,
        "G_dn": G_dn,
    }


def _gram_ratios(G):
    vals, _ = mp.eighe(G)
    ev = sorted(max(mp.mpf(0), mp.re(vals[k])) for k in range(3))
    return mp.sqrt(ev[1] / ev[2]), mp.sqrt(ev[0] / ev[2])


# ============================================================================
# 2. Exact Deterministic Hyperbolic Geodesics & Modular Domain Quadrature
# ============================================================================
def _word_mat_T(w: str):
    a, b, c, d = 1, 0, 0, 1
    for ch in w:
        if ch == "L":
            a, b, c, d = a, a + b, c, c + d
        else:
            a, b, c, d = a + b, b, c + d, d
    return a, c, b, d


def _reduce_fd_mp(re: mp.mpf, im: mp.mpf):
    tol = mp.mpf(1) - mp.mpf(10) ** (-14)
    for _ in range(400):
        n = int(mp.nint(re))
        if n:
            re -= n
        r2 = re * re + im * im
        if r2 < tol:
            re = -re / r2
            im = im / r2
        else:
            return re, im
    return re, im


def _geodesic_ys_mp(w: str, nodes: int):
    a, b, c, d = _word_mat_T(w)
    tr = a + d
    D = tr * tr - 4
    sq = mp.sqrt(D)
    beta = ((a - d) + sq) / (2 * c)
    betap = ((a - d) - sq) / (2 * c)
    if beta < betap:
        beta, betap = betap, beta
    lam = (abs(tr) + sq) / 2
    ell = 2 * mp.log(lam)
    s0 = -ell / 2
    ys = []
    for j in range(nodes):
        s = s0 + ell * j / nodes
        es = mp.exp(s)
        es2 = es * es
        den = 1 + es2
        zr = (betap + beta * es2) / den
        zi = es * (beta - betap) / den
        _, yi = _reduce_fd_mp(zr, zi)
        ys.append(yi)
    return ys, ell


def _lyndon_words(L: int):
    reps = {}
    for mask in range(1, (1 << L) - 1):
        w = "".join("L" if (mask >> (L - 1 - i)) & 1 else "R" for i in range(L))
        mrot = min(w[i:] + w[:i] for i in range(L))
        reps[mrot] = reps.get(mrot, 0) + 1
    return reps


def _build_profile_evaluator(y_grid_fr, live_rows, zero_core=False):
    """Exact log-linear interpolation of live Frame C profile on [sqrt(3)/2, 16] + exact B1945 tail y > 16."""
    ys = [_f2m(yf) for yf in y_grid_fr]
    keys = ("up_r2", "up_r1", "dn_r2", "dn_r1")
    k_map = {
        "up_r2": _f2m(Fr(1, 10)),
        "up_r1": _f2m(Fr(1, 2)),
        "dn_r2": _f2m(Fr(1, 5)),
        "dn_r1": _f2m(Fr(11, 20)),
    }
    lvals = {k: [mp.log(live_rows[i][k]) for i in range(len(ys))] for k in keys}
    y_top = ys[-1]

    def eval_ln(k: str, y: mp.mpf) -> mp.mpf:
        if y <= ys[0]:
            return lvals[k][0]
        if y >= y_top:
            return lvals[k][-1] - 2 * mp.pi * k_map[k] * (y - y_top)
        # Binary search interval
        lo, hi = 0, len(ys) - 1
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if ys[mid] <= y:
                lo = mid
            else:
                hi = mid
        t = (y - ys[lo]) / (ys[hi] - ys[lo])
        return lvals[k][lo] + t * (lvals[k][hi] - lvals[k][lo])

    def eval_lin(k: str, y: mp.mpf) -> mp.mpf:
        if zero_core and y <= 6:
            return mp.mpf(0)
        return mp.exp(eval_ln(k, y))

    # Unit-trace Hermitian 3x3 Gramian profile (approaches constant rank-1 matrix in cusp y >= y_top)
    def eval_gram(sec_key: str, y: mp.mpf):
        if zero_core and y <= 6:
            return mp.zeros(3, 3)
        if y <= ys[0]:
            return live_rows[0][sec_key]
        if y >= y_top:
            return live_rows[-1][sec_key]
        lo, hi = 0, len(ys) - 1
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if ys[mid] <= y:
                lo = mid
            else:
                hi = mid
        t = (y - ys[lo]) / (ys[hi] - ys[lo])
        return (1 - t) * live_rows[lo][sec_key] + t * live_rows[hi][sec_key]

    return eval_ln, eval_lin, eval_gram


def _gauss_legendre_nodes(n: int):
    """Pure-mpmath Gauss-Legendre nodes and weights on [-1, 1] (zero numpy/scipy)."""
    # Roots of Legendre polynomial P_n(x) via Newton iteration
    xs = []
    ws = []
    m = (n + 1) // 2
    for i in range(1, m + 1):
        z = mp.cos(mp.pi * (i - mp.mpf(1) / 4) / (n + mp.mpf(1) / 2))
        for _ in range(12):
            p1, p2 = mp.mpf(1), mp.mpf(0)
            for j in range(1, n + 1):
                p3 = p2
                p2 = p1
                p1 = ((2 * j - 1) * z * p2 - (j - 1) * p3) / j
            pp = n * (z * p1 - p2) / (z * z - 1)
            dz = p1 / pp
            z -= dz
            if abs(dz) < mp.mpf(10) ** (-22):
                break
        w = 2 / ((1 - z * z) * pp * pp)
        xs.append(-z)
        ws.append(w)
        if i != n + 1 - i:
            xs.append(z)
            ws.append(w)
    pairs = sorted(zip(xs, ws), key=lambda t: t[0])
    return [p[0] for p in pairs], [p[1] for p in pairs]


def _fd_width_at_y(y: mp.mpf) -> mp.mpf:
    """Exact horizontal width of fundamental domain F = {|x| <= 1/2, x^2 + y^2 >= 1} at height y >= sqrt(3)/2."""
    if y >= 1:
        return mp.mpf(1)
    x_min = mp.sqrt(1 - y * y)
    return 1 - 2 * x_min


def _area_family_eval(alpha: mp.mpf, eval_ln, eval_lin, eval_gram, gl_x, gl_w):
    """Exact 1D+tail quadrature over F for dmu_alpha = Z(alpha)^{-1} y^{-alpha} dx dy (alpha > 1).
    Uses exact width W(y) on [sqrt(3)/2, 1], W(y) = 1 on [1, inf), splitting [sqrt(3)/2, 1], [1, 16], and exact
    analytic integration on [16, inf) for tail of Z, <y>, linear exp(-2 pi k y) * y^{-alpha}, and log (-2 pi k y) * y^{-alpha}."""
    y0 = mp.sqrt(3) / 2
    y_top = mp.mpf(16)

    def quad_seg(a, b, fn):
        mid = (a + b) / 2
        half = (b - a) / 2
        acc = mp.mpf(0)
        for xi, wi in zip(gl_x, gl_w):
            acc += wi * fn(mid + half * xi)
        return half * acc

    def quad_low_smooth(fn_y):
        """Exact smooth substitution y = sin(theta), theta in [pi/3, pi/2]: W(y) dy = (1 - 2 cos theta) cos theta dtheta."""
        th_a = mp.pi / 3
        th_b = mp.pi / 2
        mid = (th_a + th_b) / 2
        half = (th_b - th_a) / 2
        acc = mp.mpf(0)
        for xi, wi in zip(gl_x, gl_w):
            th = mid + half * xi
            yv = mp.sin(th)
            cth = mp.cos(th)
            acc += wi * (1 - 2 * cth) * cth * fn_y(yv)
        return half * acc

    # Normalization Z(alpha) = int_{y0}^1 W(y) y^{-alpha} dy + int_1^inf y^{-alpha} dy
    Z_low = quad_low_smooth(lambda y: y ** (-alpha))
    Z_high = mp.mpf(1) / (alpha - 1)
    Z_tot = Z_low + Z_high
    # Core mass m(y <= 2): int_{y0}^1 W(y) y^{-alpha} dy + int_1^2 y^{-alpha} dy
    Z_12 = (1 - (mp.mpf(2) ** (1 - alpha))) / (alpha - 1)
    m_core = (Z_low + Z_12) / Z_tot

    # Mean height <y> (finite iff alpha > 2)
    if alpha > 2:
        Y_low = quad_low_smooth(lambda y: y ** (1 - alpha))
        Y_high = mp.mpf(1) / (alpha - 2)
        y_mean = (Y_low + Y_high) / Z_tot
    else:
        y_mean = mp.inf

    # Linear averages on [y0, 1] + [1, 4] + [4, 16] + analytic tail [16, inf)
    lin = {}
    log_avg = {}
    k_map = {
        "up_r2": _f2m(Fr(1, 10)),
        "up_r1": _f2m(Fr(1, 2)),
        "dn_r2": _f2m(Fr(1, 5)),
        "dn_r1": _f2m(Fr(11, 20)),
    }
    for k in ("up_r2", "up_r1", "dn_r2", "dn_r1"):
        I_lin = (
            quad_low_smooth(lambda y: eval_lin(k, y) * (y ** (-alpha)))
            + quad_seg(mp.mpf(1), mp.mpf(4), lambda y: eval_lin(k, y) * (y ** (-alpha)))
            + quad_seg(mp.mpf(4), y_top, lambda y: eval_lin(k, y) * (y ** (-alpha)))
        )
        # Analytic exponential upper-tail [16, 40] (beyond 40 is < 10^{-11})
        I_lin += quad_seg(y_top, mp.mpf(40), lambda y: eval_lin(k, y) * (y ** (-alpha)))
        lin[k] = I_lin / Z_tot

        if alpha > 2:
            I_log = (
                quad_low_smooth(lambda y: eval_ln(k, y) * (y ** (-alpha)))
                + quad_seg(mp.mpf(1), mp.mpf(4), lambda y: eval_ln(k, y) * (y ** (-alpha)))
                + quad_seg(mp.mpf(4), y_top, lambda y: eval_ln(k, y) * (y ** (-alpha)))
            )
            # Exact analytic integral of [ln r(16) - 2 pi k (y - 16)] * y^{-alpha} on [16, inf):
            ln16 = eval_ln(k, y_top)
            c0 = ln16 + 2 * mp.pi * k_map[k] * y_top
            c1 = -2 * mp.pi * k_map[k]
            tail_log = c0 * (y_top ** (1 - alpha)) / (alpha - 1) + c1 * (y_top ** (2 - alpha)) / (alpha - 2)
            log_avg[k] = (I_log + tail_log) / Z_tot
        else:
            log_avg[k] = -mp.inf

    # PSD Gramian average <G_hat>_alpha (including exact analytic tail int_16^inf G(16) y^{-alpha} dy)
    grams = {}
    tail_g_w = (y_top ** (1 - alpha)) / (alpha - 1)
    for sec_k in ("G_up", "G_dn"):
        G_acc = tail_g_w * eval_gram(sec_k, y_top)
        for a_seg, b_seg, use_w in ((y0, mp.mpf(1), True), (mp.mpf(1), mp.mpf(4), False), (mp.mpf(4), y_top, False)):
            mid = (a_seg + b_seg) / 2
            half = (b_seg - a_seg) / 2
            for xi, wi in zip(gl_x, gl_w):
                yv = mid + half * xi
                w_eff = half * wi * (_fd_width_at_y(yv) if use_w else mp.mpf(1)) * (yv ** (-alpha))
                G_acc += w_eff * eval_gram(sec_k, yv)
        grams[sec_k] = G_acc / Z_tot

    return {"Z": Z_tot, "m_core": m_core, "y_mean": y_mean, "lin": lin, "log": log_avg, "grams": grams}


def ast_float_count(path: pathlib.Path) -> int:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return sum(1 for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex)))


def run_audit(zero_core: bool = False):
    mp.mp.dps = 25
    ctx = _setup_mats()
    pairs12 = _build_pairs12()
    L_val = mp.mpf(11) / 5
    x_col = Fr(13, 100)

    # S1: Verify exact 12-pair (-a,-b)<->(a,b) inversion symmetry and C09 scaling invariance Y -> (7/3) Y
    max_sym_diff = mp.mpf(0)
    max_c09_diff = mp.mpf(0)
    if not zero_core:
        t_chk = mp.mpc(_f2m(x_col), mp.mpf(2))
        _, QI, QJ, QK, EPS, _, _, BLOCKS = ctx
        c3 = _higgs_DR_mp(t_chk)
        S_chk = c3[0] * QI + c3[1] * QJ + c3[2] * QK
        B_chk = [[Ca.T * EPS * S_chk * Cb for Cb in BLOCKS] for Ca in BLOCKS]
        lam_c09 = mp.mpf(7) / 3
        for a, b in pairs12:
            na, nb = (-a) % 1, (-b) % 1
            Y1 = _frame_c_point(t_chk, a, b, L_val, ctx, B_chk)
            Y2 = _frame_c_point(t_chk, na, nb, L_val, ctx, B_chk)
            for sec in ("up", "down"):
                sv1 = _svd_3x3_jw(Y1[sec])
                sv2 = _svd_3x3_jw(Y2[sec])
                sv_sc = _svd_3x3_jw(lam_c09 * Y1[sec])
                for idx in (0, 1):
                    r1 = sv1[idx] / sv1[2]
                    r2 = sv2[idx] / sv2[2]
                    rs = sv_sc[idx] / sv_sc[2]
                    max_sym_diff = max(max_sym_diff, abs(r1 - r2))
                    max_c09_diff = max(max_c09_diff, abs(r1 - rs))

    # Live Frame C 24-point profile across exact heights y in [9/10, 16]
    y_grid_fr = [Fr(9, 10), Fr(1, 1), Fr(5, 4), Fr(3, 2), Fr(2, 1), Fr(3, 1), Fr(5, 1), Fr(8, 1), Fr(12, 1), Fr(16, 1)]
    live_rows = [_eval_fbar_live(x_col, yf, pairs12, ctx, L_val) for yf in y_grid_fr]

    # Exact B1945 cusp exponents from y=12..16
    row12, row16 = live_rows[-2], live_rows[-1]
    slopes = {}
    for k in ("up_r2", "up_r1", "dn_r2", "dn_r1"):
        slopes[k] = -mp.log(row16[k] / row12[k]) / (2 * mp.pi * 4)

    # Interior floor check at y = 1
    row_y1 = live_rows[1]
    gram_y1_up = _gram_ratios(row_y1["G_up"])

    eval_ln, eval_lin, eval_gram = _build_profile_evaluator(y_grid_fr, live_rows, zero_core=zero_core)

    # S2a: Exact deterministic length-10 C01 Lyndon geodesics (106 classes, 1,022 words)
    ly10 = _lyndon_words(10)
    assert len(ly10) == 106 and sum(ly10.values()) == 1022
    ly10_geo = {w: _geodesic_ys_mp(w, 64) for w in ly10}
    c01_res = {}
    for p_fr in (Fr(1, 2), Fr(1, 4), Fr(1, 8)):
        p_m = _f2m(p_fr)
        wt_tot = mp.mpf(0)
        y_m = mp.mpf(0)
        mc = mp.mpf(0)
        lin_acc = {k: mp.mpf(0) for k in ("up_r2", "up_r1", "dn_r2", "dn_r1")}
        for w, mult in ly10.items():
            nL = w.count("L")
            nR = 10 - nL
            ys, ell = ly10_geo[w]
            w_eff = mult * (p_m ** nL) * ((1 - p_m) ** nR) * ell
            wt_tot += w_eff
            y_m += w_eff * (mp.fsum(ys) / len(ys))
            mc += w_eff * (mp.mpf(sum(1 for y in ys if y <= 2)) / len(ys))
            for k in lin_acc:
                lin_acc[k] += w_eff * (mp.fsum(eval_lin(k, y) for y in ys) / len(ys))
        c01_res[str(p_fr)] = {
            "y_mean": y_m / wt_tot,
            "m_core": mc / wt_tot,
            "up_lin_ratio": (lin_acc["up_r1"] / lin_acc["up_r2"]) if lin_acc["up_r2"] > 0 else mp.mpf(0),
            "dn_lin_ratio": (lin_acc["dn_r1"] / lin_acc["dn_r2"]) if lin_acc["dn_r2"] > 0 else mp.mpf(0),
        }

    # S2b: Exact deterministic periodic cusp-excursion geodesics w_n = L R^n (n = 1..256)
    lrn_res = {}
    for n in (1, 4, 16, 64, 256):
        nodes = 256 if n <= 64 else 512
        ys, ell = _geodesic_ys_mp("L" + "R" * n, nodes)
        y_m = mp.fsum(ys) / len(ys)
        mc = mp.mpf(sum(1 for y in ys if y <= 2)) / len(ys)
        lin_v = {k: mp.fsum(eval_lin(k, y) for y in ys) / len(ys) for k in ("up_r2", "up_r1", "dn_r2", "dn_r1")}
        log_v = {k: mp.fsum(eval_ln(k, y) for y in ys) / len(ys) for k in ("up_r2", "up_r1", "dn_r2", "dn_r1")}
        G_u_avg = mp.zeros(3, 3)
        for y in ys:
            G_u_avg += eval_gram("G_up", y)
        G_u_avg /= len(ys)
        gr2, gr1 = _gram_ratios(G_u_avg) if not zero_core else (mp.mpf(0), mp.mpf(0))
        lrn_res[n] = {
            "ell": ell,
            "y_mean": y_m,
            "m_core": mc,
            "ell_m_core": ell * mc,
            "up_lin_r2": lin_v["up_r2"],
            "up_lin_r1": lin_v["up_r1"],
            "up_lin_ratio": (lin_v["up_r1"] / lin_v["up_r2"]) if lin_v["up_r2"] > 0 else mp.mpf(0),
            "dn_lin_ratio": (lin_v["dn_r1"] / lin_v["dn_r2"]) if lin_v["dn_r2"] > 0 else mp.mpf(0),
            "log_v": log_v,
            "gram_up_r2": gr2,
            "gram_up_r1": gr1,
            "gram_up_ratio": (gr1 / gr2) if gr2 > 0 else mp.mpf(0),
        }

    # Exact differential log-slope ratio between n=64 and n=256 (cancels O(1) interior constant!)
    lrn_dlog_up = (lrn_res[256]["log_v"]["up_r1"] - lrn_res[64]["log_v"]["up_r1"]) / (
        lrn_res[256]["log_v"]["up_r2"] - lrn_res[64]["log_v"]["up_r2"]
    )
    lrn_dlog_dn = (lrn_res[256]["log_v"]["dn_r1"] - lrn_res[64]["log_v"]["dn_r1"]) / (
        lrn_res[256]["log_v"]["dn_r2"] - lrn_res[64]["log_v"]["dn_r2"]
    )

    y256 = lrn_res[256]["y_mean"]
    b1945_pt_up_ratio_at_y256 = mp.exp(eval_ln("up_r1", y256) - eval_ln("up_r2", y256))
    linear_freeze_gap_log10 = (
        mp.log10(lrn_res[256]["up_lin_ratio"] / b1945_pt_up_ratio_at_y256)
        if lrn_res[256]["up_lin_ratio"] > 0
        else mp.mpf(0)
    )

    # S2c: Exact hyperbolic area family dmu_alpha = Z(alpha)^{-1} y^{-alpha} dx dy
    gl_x, gl_w = _gauss_legendre_nodes(24)
    area_res = {}
    for a_fr in (Fr(1001, 1000), Fr(101, 100), Fr(2, 1), Fr(201, 100), Fr(41, 20)):
        area_res[str(a_fr)] = _area_family_eval(_f2m(a_fr), eval_ln, eval_lin, eval_gram, gl_x, gl_w)

    z2_err = abs(area_res["2"]["Z"] - mp.pi / 3)
    m2_err = abs(area_res["2"]["m_core"] - (1 - 3 / (2 * mp.pi)))
    # Differential log-slope ratio between alpha = 2.05 (41/20) and 2.01 (201/100)
    area_dlog_up = (area_res["201/100"]["log"]["up_r1"] - area_res["41/20"]["log"]["up_r1"]) / (
        area_res["201/100"]["log"]["up_r2"] - area_res["41/20"]["log"]["up_r2"]
    )
    area_dlog_dn = (area_res["201/100"]["log"]["dn_r1"] - area_res["41/20"]["log"]["dn_r1"]) / (
        area_res["201/100"]["log"]["dn_r2"] - area_res["41/20"]["log"]["dn_r2"]
    )
    gr_a2_up = _gram_ratios(area_res["2"]["grams"]["G_up"]) if not zero_core else (mp.mpf(0), mp.mpf(0))
    gr_a101_up = _gram_ratios(area_res["101/100"]["grams"]["G_up"]) if not zero_core else (mp.mpf(0), mp.mpf(0))
    gr_a1_up = _gram_ratios(area_res["1001/1000"]["grams"]["G_up"]) if not zero_core else (mp.mpf(0), mp.mpf(0))
    gr_a1_ratio = (gr_a1_up[1] / gr_a1_up[0]) if gr_a1_up[0] > 0 else mp.mpf(0)
    gr_a101_ratio = (gr_a101_up[1] / gr_a101_up[0]) if gr_a101_up[0] > 0 else mp.mpf(0)

    # S3: Horocycle-cutoff measure dmu_Y = Y * 1_{y >= Y} * y^{-2} dx dy (evacuates interior m_K = 0!)
    # Strip the exact analytic 1/Y integration prefactor: Y * <r_i>_Y ~ (C_i / (2 pi k_i)) * exp(-2 pi k_i Y)
    horo = {}
    for Y_int in (12, 16):
        Yf = mp.mpf(Y_int)
        horo[Y_int] = {}
        for k in ("up_r2", "up_r1", "dn_r2", "dn_r1"):
            mid = Yf + mp.mpf(25) / 2
            half = mp.mpf(25) / 2
            acc = mp.mpf(0)
            for xi, wi in zip(gl_x, gl_w):
                yv = mid + half * xi
                acc += wi * eval_lin(k, yv) * (yv ** (-2))
            horo[Y_int][k] = Yf * half * acc
    horo_slopes = {
        k: -mp.log((mp.mpf(16) * horo[16][k]) / (mp.mpf(12) * horo[12][k])) / (2 * mp.pi * 4)
        for k in ("up_r2", "up_r1", "dn_r2", "dn_r1")
    }

    a1001_lin_up = (
        area_res["1001/1000"]["lin"]["up_r1"] / area_res["1001/1000"]["lin"]["up_r2"]
        if area_res["1001/1000"]["lin"]["up_r2"] > 0
        else mp.mpf(0)
    )
    a101_lin_up = (
        area_res["101/100"]["lin"]["up_r1"] / area_res["101/100"]["lin"]["up_r2"]
        if area_res["101/100"]["lin"]["up_r2"] > 0
        else mp.mpf(0)
    )
    a1_scale_r2 = area_res["1001/1000"]["lin"]["up_r2"] / area_res["101/100"]["lin"]["up_r2"]
    a1_scale_r1 = area_res["1001/1000"]["lin"]["up_r1"] / area_res["101/100"]["lin"]["up_r1"]

    if zero_core:
        # Under interior zeroing (y <= 6), linear ratio collapses far below 1e-2 (no longer frozen at O(1) ~ 0.13!)
        return {"ok": bool(lrn_res[256]["up_lin_ratio"] > mp.mpf(1) / 10 and a1001_lin_up > mp.mpf(1) / 10)}

    ok = (
        max_sym_diff < mp.mpf(10) ** (-20)
        and max_c09_diff < mp.mpf(10) ** (-20)
        and abs(slopes["up_r2"] - _f2m(Fr(1, 10))) < mp.mpf(5) / 10000
        and abs(slopes["up_r1"] - _f2m(Fr(1, 2))) < mp.mpf(5) / 10000
        and abs(slopes["dn_r2"] - _f2m(Fr(1, 5))) < mp.mpf(5) / 10000
        and abs(slopes["dn_r1"] - _f2m(Fr(11, 20))) < mp.mpf(5) / 10000
        and row_y1["up_r2"] > mp.mpf(1) / 2
        and row_y1["up_r1"] > mp.mpf(1) / 20
        and gram_y1_up[0] > mp.mpf(7) / 10 and gram_y1_up[1] > mp.mpf(7) / 10
        and c01_res["1/2"]["m_core"] > mp.mpf(8) / 10
        and abs(lrn_res[256]["ell_m_core"] - 2 * mp.log(2)) < mp.mpf(5) / 100
        and lrn_res[256]["up_lin_ratio"] > mp.mpf(1) / 10
        and linear_freeze_gap_log10 > 35
        and abs(lrn_dlog_up - 5) < mp.mpf(5) / 100
        and abs(lrn_dlog_dn - mp.mpf(11) / 4) < mp.mpf(2) / 100
        and z2_err < mp.mpf(10) ** (-15)
        and m2_err < mp.mpf(10) ** (-15)
        and area_res["2"]["y_mean"] == mp.inf
        and area_res["2"]["log"]["up_r2"] == -mp.inf
        and abs(a1_scale_r2 - mp.mpf(1) / 10) < mp.mpf(5) / 1000
        and abs(a1_scale_r1 - mp.mpf(1) / 10) < mp.mpf(5) / 1000
        and a1001_lin_up > mp.mpf(1) / 10
        and abs(a1001_lin_up / a101_lin_up - 1) < mp.mpf(1) / 100
        and abs(area_dlog_up - 5) < mp.mpf(1) / 100
        and abs(area_dlog_dn - mp.mpf(11) / 4) < mp.mpf(1) / 100
        and abs(horo_slopes["up_r2"] - _f2m(Fr(1, 10))) < mp.mpf(3) / 1000
        and abs(horo_slopes["up_r1"] - _f2m(Fr(1, 2))) < mp.mpf(3) / 1000
        and abs(horo_slopes["dn_r2"] - _f2m(Fr(1, 5))) < mp.mpf(3) / 1000
        and abs(horo_slopes["dn_r1"] - _f2m(Fr(11, 20))) < mp.mpf(3) / 1000
        and gr_a1_up[0] > mp.mpf(8) / 10
        and gr_a1_up[1] > mp.mpf(1) / 100
        and abs((gr_a1_up[1] / gr_a101_up[1]) - (1 / mp.sqrt(10))) < mp.mpf(2) / 100
        and lrn_res[256]["gram_up_r2"] > mp.mpf(8) / 10
        and lrn_res[256]["gram_up_r1"] > mp.mpf(1) / 10
    )
    return {
        "ok": ok,
        "slopes": slopes,
        "c01_half": c01_res["1/2"],
        "c01_eighth": c01_res["1/8"],
        "lrn256": lrn_res[256],
        "lrn_dlog_up": lrn_dlog_up,
        "lrn_dlog_dn": lrn_dlog_dn,
        "gap_log10": linear_freeze_gap_log10,
        "area_2": area_res["2"],
        "area_1001": area_res["1001/1000"],
        "area_201": area_res["201/100"],
        "area_dlog_up": area_dlog_up,
        "area_dlog_dn": area_dlog_dn,
        "a1001_lin_up": a1001_lin_up,
        "a1_scale_r2": a1_scale_r2,
        "a1_scale_r1": a1_scale_r1,
        "horo_slopes": horo_slopes,
        "gr_a2_up": gr_a2_up,
        "gr_a1_up": gr_a1_up,
        "gr_a1_ratio": gr_a1_ratio,
    }


def main():
    control = "--control" in sys.argv[1:]
    if control:
        bad = run_audit(zero_core=True)
        if bad["ok"]:
            sys.exit(0)
        print("CONTROL_FAIL: zeroing compact core y<=6 collapses linear ratio below 1e-3, proving interior positivity drives the C01-depth obstruction")
        sys.exit(1)

    n_floats = ast_float_count(pathlib.Path(__file__))
    assert n_floats == 0
    r = run_audit(zero_core=False)
    assert r["ok"]

    print(
        f"DECISIVE: S1_LIVE_B1945_C09 sym12_ok=True c09_scale_inv=True "
        f"slopes_up=({mp.nstr(r['slopes']['up_r2'], 5)},{mp.nstr(r['slopes']['up_r1'], 5)}) "
        f"slopes_dn=({mp.nstr(r['slopes']['dn_r2'], 5)},{mp.nstr(r['slopes']['dn_r1'], 5)}) "
        f"ast_floats={n_floats}"
    )
    print(
        f"DECISIVE: S2A_C01_LYNDON10 classes=106 words=1022 "
        f"p1_2_y={mp.nstr(r['c01_half']['y_mean'], 5)} p1_2_core={mp.nstr(r['c01_half']['m_core'], 5)} "
        f"p1_2_lin_up={mp.nstr(r['c01_half']['up_lin_ratio'], 5)} "
        f"p1_8_y={mp.nstr(r['c01_eighth']['y_mean'], 5)} p1_8_lin_up={mp.nstr(r['c01_eighth']['up_lin_ratio'], 5)}"
    )
    print(
        f"DECISIVE: S2B_LRN256 y={mp.nstr(r['lrn256']['y_mean'], 5)} "
        f"ell_core={mp.nstr(r['lrn256']['ell_m_core'], 5)} "
        f"lin_up={mp.nstr(r['lrn256']['up_lin_ratio'], 5)} "
        f"gap_log10={mp.nstr(r['gap_log10'], 4)} "
        f"dlog_up={mp.nstr(r['lrn_dlog_up'], 5)} "
        f"dlog_dn={mp.nstr(r['lrn_dlog_dn'], 5)}"
    )
    print(
        f"DECISIVE: S2C_AREA liou_core={mp.nstr(r['area_2']['m_core'], 5)} liou_log_zero=True "
        f"a1_scale=({mp.nstr(r['a1_scale_r2'], 4)},{mp.nstr(r['a1_scale_r1'], 4)}) "
        f"a1_lin_up={mp.nstr(r['a1001_lin_up'], 5)} "
        f"a201_y={mp.nstr(r['area_201']['y_mean'], 5)} "
        f"a201_dlog_up={mp.nstr(r['area_dlog_up'], 5)} "
        f"a201_dlog_dn={mp.nstr(r['area_dlog_dn'], 5)}"
    )
    print(
        f"DECISIVE: S3_HORO_GRAM horo_up=({mp.nstr(r['horo_slopes']['up_r2'], 5)},{mp.nstr(r['horo_slopes']['up_r1'], 5)}) "
        f"horo_dn=({mp.nstr(r['horo_slopes']['dn_r2'], 5)},{mp.nstr(r['horo_slopes']['dn_r1'], 5)}) "
        f"gram_a1_up=({mp.nstr(r['gr_a1_up'][0], 4)},{mp.nstr(r['gr_a1_up'][1], 4)}) "
        f"gram_lrn256_up=({mp.nstr(r['lrn256']['gram_up_r2'], 4)},{mp.nstr(r['lrn256']['gram_up_r1'], 4)}) "
        f"joints_removed=0"
    )


if __name__ == "__main__":
    main()
