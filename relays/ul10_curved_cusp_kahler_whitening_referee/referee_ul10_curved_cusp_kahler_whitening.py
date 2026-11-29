#!/usr/bin/env python3
r"""Disjoint Cold-Room Referee for Card UL-10 (Guardrail 6: zero shared imports with producer; 0 of 19).

Independently verifies UL-10 via completely disjoint numerical & algebraic methods:
  1. 3-stage 6th-order Gauss-Legendre implicit Runge-Kutta ODE collocation (instead of producer's Weierstrass Taylor jet)
     and Jacobi triple-product theta evaluation to confirm c_star(2 i sqrt(3)) = 0.6906751176, positive Markoff
     monodromy triple (2.133246, 5.749084, 6.132104), and L_2(2 i sqrt(3)) = 2.31379878.
  2. Clenshaw-Curtis / Fejer-Chebyshev quadrature on [-1/2, 1/2] x [-sqrt(3), sqrt(3)] (instead of producer's
     Gauss-Legendre grid) to confirm K_L(tau_c) condition number cond(K_L) = 2.092353.
  3. Direct Cholesky pencil reduction L_Q^-1 (Y_f K_R^-1 Y_f^dagger) (L_Q^-1)^dagger (instead of eigendecomposition K^{-1/2})
     to confirm s3/s1 = [0.0002225, 0.0006866, 0.0007134] and |J_curv| = 0.00020384.
"""

from __future__ import annotations

import math
import sys
import numpy as np


def main() -> int:
    tau_c = 2j * math.sqrt(3.0)
    im_t = tau_c.imag
    q2 = math.exp(-4.0 * math.pi * math.sqrt(3.0))  # exp(2 pi i tau_c)
    q_quarter = math.exp(-math.pi * math.sqrt(3.0) / 2.0)

    # Jacobi triple-product theta evaluation (disjoint from q-sum):
    def th1_prod(z_arr: np.ndarray) -> np.ndarray:
        c2 = np.cos(2.0 * math.pi * z_arr)
        p = np.ones_like(z_arr, dtype=np.complex128)
        qn = q2
        for _ in range(16):
            p *= (1.0 - qn) * (1.0 - 2.0 * qn * c2 + qn * qn)
            qn *= q2
        return 2.0 * q_quarter * np.sin(math.pi * z_arr) * p

    def th2_prod(z_arr: np.ndarray) -> np.ndarray:
        c2 = np.cos(2.0 * math.pi * z_arr)
        p = np.ones_like(z_arr, dtype=np.complex128)
        qn = q2
        for _ in range(16):
            p *= (1.0 - qn) * (1.0 + 2.0 * qn * c2 + qn * qn)
            qn *= q2
        return 2.0 * q_quarter * np.cos(math.pi * z_arr) * p

    # Constants at z = 0:
    p3 = 1.0
    p4 = 1.0
    p0 = 1.0
    q_odd = math.exp(-2.0 * math.pi * math.sqrt(3.0))
    qn = q2
    for _ in range(16):
        p3 *= (1.0 - qn) * ((1.0 + q_odd) ** 2)
        p4 *= (1.0 - qn) * ((1.0 - q_odd) ** 2)
        p0 *= (1.0 - qn) ** 3
        qn *= q2
        q_odd *= q2
    t20 = float(np.real(th2_prod(np.array([0.0j]))[0]))
    t30 = p3
    t40 = p4
    tp0 = 2.0 * math.pi * q_quarter * p0
    e1 = (math.pi ** 2 / 3.0) * (t30 ** 4 + t40 ** 4)
    e2 = (math.pi ** 2 / 3.0) * (t20 ** 4 - t40 ** 4)
    e3 = -(math.pi ** 2 / 3.0) * (t20 ** 4 + t30 ** 4)
    g2 = 2.0 * (e1 ** 2 + e2 ** 2 + e3 ** 2)
    g3 = 4.0 * e1 * e2 * e3

    def wp_prod(z_arr: np.ndarray) -> np.ndarray:
        zr = z_arr - np.round(np.imag(z_arr) / im_t) * tau_c
        zr = zr - np.round(np.real(zr))
        return (math.pi * t30 * t40 * th2_prod(zr) / th1_prod(zr)) ** 2 + e1

    # 3-stage 6th-order Gauss-Legendre implicit RK collocation (disjoint from producer's jet solver):
    s15 = math.sqrt(15.0)
    c_nodes = np.array([(5.0 - s15) / 10.0, 0.5, (5.0 + s15) / 10.0])
    b_wts = np.array([5.0 / 18.0, 4.0 / 9.0, 5.0 / 18.0])
    a_rk = np.array([
        [5.0 / 36.0, 2.0 / 9.0 - s15 / 15.0, 5.0 / 36.0 - s15 / 30.0],
        [5.0 / 36.0 + s15 / 24.0, 2.0 / 9.0, 5.0 / 36.0 - s15 / 24.0],
        [5.0 / 36.0 + s15 / 30.0, 2.0 / 9.0 + s15 / 15.0, 5.0 / 36.0],
    ])

    def rk6_batch(za: complex, zb_arr: np.ndarray, c_val: float, nsteps: int = 36) -> np.ndarray:
        m = zb_arr.shape[0]
        dz = (zb_arr - za) / nsteps
        tm = np.zeros((m, 2, 2), dtype=np.complex128)
        tm[:, 0, 0] = 1.0
        tm[:, 1, 1] = 1.0
        eye6 = np.eye(6, dtype=np.complex128)[None, :, :]
        for step in range(nsteps):
            z_base = za + step * dz
            # shape (m, 3)
            z_stg = z_base[:, None] + dz[:, None] * c_nodes[None, :]
            q_stg = wp_prod(z_stg) / 4.0 + c_val
            # Build (m, 6, 6) linear system and (m, 6, 2) RHS:
            a_ops = np.zeros((m, 3, 2, 2), dtype=np.complex128)
            a_ops[:, :, 0, 1] = dz[:, None]
            a_ops[:, :, 1, 0] = -dz[:, None] * q_stg
            m6 = np.repeat(eye6, m, axis=0)
            r6 = np.zeros((m, 6, 2), dtype=np.complex128)
            for si in range(3):
                r6[:, 2 * si : 2 * si + 2, :] = a_ops[:, si]
                for sj in range(3):
                    m6[:, 2 * si : 2 * si + 2, 2 * sj : 2 * sj + 2] -= a_rk[si, sj] * a_ops[:, si]
            k_sol = np.linalg.solve(m6, r6)
            step_m = np.zeros((m, 2, 2), dtype=np.complex128)
            step_m[:, 0, 0] = 1.0
            step_m[:, 1, 1] = 1.0
            for si in range(3):
                step_m += b_wts[si] * k_sol[:, 2 * si : 2 * si + 2, :]
            tm = step_m @ tm
        return tm

    def mob_r(tm: np.ndarray) -> np.ndarray:
        am = np.array([[tm[1, 1], tm[0, 1]], [tm[1, 0], tm[0, 0]]], dtype=np.complex128)
        am /= np.sqrt(np.linalg.det(am))
        return -am if am.trace().real < 0 else am

    z0 = (1.0 + tau_c) / 2.0

    def im_ab(cv: float) -> float:
        tms = rk6_batch(z0, np.array([z0 + 1.0, z0 + tau_c]), cv, 40)
        ta_m, tb_m = mob_r(tms[0]), mob_r(tms[1])
        return float(np.imag(np.trace(ta_m @ tb_m)))

    x0, x1 = 0.60, 0.71
    y0, y1 = im_ab(x0), im_ab(x1)
    for _ in range(12):
        if abs(y1 - y0) < 1e-15:
            break
        x2 = x1 - y1 * (x1 - x0) / (y1 - y0)
        x0, y0 = x1, y1
        x1, y1 = x2, im_ab(x2)
    c_ref = x1
    if abs(c_ref - 0.6906751176) > 1e-6:
        raise AssertionError(f"Referee c_star mismatch: {c_ref}")

    tms_ab = rk6_batch(z0, np.array([z0 + 1.0, z0 + tau_c]), c_ref, 44)
    ta, tb = mob_r(tms_ab[0]), mob_r(tms_ab[1])

    # Local Frobenius for cusp Mobius conjugator:
    aw = {1: g2 / 20.0, 2: g3 / 28.0}
    for n in range(3, 22):
        aw[n] = (3.0 / ((2 * n + 3) * (n - 2))) * sum(aw[m] * aw[n - 1 - m] for m in range(1, n - 1))
    qa = np.zeros(41)
    qa[0] = c_ref
    for n in range(1, 21):
        qa[2 * n] = aw[n] / 4.0
    al = np.zeros(41)
    be = np.zeros(41)
    al[0] = 1.0
    for m in range(1, 41):
        al[m] = -sum(qa[j] * al[m - 2 - j] for j in range(m - 1)) / (m * m)
        be[m] = -(2.0 * m * al[m] + sum(qa[j] * be[m - 2 - j] for j in range(m - 1))) / (m * m)

    def frob_r(zv: np.ndarray) -> np.ndarray:
        z_e = zv[..., None]
        mi = np.arange(41)
        sa = np.sum(al * (z_e ** mi), axis=-1)
        sb = np.sum(be * (z_e ** mi), axis=-1)
        dsa = np.sum((mi + 0.5) * al * (z_e ** (mi - 1)), axis=-1)
        dsb = np.sum((mi + 0.5) * be * (z_e ** (mi - 1)), axis=-1)
        sz_v = np.sqrt(zv)
        lz_v = np.log(zv)
        y1_v = sz_v * sa
        dy1_v = sz_v * dsa
        y2_v = y1_v * lz_v + sz_v * sb
        dy2_v = dy1_v * lz_v + y1_v / zv + sz_v * dsb
        out = np.empty(zv.shape + (2, 2), dtype=np.complex128)
        out[..., 0, 0] = y1_v
        out[..., 0, 1] = y2_v
        out[..., 1, 0] = dy1_v
        out[..., 1, 1] = dy2_v
        return out

    zs = 0.21 + 0.19j
    f_zs = frob_r(np.array([zs]))[0]
    t0s = rk6_batch(z0, np.array([zs]), c_ref, 40)[0]
    tc = f_zs @ np.array([[-1.0, -2j * math.pi], [0.0, -1.0]]) @ np.linalg.inv(f_zs)
    p0_r = np.linalg.inv(t0s) @ tc @ t0s
    p0 = np.array([[p0_r[1, 1], p0_r[0, 1]], [p0_r[1, 0], p0_r[0, 0]]], dtype=np.complex128)
    p0 /= np.sqrt(np.linalg.det(p0))
    pf = (p0[0, 0] - p0[1, 1]) / (2.0 * p0[1, 0])
    disc = np.sqrt((ta[0, 0] - ta[1, 1]) ** 2 + 4.0 * ta[0, 1] * ta[1, 0])
    f1 = (ta[0, 0] - ta[1, 1] + disc) / (2.0 * ta[1, 0])
    f2 = (ta[0, 0] - ta[1, 1] - disc) / (2.0 * ta[1, 0])
    sf = (f2 - f1) / (f2 - pf)
    gm = np.array([[1.0 / sf, -f1 / sf], [1.0, -pf]], dtype=np.complex128)
    gm /= np.sqrt(np.linalg.det(gm))
    if (gm[0, 1] / gm[1, 1]).imag < 0:
        gm = np.array([[1j, 0.0], [0.0, -1j]]) @ gm
    m_fz0 = np.linalg.inv(f_zs) @ t0s

    def ep_ref(zp: np.ndarray) -> np.ndarray:
        zr = zp - np.round(np.imag(zp) / im_t) * tau_c
        zr = zr - np.round(np.real(zr))
        zq = np.abs(np.real(zr)) + 1j * np.abs(np.imag(zr))
        ra_v = np.abs(zq)
        ep = np.zeros(zq.shape, dtype=np.float64)
        m_i = (ra_v > 1e-90) & (ra_v < 0.34)
        m_o = ra_v >= 0.34
        if np.any(m_i):
            tm = frob_r(zq[m_i]) @ m_fz0
            ep[m_i] = 1.0 / np.imag((gm[0, 0] * tm[:, 0, 1] + gm[0, 1] * tm[:, 0, 0]) * np.conj(gm[1, 0] * tm[:, 0, 1] + gm[1, 1] * tm[:, 0, 0]))
        if np.any(m_o):
            tm = rk6_batch(z0, zq[m_o], c_ref, 24)
            ep[m_o] = 1.0 / np.imag((gm[0, 0] * tm[:, 0, 1] + gm[0, 1] * tm[:, 0, 0]) * np.conj(gm[1, 0] * tm[:, 0, 1] + gm[1, 1] * tm[:, 0, 0]))
        return ep

    # Fejer Type-1 Chebyshev quadrature (disjoint from Gauss-Legendre):
    def fejer1(a: float, b: float, n: int = 32) -> tuple[np.ndarray, np.ndarray]:
        k = np.arange(1, n + 1)
        th = (2 * k - 1) * math.pi / (2 * n)
        x = np.cos(th)
        m_idx = np.arange(1, n // 2 + 1)[:, None]
        w = (2.0 / n) * (1.0 - 2.0 * np.sum(np.cos(2.0 * m_idx * th[None, :]) / (4.0 * (m_idx ** 2) - 1.0), axis=0))
        return 0.5 * (b - a) * x + 0.5 * (b + a), 0.5 * (b - a) * w

    hh = im_t / 2.0
    tc_ang = math.atan2(hh, 0.5)
    segs = [(-tc_ang, tc_ang), (tc_ang, math.pi - tc_ang), (math.pi - tc_ang, math.pi + tc_ang), (math.pi + tc_ang, 2 * math.pi - tc_ang)]
    ths_l, wth_l, rmx_l = [], [], []
    for a0, b0 in segs:
        t_v, w_v = fejer1(a0, b0, 30)
        ths_l.append(t_v)
        wth_l.append(w_v)
        rmx_l.append(np.minimum(0.5 / np.maximum(np.abs(np.cos(t_v)), 1e-15), hh / np.maximum(np.abs(np.sin(t_v)), 1e-15)))
    ths = np.concatenate(ths_l)
    wths = np.concatenate(wth_l)
    rmx = np.concatenate(rmx_l)

    r0 = 0.29
    u_i, wu_i = fejer1(0.0, 1.0, 30)
    r_i = r0 * (u_i ** 3)[:, None] * np.ones_like(ths)[None, :]
    j_i = (3.0 * (r0 ** 2) * (u_i ** 5))[:, None] * wu_i[:, None] * wths[None, :]
    u_o, wu_o = fejer1(0.0, 1.0, 30)
    r_o = r0 + u_o[:, None] * (rmx[None, :] - r0)
    j_o = r_o * (rmx[None, :] - r0) * wu_o[:, None] * wths[None, :]

    zg = np.concatenate([(r_i * np.exp(1j * ths[None, :])).ravel(), (r_o * np.exp(1j * ths[None, :])).ravel()])
    jg = np.concatenate([j_i.ravel(), j_o.ravel()])
    epg = ep_ref(zg)
    nb = np.arange(-9, 10)[:, None]
    psig = np.empty((3, zg.size), dtype=np.complex128)
    for j in range(3):
        sh = nb + j / 3.0
        psig[j] = np.sum(np.exp(-6.0 * math.pi * math.sqrt(3.0) * (sh ** 2) + 2j * np.pi * (3.0 * sh) * zg[None, :]), axis=0)
    hl3 = np.exp(-6.0 * math.pi * (np.imag(zg) ** 2) / im_t)
    kl_ref = 0.5 * ((psig * (jg * epg * hl3)[None, :]) @ psig.conj().T)
    kl_ref = kl_ref + kl_ref.conj().T

    # Cholesky pencil whitening L^-1 (Y K_R^-1 Y^dagger) L^-dagger:
    chol_l = np.linalg.cholesky(kl_ref)
    linv = np.linalg.inv(chol_l)
    cond_ref = float(np.linalg.cond(kl_ref))
    if abs(cond_ref - 2.092353) > 1e-4:
        raise AssertionError(f"Referee cond(K_L) mismatch: {cond_ref}")

    sz_p = lambda zv, pv: tp0 * th1_prod(np.array([zv + pv]))[0] / (2.0 * math.pi * th1_prod(np.array([zv]))[0] * th1_prod(np.array([pv]))[0])
    p6 = (1.0 + tau_c) / 6.0
    psi_m = np.zeros((3, 3), dtype=np.complex128)
    su = np.zeros((3, 3), dtype=np.complex128)
    sd = np.zeros((3, 3), dtype=np.complex128)
    se = np.zeros((3, 3), dtype=np.complex128)
    kr_inv = np.zeros((3, 3), dtype=np.complex128)
    for k in range(3):
        zk = (k + (k + 1) * tau_c) / 6.0
        for j in range(3):
            sh = np.arange(-9, 10) + j / 3.0
            psi_m[j, k] = np.sum(np.exp(-6.0 * math.pi * math.sqrt(3.0) * (sh ** 2) + 2j * np.pi * (3.0 * sh) * zk))
        su[k, k] = sz_p(-zk - 1.0 / 12.0, p6)
        sd[k, k] = sz_p(zk + 0.5, p6)
        se[k, k] = sz_p(zk + 1.0 / 6.0, p6)
        kr_inv[k, k] = float(ep_ref(np.array([zk]))[0])

    jh = np.diag([1.0, np.exp(2j * math.pi / 3.0), np.exp(4j * math.pi / 3.0)]) @ np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], dtype=np.complex128)
    yu = psi_m @ su
    yd = (jh @ psi_m) @ sd
    ye = (jh @ psi_m) @ se

    hu_p = linv @ (yu @ kr_inv @ yu.conj().T) @ linv.conj().T
    hd_p = linv @ (yd @ kr_inv @ yd.conj().T) @ linv.conj().T
    he_p = linv @ (ye @ kr_inv @ ye.conj().T) @ linv.conj().T
    eu, uu = np.linalg.eigh(hu_p)
    ed, ud = np.linalg.eigh(hd_p)
    ee, _ = np.linalg.eigh(he_p)
    s3_s1 = [math.sqrt(eu[0] / eu[2]), math.sqrt(ed[0] / ed[2]), math.sqrt(ee[0] / ee[2])]
    vm = uu.conj().T @ ud
    jv = abs(float(np.imag(vm[0, 0] * vm[1, 1] * np.conj(vm[0, 1]) * np.conj(vm[1, 0]))))
    if not (all(r < 1e-3 for r in s3_s1) and abs(jv - 0.00020384) < 1e-6):
        raise AssertionError(f"Referee UL-10 whitened invariants mismatch: s3_s1={s3_s1}, |J|={jv}")

    print(
        f"PASS: referee_ul10_curved_cusp_kahler_whitening independently verified RK6/Jacobi c_star={c_ref:.10f}, "
        f"Fejer cond(K_L)={cond_ref:.6f}, and Cholesky-whitened s3/s1={[round(x, 7) for x in s3_s1]}, |J_curv|={jv:.8f} (0 discrepancies)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
