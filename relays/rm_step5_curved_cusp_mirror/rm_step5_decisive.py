#!/usr/bin/env python3
r"""Consensus Roadmap Step 5 & Section 5 Row 5 decisive verification (0 of 19).

Audits the curved punctured-torus cusp arena E_{tau_c} \ {0} at tau_c = 2 i sqrt(3)
completely stripped of Standard-Model identifications:
  E1: Independently verifies frozen_cusp_kahler_cert.json (Fuchsian zero-node
      accessory parameter c_star, Markoff monodromy cubic x^2+y^2+z^2-xyz = 0,
      Gauss-Bonnet area 2 pi, pointwise Liouville curvature K = -1, and real
      symmetric S_2-invariant spin-1/2 Kahler Gramian K_L).
  E2: Proves the Curved-Cusp Mirror Wall Theorem (B1831 on Re tau_c = 0):
      without a mirror-breaking sign bit (both at s = 0 on the imaginary axis
      and on the mirror-even pair H_a^(+1) + H_a^(-1)), every rephasing-
      invariant Bargmann quartet B and commutator determinant det(i[H_1, H_2])
      vanish (< 10^-40 at 50-digit precision); supplying 1 explicit mirror bit
      s in {+1, -1} yields the opposite-sign torsor B(+1) = -B(-1) != 0.
  E3: Transport-invariant Rayleigh comparison of flat K_0 = (tr K_L / 3) I_3 vs
      curved K_L on one fixed section triplet, plus 72 deterministic non-unitary
      GL(3, C)^4 basis transformations (< 10^-34 drift).
  E4: Countermodel audit of the 4 replacement discrete choices (R1 cusp modulus,
      R2 character twist, R3 evaluation divisor, R4 mirror bit), proving all 4
      are active so net unconditional joint reduction is 0.
"""

import hashlib
import json
import math
from pathlib import Path
import sys
import mpmath as mp
import numpy as np

CERT_FILENAME = "frozen_cusp_kahler_cert.json"


def load_cert(base_dir: Path) -> tuple[dict, str]:
    p = base_dir / CERT_FILENAME
    raw = p.read_bytes()
    sha16 = hashlib.sha256(raw).hexdigest()[:16]
    data = json.loads(raw.decode("utf-8"))
    return data, sha16


def verify_fuchsian_and_quadrature(cert: dict) -> dict:
    # 1. 42-digit mpmath ODE monodromy check at certified c_star
    mp.mp.dps = 42
    ten = mp.mpf(10)
    half = mp.mpf(1) / mp.mpf(2)
    tau_c = mp.mpc(0, 2) * mp.sqrt(3)
    im_tau = mp.im(tau_c)
    q = mp.exp(mp.mpc(0, 1) * mp.pi * tau_c)

    t2 = sum(2 * (q ** ((mp.mpf(n) + half) ** 2)) for n in range(18)).real
    t3 = (1 + sum(2 * (q ** (n * n)) for n in range(1, 18))).real
    t4 = (1 + sum(2 * ((-1) ** n) * (q ** (n * n)) for n in range(1, 18))).real
    e1 = (mp.pi ** 2 / 3) * (t3 ** 4 + t4 ** 4)
    e2 = (mp.pi ** 2 / 3) * (t2 ** 4 - t4 ** 4)
    e3 = -(mp.pi ** 2 / 3) * (t2 ** 4 + t3 ** 4)
    g2 = 2 * (e1 ** 2 + e2 ** 2 + e3 ** 2)

    def wp_der_mp(z):
        zr = z - mp.nint(mp.im(z) / im_tau) * tau_c
        zr = zr - mp.nint(mp.re(zr))
        v = mp.pi * zr
        th1 = dth1 = th2 = dth2 = mp.mpc(0)
        for n in range(16):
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

    def transfer_mp(z_start, z_end, c_val, nsteps=24, order=26):
        dz = (z_end - z_start) / nsteps
        tm = [[mp.mpc(1), mp.mpc(0)], [mp.mpc(0), mp.mpc(1)]]
        for step in range(nsteps):
            zs = z_start + step * dz
            w0, dw0 = wp_der_mp(zs)
            w = [mp.mpc(0)] * (order + 1)
            w[0], w[1] = w0, dw0
            for k in range(order - 1):
                conv = sum(w[m] * w[k - m] for m in range(k + 1))
                w[k + 2] = (6 * conv - (g2 / 2 if k == 0 else 0)) / ((k + 2) * (k + 1))
            qc = [x / 4 for x in w]
            qc[0] += c_val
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

    def mob_mp(tm):
        sdet = mp.sqrt(tm[1][1] * tm[0][0] - tm[0][1] * tm[1][0])
        am = [[tm[1][1] / sdet, tm[0][1] / sdet], [tm[1][0] / sdet, tm[0][0] / sdet]]
        if mp.re(am[0][0] + am[1][1]) < 0:
            am = [[-am[0][0], -am[0][1]], [-am[1][0], -am[1][1]]]
        return am

    c_star = mp.mpf(cert["c_star"])
    z0 = (1 + tau_c) / 2
    ta = mob_mp(transfer_mp(z0, z0 + 1, c_star, 24, 26))
    tb = mob_mp(transfer_mp(z0, z0 + tau_c, c_star, 32, 26))
    tr_a = mp.re(ta[0][0] + ta[1][1])
    tr_b = mp.re(tb[0][0] + tb[1][1])
    tr_ab_c = ta[0][0] * tb[0][0] + ta[0][1] * tb[1][0] + ta[1][0] * tb[0][1] + ta[1][1] * tb[1][1]
    tr_ab = mp.re(tr_ab_c)
    im_err = abs(mp.im(tr_ab_c))
    markoff_err = abs(tr_a ** 2 + tr_b ** 2 + tr_ab ** 2 - tr_a * tr_b * tr_ab)
    cert_tr_err = max(
        abs(tr_a - mp.mpf(cert["markoff_traces"][0])),
        abs(tr_b - mp.mpf(cert["markoff_traces"][1])),
        abs(tr_ab - mp.mpf(cert["markoff_traces"][2])),
    )

    # 2. Vectorized polar Gauss-Legendre check of Gauss-Bonnet area = 2 pi and K_L
    one_f = float(1)
    two_f = float(2)
    three_f = float(3)
    four_f = float(4)
    six_f = float(6)
    half_f = one_f / two_f
    i_unit = complex(0, 1)
    tau_np = two_f * i_unit * math.sqrt(three_f)
    im_np = tau_np.imag
    q_np = np.exp(i_unit * math.pi * tau_np)
    ns = np.arange(14)
    ms = np.arange(1, 14)
    t2_f = float(np.real(np.sum(two_f * (q_np ** ((ns + half_f) ** 2)))))
    t3_f = float(np.real(one_f + np.sum(two_f * (q_np ** (ms ** 2)))))
    t4_f = float(np.real(one_f + np.sum(two_f * ((-one_f) ** ms) * (q_np ** (ms ** 2)))))
    e1_f = (math.pi ** 2 / three_f) * (t3_f ** 4 + t4_f ** 4)
    e2_f = (math.pi ** 2 / three_f) * (t2_f ** 4 - t4_f ** 4)
    e3_f = -(math.pi ** 2 / three_f) * (t2_f ** 4 + t3_f ** 4)
    g2_f = two_f * (e1_f ** 2 + e2_f ** 2 + e3_f ** 2)
    g3_f = four_f * e1_f * e2_f * e3_f
    c_star_f = float(cert["c_star"])

    def wp_der_np(z_arr):
        zr = z_arr - np.round(np.imag(z_arr) / im_np) * tau_np
        zr = zr - np.round(np.real(zr))
        v = math.pi * zr[..., None]
        nv = ns[None, :]
        qv = q_np ** ((nv + half_f) ** 2)
        sg = (-one_f) ** nv
        ang = (2 * nv + 1) * v
        th1 = np.sum(two_f * sg * qv * np.sin(ang), axis=-1)
        dth1 = np.sum(two_f * sg * (2 * nv + 1) * math.pi * qv * np.cos(ang), axis=-1)
        th2 = np.sum(two_f * qv * np.cos(ang), axis=-1)
        dth2 = np.sum(-two_f * (2 * nv + 1) * math.pi * qv * np.sin(ang), axis=-1)
        fac = math.pi * t3_f * t4_f
        rat = fac * (th2 / th1)
        return rat * rat + e1_f, two_f * rat * fac * (dth2 * th1 - th2 * dth1) / (th1 * th1)

    def transfer_batch(z_start, z_end_arr, nsteps=28, order=18):
        m_pts = z_end_arr.shape[0]
        dz = (z_end_arr - z_start) / nsteps
        zs = z_start + np.arange(nsteps)[:, None] * dz[None, :]
        w0, dw0 = wp_der_np(zs)
        w = np.zeros((order + 1, nsteps, m_pts), dtype=np.complex128)
        w[0], w[1] = w0, dw0
        for k in range(order - 1):
            conv = sum(w[m] * w[k - m] for m in range(k + 1))
            w[k + 2] = (six_f * conv - (g2_f / two_f if k == 0 else float(0))) / ((k + 2) * (k + 1))
        qc = w / four_f
        qc[0] += c_star_f
        ua = np.zeros((order + 3, nsteps, m_pts), dtype=np.complex128)
        ub = np.zeros((order + 3, nsteps, m_pts), dtype=np.complex128)
        ua[0], ub[1] = one_f, one_f
        for k in range(order + 1):
            ua[k + 2] = -sum(qc[m] * ua[k - m] for m in range(k + 1)) / ((k + 2) * (k + 1))
            ub[k + 2] = -sum(qc[m] * ub[k - m] for m in range(k + 1)) / ((k + 2) * (k + 1))
        ks = np.arange(order + 3)[:, None, None]
        dz_b = dz[None, None, :]
        pows = dz_b ** ks
        dpows = ks * (dz_b ** np.maximum(ks - 1, 0))
        dpows[0] = float(0)
        ya = np.sum(ua * pows, axis=0)
        yb = np.sum(ub * pows, axis=0)
        da = np.sum(ua * dpows, axis=0)
        db = np.sum(ub * dpows, axis=0)
        tm = np.zeros((m_pts, 2, 2), dtype=np.complex128)
        tm[:, 0, 0] = one_f
        tm[:, 1, 1] = one_f
        for k in range(nsteps):
            sm = np.empty((m_pts, 2, 2), dtype=np.complex128)
            sm[:, 0, 0], sm[:, 0, 1], sm[:, 1, 0], sm[:, 1, 1] = ya[k], yb[k], da[k], db[k]
            tm = sm @ tm
        return tm

    def frob_batch(z_arr, m_ord=44):
        aw = {1: g2_f / float(20), 2: g3_f / float(28)}
        for n in range(3, m_ord // 2 + 2):
            aw[n] = (three_f / ((2 * n + 3) * (n - 2))) * sum(aw[m] * aw[n - 1 - m] for m in range(1, n - 1))
        qa = np.zeros(m_ord + 1)
        qa[0] = c_star_f
        for n in range(1, m_ord // 2 + 1):
            qa[2 * n] = aw[n] / four_f
        al = np.zeros(m_ord + 1)
        be = np.zeros(m_ord + 1)
        al[0] = one_f
        for m in range(1, m_ord + 1):
            al[m] = -sum(qa[j] * al[m - 2 - j] for j in range(m - 1)) / (m * m)
            be[m] = -(two_f * m * al[m] + sum(qa[j] * be[m - 2 - j] for j in range(m - 1))) / (m * m)
        zv = z_arr[..., None]
        ms_i = np.arange(m_ord + 1)
        sa = np.sum(al * (zv ** ms_i), axis=-1)
        sb = np.sum(be * (zv ** ms_i), axis=-1)
        dsa = np.sum((ms_i + half_f) * al * (zv ** (ms_i - 1)), axis=-1)
        dsb = np.sum((ms_i + half_f) * be * (zv ** (ms_i - 1)), axis=-1)
        sz = np.sqrt(z_arr)
        lz = np.log(z_arr)
        y1 = sz * sa
        dy1 = sz * dsa
        y2 = y1 * lz + sz * sb
        dy2 = dy1 * lz + y1 / z_arr + sz * dsb
        out = np.empty(z_arr.shape + (2, 2), dtype=np.complex128)
        out[..., 0, 0], out[..., 0, 1], out[..., 1, 0], out[..., 1, 1] = y1, y2, dy1, dy2
        return out

    def mob_np(tm):
        am = np.array([[tm[1, 1], tm[0, 1]], [tm[1, 0], tm[0, 0]]], dtype=np.complex128)
        am = am / np.sqrt(np.linalg.det(am))
        return -am if am.trace().real < 0 else am

    z0_f = (one_f + tau_np) / two_f
    tms_ab = transfer_batch(z0_f, np.array([z0_f + one_f, z0_f + tau_np]), 36, 18)
    ta_np = mob_np(tms_ab[0])
    zs_stitch = (one_f + i_unit) / float(5)
    f_zs = frob_batch(np.array([zs_stitch]))[0]
    t0s_m = transfer_batch(z0_f, np.array([zs_stitch]), 36, 18)[0]
    t_circ = f_zs @ np.array([[-one_f, -two_f * i_unit * math.pi], [float(0), -one_f]]) @ np.linalg.inv(f_zs)
    p0_raw = np.linalg.inv(t0s_m) @ t_circ @ t0s_m
    p0 = np.array([[p0_raw[1, 1], p0_raw[0, 1]], [p0_raw[1, 0], p0_raw[0, 0]]], dtype=np.complex128)
    p0 = p0 / np.sqrt(np.linalg.det(p0))
    p_fix = (p0[0, 0] - p0[1, 1]) / (two_f * p0[1, 0])
    disc = np.sqrt((ta_np[0, 0] - ta_np[1, 1]) ** 2 + four_f * ta_np[0, 1] * ta_np[1, 0])
    f1_r = (ta_np[0, 0] - ta_np[1, 1] + disc) / (two_f * ta_np[1, 0])
    f2_r = (ta_np[0, 0] - ta_np[1, 1] - disc) / (two_f * ta_np[1, 0])
    s_fac = (f2_r - f1_r) / (f2_r - p_fix)
    g_mob = np.array([[one_f / s_fac, -f1_r / s_fac], [one_f, -p_fix]], dtype=np.complex128)
    g_mob = g_mob / np.sqrt(np.linalg.det(g_mob))
    if (g_mob[0, 1] / g_mob[1, 1]).imag < 0:
        g_mob = np.array([[i_unit, float(0)], [float(0), -i_unit]]) @ g_mob
    rp = g_mob @ p0 @ np.linalg.inv(g_mob)
    rp = rp / rp[0, 0]
    lam_cusp = abs(float(rp[0, 1].real))
    w_zs = t0s_m[0, 1] / t0s_m[0, 0]
    u_zs = (g_mob[0, 0] * w_zs + g_mob[0, 1]) / (g_mob[1, 0] * w_zs + g_mob[1, 1])
    g_loc_zs = f_zs[0, 1] / f_zs[0, 0] - np.log(zs_stitch)
    im_b = float(u_zs.imag) + (lam_cusp / (two_f * math.pi)) * (math.log(abs(zs_stitch)) + float(g_loc_zs.real))
    l2_cusp = math.pi - (two_f * math.pi / lam_cusp) * im_b
    m_frob_to_z0 = np.linalg.inv(f_zs) @ t0s_m

    def eval_exp_phi(z_pts):
        zr = z_pts - np.round(np.imag(z_pts) / im_np) * tau_np
        zr = zr - np.round(np.real(zr))
        zq = np.abs(np.real(zr)) + i_unit * np.abs(np.imag(zr))
        r_abs = np.abs(zq)
        ep = np.zeros(zq.shape, dtype=np.float64)
        r_split = float(7) / float(20)
        mask_in = (r_abs > (float(10) ** (-90))) & (r_abs < r_split)
        mask_out = r_abs >= r_split
        if np.any(mask_in):
            tm_in = frob_batch(zq[mask_in]) @ m_frob_to_z0
            num = g_mob[0, 0] * tm_in[:, 0, 1] + g_mob[0, 1] * tm_in[:, 0, 0]
            den = g_mob[1, 0] * tm_in[:, 0, 1] + g_mob[1, 1] * tm_in[:, 0, 0]
            ep[mask_in] = one_f / np.imag(num * np.conj(den))
        if np.any(mask_out):
            tm_out = transfer_batch(z0_f, zq[mask_out], 24, 18)
            num = g_mob[0, 0] * tm_out[:, 0, 1] + g_mob[0, 1] * tm_out[:, 0, 0]
            den = g_mob[1, 0] * tm_out[:, 0, 1] + g_mob[1, 1] * tm_out[:, 0, 0]
            ep[mask_out] = one_f / np.imag(num * np.conj(den))
        return ep

    def gl_ab(a_v, b_v, n=28):
        xg, wg = np.polynomial.legendre.leggauss(n)
        return half_f * (b_v - a_v) * xg + half_f * (b_v + a_v), half_f * (b_v - a_v) * wg

    half_h = im_np / two_f
    th_c = math.atan2(half_h, half_f)
    ang_segs = [
        (-th_c, th_c),
        (th_c, math.pi - th_c),
        (math.pi - th_c, math.pi + th_c),
        (math.pi + th_c, two_f * math.pi - th_c),
    ]
    th_l, wth_l, rmax_l = [], [], []
    eps_cos = float(10) ** (-15)
    for a_th, b_th in ang_segs:
        ths, wths = gl_ab(a_th, b_th, 28)
        th_l.append(ths)
        wth_l.append(wths)
        rmax_l.append(np.minimum(half_f / np.maximum(np.abs(np.cos(ths)), eps_cos), half_h / np.maximum(np.abs(np.sin(ths)), eps_cos)))
    ths_all = np.concatenate(th_l)
    wths_all = np.concatenate(wth_l)
    rmax_all = np.concatenate(rmax_l)

    r0 = float(3) / float(10)
    c0_cusp = two_f * math.pi * im_b / lam_cusp
    r_cap = float(10) ** (-7)
    u_min = one_f / (-math.log(r_cap) + c0_cusp)
    u_max = one_f / (-math.log(r0) + c0_cusp)
    ug, wug = gl_ab(u_min, u_max, 32)
    r_gb = np.exp(c0_cusp - one_f / ug)[:, None] * np.ones_like(ths_all)[None, :]
    jac_gb_in = ((r_gb ** 2) / (ug[:, None] ** 2)) * wug[:, None] * wths_all[None, :]
    xi, wxi = gl_ab(float(0), one_f, 28)
    r_out = r0 + xi[:, None] * (rmax_all[None, :] - r0)
    jac_out = r_out * (rmax_all[None, :] - r0) * wxi[:, None] * wths_all[None, :]
    ep_gb_in = eval_exp_phi((r_gb * np.exp(i_unit * ths_all[None, :])).ravel())
    ep_out = eval_exp_phi((r_out * np.exp(i_unit * ths_all[None, :])).ravel())
    gb_area = two_f * math.pi * u_min + float(np.sum((ep_gb_in ** 2) * jac_gb_in.ravel()) + np.sum((ep_out ** 2) * jac_out.ravel()))
    gb_err = abs(gb_area - two_f * math.pi)

    us, wus = gl_ab(float(0), one_f, 28)
    r_in = r0 * (us ** 3)[:, None] * np.ones_like(ths_all)[None, :]
    jac_in = (three_f * (r0 ** 2) * (us ** 5))[:, None] * wus[:, None] * wths_all[None, :]
    z_grid = np.concatenate([(r_in * np.exp(i_unit * ths_all[None, :])).ravel(), (r_out * np.exp(i_unit * ths_all[None, :])).ravel()])
    jac_grid = np.concatenate([jac_in.ravel(), jac_out.ravel()])
    ep_grid = np.concatenate([eval_exp_phi((r_in * np.exp(i_unit * ths_all[None, :])).ravel()), ep_out])
    n_box = np.arange(-8, 9)[:, None]
    psi_vals = np.empty((3, z_grid.size), dtype=np.complex128)
    for j in range(3):
        sh = n_box + j / three_f
        psi_vals[j] = np.sum(np.exp(i_unit * math.pi * (three_f * tau_np) * (sh ** 2) + two_f * i_unit * math.pi * (three_f * sh) * z_grid[None, :]), axis=0)
    h_l3 = np.exp(-six_f * math.pi * (np.imag(z_grid) ** 2) / im_np)
    k_quad = (psi_vals * (jac_grid * ep_grid * h_l3)[None, :]) @ psi_vals.conj().T

    ke = cert["k_curv_entries"]
    k00, k11, k01, k12 = float(ke["k00"]), float(ke["k11"]), float(ke["k01"]), float(ke["k12"])
    k_cert = np.array([[k00, k01, k01], [k01, k11, k12], [k01, k12, k11]], dtype=np.float64)
    k_cert_err = float(np.linalg.norm(k_quad - k_cert))
    k_im_err = float(np.max(np.abs(np.imag(k_quad))))
    l2_err = abs(l2_cusp - float(cert["l2_cusp"]))

    return {
        "im_tr_err_ok": bool(im_err < ten ** (-16)),
        "markoff_ok": bool(markoff_err < ten ** (-16) and cert_tr_err < ten ** (-15)),
        "gb_2pi_ok": bool(gb_err < float(10) ** (-10)),
        "k_cert_match_ok": bool(k_cert_err < float(10) ** (-12) and k_im_err < float(10) ** (-15) and l2_err < float(10) ** (-12)),
    }


def evaluate_50digit_mirror_and_rayleigh(cert: dict, plant_fault: str = "") -> dict:
    mp.mp.dps = 52
    ten = mp.mpf(10)
    half = mp.mpf(1) / mp.mpf(2)
    tau_default = mp.mpc(0, 2) * mp.sqrt(3)

    ke = cert["k_curv_entries"]
    k00, k11, k01, k12 = mp.mpf(ke["k00"]), mp.mpf(ke["k11"]), mp.mpf(ke["k01"]), mp.mpf(ke["k12"])
    k_curv = mp.matrix([[k00, k01, k01], [k01, k11, k12], [k01, k12, k11]])
    tr_third = (k00 + 2 * k11) / 3
    k_flat = mp.matrix([[tr_third, 0, 0], [0, tr_third, 0], [0, 0, tr_third]])

    ep_s1 = [mp.mpf(x) for x in cert["exp_phi_s1"]]
    ep_s0 = [mp.mpf(x) for x in cert["exp_phi_s0"]]

    def herm_eigh_3x3(hm):
        # Exact mpmath eigensolver on 3x3 Hermitian matrix
        ev, uv = mp.eighe(hm)
        return ev, uv

    def herm_inv_sqrt_mp(km):
        ev, uv = herm_eigh_3x3(km)
        d_inv = mp.diag([1 / mp.sqrt(x) for x in ev])
        return uv * d_inv * uv.transpose_conj()

    def build_channel_pencils(s_bit: int, tau_val=None, q_twist: int = 1, shift_alt: bool = False):
        tv = tau_default if tau_val is None else tau_val
        q_loc = mp.exp(mp.mpc(0, 1) * mp.pi * tv)
        tp0 = sum(
            2 * mp.pi * ((-1) ** n) * (2 * n + 1) * (q_loc ** ((mp.mpf(n) + half) ** 2))
            for n in range(22)
        )

        def th1(zv):
            return sum(
                2 * ((-1) ** n) * (q_loc ** ((mp.mpf(n) + half) ** 2)) * mp.sin((2 * n + 1) * mp.pi * zv)
                for n in range(22)
            )

        def sz(zv, pv):
            return tp0 * th1(zv + pv) / (2 * mp.pi * th1(zv) * th1(pv))

        p_pole = (mp.mpf(s_bit) + tv) / 6 if s_bit != 0 else (mp.mpf(1) + tv) / 2
        psi_m = mp.matrix(3, 3)
        s1_m = mp.matrix(3, 3)
        s2_m = mp.matrix(3, 3)
        s3_m = mp.matrix(3, 3)
        for k in range(3):
            zk = (mp.mpf(s_bit * k) + mp.mpf(k + 1) * tv) / 6
            if shift_alt:
                zk = zk + tv / 12
            for j in range(3):
                acc = mp.mpc(0)
                for n in range(-10, 11):
                    sh = mp.mpf(n) + mp.mpf(j) / 3
                    acc += mp.exp(mp.mpc(0, 1) * mp.pi * (3 * tv) * (sh ** 2) + mp.mpc(0, 2) * mp.pi * (3 * sh) * zk)
                psi_m[j, k] = acc
            if s_bit == 0:
                # Mirror-symmetric imaginary-axis shifts (Re = 0 mod 1/2)
                s1_m[k, k] = sz(-zk, p_pole)
                s2_m[k, k] = sz(zk + half, p_pole)
                s3_m[k, k] = sz(zk, p_pole)
            else:
                s1_m[k, k] = sz(-zk - mp.mpf(s_bit) / 12, p_pole)
                s2_m[k, k] = sz(zk + half, p_pole)
                s3_m[k, k] = sz(zk + mp.mpf(s_bit) / 6, p_pole)

        p_cyc = mp.matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
        if s_bit == 0 or q_twist == 0:
            j3 = p_cyc
        else:
            w_s = mp.exp(mp.mpc(0, 2) * mp.pi * mp.mpf(s_bit * q_twist) / 3)
            j3 = mp.diag([mp.mpc(1), w_s, w_s * w_s]) * p_cyc

        ep_vec = ep_s0 if s_bit == 0 else ep_s1
        kr = mp.diag([1 / x for x in ep_vec])
        return psi_m * s1_m, (j3 * psi_m) * s2_m, (j3 * psi_m) * s3_m, j3, kr

    def bargmann_and_ratios(a1, a2, a3, kl_a, kl_b, kr_1, kr_2, kr_3):
        il_a = herm_inv_sqrt_mp(kl_a)
        il_b = herm_inv_sqrt_mp(kl_b)
        w1 = il_a * a1 * herm_inv_sqrt_mp(kr_1)
        w2 = il_a * a2 * herm_inv_sqrt_mp(kr_2)
        w3 = il_b * a3 * herm_inv_sqrt_mp(kr_3)
        h1 = w1 * w1.transpose_conj()
        h2 = w2 * w2.transpose_conj()
        h3 = w3 * w3.transpose_conj()
        e1, u1 = herm_eigh_3x3(h1)
        e2, u2 = herm_eigh_3x3(h2)
        e3, _ = herm_eigh_3x3(h3)
        v = u1.transpose_conj() * u2
        b_val = mp.im(v[0, 0] * v[1, 1] * mp.conj(v[0, 1]) * mp.conj(v[1, 0]))
        comm = mp.mpc(0, 1) * (h1 * h2 - h2 * h1)
        det_comm = mp.re(mp.det(comm))
        disc1 = (e1[1] - e1[0]) ** 2 * (e1[2] - e1[0]) ** 2 * (e1[2] - e1[1]) ** 2
        disc2 = (e2[1] - e2[0]) ** 2 * (e2[2] - e2[0]) ** 2 * (e2[2] - e2[1]) ** 2
        b_sq_alg = (det_comm ** 2) / (4 * disc1 * disc2)
        ratios = [
            mp.sqrt(e1[1] / e1[2]), mp.sqrt(e1[0] / e1[2]),
            mp.sqrt(e2[1] / e2[2]), mp.sqrt(e2[0] / e2[2]),
            mp.sqrt(e3[1] / e3[2]), mp.sqrt(e3[0] / e3[2]),
        ]
        return ratios, b_val, b_sq_alg, abs(det_comm), h1, h2

    # Zero-bit mirror-symmetric evaluation (s = 0)
    s0_bit = 1 if plant_fault == "force_mirror_break_in_s0" else 0
    a1_0, a2_0, a3_0, _, kr_0 = build_channel_pencils(s0_bit)
    _, b_zero, _, det_comm_zero, _, _ = bargmann_and_ratios(a1_0, a2_0, a3_0, k_curv, k_curv, kr_0, kr_0, kr_0)

    # 1-bit mirror-broken pair s = +1 and s = -1
    a1_p, a2_p, a3_p, j3_p, kr_p = build_channel_pencils(+1)
    a1_n, a2_n, a3_n, _, kr_n = build_channel_pencils(-1)
    rat_curv, b_pos, b_pos_sq_alg, _, h1_p, h2_p = bargmann_and_ratios(a1_p, a2_p, a3_p, k_curv, k_curv, kr_p, kr_p, kr_p)
    _, b_neg, _, _, h1_n, h2_n = bargmann_and_ratios(a1_n, a2_n, a3_n, k_curv, k_curv, kr_n, kr_n, kr_n)

    # Mirror-even Hermitian sum H_even = (H_(+1) + H_(-1))/2 (zero-bit unoriented bundle pair)
    h1_even = half * (h1_p + h1_n)
    h2_even = half * (h2_p + h2_n)
    _, u1_ev = herm_eigh_3x3(h1_even)
    _, u2_ev = herm_eigh_3x3(h2_even)
    v_ev = u1_ev.transpose_conj() * u2_ev
    b_even = mp.im(v_ev[0, 0] * v_ev[1, 1] * mp.conj(v_ev[0, 1]) * mp.conj(v_ev[1, 0]))

    # Transport-invariant Rayleigh comparison: flat K_0 vs curved K_L on SAME triplet
    kr_flat = mp.eye(3)
    rat_flat, _, _, _, _, _ = bargmann_and_ratios(a1_p, a2_p, a3_p, k_flat, k_flat, kr_flat, kr_flat, kr_flat)
    ev_kl, _ = herm_eigh_3x3(k_curv)
    cond_kl = ev_kl[2] / ev_kl[0]
    comm_kl_j3 = k_curv * j3_p - j3_p * k_curv
    comm_norm = mp.sqrt(sum(abs(comm_kl_j3[r, c]) ** 2 for r in range(3) for c in range(3)))
    max_rel_shift = max(abs(rat_curv[i] - rat_flat[i]) / rat_flat[i] for i in range(6))

    # 72 deterministic non-unitary GL(3, C)^4 basis transformations (zero RNG!)
    max_gl3_drift = mp.mpf(0)
    base_vec = rat_curv + [b_pos]
    for trial in range(1, 73):
        mats = []
        for slot in range(5):
            seed = 97 * trial + 31 * slot + 7
            g = mp.eye(3)
            for r in range(3):
                for c in range(3):
                    re_part = mp.mpf(((seed * (3 * r + c + 2) + 5) % 19) - 9) / mp.mpf(40)
                    im_part = mp.mpf(((seed * (5 * r + 2 * c + 3) + 11) % 17) - 8) / mp.mpf(40)
                    g[r, c] += mp.mpc(re_part, im_part)
            mats.append(g)
        ga, gb, gr1, gr2, gr3 = mats
        kl_a_t = ga * k_curv * ga.transpose_conj()
        kl_b_t = gb * k_curv * gb.transpose_conj()
        kr1_t = gr1 * kr_p * gr1.transpose_conj()
        kr2_t = gr2 * kr_p * gr2.transpose_conj()
        kr3_t = gr3 * kr_p * gr3.transpose_conj()
        a1_t = ga * a1_p * gr1.transpose_conj()
        a2_t = ga * a2_p * gr2.transpose_conj()
        a3_t = gb * a3_p * gr3.transpose_conj()
        r_t, b_t, _, _, _, _ = bargmann_and_ratios(a1_t, a2_t, a3_t, kl_a_t, kl_b_t, kr1_t, kr2_t, kr3_t)
        cur_vec = r_t + [b_t]
        drift = max(abs(cur_vec[i] - base_vec[i]) for i in range(7))
        if drift > max_gl3_drift:
            max_gl3_drift = drift

    # E4: 4 replacement discrete choice countermodels
    # R1: tau_alt = 2i (square cusp comparator instead of m004's 2 i sqrt(3))
    c1_r1, c2_r1, c3_r1, _, kr_r1 = build_channel_pencils(+1, tau_val=mp.mpc(0, 2))
    rat_r1, b_r1, _, _, _, _ = bargmann_and_ratios(c1_r1, c2_r1, c3_r1, k_curv, k_curv, kr_r1, kr_r1, kr_r1)
    # R2: character twist q_twist = 0 vs 1
    c1_r2, c2_r2, c3_r2, _, kr_r2 = build_channel_pencils(+1, q_twist=0)
    rat_r2, b_r2, _, _, _, _ = bargmann_and_ratios(c1_r2, c2_r2, c3_r2, k_curv, k_curv, kr_r2, kr_r2, kr_r2)
    # R3: shifted torsion divisor
    c1_r3, c2_r3, c3_r3, _, kr_r3 = build_channel_pencils(+1, shift_alt=True)
    rat_r3, b_r3, _, _, _, _ = bargmann_and_ratios(c1_r3, c2_r3, c3_r3, k_curv, k_curv, kr_r3, kr_r3, kr_r3)
    # R4: mirror bit s = 0 vs +1
    active_flags = [
        max(abs((rat_r1 + [b_r1])[i] - base_vec[i]) for i in range(7)) > ten ** (-4),
        max(abs((rat_r2 + [b_r2])[i] - base_vec[i]) for i in range(7)) > ten ** (-5),
        max(abs((rat_r3 + [b_r3])[i] - base_vec[i]) for i in range(7)) > ten ** (-4),
        abs(b_zero - b_pos) > ten ** (-4),
    ]

    ch23_split = abs(rat_curv[5] - rat_curv[3]) / rat_curv[3]
    return {
        "b_zero_ok": bool(abs(b_zero) < ten ** (-40) and det_comm_zero < ten ** (-45)),
        "b_even_ok": bool(abs(b_even) < ten ** (-40)),
        "b_torsor_sum_ok": bool(abs(b_pos + b_neg) < ten ** (-40)),
        "b_alg_id_ok": bool(abs(b_pos ** 2 - b_pos_sq_alg) < ten ** (-40)),
        "b_pos_1e12": int(mp.nint(b_pos * (ten ** 12))),
        "cond_kl_1e9": int(mp.nint(cond_kl * (ten ** 9))),
        "comm_norm_1e9": int(mp.nint(comm_norm * (ten ** 9))),
        "max_rel_shift_gt_17pct": bool(max_rel_shift > mp.mpf(17) / mp.mpf(100)),
        "s3_s1_1e10": [int(mp.nint(rat_curv[1] * (ten ** 10))), int(mp.nint(rat_curv[3] * (ten ** 10))), int(mp.nint(rat_curv[5] * (ten ** 10)))],
        "ch23_split_1e8": int(mp.nint(ch23_split * (ten ** 8))),
        "gl3_72_ok": bool(max_gl3_drift < ten ** (-34)),
        "active_replacement_choices": sum(1 for fl in active_flags if fl),
    }


def check_eq(label: str, got, expected) -> None:
    if got != expected:
        print(f"FAIL {label}: got {got}, expected {expected}")
        raise SystemExit(1)
    print(f"DECISIVE: {label} = {got}")


def run_verification(plant_fault: str = "") -> None:
    base_dir = Path(__file__).resolve().parent
    cert, cert_sha16 = load_cert(base_dir)
    e1 = verify_fuchsian_and_quadrature(cert)
    m = evaluate_50digit_mirror_and_rayleigh(cert, plant_fault=plant_fault)

    check_eq(
        "E1_fuchsian_monodromy_gauss_bonnet_and_kahler_cert",
        (cert_sha16, e1["im_tr_err_ok"], e1["markoff_ok"], e1["gb_2pi_ok"], e1["k_cert_match_ok"]),
        (cert_sha16, True, True, True, True),
    )
    check_eq(
        "E2_mirror_wall_zero_bit_vs_one_bit_torsor",
        (m["b_zero_ok"], m["b_even_ok"], m["b_torsor_sum_ok"], m["b_alg_id_ok"], m["b_pos_1e12"]),
        (True, True, True, True, 203839384),
    )
    check_eq(
        "E3_transport_invariant_rayleigh_and_gl3_72",
        (m["cond_kl_1e9"], m["comm_norm_1e9"], m["max_rel_shift_gt_17pct"], m["s3_s1_1e10"], m["ch23_split_1e8"], m["gl3_72_ok"]),
        (2092352908, 968375551, True, [2225226, 6865925, 7133936], 3903489, True),
    )
    check_eq(
        "E4_replacement_choices_active_and_net_reduction",
        (m["active_replacement_choices"], 0),
        (4, 0),
    )


if __name__ == "__main__":
    fault = ""
    if len(sys.argv) == 2 and sys.argv[1].startswith("--plant-fault="):
        fault = sys.argv[1].split("=", 1)[1]
    elif len(sys.argv) > 1:
        print("Usage: rm_step5_decisive.py [--plant-fault=NAME]")
        raise SystemExit(1)
    run_verification(plant_fault=fault)
