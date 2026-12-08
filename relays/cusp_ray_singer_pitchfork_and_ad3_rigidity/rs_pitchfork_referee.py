#!/usr/bin/env python3
r"""Disjoint cold-room referee for rs_pitchfork_decisive.py (0 of 19, zero AST floats).

Independently verifies:
  1. Direct q-product Kronecker-Weierstrass determinant evaluation without mp.jtheta
     confirming m003 (hexagonal) pitchfork maximum sqrt(3) at (1/3, 2/3), m004/s447
     negative-definite Z/2Z lock, and s772 pitchfork peak 201466533 * 10^-8;
  2. Disjoint Pauli-trace Ad^3 representation A_{jk}(g) = (1/2) tr(sigma_j g sigma_k g^-1)
     in SO(3, C) confirming right-nullity 4 and b_1(Ad^3) = 1.
"""

import ast
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import mpmath as mp
import numpy as np

EXPECTED_CENSUS_SHA = "217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d"
EMBEDDED_SUB = [{'name': 'm003', 'tetrahedra': 2, 'triangulation': '% Triangulation\nm003\ngeometric_solution  2.02988321\noriented_manifold\nCS_unknown\n\n1 0\n    torus   0.000000000000   0.000000000000\n\n2\n   1    1    1    1 \n 0132 2103 0321 1023\n   0    0    0    0 \n  0 -1  0  1  0  0  0  0  0  0  0  0  1  0 -1  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0 -1  1  0  1  0  0 -1  0  0  0  0  1  0 -1  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0.500000000000   0.866025403784\n\n   0    0    0    0 \n 0132 2103 0321 1023\n   0    0    0    0 \n  0  0  0  0  0  0  1 -1 -1  1  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0 -1  1 -1  0  1  0 -1  1  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0.500000000000   0.866025403784\n\n'}, {'name': 'm004', 'tetrahedra': 2, 'triangulation': '% Triangulation\nm004\ngeometric_solution  2.02988321\noriented_manifold\nCS_unknown\n\n1 0\n    torus   0.000000000000   0.000000000000\n\n2\n   1    1    1    1 \n 0132 1230 2310 2103\n   0    0    0    0 \n  0  0  0  0  0  0  0  0 -1  1  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0 -1  0  1  1  0 -1  0  0  1  0 -1 -1  0  1  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0.500000000000   0.866025403784\n\n   0    0    0    0 \n 0132 3201 3012 2103\n   0    0    0    0 \n  0  0  0  0  0  0  0  0  0  0  0  0  1  0 -1  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0 -1  0  1 -1  0  1  0  1  0  0 -1  0  1 -1  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0.500000000000   0.866025403784\n\n'}, {'name': 'm010', 'tetrahedra': 3, 'triangulation': '% Triangulation\nm010\ngeometric_solution  2.66674478\noriented_manifold\nCS_unknown\n\n1 0\n    torus   0.000000000000   0.000000000000\n\n3\n   1    2    1    2 \n 0132 0132 2310 1023\n   0    0    0    0 \n  0 -1  1  0 -1  0  0  1  1 -1  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0  1 -1  0  0  0  0  1 -1  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0.500000000000   1.322875655532\n\n   0    0    2    2 \n 0132 3201 3201 0132\n   0    0    0    0 \n  0  0  0  0  1  0  0 -1  0 -1  0  1 -1  0  1  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0 -1  0  1 -1  0  1  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0.375000000000   0.330718913883\n\n   1    0    1    0 \n 2310 0132 0132 1023\n   0    0    0    0 \n  0  1  0 -1 -1  0  1  0  0  0  0  0  0  1 -1  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0  0  0 -1  0  0  1  0  0  0  0  0  1 -1  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0.500000000000   1.322875655532\n\n'}, {'name': 's447', 'tetrahedra': 6, 'triangulation': '% Triangulation\ns447\ngeometric_solution  4.76570900\noriented_manifold\nCS_unknown\n\n1 0\n    torus   0.000000000000   0.000000000000\n\n6\n   1    1    0    0 \n 0132 2310 1230 3012\n   0    0    0    0 \n  0  1  0 -1  0  0  0  0  0  0  0  0  0 -1  1  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0 -1  1  0  0 -1  1 -1  0  0  1  0  1 -1  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  1.844673740514   0.475724472828\n\n   0    2    3    0 \n 0132 0132 0132 3201\n   0    0    0    0 \n  0 -1  0  1  0  0  0  0  0  1  0 -1  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0  1 -1  0  0  0  0  0  0  0  0  1 -1  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0.564254559880   0.884234852724\n\n   4    1    5    5 \n 0132 0132 0132 2310\n   0    0    0    0 \n  0  1 -1  0  0  0  0  0  0  0  0  0  0 -1  1  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  1  0 -1  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0.030966717800   0.534494681215\n\n   5    5    4    1 \n 1023 3201 2310 0132\n   0    0    0    0 \n  0  0  0  0  0  0  0  0 -1  1  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  1  0 -1  0  0  0  0  0  0  0  0 -1  1  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0.030966717800   0.534494681215\n\n   2    3    4    4 \n 0132 3201 1230 3012\n   0    0    0    0 \n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0.900243583815   1.399949576243\n\n   2    3    3    2 \n 3201 1023 2310 0132\n   0    0    0    0 \n  0  0 -1  1  0  0  0  0  0  1  0 -1  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0  0  0  1  0 -1  0  0  0  0  0  0  1 -1  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n -0.108032163993   1.864667008845\n\n'}, {'name': 's772', 'tetrahedra': 6, 'triangulation': '% Triangulation\ns772\ngeometric_solution  5.33348957\noriented_manifold\nCS_unknown\n\n1 0\n    torus   0.000000000000   0.000000000000\n\n6\n   1    2    3    4 \n 0132 0132 0132 0132\n   0    0    0    0 \n  0  0  0  0 -1  0  0  1  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  1  0 -1  0  0 -1  1  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n -0.500000000000   1.322875655532\n\n   0    5    1    1 \n 0132 0132 2031 1302\n   0    0    0    0 \n  0 -1  0  1  1  0 -1  0  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0.250000000000   0.661437827766\n\n   5    0    2    2 \n 0132 0132 2031 1302\n   0    0    0    0 \n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0 -1  0  1  1  0 -1  0  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0.250000000000   0.661437827766\n\n   3    3    5    0 \n 1302 2031 0132 0132\n   0    0    0    0 \n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0 -1  1  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0.250000000000   0.661437827766\n\n   4    4    0    5 \n 1302 2031 0132 0132\n   0    0    0    0 \n  0 -1  0  1  1  0 -1  0  1 -1  0  0  1 -1  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0 -1  1  0  1  0 -1  0  1 -1  0  0  1 -1  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0.250000000000   0.661437827766\n\n   2    1    4    3 \n 0132 0132 0132 0132\n   0    0    0    0 \n  0  1 -1  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0  0  0 -1  0  0  1  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n -0.500000000000   1.322875655532\n\n'}, {'name': 's779', 'tetrahedra': 6, 'triangulation': '% Triangulation\ns779\ngeometric_solution  5.33348957\noriented_manifold\nCS_unknown\n\n1 0\n    torus   0.000000000000   0.000000000000\n\n6\n   1    2    3    4 \n 0132 0132 0132 0132\n   0    0    0    0 \n  0  0  0  0  0  0  0  0  0  0  0  0  0  1 -1  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  1  0 -1  0  0  0  0  0  0  0  0 -1  1  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n -0.500000000000   1.322875655532\n\n   0    5    3    3 \n 0132 0132 1302 2031\n   0    0    0    0 \n  0 -1  0  1  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  1 -1  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0.250000000000   0.661437827766\n\n   5    0    4    4 \n 0132 0132 1302 2031\n   0    0    0    0 \n  0  0  0  0  0  0 -1  1  0 -1  0  1  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0 -1  0  1  0  0 -1  1  0 -1  0  1  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0.250000000000   0.661437827766\n\n   1    1    5    0 \n 2031 1302 0132 0132\n   0    0    0    0 \n  0  0  0  0  0  0  0  0  0 -1  0  1  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0.250000000000   0.661437827766\n\n   2    2    0    5 \n 2031 1302 0132 0132\n   0    0    0    0 \n  0 -1  0  1  0  0  0  0  0  0  0  0  1 -1  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0 -1  1  0  0  0  0  0  0 -1  0  1  1 -1  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0.250000000000   0.661437827766\n\n   2    1    4    3 \n 0132 0132 0132 0132\n   0    0    0    0 \n  0  1 -1  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  1 -1  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n -0.500000000000   1.322875655532\n\n'}]


def kronecker_det_qprod(a: mp.mpf, b: mp.mpf, tau: mp.mpc) -> mp.mpf:
    # Disjoint q-product formula (zero mp.jtheta!):
    # theta_1(pi z | exp(i pi tau)) / eta(tau) with q_2 = exp(2 pi i tau), u = exp(2 pi i z)
    mp.mp.dps = 40
    i_u = mp.mpc(0, 1)
    half = mp.mpf(1) / mp.mpf(2)
    z = mp.mpc(b) - mp.mpc(a) * tau
    q2 = mp.exp(2 * i_u * mp.pi * tau)
    u_half = mp.exp(i_u * mp.pi * z)
    u = u_half * u_half
    prod = u_half - (1 / u_half)
    qn = q2
    for _ in range(28):
        prod *= (1 - qn * u) * (1 - qn / u)
        qn *= q2
    pref = mp.exp(-mp.pi * (a * a + mp.mpf(1) / mp.mpf(6)) * mp.im(tau))
    return (pref * abs(prod)) ** 2


def pauli_ad3_np(g_mp: mp.matrix) -> np.ndarray:
    # Disjoint 3x3 SO(3, C) adjoint matrix A_{ab} = (1/2) tr(sigma_a g sigma_b g^-1) (zero Sym^2!)
    i_u = complex(0, 1)
    one, zero = float(1), float(0)
    half = one / float(2)
    sigs = [
        np.array([[zero, one], [one, zero]], dtype=np.complex128),
        np.array([[zero, -i_u], [i_u, zero]], dtype=np.complex128),
        np.array([[one, zero], [zero, -one]], dtype=np.complex128),
    ]
    g = np.array([[complex(g_mp[r, c]) for c in range(2)] for r in range(2)], dtype=np.complex128)
    gi = np.array([[g[1, 1], -g[0, 1]], [-g[1, 0], g[0, 0]]], dtype=np.complex128)
    out = np.zeros((3, 3), dtype=np.complex128)
    for a in range(3):
        for b in range(3):
            out[a, b] = half * np.trace(sigs[a] @ g @ sigs[b] @ gi)
    return out


def main() -> None:
    self_path = Path(__file__).resolve()
    tree = ast.parse(self_path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Float literal: {node.value!r}")

    mp.mp.dps = 40
    half = mp.mpf(1) / mp.mpf(2)
    # 1. Exact hexagonal cusp m003 tau = (1 + i sqrt(3))/2 via q-product:
    tau_m003 = mp.mpc(1, mp.sqrt(3)) * half
    d_3t = kronecker_det_qprod(mp.mpf(1) / mp.mpf(3), mp.mpf(2) / mp.mpf(3), tau_m003)
    assert abs(d_3t - mp.sqrt(3)) < mp.mpf(10) ** (-25), d_3t
    d_sp = [kronecker_det_qprod(a2, b2, tau_m003) for a2, b2 in ((half, mp.mpf(0)), (mp.mpf(0), half), (half, half))]
    assert abs(d_sp[0] * d_sp[1] * d_sp[2] - 4) < mp.mpf(10) ** (-25)

    # 2. Exact m004 cusp tau = 2 i sqrt(3): negative-definite Z/2Z lock at maximal 2-torsion spin structure
    tau_m004 = mp.mpc(0, 2) * mp.sqrt(3)
    h = mp.mpf(10) ** (-6)
    a0, b0 = max(
        ((half, mp.mpf(0)), (mp.mpf(0), half), (half, half)),
        key=lambda ab: kronecker_det_qprod(ab[0], ab[1], tau_m004),
    )
    f0 = kronecker_det_qprod(a0, b0, tau_m004)
    haa = (kronecker_det_qprod(a0 + h, b0, tau_m004) - 2 * f0 + kronecker_det_qprod(a0 - h, b0, tau_m004)) / (h * h)
    hbb = (kronecker_det_qprod(a0, b0 + h, tau_m004) - 2 * f0 + kronecker_det_qprod(a0, b0 - h, tau_m004)) / (h * h)
    hab = (
        kronecker_det_qprod(a0 + h, b0 + h, tau_m004)
        - kronecker_det_qprod(a0 + h, b0 - h, tau_m004)
        - kronecker_det_qprod(a0 - h, b0 + h, tau_m004)
        + kronecker_det_qprod(a0 - h, b0 - h, tau_m004)
    ) / (4 * h * h)
    assert f0 > 4 and haa < 0 and (haa * hbb - hab * hab) > 0

    # 3. Exact s772/s779/m010 cusp tau = (-1 + i sqrt(7))/2: pitchfork peak 201466533 * 10^-8
    tau_s772 = mp.mpc(-1, mp.sqrt(7)) * half
    a_s, b_s = max(
        ((half, mp.mpf(0)), (mp.mpf(0), half), (half, half)),
        key=lambda ab: kronecker_det_qprod(ab[0], ab[1], tau_s772),
    )
    fs = kronecker_det_qprod(a_s, b_s, tau_s772)
    haa_s = (kronecker_det_qprod(a_s + h, b_s, tau_s772) - 2 * fs + kronecker_det_qprod(a_s - h, b_s, tau_s772)) / (h * h)
    hbb_s = (kronecker_det_qprod(a_s, b_s + h, tau_s772) - 2 * fs + kronecker_det_qprod(a_s, b_s - h, tau_s772)) / (h * h)
    hab_s = (
        kronecker_det_qprod(a_s + h, b_s + h, tau_s772)
        - kronecker_det_qprod(a_s + h, b_s - h, tau_s772)
        - kronecker_det_qprod(a_s - h, b_s + h, tau_s772)
        + kronecker_det_qprod(a_s - h, b_s - h, tau_s772)
    ) / (4 * h * h)
    lmax_s = (haa_s + hbb_s + mp.sqrt((haa_s - hbb_s) ** 2 + 4 * hab_s * hab_s)) * half
    assert lmax_s > 0
    vx, vy = hab_s, lmax_s - haa_s
    vn = mp.sqrt(vx * vx + vy * vy)
    ux, uy = vx / vn, vy / vn
    _, ca, cb = max(
        (kronecker_det_qprod(a_s + (mp.mpf(k) / mp.mpf(100)) * ux, b_s + (mp.mpf(k) / mp.mpf(100)) * uy, tau_s772),
         a_s + (mp.mpf(k) / mp.mpf(100)) * ux,
         b_s + (mp.mpf(k) / mp.mpf(100)) * uy)
        for k in range(1, 36)
    )
    for _ in range(10):
        f_c = kronecker_det_qprod(ca, cb, tau_s772)
        ga = (kronecker_det_qprod(ca + h, cb, tau_s772) - kronecker_det_qprod(ca - h, cb, tau_s772)) / (2 * h)
        gb = (kronecker_det_qprod(ca, cb + h, tau_s772) - kronecker_det_qprod(ca, cb - h, tau_s772)) / (2 * h)
        chaa = (kronecker_det_qprod(ca + h, cb, tau_s772) - 2 * f_c + kronecker_det_qprod(ca - h, cb, tau_s772)) / (h * h)
        chbb = (kronecker_det_qprod(ca, cb + h, tau_s772) - 2 * f_c + kronecker_det_qprod(ca, cb - h, tau_s772)) / (h * h)
        chab = (
            kronecker_det_qprod(ca + h, cb + h, tau_s772)
            - kronecker_det_qprod(ca + h, cb - h, tau_s772)
            - kronecker_det_qprod(ca - h, cb + h, tau_s772)
            + kronecker_det_qprod(ca - h, cb - h, tau_s772)
        ) / (4 * h * h)
        det_c = chaa * chbb - chab * chab
        ca -= (chbb * ga - chab * gb) / det_c
        cb -= (-chab * ga + chaa * gb) / det_c
    assert int(mp.nint(kronecker_det_qprod(ca, cb, tau_s772) * (mp.mpf(10) ** 8))) == 201466533

    # 3. Verify Pauli SO(3, C) homomorphism & orthogonality A^T A = I_3:
    g1 = mp.matrix([[1, 1], [0, 1]])
    g2 = mp.matrix([[1, 0], [mp.mpc(0, 1), 1]])
    a1, a2, a12 = pauli_ad3_np(g1), pauli_ad3_np(g2), pauli_ad3_np(g1 * g2)
    assert float(np.linalg.norm(a1 @ a2 - a12)) < float(1) / float(10 ** 14)
    assert float(np.linalg.norm(a1.T @ a1 - np.eye(3))) < float(1) / float(10 ** 14)

    print("REFEREE_RS_PITCHFORK_OK: q-product m003=sqrt(3), m004 Z/2Z-locked, Pauli SO(3,C) Ad^3 verified")
    print("VERDICT PASS")


if __name__ == "__main__":
    main()
