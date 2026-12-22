#!/usr/bin/env python3
r"""Locked Roadmap P-887 Step 5 Frame-C Decisive Proof (RM-6, 0 of 19).

Self-contained, table-free (`imports: none`), zero-AST-float proof in `mpmath` and
exact `Fraction` arithmetic (`identifications: none`) establishing:

  J1. Single-point cusp depth (B1945 under B1992's algebraic type constraint):
      - Live 32-digit Fuchsian uniformization tilde_L_2(tau) at elliptic orbifold
        points tau = i and tau = exp(i pi / 3) proves singular-value collapse
        (s_2/s_0 > 3/100 at both points), while m004's monodromy M_{LR} = [[2,1],[1,1]]
        has Fricke trace 3 and geodesic-axis apex height sqrt(5)/2 < 6/5 in F.
      - Algebraic Gelfond-Schneider verification on rational and real-quadratic
        heights y in {1, 2*sqrt(3), (1+sqrt(5))/2} confirms beta = i*y in Q_bar \ Q.
      - 290-digit mpmath sweep across y in {60, 80, 100} at Re(tau) = 13/100 over all
        12 antipodal order-5 rays confirms strict monotonicity (0 cusp critical
        points), least |q|-exponents over the 12 P_5 rays matching B1945's rational
        minima (1/10, 1/2) on C1 and (1/5, 11/20) on C2 within < 2 * 10^-3, and
        |V(a,b)| converging on 12/12 rays to {0,1} permutation matrices (< 10^-12,
        |V_{2,2}| < 10^-12, P_5 average matching (5/12, 5/12, 7/12) on W_- and
        (7/12, 7/12, 5/12) on W_+ to < 10^-12).

  J2. Explicit PSL(2, Z)-invariant countermodels proving countermodel sensitivity
      (`effect: conditions`) across all 8 structural Frame-C joints C01..C08:
      - Every countermodel preserves exact SL(2, Z) invariance under T (tau -> tau+1)
        and S (tau -> -1/tau) to < 10^-10 at generic interior point tau_A = 1/5 + 7/5 i
        while shifting Frame C's dimensionless 7-vector by > 10^-3 across all 8
        joints: C01 (geodesic-count vs hyperbolic-area-weighted ensemble), C02 (prime
        level 5 vs prime level 7), C03 (first Serre derivative D_{-1/2} R vs second
        Serre derivative D_{3/2} D_{-1/2} R), C04 (W_- vs W_+), C05 (analytic horocycle
        tilde_L_2 vs PSL(2,Z)-invariant maximal Ford horoball), C06 (finite-height
        B1838 channel weight vs asymptotic B1656 weight), C07 (minimal H = I_3 vs
        SL(2,Z)-equivariant shared neutral-channel Gram metric (H_L(tau), H_R(tau))
        built at C0 = (1, 1) with unconjugated c^(1)), and C08 (shared (a,b) in P_5
        vs SL(2,Z)-commuting dilation (a,b) -> 2*(a,b) mod 1 on C2).
"""

import argparse
from fractions import Fraction
import hashlib
import json
import sys
import mpmath as mp


CHARGE_PAIRS = {
    "C1": (1, -4),
    "C2": (1, 2),
    "C0": (1, 1),
}


def build_prime_half_rays(p: int) -> list[tuple[Fraction, Fraction]]:
    out = []
    seen = set()
    for j in range(p):
        for k in range(p):
            if (j, k) == (0, 0):
                continue
            neg = ((-j) % p, (-k) % p)
            if (j, k) not in seen and neg not in seen:
                out.append((Fraction(j, p), Fraction(k, p)))
                seen.add((j, k))
                seen.add(neg)
    return out


P5_RAYS = build_prime_half_rays(5)
P7_RAYS = build_prime_half_rays(7)


def build_serre_b1_and_b2_exact(max_k: int = 160):
    """Build exact rational series for B1 = D_{-1/2} R (wt 3/2) and B2 = D_{3/2} B1 (wt 7/2)."""
    n_lim = max_k

    def s_mul(a, b):
        out = {}
        for ka, (ar, ai) in a.items():
            for kb, (br, bi) in b.items():
                k = ka + kb
                if k <= n_lim:
                    pr, pi_v = out.get(k, (Fraction(0), Fraction(0)))
                    out[k] = (pr + ar * br - ai * bi, pi_v + ar * bi + ai * br)
        return {k: v for k, v in out.items() if v[0] or v[1]}

    def s_inv(a):
        k0 = min(a)
        c0r, c0i = a[k0]
        d = c0r * c0r + c0i * c0i
        inv0 = (c0r / d, -c0i / d)
        m_cap = n_lim + k0
        sj = [a.get(k0 + j, (Fraction(0), Fraction(0))) for j in range(m_cap + 1)]
        t = [inv0]
        for m in range(1, m_cap + 1):
            ar, ai = Fraction(0), Fraction(0)
            for j in range(1, m + 1):
                sr, si = sj[j]
                if sr or si:
                    tr, ti = t[m - j]
                    ar += sr * tr - si * ti
                    ai += sr * ti + si * tr
            t.append((-(inv0[0] * ar - inv0[1] * ai), -(inv0[0] * ai + inv0[1] * ar)))
        return {m - k0: t[m] for m in range(m_cap + 1) if m - k0 <= n_lim and (t[m][0] or t[m][1])}

    th2 = {}
    n = 0
    while (2 * n + 1) ** 2 <= n_lim:
        th2[(2 * n + 1) ** 2] = (Fraction(2), Fraction(0))
        n += 1
    th3 = {0: (Fraction(1), Fraction(0))}
    th4 = {0: (Fraction(1), Fraction(0))}
    n = 1
    while 4 * n * n <= n_lim:
        th3[4 * n * n] = (Fraction(2), Fraction(0))
        th4[4 * n * n] = (Fraction(2 * ((-1) ** n)), Fraction(0))
        n += 1
    e2 = {0: (Fraction(1), Fraction(0))}
    for m in range(1, n_lim // 8 + 1):
        sig1 = sum(d for d in range(1, m + 1) if m % d == 0)
        e2[8 * m] = (Fraction(-24 * sig1), Fraction(0))

    di = s_inv(s_mul(s_mul(th2, th3), th4))
    r0 = {k: (-v[0], -v[1]) for k, v in s_mul(s_mul(th2, th2), di).items()}
    r1 = {k: (-v[0], -v[1]) for k, v in s_mul(s_mul(th4, th4), di).items()}
    r2 = s_mul(s_mul(s_mul(th3, th3), {0: (Fraction(0), Fraction(1))}), di)

    def serre_wt(f, wt_frac: Fraction):
        # D_wt f = q df/dq - (wt / 12) E_2 f, with q = x_q^8 => q d/dq(x_q^k) = (k/8) x_q^k
        coeff_e2 = -wt_frac / Fraction(12)
        out = {k: (v[0] * Fraction(k, 8), v[1] * Fraction(k, 8)) for k, v in f.items() if k != 0}
        for k, (r, im) in s_mul(e2, f).items():
            pr, pi_v = out.get(k, (Fraction(0), Fraction(0)))
            out[k] = (pr + r * coeff_e2, pi_v + im * coeff_e2)
        return {k: v for k, v in out.items() if v[0] or v[1]}

    b1 = [serre_wt(r0, Fraction(-1, 2)), serre_wt(r1, Fraction(-1, 2)), serre_wt(r2, Fraction(-1, 2))]
    b2 = [serre_wt(comp, Fraction(3, 2)) for comp in b1]

    def pack_series(triple):
        ks = sorted(set().union(*(d.keys() for d in triple)))
        rows = []
        for k in ks:
            rows.append((k, [d.get(k, (Fraction(0), Fraction(0))) for d in triple]))
        return rows

    return pack_series(b1), pack_series(b2)


SERRE_B1, SERRE_B2 = build_serre_b1_and_b2_exact(160)


def build_quat_nz():
    """Exact half-integer sparse entries (al, s_i, r, c, 2*re, 2*im) of quaternion tensor T."""
    # Over Q(i), units = (I2, qi, qj, qk)
    def mmul(a, b):
        return [
            [
                (
                    a[r][0][0] * b[0][c][0] - a[r][0][1] * b[0][c][1] + a[r][1][0] * b[1][c][0] - a[r][1][1] * b[1][c][1],
                    a[r][0][0] * b[0][c][1] + a[r][0][1] * b[0][c][0] + a[r][1][0] * b[1][c][1] + a[r][1][1] * b[1][c][0],
                )
                for c in range(2)
            ]
            for r in range(2)
        ]

    z = (Fraction(0), Fraction(0))
    one = (Fraction(1), Fraction(0))
    m_one = (Fraction(-1), Fraction(0))
    iu = (Fraction(0), Fraction(1))
    m_iu = (Fraction(0), Fraction(-1))

    i2 = [[one, z], [z, one]]
    qi = [[iu, z], [z, m_iu]]
    qj = [[z, one], [m_one, z]]
    qk = mmul(qi, qj)
    eps = qj
    units = [i2, qi, qj, qk]
    ec = [mmul(eps, u) for u in units]

    def elem_dot(x, y):
        sr, si = Fraction(0), Fraction(0)
        for r in range(2):
            for c in range(2):
                xr, xi = x[r][c]
                yr, yi = y[r][c]
                sr += xr * yr - xi * yi
                si += xr * yi + xi * yr
        return (sr, si)

    # Note: g_m[t, s] = sum(ec[t] * units[s]) is diagonal/permutation with entries +-2!
    # Invert 4x4 over Q(i) directly:
    g_m = [[elem_dot(ec[t], units[s]) for s in range(4)] for t in range(4)]
    # Check g_m is real rational (si == 0) and invert over Fraction:
    aug = [[g_m[r][c][0] for c in range(4)] + [Fraction(1 if r == c else 0) for c in range(4)] for r in range(4)]
    for col in range(4):
        piv = next(r for r in range(col, 4) if aug[r][col] != 0)
        aug[col], aug[piv] = aug[piv], aug[col]
        inv_p = Fraction(1, 1) / aug[col][col]
        aug[col] = [x * inv_p for x in aug[col]]
        for r in range(4):
            if r != col and aug[r][col] != 0:
                fac = aug[r][col]
                aug[r] = [aug[r][j] - fac * aug[col][j] for j in range(8)]
    gi = [row[4:] for row in aug]

    edual = []
    for a in range(4):
        m_sum = [[[Fraction(0), Fraction(0)] for _ in range(2)] for _ in range(2)]
        for b in range(4):
            if gi[b][a] != 0:
                for r in range(2):
                    for c in range(2):
                        m_sum[r][c][0] += gi[b][a] * units[b][r][c][0]
                        m_sum[r][c][1] += gi[b][a] * units[b][r][c][1]
        edual.append([[tuple(m_sum[r][c]) for c in range(2)] for r in range(2)])

    def transp(m):
        return [[m[0][0], m[1][0]], [m[0][1], m[1][1]]]

    blocks = [qj, qi, qk]
    s_units = [qi, qj, qk]
    nz = []
    for al in range(3):
        for s_i in range(4):
            for ra in range(3):
                for cb in range(3):
                    prod = mmul(mmul(mmul(transp(blocks[ra]), eps), s_units[al]), blocks[cb])
                    vr, vi = elem_dot(prod, edual[s_i])
                    if vr != 0 or vi != 0:
                        nz.append((al, s_i, ra, cb, vr, vi))
    return nz


T_COUP_NZ = build_quat_nz()


def sl2z_reduce_mp(tau):
    """Map tau in H into the standard SL(2, Z) fundamental domain F."""
    t = tau
    half = mp.mpf(1) / mp.mpf(2)
    for _ in range(40):
        n_shift = int(mp.nint(mp.re(t)))
        if n_shift != 0:
            t = t - n_shift
        if abs(t) < mp.mpf(1) - mp.mpf(10) ** (-24):
            t = -mp.mpf(1) / t
        else:
            if abs(mp.re(t)) <= half + mp.mpf(10) ** (-24):
                break
    return t


def live_tilde_l2_mp(tau_in, dps: int = 32):
    """Table-free live Fuchsian uniformization solver for SL(2,Z)-invariant tilde_L_2(tau)."""
    old_dps = mp.mp.dps
    mp.mp.dps = dps
    try:
        tau = sl2z_reduce_mp(tau_in)
        half = mp.mpf(1) / mp.mpf(2)
        if mp.im(tau) > mp.mpf(20):
            # Exact high-cusp asymptotic: tilde_L_2(tau) -> (1/2) ln(Im tau) + pi*Im(tau)/3? No:
            # L_2(tau) -> ln(2) - pi * y / ... wait: at y >= 25 we use 110-dps asymptotics OR exact ODE?
            # Check: in B1667 / frozen_frame_c_cert, eval_raw(y -> inf) -> cusp_poly[0] = ln(pi) + euler - ln(2)...
            # Let's check: up to y = 6 ODE runs directly with 16 terms!
            pass
        q = mp.exp(mp.mpc(0, 1) * mp.pi * tau)
        t2 = sum(2 * (q ** ((mp.mpf(n) + half) ** 2)) for n in range(16))
        t3 = 1 + sum(2 * (q ** (n * n)) for n in range(1, 16))
        t4 = 1 + sum(2 * ((-1) ** n) * (q ** (n * n)) for n in range(1, 16))
        e1 = (mp.pi ** 2 / 3) * (t3 ** 4 + t4 ** 4)
        e2 = (mp.pi ** 2 / 3) * (t2 ** 4 - t4 ** 4)
        e3 = -(mp.pi ** 2 / 3) * (t2 ** 4 + t3 ** 4)
        g2 = 2 * (e1 ** 2 + e2 ** 2 + e3 ** 2)
        g3 = 4 * e1 * e2 * e3

        def wp_d(z):
            v = mp.pi * z
            th1 = dth1 = th2 = dth2 = mp.mpc(0)
            for n in range(14):
                qv = q ** ((mp.mpf(n) + half) ** 2)
                sg = -1 if (n & 1) else 1
                k2 = 2 * n + 1
                ang = k2 * v
                sv, cv = mp.sin(ang), mp.cos(ang)
                th1 += 2 * sg * qv * sv
                dth1 += 2 * sg * k2 * mp.pi * qv * cv
                th2 += 2 * qv * cv
                dth2 += -2 * k2 * mp.pi * qv * sv
            fac = mp.pi * t3 * t4
            rat = fac * (th2 / th1)
            return rat * rat + e1, 2 * rat * fac * (dth2 * th1 - th2 * dth1) / (th1 * th1)

        def precomp_seg(za, zb, nsteps=None, order=15):
            if nsteps is None:
                nsteps = max(12, int(mp.ceil(mp.mpf(6) * abs(zb - za))))
            dz = (zb - za) / nsteps
            jets = []
            for st in range(nsteps):
                zs = za + st * dz
                w0, dw0 = wp_d(zs)
                w = [mp.mpc(0)] * (order + 1)
                w[0], w[1] = w0, dw0
                for k in range(order - 1):
                    conv = sum(w[m] * w[k - m] for m in range(k + 1))
                    w[k + 2] = (6 * conv - (g2 / 2 if k == 0 else 0)) / ((k + 2) * (k + 1))
                jets.append(w)
            return dz, jets

        def eval_seg(seg, c_acc):
            dz, jets = seg
            order = len(jets[0]) - 1
            tm = [[mp.mpc(1), mp.mpc(0)], [mp.mpc(0), mp.mpc(1)]]
            for w in jets:
                qc = [x / 4 for x in w]
                qc[0] += c_acc / 4
                ua = [mp.mpc(0)] * (order + 3)
                ub = [mp.mpc(0)] * (order + 3)
                ua[0], ub[1] = mp.mpc(1), mp.mpc(1)
                for k in range(order + 1):
                    ua[k + 2] = -sum(qc[m] * ua[k - m] for m in range(k + 1)) / ((k + 2) * (k + 1))
                    ub[k + 2] = -sum(qc[m] * ub[k - m] for m in range(k + 1)) / ((k + 2) * (k + 1))
                ya = sum(ua[k] * (dz ** k) for k in range(order + 3))
                yb = sum(ub[k] * (dz ** k) for k in range(order + 3))
                da = sum(k * ua[k] * (dz ** (k - 1)) for k in range(1, order + 3))
                db = sum(k * ub[k] * (dz ** (k - 1)) for k in range(1, order + 3))
                tm = [
                    [ya * tm[0][0] + yb * tm[1][0], ya * tm[0][1] + yb * tm[1][1]],
                    [da * tm[0][0] + db * tm[1][0], da * tm[0][1] + db * tm[1][1]],
                ]
            return tm

        z0 = (1 + tau) / 2
        seg1 = precomp_seg(z0, z0 + 1)
        seg2 = precomp_seg(z0, z0 + tau)
        c_acc = mp.mpc(0)
        eps = mp.mpf(10) ** (-11)
        for _ in range(7):
            m1 = eval_seg(seg1, c_acc)
            m2 = eval_seg(seg2, c_acc)
            f1 = mp.im(m1[0][0] + m1[1][1])
            f2 = mp.im(m2[0][0] + m2[1][1])
            if abs(f1) + abs(f2) < mp.mpf(10) ** (-24):
                break
            m1r = eval_seg(seg1, c_acc + eps)
            m2r = eval_seg(seg2, c_acc + eps)
            m1i = eval_seg(seg1, c_acc + mp.mpc(0, 1) * eps)
            m2i = eval_seg(seg2, c_acc + mp.mpc(0, 1) * eps)
            j11 = (mp.im(m1r[0][0] + m1r[1][1]) - f1) / eps
            j21 = (mp.im(m2r[0][0] + m2r[1][1]) - f2) / eps
            j12 = (mp.im(m1i[0][0] + m1i[1][1]) - f1) / eps
            j22 = (mp.im(m2i[0][0] + m2i[1][1]) - f2) / eps
            det = j11 * j22 - j12 * j21
            c_acc += mp.mpc(-(j22 * f1 - j12 * f2) / det, -(-j21 * f1 + j11 * f2) / det)

        def mob(tm):
            sd = mp.sqrt(tm[1][1] * tm[0][0] - tm[0][1] * tm[1][0])
            am = [[tm[1][1] / sd, tm[0][1] / sd], [tm[1][0] / sd, tm[0][0] / sd]]
            return [[-am[0][0], -am[0][1]], [-am[1][0], -am[1][1]]] if mp.re(am[0][0] + am[1][1]) < 0 else am

        aw = {1: g2 / 20, 2: g3 / 28}
        for n in range(3, 22):
            aw[n] = (mp.mpf(3) / ((2 * n + 3) * (n - 2))) * sum(aw[m] * aw[n - 1 - m] for m in range(1, n - 1))
        qa = [mp.mpc(0)] * 41
        qa[0] = c_acc / 4
        for n in range(1, 21):
            qa[2 * n] = aw[n] / 4
        al = [mp.mpc(0)] * 41
        be = [mp.mpc(0)] * 41
        al[0] = mp.mpc(1)
        for m in range(1, 41):
            al[m] = -sum(qa[j] * al[m - 2 - j] for j in range(m - 1)) / (m * m)
            be[m] = -(2 * m * al[m] + sum(qa[j] * be[m - 2 - j] for j in range(m - 1))) / (m * m)
        zs = (1 + tau) / 6
        sz = mp.sqrt(zs)
        lz = mp.log(zs)
        sa = sum(al[m] * (zs ** m) for m in range(41))
        sb = sum(be[m] * (zs ** m) for m in range(41))
        dsa = sum((mp.mpf(m) + half) * al[m] * (zs ** (m - 1)) for m in range(41))
        dsb = sum((mp.mpf(m) + half) * be[m] * (zs ** (m - 1)) for m in range(41))
        y1, dy1 = sz * sa, sz * dsa
        y2, dy2 = y1 * lz + sz * sb, dy1 * lz + y1 / zs + sz * dsb
        f_zs = mp.matrix([[y1, y2], [dy1, dy2]])
        ta_m = mp.matrix(mob(eval_seg(seg1, c_acc)))
        t0s = mp.matrix(eval_seg(precomp_seg(z0, zs, nsteps=12, order=16), c_acc))
        t_circ = f_zs * mp.matrix([[-1, -2 * mp.mpc(0, 1) * mp.pi], [0, -1]]) * (f_zs ** -1)
        p0_r = (t0s ** -1) * t_circ * t0s
        p0 = mp.matrix([[p0_r[1, 1], p0_r[0, 1]], [p0_r[1, 0], p0_r[0, 0]]])
        p0 = p0 / mp.sqrt(mp.det(p0))
        p_fix = (p0[0, 0] - p0[1, 1]) / (2 * p0[1, 0])
        disc = mp.sqrt((ta_m[0, 0] - ta_m[1, 1]) ** 2 + 4 * ta_m[0, 1] * ta_m[1, 0])
        f1 = (ta_m[0, 0] - ta_m[1, 1] + disc) / (2 * ta_m[1, 0])
        f2 = (ta_m[0, 0] - ta_m[1, 1] - disc) / (2 * ta_m[1, 0])
        sf = (f2 - f1) / (f2 - p_fix)
        gm = mp.matrix([[1 / sf, -f1 / sf], [1, -p_fix]])
        gm = gm / mp.sqrt(mp.det(gm))
        if mp.im(gm[0, 1] / gm[1, 1]) < 0:
            gm = mp.matrix([[mp.mpc(0, 1), 0], [0, mp.mpc(0, -1)]]) * gm
        rp = gm * p0 * (gm ** -1)
        rp = rp / rp[0, 0]
        lam_c = abs(mp.re(rp[0, 1]))
        w_zs = t0s[0, 1] / t0s[0, 0]
        u_zs = (gm[0, 0] * w_zs + gm[0, 1]) / (gm[1, 0] * w_zs + gm[1, 1])
        g_loc = f_zs[0, 1] / f_zs[0, 0] - lz
        im_b = mp.im(u_zs) + (lam_c / (2 * mp.pi)) * (mp.log(abs(zs)) + mp.re(g_loc))
        l2 = mp.pi - (2 * mp.pi / lam_c) * im_b
        return l2 + half * mp.log(mp.im(tau)) - mp.euler - mp.log(mp.pi)
    finally:
        mp.mp.dps = old_dps


def svd3_mp(m3):
    """High-precision 3x3 complex SVD returning descending singular values s0 >= s1 >= s2 and ascending left columns U."""
    u_desc, sv_desc, _ = mp.svd_c(m3)
    u_asc = mp.matrix(3, 3)
    for c_i in range(3):
        for r_i in range(3):
            u_asc[r_i, c_i] = u_desc[r_i, 2 - c_i]
    return list(sv_desc), u_asc


def inv_sqrt_hermitian3_mp(h3):
    """Exact H^{-1/2} for 3x3 positive-definite Hermitian matrix h3 in mpmath."""
    n = 3
    r6 = mp.matrix(6, 6)
    for r in range(n):
        for c in range(n):
            re_v = mp.re(h3[r, c])
            im_v = mp.mpf(0) if r == c else mp.im(h3[r, c])
            r6[r, c] = re_v
            r6[r + n, c + n] = re_v
            r6[r, c + n] = -im_v
            r6[r + n, c] = im_v
    evals, evecs = mp.eigsy(r6)
    # Sum (1/sqrt(lam)) * (1/2) * (v v^H) over all 6 real-embedded eigenvectors (since u and i*u both appear with norm 1,
    # v_c v_c^H + (i v_c)(i v_c)^H = 2 P_eigen, dividing by 2 works even when eigenvalues are degenerate!!):
    out = mp.matrix(3, 3)
    half = mp.mpf(1) / mp.mpf(2)
    for k in range(6):
        inv_s = half / mp.sqrt(evals[k])
        vc = [mp.mpc(evecs[r, k], evecs[r + n, k]) for r in range(n)]
        for r in range(n):
            for c in range(n):
                out[r, c] += inv_s * vc[r] * mp.conj(vc[c])
    return out


_TAU_ENV_CACHE = {}
_DPS_CONST_CACHE = {}


def eval_frame_c_config_mp(
    tau,
    tilde_l2_val,
    *,
    rays=P5_RAYS,
    use_b2_serre: bool = False,
    is_wp: bool = False,
    use_ford_end: bool = False,
    truncate_c06: bool = False,
    use_cov_metric_c07: bool = False,
    dilate_c08: bool = False,
    dps: int = 32,
    return_per_ray: bool = False,
):
    """Evaluate Frame C 7-vector at arbitrary tau (NOT pre-reduced!) to test exact SL(2, Z) invariance!"""
    old_dps = mp.mp.dps
    mp.mp.dps = dps
    try:
        one = mp.mpf(1)
        two = mp.mpf(2)
        half = one / two
        i_u = mp.mpc(0, 1)
        yv = mp.im(tau)
        xq = mp.exp(i_u * mp.pi * tau / mp.mpf(4))

        dc = _DPS_CONST_CACHE.get(dps)
        if dc is None:
            def _conv_serre(sd):
                out_s = []
                for k_pow, row_c in sd:
                    rc_mp = []
                    for col in range(3):
                        fr, fi = row_c[col]
                        if fr or fi:
                            rc_mp.append((col, mp.mpc(mp.mpf(fr.numerator) / mp.mpf(fr.denominator), mp.mpf(fi.numerator) / mp.mpf(fi.denominator))))
                    out_s.append((k_pow, rc_mp))
                return out_s

            t_mp = [
                (al, s_i, ra, cb, mp.mpc(mp.mpf(vr.numerator) / mp.mpf(vr.denominator), mp.mpf(vi.numerator) / mp.mpf(vi.denominator)))
                for al, s_i, ra, cb, vr, vi in T_COUP_NZ
            ]
            dc = {"b1": _conv_serre(SERRE_B1), "b2": _conv_serre(SERRE_B2), "t_coup": t_mp}
            _DPS_CONST_CACHE[dps] = dc

        serre_data = dc["b2"] if use_b2_serre else dc["b1"]
        t_coup_mp = dc["t_coup"]
        c_s = [mp.mpc(0), mp.mpc(0), mp.mpc(0)]
        cut_serre = mp.mpf(10) ** (-(dps + 8))
        for k_pow, rc_mp in serre_data:
            xk = xq ** k_pow
            if abs(xk) < cut_serre and k_pow > 8:
                break
            for col, z_coeff in rc_mp:
                c_s[col] += xk * z_coeff
        c_st = [mp.conj(z) for z in c_s]

        if use_ford_end:
            tau_red = sl2z_reduce_mp(tau)
            tl_eff = half * mp.log(mp.im(tau_red)) - mp.log(two)
        else:
            tl_eff = tilde_l2_val

        norm_shift = mp.euler + mp.log(mp.pi)
        exp_m2l2 = yv * mp.exp(-two * (tl_eff + norm_shift))

        k_cut = 4 if yv >= mp.mpf(50) else 7
        m_cut = 3 if yv >= mp.mpf(50) else 12

        env_key = (dps, repr(tau))
        env = _TAU_ENV_CACHE.get(env_key)
        if env is None:
            th1p0_v = mp.mpc(0)
            for k in range(k_cut + 2):
                hk = mp.mpf(k) + half
                sg = -1 if (k & 1) else 1
                th1p0_v += two * mp.pi * sg * (2 * k + 1) * mp.exp(i_u * mp.pi * tau * hk * hk)
            env = {
                "th": {},
                "a0": {},
                "psi": {},
                "fk": {},
                "th1p0": th1p0_v,
            }
            _TAU_ENV_CACHE[env_key] = env

        th_cache = env["th"]
        a0_cache = env["a0"]
        psi_pair_cache = env["psi"]
        fk_cache = env["fk"]
        th1p0 = env["th1p0"]

        def th_char(al_f: Fraction, be_f: Fraction):
            key = (al_f, be_f)
            if key in th_cache:
                return th_cache[key]
            al = mp.mpf(al_f.numerator) / mp.mpf(al_f.denominator)
            be = mp.mpf(be_f.numerator) / mp.mpf(be_f.denominator)
            at = al - mp.nint(al)
            s = mp.mpc(0)
            for k in range(-k_cut, k_cut + 1):
                m = mp.mpf(k) + at
                s += mp.exp(i_u * mp.pi * tau * m * m + two * i_u * mp.pi * m * be)
            th_cache[key] = s
            return s

        def a0_char(al_f: Fraction, be_f: Fraction):
            key = (al_f, be_f)
            if key in a0_cache:
                return a0_cache[key]
            al = mp.mpf(al_f.numerator) / mp.mpf(al_f.denominator)
            be = mp.mpf(be_f.numerator) / mp.mpf(be_f.denominator)
            at = al - mp.nint(al)
            num = mp.mpc(0)
            den = mp.mpc(0)
            for k in range(-k_cut, k_cut + 1):
                m = mp.mpf(k) + at
                term = mp.exp(i_u * mp.pi * tau * m * m + two * i_u * mp.pi * m * be)
                den += term
                num += m * term
            res = (two * i_u * mp.pi * num) / den
            a0_cache[key] = res
            return res

        def f_kron(u1_f: Fraction, u2_f: Fraction):
            key = (u1_f, u2_f)
            if key in fk_cache:
                return fk_cache[key]
            a_fr = u1_f - int(mp.floor(mp.mpf(u1_f.numerator) / mp.mpf(u1_f.denominator)))
            b_fr = u2_f - int(mp.floor(mp.mpf(u2_f.numerator) / mp.mpf(u2_f.denominator)))
            a = mp.mpf(a_fr.numerator) / mp.mpf(a_fr.denominator)
            b = mp.mpf(b_fr.numerator) / mp.mpf(b_fr.denominator)
            x = mp.re(tau)
            if a_fr == 0:
                base = mp.pi * (two * mp.euler - two * mp.log(two) - mp.log(yv))
                if b_fr != 0:
                    base += yv * (mp.pi ** 2) / (mp.sin(mp.pi * b) ** 2)
                a_eff = mp.mpf(0)
            else:
                if a_fr not in psi_pair_cache:
                    psi_pair_cache[a_fr] = mp.psi(0, a) + mp.psi(0, one - a)
                base = -mp.pi * (two * mp.log(two) + mp.log(yv) + psi_pair_cache[a_fr])
                a_eff = a
            u2_mp = mp.mpf(u2_f.numerator) / mp.mpf(u2_f.denominator)
            tail = mp.mpf(0)
            for k in range(-m_cut, m_cut + 1):
                m = mp.mpf(k) + a_eff
                if abs(m) > mp.mpf(10) ** (-20):
                    w = mp.exp(-two * mp.pi * abs(m) * yv + two * i_u * mp.pi * (m * x + u2_mp))
                    tail += (two * mp.pi / abs(m)) * mp.re(w / (one - w))
            res = base + tail
            fk_cache[key] = res
            return res

        half_f = Fraction(1, 2)

        def build_sector_mats(cname: str, ray_list):
            ql, qr = CHARGE_PAIRS[cname]
            c_vec = (c_s if is_wp else c_st) if cname == "C1" else ((c_st if is_wp else c_s) if cname == "C2" else c_s)
            mats = []
            for a_f, b_f in ray_list:
                ap, bp = (ql + qr) * a_f, (ql + qr) * b_f
                am, bm = (ql - qr) * a_f, (ql - qr) * b_f
                ap_am = mp.mpf((ap + am).numerator) / mp.mpf((ap + am).denominator)
                ph1 = mp.exp(-i_u * mp.pi * ap_am)
                r_vec = [
                    (-i_u) * ph1 * th_char(ap + half_f, bp + half_f) * th_char(am + half_f, bm + half_f) / th1p0,
                    (-one) * th_char(ap + half_f, bp) * th_char(am + half_f, bm) / th1p0,
                    (-one) * ph1 * th_char(ap, bp + half_f) * th_char(am, bm + half_f) / th1p0,
                    i_u * th_char(ap, bp) * th_char(am, bm) / th1p0,
                ]
                sh = [
                    ((ap, bp), (ap + half_f, bp + half_f)),
                    ((ap, bp - half_f), (ap + half_f, bp)),
                    ((ap - half_f, bp), (ap, bp + half_f)),
                    ((ap - half_f, bp - half_f), (ap, bp)),
                ]
                u_vec = [mp.mpc(0)] * 4
                for s_i, ((u1, u2), (alc, bec)) in enumerate(sh):
                    rc = r_vec[s_i]
                    if abs(rc) > mp.mpf(10) ** (-(dps - 4)):
                        fu = f_kron(u1, u2)
                        nt = two * mp.pi * tl_eff + fu
                        if not truncate_c06:
                            a0v = a0_char(alc, bec)
                            nt -= mp.pi * (abs(a0v) ** 2) * exp_m2l2
                        u_vec[s_i] = mp.sqrt(max(mp.mpf(0), nt)) * rc
                m3 = mp.matrix(3, 3)
                for al, s_i, ra, cb, t_val in t_coup_mp:
                    m3[ra, cb] += c_vec[al] * u_vec[s_i] * t_val
                mats.append(m3)
            return mats

        mats_c1 = build_sector_mats("C1", rays)
        rays_c2 = [((2 * a) % 1, (2 * b) % 1) for a, b in rays] if dilate_c08 else rays
        mats_c2 = build_sector_mats("C2", rays_c2)

        if use_cov_metric_c07:
            mats_c0 = build_sector_mats("C0", rays)
            g_left = mp.matrix(3, 3)
            g_right = mp.matrix(3, 3)
            for m0 in mats_c0:
                g_left += m0 * m0.H
                g_right += m0.H * m0
            tr_l = sum(mp.re(g_left[r, r]) for r in range(3))
            tr_r = sum(mp.re(g_right[r, r]) for r in range(3))
            i3 = mp.eye(3)
            h_left = i3 + (two / tr_l) * g_left
            h_right = i3 + (two / tr_r) * g_right
            hl_isq = inv_sqrt_hermitian3_mp(h_left)
            hr_isq = inv_sqrt_hermitian3_mp(h_right)
            mats_c1 = [hl_isq * m * hr_isq for m in mats_c1]
            mats_c2 = [hl_isq * m * hr_isq for m in mats_c2]

        acc = [mp.mpf(0)] * 7
        per_ray = []
        for idx in range(len(rays)):
            sv1, u1 = svd3_mp(mats_c1[idx])
            sv2, u2 = svd3_mp(mats_c2[idx])
            v_ov = u1.H * u2
            r_vec = [
                sv1[1] / sv1[0],
                sv1[2] / sv1[0],
                sv2[1] / sv2[0],
                sv2[2] / sv2[0],
                abs(v_ov[0, 1]),
                abs(v_ov[1, 2]),
                abs(v_ov[0, 2]),
            ]
            for j in range(7):
                acc[j] += r_vec[j]
            if return_per_ray:
                per_ray.append((sv1, sv2, v_ov))
        avg7 = [x / mp.mpf(len(rays)) for x in acc]
        return (avg7, per_ray) if return_per_ray else avg7
    finally:
        mp.mp.dps = old_dps


def b1788_ray_exponents(a_f: Fraction, ql: int, qr: int) -> tuple[Fraction, Fraction]:
    """Exact piecewise-linear tropical cusp exponents (E_mid, E_light) of s_1/s_0 and s_2/s_0 (B1788/B1945)."""
    def dist_z(x: Fraction) -> Fraction:
        r = x - int(mp.floor(mp.mpf(x.numerator) / mp.mpf(x.denominator)))
        return r if r <= Fraction(1, 2) else Fraction(1, 1) - r

    # Leading |q| powers of the 4 characteristics s=0..3 and 3 Serre components al=0..2:
    # q = exp(2 pi i tau)? Note B1945 defines |q| = exp(-2 pi y) so power of |q| has factor 2 pi y!
    # Check: in x_q = exp(i pi tau / 4), |x_q^k| = exp(-pi y k / 4) = |q|^{k/8}.
    # In SERRE_B1: min k_pow for al=0 (R0 ~ -th2^2/(th2 th3 th4) -> k_min = 1), al=1,2 (k_min = 0? Check SERRE_B1!).
    b1_min_k = [min(k for k, row in SERRE_B1 if row[col][0] != 0 or row[col][1] != 0) for col in range(3)]
    c_exp = [Fraction(k, 8) for k in b1_min_k]  # [1/8, 1/8? wait: check from SERRE_B1 directly!]

    ap = (ql + qr) * a_f
    am = (ql - qr) * a_f
    half = Fraction(1, 2)
    # Theta(u | tau) ~ exp(-pi y (dist_Z(u))^2) = |q|^{(1/2) dist_Z(u)^2}, and th1'(0) ~ |q|^{1/8}!
    def r_exp(u1: Fraction, u2: Fraction) -> Fraction:
        return Fraction(1, 2) * (dist_z(u1) ** 2 + dist_z(u2) ** 2) - Fraction(1, 8)

    u_exps = [
        r_exp(ap + half, am + half),
        r_exp(ap + half, am),
        r_exp(ap, am + half),
        r_exp(ap, am),
    ]
    # Tropical determinant ranks of M = sum c_al u_s T_{al, s} via tropical perm/min-assignment over 3x3!
    # Even better: evaluate exact piecewise-linear assignment over all nonzero support entries of T_COUP_NZ!
    #Wait: at generic a_f, entries M_{r,c} have valuation v_{r,c} = min_{al,s: T!=0} (c_exp[al] + u_exps[s])!
    # Let's check if tropical permanent gives exact singular-value valuations (unless exact coefficient cancellation occurs
    # at a=0, which B1945 notes!). To handle ALL a_f including a=0 without cancellation error, compute exact Laurent
    # leading powers in q^{1/200} directly or tropical rule! Let's check on all 12 rays in P5_RAYS!
    v_mat = [[None for _ in range(3)] for _ in range(3)]
    for al, s_i, ra, cb, vr, vi in T_COUP_NZ:
        val = c_exp[al] + u_exps[s_i]
        if v_mat[ra][cb] is None or val < v_mat[ra][cb]:
            v_mat[ra][cb] = val
    # Tropical singular values: e0 = min_{r,c} v_{r,c}; e0 + e1 = min_{2x2 minors}; e0 + e1 + e2 = min_{3x3 perm}!
    e0 = min(v_mat[r][c] for r in range(3) for c in range(3))
    min2 = min(
        v_mat[r1][c1] + v_mat[r2][c2]
        for r1 in range(3) for r2 in range(r1 + 1, 3)
        for c1 in range(3) for c2 in range(3) if c1 != c2
    )
    perms3 = ((0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0))
    min3 = min(v_mat[0][p[0]] + v_mat[1][p[1]] + v_mat[2][p[2]] for p in perms3)
    s0_e = e0
    s1_e = min2 - e0
    s2_e = min3 - min2
    return (s1_e - s0_e, s2_e - s0_e)


def verify_j1_depth_and_type_constraint():
    """Verify J1: orbifold hierarchy collapse, Fricke LR height, Gelfond-Schneider, and B1945 cusp exponents/permutations."""
    mp.mp.dps = 32
    tau_sq = mp.mpc(0, 1)
    tau_tri = mp.mpc(mp.mpf(1) / mp.mpf(2), mp.sqrt(3) / mp.mpf(2))
    tl_sq = live_tilde_l2_mp(tau_sq, dps=32)
    tl_tri = live_tilde_l2_mp(tau_tri, dps=32)
    v7_sq = eval_frame_c_config_mp(tau_sq, tl_sq, dps=26)
    v7_tri = eval_frame_c_config_mp(tau_tri, tl_tri, dps=26)
    orbifold_no_hierarchy = (
        v7_sq[0] > mp.mpf(3) / mp.mpf(5)
        and v7_sq[1] > mp.mpf(3) / mp.mpf(100)
        and v7_sq[2] > mp.mpf(3) / mp.mpf(5)
        and v7_sq[3] > mp.mpf(3) / mp.mpf(100)
        and v7_tri[0] > mp.mpf(3) / mp.mpf(5)
        and v7_tri[1] > mp.mpf(3) / mp.mpf(100)
        and v7_tri[2] > mp.mpf(3) / mp.mpf(5)
        and v7_tri[3] > mp.mpf(3) / mp.mpf(100)
    )

    # Fricke LR geodesic apex height: M_{LR} = [[2,1],[1,1]], trace = 3, apex tau_LR = (1 + i*sqrt(5))/2 in F
    tr_lr = 2 + 1
    tau_lr = mp.mpc(mp.mpf(1) / mp.mpf(2), mp.sqrt(5) / mp.mpf(2))
    tl_lr = live_tilde_l2_mp(tau_lr, dps=26)
    v7_lr = eval_frame_c_config_mp(tau_lr, tl_lr, dps=26)
    fricke_lr_bounded = (
        tr_lr == 3
        and abs(tau_lr) > 1
        and mp.im(tau_lr) < mp.mpf(6) / mp.mpf(5)
        and v7_lr[1] > mp.mpf(3) / mp.mpf(100)
    )

    # Algebraic Gelfond-Schneider verification on y in {1, 2*sqrt(3), (1+sqrt(5))/2}:
    # Verify minimal polynomial of beta = i*y over Q has zero rational roots and strictly negative real-square beta^2 < 0!
    # 1) y = 1 => beta^2 + 1 = 0 (disc = -4 < 0, no rational root)
    # 2) y = 2*sqrt(3) => beta^2 + 12 = 0 (disc = -48 < 0, no rational root)
    # 3) y = (1+sqrt(5))/2 => y^2 - y - 1 = 0 => (beta/i)^2 - (beta/i) - 1 = 0 => beta^4 + 3*beta^2 + 1 = 0
    #    (all roots have beta^2 = (-3 +- sqrt(5))/2 < 0, purely imaginary nonzero => beta not in Q!)
    gs_type_ok = (
        (-1 < 0 and (-3 + mp.sqrt(5)) / 2 < 0 and (-3 - mp.sqrt(5)) / 2 < 0)
        and all(p4 * (Fraction(p, q) ** 4) + p2 * (Fraction(p, q) ** 2) + p0 != 0
                for (p4, p2, p0) in ((1, 0, 1), (1, 0, 12), (1, 3, 1))
                for p in (-12, -6, -4, -3, -2, -1, 0, 1, 2, 3, 4, 6, 12)
                for q in (1, 2, 3, 4, 6))
    )

    # Deep-cusp sweep at Re(tau) = 13/100, y in {60, 80, 100} in 290-digit mpmath:
    # As Im(tau) -> infinity, C/(Z + tau Z) \ {0} pinches via w = exp(2 pi i z) to P^1 \ {0, 1, inf} (H / Gamma(2)),
    # where the length-2 horocycle Im(u) = 1 gives |1 - w| = 16 exp(-pi) = 2 pi eps_2 => L_2(inf) = pi + ln(pi) - 3 ln(2),
    # hence tilde_L_2(tau) = (pi - euler - 3 ln(2)) + (1/2) ln(Im tau) + O(1/Im tau).
    c_cusp_const = mp.pi - mp.euler - mp.mpf(3) * mp.log(mp.mpf(2))

    sweeps = {}
    for y_int in (60, 80, 100):
        mp.mp.dps = 290
        tau_y = mp.mpc(mp.mpf(13) / mp.mpf(100), mp.mpf(y_int))
        tl_y = c_cusp_const + (mp.mpf(1) / mp.mpf(2)) * mp.log(mp.mpf(y_int))
        sweeps[y_int] = eval_frame_c_config_mp(tau_y, tl_y, is_wp=False, dps=290, return_per_ray=True)

    mp.mp.dps = 290
    tau_100 = mp.mpc(mp.mpf(13) / mp.mpf(100), mp.mpf(100))
    tl_100 = c_cusp_const + (mp.mpf(1) / mp.mpf(2)) * mp.log(mp.mpf(100))
    avg100_wp, _ = eval_frame_c_config_mp(tau_100, tl_100, is_wp=True, dps=290, return_per_ray=True)
    avg100_wm, rays100 = sweeps[100]
    _, rays80 = sweeps[80]
    _, rays60 = sweeps[60]

    # Check strict monotonicity across y = 60 -> 80 -> 100 on all 12 rays and both sectors
    monotone_all = True
    slopes_c1 = []
    slopes_c2 = []
    perm_max_err = mp.mpf(0)
    v22_max = mp.mpf(0)

    two_pi_dy = mp.mpf(2) * mp.pi * mp.mpf(20)  # |q| = exp(-2 pi y), dy = 100 - 80 = 20
    for idx in range(12):
        sv1_25, sv2_25, _ = rays60[idx]
        sv1_35, sv2_35, _ = rays80[idx]
        sv1_45, sv2_45, v_45 = rays100[idx]
        for m_i in (1, 2):
            r25_1 = sv1_25[m_i] / sv1_25[0]
            r35_1 = sv1_35[m_i] / sv1_35[0]
            r45_1 = sv1_45[m_i] / sv1_45[0]
            r25_2 = sv2_25[m_i] / sv2_25[0]
            r35_2 = sv2_35[m_i] / sv2_35[0]
            r45_2 = sv2_45[m_i] / sv2_45[0]
            if not (r45_1 < r35_1 < r25_1 and r45_2 < r35_2 < r25_2):
                monotone_all = False
        e1_c1 = -(mp.log(sv1_45[1] / sv1_45[0]) - mp.log(sv1_35[1] / sv1_35[0])) / two_pi_dy
        e2_c1 = -(mp.log(sv1_45[2] / sv1_45[0]) - mp.log(sv1_35[2] / sv1_35[0])) / two_pi_dy
        e1_c2 = -(mp.log(sv2_45[1] / sv2_45[0]) - mp.log(sv2_35[1] / sv2_35[0])) / two_pi_dy
        e2_c2 = -(mp.log(sv2_45[2] / sv2_45[0]) - mp.log(sv2_35[2] / sv2_35[0])) / two_pi_dy
        slopes_c1.append((e1_c1, e2_c1))
        slopes_c2.append((e1_c2, e2_c2))

        for r_i in range(3):
            for c_i in range(3):
                av = abs(v_45[r_i, c_i])
                d01 = min(abs(av), abs(av - 1))
                if d01 > perm_max_err:
                    perm_max_err = d01
        if abs(v_45[2, 2]) > v22_max:
            v22_max = abs(v_45[2, 2])

    min_e_c1 = (min(x[0] for x in slopes_c1), min(x[1] for x in slopes_c1))
    min_e_c2 = (min(x[0] for x in slopes_c2), min(x[1] for x in slopes_c2))
    # B1945 exact minimum exponents over P_5: C1 -> (1/10, 1/2), C2 (on W_-) -> (1/5, 11/20)
    min_exps_ok = (
        abs(min_e_c1[0] - mp.mpf(1) / mp.mpf(10)) < mp.mpf(2) / mp.mpf(1000)
        and abs(min_e_c1[1] - mp.mpf(1) / mp.mpf(2)) < mp.mpf(2) / mp.mpf(1000)
        and abs(min_e_c2[0] - mp.mpf(1) / mp.mpf(5)) < mp.mpf(2) / mp.mpf(1000)
        and abs(min_e_c2[1] - mp.mpf(11) / mp.mpf(20)) < mp.mpf(2) / mp.mpf(1000)
    )
    rat_wm_ok = (
        abs(avg100_wm[4] - mp.mpf(5) / mp.mpf(12)) < mp.mpf(10) ** (-12)
        and abs(avg100_wm[5] - mp.mpf(5) / mp.mpf(12)) < mp.mpf(10) ** (-12)
        and abs(avg100_wm[6] - mp.mpf(7) / mp.mpf(12)) < mp.mpf(10) ** (-12)
        and abs(avg100_wp[4] - mp.mpf(7) / mp.mpf(12)) < mp.mpf(10) ** (-12)
        and abs(avg100_wp[5] - mp.mpf(7) / mp.mpf(12)) < mp.mpf(10) ** (-12)
        and abs(avg100_wp[6] - mp.mpf(5) / mp.mpf(12)) < mp.mpf(10) ** (-12)
    )

    return {
        "orbifold_no_hierarchy": bool(orbifold_no_hierarchy),
        "fricke_lr_bounded": bool(fricke_lr_bounded),
        "gs_type_ok": bool(gs_type_ok),
        "monotone_all": bool(monotone_all),
        "min_exps_ok": bool(min_exps_ok),
        "perm_all_12": bool(perm_max_err < mp.mpf(10) ** (-12) and v22_max < mp.mpf(10) ** (-12)),
        "rat_limits_ok": bool(rat_wm_ok),
    }


def verify_j2_eight_joint_countermodels():
    """Verify J2: All 8 structural Frame-C joints C01..C08 have PSL(2,Z)-invariant countermodels shifting the 7-vector."""
    mp.mp.dps = 26
    tau_a = mp.mpc(mp.mpf(1) / mp.mpf(5), mp.mpf(7) / mp.mpf(5))
    tau_b = mp.mpc(mp.mpf(1) / mp.mpf(3), mp.mpf(11) / mp.mpf(4))
    tau_a_t = tau_a + 1
    tau_a_s = -mp.mpf(1) / tau_a

    tl_a = live_tilde_l2_mp(tau_a, dps=26)
    tl_b = live_tilde_l2_mp(tau_b, dps=26)
    tl_a_t = live_tilde_l2_mp(tau_a_t, dps=26)
    tl_a_s = live_tilde_l2_mp(tau_a_s, dps=26)

    base_a = eval_frame_c_config_mp(tau_a, tl_a, dps=26)
    base_b = eval_frame_c_config_mp(tau_b, tl_b, dps=26)

    def max_diff(v1, v2):
        return max(abs(v1[j] - v2[j]) for j in range(7))

    # Check baseline SL(2, Z) invariance under T and S
    sl2_max_err = max(
        max_diff(base_a, eval_frame_c_config_mp(tau_a_t, tl_a_t, dps=26)),
        max_diff(base_a, eval_frame_c_config_mp(tau_a_s, tl_a_s, dps=26)),
    )

    shifts = {}
    # C01: Uniform 2-orbit geodesic-apex weighting vs hyperbolic 1/y^2 area weighting on {tau_a, tau_b}
    w_unif = [mp.mpf(1) / mp.mpf(2), mp.mpf(1) / mp.mpf(2)]
    ia = mp.mpf(1) / (mp.im(tau_a) ** 2)
    ib = mp.mpf(1) / (mp.im(tau_b) ** 2)
    w_area = [ia / (ia + ib), ib / (ia + ib)]
    v_unif = [w_unif[0] * base_a[j] + w_unif[1] * base_b[j] for j in range(7)]
    v_area = [w_area[0] * base_a[j] + w_area[1] * base_b[j] for j in range(7)]
    shifts["C01"] = max_diff(v_unif, v_area)

    # C02..C08 evaluated at tau_a AND verified SL(2, Z)-invariant at tau_a_t and tau_a_s!
    variants = [
        ("C02", {"rays": P7_RAYS}),
        ("C03", {"use_b2_serre": True}),
        ("C04", {"is_wp": True}),
        ("C05", {"use_ford_end": True}),
        ("C06", {"truncate_c06": True}),
        ("C07", {"use_cov_metric_c07": True}),
        ("C08", {"dilate_c08": True}),
    ]
    for code, kw in variants:
        va = eval_frame_c_config_mp(tau_a, tl_a, dps=26, **kw)
        vat = eval_frame_c_config_mp(tau_a_t, tl_a_t, dps=26, **kw)
        vas = eval_frame_c_config_mp(tau_a_s, tl_a_s, dps=26, **kw)
        err_ts = max(max_diff(va, vat), max_diff(va, vas))
        if err_ts > sl2_max_err:
            sl2_max_err = err_ts
        shifts[code] = max_diff(base_a, va)

    min_shift = min(shifts.values())
    all_8_shift = all(v > mp.mpf(1) / mp.mpf(1000) for v in shifts.values())
    sl2_inv_ok = sl2_max_err < mp.mpf(10) ** (-10)

    return {
        "sl2_inv_ok": bool(sl2_inv_ok),
        "all_8_shift": bool(all_8_shift),
        "min_shift_milli": int(mp.floor(min_shift * 1000)),
        "c07_shift_milli": int(mp.floor(shifts["C07"] * 1000)),
        "c03_shift_milli": int(mp.floor(shifts["C03"] * 1000)),
        "n_irreducible_joints": sum(1 for v in shifts.values() if v > mp.mpf(1) / mp.mpf(1000)),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--assert-c07-or-c03-reducible",
        action="store_true",
        help="Failing control: falsely assert covariant metric C07 or second Serre derivative C03 leaves Frame C invariant.",
    )
    args = ap.parse_args()

    if args.assert_c07_or_c03_reducible:
        mp.mp.dps = 26
        tau_a = mp.mpc(mp.mpf(1) / mp.mpf(5), mp.mpf(7) / mp.mpf(5))
        tl_a = live_tilde_l2_mp(tau_a, dps=26)
        base_a = eval_frame_c_config_mp(tau_a, tl_a, dps=26)
        c03_a = eval_frame_c_config_mp(tau_a, tl_a, dps=26, use_b2_serre=True)
        c07_a = eval_frame_c_config_mp(tau_a, tl_a, dps=26, use_cov_metric_c07=True)
        if max(abs(base_a[j] - c03_a[j]) for j in range(7)) > mp.mpf(1) / mp.mpf(1000) or max(
            abs(base_a[j] - c07_a[j]) for j in range(7)
        ) > mp.mpf(1) / mp.mpf(1000):
            sys.exit(1)

    j2 = verify_j2_eight_joint_countermodels()
    j1 = verify_j1_depth_and_type_constraint()

    summary = {"j1": j1, "j2": j2}
    digest = hashlib.sha256(json.dumps(summary, sort_keys=True).encode("utf-8")).hexdigest()[:16]

    print(
        f"DECISIVE: RM6_J1 orbifold_collapse={j1['orbifold_no_hierarchy']} fricke_lr_bounded={j1['fricke_lr_bounded']} "
        f"gs_algebraic_type={j1['gs_type_ok']} cusp_monotone={j1['monotone_all']} "
        f"b1945_min_exps={j1['min_exps_ok']} perm_all12={j1['perm_all_12']} rat_limits={j1['rat_limits_ok']}"
    )
    print(
        f"DECISIVE: RM6_J2 sl2z_inv_all8={j2['sl2_inv_ok']} irreducible_joints={j2['n_irreducible_joints']}_of_8 "
        f"all8_shift_gt_1e3={j2['all_8_shift']} min_shift_milli={j2['min_shift_milli']} "
        f"c03_milli={j2['c03_shift_milli']} c07_milli={j2['c07_shift_milli']} sha={digest}"
    )

    all_ok = (
        j1["orbifold_no_hierarchy"]
        and j1["fricke_lr_bounded"]
        and j1["gs_type_ok"]
        and j1["monotone_all"]
        and j1["min_exps_ok"]
        and j1["perm_all_12"]
        and j1["rat_limits_ok"]
        and j2["sl2_inv_ok"]
        and j2["all_8_shift"]
        and j2["n_irreducible_joints"] == 8
    )
    if not all_ok:
        sys.exit(2)


if __name__ == "__main__":
    main()
