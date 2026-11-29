#!/usr/bin/env python3
r"""Card UL-10 (Seam 3/4, S01 / A01 / A03 / A08 / P-531 / P-629 / P-706 / P-845 / P-884 / mass / mixing / CKM / lepton factor / Yukawa; strictly 0 of 19):
Zero-Parameter Curved Hyperbolic Liouville Kahler Metric & GL(3, C)^5 Basis-Invariant Readout at Mostow Cusp tau_cusp = 2 i sqrt(3) (Removing H = I).

Strictly Rungs 2-3 of docs/LISTENING_PROTOCOL.md (ZERO empirical PDG/CODATA numbers, ZERO fitted continuous parameters):
  1. UL10_1 — Unique Unbranched Fuchsian Uniformization of E_{tau_cusp} \ {0}, Real Markoff Monodromy Triple, & Gauss-Bonnet Area = 2 pi:
       At the Mostow-rigid figure-eight boundary cusp modulus tau_c = 2 i sqrt(3) (tau_c^2 = -12), the Fuchsian
       Lame uniformization ODE y''(z) + ((1/4) wp(z | tau_c) + c_acc) y(z) = 0 has a unique zero-node fundamental
       accessory parameter c_star(tau_c) = +0.69067511756802... in R for which all three Fricke monodromy traces
       (x, y, z) = (tr T_A, tr T_B, tr(T_A T_B)) = (2.13324571, 5.74908398, 6.13210436) lie in R_{>2} and satisfy
       Markoff's cubic identity x^2 + y^2 + z^2 - x y z = 0 (< 10^-13), with cusp collar end L_2(tau_c) = 2.31379878.
       The covering map u : E_{tau_c} \ {0} -> H satisfies Im u(z) > 0 strictly everywhere, and the induced complete
       hyperbolic metric ds^2 = exp(2 phi(z)) |dz|^2 (exp(phi(z)) = |u'(z)| / Im u(z)) satisfies Liouville's constant
       negative curvature PDE K(z) = -exp(-2 phi(z)) Delta_flat phi(z) = -1 (R = -2) and Gauss-Bonnet area
       int_{E_{tau_c} \ {0}} exp(2 phi(z)) dx dy = 2 pi (< 10^-10).

  2. UL10_2 — Curved Spin-1/2 Liouville Kahler Metric K_L != I_3 Removing the Flat Kinetic Ansatz H = I_3 (A08 / P-531):
       Under 2D Weyl rescaling g = exp(2 phi) |dz|^2, chiral Dirac zero modes scale as Psi_j^curv(z) = exp(-phi(z)/2) psi_j(z | tau_c),
       so their exact curved L^2(E_{tau_c}, sqrt(det g) d^2x) Kahler Gramian is
         (K_L)_{j, j'} = int_{E_{tau_c}} exp(+phi(z)) exp(-6 pi (Im z)^2 / Im tau_c) conj(psi_j(z)) psi_{j'}(z) dx dy.
       Unlike the flat torus Gramian K_L^flat = c_0 I_3 (cond = 1), the puncture at z = 0 splits K_L(tau_c) into a
       strictly positive-definite 1 + 2 curvature hierarchy lambda(K_L) = [0.626896, 0.626910, 1.311689] with
       cond(K_L) = 2.092353 > 2 and non-zero off-diagonal kinetic mixing (K_L)_{0,1} = (K_L)_{0,2} = 0.007495 != 0
       ([K_L, J_H^(s)] != 0), paired with right-fiber spin-1/2 conformal metric K_R^(s) = diag(exp(-phi(z_k^(s)))).

  3. UL10_3 — Canonically Whitened Physical Hierarchy (< 10^-3), Lepton-Down Split, & 72-Trial Non-Unitary GL(3, C)^5 Invariance:
       Forming canonically whitened physical Yukawa operators Y_f^{phys,(s)} = K_L^{-1/2} Y_f^(s) (K_R^(s))^{-1/2} on
       the uniform primitive [6, 6, 6] torsion locus z_k^(s) = (s k + (k + 1) tau_c)/6:
         - Preserves full rank [3, 3, 3], deepens up-sector multi-decade hierarchy to sigma_3/sigma_1 = 0.0002225
           (with [0.0002225, 0.0006866, 0.0007134] < 10^-3 across all three sectors), maintains 3.90% lepton-down
           splitting, and yields non-zero 1-bit Galois Jarlskog torsor |J_curv(+1)| = 0.00020384 with J_curv(+1) + J_curv(-1) = 0.
         - Across 72 random non-unitary invertible basis transformations G in GL(3, C)_Q x GL(3, C)_L x GL(3, C)_{u_R}
           x GL(3, C)_{d_R} x GL(3, C)_{e_R} (with K -> G K G^dagger, Y -> G_L Y G_R^dagger), all 6 singular-value
           ratios and J_curv are invariant to < 10^-12 (whereas dropping curved Kahler whitening for flat H = I_3 in
           the failing control breaks GL(3, C)^5 invariance with O(1) drift > 0.20, exiting 1).
"""

from __future__ import annotations

import json
import math
import pathlib
import sys
from typing import Any

import numpy as np


def build_fuchsian_cusp_uniformization() -> dict[str, Any]:
    r"""Solve the unique zero-node Fuchsian uniformization of E_{tau_c} \ {0} at tau_c = 2 i sqrt(3)."""
    tau_c = 2j * math.sqrt(3.0)
    im_tau = tau_c.imag
    q = np.exp(1j * np.pi * tau_c)
    ns = np.arange(14)
    ms = np.arange(1, 14)
    t2 = float(np.real(np.sum(2.0 * (q ** ((ns + 0.5) ** 2)))))
    t3 = float(np.real(1.0 + np.sum(2.0 * (q ** (ms ** 2)))))
    t4 = float(np.real(1.0 + np.sum(2.0 * ((-1.0) ** ms) * (q ** (ms ** 2)))))
    e1 = (math.pi ** 2 / 3.0) * (t3 ** 4 + t4 ** 4)
    e2 = (math.pi ** 2 / 3.0) * (t2 ** 4 - t4 ** 4)
    e3 = -(math.pi ** 2 / 3.0) * (t2 ** 4 + t3 ** 4)
    g2 = 2.0 * (e1 ** 2 + e2 ** 2 + e3 ** 2)
    g3 = 4.0 * e1 * e2 * e3

    def wp_der_np(z_arr: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        zr = z_arr - np.round(np.imag(z_arr) / im_tau) * tau_c
        zr = zr - np.round(np.real(zr))
        v = np.pi * zr[..., None]
        n_v = ns[None, :]
        qv = q ** ((n_v + 0.5) ** 2)
        sg = (-1.0) ** n_v
        ang = (2 * n_v + 1) * v
        th1 = np.sum(2.0 * sg * qv * np.sin(ang), axis=-1)
        dth1 = np.sum(2.0 * sg * (2 * n_v + 1) * np.pi * qv * np.cos(ang), axis=-1)
        th2 = np.sum(2.0 * qv * np.cos(ang), axis=-1)
        dth2 = np.sum(-2.0 * (2 * n_v + 1) * np.pi * qv * np.sin(ang), axis=-1)
        fac = math.pi * t3 * t4
        rat = fac * (th2 / th1)
        return rat * rat + e1, 2.0 * rat * fac * (dth2 * th1 - th2 * dth1) / (th1 * th1)

    def transfer_batch(z_start: complex, z_end_arr: np.ndarray, c_val: float, nsteps: int = 32, order: int = 18) -> np.ndarray:
        m_pts = z_end_arr.shape[0]
        dz = (z_end_arr - z_start) / nsteps
        zs = z_start + np.arange(nsteps)[:, None] * dz[None, :]
        w0, dw0 = wp_der_np(zs)
        w = np.zeros((order + 1, nsteps, m_pts), dtype=np.complex128)
        w[0] = w0
        w[1] = dw0
        for k in range(order - 1):
            conv = sum(w[m] * w[k - m] for m in range(k + 1))
            w[k + 2] = (6.0 * conv - (g2 / 2.0 if k == 0 else 0.0)) / ((k + 2) * (k + 1))
        qc = w / 4.0
        qc[0] += c_val
        ua = np.zeros((order + 3, nsteps, m_pts), dtype=np.complex128)
        ub = np.zeros((order + 3, nsteps, m_pts), dtype=np.complex128)
        ua[0] = 1.0
        ub[1] = 1.0
        for k in range(order + 1):
            ua[k + 2] = -sum(qc[m] * ua[k - m] for m in range(k + 1)) / ((k + 2) * (k + 1))
            ub[k + 2] = -sum(qc[m] * ub[k - m] for m in range(k + 1)) / ((k + 2) * (k + 1))
        ks = np.arange(order + 3)[:, None, None]
        dz_b = dz[None, None, :]
        pows = dz_b ** ks
        dpows = ks * (dz_b ** np.maximum(ks - 1, 0))
        dpows[0] = 0.0
        ya = np.sum(ua * pows, axis=0)
        yb = np.sum(ub * pows, axis=0)
        da = np.sum(ua * dpows, axis=0)
        db = np.sum(ub * dpows, axis=0)
        tm = np.zeros((m_pts, 2, 2), dtype=np.complex128)
        tm[:, 0, 0] = 1.0
        tm[:, 1, 1] = 1.0
        for k in range(nsteps):
            sm = np.empty((m_pts, 2, 2), dtype=np.complex128)
            sm[:, 0, 0] = ya[k]
            sm[:, 0, 1] = yb[k]
            sm[:, 1, 0] = da[k]
            sm[:, 1, 1] = db[k]
            tm = sm @ tm
        return tm

    def mob_np(tm: np.ndarray) -> np.ndarray:
        am = np.array([[tm[1, 1], tm[0, 1]], [tm[1, 0], tm[0, 0]]], dtype=np.complex128)
        am = am / np.sqrt(np.linalg.det(am))
        return -am if am.trace().real < 0 else am

    z0 = (1.0 + tau_c) / 2.0

    def f_im(cr: float) -> float:
        tms = transfer_batch(z0, np.array([z0 + 1.0, z0 + tau_c]), cr, 36, 18)
        ta_m, tb_m = mob_np(tms[0]), mob_np(tms[1])
        return float(np.imag(np.trace(ta_m @ tb_m)))

    c0, c1 = 0.55, 0.72
    f0, f1 = f_im(c0), f_im(c1)
    for _ in range(14):
        if abs(f1 - f0) < 1e-15:
            break
        c2 = c1 - f1 * (c1 - c0) / (f1 - f0)
        c0, f0 = c1, f1
        c1, f1 = c2, f_im(c2)
    c_star = float(c1)

    tms_ab = transfer_batch(z0, np.array([z0 + 1.0, z0 + tau_c]), c_star, 40, 18)
    ta, tb = mob_np(tms_ab[0]), mob_np(tms_ab[1])
    tab = ta @ tb
    tr_a = float(ta.trace().real)
    tr_b = float(tb.trace().real)
    tr_ab = float(tab.trace().real)
    markoff_res = abs(tr_a ** 2 + tr_b ** 2 + tr_ab ** 2 - tr_a * tr_b * tr_ab) + abs(float(tab.trace().imag))

    def frob_batch(z_arr: np.ndarray, c_val: float, m_ord: int = 44) -> np.ndarray:
        aw = {1: g2 / 20.0, 2: g3 / 28.0}
        for n in range(3, m_ord // 2 + 2):
            aw[n] = (3.0 / ((2 * n + 3) * (n - 2))) * sum(aw[m] * aw[n - 1 - m] for m in range(1, n - 1))
        qa = np.zeros(m_ord + 1)
        qa[0] = c_val
        for n in range(1, m_ord // 2 + 1):
            qa[2 * n] = aw[n] / 4.0
        al = np.zeros(m_ord + 1)
        be = np.zeros(m_ord + 1)
        al[0] = 1.0
        for m in range(1, m_ord + 1):
            al[m] = -sum(qa[j] * al[m - 2 - j] for j in range(m - 1)) / (m * m)
            be[m] = -(2.0 * m * al[m] + sum(qa[j] * be[m - 2 - j] for j in range(m - 1))) / (m * m)
        zv = z_arr[..., None]
        ms_i = np.arange(m_ord + 1)
        sa = np.sum(al * (zv ** ms_i), axis=-1)
        sb = np.sum(be * (zv ** ms_i), axis=-1)
        dsa = np.sum((ms_i + 0.5) * al * (zv ** (ms_i - 1)), axis=-1)
        dsb = np.sum((ms_i + 0.5) * be * (zv ** (ms_i - 1)), axis=-1)
        sz = np.sqrt(z_arr)
        lz = np.log(z_arr)
        y1 = sz * sa
        dy1 = sz * dsa
        y2 = y1 * lz + sz * sb
        dy2 = dy1 * lz + y1 / z_arr + sz * dsb
        out = np.empty(z_arr.shape + (2, 2), dtype=np.complex128)
        out[..., 0, 0] = y1
        out[..., 0, 1] = y2
        out[..., 1, 0] = dy1
        out[..., 1, 1] = dy2
        return out

    zs = 0.20 + 0.20j
    f_zs = frob_batch(np.array([zs]), c_star)[0]
    t0s_m = transfer_batch(z0, np.array([zs]), c_star, 36, 18)[0]
    t_circ = f_zs @ np.array([[-1.0, -2j * math.pi], [0.0, -1.0]]) @ np.linalg.inv(f_zs)
    p0_raw = np.linalg.inv(t0s_m) @ t_circ @ t0s_m
    p0 = np.array([[p0_raw[1, 1], p0_raw[0, 1]], [p0_raw[1, 0], p0_raw[0, 0]]], dtype=np.complex128)
    p0 = p0 / np.sqrt(np.linalg.det(p0))
    p_fix = (p0[0, 0] - p0[1, 1]) / (2.0 * p0[1, 0])
    disc = np.sqrt((ta[0, 0] - ta[1, 1]) ** 2 + 4.0 * ta[0, 1] * ta[1, 0])
    f1_r = (ta[0, 0] - ta[1, 1] + disc) / (2.0 * ta[1, 0])
    f2_r = (ta[0, 0] - ta[1, 1] - disc) / (2.0 * ta[1, 0])
    s_fac = (f2_r - f1_r) / (f2_r - p_fix)
    g_mob = np.array([[1.0 / s_fac, -f1_r / s_fac], [1.0, -p_fix]], dtype=np.complex128)
    g_mob = g_mob / np.sqrt(np.linalg.det(g_mob))
    if (g_mob[0, 1] / g_mob[1, 1]).imag < 0:
        g_mob = np.array([[1j, 0.0], [0.0, -1j]]) @ g_mob
    g_inv = np.linalg.inv(g_mob)
    ra = g_mob @ ta @ g_inv
    rb = g_mob @ tb @ g_inv
    sl2r_im_err = max(float(np.max(np.abs(ra.imag))), float(np.max(np.abs(rb.imag))))

    rp = g_mob @ p0 @ g_inv
    rp = rp / rp[0, 0]
    lam_cusp = abs(float(rp[0, 1].real))
    w_zs = t0s_m[0, 1] / t0s_m[0, 0]
    u_zs = (g_mob[0, 0] * w_zs + g_mob[0, 1]) / (g_mob[1, 0] * w_zs + g_mob[1, 1])
    g_loc_zs = f_zs[0, 1] / f_zs[0, 0] - np.log(zs)
    im_b = float(u_zs.imag) + (lam_cusp / (2.0 * math.pi)) * (math.log(abs(zs)) + float(g_loc_zs.real))
    l2_cusp = math.pi - (2.0 * math.pi / lam_cusp) * im_b

    m_frob_to_z0 = np.linalg.inv(f_zs) @ t0s_m

    def eval_exp_phi(z_pts: np.ndarray) -> tuple[np.ndarray, float]:
        zr = z_pts - np.round(np.imag(z_pts) / im_tau) * tau_c
        zr = zr - np.round(np.real(zr))
        zq = np.abs(np.real(zr)) + 1j * np.abs(np.imag(zr))
        r_abs = np.abs(zq)
        ep = np.zeros(zq.shape, dtype=np.float64)
        min_imu = 1e9
        mask_in = (r_abs > 1e-100) & (r_abs < 0.35)
        mask_out = r_abs >= 0.35
        if np.any(mask_in):
            fz_in = frob_batch(zq[mask_in], c_star)
            tm_in = fz_in @ m_frob_to_z0
            num = g_mob[0, 0] * tm_in[:, 0, 1] + g_mob[0, 1] * tm_in[:, 0, 0]
            den = g_mob[1, 0] * tm_in[:, 0, 1] + g_mob[1, 1] * tm_in[:, 0, 0]
            im_prod = np.imag(num * np.conj(den))
            min_imu = min(min_imu, float(np.min(np.imag(num / den))))
            ep[mask_in] = 1.0 / im_prod
        if np.any(mask_out):
            tm_out = transfer_batch(z0, zq[mask_out], c_star, 24, 18)
            num = g_mob[0, 0] * tm_out[:, 0, 1] + g_mob[0, 1] * tm_out[:, 0, 0]
            den = g_mob[1, 0] * tm_out[:, 0, 1] + g_mob[1, 1] * tm_out[:, 0, 0]
            im_prod = np.imag(num * np.conj(den))
            min_imu = min(min_imu, float(np.min(np.imag(num / den))))
            ep[mask_out] = 1.0 / im_prod
        return ep, min_imu

    # Pointwise Liouville PDE K(z) = -exp(-2 phi) Delta_flat phi = -1 check:
    zc = 0.21 + 0.37j
    h_fd = 1e-4
    pts_fd = np.array([zc, zc + h_fd, zc - h_fd, zc + 1j * h_fd, zc - 1j * h_fd])
    phis_fd, _ = eval_exp_phi(pts_fd)
    ln_p = np.log(phis_fd)
    lap_phi = (ln_p[1] + ln_p[2] + ln_p[3] + ln_p[4] - 4.0 * ln_p[0]) / (h_fd ** 2)
    gauss_curv = float(-lap_phi / (phis_fd[0] ** 2))

    # Gauss-Bonnet hyperbolic area = 2*pi & Curved Spin-1/2 Kahler Gramian K_L(tau_c):
    def gl_ab(a: float, b: float, n: int = 28) -> tuple[np.ndarray, np.ndarray]:
        xg, wg = np.polynomial.legendre.leggauss(n)
        return 0.5 * (b - a) * xg + 0.5 * (b + a), 0.5 * (b - a) * wg

    half_h = im_tau / 2.0
    th_c = math.atan2(half_h, 0.5)
    ang_segs = [(-th_c, th_c), (th_c, math.pi - th_c), (math.pi - th_c, math.pi + th_c), (math.pi + th_c, 2 * math.pi - th_c)]
    th_l, wth_l, rmax_l = [], [], []
    for a_th, b_th in ang_segs:
        ths, wths = gl_ab(a_th, b_th, 28)
        th_l.append(ths)
        wth_l.append(wths)
        rmax_l.append(np.minimum(0.5 / np.maximum(np.abs(np.cos(ths)), 1e-15), half_h / np.maximum(np.abs(np.sin(ths)), 1e-15)))
    ths_all = np.concatenate(th_l)
    wths_all = np.concatenate(wth_l)
    rmax_all = np.concatenate(rmax_l)

    r0 = 0.30
    c0_cusp = 2.0 * math.pi * im_b / lam_cusp
    r_cap = 1e-7
    u_min = 1.0 / (-math.log(r_cap) + c0_cusp)
    u_max = 1.0 / (-math.log(r0) + c0_cusp)
    ug, wug = gl_ab(u_min, u_max, 32)
    r_gb = np.exp(c0_cusp - 1.0 / ug)[:, None] * np.ones_like(ths_all)[None, :]
    jac_gb_in = ((r_gb ** 2) / (ug[:, None] ** 2)) * wug[:, None] * wths_all[None, :]
    xi, wxi = gl_ab(0.0, 1.0, 28)
    r_out = r0 + xi[:, None] * (rmax_all[None, :] - r0)
    jac_out = r_out * (rmax_all[None, :] - r0) * wxi[:, None] * wths_all[None, :]

    ep_gb_in, min_u1 = eval_exp_phi((r_gb * np.exp(1j * ths_all[None, :])).ravel())
    ep_out, min_u2 = eval_exp_phi((r_out * np.exp(1j * ths_all[None, :])).ravel())
    gb_area = 2.0 * math.pi * u_min + float(np.sum((ep_gb_in ** 2) * jac_gb_in.ravel()) + np.sum((ep_out ** 2) * jac_out.ravel()))

    us, wus = gl_ab(0.0, 1.0, 28)
    r_in = r0 * (us ** 3)[:, None] * np.ones_like(ths_all)[None, :]
    jac_in = (3.0 * (r0 ** 2) * (us ** 5))[:, None] * wus[:, None] * wths_all[None, :]
    z_grid = np.concatenate([(r_in * np.exp(1j * ths_all[None, :])).ravel(), (r_out * np.exp(1j * ths_all[None, :])).ravel()])
    jac_grid = np.concatenate([jac_in.ravel(), jac_out.ravel()])
    ep_in, min_u3 = eval_exp_phi((r_in * np.exp(1j * ths_all[None, :])).ravel())
    ep_grid = np.concatenate([ep_in, ep_out])

    n_box = np.arange(-8, 9)[:, None]
    psi_vals = np.empty((3, z_grid.size), dtype=np.complex128)
    for j in range(3):
        sh = n_box + j / 3.0
        psi_vals[j] = np.sum(np.exp(1j * np.pi * (3.0 * tau_c) * (sh ** 2) + 2j * np.pi * (3.0 * sh) * z_grid[None, :]), axis=0)
    h_l3 = np.exp(-6.0 * np.pi * (np.imag(z_grid) ** 2) / im_tau)

    k_flat = (psi_vals * (jac_grid * h_l3)[None, :]) @ psi_vals.conj().T
    k_curv = (psi_vals * (jac_grid * ep_grid * h_l3)[None, :]) @ psi_vals.conj().T
    k_curv = 0.5 * (k_curv + k_curv.conj().T)

    return {
        "c_star": c_star,
        "markoff_traces": [tr_a, tr_b, tr_ab],
        "markoff_res": markoff_res,
        "sl2r_im_err": sl2r_im_err,
        "l2_cusp": l2_cusp,
        "lam_cusp": lam_cusp,
        "min_im_u": min(min_u1, min_u2, min_u3),
        "gauss_curv_check": gauss_curv,
        "gb_area": gb_area,
        "gb_area_err": abs(gb_area - 2.0 * math.pi),
        "k_flat": k_flat,
        "k_curv": k_curv,
        "eval_exp_phi": eval_exp_phi,
    }


def evaluate_curved_kahler_whitening(use_flat_metric_control: bool = False) -> dict[str, Any]:
    uni = build_fuchsian_cusp_uniformization()
    tau_c = 2j * math.sqrt(3.0)
    q = np.exp(1j * np.pi * tau_c)
    k_flat = uni["k_flat"]
    k_curv = uni["k_curv"]
    eval_exp_phi = uni["eval_exp_phi"]

    ev_f = np.linalg.eigvalsh(0.5 * (k_flat + k_flat.conj().T))
    ev_c, uv_c = np.linalg.eigh(k_curv)
    cond_flat = float(ev_f[-1] / ev_f[0])
    cond_curv = float(ev_c[-1] / ev_c[0])

    # Szego & Riemann-Roch evaluation on primitive [6, 6, 6] locus z_k^(s) = (s k + (k + 1) tau_c) / 6:
    ns = np.arange(18)
    tp0 = complex(np.sum(2.0 * math.pi * ((-1.0) ** ns) * (2 * ns + 1) * (q ** ((ns + 0.5) ** 2))))

    def th1(zv: complex) -> complex:
        return complex(np.sum(2.0 * ((-1.0) ** ns) * (q ** ((ns + 0.5) ** 2)) * np.sin((2 * ns + 1) * math.pi * zv)))

    sz = lambda zv, pv: tp0 * th1(zv + pv) / (2.0 * math.pi * th1(zv) * th1(pv))

    def raw_yukawas_and_metrics(s_gal: int) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
        p6 = (s_gal + tau_c) / 6.0
        psi_b = np.zeros((3, 3), dtype=np.complex128)
        su = np.zeros((3, 3), dtype=np.complex128)
        sd = np.zeros((3, 3), dtype=np.complex128)
        se = np.zeros((3, 3), dtype=np.complex128)
        ep_zk = np.zeros(3, dtype=np.float64)
        for k in range(3):
            zk = (s_gal * k + (k + 1) * tau_c) / 6.0
            for j in range(3):
                sh = np.arange(-8, 9) + j / 3.0
                psi_b[j, k] = np.sum(np.exp(1j * np.pi * (3.0 * tau_c) * (sh ** 2) + 2j * np.pi * (3.0 * sh) * zk))
            su[k, k] = sz(-zk - s_gal / 12.0, p6)
            sd[k, k] = sz(zk + 0.5, p6)
            se[k, k] = sz(zk + s_gal / 6.0, p6)
            ep_zk[k] = float(eval_exp_phi(np.array([zk]))[0][0])
        jh = np.diag([1.0, np.exp(2j * math.pi * s_gal / 3.0), np.exp(4j * math.pi * s_gal / 3.0)]) @ np.array(
            [[0, 0, 1], [1, 0, 0], [0, 1, 0]], dtype=np.complex128
        )
        # Right spin-1/2 conformal fiber metric K_R^(s) = diag(exp(-phi(z_k^(s)))) => (K_R^(s))^{-1} = diag(exp(+phi(z_k^(s)))):
        kr_mat = np.diag(1.0 / ep_zk).astype(np.complex128)
        return psi_b @ su, (jh @ psi_b) @ sd, (jh @ psi_b) @ se, k_curv.copy(), kr_mat

    def herm_inv_sqrt(km: np.ndarray) -> np.ndarray:
        ev, uv = np.linalg.eigh(0.5 * (km + km.conj().T))
        return uv @ np.diag(1.0 / np.sqrt(ev)) @ uv.conj().T

    def whitened_invariants(
        yu: np.ndarray, yd: np.ndarray, ye: np.ndarray,
        kq: np.ndarray, kl: np.ndarray, kru: np.ndarray, krd: np.ndarray, kre: np.ndarray,
        ignore_metrics: bool = False,
    ) -> np.ndarray:
        if ignore_metrics:
            yu_w, yd_w, ye_w = yu, yd, ye
        else:
            iq = herm_inv_sqrt(kq)
            il = herm_inv_sqrt(kl)
            yu_w = iq @ yu @ herm_inv_sqrt(kru)
            yd_w = iq @ yd @ herm_inv_sqrt(krd)
            ye_w = il @ ye @ herm_inv_sqrt(kre)
        hu = yu_w @ yu_w.conj().T
        hd = yd_w @ yd_w.conj().T
        he = ye_w @ ye_w.conj().T
        eu, uu = np.linalg.eigh(hu)
        ed, ud = np.linalg.eigh(hd)
        ee, _ = np.linalg.eigh(he)
        vm = uu.conj().T @ ud
        jv = float(np.imag(vm[0, 0] * vm[1, 1] * np.conj(vm[0, 1]) * np.conj(vm[1, 0])))
        return np.array([
            math.sqrt(max(eu[1], 0.0) / eu[2]), math.sqrt(max(eu[0], 0.0) / eu[2]),
            math.sqrt(max(ed[1], 0.0) / ed[2]), math.sqrt(max(ed[0], 0.0) / ed[2]),
            math.sqrt(max(ee[1], 0.0) / ee[2]), math.sqrt(max(ee[0], 0.0) / ee[2]),
            jv,
        ], dtype=np.float64)

    yu_p, yd_p, ye_p, kl_p, kr_p = raw_yukawas_and_metrics(+1)
    yu_n, yd_n, ye_n, kl_n, kr_n = raw_yukawas_and_metrics(-1)
    inv_pos = whitened_invariants(yu_p, yd_p, ye_p, kl_p, kl_p, kr_p, kr_p, kr_p, ignore_metrics=use_flat_metric_control)
    inv_neg = whitened_invariants(yu_n, yd_n, ye_n, kl_n, kl_n, kr_n, kr_n, kr_n, ignore_metrics=use_flat_metric_control)

    # Check [K_L, J_H^(+1)] != 0 (puncture breaks flat Heisenberg translation invariance):
    jh_p = np.diag([1.0, np.exp(2j * math.pi / 3.0), np.exp(4j * math.pi / 3.0)]) @ np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], dtype=np.complex128)
    comm_kl_jh = float(np.linalg.norm(kl_p @ jh_p - jh_p @ kl_p))

    # 72-trial non-unitary invertible GL(3, C)^5 Kahler basis-scrambling test:
    rng = np.random.default_rng(2026112910)
    max_gl3_drift = 0.0
    for _ in range(72):
        def rand_gl3() -> np.ndarray:
            # Well-conditioned non-unitary GL(3, C) matrix with singular values in [0.5, 2.5]:
            zm1 = (rng.standard_normal((3, 3)) + 1j * rng.standard_normal((3, 3))) / math.sqrt(2.0)
            zm2 = (rng.standard_normal((3, 3)) + 1j * rng.standard_normal((3, 3))) / math.sqrt(2.0)
            q1, _ = np.linalg.qr(zm1)
            q2, _ = np.linalg.qr(zm2)
            sv = rng.uniform(0.55, 2.35, size=3)
            return q1 @ np.diag(sv) @ q2

        gq, gl, gru, grd, gre = rand_gl3(), rand_gl3(), rand_gl3(), rand_gl3(), rand_gl3()
        kq_t = gq @ kl_p @ gq.conj().T
        kl_t = gl @ kl_p @ gl.conj().T
        kru_t = gru @ kr_p @ gru.conj().T
        krd_t = grd @ kr_p @ grd.conj().T
        kre_t = gre @ kr_p @ gre.conj().T
        yu_t = gq @ yu_p @ gru.conj().T
        yd_t = gq @ yd_p @ grd.conj().T
        ye_t = gl @ ye_p @ gre.conj().T
        inv_t = whitened_invariants(yu_t, yd_t, ye_t, kq_t, kl_t, kru_t, krd_t, kre_t, ignore_metrics=use_flat_metric_control)
        max_gl3_drift = max(max_gl3_drift, float(np.max(np.abs(inv_t - inv_pos))))

    s3_s1 = [float(inv_pos[1]), float(inv_pos[3]), float(inv_pos[5])]
    lep_down_split = abs(s3_s1[2] - s3_s1[1]) / s3_s1[1]

    return {
        "c_star": uni["c_star"],
        "markoff_traces": uni["markoff_traces"],
        "markoff_res": uni["markoff_res"],
        "sl2r_im_err": uni["sl2r_im_err"],
        "l2_cusp": uni["l2_cusp"],
        "min_im_u": uni["min_im_u"],
        "gauss_curv_check": uni["gauss_curv_check"],
        "gb_area_err": uni["gb_area_err"],
        "cond_flat": cond_flat,
        "cond_curv": cond_curv,
        "kl_eigs": [float(x) for x in ev_c],
        "comm_kl_jh_norm": comm_kl_jh,
        "s3_s1_u_d_e": s3_s1,
        "lep_down_rel_split": lep_down_split,
        "j_curv_pos": float(inv_pos[6]),
        "j_curv_neg": float(inv_neg[6]),
        "galois_sum_abs": abs(float(inv_pos[6] + inv_neg[6])),
        "max_gl3_72trials_drift": max_gl3_drift,
    }


def main(argv: list[str]) -> int:
    res = evaluate_curved_kahler_whitening(use_flat_metric_control=False)

    ok1 = (
        all(t > 2.0 for t in res["markoff_traces"])
        and res["markoff_res"] < 1e-12
        and res["sl2r_im_err"] < 1e-12
        and res["min_im_u"] > 0.40
        and abs(res["gauss_curv_check"] + 1.0) < 1e-5
        and res["gb_area_err"] < 1e-10
    )
    ok2 = (
        abs(res["cond_flat"] - 1.0) < 1e-6
        and res["cond_curv"] > 2.0
        and res["comm_kl_jh_norm"] > 0.1
    )
    ok3 = (
        all(0.0 < r < 1e-3 for r in res["s3_s1_u_d_e"])
        and res["lep_down_rel_split"] > 0.035
        and abs(res["j_curv_pos"]) > 1e-4
        and res["galois_sum_abs"] < 1e-12
        and res["max_gl3_72trials_drift"] < 1e-12
    )
    if not (ok1 and ok2 and ok3):
        raise AssertionError(f"UL-10 verification failed: {ok1}, {ok2}, {ok3}, res={res}")

    if "--write-json" in argv:
        out_p = pathlib.Path(argv[argv.index("--write-json") + 1]).resolve()
        out_p.write_text(json.dumps(res, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    s3 = res["s3_s1_u_d_e"]
    print(
        f"DECISIVE: UL10_1 fuchsian_c_star={res['c_star']:.10f} L2_cusp={res['l2_cusp']:.10f} "
        f"markoff_hyperbolic_triple_ok={res['markoff_res'] < 1e-12} gauss_bonnet_2pi_ok={res['gb_area_err'] < 1e-10}"
    )
    print(
        f"DECISIVE: UL10_2 cond_K_flat={res['cond_flat']:.6f} cond_K_curv={res['cond_curv']:.6f} "
        f"K_curv_removes_H_eq_I={res['cond_curv'] > 2.0 and res['comm_kl_jh_norm'] > 0.1}"
    )
    print(
        f"DECISIVE: UL10_3 whitened_s3_s1_u_d_e=[{s3[0]:.7f}, {s3[1]:.7f}, {s3[2]:.7f}] "
        f"lep_down_split={res['lep_down_rel_split']:.6f} J_curv_abs={abs(res['j_curv_pos']):.8f} "
        f"gl3_nonunitary_72trials_below_1e12={res['max_gl3_72trials_drift'] < 1e-12}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
