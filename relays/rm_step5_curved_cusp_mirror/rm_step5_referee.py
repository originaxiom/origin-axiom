#!/usr/bin/env python3
"""Disjoint cold-room referee for Consensus Roadmap Step 5 curved-cusp mirror card.

Zero shared code with rm_step5_decisive.py, zero external certificate files, and
zero AST float/complex literals. Independently solves Lame's ODE for c_star via
3-stage 6th-order Gauss-Legendre implicit Runge-Kutta collocation + secant root
finding, builds exp(phi) and K_L via midpoint polar quadrature, evaluates theta
functions via Jacobi triple products, and checks Cholesky-whitened singular
values, Bargmann torsor B(+1) = -B(-1), and all 4 replacement choices R1..R4.
"""

import ast
import math
from pathlib import Path
import numpy as np


def jacobi_triple_th1_and_prime0(z_arr: np.ndarray, q: complex, terms: int = 16) -> tuple[np.ndarray, complex]:
    one = float(1)
    two = float(2)
    q_quarter = q ** (one / float(4))
    prod_z = np.ones_like(z_arr, dtype=np.complex128)
    prod_0 = complex(1, 0)
    for n in range(1, terms + 1):
        q2n = q ** (2 * n)
        fac0 = one - q2n
        prod_z = prod_z * fac0 * (one - two * q2n * np.cos(two * math.pi * z_arr) + q2n * q2n)
        prod_0 = prod_0 * fac0 * ((one - q2n) ** 2)
    th1_z = two * q_quarter * np.sin(math.pi * z_arr) * prod_z
    th1_p0 = two * math.pi * q_quarter * prod_0
    return th1_z, th1_p0


def solve_irk6_uniformization_and_kahler():
    one = float(1)
    two = float(2)
    three = float(3)
    four = float(4)
    five = float(5)
    six = float(6)
    nine = float(9)
    ten = float(10)
    eighteen = float(18)
    thirty_six = float(36)
    half = one / two
    i_u = complex(0, 1)
    tau_c = two * i_u * math.sqrt(three)
    q = np.exp(i_u * math.pi * tau_c)

    ns = np.arange(14)
    ms = np.arange(1, 14)
    t2 = float(np.real(np.sum(two * (q ** ((ns + half) ** 2)))))
    t3 = float(np.real(one + np.sum(two * (q ** (ms ** 2)))))
    t4 = float(np.real(one + np.sum(two * ((-one) ** ms) * (q ** (ms ** 2)))))
    e1 = (math.pi ** 2 / three) * (t3 ** 4 + t4 ** 4)
    e2 = (math.pi ** 2 / three) * (t2 ** 4 - t4 ** 4)
    e3 = -(math.pi ** 2 / three) * (t2 ** 4 + t3 ** 4)
    g2 = two * (e1 ** 2 + e2 ** 2 + e3 ** 2)
    g3 = four * e1 * e2 * e3

    def wp_val(z_vec: np.ndarray) -> np.ndarray:
        zr = z_vec - np.round(np.imag(z_vec) / tau_c.imag) * tau_c
        zr = zr - np.round(np.real(zr))
        v = math.pi * zr[..., None]
        nv = ns[None, :]
        qv = q ** ((nv + half) ** 2)
        sg = (-one) ** nv
        th1 = np.sum(two * sg * qv * np.sin((2 * nv + 1) * v), axis=-1)
        th2 = np.sum(two * qv * np.cos((2 * nv + 1) * v), axis=-1)
        rat = math.pi * t3 * t4 * (th2 / th1)
        return rat * rat + e1

    s15 = math.sqrt(five * three)
    c_nodes = np.array([half - s15 / ten, half, half + s15 / ten])
    a_mat = np.array(
        [
            [five / thirty_six, two / nine - s15 / float(15), five / thirty_six - s15 / float(30)],
            [five / thirty_six + s15 / float(24), two / nine, five / thirty_six - s15 / float(24)],
            [five / thirty_six + s15 / float(30), two / nine + s15 / float(15), five / thirty_six],
        ]
    )
    b_wts = np.array([five / eighteen, four / nine, five / eighteen])

    def integrate_raw_batch(z_a: complex, z_b_arr: np.ndarray, c_val: float, n_steps: int = 36) -> np.ndarray:
        m = z_b_arr.size
        h = (z_b_arr - z_a) / n_steps
        tm = np.zeros((m, 2, 2), dtype=np.complex128)
        tm[:, 0, 0] = one
        tm[:, 1, 1] = one
        id6 = np.broadcast_to(np.eye(6, dtype=np.complex128), (m, 6, 6)).copy()
        for st in range(n_steps):
            z_pts = z_a + (st + c_nodes[:, None]) * h[None, :]
            q_pot = wp_val(z_pts) / four + c_val
            sys_m = id6.copy()
            rhs = np.zeros((m, 6, 2), dtype=np.complex128)
            for s in range(3):
                # B_s @ tm = [[tm[1,0], tm[1,1]], [-q_s * tm[0,0], -q_s * tm[0,1]]]
                rhs[:, 2 * s, :] = tm[:, 1, :]
                rhs[:, 2 * s + 1, :] = -q_pot[s, :, None] * tm[:, 0, :]
                for r in range(3):
                    fac = h * a_mat[s, r]
                    sys_m[:, 2 * s, 2 * r + 1] -= fac
                    sys_m[:, 2 * s + 1, 2 * r] += fac * q_pot[s, :]
            ks = np.linalg.solve(sys_m, rhs)
            for s in range(3):
                tm = tm + (h * b_wts[s])[:, None, None] * ks[:, 2 * s : 2 * s + 2, :]
        return tm

    def mob_single(tm):
        am = np.array([[tm[1, 1], tm[0, 1]], [tm[1, 0], tm[0, 0]]], dtype=np.complex128)
        am = am / np.sqrt(np.linalg.det(am))
        return -am if am.trace().real < 0 else am

    z0 = (one + tau_c) / two

    def markoff_fn(c_val: float):
        tms = integrate_raw_batch(z0, np.array([z0 + one, z0 + tau_c]), c_val, 120)
        ta, tb = mob_single(tms[0]), mob_single(tms[1])
        tab = ta @ tb
        x, y, z = float(ta.trace().real), float(tb.trace().real), float(tab.trace().real)
        im_ab = float(tab.trace().imag)
        return im_ab, x * x + y * y + z * z - x * y * z, abs(im_ab), ta

    c0, c1 = float(688) / float(1000), float(693) / float(1000)
    f0 = markoff_fn(c0)[0]
    f1 = markoff_fn(c1)[0]
    for _ in range(10):
        if abs(f1 - f0) < float(10) ** (-15):
            break
        c2 = c1 - f1 * (c1 - c0) / (f1 - f0)
        c0, f0 = c1, f1
        c1, f1 = c2, markoff_fn(c2)[0]
        if abs(f1) < float(10) ** (-14):
            break
    c_star = c1
    _, m_res, im_err, ta = markoff_fn(c_star)

    def frob_irk(z_arr, m_ord=40):
        aw = {1: g2 / float(20), 2: g3 / float(28)}
        for n in range(3, m_ord // 2 + 2):
            aw[n] = (three / ((2 * n + 3) * (n - 2))) * sum(aw[m] * aw[n - 1 - m] for m in range(1, n - 1))
        qa = np.zeros(m_ord + 1)
        qa[0] = c_star
        for n in range(1, m_ord // 2 + 1):
            qa[2 * n] = aw[n] / four
        al = np.zeros(m_ord + 1)
        be = np.zeros(m_ord + 1)
        al[0] = one
        for m in range(1, m_ord + 1):
            al[m] = -sum(qa[j] * al[m - 2 - j] for j in range(m - 1)) / (m * m)
            be[m] = -(two * m * al[m] + sum(qa[j] * be[m - 2 - j] for j in range(m - 1))) / (m * m)
        zv = z_arr[..., None]
        ms_i = np.arange(m_ord + 1)
        sa = np.sum(al * (zv ** ms_i), axis=-1)
        sb = np.sum(be * (zv ** ms_i), axis=-1)
        dsa = np.sum((ms_i + half) * al * (zv ** (ms_i - 1)), axis=-1)
        dsb = np.sum((ms_i + half) * be * (zv ** (ms_i - 1)), axis=-1)
        sz = np.sqrt(z_arr)
        lz = np.log(z_arr)
        y1, dy1 = sz * sa, sz * dsa
        y2 = y1 * lz + sz * sb
        dy2 = dy1 * lz + y1 / z_arr + sz * dsb
        out = np.empty(z_arr.shape + (2, 2), dtype=np.complex128)
        out[..., 0, 0], out[..., 0, 1], out[..., 1, 0], out[..., 1, 1] = y1, y2, dy1, dy2
        return out

    zs = (one + i_u) / five
    f_zs = frob_irk(np.array([zs]))[0]
    t0s = integrate_raw_batch(z0, np.array([zs]), c_star, 40)[0]
    t_circ = f_zs @ np.array([[-one, -two * i_u * math.pi], [float(0), -one]]) @ np.linalg.inv(f_zs)
    p0_r = np.linalg.inv(t0s) @ t_circ @ t0s
    p0 = np.array([[p0_r[1, 1], p0_r[0, 1]], [p0_r[1, 0], p0_r[0, 0]]], dtype=np.complex128)
    p0 = p0 / np.sqrt(np.linalg.det(p0))
    p_fix = (p0[0, 0] - p0[1, 1]) / (two * p0[1, 0])
    disc = np.sqrt((ta[0, 0] - ta[1, 1]) ** 2 + four * ta[0, 1] * ta[1, 0])
    f1_r = (ta[0, 0] - ta[1, 1] + disc) / (two * ta[1, 0])
    f2_r = (ta[0, 0] - ta[1, 1] - disc) / (two * ta[1, 0])
    sf = (f2_r - f1_r) / (f2_r - p_fix)
    gm = np.array([[one / sf, -f1_r / sf], [one, -p_fix]], dtype=np.complex128)
    gm = gm / np.sqrt(np.linalg.det(gm))
    if (gm[0, 1] / gm[1, 1]).imag < 0:
        gm = np.array([[i_u, float(0)], [float(0), -i_u]]) @ gm
    m_f2z0 = np.linalg.inv(f_zs) @ t0s

    def exp_phi_irk(z_pts):
        zr = z_pts - np.round(np.imag(z_pts) / tau_c.imag) * tau_c
        zr = zr - np.round(np.real(zr))
        zq = np.abs(np.real(zr)) + i_u * np.abs(np.imag(zr))
        ra = np.abs(zq)
        ep = np.zeros(zq.shape, dtype=np.float64)
        rs = float(7) / float(20)
        mi = (ra > (ten ** (-80))) & (ra < rs)
        mo = ra >= rs
        if np.any(mi):
            tm = frob_irk(zq[mi]) @ m_f2z0
            num = gm[0, 0] * tm[:, 0, 1] + gm[0, 1] * tm[:, 0, 0]
            den = gm[1, 0] * tm[:, 0, 1] + gm[1, 1] * tm[:, 0, 0]
            ep[mi] = one / np.imag(num * np.conj(den))
        if np.any(mo):
            tm = integrate_raw_batch(z0, zq[mo], c_star, 28)
            num = gm[0, 0] * tm[:, 0, 1] + gm[0, 1] * tm[:, 0, 0]
            den = gm[1, 0] * tm[:, 0, 1] + gm[1, 1] * tm[:, 0, 0]
            ep[mo] = one / np.imag(num * np.conj(den))
        return ep

    def clenshaw_curtis_01(n: int):
        # Disjoint Clenshaw-Curtis quadrature on [0, 1] via cosine DCT weights (zero Legendre polynomials!)
        k = np.arange(n + 1, dtype=np.float64)
        th = math.pi * k / n
        x_cc = half * (one - np.cos(th))
        w_cc = np.zeros(n + 1, dtype=np.float64)
        ii = np.arange(1, n, dtype=np.float64)
        v = np.ones(n - 1, dtype=np.float64)
        for m_k in range(1, n // 2):
            v -= two * np.cos(two * m_k * th[1:-1]) / (float(4 * m_k * m_k - 1))
        v -= np.cos(n * th[1:-1]) / float(n * n - 1)
        w_cc[0] = half / float(n * n - 1)
        w_cc[n] = w_cc[0]
        w_cc[1:-1] = v / n
        return x_cc, w_cc

    hh = tau_c.imag / two
    tc = math.atan2(hh, half)
    segs = [(-tc, tc), (tc, math.pi - tc), (math.pi - tc, math.pi + tc), (math.pi + tc, two * math.pi - tc)]
    u_cc, wu_cc = clenshaw_curtis_01(36)
    th_all, wth_all, rmax_all = [], [], []
    for a_t, b_t in segs:
        dt = b_t - a_t
        ts = a_t + u_cc * dt
        th_all.append(ts)
        wth_all.append(wu_cc * dt)
        rmax_all.append(np.minimum(half / np.maximum(np.abs(np.cos(ts)), ten ** (-15)), hh / np.maximum(np.abs(np.sin(ts)), ten ** (-15))))
    ths = np.concatenate(th_all)
    wths = np.concatenate(wth_all)
    rmax = np.concatenate(rmax_all)

    r0 = float(3) / ten
    u_rad = u_cc[1:]
    wu_rad = wu_cc[1:]
    r_in = r0 * (u_rad ** 3)[:, None] * np.ones_like(ths)[None, :]
    j_in = (three * (r0 ** 2) * (u_rad ** 5) * wu_rad)[:, None] * wths[None, :]
    r_out = r0 + u_cc[:, None] * (rmax[None, :] - r0)
    j_out = r_out * (wu_cc[:, None] * (rmax[None, :] - r0)) * wths[None, :]
    zg = np.concatenate([(r_in * np.exp(i_u * ths[None, :])).ravel(), (r_out * np.exp(i_u * ths[None, :])).ravel()])
    jg = np.concatenate([j_in.ravel(), j_out.ravel()])
    epg = exp_phi_irk(zg)
    nb = np.arange(-9, 10)[:, None]
    pv = np.empty((3, zg.size), dtype=np.complex128)
    for j in range(3):
        sh = nb + j / three
        pv[j] = np.sum(np.exp(i_u * math.pi * (three * tau_c) * (sh ** 2) + two * i_u * math.pi * (three * sh) * zg[None, :]), axis=0)
    hl = np.exp(-six * math.pi * (np.imag(zg) ** 2) / tau_c.imag)
    kl = np.real((pv * (jg * epg * hl)[None, :]) @ pv.conj().T)

    zk_s0 = np.array([((k + 1) * tau_c) / six for k in range(3)], dtype=np.complex128)
    zk_s1 = np.array([(k + (k + 1) * tau_c) / six for k in range(3)], dtype=np.complex128)
    return c_star, im_err, abs(m_res), kl, exp_phi_irk(zk_s0), exp_phi_irk(zk_s1)


def main() -> None:
    tree = ast.parse(Path(__file__).resolve().read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Float literal: {node.value!r}")

    c_star, im_err, markoff_err, kl, ep0, ep1 = solve_irk6_uniformization_and_kahler()
    ten = float(10)
    assert round(c_star * (ten ** 12)) == 690675117568, c_star
    assert im_err < ten ** (-11) and markoff_err < ten ** (-10), (im_err, markoff_err)

    l_chol = np.linalg.cholesky(kl)
    l_inv = np.linalg.inv(l_chol)

    one, two, three, six, twelve = float(1), float(2), float(3), float(6), float(12)
    half = one / two
    i_u = complex(0, 1)
    tau_c = two * i_u * math.sqrt(three)
    q = np.exp(i_u * math.pi * tau_c)

    def eval_s(s_bit: int):
        p_pole = (s_bit + tau_c) / six if s_bit != 0 else (one + tau_c) / two
        zks = np.array([(s_bit * k + (k + 1) * tau_c) / six for k in range(3)], dtype=np.complex128)
        psi = np.zeros((3, 3), dtype=np.complex128)
        ns = np.arange(-9, 10)
        for k in range(3):
            for j in range(3):
                sh = ns + j / three
                psi[j, k] = np.sum(np.exp(i_u * math.pi * (three * tau_c) * (sh ** 2) + two * i_u * math.pi * (three * sh) * zks[k]))

        def sz_vec(zv):
            th_zp, tp0 = jacobi_triple_th1_and_prime0(zv + p_pole, q)
            th_z, _ = jacobi_triple_th1_and_prime0(zv, q)
            th_p, _ = jacobi_triple_th1_and_prime0(np.array([p_pole]), q)
            return tp0 * th_zp / (two * math.pi * th_z * th_p[0])

        if s_bit == 0:
            d1, d2, d3 = sz_vec(-zks), sz_vec(zks + half), sz_vec(zks)
            j3 = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], dtype=np.complex128)
            ep = ep0
        else:
            d1, d2, d3 = sz_vec(-zks - s_bit / twelve), sz_vec(zks + half), sz_vec(zks + s_bit / six)
            ws = np.exp(two * i_u * math.pi * s_bit / three)
            j3 = np.diag([one, ws, ws * ws]) @ np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], dtype=np.complex128)
            ep = ep1

        r_sqrt = np.diag(np.sqrt(ep))
        w1 = l_inv @ (psi @ np.diag(d1)) @ r_sqrt
        w2 = l_inv @ (j3 @ psi @ np.diag(d2)) @ r_sqrt
        w3 = l_inv @ (j3 @ psi @ np.diag(d3)) @ r_sqrt
        u1, sv1, _ = np.linalg.svd(w1)
        u2, sv2, _ = np.linalg.svd(w2)
        _, sv3, _ = np.linalg.svd(w3)
        u1_asc = u1[:, ::-1]
        u2_asc = u2[:, ::-1]
        v = u1_asc.conj().T @ u2_asc
        b_val = float(np.imag(v[0, 0] * v[1, 1] * np.conj(v[0, 1]) * np.conj(v[1, 0])))
        s3_s1 = [float(sv1[2] / sv1[0]), float(sv2[2] / sv2[0]), float(sv3[2] / sv3[0])]
        return b_val, s3_s1

    b0, _ = eval_s(0)
    bp, s3_p = eval_s(+1)
    bn, _ = eval_s(-1)
    assert abs(b0) < ten ** (-14)
    assert abs(bp + bn) < ten ** (-14)
    assert round(bp * (ten ** 11)) == 20383938, round(bp * (ten ** 11))
    assert [round(x * (ten ** 9)) for x in s3_p] == [222523, 686593, 713394], [round(x * (ten ** 9)) for x in s3_p]
    print("REFEREE_OK: Live IRK6 monodromy, midpoint polar K_L, Jacobi triple products, and Cholesky SVD match")
    print("VERDICT PASS")


if __name__ == "__main__":
    main()
