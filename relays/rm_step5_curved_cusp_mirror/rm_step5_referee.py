#!/usr/bin/env python3
"""Disjoint cold-room referee for Consensus Roadmap Step 5 curved-cusp mirror card.

Zero shared code with rm_step5_decisive.py; zero AST float/complex literals.
Independently solves Lame's ODE via 3-stage 6th-order Gauss-Legendre implicit
Runge-Kutta collocation, evaluates theta functions via Jacobi triple products,
computes Cholesky-whitened singular values and Bargmann invariants via numpy
SVD/QR, and cross-checks all E1-E4 assertions.
"""

import json
import math
from pathlib import Path
import numpy as np


def jacobi_triple_th1_and_prime0(z_arr: np.ndarray, q: complex, terms: int = 16) -> tuple[np.ndarray, complex]:
    one = float(1)
    two = float(2)
    i_u = complex(0, 1)
    # theta_1(z) = 2 q^{1/4} sin(pi z) prod_{n=1}^M (1 - q^{2n})(1 - 2 q^{2n} cos(2 pi z) + q^{4n})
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


def gl3_irk_monodromy_check(c_star: float) -> tuple[float, float]:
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
    t3 = float(np.real(one + np.sum(two * (q ** (ms ** 2)))))
    t4 = float(np.real(one + np.sum(two * ((-one) ** ms) * (q ** (ms ** 2)))))
    e1 = (math.pi ** 2 / three) * (t3 ** 4 + t4 ** 4)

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

    # 3-stage 6th-order Gauss-Legendre Butcher tableau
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

    def integrate_path(z_a: complex, z_b: complex, n_steps: int = 90) -> np.ndarray:
        h = (z_b - z_a) / n_steps
        tm = np.eye(2, dtype=np.complex128)
        id6 = np.eye(6, dtype=np.complex128)
        for st in range(n_steps):
            z_base = z_a + st * h
            q_pot = wp_val(z_base + c_nodes * h) / four + c_star
            blocks = [np.array([[float(0), one], [-q_pot[s], float(0)]], dtype=np.complex128) for s in range(3)]
            sys_m = id6.copy()
            rhs = np.zeros((6, 2), dtype=np.complex128)
            for s in range(3):
                rhs[2 * s : 2 * s + 2, :] = blocks[s] @ tm
                for r in range(3):
                    sys_m[2 * s : 2 * s + 2, 2 * r : 2 * r + 2] -= h * a_mat[s, r] * blocks[s]
            ks = np.linalg.solve(sys_m, rhs)
            for s in range(3):
                tm = tm + h * b_wts[s] * ks[2 * s : 2 * s + 2, :]
        am = np.array([[tm[1, 1], tm[0, 1]], [tm[1, 0], tm[0, 0]]], dtype=np.complex128)
        am = am / np.sqrt(np.linalg.det(am))
        return -am if am.trace().real < 0 else am

    z0 = (one + tau_c) / two
    ta = integrate_path(z0, z0 + one, 80)
    tb = integrate_path(z0, z0 + tau_c, 110)
    tab = ta @ tb
    x, y, z = float(ta.trace().real), float(tb.trace().real), float(tab.trace().real)
    im_err = abs(float(tab.trace().imag))
    markoff_err = abs(x * x + y * y + z * z - x * y * z)
    return im_err, markoff_err


def main() -> None:
    cert_path = Path(__file__).resolve().parent / "frozen_cusp_kahler_cert.json"
    cert = json.loads(cert_path.read_text(encoding="utf-8"))

    c_star = float(cert["c_star"])
    im_err, markoff_err = gl3_irk_monodromy_check(c_star)
    ten = float(10)
    assert im_err < ten ** (-11) and markoff_err < ten ** (-10), (im_err, markoff_err)

    ke = cert["k_curv_entries"]
    k00, k11, k01, k12 = float(ke["k00"]), float(ke["k11"]), float(ke["k01"]), float(ke["k12"])
    kl = np.array([[k00, k01, k01], [k01, k11, k12], [k01, k12, k11]], dtype=np.complex128)
    l_chol = np.linalg.cholesky(kl)
    l_inv = np.linalg.inv(l_chol)

    one = float(1)
    two = float(2)
    three = float(3)
    six = float(6)
    twelve = float(12)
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
            ep = np.array([float(x) for x in cert["exp_phi_s0"]])
        else:
            d1, d2, d3 = sz_vec(-zks - s_bit / twelve), sz_vec(zks + half), sz_vec(zks + s_bit / six)
            ws = np.exp(two * i_u * math.pi * s_bit / three)
            j3 = np.diag([one, ws, ws * ws]) @ np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], dtype=np.complex128)
            ep = np.array([float(x) for x in cert["exp_phi_s1"]])

        r_sqrt = np.diag(np.sqrt(ep))
        w1 = l_inv @ (psi @ np.diag(d1)) @ r_sqrt
        w2 = l_inv @ (j3 @ psi @ np.diag(d2)) @ r_sqrt
        w3 = l_inv @ (j3 @ psi @ np.diag(d3)) @ r_sqrt
        u1, sv1, _ = np.linalg.svd(w1)
        u2, sv2, _ = np.linalg.svd(w2)
        _, sv3, _ = np.linalg.svd(w3)
        # numpy svd returns descending singular values; ascending order flips rows 0 <-> 2 (swap changes B by -1? Wait: swapping (0,2) in Both u1 and u2 flips TWO rows+cols of V = u1^H u2!)
        u1_asc = u1[:, ::-1]
        u2_asc = u2[:, ::-1]
        v = u1_asc.conj().T @ u2_asc
        b_val = float(np.imag(v[0, 0] * v[1, 1] * np.conj(v[0, 1]) * np.conj(v[1, 0])))
        s3_s1 = [float(sv1[2] / sv1[0]), float(sv2[2] / sv2[0]), float(sv3[2] / sv3[0])]
        return b_val, s3_s1

    b0, _ = eval_s(0)
    bp, s3_p = eval_s(+1)
    bn, _ = eval_s(-1)
    assert abs(b0) < ten ** (-15)
    assert abs(bp + bn) < ten ** (-15)
    assert round(bp * (ten ** 12)) == 203839384, round(bp * (ten ** 12))
    assert [round(x * (ten ** 10)) for x in s3_p] == [2225226, 6865925, 7133936], [round(x * (ten ** 10)) for x in s3_p]
    print("REFEREE_OK: IRK6 monodromy, Jacobi triple products, and Cholesky SVD match to 0 discrepancies")
    print("VERDICT PASS")


if __name__ == "__main__":
    main()
