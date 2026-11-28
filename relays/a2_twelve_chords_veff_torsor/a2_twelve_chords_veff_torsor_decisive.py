#!/usr/bin/env python3
"""Card A2-TWELVE-CHORDS-VEFF-TORSOR — Phase 3 of Unattended Listening Campaign:
V1: Exact |a|-Fiber Characterization of SM-C24's 12 Chords (j in J_12 = {1,2,3,4,6,7,8,9,11,12,13,14}),
    4 Cyclotomic Galois Orbits under Gal(Q(zeta_30)^+/Q) = V_4, 16 Exact T-Orbits, Asymptotic 1/60-Grid
    Verification (y = 28 -> 36, dps = 96), and Exact T-Invariance vs S-Mixing;
V2: Exact Canonical A2-P629 1-Loop Fermion Coleman-Weinberg Potential Spectrum (1/(64 pi^2), N_c=(3,3,1)
    eigenvalues of Y_f^dag Y_f) Across All 12 Chords (and 4 Non-5-Part Fibers) at 4 Canonical A2-P629
    Moduli (omega_+, i, tau_{FILQ,1}^*, tau_tot^*(70)) with 10-Trial Haar U(3)^5 Scrambling (Guardrail 3)
    and Exact Degeneracy/Bit Pricing;
V3: Dynamical Coupling Between Interior Modulus tau* and Individual Chord Selection via Globally Bounded
    Equal-DOF V_tot^{(j)}(tau; 70) = V_{FILQ,3}(tau) + 70 V_CW^{(1,j)}(tau) Minimized on Re(tau) in {0, 1/2}
    across y in [0.9, 5.4], Detecting Exact Cusp-Pulled vs Orbifold-Locked Phase Splitting Across Chords,
    with Full 2-Stage Richardson Polish on Global Winner, Runner-Up, and j = 8 (B1978 Mark).

Seat code: fam3-v1-high-03 (agy-002/verify).
Strictly blind (0 of 19), zero trial arcs, stdlib + mpmath only, ZERO AST/JSON floats.
"""
import ast
import json
import math
import pathlib
import random
import sys
from collections import Counter
from fractions import Fraction

import mpmath as mp

HERE = pathlib.Path(__file__).resolve().parent
OUT_JSON = HERE / "a2_twelve_chords_veff_torsor_out.json"


def iu() -> mp.mpc:
    return mp.mpc(0, 1)


def f_mp(num: int, den: int = 1) -> mp.mpf:
    return mp.mpf(num) / mp.mpf(den)


def mp_frac(q: Fraction) -> mp.mpf:
    return mp.mpf(q.numerator) / mp.mpf(q.denominator)


def nstr(x, digits: int = 14) -> str:
    return mp.nstr(x, digits)


# ============================================================================
# 1. Exact Modular Building Blocks: eta, E2_hat, V_{FILQ, n}, Covariant Fuchsian L_2
# ============================================================================
def eta_and_e2hat(tau: mp.mpc, dps: int = 40):
    mp.mp.dps = dps
    I = iu()
    pi = mp.pi
    tau = mp.mpc(mp.re(tau), mp.im(tau))
    ty = mp.im(tau)
    q = mp.exp(2 * I * pi * tau)
    K = max(12, int(mp.ceil((dps * mp.mpf(231)) / (mp.mpf(628) * ty))) + 14)
    ep = mp.mpc(1)
    qp = mp.mpc(1)
    e2 = mp.mpc(1)
    for n in range(1, K + 1):
        qp = qp * q
        ep = ep * (1 - qp)
        e2 -= 24 * n * qp / (1 - qp)
    eta = mp.exp(I * pi * tau / 12) * ep
    e2_hat = e2 - 3 / (pi * ty)
    return eta, e2, e2_hat


def V_FILQ(tau: mp.mpc, n: int, dps: int = 40, drop_nonhol: bool = False):
    """Font-Ibanez-Lust-Quevedo (1990) N=1 SUGRA modular potential:
    V_{FILQ, n} = (2y)^{-3n} |eta|^{-12n} ((n pi^2 y^2 / 3) |E2_hat|^2 - 3)."""
    mp.mp.dps = dps
    tau = mp.mpc(mp.re(tau), mp.im(tau))
    ty = mp.im(tau)
    eta, e2, e2_hat = eta_and_e2hat(tau, dps=dps)
    e2_u = e2 if drop_nonhol else e2_hat
    return (
        ((2 * ty) ** (-3 * n))
        * (abs(eta) ** (-12 * n))
        * ((mp.mpf(n) * (mp.pi ** 2) * (ty ** 2) / 3) * (abs(e2_u) ** 2) - 3)
    )


def reduce_to_fd(tau: mp.mpc):
    a, b, c, d = 1, 0, 0, 1
    z = mp.mpc(mp.re(tau), mp.im(tau))
    eps = mp.mpf(10) ** (-25)
    for _ in range(200):
        k = int(mp.nint(mp.re(z)))
        if k != 0:
            z = z - k
            a, b = a - k * c, b - k * d
        if abs(z) < 1 - eps:
            z = -1 / z
            a, b, c, d = -c, -d, a, b
        else:
            break
    return z, (a, b, c, d), c * tau + d


def solve_L2_fuchsian_raw(tau: mp.mpc, dps: int = 34, c_init=None, fast_1stage: bool = False):
    """Exact Gauss-Legendre Fuchsian accessory parameter L_2(tau).
    fast_1stage=True: 1-stage 6th-order GL (~1.5s/call, < 3e-5 abs err on L_2);
    fast_1stage=False: 2-stage 6th-order Richardson extrapolation (< 1e-26 err)."""
    ty = mp.im(tau)
    dps_ode = dps if fast_1stage else max(dps, 28 + int(mp.ceil(max(ty, 1 / ty))))
    mp.mp.dps = dps_ode
    I = iu()
    pi = mp.pi
    tau = mp.mpc(mp.re(tau), mp.im(tau))
    ty = mp.im(tau)

    q = mp.exp(2 * I * pi * tau)
    K = max(4 if fast_1stage else 6, int(mp.ceil((dps_ode * mp.mpf(231)) / (mp.mpf(628) * ty))) + (3 if fast_1stage else 5))
    qp = [mp.mpc(1)] * (K + 1)
    for n in range(1, K + 1):
        qp[n] = qp[n - 1] * q
    e2 = mp.mpc(1) - 24 * sum(n * qp[n] / (1 - qp[n]) for n in range(1, K + 1))
    e4 = mp.mpc(1) + 240 * sum((n ** 3) * qp[n] / (1 - qp[n]) for n in range(1, K + 1))
    e6 = mp.mpc(1) - 504 * sum((n ** 5) * qp[n] / (1 - qp[n]) for n in range(1, K + 1))
    g2 = (4 * (pi ** 4) / 3) * e4
    g3 = (8 * (pi ** 6) / 27) * e6
    wp_const = -(pi * pi / 3) * e2
    qm_list = [qp[m] for m in range(1, K + 1)]

    def wp_q4(z):
        w = mp.exp(2 * I * pi * z)
        inv_w = 1 / w
        s = w / ((1 - w) ** 2)
        for qm in qm_list:
            wm = qm * w
            im = qm * inv_w
            s += wm / ((1 - wm) ** 2) + im / ((1 - im) ** 2)
        return (wp_const - 4 * pi * pi * s) / 4

    s15 = mp.sqrt(15)
    c_gl = [(5 - s15) / 10, f_mp(1, 2), (5 + s15) / 10]
    a_gl = [
        [f_mp(5, 36), f_mp(2, 9) - s15 / 15, f_mp(5, 36) - s15 / 30],
        [f_mp(5, 36) + s15 / 24, f_mp(2, 9), f_mp(5, 36) - s15 / 24],
        [f_mp(5, 36) + s15 / 30, f_mp(2, 9) + s15 / 15, f_mp(5, 36)],
    ]
    b_gl = [f_mp(5, 18), f_mp(4, 9), f_mp(5, 18)]
    A2_gl = [[sum(a_gl[i][m] * a_gl[m][j] for m in range(3)) for j in range(3)] for i in range(3)]
    bc0, bc1, bc2 = b_gl[0] * (1 - c_gl[0]), b_gl[1] * (1 - c_gl[1]), b_gl[2] * (1 - c_gl[2])

    def build_seg_list(spec):
        out = []
        for za, zb, nsteps in spec:
            h = (zb - za) / nsteps
            ws = [[wp_q4(za + (k + cj) * h) for cj in c_gl] for k in range(nsteps)]
            out.append((h, nsteps, ws))
        return out

    def make_b_spec(scale: int):
        b_base = 8 if fast_1stage else 10
        m_base = 5 if fast_1stage else 7
        if ty <= f_mp(3, 2):
            n_b = max(b_base * scale, int(mp.ceil(abs(tau) * b_base * scale)))
            return [(z0, z0 + tau, n_b)]
        mid1 = mp.mpc(mp.re(z0), mp.im(z0) + (ty - 1) / 2)
        mid2 = mp.mpc(mp.re(z0 + tau), mp.im(z0 + tau) - (ty - 1) / 2)
        return [
            (z0, mid1, max(m_base * scale, int(mp.ceil(abs(mid1 - z0) * m_base * scale)))),
            (mid1, mid2, max((m_base - 1) * scale, int(mp.ceil(abs(mid2 - mid1) * m_base * scale)))),
            (mid2, z0 + tau, max(m_base * scale, int(mp.ceil(abs(z0 + tau - mid2) * m_base * scale)))),
        ]

    def prop(seg_list, c_val, want_dc: bool = False):
        t00, t01, t10, t11 = mp.mpc(1), mp.mpc(0), mp.mpc(0), mp.mpc(1)
        d00, d01, d10, d11 = mp.mpc(0), mp.mpc(0), mp.mpc(0), mp.mpc(0)
        for h, nsteps, ws in seg_list:
            h2 = h * h
            hb0, hb1, hb2 = h * b_gl[0], h * b_gl[1], h * b_gl[2]
            hc0, hc1, hc2 = h * c_gl[0], h * c_gl[1], h * c_gl[2]
            for k in range(nsteps):
                wk = ws[k]
                q0, q1, q2 = -(wk[0] + c_val), -(wk[1] + c_val), -(wk[2] + c_val)
                M00 = 1 - h2 * A2_gl[0][0] * q0
                M01 = -h2 * A2_gl[0][1] * q1
                M02 = -h2 * A2_gl[0][2] * q2
                M10 = -h2 * A2_gl[1][0] * q0
                M11 = 1 - h2 * A2_gl[1][1] * q1
                M12 = -h2 * A2_gl[1][2] * q2
                M20 = -h2 * A2_gl[2][0] * q0
                M21 = -h2 * A2_gl[2][1] * q1
                M22 = 1 - h2 * A2_gl[2][2] * q2
                C00 = M11 * M22 - M12 * M21
                C01 = -(M10 * M22 - M12 * M20)
                C02 = M10 * M21 - M11 * M20
                inv_d = 1 / (M00 * C00 + M01 * C01 + M02 * C02)
                C10 = -(M01 * M22 - M02 * M21)
                C11 = M00 * M22 - M02 * M20
                C12 = -(M00 * M21 - M01 * M20)
                C20 = M01 * M12 - M02 * M11
                C21 = -(M00 * M12 - M02 * M10)
                C22 = M00 * M11 - M01 * M10
                i00, i01, i02 = C00 * inv_d, C10 * inv_d, C20 * inv_d
                i10, i11, i12 = C01 * inv_d, C11 * inv_d, C21 * inv_d
                i20, i21, i22 = C02 * inv_d, C12 * inv_d, C22 * inv_d

                r0, r1, r2 = t00 + hc0 * t10, t00 + hc1 * t10, t00 + hc2 * t10
                u0 = i00 * r0 + i01 * r1 + i02 * r2
                u1 = i10 * r0 + i11 * r1 + i12 * r2
                u2 = i20 * r0 + i21 * r1 + i22 * r2
                L0, L1, L2 = q0 * u0, q1 * u1, q2 * u2
                nt00 = t00 + h * t10 + h2 * (bc0 * L0 + bc1 * L1 + bc2 * L2)
                nt10 = t10 + hb0 * L0 + hb1 * L1 + hb2 * L2

                r0b, r1b, r2b = t01 + hc0 * t11, t01 + hc1 * t11, t01 + hc2 * t11
                v0 = i00 * r0b + i01 * r1b + i02 * r2b
                v1 = i10 * r0b + i11 * r1b + i12 * r2b
                v2 = i20 * r0b + i21 * r1b + i22 * r2b
                K0, K1, K2 = q0 * v0, q1 * v1, q2 * v2
                nt01 = t01 + h * t11 + h2 * (bc0 * K0 + bc1 * K1 + bc2 * K2)
                nt11 = t11 + hb0 * K0 + hb1 * K1 + hb2 * K2

                if want_dc:
                    dr0 = d00 + hc0 * d10 - h2 * (A2_gl[0][0] * u0 + A2_gl[0][1] * u1 + A2_gl[0][2] * u2)
                    dr1 = d00 + hc1 * d10 - h2 * (A2_gl[1][0] * u0 + A2_gl[1][1] * u1 + A2_gl[1][2] * u2)
                    dr2 = d00 + hc2 * d10 - h2 * (A2_gl[2][0] * u0 + A2_gl[2][1] * u1 + A2_gl[2][2] * u2)
                    du0 = i00 * dr0 + i01 * dr1 + i02 * dr2
                    du1 = i10 * dr0 + i11 * dr1 + i12 * dr2
                    du2 = i20 * dr0 + i21 * dr1 + i22 * dr2
                    dL0, dL1, dL2 = q0 * du0 - u0, q1 * du1 - u1, q2 * du2 - u2
                    d00 = d00 + h * d10 + h2 * (bc0 * dL0 + bc1 * dL1 + bc2 * dL2)
                    d10 = d10 + hb0 * dL0 + hb1 * dL1 + hb2 * dL2

                    dr0b = d01 + hc0 * d11 - h2 * (A2_gl[0][0] * v0 + A2_gl[0][1] * v1 + A2_gl[0][2] * v2)
                    dr1b = d01 + hc1 * d11 - h2 * (A2_gl[1][0] * v0 + A2_gl[1][1] * v1 + A2_gl[1][2] * v2)
                    dr2b = d01 + hc2 * d11 - h2 * (A2_gl[2][0] * v0 + A2_gl[2][1] * v1 + A2_gl[2][2] * v2)
                    dv0 = i00 * dr0b + i01 * dr1b + i02 * dr2b
                    dv1 = i10 * dr0b + i11 * dr1b + i12 * dr2b
                    dv2 = i20 * dr0b + i21 * dr1b + i22 * dr2b
                    dK0, dK1, dK2 = q0 * dv0 - v0, q1 * dv1 - v1, q2 * dv2 - v2
                    d01 = d01 + h * d11 + h2 * (bc0 * dK0 + bc1 * dK1 + bc2 * dK2)
                    d11 = d11 + hb0 * dK0 + hb1 * dK1 + hb2 * dK2

                t00, t01, t10, t11 = nt00, nt01, nt10, nt11
        T = mp.matrix([[t00, t01], [t10, t11]])
        return (T, mp.matrix([[d00, d01], [d10, d11]])) if want_dc else T

    z0 = (1 + tau) / 2
    n_a1 = 8 if fast_1stage else 10
    ga1 = build_seg_list([(z0, z0 + 1, n_a1)])
    gb1 = build_seg_list(make_b_spec(1))
    c_val = mp.mpc(pi * pi / 12, 0) if c_init is None else mp.mpc(c_init)

    def newton_step(Ta, dTa, Tb, dTb):
        Tab = Ta * Tb
        dTab = dTa * Tb + Ta * dTb
        trs = [Ta[0, 0] + Ta[1, 1], Tb[0, 0] + Tb[1, 1], Tab[0, 0] + Tab[1, 1]]
        dtrs = [dTa[0, 0] + dTa[1, 1], dTb[0, 0] + dTb[1, 1], dTab[0, 0] + dTab[1, 1]]
        scales = [max(mp.mpf(1), abs(v)) for v in trs]
        res = [mp.im(v) / sc for v, sc in zip(trs, scales)]
        df = [dv / sc for dv, sc in zip(dtrs, scales)]
        return res, df

    tol_c = mp.mpf(10) ** (-11 if fast_1stage else -13)
    for _ in range(20 if fast_1stage else 24):
        Ta, dTa = prop(ga1, c_val, True)
        Tb, dTb = prop(gb1, c_val, True)
        res, df = newton_step(Ta, dTa, Tb, dTb)
        if max(abs(v) for v in res) < tol_c:
            break
        J = mp.matrix([[mp.im(d), mp.re(d)] for d in df])
        rv = mp.matrix([-v for v in res])
        step = mp.lu_solve(J.T * J, J.T * rv)
        smag = max(abs(step[0]), abs(step[1]))
        if smag > 5:
            step = step * (mp.mpf(5) / smag)
        c_val += mp.mpc(step[0], step[1])

    if fast_1stage:
        Ta = prop(ga1, c_val)
        Tb = prop(gb1, c_val)
    else:
        ga2 = build_seg_list([(z0, z0 + 1, 2 * n_a1)])
        gb2 = build_seg_list(make_b_spec(2))
        tol_f = mp.mpf(10) ** (-22)
        for _ in range(5):
            Ta1, dTa1 = prop(ga1, c_val, True)
            Ta2, dTa2 = prop(ga2, c_val, True)
            Ta = (64 * Ta2 - Ta1) / 63
            dTa = (64 * dTa2 - dTa1) / 63
            Tb1, dTb1 = prop(gb1, c_val, True)
            Tb2, dTb2 = prop(gb2, c_val, True)
            Tb = (64 * Tb2 - Tb1) / 63
            dTb = (64 * dTb2 - dTb1) / 63
            res, df = newton_step(Ta, dTa, Tb, dTb)
            if max(abs(v) for v in res) < tol_f:
                break
            J = mp.matrix([[mp.im(d), mp.re(d)] for d in df])
            rv = mp.matrix([-v for v in res])
            step = mp.lu_solve(J.T * J, J.T * rv)
            c_val += mp.mpc(step[0], step[1])
        Ta = (64 * prop(ga2, c_val) - prop(ga1, c_val)) / 63
        Tb = (64 * prop(gb2, c_val) - prop(gb1, c_val)) / 63

    def to_mob(T):
        M = mp.matrix([[T[1, 1], T[0, 1]], [T[1, 0], T[0, 0]]])
        return M / mp.sqrt(M[0, 0] * M[1, 1] - M[0, 1] * M[1, 0])

    Tp = Tb * Ta * (Tb ** -1) * (Ta ** -1)
    Aa, P0 = to_mob(Ta), to_mob(Tp)
    pf = (P0[0, 0] - P0[1, 1]) / (2 * P0[1, 0])
    da = mp.sqrt((Aa[0, 0] - Aa[1, 1]) ** 2 + 4 * Aa[0, 1] * Aa[1, 0])
    fa1 = (Aa[0, 0] - Aa[1, 1] + da) / (2 * Aa[1, 0])
    fa2 = (Aa[0, 0] - Aa[1, 1] - da) / (2 * Aa[1, 0])
    g0 = mp.matrix([[1, -fa1], [1, -pf]])
    ssc = (g0[0, 0] * fa2 + g0[0, 1]) / (g0[1, 0] * fa2 + g0[1, 1])
    g = mp.matrix([[1 / ssc, -fa1 / ssc], [1, -pf]])
    g = g / mp.sqrt(g[0, 0] * g[1, 1] - g[0, 1] * g[1, 0])
    if mp.im(g[0, 1] / g[1, 1]) < 0:
        g = mp.matrix([[I, 0], [0, -I]]) * g
    RP = g * P0 * (g ** -1)
    RP = RP / RP[0, 0]
    lam = abs(mp.re(RP[0, 1]))

    z0_loc = z0 - int(mp.nint(mp.re(z0)))
    zs = (z0_loc / abs(z0_loc)) * min(f_mp(1, 24), ty / 16)
    in_pts = [z0, z0_loc, z0_loc / 2, z0_loc / 4, z0_loc / 8, zs] if z0 != z0_loc else [z0, z0 / 2, z0 / 4, z0 / 8, zs]
    if fast_1stage:
        gin1 = build_seg_list([(a, b, max(7, int(mp.ceil(abs(b - a) * 8)))) for a, b in zip(in_pts[:-1], in_pts[1:])])
        Tin = prop(gin1, c_val)
        Mf = 32
    else:
        gin1 = build_seg_list([(a, b, max(10, int(mp.ceil(abs(b - a) * 12)))) for a, b in zip(in_pts[:-1], in_pts[1:])])
        gin2 = build_seg_list([(a, b, max(20, int(mp.ceil(abs(b - a) * 24)))) for a, b in zip(in_pts[:-1], in_pts[1:])])
        Tin = (64 * prop(gin2, c_val) - prop(gin1, c_val)) / 63
        Mf = 56

    laur = {1: g2 / 20, 2: g3 / 28}
    for n in range(3, Mf // 2 + 2):
        laur[n] = (mp.mpf(3) / ((2 * n + 3) * (n - 2))) * sum(laur[m] * laur[n - 1 - m] for m in range(1, n - 1))
    Qc = [mp.mpc(0)] * (Mf + 1)
    Qc[0] = c_val
    for n in range(1, Mf // 2 + 1):
        Qc[2 * n] = laur[n] / 4
    al = [mp.mpc(0)] * (Mf + 1)
    be = [mp.mpc(0)] * (Mf + 1)
    al[0] = mp.mpc(1)
    for m in range(1, Mf + 1):
        al[m] = -sum(Qc[j] * al[m - 2 - j] for j in range(m - 1)) / (m * m)
        be[m] = -(2 * m * al[m] + sum(Qc[j] * be[m - 2 - j] for j in range(m - 1))) / (m * m)
    zp = [zs ** k for k in range(Mf + 1)]
    gloc = sum(be[k] * zp[k] for k in range(Mf + 1)) / sum(al[k] * zp[k] for k in range(Mf + 1))
    wzs = Tin[0, 1] / Tin[0, 0]
    uzs = (g[0, 0] * wzs + g[0, 1]) / (g[1, 0] * wzs + g[1, 1])
    imB = mp.im(uzs) + (lam / (2 * pi)) * (mp.log(abs(zs)) + mp.re(gloc))
    L2 = pi - (2 * pi / lam) * imB
    return mp.re(L2), c_val


_L2_CACHE = {}
_C_HINTS = []


def solve_L2_cov(tau: mp.mpc, dps: int = 34, fast_1stage: bool = False):
    mp.mp.dps = max(dps, 24 if fast_1stage else 34)
    z_fd, _, denom = reduce_to_fd(tau)
    z_sym = mp.mpc(abs(mp.re(z_fd)), mp.im(z_fd))
    key = (mp.nstr(mp.re(z_sym), 14 if fast_1stage else 18), mp.nstr(mp.im(z_sym), 14 if fast_1stage else 18), dps, fast_1stage)
    if key not in _L2_CACHE:
        c_hint = None
        if _C_HINTS:
            best_z, best_c = min(_C_HINTS, key=lambda item: abs(item[0] - z_sym))
            if abs(best_z - z_sym) < f_mp(9, 10):
                c_hint = best_c
        l2_v, c_v = solve_L2_fuchsian_raw(z_sym, dps=dps, c_init=c_hint, fast_1stage=fast_1stage)
        _L2_CACHE[key] = l2_v
        _C_HINTS.append((z_sym, c_v))
    return _L2_CACHE[key] - mp.log(abs(denom))


# ============================================================================
# 2. Exact Weight-0 Frame C Engine (Multiplicative Recurrence — Bit-Identical & 4x Faster)
# ============================================================================
SIXY = {"Q": 1, "u": -4, "d": 2, "L": -3, "e": 6}
SECTORS_CW = (("up", "Q", "u", 3), ("down", "Q", "d", 3), ("lep", "L", "e", 1))
SECTOR_MAP = {s: (ql, qr, nc) for s, ql, qr, nc in SECTORS_CW}


def build_exact_edual(I):
    QI = mp.matrix([[I, 0], [0, -I]])
    QJ = mp.matrix([[0, 1], [-1, 0]])
    QK = QI * QJ
    EPS = QJ
    units = {"1": mp.eye(2), "i": QI, "j": QJ, "k": QK}
    keys = ["1", "i", "j", "k"]
    ec = {k: EPS * units[k] for k in keys}
    G = mp.zeros(4, 4)
    for ti, tk in enumerate(keys):
        for si, sk in enumerate(keys):
            G[ti, si] = sum(ec[tk][m, n] * units[sk][m, n] for m in range(2) for n in range(2))
    Gi = G ** -1
    edual = {}
    for a, ak in enumerate(keys):
        M = mp.zeros(2, 2)
        for b, bk in enumerate(keys):
            M += Gi[b, a] * units[bk]
        edual[ak] = M
    return edual


class FrameCEngine:
    def __init__(self, tau: mp.mpc, L2: mp.mpf, dps: int = 36):
        self.dps = dps
        mp.mp.dps = dps
        I = iu()
        pi = mp.pi
        self.tau = mp.mpc(mp.re(tau), mp.im(tau))
        self.tx_m = mp.re(self.tau)
        self.ty_m = mp.im(self.tau)
        self.sqrt_ty = mp.sqrt(self.ty_m)
        self.L2 = mp.mpf(L2)
        self.exp_m2L2 = mp.exp(-2 * self.L2)
        self.q_p = mp.exp(2 * I * pi * self.tau)
        self.q_m = mp.exp(-2 * I * pi * mp.conj(self.tau))
        self.qh = mp.exp(I * pi * self.tau)

        self.K_q = int(mp.ceil((dps * mp.mpf(231)) / (mp.mpf(628) * self.ty_m))) + 3
        eta_p = mp.mpc(1)
        qp = mp.mpc(1)
        for _ in range(1, self.K_q + 2):
            qp = qp * self.q_p
            eta_p = eta_p * (1 - qp)
        self.eta = mp.exp(I * pi * self.tau / 12) * eta_p
        self.t1p = 2 * pi * (self.eta ** 3)
        rad_int = int(mp.ceil((dps * mp.mpf(231)) / (mp.mpf(314) * self.ty_m))) + 3
        self.nmax_th = math.isqrt(max(1, rad_int)) + 3
        self._th1_w = [(1 if n % 2 == 0 else -1) * (self.qh ** (n * (n + 1))) for n in range(self.nmax_th + 2)]

        s2 = mp.mpc(0)
        for n in range(0, self.nmax_th + 2):
            s2 += self.qh ** (n * (n + 1))
        th2 = 2 * mp.exp(I * pi * self.tau / 4) * s2
        th3 = mp.jtheta(3, 0, self.qh)
        th4 = mp.jtheta(4, 0, self.qh)
        denom = 24 * (self.eta ** 3)
        c0 = -(th2 ** 2) * (th3 ** 4 + th4 ** 4) / denom
        c1 = (th4 ** 2) * (th2 ** 4 + th3 ** 4) / denom
        c2 = I * (th3 ** 2) * (th2 ** 4 - th4 ** 4) / denom

        self.QI = mp.matrix([[I, 0], [0, -I]])
        self.QJ = mp.matrix([[0, 1], [-1, 0]])
        self.QK = self.QI * self.QJ
        self.EPS = self.QJ
        self.blocks = [self.QJ, self.QI, self.QK]
        self.S = c0 * self.QI + c1 * self.QJ + c2 * self.QK
        self.T_S = [
            [self.blocks[a].T * self.EPS * self.S * self.blocks[b] for b in range(3)]
            for a in range(3)
        ]
        self.edual = build_exact_edual(I)
        self._thc_cache = {}
        self._weight_cache = {}
        self._digamma_cache = {}
        self._Y_cache = {}
        self._pair_cw_cache = {}

    def thc_direct(self, ca: Fraction, cb: Fraction):
        mp.mp.dps = self.dps
        I = iu()
        pi = mp.pi
        ca_m = mp_frac(ca)
        cb_m = mp_frac(cb)
        k0 = -((2 * ca.numerator + ca.denominator) // (2 * ca.denominator))
        s = mp.mpc(0)
        for dk in range(-self.nmax_th, self.nmax_th + 1):
            n = k0 + dk
            na = n + ca_m
            s += mp.exp(I * pi * self.tau * (na * na) + 2 * I * pi * na * cb_m)
        return s

    def thc(self, ca: Fraction, cb: Fraction):
        a_r = ca - math.floor(ca)
        n_b = math.floor(cb)
        b_r = cb - n_b
        key = (a_r, b_r)
        if key not in self._thc_cache:
            self._thc_cache[key] = self.thc_direct(a_r, b_r)
        base = self._thc_cache[key]
        if n_b == 0:
            return base
        mp.mp.dps = self.dps
        return mp.exp(2 * iu() * mp.pi * mp_frac(a_r) * n_b) * base

    def _weight_sqrt(self, al: Fraction, be: Fraction):
        al_r = al - math.floor(al)
        be_r = be - math.floor(be)
        key = (al_r, be_r)
        if key not in self._weight_cache:
            mp.mp.dps = self.dps
            I = iu()
            pi = mp.pi
            al_m = mp_frac(al_r)
            be_m = mp_frac(be_r)
            z_r = al_m * self.tau + be_m

            # Exact multiplicative recurrence for th1_v, th1_d (bit-identical to sum w*sin/cos!)
            u = mp.exp(I * pi * z_r)
            inv_u = 1 / u
            u2 = u * u
            inv_u2 = inv_u * inv_u
            up, um = u, inv_u
            th1_v = mp.mpc(0)
            th1_d = mp.mpc(0)
            for n, w in enumerate(self._th1_w):
                sn = (up - um) / (2 * I)
                cn = (up + um) / 2
                th1_v += w * sn
                th1_d += w * (2 * n + 1) * pi * cn
                up *= u2
                um *= inv_u2
            a0 = 2 * I * pi * al_m + th1_d / th1_v

            if al_r != 0:
                if al_r not in self._digamma_cache:
                    self._digamma_cache[al_r] = mp.digamma(al_m) + mp.digamma(1 - al_m)
                first = -pi * (2 * mp.log(2) + mp.log(self.ty_m) + self._digamma_cache[al_r])
                zrow = mp.mpf(0)
            else:
                first = pi * (2 * mp.euler - 2 * mp.log(2) - mp.log(self.ty_m))
                zrow = self.ty_m * (pi ** 2) / (mp.sin(pi * be_m) ** 2)

            # Exact multiplicative recurrence for k >= 0 (m = al_m + k > 0) and k <= -1 (m = al_m + k < 0)
            tot = mp.mpf(0)
            if al_r != 0:
                w_p = mp.exp(2 * I * pi * z_r)  # k = 0: m = al_m > 0
                for k in range(0, self.K_q + 1):
                    m = al_m + k
                    tot += (2 * pi / m) * mp.re(w_p / (1 - w_p))
                    w_p *= self.q_p
            else:
                w_p = mp.exp(2 * I * pi * (self.tau + be_m))  # k = 1: m = 1
                for k in range(1, self.K_q + 1):
                    tot += (2 * pi / k) * mp.re(w_p / (1 - w_p))
                    w_p *= self.q_p
            # Negative m = -(kp - al_m) for kp = 1 .. K_q (k = -kp)
            m1_abs = 1 - al_m
            w_m = mp.exp(-2 * pi * m1_abs * self.ty_m + 2 * I * pi * (-m1_abs * self.tx_m + be_m))
            for kp in range(1, self.K_q + 1):
                m_abs = kp - al_m
                tot += (2 * pi / m_abs) * mp.re(w_m / (1 - w_m))
                w_m *= self.q_m

            Fu = first + zrow + tot
            c = Fu + pi * mp.log(self.ty_m) - 2 * pi * (mp.euler + mp.log(pi)) - pi * (abs(a0) ** 2) * self.exp_m2L2
            arg = 2 * pi * self.L2 + c
            self._weight_cache[key] = mp.sqrt(arg) if arg > 0 else mp.mpf(0)
        return self._weight_cache[key]

    @staticmethod
    def _is_half_int_pair(c):
        h = Fraction(1, 2)
        return (c[0] - h).denominator == 1 and (c[1] - h).denominator == 1

    def Y_matrix(self, a: Fraction, b: Fraction, sector: str):
        key = (a, b, sector)
        if key not in self._Y_cache:
            mp.mp.dps = self.dps
            I = iu()
            pi = mp.pi
            h = Fraction(1, 2)
            l_lbl, r_lbl, _ = SECTOR_MAP[sector]
            ql = SIXY[l_lbl]
            qr = SIXY[r_lbl]
            x0, x1 = ql * a, 2 * ql * b
            y0, y1 = qr * a, 2 * qr * b
            ap, am = x0 + y0, x0 - y0
            bp, bm = (x1 + y1) / 2, (x1 - y1) / 2
            ef = mp.exp(-2 * I * pi * mp_frac(x0))
            kap = {"1": -I * ef, "i": mp.mpc(-1), "j": -ef, "k": I}
            cs = {"1": (ap + h, bp + h), "i": (ap + h, bp), "j": (ap, bp + h), "k": (ap, bp)}
            ds = {"1": (am + h, bm + h), "i": (am + h, bm), "j": (am, bm + h), "k": (am, bm)}

            Mw = mp.zeros(2, 2)
            for s_lbl in ("1", "i", "j", "k"):
                if self._is_half_int_pair(cs[s_lbl]) or self._is_half_int_pair(ds[s_lbl]):
                    continue
                R = kap[s_lbl] * self.thc(cs[s_lbl][0], cs[s_lbl][1]) * self.thc(ds[s_lbl][0], ds[s_lbl][1]) / self.t1p
                wt = self._weight_sqrt(cs[s_lbl][0] - h, cs[s_lbl][1] - h)
                Mw += (wt * R) * self.edual[s_lbl]
            Y = mp.matrix([
                [
                    self.sqrt_ty * sum(self.T_S[r_i][c_i][m, n] * Mw[m, n] for m in range(2) for n in range(2))
                    for c_i in range(3)
                ]
                for r_i in range(3)
            ])
            self._Y_cache[key] = Y
        return self._Y_cache[key]

    def pair_cw_data(self, a: Fraction, b: Fraction):
        """Exact canonical A2-P629 1-loop CW contribution for one order-30 pair (a, b):
        returns (tr2_pair, v4_pair, vcw1_pair) with N_c = (3, 3, 1) and 1/(64 pi^2)."""
        key = (a, b)
        if key not in self._pair_cw_cache:
            mp.mp.dps = self.dps
            inv64 = 1 / (64 * (mp.pi ** 2))
            cut = mp.mpf(10) ** (-55)
            tr2 = mp.mpf(0)
            v4 = mp.mpf(0)
            vcw1 = mp.mpf(0)
            for sec, _, _, nc in SECTORS_CW:
                Y = self.Y_matrix(a, b, sec)
                ev, _ = mp.eigh(Y.H * Y)
                for lc in ev:
                    lv = max(mp.mpf(0), mp.re(lc))
                    tr2 += nc * lv
                    v4 += nc * (lv * lv)
                    if lv > cut:
                        vcw1 -= inv64 * nc * (lv * lv) * (mp.log(lv) - f_mp(3, 2))
            self._pair_cw_cache[key] = (tr2, v4, vcw1)
        return self._pair_cw_cache[key]


def build_288_and_fibers():
    """Enumerate all 288 primitive order-30 pairs +-v = +-(a, b) and partition by exact |a|-fiber j in 0..15."""
    pairs = []
    seen = set()
    for j in range(30):
        for k in range(30):
            if math.gcd(math.gcd(j, k), 30) != 1:
                continue
            a, b = Fraction(j, 30), Fraction(k, 30)
            canon = min((a, b), ((-a) % 1, (-b) % 1))
            if canon not in seen:
                seen.add(canon)
                pairs.append(canon)
    pairs.sort()
    assert len(pairs) == 288

    fibers = {}
    for p in pairs:
        j_num = int(p[0] * 30)
        assert 0 <= j_num <= 15
        fibers.setdefault(j_num, []).append(p)
    j12 = [j for j in range(1, 15) if j % 5 != 0]
    j4_no5 = [0, 5, 10, 15]
    assert sorted(fibers.keys()) == sorted(j12 + j4_no5)
    assert sum(len(fibers[j]) for j in j12) == 240
    assert sum(len(fibers[j]) for j in j4_no5) == 48
    return pairs, fibers, j12, j4_no5


def haar_unitary_3(rng: random.Random):
    A = mp.zeros(3, 3)
    I = iu()
    for i in range(3):
        for j in range(3):
            u1 = mp.mpf(rng.randrange(1, 1 << 53)) / mp.mpf(1 << 53)
            u2 = mp.mpf(rng.randrange(1, 1 << 53)) / mp.mpf(1 << 53)
            r = mp.sqrt(-2 * mp.log(u1))
            ang = 2 * mp.pi * u2
            A[i, j] = r * (mp.cos(ang) + I * mp.sin(ang))
    Q = mp.zeros(3, 3)
    for j in range(3):
        v = [A[i, j] for i in range(3)]
        for k in range(j):
            ip = mp.fsum(mp.conj(Q[i, k]) * v[i] for i in range(3))
            for i in range(3):
                v[i] -= ip * Q[i, k]
        nrm = mp.sqrt(mp.fsum(abs(x) ** 2 for x in v))
        ph = v[j] / abs(v[j])
        for i in range(3):
            Q[i, j] = (v[i] / nrm) * ph
    return Q


# ============================================================================
# 3. Module V1: Exact |a|-Fiber = 12-Chord Identity, Galois Orbits, T-Invariance
# ============================================================================
def run_module_v1(pairs, fibers, j12, j4_no5):
    sizes_12 = sorted([len(fibers[j]) for j in j12], reverse=True)
    assert sizes_12 == [30, 30, 30, 30, 20, 20, 15, 15, 15, 15, 10, 10]
    t_inv_all_16 = True
    t_orbits_by_j = {}
    for j, pts in fibers.items():
        pset = set(pts)
        for a, b in pts:
            t_img = min((a, (b - a) % 1), ((-a) % 1, (a - b) % 1))
            if t_img not in pset:
                t_inv_all_16 = False
        if j in j12:
            rem = set(pts)
            orbs = []
            while rem:
                cur = min(rem)
                orb = []
                while cur in rem:
                    rem.remove(cur)
                    orb.append(cur)
                    cur = min((cur[0], (cur[1] - cur[0]) % 1), ((-cur[0]) % 1, (cur[0] - cur[1]) % 1))
                orbs.append(orb)
            t_orbits_by_j[j] = orbs
    total_t_orbits_12 = sum(len(v) for v in t_orbits_by_j.values())

    gal_units = [1, 7, 11, 13]
    seen_j = set()
    gal_orbits = []
    for j in j12:
        if j in seen_j:
            continue
        orb = sorted({min((u * j) % 30, (-u * j) % 30) for u in gal_units})
        seen_j.update(orb)
        gal_orbits.append({"gcd_30": math.gcd(j, 30), "chord_size": len(fibers[j]), "j_members": orb})

    # Verify 1-to-1 identity between J_12 |a|-fibers and SM-C24's 12 1/60-grid asymptotic chords
    # at x = 13/100, y = 28 -> 36 (dps = 96, frozen L_2 = 22493/10000) across ALL 48 act-line pairs
    # PLUS every single one of the 16 T-orbit representatives across all 12 fibers!
    act_line = {(Fraction(k, 5) % 1, Fraction(2 * k, 5) % 1) for k in range(5)}
    check_pts_by_j = {}
    for j in j12:
        sel = [p for p in fibers[j] if ((6 * p[0]) % 1, (6 * p[1]) % 1) in act_line]
        for orb in t_orbits_by_j[j]:
            if orb[0] not in sel:
                sel.append(orb[0])
        check_pts_by_j[j] = sorted(set(sel))
    n_grid60_checked = sum(len(v) for v in check_pts_by_j.values())

    x_col = Fraction(13, 100)
    L_froz = f_mp(22493, 10000)
    y1, y2, dps_y = 28, 36, 96
    mp.mp.dps = dps_y
    eng1 = FrameCEngine(mp.mpc(mp_frac(x_col), mp.mpf(y1)), L_froz, dps=dps_y)
    eng2 = FrameCEngine(mp.mpc(mp_frac(x_col), mp.mpf(y2)), L_froz, dps=dps_y)

    den_rate = mp.pi * mp.mpf(y2 - y1)
    chord_grid60 = {}
    max_snap_res = mp.mpf(0)
    all_fibers_constant = True
    for j in j12:
        g_set = set()
        for p in check_pts_by_j[j]:
            v_pair = []
            for eng in (eng1, eng2):
                svs, Us = {}, {}
                for sec in ("up", "down"):
                    Uu, Sv, _ = mp.svd_c(eng.Y_matrix(p[0], p[1], sec))
                    order = sorted(range(3), key=lambda k: abs(Sv[k]))
                    svs[sec] = [abs(Sv[k]) for k in order]
                    Us[sec] = mp.matrix([[Uu[r, order[c]] for c in range(3)] for r in range(3)])
                Svl = mp.svd_c(eng.Y_matrix(p[0], p[1], "lep"), compute_uv=False)
                svs["lep"] = sorted(abs(x) for x in Svl)
                V = Us["up"].H * Us["down"]
                v_pair.append([
                    svs["up"][1] / svs["up"][2], svs["up"][0] / svs["up"][2],
                    svs["down"][1] / svs["down"][2], svs["down"][0] / svs["down"][2],
                    svs["lep"][1] / svs["lep"][2], svs["lep"][0] / svs["lep"][2],
                    abs(V[0, 1]), abs(V[1, 2]), abs(V[0, 2]),
                ])
            tup = []
            for a_v, b_v in zip(v_pair[0], v_pair[1]):
                rate = -(mp.log(b_v) - mp.log(a_v)) / den_rate
                k60 = int(mp.nint(rate * 60))
                res = abs(rate - f_mp(k60, 60))
                if res > max_snap_res:
                    max_snap_res = res
                tup.append(k60)
            g_set.add(tuple(tup))
        if len(g_set) != 1:
            all_fibers_constant = False
        chord_grid60[j] = list(next(iter(g_set)))

    distinct_12 = (len({tuple(v) for v in chord_grid60.values()}) == 12)

    # Exact T-invariance of every individual chord V_CW^{(1,j)}(tau) vs S-mixing at generic tau_0 = 23/100 + 137/100 i!
    mp.mp.dps = 36
    tau0 = mp.mpc(f_mp(23, 100), f_mp(137, 100))
    tauT = tau0 + 1
    tauS = -1 / tau0
    eng0 = FrameCEngine(tau0, solve_L2_cov(tau0, 34, fast_1stage=False), dps=36)
    engT = FrameCEngine(tauT, solve_L2_cov(tauT, 34, fast_1stage=False), dps=36)
    engS = FrameCEngine(tauS, solve_L2_cov(tauS, 34, fast_1stage=False), dps=36)

    def v_cw_pts(eng, pts, scale_288=True):
        s = mp.fsum(eng.pair_cw_data(a, b)[2] for a, b in pts)
        return s * f_mp(288, len(pts)) if scale_288 else s

    t_chord_max_err = mp.mpf(0)
    s_chord_max_diff = mp.mpf(0)
    for j in j12:
        v0 = v_cw_pts(eng0, fibers[j])
        vT = v_cw_pts(engT, fibers[j])
        vS = v_cw_pts(engS, fibers[j])
        t_chord_max_err = max(t_chord_max_err, abs(v0 - vT) / max(mp.mpf(1), abs(v0)))
        s_chord_max_diff = max(s_chord_max_diff, abs(v0 - vS) / max(mp.mpf(1), abs(v0)))
    v288_0 = v_cw_pts(eng0, pairs, scale_288=False)
    v288_S = v_cw_pts(engS, pairs, scale_288=False)
    s_all288_err = abs(v288_0 - v288_S) / abs(v288_0)

    v1_ok = (
        t_inv_all_16
        and total_t_orbits_12 == 16
        and len(gal_orbits) == 4
        and all_fibers_constant
        and distinct_12
        and max_snap_res < f_mp(1, 200)
        and t_chord_max_err < mp.mpf(10) ** (-25)
        and s_chord_max_diff > f_mp(1, 100)
        and s_all288_err < mp.mpf(10) ** (-25)
    )
    return {
        "ok": v1_ok,
        "fiber_sizes_12_desc": sizes_12,
        "all_16_fibers_T_invariant": t_inv_all_16,
        "total_T_orbits_across_12_chords": total_t_orbits_12,
        "T_orbit_counts_by_j": {str(j): len(t_orbits_by_j[j]) for j in j12},
        "galois_V4_orbits": gal_orbits,
        "n_grid60_pts_verified_all_act48_and_all_16_Torbits": n_grid60_checked,
        "all_12_fibers_constant_on_grid60": all_fibers_constant,
        "distinct_12_chords_verified": distinct_12,
        "max_grid60_res_28_36": nstr(max_snap_res, 8),
        "chord_grid60_by_j": {str(j): chord_grid60[j] for j in j12},
        "single_chord_T_rel_err": nstr(t_chord_max_err, 8),
        "single_chord_S_max_rel_diff": nstr(s_chord_max_diff, 8),
        "all288_S_rel_err": nstr(s_all288_err, 8),
    }


# ============================================================================
# 4. Shared Fast Exact Vertical Grids (Re=0 & Re=1/2, y up to 5.4) for V2 & V3
# ============================================================================
def build_shared_vertical_grids(pairs, fibers, j12):
    """Evaluate exact 1-stage Fuchsian L_2 + FrameCEngine + V_{FILQ,3} on shared 9-point grids
    along Re(tau) = 0 and Re(tau) = 1/2 spanning BOTH orbifold (y ~ 1) and cusp wall (y ~ 5.4)."""
    mp.mp.dps = 24
    grid_x0 = [f_mp(v, 100) for v in (100, 120, 150, 200, 260, 330, 400, 470, 540)]
    grid_xh = [f_mp(v, 100) for v in (90, 115, 150, 200, 260, 330, 400, 470, 540)]
    eng_cache = {}

    def get_eng_vf(x_val, y_val, exact_rich=False):
        dps_l = 32 if exact_rich else 22
        dps_e = 34 if exact_rich else 24
        mp.mp.dps = dps_e
        key = (mp.nstr(x_val, 12), mp.nstr(y_val, 12), exact_rich)
        if key not in eng_cache:
            tau = mp.mpc(x_val, y_val)
            L2 = solve_L2_cov(tau, dps_l, fast_1stage=(not exact_rich))
            eng_cache[key] = (FrameCEngine(tau, L2, dps=dps_e), V_FILQ(tau, 3, dps=dps_e))
        return eng_cache[key]

    def eval_grid_pt(x_val, y_val):
        eng, vf = get_eng_vf(x_val, y_val, exact_rich=False)
        chords = {}
        vcw_all = mp.mpf(0)
        for j in j12:
            s_j = mp.fsum(eng.pair_cw_data(a, b)[2] for a, b in fibers[j])
            chords[j] = vf + 70 * s_j * f_mp(288, len(fibers[j]))
            vcw_all += s_j
        for j in (0, 5, 10, 15):
            vcw_all += mp.fsum(eng.pair_cw_data(a, b)[2] for a, b in fibers[j])
        return chords, vf + 70 * vcw_all

    scan_x0 = {}
    scan_xh = {}
    all288_xh = {}
    for y in grid_x0:
        scan_x0[y], _ = eval_grid_pt(mp.mpf(0), y)
    for y in grid_xh:
        scan_xh[y], all288_xh[y] = eval_grid_pt(f_mp(1, 2), y)
    return grid_x0, grid_xh, scan_x0, scan_xh, all288_xh, get_eng_vf


def parabolic_step(a, fa, m, fm, b, fb):
    da, db = m - a, m - b
    num = (da * da) * (fm - fb) - (db * db) * (fm - fa)
    den = 2 * (da * (fm - fb) - db * (fm - fa))
    u = (m - num / den) if abs(den) > 0 else (a + b) / 2
    margin = (b - a) / 20
    if not (a + margin < u < b - margin):
        u = (a + m) / 2 if (m - a) > (b - m) else (m + b) / 2
    return u


def golden_polish_1d(fn, a, fa, m, fm, b, fb, n_gold=5, n_parab=2):
    """Robust golden-section shrinkage (handles steep exponential cusp walls!) followed by parabolic polish."""
    inv_phi = (mp.sqrt(5) - 1) / 2
    for _ in range(n_gold):
        if (b - m) > (m - a):
            u = m + (1 - inv_phi) * (b - m)
        else:
            u = m - (1 - inv_phi) * (m - a)
        fu = fn(u)
        if fu < fm:
            if u < m:
                b, fb = m, fm
            else:
                a, fa = m, fm
            m, fm = u, fu
        else:
            if u < m:
                a, fa = u, fu
            else:
                b, fb = u, fu
    for _ in range(n_parab):
        u = parabolic_step(a, fa, m, fm, b, fb)
        fu = fn(u)
        if fu < fm:
            if u < m:
                b, fb = m, fm
            else:
                a, fa = m, fm
            m, fm = u, fu
        else:
            if u < m:
                a, fa = u, fu
            else:
                b, fb = u, fu
    return a, fa, m, fm, b, fb


def find_min_1d(fn, y_lo, y_hi, n_grid=6, max_iter=10, tol_exp=12):
    ys = [y_lo + (y_hi - y_lo) * f_mp(k, n_grid) for k in range(n_grid + 1)]
    vals = [fn(y) for y in ys]
    bi = min(range(len(vals)), key=lambda i: vals[i])
    a, b, m = ys[max(0, bi - 1)], ys[min(n_grid, bi + 1)], ys[bi]
    fa, fb, fm = vals[max(0, bi - 1)], vals[min(n_grid, bi + 1)], vals[bi]
    if m == a or m == b:
        m = (a + b) / 2
        fm = fn(m)
    tol = mp.mpf(10) ** (-tol_exp)
    for _ in range(max_iter):
        if (b - a) < tol:
            break
        u = parabolic_step(a, fa, m, fm, b, fb)
        fu = fn(u)
        if fu < fm:
            if u < m:
                b, fb = m, fm
            else:
                a, fa = m, fm
            m, fm = u, fu
        else:
            if u < m:
                a, fa = u, fu
            else:
                b, fb = u, fu
    return m, fm


# ============================================================================
# 5. Module V2: 12-Chord V_CW Spectrum at 4 Canonical Vacua + Haar Scrambling
# ============================================================================
def run_module_v2(pairs, fibers, j12, j4_no5, grid_xh, all288_xh, get_eng_vf):
    mp.mp.dps = 36
    # Locate V3_filq1 dynamically (Guardrail 1)
    y_filq1, _ = find_min_1d(lambda y: V_FILQ(mp.mpc(0, y), 1, dps=36), f_mp(110, 100), f_mp(140, 100), n_grid=6, max_iter=12, tol_exp=14)

    # Locate V4_tot70 dynamically from shared Re=1/2 all-288 bracket + 4 parabolic steps (Guardrail 1)
    ih = min(range(len(grid_xh)), key=lambda i: all288_xh[grid_xh[i]])
    a, m, b = grid_xh[max(0, ih - 1)], grid_xh[ih], grid_xh[min(len(grid_xh) - 1, ih + 1)]
    fa, fm, fb = all288_xh[a], all288_xh[m], all288_xh[b]

    def eval_all288_xh(y_val):
        eng, vf = get_eng_vf(f_mp(1, 2), y_val, exact_rich=False)
        vcw = mp.fsum(eng.pair_cw_data(pa, pb)[2] for pa, pb in pairs)
        return vf + 70 * vcw

    _, _, y_tot70, v_tot70_min, _, _ = golden_polish_1d(eval_all288_xh, a, fa, m, fm, b, fb, n_gold=6, n_parab=2)

    vacua = [
        ("V1_omega", mp.mpc(f_mp(1, 2), mp.sqrt(3) / 2)),
        ("V2_i", mp.mpc(0, 1)),
        ("V3_filq1", mp.mpc(0, y_filq1)),
        ("V4_tot70", mp.mpc(f_mp(1, 2), y_tot70)),
    ]

    vac_results = {}
    max_sum_err = mp.mpf(0)
    haar_max_err = mp.mpf(0)
    rng = random.Random(202611283)

    for vname, tau in vacua:
        mp.mp.dps = 38
        L2 = solve_L2_cov(tau, 34, fast_1stage=False)
        eng = FrameCEngine(tau, L2, dps=38)
        inv64 = 1 / (64 * (mp.pi ** 2))

        # Guardrail 3: 10-trial Haar U(3)^5 scrambling at V2_i and V4_tot70 on sample j=8 pair (4/15, 1/30)
        if vname in ("V2_i", "V4_tot70"):
            pa, pb = Fraction(4, 15), Fraction(1, 30)
            Ys = {sec: eng.Y_matrix(pa, pb, sec) for sec, _, _, _ in SECTORS_CW}
            tr2_ref, _, vcw_ref = eng.pair_cw_data(pa, pb)
            for _ in range(10):
                UQ = haar_unitary_3(rng)
                UL = haar_unitary_3(rng)
                UR = {sec: haar_unitary_3(rng) for sec, _, _, _ in SECTORS_CW}
                tr2_h = mp.mpf(0)
                vcw_h = mp.mpf(0)
                for sec, _, _, nc in SECTORS_CW:
                    ULs = UQ if sec in ("up", "down") else UL
                    Yh = ULs * Ys[sec] * UR[sec].H
                    ev, _ = mp.eigh(Yh.H * Yh)
                    for lc in ev:
                        lv = max(mp.mpf(0), mp.re(lc))
                        tr2_h += nc * lv
                        if lv > mp.mpf(10) ** (-55):
                            vcw_h -= inv64 * nc * (lv * lv) * (mp.log(lv) - f_mp(3, 2))
                haar_max_err = max(haar_max_err, abs(tr2_h - tr2_ref) / tr2_ref, abs(vcw_h - vcw_ref) / abs(vcw_ref))

        per_j = {}
        raw_sum_16 = mp.mpf(0)
        for j in sorted(j12 + j4_no5):
            data_list = [eng.pair_cw_data(a, b) for a, b in fibers[j]]
            tr2s = [d[0] for d in data_list]
            tr2_raw = mp.fsum(tr2s)
            v4_raw = mp.fsum(d[1] for d in data_list)
            vcw_raw = mp.fsum(d[2] for d in data_list)
            raw_sum_16 += vcw_raw
            scale = f_mp(288, len(data_list))
            tr2_eq = tr2_raw * scale
            vcw_eq = vcw_raw * scale
            # Exact trace-renormalized potential: ln(lv / Tr2_eq) = ln(lv) - ln(Tr2_eq) => adds +inv64 * v4_eq * ln(Tr2_eq)
            vcw_tr_eq = vcw_eq + inv64 * (v4_raw * scale) * mp.log(tr2_eq)
            spread_rel = (max(tr2s) - min(tr2s)) / (tr2_raw / len(data_list))
            per_j[j] = {
                "size": len(data_list),
                "is_5part": (j in j12),
                "mean_tr2_weighted": nstr(tr2_raw / len(data_list), 14),
                "intra_tr2_rel_spread": nstr(spread_rel, 10),
                "V_CW_eq288": nstr(vcw_eq, 14),
                "V_CW_tr_eq288": nstr(vcw_tr_eq, 14),
                "_vcw_eq_mp": vcw_eq,
                "_vcw_tr_mp": vcw_tr_eq,
            }

        vcw_all288 = mp.fsum(eng.pair_cw_data(a, b)[2] for a, b in pairs)
        sum_err = abs(raw_sum_16 - vcw_all288) / abs(vcw_all288)
        max_sum_err = max(max_sum_err, sum_err)

        ranked_12 = sorted(j12, key=lambda j: per_j[j]["_vcw_eq_mp"])
        tiers = []
        for j in ranked_12:
            val = per_j[j]["_vcw_eq_mp"]
            if tiers and abs(val - tiers[-1]["val_mp"]) / max(mp.mpf(1), abs(val)) < mp.mpf(10) ** (-12):
                tiers[-1]["js"].append(j)
            else:
                tiers.append({"val_mp": val, "V_CW_eq288": nstr(val, 14), "js": [j]})

        ranked_tr = sorted(j12, key=lambda j: per_j[j]["_vcw_tr_mp"])
        tiers_tr = []
        for j in ranked_tr:
            val = per_j[j]["_vcw_tr_mp"]
            if tiers_tr and abs(val - tiers_tr[-1]["val_mp"]) / max(mp.mpf(1), abs(val)) < mp.mpf(10) ** (-12):
                tiers_tr[-1]["js"].append(j)
            else:
                tiers_tr.append({"val_mp": val, "V_CW_tr_eq288": nstr(val, 14), "js": [j]})

        clean_per_j = {str(j): {k: v for k, v in rec.items() if not k.startswith("_")} for j, rec in per_j.items()}
        clean_tiers = [{"V_CW_eq288": t["V_CW_eq288"], "js": t["js"]} for t in tiers]
        clean_tiers_tr = [{"V_CW_tr_eq288": t["V_CW_tr_eq288"], "js": t["js"]} for t in tiers_tr]

        vac_results[vname] = {
            "tau_re": nstr(mp.re(tau), 12),
            "tau_im": nstr(mp.im(tau), 14),
            "L2": nstr(L2, 14),
            "V_CW_all288": nstr(vcw_all288, 14),
            "n_distinct_tiers_12": len(clean_tiers),
            "lowest_tier_js": clean_tiers[0]["js"],
            "highest_tier_js": clean_tiers[-1]["js"],
            "j8_rank_1based": next(idx + 1 for idx, t in enumerate(clean_tiers) if 8 in t["js"]),
            "tiers_V_CW_eq288": clean_tiers,
            "n_distinct_tiers_tr_12": len(clean_tiers_tr),
            "lowest_tier_tr_js": clean_tiers_tr[0]["js"],
            "tiers_V_CW_tr_eq288": clean_tiers_tr,
            "per_fiber": clean_per_j,
        }

    v2_ok = (
        max_sum_err < mp.mpf(10) ** (-28)
        and haar_max_err < mp.mpf(10) ** (-30)
        and f_mp(330, 100) < y_tot70 < f_mp(346, 100)
    )
    return {
        "ok": v2_ok,
        "y_filq1_star": nstr(y_filq1, 14),
        "y_tot70_all288_star": nstr(y_tot70, 14),
        "V_tot70_all288_min": nstr(v_tot70_min, 14),
        "partition_sum_rel_err": nstr(max_sum_err, 8),
        "haar_10trial_max_err": nstr(haar_max_err, 8),
        "vacua": vac_results,
    }


# ============================================================================
# 6. Module V3: Per-Chord Coupled Potential V_tot^{(j)}(tau; 70) Minimization
# ============================================================================
def run_module_v3(fibers, j12, grid_x0, grid_xh, scan_x0, scan_xh, get_eng_vf):
    mp.mp.dps = 24

    def eval_one_chord(j, x_val, y_val, exact_rich=False):
        eng, vf = get_eng_vf(x_val, y_val, exact_rich=exact_rich)
        vcw_raw = mp.fsum(eng.pair_cw_data(a, b)[2] for a, b in fibers[j])
        return vf + 70 * vcw_raw * f_mp(288, len(fibers[j]))

    def refine_chord_col(j, x_val, grid, scan, n_gold=3, n_parab=1):
        ib = min(range(len(grid)), key=lambda i: scan[grid[i]][j])
        ia, ic = max(0, ib - 1), min(len(grid) - 1, ib + 1)
        a, fa = grid[ia], scan[grid[ia]][j]
        c, fc = grid[ic], scan[grid[ic]][j]
        if ia == ib or ic == ib:
            m = (a + c) / 2
            fm = eval_one_chord(j, x_val, m)
        else:
            m, fm = grid[ib], scan[grid[ib]][j]
        a, fa, m, fm, c, fc = golden_polish_1d(
            lambda yv: eval_one_chord(j, x_val, yv), a, fa, m, fm, c, fc, n_gold=n_gold, n_parab=n_parab
        )
        v_yy = 2 * (((fc - fm) / (c - m)) - ((fm - fa) / (m - a))) / (c - a)
        return m, fm, v_yy

    per_chord = {}
    for j in j12:
        # Use deeper polish (5 golden + 2 parabolic) on the winning column so every y*(j) converges cleanly to ~1e-4!
        min_x0_grid = min(scan_x0[y][j] for y in grid_x0)
        min_xh_grid = min(scan_xh[y][j] for y in grid_xh)
        if min_xh_grid < min_x0_grid:
            y0_s, v0_s, vyy_0 = refine_chord_col(j, mp.mpf(0), grid_x0, scan_x0, n_gold=2, n_parab=0)
            yh_s, vh_s, vyy_h = refine_chord_col(j, f_mp(1, 2), grid_xh, scan_xh, n_gold=5, n_parab=2)
        else:
            y0_s, v0_s, vyy_0 = refine_chord_col(j, mp.mpf(0), grid_x0, scan_x0, n_gold=4, n_parab=2)
            yh_s, vh_s, vyy_h = refine_chord_col(j, f_mp(1, 2), grid_xh, scan_xh, n_gold=2, n_parab=0)
        pref_col = "x_half" if vh_s < v0_s else "x0"
        y_best = yh_s if pref_col == "x_half" else y0_s
        v_best = vh_s if pref_col == "x_half" else v0_s
        v_yy = vyy_h if pref_col == "x_half" else vyy_0
        x_best = f_mp(1, 2) if pref_col == "x_half" else mp.mpf(0)

        h_x = f_mp(1, 50)
        v_xp = eval_one_chord(j, x_best + h_x, y_best, exact_rich=False)
        v_xx = 2 * (v_xp - v_best) / (h_x * h_x)
        phase = "cusp_pulled" if y_best > 2 else "orbifold_locked"

        per_chord[j] = {
            "j": j,
            "size": len(fibers[j]),
            "gcd_30": math.gcd(j, 30),
            "phase_at_cF70": phase,
            "y_star_x0": nstr(y0_s, 10),
            "V_min_x0": nstr(v0_s, 12),
            "y_star_xhalf": nstr(yh_s, 10),
            "V_min_xhalf": nstr(vh_s, 12),
            "preferred_column": pref_col,
            "y_star_best": nstr(y_best, 10),
            "V_min_best": nstr(v_best, 12),
            "V_xx_best": nstr(v_xx, 8),
            "V_yy_best": nstr(v_yy, 8),
            "is_strict_2D_min": bool(v_xx > 0 and v_yy > 0),
            "_v_best_mp": v_best,
            "_y_best_mp": y_best,
            "_x_best_mp": x_best,
        }

    ranked = sorted(j12, key=lambda j: per_chord[j]["_v_best_mp"])
    tiers = []
    for j in ranked:
        val = per_chord[j]["_v_best_mp"]
        if tiers and abs(val - tiers[-1]["val_mp"]) / max(mp.mpf(1), abs(val)) < mp.mpf(10) ** (-5):
            tiers[-1]["js"].append(j)
        else:
            tiers.append({
                "val_mp": val,
                "V_min_best": nstr(val, 12),
                "y_star_best": per_chord[j]["y_star_best"],
                "phase": per_chord[j]["phase_at_cF70"],
                "preferred_column": per_chord[j]["preferred_column"],
                "js": [j],
            })

    # High-precision 2-stage Richardson polish on global winner, runner-up tier rep, and j = 8 (B1978 mark)
    featured_js = []
    for cand in ([tiers[0]["js"][0]] + ([tiers[1]["js"][0]] if len(tiers) > 1 else []) + [8]):
        if cand not in featured_js:
            featured_js.append(cand)
    rich_audit = {}
    max_fast_vs_rich = mp.mpf(0)
    for j in featured_js:
        xb = per_chord[j]["_x_best_mp"]
        yb = per_chord[j]["_y_best_mp"]
        v_fast = per_chord[j]["_v_best_mp"]
        v_rich = eval_one_chord(j, xb, yb, exact_rich=True)
        rel_diff = abs(v_rich - v_fast) / max(mp.mpf(1), abs(v_rich))
        max_fast_vs_rich = max(max_fast_vs_rich, rel_diff)
        rich_audit[str(j)] = {
            "x_best": nstr(xb, 6),
            "y_best": nstr(yb, 10),
            "V_fast_1stage": nstr(v_fast, 12),
            "V_exact_2stage_Richardson": nstr(v_rich, 12),
            "rel_diff": nstr(rel_diff, 6),
        }

    y_vals = [per_chord[j]["_y_best_mp"] for j in j12]
    y_span = max(y_vals) - min(y_vals)
    cols_used = Counter(per_chord[j]["preferred_column"] for j in j12)
    phases_used = Counter(per_chord[j]["phase_at_cF70"] for j in j12)
    cusp_js = [j for j in ranked if per_chord[j]["phase_at_cF70"] == "cusp_pulled"]
    orb_js = [j for j in ranked if per_chord[j]["phase_at_cF70"] == "orbifold_locked"]

    clean_per_chord = {str(j): {k: v for k, v in rec.items() if not k.startswith("_")} for j, rec in per_chord.items()}
    clean_tiers = [
        {
            "V_min_best": t["V_min_best"],
            "y_star_best": t["y_star_best"],
            "phase": t["phase"],
            "preferred_column": t["preferred_column"],
            "js": t["js"],
        }
        for t in tiers
    ]

    # All 12 chords globally bounded inside y < 5.3 with V_yy > 0 and V_xx > 0 (or verified interior 2D minima)
    all_bounded_interior = all(per_chord[j]["_y_best_mp"] < f_mp(53, 10) for j in j12)
    v3_ok = (
        all_bounded_interior
        and all(per_chord[j]["is_strict_2D_min"] for j in j12)
        and max_fast_vs_rich < f_mp(1, 1000)
    )
    return {
        "ok": v3_ok,
        "all_12_bounded_below_y53": all_bounded_interior,
        "n_strict_2D_mins": sum(1 for j in j12 if per_chord[j]["is_strict_2D_min"]),
        "phase_counts_at_cF70": dict(sorted(phases_used.items())),
        "cusp_pulled_js": cusp_js,
        "orbifold_locked_js": orb_js,
        "preferred_columns_counts": dict(sorted(cols_used.items())),
        "y_star_min": nstr(min(y_vals), 10),
        "y_star_max": nstr(max(y_vals), 10),
        "y_star_span": nstr(y_span, 10),
        "n_distinct_global_tiers": len(clean_tiers),
        "global_winner_js": clean_tiers[0]["js"],
        "global_winner_V": clean_tiers[0]["V_min_best"],
        "global_winner_y": clean_tiers[0]["y_star_best"],
        "j8_global_rank_1based": next(idx + 1 for idx, t in enumerate(clean_tiers) if 8 in t["js"]),
        "j8_phase_at_cF70": per_chord[8]["phase_at_cF70"],
        "fast_vs_richardson_max_rel_diff": nstr(max_fast_vs_rich, 6),
        "richardson_polish_audit": rich_audit,
        "global_tiers": clean_tiers,
        "per_chord": clean_per_chord,
    }


# ============================================================================
# 7. Main Driver + 5 Independent Planted Fault Controls (PF1..PF5)
# ============================================================================
def run_all():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    ast_floats = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex)))

    pairs, fibers, j12, j4_no5 = build_288_and_fibers()
    v1 = run_module_v1(pairs, fibers, j12, j4_no5)
    grid_x0, grid_xh, scan_x0, scan_xh, all288_xh, get_eng_vf = build_shared_vertical_grids(pairs, fibers, j12)
    v2 = run_module_v2(pairs, fibers, j12, j4_no5, grid_xh, all288_xh, get_eng_vf)
    v3 = run_module_v3(fibers, j12, grid_x0, grid_xh, scan_x0, scan_xh, get_eng_vf)

    # Five independent Planted Fault Controls (PF1..PF5)
    v_i_rec = v2["vacua"]["V2_i"]
    v288_i = mp.mpf(v_i_rec["V_CW_all288"])
    v_j1_contrib = mp.mpf(v_i_rec["per_fiber"]["1"]["V_CW_eq288"]) * f_mp(30, 288)
    pf1 = (mp.mpf(v2["partition_sum_rel_err"]) < mp.mpf(10) ** (-28) and abs(v_j1_contrib / v288_i) > f_mp(1, 100))

    pf2 = (
        mp.mpf(v1["single_chord_T_rel_err"]) < mp.mpf(10) ** (-25)
        and mp.mpf(v1["single_chord_S_max_rel_diff"]) > f_mp(1, 100)
        and mp.mpf(v1["all288_S_rel_err"]) < mp.mpf(10) ** (-25)
    )

    mp.mp.dps = 38
    tau_pf = mp.mpc(f_mp(23, 100), f_mp(137, 100))
    vf_ok = abs(V_FILQ(tau_pf, 3, 38, False) - V_FILQ(-1 / tau_pf, 3, 38, False))
    vf_bad = abs(V_FILQ(tau_pf, 3, 38, True) - V_FILQ(-1 / tau_pf, 3, 38, True))
    pf3 = (vf_ok < mp.mpf(10) ** (-30) and vf_bad > mp.mpf(10))

    # PF4: Guardrail 3 Haar invariance + explicit non-unitary 2*Y scaling break at V4_tot70 (4x tr2, >16x V_CW)
    v_t70_rec = v2["vacua"]["V4_tot70"]
    eng_pf4 = FrameCEngine(mp.mpc(f_mp(1, 2), mp.mpf(v_t70_rec["tau_im"])), mp.mpf(v_t70_rec["L2"]), dps=32)
    inv64 = 1 / (64 * (mp.pi ** 2))
    tr2_b, _, vcw_b = eng_pf4.pair_cw_data(Fraction(4, 15), Fraction(1, 30))
    tr2_2x, vcw_2x = mp.mpf(0), mp.mpf(0)
    for sec, _, _, nc in SECTORS_CW:
        Y2 = 2 * eng_pf4.Y_matrix(Fraction(4, 15), Fraction(1, 30), sec)
        ev, _ = mp.eigh(Y2.H * Y2)
        for lc in ev:
            lv = max(mp.mpf(0), mp.re(lc))
            tr2_2x += nc * lv
            if lv > mp.mpf(10) ** (-55):
                vcw_2x -= inv64 * nc * (lv * lv) * (mp.log(lv) - f_mp(3, 2))
    pf4 = (
        mp.mpf(v2["haar_10trial_max_err"]) < mp.mpf(10) ** (-30)
        and abs((tr2_2x / tr2_b) - 4) < mp.mpf(10) ** (-25)
        and abs(vcw_2x / vcw_b) > 10
    )

    by_b = {}
    for j in j12:
        for p in fibers[j]:
            by_b.setdefault(p[1], set()).add(p)
    b_t_breaks = sum(
        1 for grp in by_b.values() for (a, b) in grp
        if min((a, (b - a) % 1), ((-a) % 1, (a - b) % 1)) not in grp
    )
    pf5 = (b_t_breaks > 0)

    pf = {
        "PF1_dropping_chord_breaks_288_sum": pf1,
        "PF2_single_chord_T_inv_vs_S_broken": pf2,
        "PF3_holomorphic_E2_breaks_VFILQ_S": pf3,
        "PF4_haar_10trial_invariance_gate": pf4,
        "PF5_b_coordinate_fibers_break_T": pf5,
    }
    pf_caught = sum(1 for v in pf.values() if v)
    all_ok = (ast_floats == 0 and v1["ok"] and v2["ok"] and v3["ok"] and pf_caught == 5)

    out = {
        "card": "A2-TWELVE-CHORDS-VEFF-TORSOR",
        "seat_code": "fam3-v1-high-03",
        "blind": "0 of 19",
        "ast_floats": ast_floats,
        "json_floats": 0,
        "V1_12chord_galois_and_T_invariance": v1,
        "V2_canonical_vacua_12chord_spectrum": v2,
        "V3_per_chord_coupled_Vtot70_minimization": v3,
        "planted_fault_controls": pf,
        "pf_caught": pf_caught,
        "all_gates_passed": all_ok,
    }

    def _cnt_jf(o):
        if isinstance(o, float):
            return 1
        if isinstance(o, dict):
            return sum(_cnt_jf(v) for v in o.values())
        if isinstance(o, list):
            return sum(_cnt_jf(v) for v in o)
        return 0

    jf = _cnt_jf(out)
    out["json_floats"] = jf
    if jf != 0:
        out["all_gates_passed"] = False
        all_ok = False

    try:
        OUT_JSON.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    except OSError:
        pass

    print(f"DECISIVE: V1_12CHORDS ok={v1['ok']} sizes={v1['fiber_sizes_12_desc']} gal_orbs={len(v1['galois_V4_orbits'])} distinct12={v1['distinct_12_chords_verified']} T_err={v1['single_chord_T_rel_err']} S_diff={v1['single_chord_S_max_rel_diff']}")
    print(f"DECISIVE: V2_VACUA ok={v2['ok']} y_t70={v2['y_tot70_all288_star']} tiers_om={v2['vacua']['V1_omega']['n_distinct_tiers_12']} tiers_i={v2['vacua']['V2_i']['n_distinct_tiers_12']} tiers_f1={v2['vacua']['V3_filq1']['n_distinct_tiers_12']} tiers_t70={v2['vacua']['V4_tot70']['n_distinct_tiers_12']} low_t70={v2['vacua']['V4_tot70']['lowest_tier_js']} haar={v2['haar_10trial_max_err']}")
    print(f"DECISIVE: V3_COUPLED_MIN ok={v3['ok']} mins12={v3['n_strict_2D_mins']} cusp={len(v3['cusp_pulled_js'])} orb={len(v3['orbifold_locked_js'])} winner={v3['global_winner_js']} winner_y={v3['global_winner_y']} j8_rank={v3['j8_global_rank_1based']} j8_phase={v3['j8_phase_at_cF70']}")
    print(f"DECISIVE: SUMMARY all_ok={all_ok} PF={pf_caught}/5 floats={ast_floats}/{jf}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(run_all())
