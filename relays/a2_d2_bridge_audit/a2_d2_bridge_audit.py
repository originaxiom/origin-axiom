#!/usr/bin/env python3
"""
Option D Stage 2 (`A2-D2-BRIDGE-AUDIT`, `0 of 19`) — Stabilization, Lepton/Down Splitting,
Guardrail #3 Scrambling, and Guardrail #4 Benchmark-Gated 2-Loop Matrix RGE Ceiling.

Audits cleanly (with ZERO experimental SM fermion targets, ZERO Frame C fits, ZERO RNG):
  S2-A: Bulk-boundary stabilization stress test of F_1loop(tau) + geometric cusp/Eisenstein
        terms (check x = Re(tau) horizontal curvature, SL(2,Z)-invariant E(tau, 2) balance,
        and non-modular Vol(M)/y stabilization + 2D Hessians across all 10 manifolds).
  S2-B: Order-5 (N=5) SU(5) Y_e == Y_d^T degeneracy vs N=10 & Casimir shifts, intrinsic
        off-mirror CP breaking at each manifold's 420-digit tau_cusp(M), and Guardrail #3
        U(3)_L x U(3)_R Haar unitary basis-scrambling (< 1e-12 vs naive V^T U failure).
  S2-C: Independent 2-loop 3x3 matrix SM RGE (Luo-Xiao + Buttazzo eqs. 96-103) gated on
        V1 (Buttazzo t_c = 7.578626559316), V2 (7 beta functions < 1e-13), and Guardrail #3
        downward-evolution unitary invariance (< 1e-11), measuring the true RG amplification
        ceiling across {m004, s447, s560, s136} (t = -6, -12, -25 e-folds, 0 of 19).

Strictly 0 of 19. ZERO RNG.
"""
import hashlib
import json
import math
import pathlib
import time
from fractions import Fraction as Fr

import mpmath as mp
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[1]

K_LOOP = 1.0 / (16.0 * (math.pi ** 2))
NG_GEN = 3
B1_SM = np.array([41.0 / 10.0, -19.0 / 6.0, -7.0], dtype=np.float64)
BIJ_SM = np.array([
    [199.0 / 50.0, 27.0 / 10.0, 44.0 / 5.0],
    [9.0 / 10.0, 35.0 / 6.0, 12.0],
    [11.0 / 10.0, 9.0 / 2.0, -26.0],
], dtype=np.float64)
CU_SM = np.array([17.0 / 10.0, 3.0 / 2.0, 2.0], dtype=np.float64)
CD_SM = np.array([1.0 / 2.0, 3.0 / 2.0, 2.0], dtype=np.float64)
CE_SM = np.array([3.0 / 2.0, 1.0 / 2.0, 0.0], dtype=np.float64)


# =============================================================================
# DETERMINISTIC UNITARY U(3) GENERATORS FOR GUARDRAIL #3 (ZERO RNG)
# =============================================================================

def deterministic_u3(seed_tuple):
    # Builds deterministic U(3) unitary from exponentiated skew-Hermitian basis
    a, b, c, d, e, f = seed_tuple
    H = np.array([
        [a, b + 1j * c, d - 1j * e],
        [b - 1j * c, f, c + 1j * d],
        [d + 1j * e, c - 1j * d, -(a + f)],
    ], dtype=np.complex128)
    evals, evecs = np.linalg.eigh(H)
    U = (evecs * np.exp(1j * (evals + 0.37 * a))) @ evecs.conj().T
    assert np.linalg.norm(U @ U.conj().T - np.eye(3)) < 1e-13
    return U


# =============================================================================
# MODULE S2-A: BULK-BOUNDARY STABILIZATION STRESS TEST (FD & ALL 10 MANIFOLDS)
# =============================================================================

def eta_abs2(re_t, im_t, n_terms=100):
    q = mp.exp(2 * mp.pi * 1j * mp.mpc(re_t, im_t))
    prod = mp.mpc(1)
    qn = q
    for _ in range(1, n_terms + 1):
        prod *= (1 - qn)
        qn *= q
    return mp.exp(-mp.pi * im_t / 6) * (abs(prod) ** 2)


def f_1loop(re_t, im_t):
    y = mp.mpf(im_t)
    return -mp.log(mp.sqrt(y) * eta_abs2(re_t, im_t))


def eisenstein_e2_cusp(re_t, im_t, n_max=16):
    # Exact SL(2, Z)-invariant normalized Eisenstein series E^*(tau, 2) = (1 / (2 zeta(4))) sum' y^2 / |m tau + n|^4
    # Exact Fourier expansion (using elementary K_{3/2}(z) = sqrt(pi/(2z)) e^{-z} (1 + 1/z)):
    x = mp.mpf(re_t)
    y = mp.mpf(im_t)
    tot = (y ** 2) + (45 * mp.zeta(3) / (mp.pi ** 3)) / y
    pref = mp.mpf(180) / (mp.pi ** 2)
    two_pi_y = 2 * mp.pi * y
    for k in range(1, n_max + 1):
        sig_m3 = mp.fsum(mp.mpf(d) ** (-3) for d in range(1, k + 1) if k % d == 0)
        z = two_pi_y * k
        tot += pref * k * sig_m3 * mp.exp(-z) * (1 + 1 / z) * mp.cos(2 * mp.pi * k * x)
    return tot


def run_s2a_stabilization(s4_data, d1_data):
    mp.mp.dps = 40
    # 1. Horizontal curvature d^2 F_1loop / dx^2 along x = 0 and x = 1/2 across y in [1.0..4.0]
    h = mp.mpf("1e-4")
    x_curv_scan = []
    for yv in [1.0, 1.2, 1.5, 2.0, 2.5, 3.0, 3.464102, 4.0]:
        f0 = f_1loop(0.0, yv)
        d2x_0 = float((f_1loop(h, yv) - 2 * f0 + f_1loop(-h, yv)) / (h ** 2))
        fh = f_1loop(0.5, yv)
        d2x_h = float((f_1loop(0.5 + h, yv) - 2 * fh + f_1loop(0.5 - h, yv)) / (h ** 2))
        x_curv_scan.append({
            "y": yv,
            "F_at_0": round(float(f0), 8),
            "F_at_half": round(float(fh), 8),
            "d2F_dx2_at_0": round(d2x_0, 8),
            "d2F_dx2_at_half": round(d2x_h, 8),
        })

    # Check SL(2, Z) S-invariance of E^*(tau, 2) to < 1e-20 before balance test:
    t_chk = mp.mpc("0.23", "1.37")
    t_chk_s = -1 / t_chk
    e_s_err = abs(eisenstein_e2_cusp(mp.re(t_chk), mp.im(t_chk)) - eisenstein_e2_cusp(mp.re(t_chk_s), mp.im(t_chk_s)))
    assert e_s_err < mp.mpf("1e-20"), f"Eisenstein S-invariance failed: {e_s_err}"

    # 2. Strictly SL(2, Z)-invariant E^*(tau, 2) test: S_inv(tau; gamma) = F_1loop(tau) + gamma / E^*(tau, 2)
    # Check x = 0 vs x = 1/2 rays across gamma in {0.5, 2.0, 5.0, 15.0}
    inv_test = []
    ys = np.linspace(1.01, 5.0, 120)
    for gamma in [0.5, 2.0, 5.0, 15.0]:
        for x_ray, label in [(0.0, "x=0"), (0.5, "x=1/2")]:
            vals = [float(f_1loop(x_ray, float(y)) + gamma / eisenstein_e2_cusp(x_ray, float(y))) for y in ys]
            idx = int(np.argmin(vals))
            y_st = float(ys[idx])
            def s_fn(xv, yv):
                return f_1loop(xv, yv) + gamma / eisenstein_e2_cusp(xv, yv)
            s0 = s_fn(x_ray, y_st)
            d2x = float((s_fn(x_ray + h, y_st) - 2 * s0 + s_fn(x_ray - h, y_st)) / (h ** 2))
            d2y = float((s_fn(x_ray, y_st + float(h)) - 2 * s0 + s_fn(x_ray, y_st - float(h))) / (h ** 2))
            inv_test.append({
                "gamma": gamma,
                "ray": label,
                "y_min": round(y_st, 4),
                "S_min": round(vals[idx], 6),
                "d2S_dx2": round(d2x, 6),
                "d2S_dy2": round(d2y, 6),
                "2D_stable_minimum": bool(d2x > 0 and d2y > 0),
            })

    # 3. Across all 10 comparator manifolds: compare tau_cusp_im vs Volume-induced y* under alpha_M = Vol / (2 pi) and Vol / pi
    # Exact asymptotic root of (pi/6) - 1/(2y) - alpha/y^2 = 0 -> y* = (3 + sqrt(9 + 24*pi*alpha)) / (2*pi)
    manifold_stab = []
    for r4, r1 in zip(s4_data["manifolds"], d1_data["manifolds"]):
        nm = r4["name"]
        vol = r4["geometry"]["volume"]
        tau_x = r1["D2_cusp_action"]["tau_fd_re"]
        tau_y = r1["D2_cusp_action"]["tau_fd_im"]
        ystar_v2pi = (3.0 + math.sqrt(9.0 + 24.0 * math.pi * (vol / (2.0 * math.pi)))) / (2.0 * math.pi)
        ystar_vpi = (3.0 + math.sqrt(9.0 + 24.0 * math.pi * (vol / math.pi))) / (2.0 * math.pi)
        # Check horizontal curvature at (tau_x, ystar_vpi):
        f_cx = f_1loop(tau_x, ystar_vpi)
        d2x_at_tau = float((f_1loop(tau_x + h, ystar_vpi) - 2 * f_cx + f_1loop(tau_x - h, ystar_vpi)) / (h ** 2))
        # Exact d^2/dx^2 at (x=1/2, ystar_vpi)
        f_h = f_1loop(0.5, ystar_vpi)
        d2x_at_half = float((f_1loop(0.5 + h, ystar_vpi) - 2 * f_h + f_1loop(0.5 - h, ystar_vpi)) / (h ** 2))
        manifold_stab.append({
            "name": nm,
            "Vol": round(vol, 6),
            "tau_cusp_re": round(tau_x, 6),
            "tau_cusp_im": round(tau_y, 6),
            "ystar_Vol_over_2pi": round(ystar_v2pi, 6),
            "ystar_Vol_over_pi": round(ystar_vpi, 6),
            "d2F_dx2_at_tau_x": round(d2x_at_tau, 8),
            "d2F_dx2_at_half": round(d2x_at_half, 8),
        })

    return {
        "horizontal_wall_scan": x_curv_scan,
        "sl2z_eisenstein_balance": inv_test,
        "manifold_volume_balance": manifold_stab,
    }


# =============================================================================
# MODULE S2-B: Y_e = Y_d^T OBSTRUCTION, SPLITTING, CHIRAL HOLONOMY & GUARDRAIL #3
# =============================================================================

def frame_c_yukawa_3x3(tau_c, a_fr, b_fr, L_val, charges_tuple, conj_read):
    from relays.a2_step5b_frame_c_joints_audit.a2_step5b_frame_c_joints_audit_decisive import (
        _setup_mats, _sections_mp, _build_B_blocks, _contract_Y, _thc_mp, _is_zero_char, _F_u, _eta_bf, _f2m, UNIT_KEYS, HALF
    )
    mp.mp.dps = 30
    ctx = _setup_mats()
    I, _, _, _, _, _, ED, _ = ctx
    _, DR, _, _ = _sections_mp(tau_c)
    t = mp.mpc(tau_c.real, tau_c.imag) if isinstance(tau_c, complex) else tau_c
    y = mp.im(t)
    t1p = 2 * mp.pi * (_eta_bf(t) ** 3)
    q_th = mp.exp(I * mp.pi * t)
    ql, qr = charges_tuple
    x = (ql * a_fr, 2 * ql * b_fr)
    yy = (qr * a_fr, 2 * qr * b_fr)
    ap, am = x[0] + yy[0], x[0] - yy[0]
    bp, bm = (x[1] + yy[1]) / 2, (x[1] - yy[1]) / 2
    e = mp.exp(-2 * I * mp.pi * _f2m(x[0]))
    kap = {"1": -I * e, "i": mp.mpf(-1), "j": -e, "k": I}
    cs = {"1": (ap + HALF, bp + HALF), "i": (ap + HALF, bp), "j": (ap, bp + HALF), "k": (ap, bp)}
    ds = {"1": (am + HALF, bm + HALF), "i": (am + HALF, bm), "j": (am, bm + HALF), "k": (am, bm)}
    Mw = mp.zeros(2, 2)
    for s in UNIT_KEYS:
        if _is_zero_char(cs[s]) or _is_zero_char(ds[s]):
            continue
        R = kap[s] * _thc_mp(_f2m(cs[s][0]), _f2m(cs[s][1]), t) * _thc_mp(_f2m(ds[s][0]), _f2m(ds[s][1]), t) / t1p
        al, be = cs[s][0] - HALF, cs[s][1] - HALF
        z = _f2m(al) * t + _f2m(be)
        xz = mp.pi * z
        tv = mp.jtheta(1, xz, q_th)
        tdv = mp.pi * mp.jtheta(1, xz, q_th, 1)
        a0 = 2 * I * mp.pi * _f2m(al) + tdv / tv
        c_val = _F_u(al, be, t, y) + mp.pi * mp.log(y) - 2 * mp.pi * (mp.euler + mp.log(mp.pi))
        c_val = c_val - mp.pi * (abs(a0) ** 2) * mp.exp(-2 * L_val)
        arg = 2 * mp.pi * L_val + c_val
        if arg > 0:
            Mw += (mp.sqrt(arg) * R) * ED[s]
    B_blocks = _build_B_blocks(DR, ctx, conj_read)
    Y_mp = _contract_Y(B_blocks, Mw)
    Y_np = np.array([[complex(Y_mp[i, j]) for j in range(3)] for i in range(3)], dtype=np.complex128)
    return Y_np


def physical_observables(Yu, Yd, Ye):
    # Gauge-invariant physical extraction: SVD of Y_f = U_f Sigma_f V_f^H
    # Only U_u^H U_d (V_CKM) and singular values sv_u, sv_d, sv_e + Jarlskog J are physical invariants!
    Uu, su, Vuh = np.linalg.svd(Yu)
    Ud, sd, Vdh = np.linalg.svd(Yd)
    Ue, se, Veh = np.linalg.svd(Ye)
    # svd returns descending; reverse to ascending [s1, s2, s3]
    su = su[::-1]; Uu = Uu[:, ::-1]
    sd = sd[::-1]; Ud = Ud[:, ::-1]
    se = se[::-1]; Ue = Ue[:, ::-1]
    V = Uu.conj().T @ Ud
    # Rephasing-invariant Jarlskog J from Hu = Yu Yu^H and Hd = Yd Yd^H OR V_{us} V_{cb} V_{ub}^* V_{cs}^*:
    J_ckm = float((V[0, 1] * V[1, 2] * np.conj(V[0, 2]) * np.conj(V[1, 1])).imag)
    return {
        "su_ratios": [float(su[1] / su[0]), float(su[2] / su[1]), float(su[2] / su[0])],
        "sd_ratios": [float(sd[1] / sd[0]), float(sd[2] / sd[1]), float(sd[2] / sd[0])],
        "se_ratios": [float(se[1] / se[0]), float(se[2] / se[1]), float(se[2] / se[0])],
        "V_abs": [[float(abs(V[i, j])) for j in range(3)] for i in range(3)],
        "J_ckm": J_ckm,
    }


def run_s2b_splitting_and_scrambling(d1_data):
    # 1. Exact SU(5) minimal relation on order-5 line (1/5, 2/5) at canonical test point tau_0 = 0.23 + 1.37i
    tau0 = mp.mpc("0.23", "1.37")
    Yu_5 = frame_c_yukawa_3x3(tau0, Fr(1, 5), Fr(2, 5), mp.mpf("2.0"), (1, -4), True)
    Yd_5 = frame_c_yukawa_3x3(tau0, Fr(1, 5), Fr(2, 5), mp.mpf("2.0"), (1, 2), False)
    # Exact SU(5) lepton hypercharges 6*(Y_L, Y_e^c) = (-3, 6): check mod 5 reduces to (2, 1) -> Y_e == Y_d^T!
    Ye_5_mod5 = frame_c_yukawa_3x3(tau0, Fr(1, 5), Fr(2, 5), mp.mpf("2.0"), (2, 1), False)
    Ye_5_raw = frame_c_yukawa_3x3(tau0, Fr(1, 5), Fr(2, 5), mp.mpf("2.0"), (-3, 6), False)

    obs_5 = physical_observables(Yu_5, Yd_5, Ye_5_mod5)
    # Guardrail #3: 4 deterministic independent U(3)_L x U(3)_R basis scrambles on Yu_5, Yd_5, Ye_5_mod5
    u_seeds = [
        (0.4, -0.7, 0.2, 0.9, -0.3, 0.5),
        (-0.8, 0.3, 1.1, -0.5, 0.6, -0.2),
        (1.2, 0.5, -0.9, 0.4, 0.8, -1.1),
        (-0.3, 1.4, 0.7, -0.8, -0.4, 0.9),
        (0.6, -0.9, -0.3, 1.1, 0.2, 0.7),
        (-1.1, -0.2, 0.8, 0.3, -0.9, 0.4),
    ]
    max_g3_err = 0.0
    for k in range(3):
        # Gauge-group allowed rotations: U_Q shared by left quark doublet (u_L, d_L),
        # independent right-handed URu, URd, and independent lepton doublet U_L_lep, URe!
        UQ = deterministic_u3(u_seeds[2 * k])
        URu = deterministic_u3(u_seeds[2 * k + 1])
        URd = deterministic_u3(u_seeds[(2 * k + 2) % 6])
        UL_lep = deterministic_u3(u_seeds[(2 * k + 3) % 6])
        URe = deterministic_u3(u_seeds[(2 * k + 4) % 6])
        Yu_s = UQ @ Yu_5 @ URu.conj().T
        Yd_s = UQ @ Yd_5 @ URd.conj().T
        Ye_s = UL_lep @ Ye_5_mod5 @ URe.conj().T
        o_s = physical_observables(Yu_s, Yd_s, Ye_s)
        for key in ("su_ratios", "sd_ratios", "se_ratios"):
            max_g3_err = max(max_g3_err, max(abs(a - b) for a, b in zip(obs_5[key], o_s[key])))
        max_g3_err = max(max_g3_err, abs(obs_5["J_ckm"] - o_s["J_ckm"]))
        for i in range(3):
            for j in range(3):
                max_g3_err = max(max_g3_err, abs(obs_5["V_abs"][i][j] - o_s["V_abs"][i][j]))
    assert max_g3_err < 1e-12, f"Guardrail #3 U(3) scrambling failed: {max_g3_err}"

    # Verify non-invariant V_u^T U_u fails Guardrail #3:
    Uu0, _, Vuh0 = np.linalg.svd(Yu_5)
    bad_base = abs((Vuh0.conj().T.T @ Uu0)[0, 1])  # V_u^T U_u
    ULu_x = deterministic_u3(u_seeds[0]); URu_x = deterministic_u3(u_seeds[1])
    Uux, _, Vuhx = np.linalg.svd(ULu_x @ Yu_5 @ URu_x.conj().T)
    bad_scram = abs((Vuhx.conj().T.T @ Uux)[0, 1])
    bad_vt_u_diff = abs(bad_scram - bad_base)

    # 2. Check N=10 line splitting (a, b) = (1/10, 3/10) with (-3, 6) vs (1, 2):
    Yd_10 = frame_c_yukawa_3x3(tau0, Fr(1, 10), Fr(3, 10), mp.mpf("2.0"), (1, 2), False)
    Ye_10 = frame_c_yukawa_3x3(tau0, Fr(1, 10), Fr(3, 10), mp.mpf("2.0"), (-3, 6), False)
    sv_d10 = np.linalg.svd(Yd_10, compute_uv=False)[::-1]
    sv_e10 = np.linalg.svd(Ye_10, compute_uv=False)[::-1]

    # 3. Intrinsic off-mirror CP & hierarchy comparison across all comparator manifolds at their OWN tau_cusp(M) (0 free params!)
    cusp_evals = []
    # Also store the 4 primary 2T-carrying H1=Z matrices for Stage 2 Module C RGE test:
    uv_textures = {}
    for r1 in d1_data["manifolds"]:
        nm = r1["name"]
        tx = r1["D2_cusp_action"]["tau_fd_re"]
        ty = r1["D2_cusp_action"]["tau_fd_im"]
        tc = mp.mpc(str(tx), str(ty))
        Yu_m = frame_c_yukawa_3x3(tc, Fr(1, 5), Fr(2, 5), mp.mpf("2.0"), (1, -4), True)
        Yd_m = frame_c_yukawa_3x3(tc, Fr(1, 5), Fr(2, 5), mp.mpf("2.0"), (1, 2), False)
        Ye_m = frame_c_yukawa_3x3(tc, Fr(1, 5), Fr(2, 5), mp.mpf("2.0"), (2, 1), False)
        ob = physical_observables(Yu_m, Yd_m, Ye_m)
        cusp_evals.append({
            "name": nm,
            "tau_fd": [round(tx, 6), round(ty, 6)],
            "wall_gap": round(r1["D2_cusp_action"]["mirror_wall_gap"], 6),
            "su_3_over_1": round(ob["su_ratios"][2], 6),
            "sd_3_over_1": round(ob["sd_ratios"][2], 6),
            "V_us": round(ob["V_abs"][0][1], 6),
            "V_cb": round(ob["V_abs"][1][2], 6),
            "V_ub": round(ob["V_abs"][0][2], 6),
            "J_ckm": float(f"{ob['J_ckm']:.6e}"),
        })
        if nm in ("m004", "s447", "s560", "s136"):
            uv_textures[nm] = (Yu_m, Yd_m, Ye_m)

    sv_d5 = np.linalg.svd(Yd_5, compute_uv=False)[::-1]
    sv_e5m = np.linalg.svd(Ye_5_mod5, compute_uv=False)[::-1]
    sv_e5r = np.linalg.svd(Ye_5_raw, compute_uv=False)[::-1]

    return {
        "N5_mod5_Ye_vs_Yd_sv_rel_diff": float(f"{np.max(np.abs(sv_e5m / sv_d5 - 1.0)):.2e}"),
        "N5_raw_neg3_6_vs_Yd_sv_rel_diff": float(f"{np.max(np.abs(sv_e5r / sv_d5 - 1.0)):.2e}"),
        "N5_Yd_ratios_12_23_13": [round(float(sv_d5[1] / sv_d5[0]), 6), round(float(sv_d5[2] / sv_d5[1]), 6), round(float(sv_d5[2] / sv_d5[0]), 6)],
        "N10_Yd_ratios_12_23_13": [round(float(sv_d10[1] / sv_d10[0]), 6), round(float(sv_d10[2] / sv_d10[1]), 6), round(float(sv_d10[2] / sv_d10[0]), 6)],
        "N10_Ye_ratios_12_23_13": [round(float(sv_e10[1] / sv_e10[0]), 6), round(float(sv_e10[2] / sv_e10[1]), 6), round(float(sv_e10[2] / sv_e10[0]), 6)],
        "N10_Ye_vs_Yd_sv_rel_diff": round(float(np.max(np.abs(sv_e10 / sv_d10 - 1.0))), 6),
        "guardrail3_max_u3_err": float(f"{max_g3_err:.2e}"),
        "guardrail3_bad_VtU_shift": round(float(bad_vt_u_diff), 6),
        "cusp_holonomy_evaluations": cusp_evals,
    }, uv_textures


# =============================================================================
# MODULE S2-C: BENCHMARK-GATED 2-LOOP MATRIX RGE AMPLIFICATION CEILING (0 OF 19)
# =============================================================================

def rge_pack(g, H, FD, FL, lam):
    return np.concatenate([
        np.asarray(g, np.float64),
        np.asarray(H, np.complex128).ravel().view(np.float64),
        np.asarray(FD, np.complex128).ravel().view(np.float64),
        np.asarray(FL, np.complex128).ravel().view(np.float64),
        [float(lam)],
    ])


def rge_unpack(v):
    g = v[:3]
    H = v[3:21].view(np.complex128).reshape(3, 3)
    FD = v[21:39].view(np.complex128).reshape(3, 3)
    FL = v[39:57].view(np.complex128).reshape(3, 3)
    return g, H, FD, FL, v[57]


def rge_rhs(t, v):
    # Luo & Xiao hep-ph/0207271 eqs. (3)-(10) + Buttazzo et al. arXiv:1307.3536 eqs. (96)-(98)
    # Convention: mu dX/dmu, (lambda/2) (phi^dagger phi)^2, -L = ebar FL phi^dagger l + dbar FD phi^dagger q + ubar H phi^{dagger c} q
    g, H, FD, FL, lam = rge_unpack(v)
    a, b, c = g * g
    g2 = g * g
    U = H.conj().T @ H
    Dn = FD.conj().T @ FD
    E = FL.conj().T @ FL
    I3 = np.eye(3, dtype=np.complex128)
    tr = lambda M: float(np.trace(M).real)

    Y2 = tr(3 * U + 3 * Dn + E)
    HS = tr(3 * (U @ U) + 3 * (Dn @ Dn) + (E @ E))
    Y4 = (17.0 / 20.0 * a + 9.0 / 4.0 * b + 8.0 * c) * tr(U) + (1.0 / 4.0 * a + 9.0 / 4.0 * b + 8.0 * c) * tr(Dn) + 3.0 / 4.0 * (a + b) * tr(E)
    chi4 = 9.0 / 4.0 * tr(3 * (U @ U) + 3 * (Dn @ Dn) + (E @ E) - (U @ Dn + Dn @ U) / 3.0)

    Ru1 = 1.5 * (U - Dn) + (Y2 - (17.0 / 20.0 * a + 9.0 / 4.0 * b + 8.0 * c)) * I3
    Rd1 = 1.5 * (Dn - U) + (Y2 - (1.0 / 4.0 * a + 9.0 / 4.0 * b + 8.0 * c)) * I3
    Rl1 = 1.5 * E + (Y2 - 9.0 / 4.0 * (a + b)) * I3

    dg1 = K_LOOP * B1_SM * (g ** 3)
    dl1 = K_LOOP * (12.0 * lam * lam - (1.8 * a + 9.0 * b) * lam + (0.27 * a * a + 0.9 * a * b + 2.25 * b * b) + 4.0 * Y2 * lam - 4.0 * HS)

    Ru2 = (
        1.5 * (U @ U) - (U @ Dn + 0.25 * (Dn @ U)) + 2.75 * (Dn @ Dn) + Y2 * (1.25 * Dn - 2.25 * U)
        + (-chi4 + 1.5 * lam * lam + 2.5 * Y4) * I3 - 6.0 * lam * U
        + (223.0 / 80.0 * a + 135.0 / 16.0 * b + 16.0 * c) * U - (43.0 / 80.0 * a - 9.0 / 16.0 * b + 16.0 * c) * Dn
        + ((9.0 / 200.0 + 29.0 / 45.0 * NG_GEN) * a * a - 9.0 / 20.0 * a * b + 19.0 / 15.0 * a * c
           - (35.0 / 4.0 - NG_GEN) * b * b + 9.0 * b * c - (404.0 / 3.0 - 80.0 / 9.0 * NG_GEN) * c * c) * I3
    )
    Rd2 = (
        1.5 * (Dn @ Dn) - (Dn @ U + 0.25 * (U @ Dn)) + 2.75 * (U @ U) + Y2 * (1.25 * U - 2.25 * Dn)
        + (-chi4 + 1.5 * lam * lam + 2.5 * Y4) * I3 - 6.0 * lam * Dn
        + (187.0 / 80.0 * a + 135.0 / 16.0 * b + 16.0 * c) * Dn - (79.0 / 80.0 * a - 9.0 / 16.0 * b + 16.0 * c) * U
        + (-(29.0 / 200.0 + 1.0 / 45.0 * NG_GEN) * a * a - 27.0 / 20.0 * a * b + 31.0 / 15.0 * a * c
           - (35.0 / 4.0 - NG_GEN) * b * b + 9.0 * b * c - (404.0 / 3.0 - 80.0 / 9.0 * NG_GEN) * c * c) * I3
    )
    Rl2 = (
        1.5 * (E @ E) - 2.25 * Y2 * E + (-chi4 + 1.5 * lam * lam + 2.5 * Y4) * I3 - 6.0 * lam * E
        + (387.0 / 80.0 * a + 135.0 / 16.0 * b) * E
        + ((51.0 / 200.0 + 11.0 / 5.0 * NG_GEN) * a * a + 27.0 / 20.0 * a * b - (35.0 / 4.0 - NG_GEN) * b * b) * I3
    )
    Ru = Ru1 + K_LOOP * Ru2
    Rd = Rd1 + K_LOOP * Rd2
    Rl = Rl1 + K_LOOP * Rl2
    dg2 = (K_LOOP ** 2) * (g ** 3) * (BIJ_SM @ g2 - CU_SM * tr(U) - CD_SM * tr(Dn) - CE_SM * tr(E))
    dl2 = (K_LOOP ** 2) * (
        -78.0 * (lam ** 3) + (54.0 * b + 10.8 * a) * (lam ** 2)
        - ((313.0 / 8.0 - 10.0 * NG_GEN) * b * b - 117.0 / 20.0 * a * b - (687.0 / 200.0 + 2.0 * NG_GEN) * a * a) * lam
        + (497.0 / 8.0 - 8.0 * NG_GEN) * (b ** 3) - (97.0 / 40.0 + 8.0 / 5.0 * NG_GEN) * b * b * a
        - (717.0 / 200.0 + 8.0 / 5.0 * NG_GEN) * b * a * a - (531.0 / 1000.0 + 24.0 / 25.0 * NG_GEN) * (a ** 3)
        - 64.0 * c * tr(U @ U + Dn @ Dn) - 1.6 * a * tr(2 * (U @ U) - (Dn @ Dn) + 3 * (E @ E)) - 1.5 * b * b * Y2
        + a * ((63.0 / 5.0 * b - 171.0 / 50.0 * a) * tr(U) + (27.0 / 5.0 * b + 9.0 / 10.0 * a) * tr(Dn) + (33.0 / 5.0 * b - 4.5 * a) * tr(E))
        + 10.0 * lam * Y4 - 24.0 * lam * lam * Y2 - lam * HS - 42.0 * lam * tr(U @ Dn)
        + 20.0 * tr(3 * (U @ U @ U) + 3 * (Dn @ Dn @ Dn) + (E @ E @ E)) - 12.0 * tr(U @ (U + Dn) @ Dn)
    )
    return rge_pack(dg1 + dg2, K_LOOP * (H @ Ru), K_LOOP * (FD @ Rd), K_LOOP * (FL @ Rl), dl1 + dl2)


def rge_run(v0, t1):
    sol = solve_ivp(rge_rhs, (0.0, float(t1)), v0, method="DOP853", rtol=1e-11, atol=1e-13)
    assert sol.success, f"RGE integration failed: {sol.message}"
    return sol.y[:, -1]


def buttazzo_beta3(g1, g2, g3, yt, yb, yl, lam):
    # Direct transcription of Buttazzo et al. arXiv:1307.3536 eqs. (96)-(103) (lambda |H|^4 convention)
    a, b, c, t, B, L = g1 * g1, g2 * g2, g3 * g3, yt * yt, yb * yb, yl * yl
    k = K_LOOP
    da = a * a * (k * 41 / 10 + k * k * (44 * c / 5 + 27 * b / 10 + 199 * a / 50 - 17 * t / 10 - B / 2 - 3 * L / 2))
    db = b * b * (k * -19 / 6 + k * k * (12 * c + 35 * b / 6 + 9 * a / 10 - 3 * t / 2 - 3 * B / 2 - L / 2))
    dc = c * c * (k * -7 + k * k * (-26 * c + 9 * b / 2 + 11 * a / 10 - 2 * t - 2 * B))
    dl = k * (lam * (12 * lam + 6 * t + 6 * B + 2 * L - 9 * b / 2 - 9 * a / 10) - 3 * t * t - 3 * B * B - L * L + 9 * b * b / 16 + 27 * a * a / 400 + 9 * b * a / 40)
    dl += k * k * (lam * lam * (-156 * lam - 72 * t - 72 * B - 24 * L + 54 * b + 54 * a / 5)
                   + lam * t * (-3 * t / 2 - 21 * B + 40 * c + 45 * b / 4 + 17 * a / 4) + lam * B * (-3 * B / 2 + 40 * c + 45 * b / 4 + 5 * a / 4) + lam * L * (-L / 2 + 15 * b / 4 + 15 * a / 4)
                   + lam * (-73 * b * b / 16 + 1887 * a * a / 400 + 117 * b * a / 40) + t * t * (15 * t - 3 * B - 16 * c - 4 * a / 5)
                   + t * (-9 * b * b / 8 - 171 * a * a / 200 + 63 * b * a / 20) + B * B * (-3 * t + 15 * B - 16 * c + 2 * a / 5)
                   + B * (-9 * b * b / 8 + 9 * a * a / 40 + 27 * b * a / 20) + L * L * (5 * L - 6 * a / 5) + L * (-3 * b * b / 8 - 9 * a * a / 8 + 33 * b * a / 20)
                   + 305 * b ** 3 / 32 - 3411 * a ** 3 / 4000 - 289 * b * b * a / 160 - 1677 * b * a * a / 800)
    dt = t * (k * (9 * t / 2 + 3 * B / 2 + L - 8 * c - 9 * b / 4 - 17 * a / 20)
              + k * k * (t * (-12 * t - 11 * B / 4 - 9 * L / 4 - 12 * lam + 36 * c + 225 * b / 16 + 393 * a / 80) + B * (-B / 4 + 5 * L / 4 + 4 * c + 99 * b / 16 + 7 * a / 80)
                         + L * (-9 * L / 4 + 15 * b / 8 + 15 * a / 8) + 6 * lam * lam - 108 * c * c - 23 * b * b / 4 + 1187 * a * a / 600 + 9 * c * b + 19 * c * a / 15 - 9 * b * a / 20))
    dB = B * (k * (3 * t / 2 + 9 * B / 2 + L - 8 * c - 9 * b / 4 - a / 4)
              + k * k * (t * (-t / 4 - 11 * B / 4 + 5 * L / 4 + 4 * c + 99 * b / 16 + 91 * a / 80) + B * (-12 * B - 9 * L / 4 - 12 * lam + 36 * c + 225 * b / 16 + 237 * a / 80)
                         + L * (-9 * L / 4 + 15 * b / 8 + 15 * a / 8) + 6 * lam * lam - 108 * c * c - 23 * b * b / 4 - 127 * a * a / 600 + 9 * c * b + 31 * c * a / 15 - 27 * b * a / 20))
    dL = L * (k * (3 * t + 3 * B + 5 * L / 2 - 9 * b / 4 - 9 * a / 4)
              + k * k * (6 * lam * lam - 23 * b * b / 4 + 1371 * a * a / 200 + 27 * b * a / 20 + t * (-27 * t / 4 + 3 * B / 2 - 27 * L / 4 + 20 * c + 45 * b / 8 + 17 * a / 8)
                         + B * (-27 * B / 4 - 27 * L / 4 + 20 * c + 45 * b / 8 + 5 * a / 8) + L * (-3 * L - 12 * lam + 165 * b / 16 + 537 * a / 80)))
    return np.array([da / g1, db / g2, dc / g3, dt / yt, dB / yb, dL / yl, 2 * dl], dtype=np.float64)


def run_s2c_rge_ceiling(uv_textures):
    # Gate V1: Buttazzo arXiv:1307.3536 quartic criticality trajectory
    H0 = np.diag([0.0, 0.0, 0.9]).astype(np.complex128)
    v0_b = rge_pack([0.5, 0.6, 1.0], H0, np.zeros((3, 3), dtype=np.complex128), np.zeros((3, 3), dtype=np.complex128), 0.2)
    tc = brentq(lambda t: rge_run(v0_b, t)[57], 1.0, 30.0, xtol=1e-13, rtol=1e-13)
    v1_err = abs(tc - 7.578626559316)
    assert v1_err < 1e-8, f"Gate V1 failed: tc={tc}"

    # Gate V2: 7 diagonal beta functions against Buttazzo eqs. (96)-(103)
    g = np.array([0.47, 0.63, 1.08])
    yt, yb, yl, lam = 0.91, 0.37, 0.23, 0.13
    v_test = rge_pack(g, np.diag([0, 0, yt]), np.diag([0, 0, yb]), np.diag([0, 0, yl]), 2.0 * lam)
    dg, dH, dD, dL, dl = rge_unpack(rge_rhs(0.0, v_test))
    mine = np.array([dg[0], dg[1], dg[2], dH[2, 2].real, dD[2, 2].real, dL[2, 2].real, dl / 2.0])
    ref = buttazzo_beta3(g[0], g[1], g[2], yt, yb, yl, lam)
    v2_rel_err = float(np.max(np.abs(mine / ref - 1.0)))
    assert v2_rel_err < 1e-13, f"Gate V2 failed: rel_err={v2_rel_err}"

    # Gate V3 (Guardrail #3): U_Q x URu x URd x UL_lep x URe basis-scrambling invariance through 2-loop RGE t = 0 -> -6.0
    # Note Luo-Xiao convention uses H = Y_u^\dagger (so row=u_R, col=Q_L, giving H^\dagger H = Y_u Y_u^\dagger in U_Q frame!).
    Yu0, Yd0, Ye0 = uv_textures["s447"]
    su_top = float(np.linalg.svd(Yu0, compute_uv=False)[0])
    sc_u = 0.7 / su_top
    sd_top = float(np.linalg.svd(Yd0, compute_uv=False)[0])
    sc_d = 0.35 / sd_top
    Yu_p, Yd_p, Ye_p = Yu0 * sc_u, Yd0 * sc_d, Ye0 * sc_d
    v_base = rge_pack([0.5, 0.6, 1.0], Yu_p.conj().T, Yd_p.conj().T, Ye_p.conj().T, 0.25)
    v_end_base = rge_run(v_base, -6.0)
    _, Hu_lx, Hd_lx, He_lx, _ = rge_unpack(v_end_base)
    obs_e = physical_observables(Hu_lx.conj().T, Hd_lx.conj().T, He_lx.conj().T)

    UQ = deterministic_u3((0.4, -0.7, 0.2, 0.9, -0.3, 0.5))
    URu = deterministic_u3((-0.8, 0.3, 1.1, -0.5, 0.6, -0.2))
    URd = deterministic_u3((-0.3, 1.4, 0.7, -0.8, -0.4, 0.9))
    UL_lep = deterministic_u3((0.6, -0.9, -0.3, 1.1, 0.2, 0.7))
    URe = deterministic_u3((-1.1, -0.2, 0.8, 0.3, -0.9, 0.4))
    Yu_sc = UQ @ Yu_p @ URu.conj().T
    Yd_sc = UQ @ Yd_p @ URd.conj().T
    Ye_sc = UL_lep @ Ye_p @ URe.conj().T
    v_sc = rge_pack([0.5, 0.6, 1.0], Yu_sc.conj().T, Yd_sc.conj().T, Ye_sc.conj().T, 0.25)
    v_end_sc = rge_run(v_sc, -6.0)
    _, Hu_s_lx, Hd_s_lx, He_s_lx, _ = rge_unpack(v_end_sc)
    obs_s = physical_observables(Hu_s_lx.conj().T, Hd_s_lx.conj().T, He_s_lx.conj().T)
    rge_g3_err = max(
        max(abs(a - b) for a, b in zip(obs_e["su_ratios"], obs_s["su_ratios"])),
        max(abs(a - b) for a, b in zip(obs_e["sd_ratios"], obs_s["sd_ratios"])),
        abs(obs_e["J_ckm"] - obs_s["J_ckm"]),
        max(abs(obs_e["V_abs"][i][j] - obs_s["V_abs"][i][j]) for i in range(3) for j in range(3)),
    )
    assert rge_g3_err < 1e-11, f"RGE Guardrail #3 failed: {rge_g3_err}"

    # 4. Measure true downward 2-loop RGE hierarchy amplification across {m004, s447, s560, s136} (t = -6, -12, -25 e-folds)
    amplification = []
    for nm, (Yu_r, Yd_r, Ye_r) in uv_textures.items():
        s_u0 = float(np.linalg.svd(Yu_r, compute_uv=False)[0])
        s_d0 = float(np.linalg.svd(Yd_r, compute_uv=False)[0])
        for yt_uv in (0.6, 0.95):
            Yu_uv = Yu_r * (yt_uv / s_u0)
            Yd_uv = Yd_r * (0.25 / s_d0)
            Ye_uv = Ye_r * (0.25 / s_d0)
            obs_uv = physical_observables(Yu_uv, Yd_uv, Ye_uv)
            for t_down in (-6.0, -12.0, -25.0):
                # Uniform GUT-scale gauge start (0.55, 0.55, 0.55), perturbative lam = 0.2
                v0 = rge_pack([0.55, 0.55, 0.55], Yu_uv.conj().T, Yd_uv.conj().T, Ye_uv.conj().T, 0.20)
                vf = rge_run(v0, t_down)
                gf, Huf_lx, Hdf_lx, Hef_lx, lamf = rge_unpack(vf)
                obs_ir = physical_observables(Huf_lx.conj().T, Hdf_lx.conj().T, Hef_lx.conj().T)
                amplification.append({
                    "name": nm,
                    "yt_uv": yt_uv,
                    "t_down": t_down,
                    "uv_su3_over_su1": round(obs_uv["su_ratios"][2], 4),
                    "ir_su3_over_su1": round(obs_ir["su_ratios"][2], 4),
                    "amp_su_31": round(obs_ir["su_ratios"][2] / obs_uv["su_ratios"][2], 4),
                    "amp_sd_31": round(obs_ir["sd_ratios"][2] / obs_uv["sd_ratios"][2], 4),
                    "uv_Vcb": round(obs_uv["V_abs"][1][2], 6),
                    "ir_Vcb": round(obs_ir["V_abs"][1][2], 6),
                    "amp_Vcb": round(obs_ir["V_abs"][1][2] / max(obs_uv["V_abs"][1][2], 1e-12), 4),
                })

    return {
        "gate_V1_buttazzo_tc": round(float(tc), 12),
        "gate_V1_abs_err": float(f"{v1_err:.2e}"),
        "gate_V2_7beta_max_rel_err": float(f"{v2_rel_err:.2e}"),
        "gate_V3_rge_u3_scram_err": float(f"{rge_g3_err:.2e}"),
        "rg_amplification_ceiling": amplification,
    }


def main():
    t0 = time.time()
    s4_data = json.loads((REPO / "relays/a2_step4_comparator/step4_comparator_out.json").read_text())
    d1_data = json.loads((REPO / "relays/a2_d1_quantum_action/d1_quantum_action_out.json").read_text())

    print("=== MODULE S2-A: STABILIZATION & MIRROR WALL CURVATURE ===", flush=True)
    s2a = run_s2a_stabilization(s4_data, d1_data)
    for row in s2a["horizontal_wall_scan"]:
        print(f"  y={row['y']:8.4f}  F(0)={row['F_at_0']:.5f} d2x(0)={row['d2F_dx2_at_0']:+.5f}  F(1/2)={row['F_at_half']:.5f} d2x(1/2)={row['d2F_dx2_at_half']:+.5f}")
    print("  Eisenstein E^*(tau,2) balance:", [r for r in s2a["sl2z_eisenstein_balance"] if r["gamma"] in (2.0, 15.0)])

    print("\n=== MODULE S2-B: Y_e = Y_d^T, SPLITTING, CHIRAL HOLONOMY & GUARDRAIL #3 ===", flush=True)
    s2b, uv_textures = run_s2b_splitting_and_scrambling(d1_data)
    print(f"  N=5 Ye vs Yd rel diff={s2b['N5_mod5_Ye_vs_Yd_sv_rel_diff']}  N=5 raw(-3,6)={s2b['N5_raw_neg3_6_vs_Yd_sv_rel_diff']}")
    print(f"  N=10 Yd={s2b['N10_Yd_ratios_12_23_13']}  N=10 Ye={s2b['N10_Ye_ratios_12_23_13']}  rel_diff={s2b['N10_Ye_vs_Yd_sv_rel_diff']}")
    print(f"  Guardrail #3 U(3) err={s2b['guardrail3_max_u3_err']}  bad V^T U shift={s2b['guardrail3_bad_VtU_shift']}")
    for row in s2b["cusp_holonomy_evaluations"]:
        print(f"  {row['name']:5s} tau={row['tau_fd']} wall_gap={row['wall_gap']:.6f} su3/1={row['su_3_over_1']:.4f} Vus={row['V_us']:.4f} Vcb={row['V_cb']:.4f} J={row['J_ckm']:.3e}")

    print("\n=== MODULE S2-C: GUARDRAIL #4 BENCHMARK-GATED 2-LOOP RGE AMPLIFICATION ===", flush=True)
    s2c = run_s2c_rge_ceiling(uv_textures)
    print(f"  Gate V1: tc={s2c['gate_V1_buttazzo_tc']} (err={s2c['gate_V1_abs_err']}) | Gate V2: {s2c['gate_V2_7beta_max_rel_err']} | Gate V3 U(3): {s2c['gate_V3_rge_u3_scram_err']}")
    for row in s2c["rg_amplification_ceiling"]:
        if row["t_down"] in (-6.0, -25.0) and row["yt_uv"] == 0.95:
            print(f"  {row['name']:5s} t={row['t_down']:5.1f} uv_31={row['uv_su3_over_su1']:6.3f} -> ir_31={row['ir_su3_over_su1']:6.3f} (x{row['amp_su_31']:.3f}) | sd x{row['amp_sd_31']:.3f} | Vcb x{row['amp_Vcb']:.3f}")

    out = {
        "pack": "A2-D2-BRIDGE-AUDIT",
        "firewall": "0 of 19",
        "S2A_stabilization": s2a,
        "S2B_splitting_and_scrambling": s2b,
        "S2C_rge_ceiling": s2c,
        "seconds": round(time.time() - t0, 2),
    }
    out_bytes = (json.dumps(out, indent=2, sort_keys=True) + "\n").encode("utf-8")
    (HERE / "d2_bridge_audit_out.json").write_bytes(out_bytes)
    sha = hashlib.sha256(out_bytes).hexdigest()
    (HERE / "OUTPUT_SHA256.txt").write_text(f"{sha}  d2_bridge_audit_out.json\n")

    src = {
        "seat": "agy-002",
        "script": "relays/a2_d2_bridge_audit/a2_d2_bridge_audit.py",
        "report": "relays/a2_d2_bridge_audit/REPORT_D2.md",
    }
    plate = {
        "format": "plate-data/1",
        "x": {"label": "cusp mirror-wall breaking gap d_wall(tau_cusp)"},
        "y": {"label": "magnitude of intrinsic geometric Jarlskog |J_ckm| (x 1e4)"},
        "series": [
            {
                "name": "order-5 geometric Yukawa Jarlskog at manifold cusp holonomy",
                "points": [[r["wall_gap"], round(abs(r["J_ckm"]) * 10000.0, 6)] for r in s2b["cusp_holonomy_evaluations"]],
            }
        ],
        "source": src,
        "note": "Intrinsic 3D mirror-wall gap vs induced CKM Jarlskog invariant across all 10 comparator manifolds (0 of 19).",
    }
    (HERE / "d2_wall_gap_vs_jarlskog_plate.json").write_text(json.dumps(plate, indent=2) + "\n")
    print(f"DONE A2-D2-BRIDGE-AUDIT in {time.time() - t0:.2f}s (sha={sha[:16]})")


if __name__ == "__main__":
    main()
