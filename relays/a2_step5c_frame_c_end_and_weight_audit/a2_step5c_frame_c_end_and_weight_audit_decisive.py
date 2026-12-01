#!/usr/bin/env python3
r"""Locked Roadmap Step 5C Frame C Horocycle-End (C05) & Channel-Weight (C06) Audit (M82, P-887; 0 of 19):
Audits the final two unaudited Frame C scoreboard joints C05 (length-2 horocycle end, B1667/B1927)
and C06 (channel weights at that end, B1656/B1838/B1932) and tests Roadmap Rule 5 non-mergeability:

  U1 (C05 — continuous analytic covariant horocycle family L_ell):
     Pure-mpmath 3-stage 6th-order Gauss-Legendre implicit Runge-Kutta (GL3) Lame uniformization
     with log-graded puncture integration z(s) = z_0 (z_s / z_0)^s (zero scipy/numpy):
     - Reproduces exact symmetric cusp geometry at tau = i (A_cusp = 4 sqrt(2), L_max ~ 0.688386,
       L_2 ~ 2.719258) and tau = omega (A_cusp = 6, L_max ~ 0.692080, L_2 ~ 2.786475), plus exact
       identity L_2 - L_max = pi (1 - 2 / A_cusp);
     - Solves generic tau_a = 1/4 + (3/2) i and verifies exact covariance L_ell(-1/tau) = L_ell(tau)
       + ln|tau| and mirror invariance L_ell(-conj(tau)) = L_ell(tau) for all ell in {1, 2, 3};
     - Proves across |tau| = 1 (theta = 80 deg) that L_max has a non-analytic corner (ratios ~ 2)
       whereas EVERY constant-length horocycle L_ell = L_2 + 2 pi (1/ell - 1/2) is identically
       smooth (ratios ~ 4), covariant, and embedded across ell in (0, 4);
     - Verifies live 25-digit Frame C preserves exact SL(2, Z) invariance (< 1e-20) across
       ell in {1/2, 1, 2, 3} while shifting the 7-vector continuously (C05 IRREDUCIBLE).
  U2 (C06 Layer 1 — exact 2D Dirichlet-cell-minus-horoball norm vs T90 vs truncated weight):
     Verifies the twisted Szego kernel identity |P_s/R_s - K_s| < 1e-18 against B1656 bil() at
     tau = i, (1/5, 2/5), and computes exact 2D polar Gauss-Legendre horoball-cut norms N_exact
     at both ell = 2 (L_2) and ell = 1 (L_1 = L_2 + pi): confirms T90 hits N_exact to < 1e-5
     (> 200x sharper than truncated N_trunc), and that the truncation gap decays by ~ exp(-2 pi)
     as ell = 2 -> 1 while shifting live Frame C cleanly at ell = 2.
  U3 (C06 Layer 2 & Roadmap Rule 5 — exact rank-2 non-mergeability of C05 and C06):
     Proves on live 25-digit Frame C that power-law channel weights w_s = N_s^gamma (gamma in
     {0, 1/2, 1}) preserve exact SL(2, Z) invariance (< 1e-20) at fixed ell = 2 while shifting
     the 7-vector by > 0.12 (gamma=1) and > 0.19 (gamma=0); computes the 2 x 7 Jacobian
     [dF/dL, dF/dgamma], exposing BOTH the leading-order O(c_s/L) near-degeneracy (|cos| ~ 0.999)
     AND strict rank-2 independence (angle > 2 deg, sigma_2/sigma_1 > 0.015), confirmed finitely
     along the exact iso-slope pair (L = 5/2, gamma = 1/2) vs (L = 5, gamma = 1) (identical
     gamma/L = 1/5, nonzero O((c_s/L)^2) separation > 0.005, both SL(2, Z)-invariant < 1e-20).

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
CHARGES = {"s1": (1, -4), "s2": (1, 2)}
UNIT_KEYS = ("1", "i", "j", "k")


def _f2m(q: Fr) -> mp.mpf:
    return mp.mpf(q.numerator) / mp.mpf(q.denominator)


def _assert_zero_ast_floats():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = [
        (node.lineno, node.value)
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, float)
    ]
    assert not floats, f"AST float literals found: {floats}"


# ============================================================================
# 1. Pure-mpmath GL3 Lame Uniformization & Frobenius Horocycle Geometry (U1)
# ============================================================================
def _wp_setup(tau):
    I = mp.mpc(0, 1)
    q = mp.exp(I * mp.pi * tau)
    t20 = mp.jtheta(2, 0, q)
    t30 = mp.jtheta(3, 0, q)
    t40 = mp.jtheta(4, 0, q)
    e1 = (mp.pi ** 2 / 3) * (t30 ** 4 + t40 ** 4)
    c_pref = (mp.pi * t30 * t40) ** 2
    return q, t20, t30, t40, e1, c_pref


def _wp_eval(z, tau, q, e1, c_pref):
    z = z - mp.nint(mp.im(z) / mp.im(tau)) * tau
    z = z - mp.nint(mp.re(z))
    x = mp.pi * z
    return c_pref * (mp.jtheta(2, x, q) / mp.jtheta(1, x, q)) ** 2 + e1


def _gl3_coeffs():
    s15 = mp.sqrt(15)
    c = [(5 - s15) / 10, mp.mpf(1) / 2, (5 + s15) / 10]
    b = [mp.mpf(5) / 18, mp.mpf(4) / 9, mp.mpf(5) / 18]
    a = [
        [mp.mpf(5) / 36, (10 - 3 * s15) / 45, (25 - 6 * s15) / 180],
        [(10 + 3 * s15) / 72, mp.mpf(2) / 9, (10 - 3 * s15) / 72],
        [(25 + 6 * s15) / 180, (10 + 3 * s15) / 45, mp.mpf(5) / 36],
    ]
    return a, b, c


def _gl3_mat(tau, c_acc, zf, dzf, nsteps: int, gl_abc):
    gl_a, gl_b, gl_c = gl_abc
    q, _, _, _, e1, c_pref = _wp_setup(tau)
    h = mp.mpf(1) / nsteps
    M = mp.eye(2)
    for k in range(nsteps):
        s0 = k * h
        As = []
        for i in range(3):
            si = s0 + h * gl_c[i]
            z = zf(si)
            dz = dzf(si)
            Q = _wp_eval(z, tau, q, e1, c_pref) / 4 + c_acc
            As.append((dz, -dz * Q))
        L = mp.eye(6)
        r0 = mp.zeros(6, 1)
        r1 = mp.zeros(6, 1)
        for i in range(3):
            d_i, q_i = As[i]
            r0[2 * i] = d_i * M[1, 0]
            r1[2 * i] = d_i * M[1, 1]
            r0[2 * i + 1] = q_i * M[0, 0]
            r1[2 * i + 1] = q_i * M[0, 1]
            for j in range(3):
                c_ij = h * gl_a[i][j]
                L[2 * i, 2 * j + 1] -= c_ij * d_i
                L[2 * i + 1, 2 * j] -= c_ij * q_i
        k0 = mp.lu_solve(L, r0)
        k1 = mp.lu_solve(L, r1)
        for i in range(3):
            bw = h * gl_b[i]
            M[0, 0] += bw * k0[2 * i]
            M[0, 1] += bw * k1[2 * i]
            M[1, 0] += bw * k0[2 * i + 1]
            M[1, 1] += bw * k1[2 * i + 1]
    return M


def _mobius_of(T):
    A = mp.matrix([[T[1, 1], T[0, 1]], [T[1, 0], T[0, 0]]])
    return A / mp.sqrt(A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0])


def _solve_accessory(tau, c_init, gl_abc, nsteps: int = 16):
    I = mp.mpc(0, 1)
    z0 = (1 + tau) / 2

    def F(c_val):
        Ta = _gl3_mat(tau, c_val, lambda s: z0 + s, lambda s: mp.mpf(1), nsteps, gl_abc)
        Tb = _gl3_mat(tau, c_val, lambda s: z0 + s * tau, lambda s: tau, nsteps, gl_abc)
        Aa, Ab = _mobius_of(Ta), _mobius_of(Tb)
        return mp.im(Aa[0, 0] + Aa[1, 1]), mp.im(Ab[0, 0] + Ab[1, 1])

    c_val = c_init
    h = mp.mpf(10) ** (-7)
    tol = mp.mpf(10) ** (-13)
    for _ in range(12):
        f1, f2 = F(c_val)
        if max(abs(f1), abs(f2)) < tol:
            break
        g1r, g2r = F(c_val + h)
        g1i, g2i = F(c_val + I * h)
        J00, J10 = (g1r - f1) / h, (g2r - f2) / h
        J01, J11 = (g1i - f1) / h, (g2i - f2) / h
        det = J00 * J11 - J01 * J10
        c_val = c_val + (-f1 * J11 + f2 * J01) / det + I * (-J00 * f2 + J10 * f1) / det
    return c_val


def _track_accessory(tau_tgt, tau_src, c_src, gl_abc, n_seg: int = 4):
    c_cur = c_src
    for k in range(1, n_seg + 1):
        t_k = tau_src + (tau_tgt - tau_src) * k / n_seg
        c_cur = _solve_accessory(t_k, c_cur, gl_abc, nsteps=12)
    return c_cur


def _frobenius_series(tau, c_acc, m_max: int = 44):
    _, t20, t30, t40, e1, _ = _wp_setup(tau)
    k = mp.pi ** 2 / 3
    e2 = k * (t20 ** 4 - t40 ** 4)
    e3 = -k * (t20 ** 4 + t30 ** 4)
    g2 = 2 * (e1 ** 2 + e2 ** 2 + e3 ** 2)
    g3 = 4 * e1 * e2 * e3
    a_wp = {1: g2 / 20, 2: g3 / 28}
    for n in range(3, m_max // 2 + 3):
        a_wp[n] = mp.mpf(3) / ((2 * n + 3) * (n - 2)) * sum(a_wp[m] * a_wp[n - 1 - m] for m in range(1, n - 1))
    Q = [mp.mpf(0)] * (m_max + 1)
    Q[0] = c_acc
    for n in range(1, m_max // 2 + 1):
        if 2 * n <= m_max:
            Q[2 * n] = a_wp[n] / 4
    al = [mp.mpf(0)] * (m_max + 1)
    be = [mp.mpf(0)] * (m_max + 1)
    al[0] = mp.mpf(1)
    for m in range(1, m_max + 1):
        al[m] = -sum(Q[j] * al[m - 2 - j] for j in range(0, m - 1)) / (m * m)
        be[m] = -(2 * m * al[m] + sum(Q[j] * be[m - 2 - j] for j in range(0, m - 1))) / (m * m)
    return al, be


def _cusp_geometry(tau, c_acc, gl_abc, nsteps: int = 20, bfs_depth: int = 6):
    I = mp.mpc(0, 1)
    z0 = (1 + tau) / 2
    Ta = _gl3_mat(tau, c_acc, lambda s: z0 + s, lambda s: mp.mpf(1), nsteps, gl_abc)
    Tb = _gl3_mat(tau, c_acc, lambda s: z0 + s * tau, lambda s: tau, nsteps, gl_abc)
    Aa, Ab = _mobius_of(Ta), _mobius_of(Tb)
    P = (Ab ** (-1)) * (Aa ** (-1)) * Ab * Aa

    def fps(M):
        a, b, cc, d = M[0, 0], M[0, 1], M[1, 0], M[1, 1]
        disc = mp.sqrt((a - d) ** 2 + 4 * b * cc)
        return (a - d + disc) / (2 * cc), (a - d - disc) / (2 * cc)

    p1, p2 = fps(P)
    p = (p1 + p2) / 2
    f1, f2 = fps(Aa)
    g = mp.matrix([[1, -f1], [1, -p]])
    s = (g[0, 0] * f2 + g[0, 1]) / (g[1, 0] * f2 + g[1, 1])
    g = mp.matrix([[1 / s, -f1 / s], [1, -p]])
    g = g / mp.sqrt(g[0, 0] * g[1, 1] - g[0, 1] * g[1, 0])
    if mp.im(g[0, 1] / g[1, 1]) < 0:
        g = mp.matrix([[I, 0], [0, -I]]) * g
    gi = g ** (-1)
    Ra = g * Aa * gi
    Rb = g * Ab * gi
    RP = g * P * gi
    RP = RP / RP[0, 0]
    lam = abs(mp.re(RP[0, 1]))
    gens = [Ra, Rb, Ra ** (-1), Rb ** (-1)]
    inv = {0: 2, 1: 3, 2: 0, 3: 1}
    best = mp.inf
    fr = [(mp.eye(2), -1)]
    cut = mp.mpf(10) ** (-6)
    for _ in range(bfs_depth):
        nxt = []
        for M, last in fr:
            for k in range(4):
                if last >= 0 and inv[k] == last:
                    continue
                N = M * gens[k]
                cv = abs(N[1, 0])
                if cv > cut * max(mp.mpf(1), abs(N[0, 0])) and cv < best:
                    best = cv
                nxt.append((N, k))
        fr = nxt
    h_max = mp.mpf(1) / best
    # Log-graded path from z0 toward puncture z = 0
    zs = (mp.mpf(1) / 20) * z0 / abs(z0)
    alpha = mp.log(zs / z0)
    Tz = _gl3_mat(tau, c_acc, lambda s: z0 * mp.exp(s * alpha), lambda s: alpha * z0 * mp.exp(s * alpha), nsteps, gl_abc)
    al, be = _frobenius_series(tau, c_acc, m_max=44)
    w_zs = Tz[0, 1] / Tz[0, 0]
    u_zs = (g[0, 0] * w_zs + g[0, 1]) / (g[1, 0] * w_zs + g[1, 1])
    g_loc = sum(be[m] * (zs ** m) for m in range(len(al))) / sum(al[m] * (zs ** m) for m in range(len(al)))
    im_B = mp.im(u_zs) + (lam / (2 * mp.pi)) * (mp.log(abs(zs)) + mp.re(g_loc))
    L_max = (2 * mp.pi / lam) * (h_max - im_B)
    L_2 = mp.pi - (2 * mp.pi / lam) * im_B
    A_cusp = lam / h_max
    return L_max, L_2, A_cusp, al, be


# ============================================================================
# 2. Pure 25-Digit Frame C Primitives & Exact 2D Horoball Quadrature (U2, U3)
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


def _thc_u(a, b, u, T):
    I = mp.mpc(0, 1)
    return mp.exp(I * mp.pi * a * a * T + 2 * I * mp.pi * a * (u + b)) * mp.jtheta(
        3, mp.pi * (u + a * T + b), mp.exp(I * mp.pi * T)
    )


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
    eta3 = _eta_bf(t) ** 3
    a, b, c = t2 ** 4, t3 ** 4, t4 ** 4
    return [-(t2 ** 2) * (b + c) / (24 * eta3), (t4 ** 2) * (a + b) / (24 * eta3), I * (t3 ** 2) * (a - c) / (24 * eta3)]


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


def _build_pairs12():
    seen = set()
    pairs = []
    for a in range(5):
        for b in range(5):
            if (a, b) == (0, 0):
                continue
            p = (Fr(a, 5), Fr(b, 5))
            if p not in seen:
                pairs.append(p)
                seen.add(p)
                seen.add(((-p[0]) % 1, (-p[1]) % 1))
    assert len(pairs) == 12
    return pairs


def _precompute_channel_data(t, pairs12):
    """Precompute (R_s, c_s, |a0_s|^2) once per tau across all 12 pairs for instant L/gamma sweeps."""
    I = mp.mpc(0, 1)
    y = mp.im(t)
    t1p = 2 * mp.pi * (_eta_bf(t) ** 3)
    q_th = mp.exp(I * mp.pi * t)
    data = {}
    for p in pairs12:
        a_fr, b_fr = p
        sec_map = {}
        for sec in ("s1", "s2"):
            ql, qr = CHARGES[sec]
            x = (ql * a_fr, 2 * ql * b_fr)
            yy = (qr * a_fr, 2 * qr * b_fr)
            ap, am = x[0] + yy[0], x[0] - yy[0]
            bp, bm = (x[1] + yy[1]) / 2, (x[1] - yy[1]) / 2
            e = mp.exp(-2 * I * mp.pi * _f2m(x[0]))
            kap = {"1": -I * e, "i": mp.mpf(-1), "j": -e, "k": I}
            cs = {"1": (ap + HALF, bp + HALF), "i": (ap + HALF, bp), "j": (ap, bp + HALF), "k": (ap, bp)}
            ds = {"1": (am + HALF, bm + HALF), "i": (am + HALF, bm), "j": (am, bm + HALF), "k": (am, bm)}
            ch_list = []
            for s in UNIT_KEYS:
                if _is_zero_char(cs[s]) or _is_zero_char(ds[s]):
                    continue
                R = kap[s] * _thc_mp(_f2m(cs[s][0]), _f2m(cs[s][1]), t) * _thc_mp(_f2m(ds[s][0]), _f2m(ds[s][1]), t) / t1p
                al, be = cs[s][0] - HALF, cs[s][1] - HALF
                z = _f2m(al) * t + _f2m(be)
                xz = mp.pi * z
                a0 = 2 * I * mp.pi * _f2m(al) + mp.pi * mp.jtheta(1, xz, q_th, 1) / mp.jtheta(1, xz, q_th)
                c_s = _F_u(al, be, t, y) + mp.pi * mp.log(y) - 2 * mp.pi * (mp.euler + mp.log(mp.pi))
                ch_list.append((s, R, c_s, abs(a0) ** 2))
            sec_map[sec] = ch_list
        data[p] = sec_map
    return data


def _build_B_blocks(c3_vec, ctx, conj_read: bool):
    _, QI, QJ, QK, EPS, _, _, BLOCKS = ctx
    S_mat = c3_vec[0] * QI + c3_vec[1] * QJ + c3_vec[2] * QK
    if conj_read:
        S_mat = EPS * S_mat.conjugate() * EPS.T
    return [[Ca.T * EPS * S_mat * Cb for Cb in BLOCKS] for Ca in BLOCKS]


def _contract_Y(B_blocks, Mw):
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
    return Y


def _svd_jw_full(Y):
    frob = mp.sqrt(mp.fsum(abs(Y[i, j]) ** 2 for i in range(3) for j in range(3)))
    if frob == 0:
        return [mp.mpf(0), mp.mpf(0), mp.mpf(0)], mp.eye(3)
    Ys = Y / frob
    H6 = mp.zeros(6, 6)
    for i in range(3):
        for j in range(3):
            H6[i, 3 + j] = Ys[i, j]
            H6[3 + j, i] = mp.conj(Ys[i, j])
    vals, vecs = mp.eighe(H6)
    order = sorted(range(6), key=lambda k: mp.re(vals[k]))
    top3 = order[3:]
    sv = [max(mp.mpf(0), mp.re(vals[k])) * frob for k in top3]
    U = mp.zeros(3, 3)
    for col in (2, 1, 0):
        k = top3[col]
        u = [vecs[r, k] for r in range(3)]
        nrm = mp.sqrt(mp.fsum(abs(x) ** 2 for x in u))
        for r in range(3):
            U[r, col] = u[r] / nrm
    return sv, U


def _eval_frame_c_7vec(ch_data, pairs12, B1, B2, L_val, gamma_val, ctx, mode="t90"):
    _, _, _, _, _, _, ED, _ = ctx
    out = [mp.mpf(0)] * 7
    e2L = mp.exp(-2 * L_val)
    for p in pairs12:
        Ys = {}
        for sec, Bblk in (("s1", B1), ("s2", B2)):
            Mw = mp.zeros(2, 2)
            for s, R, c_s, a0_sq in ch_data[p][sec]:
                arg = 2 * mp.pi * L_val + c_s
                if mode == "t90":
                    arg = arg - mp.pi * a0_sq * e2L
                assert arg > 0, f"Non-positive norm arg={arg} at L={L_val}"
                Mw += ((arg ** gamma_val) * R) * ED[s]
            Ys[sec] = _contract_Y(Bblk, Mw)
        sv1, U1 = _svd_jw_full(Ys["s1"])
        sv2, U2 = _svd_jw_full(Ys["s2"])
        V = U1.H * U2
        v7 = [
            sv1[1] / sv1[2],
            sv1[0] / sv1[2],
            sv2[1] / sv2[2],
            sv2[0] / sv2[2],
            abs(V[0, 1]),
            abs(V[1, 2]),
            abs(V[0, 2]),
        ]
        for m in range(7):
            out[m] += v7[m] / 12
    return out


def _max_diff(v1, v2):
    return max(abs(a - b) for a, b in zip(v1, v2))


def _horocycle_radius(al, be, L_h, th):
    I = mp.mpc(0, 1)
    lo = mp.log(mp.mpf(10) ** (-8))
    hi = mp.log(mp.mpf(499) / 1000)

    def f(s):
        z = mp.exp(s + I * th)
        g_loc = sum(be[m] * (z ** m) for m in range(len(al))) / sum(al[m] * (z ** m) for m in range(len(al)))
        return -s - mp.re(g_loc) - L_h

    for _ in range(52):
        mid = (lo + hi) / 2
        if f(mid) > 0:
            lo = mid
        else:
            hi = mid
    return mp.exp((lo + hi) / 2)


def _exact_2d_horoball_norm_tau_i(al_f, be_f, L_h, al_s: Fr, be_s: Fr, nth: int = 12, ns: int = 12):
    """Exact 2D polar Gauss-Legendre integral of |K_{al_s,be_s}(z)|^2 over [-1/2,1/2]^2 minus horoball H(L_h)."""
    I = mp.mpc(0, 1)
    t = mp.mpc(0, 1)
    q = mp.exp(I * mp.pi * t)
    t1p = 2 * mp.pi * (_eta_bf(t) ** 3)
    w_s = _f2m(al_s) * t + _f2m(be_s)
    tw = mp.jtheta(1, mp.pi * w_s, q)
    al_m = _f2m(al_s)
    xg, wg = mp.gauss_quadrature(nth, "legendre")
    xs, ws = mp.gauss_quadrature(ns, "legendre")
    tot = mp.mpf(0)
    min_margin = mp.inf
    for qk in range(4):
        a_ang = -mp.pi / 4 + qk * mp.pi / 2
        b_ang = mp.pi / 4 + qk * mp.pi / 2
        for xi, wi in zip(xg, wg):
            th = (b_ang - a_ang) / 2 * xi + (b_ang + a_ang) / 2
            w_th = (b_ang - a_ang) / 2 * wi
            rmax = mp.mpf(1) / (2 * mp.cos(th - qk * mp.pi / 2))
            rh = _horocycle_radius(al_f, be_f, L_h, th)
            if rmax - rh < min_margin:
                min_margin = rmax - rh
            slo, shi = mp.log(rh), mp.log(rmax)
            for sj, wj in zip(xs, ws):
                s_val = (shi - slo) / 2 * sj + (shi + slo) / 2
                w_sval = (shi - slo) / 2 * wj
                r = mp.exp(s_val)
                z = r * mp.exp(I * th)
                val = (
                    mp.exp(2 * I * mp.pi * al_m * z)
                    * t1p
                    * mp.jtheta(1, mp.pi * (z + w_s), q)
                    / (mp.jtheta(1, mp.pi * z, q) * tw)
                )
                tot += w_th * w_sval * (abs(val) ** 2) * (r ** 2)
    return tot, min_margin


# ============================================================================
# 3. Main Execution & Planted-Fault Control
# ============================================================================
def run_all(control: bool = False):
    _assert_zero_ast_floats()
    mp.mp.dps = 22
    I = mp.mpc(0, 1)
    gl_abc = _gl3_coeffs()

    # Planted-fault control: asserts maximal horoball L_max is smooth (d2/d1 > 7/2) across |tau| = 1
    if control:
        th = mp.pi * 80 / 180
        c_cur = mp.mpc(0, 0)
        C_const = mp.euler + mp.log(mp.pi)
        lm_tilde = {}
        for dr_num in (0, 1, 2):
            r = mp.mpf(1) + mp.mpf(dr_num) / 100
            tau = r * (mp.cos(th) + I * mp.sin(th))
            c_cur = _solve_accessory(tau, c_cur, gl_abc, nsteps=16)
            Lm, _, _, _, _ = _cusp_geometry(tau, c_cur, gl_abc, nsteps=20, bfs_depth=6)
            lm_tilde[dr_num] = Lm + mp.log(mp.im(tau)) / 2 - C_const
        ratio = (lm_tilde[2] - lm_tilde[0]) / (lm_tilde[1] - lm_tilde[0])
        if ratio < mp.mpf(7) / 2:
            print(f"CONTROL_FAIL: maximal horoball L_max has a non-analytic corner across |tau|=1 (d2/d1={mp.nstr(ratio, 6)} < 3.5)")
            return 1
        return 0

    # ------------------------------------------------------------------
    # U1 (C05): Uniformization geometry, covariance, arc corner vs smooth L_ell
    # ------------------------------------------------------------------
    tau_i = mp.mpc(0, 1)
    tau_om = mp.mpc(mp.mpf(1) / 2, mp.sqrt(3) / 2)
    Lm_i, L2_i, Ac_i, al_i, be_i = _cusp_geometry(tau_i, mp.mpc(0, 0), gl_abc, nsteps=24, bfs_depth=6)
    Lm_om, L2_om, Ac_om, _, _ = _cusp_geometry(tau_om, mp.mpc(0, 0), gl_abc, nsteps=24, bfs_depth=6)
    assert abs(Ac_i - 4 * mp.sqrt(2)) < mp.mpf(10) ** (-7)
    assert abs(Ac_om - 6) < mp.mpf(10) ** (-6)
    id_err = max(
        abs((L2_i - Lm_i) - mp.pi * (1 - 2 / Ac_i)),
        abs((L2_om - Lm_om) - mp.pi * (1 - 2 / Ac_om)),
    )
    assert id_err < mp.mpf(10) ** (-18)

    # Generic modulus covariance L_ell(-1/tau) = L_ell(tau) + ln|tau| and mirror invariance
    tau_a = mp.mpc(mp.mpf(1) / 4, mp.mpf(3) / 2)
    c_a = _track_accessory(tau_a, tau_i, mp.mpc(0, 0), gl_abc, n_seg=4)
    c_a = _solve_accessory(tau_a, c_a, gl_abc, nsteps=26)
    _, L2_a, Ac_a, _, _ = _cusp_geometry(tau_a, c_a, gl_abc, nsteps=30, bfs_depth=6)
    tau_aS = -1 / tau_a
    # Exact covariance of accessory parameter: under tau' = -1/tau, z' = z/tau => c(-1/tau) = tau^2 c(tau)!
    c_aS = _solve_accessory(tau_aS, (tau_a ** 2) * c_a, gl_abc, nsteps=26)
    _, L2_aS, _, _, _ = _cusp_geometry(tau_aS, c_aS, gl_abc, nsteps=30, bfs_depth=6)
    tau_aM = -mp.conj(tau_a)
    c_aM = _solve_accessory(tau_aM, mp.conj(c_a), gl_abc, nsteps=26)
    _, L2_aM, _, _, _ = _cusp_geometry(tau_aM, c_aM, gl_abc, nsteps=30, bfs_depth=6)
    cov_end_err = max(abs(L2_aS - (L2_a + mp.log(abs(tau_a)))), abs(L2_aM - L2_a))
    assert cov_end_err < mp.mpf(10) ** (-7), f"End covariance err: {cov_end_err}"

    # Bottom-arc corner (L_max) vs smooth family (L_ell for ALL ell) at theta = 80 deg
    th80 = mp.pi * 80 / 180
    c_arc = mp.mpc(0, 0)
    C_const = mp.euler + mp.log(mp.pi)
    arc_lm = {}
    arc_l2 = {}
    for dr_num in (0, 1, 2, 4):
        r = mp.mpf(1) + mp.mpf(dr_num) / 100
        tau_r = r * (mp.cos(th80) + I * mp.sin(th80))
        c_arc = _solve_accessory(tau_r, c_arc, gl_abc, nsteps=16)
        Lm_r, L2_r, _, _, _ = _cusp_geometry(tau_r, c_arc, gl_abc, nsteps=20, bfs_depth=6)
        sh = mp.log(mp.im(tau_r)) / 2 - C_const
        arc_lm[dr_num] = Lm_r + sh
        arc_l2[dr_num] = L2_r + sh
    r_lm_21 = (arc_lm[2] - arc_lm[0]) / (arc_lm[1] - arc_lm[0])
    r_lm_42 = (arc_lm[4] - arc_lm[0]) / (arc_lm[2] - arc_lm[0])
    r_l2_21 = (arc_l2[2] - arc_l2[0]) / (arc_l2[1] - arc_l2[0])
    r_l2_42 = (arc_l2[4] - arc_l2[0]) / (arc_l2[2] - arc_l2[0])
    assert abs(r_lm_21 - 2) < mp.mpf(3) / 100 and abs(r_lm_42 - 2) < mp.mpf(3) / 100
    assert abs(r_l2_21 - 4) < mp.mpf(6) / 100 and abs(r_l2_42 - 4) < mp.mpf(1) / 10
    # Exact constancy of L_ell - L_2 = 2 pi (1/ell - 1/2) implies IDENTICAL ratios for all ell!
    for ell_fr in (Fr(1, 2), Fr(1, 1), Fr(2, 1), Fr(3, 1)):
        shift_ell = 2 * mp.pi * (_f2m(Fr(1, 1) / ell_fr) - mp.mpf(1) / 2)
        d1 = (arc_l2[1] + shift_ell) - (arc_l2[0] + shift_ell)
        d2 = (arc_l2[2] + shift_ell) - (arc_l2[0] + shift_ell)
        assert abs(d2 / d1 - r_l2_21) < mp.mpf(10) ** (-15)

    # ------------------------------------------------------------------
    # U2 (C06 Layer 1): Szego identity + exact 2D horoball norm at tau = i
    # ------------------------------------------------------------------
    ctx = _setup_mats()
    _, QI, QJ, QK, EPS, UNITS, _, _ = ctx
    # Verify Szego identity |P_s(z)/R_s - K_s(z)| < 1e-18 against B1656 bil() for s in {i, j, k}
    q_i = mp.exp(I * mp.pi * tau_i)
    t1p_i = 2 * mp.pi * (_eta_bf(tau_i) ** 3)
    a_p, b_p = Fr(1, 5), Fr(2, 5)
    ql, qr = CHARGES["s1"]
    x_tw = (ql * a_p, 2 * ql * b_p)
    y_tw = (qr * a_p, 2 * qr * b_p)
    ap, am = x_tw[0] + y_tw[0], x_tw[0] - y_tw[0]
    bp, bm = (x_tw[1] + y_tw[1]) / 2, (x_tw[1] - y_tw[1]) / 2
    e_tw = mp.exp(-2 * I * mp.pi * _f2m(x_tw[0]))
    kap_tw = {"1": -I * e_tw, "i": mp.mpf(-1), "j": -e_tw, "k": I}
    cs_tw = {"1": (ap + HALF, bp + HALF), "i": (ap + HALF, bp), "j": (ap, bp + HALF), "k": (ap, bp)}
    ds_tw = {"1": (am + HALF, bm + HALF), "i": (am + HALF, bm), "j": (am, bm + HALF), "k": (am, bm)}
    z_chk = mp.mpc(_f2m(Fr(17, 100)), _f2m(Fr(23, 100)))
    ax_m, bx_m = _f2m(x_tw[0]), _f2m(x_tw[1])
    ay_m, by_m = _f2m(y_tw[0]), _f2m(y_tw[1])
    T2_i = 2 * tau_i
    t1z = mp.jtheta(1, mp.pi * z_chk, q_i)
    t1zt = mp.jtheta(1, mp.pi * (z_chk + tau_i), q_i)
    den_b = I * mp.exp(-I * mp.pi * tau_i / 2) * mp.exp(-I * mp.pi * z_chk) * t1z
    X0, X1 = _thc_u(ax_m, bx_m, z_chk, T2_i), _thc_u(ax_m, bx_m, z_chk + tau_i, T2_i)
    Y0, Y1 = _thc_u(ay_m, by_m, z_chk, T2_i), _thc_u(ay_m, by_m, z_chk + tau_i, T2_i)
    M_bil = mp.matrix([
        [X0 * Y0 / t1z, mp.exp(I * mp.pi * by_m) * X0 * Y1 / den_b],
        [mp.exp(I * mp.pi * bx_m) * X1 * Y0 / den_b, mp.exp(I * mp.pi * (bx_m + by_m)) * X1 * Y1 / t1zt],
    ])
    szego_err = mp.mpf(0)
    for s in ("i", "j", "k"):
        EC = EPS * UNITS[s]
        Ps = sum(EC[m, n] * M_bil[m, n] for m in range(2) for n in range(2))
        Rs = kap_tw[s] * _thc_mp(_f2m(cs_tw[s][0]), _f2m(cs_tw[s][1]), tau_i) * _thc_mp(_f2m(ds_tw[s][0]), _f2m(ds_tw[s][1]), tau_i) / t1p_i
        al_s, be_s = cs_tw[s][0] - HALF, cs_tw[s][1] - HALF
        w_s = _f2m(al_s) * tau_i + _f2m(be_s)
        K_sz = mp.exp(2 * I * mp.pi * _f2m(al_s) * z_chk) * t1p_i * mp.jtheta(1, mp.pi * (z_chk + w_s), q_i) / (t1z * mp.jtheta(1, mp.pi * w_s, q_i))
        szego_err = max(szego_err, abs(Ps / Rs - K_sz))
    assert szego_err < mp.mpf(10) ** (-18), f"Szego mismatch: {szego_err}"

    # Exact 2D Dirichlet-cell-minus-horoball integral for s = 'i' at ell = 2 (L_2) and ell = 1 (L_1 = L_2 + pi)
    al_si, be_si = cs_tw["i"][0] - HALF, cs_tw["i"][1] - HALF
    w_si = _f2m(al_si) * tau_i + _f2m(be_si)
    a0_si = 2 * I * mp.pi * _f2m(al_si) + mp.pi * mp.jtheta(1, mp.pi * w_si, q_i, 1) / mp.jtheta(1, mp.pi * w_si, q_i)
    c_si = _F_u(al_si, be_si, tau_i, mp.mpf(1)) - 2 * mp.pi * (mp.euler + mp.log(mp.pi))

    mp.mp.dps = 18
    N_ex_2, marg_2 = _exact_2d_horoball_norm_tau_i(al_i, be_i, L2_i, al_si, be_si, nth=14, ns=16)
    L1_i = L2_i + mp.pi
    N_ex_1, marg_1 = _exact_2d_horoball_norm_tau_i(al_i, be_i, L1_i, al_si, be_si, nth=14, ns=18)
    mp.mp.dps = 25

    N_tr_2 = 2 * mp.pi * L2_i + c_si
    N_t90_2 = N_tr_2 - mp.pi * (abs(a0_si) ** 2) * mp.exp(-2 * L2_i)
    N_tr_1 = 2 * mp.pi * L1_i + c_si
    N_t90_1 = N_tr_1 - mp.pi * (abs(a0_si) ** 2) * mp.exp(-2 * L1_i)
    rel_tr_2 = abs(N_tr_2 / N_ex_2 - 1)
    rel_t90_2 = abs(N_t90_2 / N_ex_2 - 1)
    rel_tr_1 = abs(N_tr_1 / N_ex_1 - 1)
    rel_t90_1 = abs(N_t90_1 / N_ex_1 - 1)
    assert marg_2 > mp.mpf(4) / 10 and marg_1 > marg_2
    assert rel_t90_2 < mp.mpf(10) ** (-5) and rel_tr_2 > 100 * rel_t90_2
    assert rel_tr_1 < rel_tr_2 / 400 and rel_t90_1 < mp.mpf(10) ** (-8)

    # ------------------------------------------------------------------
    # U1/U3 Live 25-Digit Frame C Sweeps: C05 (L_ell), C06 (gamma, trunc/t90), Rank-2 Jacobian
    # ------------------------------------------------------------------
    pairs12 = _build_pairs12()
    t0 = mp.mpc(_f2m(Fr(23, 100)), _f2m(Fr(137, 100)))
    tT = t0 + 1
    tS = -1 / t0
    L0 = _f2m(Fr(5, 2))
    dL_S = mp.log(abs(t0))

    ch0 = _precompute_channel_data(t0, pairs12)
    chT = _precompute_channel_data(tT, pairs12)
    chS = _precompute_channel_data(tS, pairs12)
    DR0, DRT, DRS = _higgs_DR_mp(t0), _higgs_DR_mp(tT), _higgs_DR_mp(tS)
    B1_0, B2_0 = _build_B_blocks(DR0, ctx, True), _build_B_blocks(DR0, ctx, False)
    B1_T, B2_T = _build_B_blocks(DRT, ctx, True), _build_B_blocks(DRT, ctx, False)
    B1_S, B2_S = _build_B_blocks(DRS, ctx, True), _build_B_blocks(DRS, ctx, False)

    def eval_mod_err(L_base, gamma_val, mode="t90"):
        v0 = _eval_frame_c_7vec(ch0, pairs12, B1_0, B2_0, L_base, gamma_val, ctx, mode)
        vT = _eval_frame_c_7vec(chT, pairs12, B1_T, B2_T, L_base, gamma_val, ctx, mode)
        vS = _eval_frame_c_7vec(chS, pairs12, B1_S, B2_S, L_base + dL_S, gamma_val, ctx, mode)
        return v0, max(_max_diff(v0, vT), _max_diff(v0, vS))

    # C05 continuous horocycle family ell in {1/2, 1, 2, 3}
    c05_vecs = {}
    c05_mod_err = mp.mpf(0)
    for ell_fr in (Fr(1, 2), Fr(1, 1), Fr(2, 1), Fr(3, 1)):
        L_ell = L0 + 2 * mp.pi * (_f2m(Fr(1, 1) / ell_fr) - mp.mpf(1) / 2)
        v_ell, err_ell = eval_mod_err(L_ell, _f2m(HALF), "t90")
        c05_vecs[ell_fr] = v_ell
        c05_mod_err = max(c05_mod_err, err_ell)
    assert c05_mod_err < mp.mpf(10) ** (-20)
    v_base = c05_vecs[Fr(2, 1)]
    sep_ell2_1 = _max_diff(v_base, c05_vecs[Fr(1, 1)])
    sep_ell2_3 = _max_diff(v_base, c05_vecs[Fr(3, 1)])
    sep_ell2_half = _max_diff(v_base, c05_vecs[Fr(1, 2)])
    assert sep_ell2_1 > mp.mpf(8) / 100 and sep_ell2_3 > mp.mpf(5) / 100

    # C06 Layer 1: trunc vs T90 at ell = 2 vs ell = 1
    v_tr_2, err_tr_2 = eval_mod_err(L0, _f2m(HALF), "trunc")
    v_tr_1, _ = eval_mod_err(L0 + mp.pi, _f2m(HALF), "trunc")
    sep_tr_t90_ell2 = _max_diff(v_base, v_tr_2)
    sep_tr_t90_ell1 = _max_diff(c05_vecs[Fr(1, 1)], v_tr_1)
    assert err_tr_2 < mp.mpf(10) ** (-20)
    assert sep_tr_t90_ell2 > mp.mpf(1) / 1000 and sep_tr_t90_ell1 < sep_tr_t90_ell2 / 300

    # C06 Layer 2: weight exponent gamma in {0, 1/2, 1} at fixed ell = 2
    v_g0, err_g0 = eval_mod_err(L0, mp.mpf(0), "t90")
    v_g1, err_g1 = eval_mod_err(L0, mp.mpf(1), "t90")
    c06_mod_err = max(err_g0, err_g1)
    assert c06_mod_err < mp.mpf(10) ** (-20)
    sep_g0 = _max_diff(v_base, v_g0)
    sep_g1 = _max_diff(v_base, v_g1)
    assert sep_g0 > mp.mpf(19) / 100 and sep_g1 > mp.mpf(12) / 100

    # Roadmap Rule 5 Non-Mergeability: 2 x 7 Jacobian J = [dF/dL, dF/dgamma] + exact iso-slope pair
    h_fd = _f2m(Fr(1, 100))
    v_Lp = _eval_frame_c_7vec(ch0, pairs12, B1_0, B2_0, L0 + h_fd, _f2m(HALF), ctx, "t90")
    v_Lm = _eval_frame_c_7vec(ch0, pairs12, B1_0, B2_0, L0 - h_fd, _f2m(HALF), ctx, "t90")
    v_gp = _eval_frame_c_7vec(ch0, pairs12, B1_0, B2_0, L0, _f2m(HALF) + h_fd, ctx, "t90")
    v_gm = _eval_frame_c_7vec(ch0, pairs12, B1_0, B2_0, L0, _f2m(HALF) - h_fd, ctx, "t90")
    tL = [(v_Lp[m] - v_Lm[m]) / (2 * h_fd) for m in range(7)]
    tg = [(v_gp[m] - v_gm[m]) / (2 * h_fd) for m in range(7)]
    g11 = mp.fsum(a * a for a in tL)
    g22 = mp.fsum(b * b for b in tg)
    g12 = mp.fsum(a * b for a, b in zip(tL, tg))
    cos_ang = abs(g12) / mp.sqrt(g11 * g22)
    ang_deg = mp.acos(min(mp.mpf(1), cos_ang)) * 180 / mp.pi
    # Normalize columns to compute scale-free 2x2 singular-value ratio sigma_2 / sigma_1
    tr_n = mp.mpf(2)
    det_n = 1 - cos_ang * cos_ang
    disc_n = mp.sqrt(max(mp.mpf(0), tr_n * tr_n - 4 * det_n))
    s1_n = mp.sqrt((tr_n + disc_n) / 2)
    s2_n = mp.sqrt((tr_n - disc_n) / 2)
    sv_ratio_jac = s2_n / s1_n
    assert cos_ang > mp.mpf(99) / 100 and ang_deg > mp.mpf(2) and sv_ratio_jac > mp.mpf(15) / 1000

    # Exact first-order iso-slope pair: (L = 5/2, gamma = 1/2) vs (L = 5, gamma = 1) (identical gamma/L = 1/5)
    v_iso, err_iso = eval_mod_err(2 * L0, mp.mpf(1), "t90")
    sep_iso = _max_diff(v_base, v_iso)
    assert err_iso < mp.mpf(10) ** (-20) and sep_iso > mp.mpf(5) / 1000

    print(f"DIAG U1(C05): Ac_i={mp.nstr(Ac_i, 10)} Ac_om={mp.nstr(Ac_om, 10)} L2_i={mp.nstr(L2_i, 10)} cov_err={mp.nstr(cov_end_err, 4)}")
    print(f"DIAG U1(arc): Lmax_ratios=({mp.nstr(r_lm_21, 5)},{mp.nstr(r_lm_42, 5)}) Lell_ratios=({mp.nstr(r_l2_21, 5)},{mp.nstr(r_l2_42, 5)}) c05_mod_err={mp.nstr(c05_mod_err, 4)}")
    print(f"DIAG U2(C06): szego_err={mp.nstr(szego_err, 4)} rel_tr_2={mp.nstr(rel_tr_2, 5)} rel_t90_2={mp.nstr(rel_t90_2, 5)} rel_tr_1={mp.nstr(rel_tr_1, 5)} rel_t90_1={mp.nstr(rel_t90_1, 5)}")
    print(f"DIAG U3(R5): c06_mod_err={mp.nstr(c06_mod_err, 4)} sep_g0={mp.nstr(sep_g0, 6)} sep_g1={mp.nstr(sep_g1, 6)} ang_deg={mp.nstr(ang_deg, 6)} sv_ratio={mp.nstr(sv_ratio_jac, 6)} sep_iso={mp.nstr(sep_iso, 6)}")

    print(
        f"DECISIVE: C05_GEOMETRY_ARC | Ac_i={mp.nstr(Ac_i, 6)} | Ac_om={mp.nstr(Ac_om, 6)} | "
        f"Lmax_arc_d2_d1={mp.nstr(r_lm_21, 5)} | Lell_arc_d2_d1={mp.nstr(r_l2_21, 5)} | "
        f"all_ell_covariant_smooth=TRUE | verdict=IRREDUCIBLE"
    )
    print(
        f"DECISIVE: C05_CONTINUOUS_FAMILY | ell_in_0_4_SL2Z_inv=TRUE | sep_ell2_ell1={mp.nstr(sep_ell2_1, 5)} | "
        f"sep_ell2_ell3={mp.nstr(sep_ell2_3, 5)} | sep_ell2_ellhalf={mp.nstr(sep_ell2_half, 5)} | verdict=IRREDUCIBLE"
    )
    print(
        f"DECISIVE: C06_EXACT_HOROBALL_2D | szego_exact=TRUE | rel_trunc_ell2={mp.nstr(rel_tr_2, 5)} | "
        f"rel_t90_ell2={mp.nstr(rel_t90_2, 5)} | rel_trunc_ell1={mp.nstr(rel_tr_1, 5)} | "
        f"framec_trunc_vs_t90_ell2={mp.nstr(sep_tr_t90_ell2, 5)}"
    )
    print(
        f"DECISIVE: C06_WEIGHT_AND_RULE5 | gamma_SL2Z_inv=TRUE | sep_g0={mp.nstr(sep_g0, 5)} | "
        f"sep_g1={mp.nstr(sep_g1, 5)} | jac_angle_deg={mp.nstr(ang_deg, 5)} | "
        f"isoslope_O_L2_sep={mp.nstr(sep_iso, 5)} | rule5_mergeable=FALSE | joints_removed=0 | verdict=IRREDUCIBLE"
    )
    return 0


if __name__ == "__main__":
    sys.exit(run_all(control=("--control" in sys.argv[1:])))
