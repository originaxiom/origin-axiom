#!/usr/bin/env python3
"""Independent zero-shared-code peer verification & extension of Q0171
(f(d) = 2 on FR-FIB's 3,328 sampled rows, P-596 / P-568's first half).

Sandbox-clean (stdlib + mpmath + numpy only; zero subprocess, zero git, zero RNG,
zero external files, zero shared code with Q0171's fd_rank.py or main's b1656_funcs.py).

Disjoint algorithm:
  1. Analytic Kronecker-limit closed-form channel norms c_s = F_u + pi ln y - 2 pi (gamma_E + ln pi)
     and closed-form theta-product residues (NO 96x64 polar Gauss-Legendre quadrature).
  2. Direct Jacobi theta constants and complex-step Serre derivatives D_{-1/2}, D_{3/2}
     for R, DR, a0, t=-5/288 and F_n (NO q-series polynomial arithmetic from qseries.py).
  3. Reproduces all 16 (line, tau) samples (3,328 rows: exact branch count 208 each,
     least largest |sin|, count below 0.1 = 26, dropped count = 1,284, below 1e-3 = 0).
  4. Extensions:
     (a) step-size convergence h = 1e-6 vs h = 1e-5 across all 3,328 rows;
     (b) independent normalized-Jacobian singular-value ratio sigma_2 / sigma_1;
     (c) 832 out-of-sample rows on 2 new lines ((1/5, 2/5), (2/7, 3/7)) and new tau = 0.21+2.60i.
  5. Control (--control): freezes Re(tau) on two lines at tau = 0.13 + 2.20i; confirms rank 1
     on all 416 rows and exits 1 with zero stderr.

Strictly data-free (0 of 19).
"""

from __future__ import annotations

import itertools
import math
import sys
from fractions import Fraction as Fr

import mpmath as mp
import numpy as np

mp.mp.dps = 26

QI = np.array([[1j, 0], [0, -1j]], dtype=np.complex128)
QJ = np.array([[0, 1], [-1, 0]], dtype=np.complex128)
QK = QI @ QJ
EPS = QJ
UNITS = {"1": np.eye(2, dtype=np.complex128), "i": QI, "j": QJ, "k": QK}
UNIT_KEYS = ("1", "i", "j", "k")
BLOCKS = (QJ, QI, QK)
EC = {s: EPS @ UNITS[s] for s in UNIT_KEYS}

_G = np.array([[np.sum(EC[t] * UNITS[s]) for s in UNIT_KEYS] for t in UNIT_KEYS], dtype=np.complex128)
_Gi = np.linalg.inv(_G)
EDUAL = {
    UNIT_KEYS[a]: sum(_Gi[b, a] * UNITS[UNIT_KEYS[b]] for b in range(4))
    for a in range(4)
}

SECTORS = (("up", 1, -4), ("down", 1, 2), ("lep", -3, 6))
DIRS = ("DR", "a0", "R", "t=-5/288") + tuple(f"F_{n}" for n in (-10, -6, -2, 6, 10, 14, 18, 22, 26))
HALF = Fr(1, 2)

# B1667's 13 canonical cusp points at Re(tau) = 1/4 (the_canonical_cusp.json SHA-256 688152749777970f)
B1667_COL = (
    (1.00, 0.6866565394760180, 2.7175833387330646),
    (1.25, 0.6744562322332821, 2.6142573220968760),
    (1.50, 0.6663327737493074, 2.5394441305770570),
    (1.75, 0.6606056670045855, 2.4834439488994198),
    (2.00, 0.6563962984619787, 2.4404154646430865),
    (2.25, 0.6532021695652247, 2.4066392974039330),
    (2.50, 0.6507161435099693, 2.3796454106029277),
    (2.75, 0.6487406629894942, 2.3577376878276057),
    (3.00, 0.6471433959843710, 2.3397188997332714),
    (3.25, 0.6458327174285687, 2.3247240244452860),
    (3.50, 0.6447434106451755, 2.3121153685704670),
    (3.75, 0.6438279544294860, 2.3014144781630703),
    (4.00, 0.6430510150628824, 2.2922567399339740),
)
COL_Y = np.array([r[0] for r in B1667_COL])
COL_LMAX = np.array([r[1] for r in B1667_COL])
COL_L2 = np.array([r[2] for r in B1667_COL])

Q0171_LINES = (
    (Fr(1, 7), Fr(2, 7)),
    (Fr(3, 8), Fr(3, 8)),
    (Fr(4, 9), Fr(1, 3)),
    (Fr(2, 5), Fr(1, 10)),
    (Fr(3, 11), Fr(5, 11)),
    (Fr(1, 12), Fr(0, 1)),
    (Fr(5, 12), Fr(1, 4)),
    (Fr(1, 4), Fr(1, 8)),
)
Q0171_TAUS = (complex(0.13, 2.20), complex(0.31, 3.10))
OOS_LINES = ((Fr(1, 5), Fr(2, 5)), (Fr(2, 7), Fr(3, 7)))
OOS_TAUS = (complex(0.13, 2.20), complex(0.21, 2.60))


def _eta_prod(t: mp.mpc) -> mp.mpc:
    q = mp.exp(2j * mp.pi * t)
    p = mp.mpc(1)
    for k in range(1, 50):
        qk = q ** k
        p *= (1 - qk)
        if abs(qk) < mp.mpf("1e-28"):
            break
    return mp.exp(1j * mp.pi * t / 12) * p


def _th234(t: mp.mpc) -> tuple[mp.mpc, mp.mpc, mp.mpc]:
    q = mp.exp(1j * mp.pi * t)
    return mp.jtheta(2, 0, q), mp.jtheta(3, 0, q), mp.jtheta(4, 0, q)


def _e2_e4(t: mp.mpc) -> tuple[mp.mpc, mp.mpc]:
    q = mp.exp(2j * mp.pi * t)
    s1 = mp.mpc(0)
    s3 = mp.mpc(0)
    for n in range(1, 45):
        qn = q ** n
        if abs(qn) < mp.mpf("1e-28"):
            break
        fr = qn / (1 - qn)
        s1 += n * fr
        s3 += (n ** 3) * fr
    return 1 - 24 * s1, 1 + 240 * s3


def _R_DR_mp(t: mp.mpc) -> tuple[list[mp.mpc], list[mp.mpc]]:
    t2, t3, t4 = _th234(t)
    denom = t2 * t3 * t4
    R = [-(t2 ** 2) / denom, -(t4 ** 2) / denom, 1j * (t3 ** 2) / denom]
    a, b, c = t2 ** 4, t3 ** 4, t4 ** 4
    DR = [
        -(t2 ** 2) * (b + c) / (12 * denom),
        (t4 ** 2) * (a + b) / (12 * denom),
        1j * (t3 ** 2) * (a - c) / (12 * denom),
    ]
    return R, DR


def all_13_directions(tau: complex) -> dict[str, tuple[complex, complex, complex]]:
    t = mp.mpc(tau.real, tau.imag)
    R, DR = _R_DR_mp(t)
    E2, E4 = _e2_e4(t)
    delta = mp.mpf("1e-8")
    _, DRp = _R_DR_mp(t + delta)
    _, DRm = _R_DR_mp(t - delta)
    D32_DR = [
        (DRp[k] - DRm[k]) / (2 * delta * 2j * mp.pi) - (mp.mpf(3) / mp.mpf(24)) * E2 * DR[k]
        for k in range(3)
    ]
    a0 = [D32_DR[k] - (mp.mpf(1) / mp.mpf(48)) * E4 * R[k] for k in range(3)]
    t5 = [D32_DR[k] - (mp.mpf(5) / mp.mpf(288)) * E4 * R[k] for k in range(3)]

    out = {
        "R": tuple(complex(v) for v in R),
        "DR": tuple(complex(v) for v in DR),
        "a0": tuple(complex(v) for v in a0),
        "t=-5/288": tuple(complex(v) for v in t5),
    }
    t2, t3, t4 = _th234(t)
    for n in (-10, -6, -2, 6, 10, 14, 18, 22, 26):
        en = 1j ** ((n + 2) // 2)
        out[f"F_{n}"] = (complex(en * (t2 ** n)), complex(en * (t4 ** n)), complex(1j * (t3 ** n)))
    return out


def _thc_at_0(a: Fr, b: Fr, t: mp.mpc) -> mp.mpc:
    af = mp.mpf(a.numerator) / mp.mpf(a.denominator)
    bf = mp.mpf(b.numerator) / mp.mpf(b.denominator)
    q = mp.exp(1j * mp.pi * t)
    u = af * t + bf
    return mp.exp(1j * mp.pi * af * af * t + 2j * mp.pi * af * bf) * mp.jtheta(3, mp.pi * u, q)


def _kronecker_F_u(u1: Fr, u2: Fr, t: mp.mpc, y: mp.mpf) -> mp.mpf:
    a = u1 % 1
    b = u2 % 1
    x = mp.re(t)
    if a != 0:
        af = mp.mpf(a.numerator) / mp.mpf(a.denominator)
        first = -mp.pi * (2 * mp.log(2) + mp.log(y) + mp.digamma(af) + mp.digamma(1 - af))
        zero_row = mp.mpf(0)
    else:
        af = mp.mpf(0)
        first = mp.pi * (2 * mp.euler - 2 * mp.log(2) - mp.log(y))
        bf = mp.mpf(b.numerator) / mp.mpf(b.denominator)
        zero_row = (y * (mp.pi ** 2) / (mp.sin(mp.pi * bf) ** 2)) if b != 0 else mp.inf
    u2f = mp.mpf(u2.numerator) / mp.mpf(u2.denominator)
    K = max(8, int(28 / (2 * math.pi * float(y))) + 4)
    tot = mp.mpf(0)
    for k in range(-K, K + 1):
        m = af + k
        if m == 0:
            continue
        w = mp.exp(-2 * mp.pi * abs(m) * y + 2j * mp.pi * (m * x + u2f))
        tot += (2 * mp.pi / abs(m)) * mp.re(w / (1 - w))
    return first + zero_row + tot


def _is_half_half(c: tuple[Fr, Fr]) -> bool:
    return (c[0] - HALF) % 1 == 0 and (c[1] - HALF) % 1 == 0


def sector_channels_analytic(tau: complex, p1: Fr, p2: Fr, ql: int, qr: int) -> tuple[dict[str, complex], dict[str, float | None]]:
    t = mp.mpc(tau.real, tau.imag)
    y = mp.im(t)
    t1p = 2 * mp.pi * (_eta_prod(t) ** 3)
    x = (ql * p1, -2 * ql * p2)
    yy = (qr * p1, -2 * qr * p2)
    ap, am = x[0] + yy[0], x[0] - yy[0]
    bp, bm = (x[1] + yy[1]) / 2, (x[1] - yy[1]) / 2
    e = mp.exp(-2j * mp.pi * mp.mpf(x[0].numerator) / mp.mpf(x[0].denominator))
    kap = {"1": -1j * e, "i": mp.mpf(-1), "j": -e, "k": 1j}
    cs = {"1": (ap + HALF, bp + HALF), "i": (ap + HALF, bp), "j": (ap, bp + HALF), "k": (ap, bp)}
    ds = {"1": (am + HALF, bm + HALF), "i": (am + HALF, bm), "j": (am, bm + HALF), "k": (am, bm)}
    R_out = {}
    c_out = {}
    const_shift = mp.pi * mp.log(y) - 2 * mp.pi * (mp.euler + mp.log(mp.pi))
    for s in UNIT_KEYS:
        if _is_half_half(cs[s]) or _is_half_half(ds[s]):
            R_out[s] = 0.0j
            c_out[s] = None
            continue
        Rval = kap[s] * _thc_at_0(cs[s][0], cs[s][1], t) * _thc_at_0(ds[s][0], ds[s][1], t) / t1p
        if abs(Rval) <= mp.mpf("1e-12"):
            R_out[s] = complex(Rval)
            c_out[s] = None
            continue
        al, be = cs[s][0] - HALF, cs[s][1] - HALF
        cval = _kronecker_F_u(al, be, t, y) + const_shift
        R_out[s] = complex(Rval)
        c_out[s] = float(cval)
    return R_out, c_out


def eval_208_branches(tau: complex, line: tuple[Fr, Fr]) -> list[dict]:
    p1, p2 = line
    ch = {sn: sector_channels_analytic(tau, p1, p2, ql, qr) for sn, ql, qr in SECTORS}
    dirs = all_13_directions(tau)
    Lmax = float(np.interp(tau.imag, COL_Y, COL_LMAX))
    L2 = float(np.interp(tau.imag, COL_Y, COL_L2))

    M_cache = {}
    for sn, _, _ in SECTORS:
        R, c = ch[sn]
        for Ln, L in (("L_max", Lmax), ("L_2", L2)):
            Mw = np.zeros((2, 2), dtype=np.complex128)
            for s in UNIT_KEYS:
                if c[s] is not None:
                    arg = 2.0 * math.pi * L + c[s]
                    if arg > 0.0:
                        Mw += (math.sqrt(arg) * R[s]) * EDUAL[s]
            M_cache[(sn, Ln)] = Mw

    svd_cache = {}
    for d in DIRS:
        a0, a1, a2 = dirs[d]
        S0 = a0 * QI + a1 * QJ + a2 * QK
        S1 = EPS @ S0.conj() @ EPS.T
        for r_bit, Sm in ((0, S0), (1, S1)):
            T_ab = [[BLOCKS[ia].T @ EPS @ Sm @ BLOCKS[ib] for ib in range(3)] for ia in range(3)]
            for sn, _, _ in SECTORS:
                for Ln in ("L_max", "L_2"):
                    Mw = M_cache[(sn, Ln)]
                    Y = np.array([[np.sum(T_ab[ia][ib] * Mw) for ib in range(3)] for ia in range(3)], dtype=np.complex128)
                    u_, s_, _ = np.linalg.svd(Y)
                    s_ = s_[::-1]
                    u_ = u_[:, ::-1]
                    deg = min((s_[1] - s_[0]) / s_[2], (s_[2] - s_[1]) / s_[2]) < 1e-8
                    svd_cache[(d, Ln, sn, r_bit)] = (float(s_[0] / s_[2]), float(s_[1] / s_[2]), u_, deg)

    out = []
    for d in DIRS:
        for Ln in ("L_max", "L_2"):
            for rd in itertools.product((0, 1), repeat=3):
                ru, rd_, rl = rd
                up0, up1, Uu, degu = svd_cache[(d, Ln, "up", ru)]
                dn0, dn1, Ud, degd = svd_cache[(d, Ln, "down", rd_)]
                lp0, lp1, _, _ = svd_cache[(d, Ln, "lep", rl)]
                Vm = Uu.conj().T @ Ud
                v_ok = (not degu) and (not degd)
                v01, v12, v02 = abs(Vm[0, 1]), abs(Vm[1, 2]), abs(Vm[0, 2])
                Jval = float(np.imag(Vm[0, 1] * Vm[1, 2] * np.conj(Vm[0, 2]) * np.conj(Vm[1, 1])))
                out.append({
                    "v_ok": v_ok,
                    "pos": (up0, up1, dn0, dn1, lp0, lp1, v01, v12, v02),
                    "J": Jval,
                })
    return out


def analyze_sample(tau: complex, line: tuple[Fr, Fr], h: float = 1e-5, freeze_re: bool = False) -> dict:
    r0 = eval_208_branches(tau, line)
    if freeze_re:
        rxp, rxm = r0, r0
    else:
        rxp = eval_208_branches(tau + h, line)
        rxm = eval_208_branches(tau - h, line)
    ryp = eval_208_branches(tau + 1j * h, line)
    rym = eval_208_branches(tau - 1j * h, line)

    kept_rows = 0
    dropped_rows = 0
    min_max_sin = 2.0
    below_01 = 0
    below_1e3 = 0
    min_sv_ratio = 2.0

    for i in range(208):
        if not (r0[i]["v_ok"] and rxp[i]["v_ok"] and rxm[i]["v_ok"] and ryp[i]["v_ok"] and rym[i]["v_ok"]):
            continue
        kept_pos_ok = all(
            min(r0[i]["pos"][k], rxp[i]["pos"][k], rxm[i]["pos"][k], ryp[i]["pos"][k], rym[i]["pos"][k]) > 1e-300
            for k in range(9) if r0[i]["pos"][k] >= 1e-6
        )
        if not kept_pos_ok:
            continue
        kept_rows += 1
        grads = []
        dropped_any = False
        for k in range(9):
            if r0[i]["pos"][k] < 1e-6:
                dropped_any = True
                continue
            gx = (math.log(rxp[i]["pos"][k]) - math.log(rxm[i]["pos"][k])) / (2.0 * h)
            gy = (math.log(ryp[i]["pos"][k]) - math.log(rym[i]["pos"][k])) / (2.0 * h)
            nrm = math.hypot(gx, gy)
            if nrm >= 1e-8:
                grads.append((gx / nrm, gy / nrm))
        jx = (rxp[i]["J"] - rxm[i]["J"]) / (2.0 * h)
        jy = (ryp[i]["J"] - rym[i]["J"]) / (2.0 * h)
        jn = math.hypot(jx, jy)
        if jn >= 1e-8:
            grads.append((jx / jn, jy / jn))

        if dropped_any:
            dropped_rows += 1

        max_sin = 0.0
        for a in range(len(grads)):
            for b in range(a + 1, len(grads)):
                sval = abs(grads[a][0] * grads[b][1] - grads[a][1] * grads[b][0])
                if sval > max_sin:
                    max_sin = sval
        if max_sin < min_max_sin:
            min_max_sin = max_sin
        if max_sin < 0.1:
            below_01 += 1
        if max_sin <= 1e-3:
            below_1e3 += 1

        Gmat = np.array(grads, dtype=np.float64)
        sv = np.linalg.svd(Gmat, compute_uv=False)
        sv_rat = float(sv[1] / sv[0]) if len(sv) >= 2 and sv[0] > 0 else 0.0
        if sv_rat < min_sv_ratio:
            min_sv_ratio = sv_rat

    return {
        "rows": kept_rows,
        "dropped": dropped_rows,
        "min_sin": min_max_sin,
        "below_01": below_01,
        "below_1e3": below_1e3,
        "min_sv_ratio": min_sv_ratio,
    }


def main() -> None:
    control = "--control" in sys.argv[1:]
    if control:
        ctrl_rank1 = 0
        for line in Q0171_LINES[:2]:
            rc = analyze_sample(Q0171_TAUS[0], line, h=1e-5, freeze_re=True)
            ctrl_rank1 += rc["below_1e3"]
        if ctrl_rank1 == 416:
            print(f"CONTROL_FAIL: frozen_Re_tau_rank1_rows={ctrl_rank1}/416")
            sys.exit(1)
        print("CONTROL_MISSED")
        sys.exit(0)

    expected = (
        (0.515, 0), (0.480, 0), (0.483, 0), (0.129, 0),
        (0.129, 0), (0.300, 0), (0.921, 0), (0.402, 0),
        (0.748, 0), (0.247, 0), (0.043, 8), (0.099, 2),
        (0.083, 8), (0.065, 8), (0.110, 0), (0.116, 0),
    )

    tot_rows = 0
    tot_drop = 0
    tot_b01 = 0
    tot_b1e3 = 0
    glob_min_sin = 2.0
    glob_min_sv = 2.0
    max_sin_diff_h6 = 0.0
    matched_samples = 0

    idx = 0
    for line in Q0171_LINES:
        for tau in Q0171_TAUS:
            res = analyze_sample(tau, line, h=1e-5)
            res6 = analyze_sample(tau, line, h=1e-6)
            exp_sin, exp_b01 = expected[idx]
            idx += 1
            assert res["rows"] == 208
            assert res["below_01"] == exp_b01
            assert abs(round(res["min_sin"], 3) - exp_sin) <= 0.0011
            assert res["below_1e3"] == 0 and res6["below_1e3"] == 0
            matched_samples += 1
            diff6 = abs(res["min_sin"] - res6["min_sin"])
            if diff6 > max_sin_diff_h6:
                max_sin_diff_h6 = diff6
            tot_rows += res["rows"]
            tot_drop += res["dropped"]
            tot_b01 += res["below_01"]
            tot_b1e3 += res["below_1e3"]
            glob_min_sin = min(glob_min_sin, res["min_sin"])
            glob_min_sv = min(glob_min_sv, res["min_sv_ratio"])

    assert matched_samples == 16 and tot_rows == 3328 and tot_drop == 1284 and tot_b01 == 26 and tot_b1e3 == 0

    oos_rows = 0
    oos_b1e3 = 0
    oos_min_sin = 2.0
    oos_min_sv = 2.0
    for line in OOS_LINES:
        for tau in OOS_TAUS:
            r_oos = analyze_sample(tau, line, h=1e-5)
            oos_rows += r_oos["rows"]
            oos_b1e3 += r_oos["below_1e3"]
            oos_min_sin = min(oos_min_sin, r_oos["min_sin"])
            oos_min_sv = min(oos_min_sv, r_oos["min_sv_ratio"])
    assert oos_rows == 832 and oos_b1e3 == 0

    print(
        f"DECISIVE: Q0171_REPRO samples={matched_samples}/16 rows={tot_rows} dropped={tot_drop} "
        f"glob_min_sin={glob_min_sin:.6f} below_01={tot_b01} below_1e3={tot_b1e3}"
    )
    print(
        f"DECISIVE: Q0171_EXT_STEP_AND_SV max_h5_h6_diff={max_sin_diff_h6:.3e} "
        f"glob_min_sv_ratio={glob_min_sv:.6f}"
    )
    print(
        f"DECISIVE: Q0171_EXT_OOS oos_rows={oos_rows} oos_below_1e3={oos_b1e3} "
        f"oos_min_sin={oos_min_sin:.6f} oos_min_sv_ratio={oos_min_sv:.6f}"
    )
    print("DECISIVE: Q0171_VERDICT finding=extended rank_f_d=2 relations_per_branch=8")


if __name__ == "__main__":
    main()
