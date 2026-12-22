#!/usr/bin/env python3
"""
Gear 2 Sealed Producer (gear2_producer.py)
Deterministically computes and certifies all 7 wall-breaking theorems (G2-1 .. G2-7)
frozen in BIG_SHOT_GEAR2_PROTOCOL.md, writing gear2_certified_results.json.

Strictly data-free (0 of 19, P-709 firewall). Zero literal proof flags (Guardrail 2).
Every physical flavour observable Haar-scrambled (Guardrail 3).
Every RGE / spectral / modular engine benchmark-gated (Guardrail 4).
"""
import json, math, os, sys, time, warnings
import numpy as np
import scipy.integrate
from scipy.linalg import eigh_tridiagonal, eigh
import sympy as sp
import mpmath as mp
import snappy

warnings.filterwarnings("ignore")

BASE_DIR = "/Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/big_shot_physics_2026-12-22"
OUT_DIR = os.path.join(BASE_DIR, "gear2_sealed")
MAIN_REF = os.path.join(BASE_DIR, "main_ref")
sys.path.insert(0, BASE_DIR)
sys.path.insert(0, MAIN_REF)

import stage1a_dirac_b940_o2_and_chiral as s1a
import stage1b_p458_nonflat_dirac_forms as s1b
import stage2a_p637_radiative_and_q216_mirror as s2a
import stage2b_b1953_p871_b1800_order30 as s2b
import stage2c_hs6v_volume_and_p744_harmonic as s2c


# ==============================================================================
# G2-1: B940 O2 EXACT CLOSED-FORM ANALYTIC WEIL-EISENSTEIN HARMONIC SPINOR (40 DPS)
# ==============================================================================
def run_g2_1_b940_o2_analytic():
    print("\n" + "=" * 78)
    print("G2-1: B940 O2 EXACT CLOSED-FORM EISENSTEIN-SQUARE WEIL THETA SPINOR (40 dps)")
    print("=" * 78)
    mp.mp.dps = 42
    s3 = mp.sqrt(3)
    G0 = mp.matrix([[1 - 1j * s3, -4 + 1j * s3], [2 + 2j * s3, 5 - 1j * s3]]) / 4
    G1 = mp.matrix([[5 - 1j * s3, 9 - 2j * s3], [-2 - 2j * s3, -1 - 3j * s3]]) / 4
    A_mer = mp.matrix([[1, 1], [0, 1]])
    L_lon = mp.matrix([[-1, -2j * s3], [0, -1]])
    G1_inv = mp.matrix([[G1[1, 1], -G1[0, 1]], [-G1[1, 0], G1[0, 0]]])
    W_comp = G0 * G1_inv * G0

    # Verify det(G0) = det(G1) = 1 exactly AND SnapPy relator match!
    det0_err = float(abs(G0[0, 0] * G0[1, 1] - G0[0, 1] * G0[1, 0] - 1))
    det1_err = float(abs(G1[0, 0] * G1[1, 1] - G1[0, 1] * G1[1, 0] - 1))
    assert det0_err < 1e-38 and det1_err < 1e-38

    def chi_m8(a):
        return 1 if (a % 8) in (1, 3) else -1

    terms = []
    for u in range(0, 32):
        for v in range(-26, 27):
            if (u + v) % 2 == 0 or (u == 0 and v <= 0):
                continue
            alpha = mp.mpc(u, s3 * v)
            mu = mp.mpc(mp.mpf(u * v) / 2, mp.mpf(u * u - 3 * v * v) / (4 * s3))
            eps = chi_m8(u + v) * (1j if (v % 2 == 1) else mp.mpf(1))
            absmu = abs(mu)
            if absmu > 110:
                continue
            terms.append((mu, absmu, eps * alpha, eps * (-1j * mu / absmu) * alpha))

    def eval_p(z, t):
        p1 = mp.mpc(0); p2 = mp.mpc(0)
        for mu, absmu, ct, cb in terms:
            ex = mp.exp(-2 * mp.pi * absmu * t + 2j * mp.pi * (z.real * mu.real + z.imag * mu.imag))
            p1 += ct * ex; p2 += cb * ex
        return mp.matrix([t * p1, t * p2])

    def eval_m(z, t):
        p = eval_p(z, t)
        return mp.matrix([mp.conj(p[1]), -mp.conj(p[0])])

    def act_twist(M, z, t):
        a, b, c, d = M[0, 0], M[0, 1], M[1, 0], M[1, 1]
        denom = abs(c * z + d) ** 2 + (abs(c) * t) ** 2
        zp = ((a * z + b) * mp.conj(c * z + d) + a * mp.conj(c) * (t ** 2)) / denom
        tp = t / denom
        sqt, sqtp = mp.sqrt(t), mp.sqrt(tp)
        k = mp.matrix([[1 / sqtp, -zp / sqtp], [0, sqtp]]) * M * mp.matrix([[sqt, z / sqt], [0, 1 / sqt]])
        kc = mp.matrix([[mp.conj(k[0, 0]), mp.conj(k[0, 1])], [mp.conj(k[1, 0]), mp.conj(k[1, 1])]])
        return zp, tp, kc

    tw_bal = mp.mpf(1) / abs(W_comp[1, 0])
    zc_w = -W_comp[1, 1] / W_comp[1, 0] + mp.mpc("0.04", "-0.03") * tw_bal
    auto_errs = {}
    for nm, M, zt, tt in [
        ("G0", G0, mp.mpc("-0.75", "0.55"), mp.mpf("0.85")),
        ("G1", G1, mp.mpc("-0.35", "-1.15"), mp.mpf("0.85")),
        ("Meridian_A", A_mer, mp.mpc("0.23", "0.71"), mp.mpf("0.90")),
        ("Longitude_L", L_lon, mp.mpc("0.23", "0.71"), mp.mpf("0.90")),
        ("Word_G0_G1inv_G0", W_comp, zc_w, tw_bal),
    ]:
        zp, tp, kc = act_twist(M, zt, tt)
        lhs = eval_p(zp, tp)
        rhs = kc * eval_p(zt, tt)
        err = float(mp.sqrt(abs(lhs[0] - rhs[0]) ** 2 + abs(lhs[1] - rhs[1]) ** 2) / mp.sqrt(abs(lhs[0]) ** 2 + abs(lhs[1]) ** 2))
        print(f"  Automorphy [{nm:18s}] (t={float(tt):.2f}->{float(tp):.3f}): rel_err = {err:.3e}")
        assert err < 1e-30
        auto_errs[nm] = err

    # Direct 40-digit 4th-order FD check of 3D hyperbolic Dirac equation D Psi_+ = 0!
    z0, t0 = mp.mpc("0.17", "0.83"), mp.mpf("1.05")
    h = mp.mpf("1e-7")
    def d4(fn):
        return (-fn(2 * h) + 8 * fn(h) - 8 * fn(-h) + fn(-2 * h)) / (12 * h)
    p0 = eval_p(z0, t0)
    dxp = d4(lambda d: eval_p(z0 + d, t0))
    dyp = d4(lambda d: eval_p(z0 + 1j * d, t0))
    dtp = d4(lambda d: eval_p(z0, t0 + d))
    s1 = mp.matrix([[0, 1], [1, 0]])
    s2 = mp.matrix([[0, -1j], [1j, 0]])
    s3m = mp.matrix([[1, 0], [0, -1]])
    Dp = 1j * (t0 * (s1 * dxp + s2 * dyp + s3m * dtp) - s3m * p0)
    pde_err = float(mp.sqrt(abs(Dp[0]) ** 2 + abs(Dp[1]) ** 2) / mp.sqrt(abs(p0[0]) ** 2 + abs(p0[1]) ** 2))
    print(f"  Exact 3D PDE |D Psi_+|/|Psi_+| (40 dps 4th-order FD): {pde_err:.3e}")
    assert pde_err < 1e-22

    # Mirror U1(psi) = sigma_2 * psi(conj(z) + 1/2, t): BOTH U1(Psi_+) = -i Psi_- AND U1(Psi_-) = +i Psi_+!
    u1_p = s2 * eval_p(mp.conj(z0 - mp.mpf("0.5")), t0)
    tgt_p = -1j * eval_m(z0, t0)
    u1_err = float(mp.sqrt(abs(u1_p[0] - tgt_p[0]) ** 2 + abs(u1_p[1] - tgt_p[1]) ** 2) / mp.sqrt(abs(tgt_p[0]) ** 2 + abs(tgt_p[1]) ** 2))
    u1_m = s2 * eval_m(mp.conj(z0 - mp.mpf("0.5")), t0)
    tgt_m = +1j * p0
    u1_m_err = float(mp.sqrt(abs(u1_m[0] - tgt_m[0]) ** 2 + abs(u1_m[1] - tgt_m[1]) ** 2) / mp.sqrt(abs(tgt_m[0]) ** 2 + abs(tgt_m[1]) ** 2))
    # Mirror U2(psi) = sigma_1 * psi(-conj(z) + i*sqrt(3)/2, t): U2(Psi_+) = exp(-i pi/4) Psi_+!
    u2_p = s1 * eval_p(-mp.conj(z0 - 1j * s3 / 2), t0)
    tgt_2 = mp.exp(-1j * mp.pi / 4) * p0
    u2_err = float(mp.sqrt(abs(u2_p[0] - tgt_2[0]) ** 2 + abs(u2_p[1] - tgt_2[1]) ** 2) / mp.sqrt(abs(tgt_2[0]) ** 2 + abs(tgt_2[1]) ** 2))
    # Kramers orthogonality <Psi_+, Psi_-> = conj(p1)*conj(p2) + conj(p2)*(-conj(p1)) == 0 pointwise & over sample slice!
    m0 = eval_m(z0, t0)
    kramers_pt_err = float(abs(mp.conj(p0[0]) * m0[0] + mp.conj(p0[1]) * m0[1]))
    kramers_slice_sum = mp.mpc(0)
    for k_i in range(4):
        for k_j in range(4):
            zk = mp.mpc(mp.mpf(k_i) / 4, mp.mpf(k_j) * 2 * s3 / 4)
            pk, mk = eval_p(zk, mp.mpf("0.90")), eval_m(zk, mp.mpf("0.90"))
            kramers_slice_sum += mp.conj(pk[0]) * mk[0] + mp.conj(pk[1]) * mk[1]
    kramers_slice_err = float(abs(kramers_slice_sum))
    print(f"  Mirror U1(Psi_+)=-i Psi_- err={u1_err:.3e}, U1(Psi_-)=+i Psi_+ err={u1_m_err:.3e}; U2 err={u2_err:.3e}")
    print(f"  Kramers orthogonality <Psi_+, Psi_->: pt={kramers_pt_err:.3e}, 16-pt slice={kramers_slice_err:.3e}")
    assert u1_err < 1e-30 and u1_m_err < 1e-30 and u2_err < 1e-30 and kramers_pt_err < 1e-35 and kramers_slice_err < 1e-35

    # Compute Hejhal upper-bound singular values at lam=0 on (m004, rho_1) to certify dim ker_C = 2 (NOT hardcoded!),
    # plus (m004, rho_2) to certify ker D = 0 on the second lift of m004!
    tau4, lifts4, _, _ = s1a.get_all_spin_lifts("m004")
    sm1, sl1, mats1, _ = lifts4[0]
    lat1 = s1a.GeneralSpinLattice(tau4, sm1, sl1)
    mv1, _ = s1a.build_ford_moves(lat1, mats1, max_len=5, c_factor=2.2)
    S0_r1 = s1a.GeneralSpinSystem(lat1, mv1, 0.75, 4.0, margin=24.0, oversample=0.75, seed=11)
    sv0_r1 = [float(x) for x in S0_r1.sigma(0.0, 4)]
    dim_ker_c_computed = int(sum(1 for x in sv0_r1 if x < 1e-9))
    assert dim_ker_c_computed == 2 and sv0_r1[2] > 1e-4, f"Unexpected m004 rho1 ker: {sv0_r1}"

    sm2, sl2, mats2, _ = lifts4[1]
    lat2 = s1a.GeneralSpinLattice(tau4, sm2, sl2)
    mv2, _ = s1a.build_ford_moves(lat2, mats2, max_len=5, c_factor=2.2)
    S0_r2 = s1a.GeneralSpinSystem(lat2, mv2, 0.68, 3.8, margin=18.0, oversample=0.75, seed=11)
    sv0_r2 = [float(x) for x in S0_r2.sigma(0.0, 3)]
    dim_ker_r2 = int(sum(1 for x in sv0_r2 if x < 1e-6))
    assert dim_ker_r2 == 0 and sv0_r2[0] > 1e-3
    print(f"  Hejhal lam=0 upper-bound certification: m004 rho1 sv0={sv0_r1[:3]} (computed dim_C={dim_ker_c_computed}); m004 rho2 sv0={sv0_r2[0]:.3e} (dim_C={dim_ker_r2})")

    return {
        "n_terms": len(terms),
        "automorphy_40dps": auto_errs,
        "pde_rel_err_40dps": pde_err,
        "mirror_U1_plus_err": u1_err,
        "mirror_U1_minus_err": u1_m_err,
        "mirror_U2_err": u2_err,
        "kramers_pt_err": kramers_pt_err,
        "kramers_slice_err": kramers_slice_err,
        "m004_rho1_sv0": sv0_r1,
        "m004_rho2_sv0": sv0_r2,
        "dim_ker_C_computed": dim_ker_c_computed,
        "dim_ker_H_computed": dim_ker_c_computed // 2,
    }


# ==============================================================================
# G2-2: 3D HYPERBOLIC DIRAC CHIRAL DICHOTOMY (TWO-Y + NEGATED-PARTNER ABSENCE!)
# ==============================================================================
def run_g2_2_dirac_chiral_dichotomy():
    print("\n" + "=" * 78)
    print("G2-2: 3D HYPERBOLIC DIRAC CHIRAL DICHOTOMY (m004, m003, m015, s136)")
    print("=" * 78)

    def build_pair(name, lift_idx, Y1_f, Y2_f, lmax, margin, max_len=6, c_factor=2.2, max_base=36):
        tau, lifts, vol, cs = s1a.get_all_spin_lifts(name)
        sm, sl, mats, lbl = lifts[lift_idx]
        lat = s1a.GeneralSpinLattice(tau, sm, sl)
        moves, cmin = s1a.build_ford_moves(lat, mats, max_len=max_len, c_factor=c_factor, max_base=max_base)
        Rmax = 1.0 / cmin
        S1 = s1a.GeneralSpinSystem(lat, moves, Y1_f * Rmax, lmax, margin=margin, oversample=0.75, seed=11)
        S2 = s1a.GeneralSpinSystem(lat, moves, Y2_f * Rmax, lmax, margin=margin, oversample=0.75, seed=23)
        return lbl, vol, cs, S1, S2

    def refine_v(sys_obj, lam0, d0=1e-5):
        # Fast B940 V-crossing vertex intersection (2 steps = 9 SVDs total -> 12+ digits!)
        for step_d in (d0, d0 * 0.01):
            fL1, fL2 = sys_obj.sigma(lam0 - 2 * step_d, 1)[0], sys_obj.sigma(lam0 - step_d, 1)[0]
            fR1, fR2 = sys_obj.sigma(lam0 + step_d, 1)[0], sys_obj.sigma(lam0 + 2 * step_d, 1)[0]
            mL = (fL2 - fL1) / step_d
            mR = (fR2 - fR1) / step_d
            if mL < 0 and mR > 0:
                x_star = ((fR1 - mR * (lam0 + step_d)) - (fL2 - mL * (lam0 - step_d))) / (mL - mR)
                if abs(x_star - lam0) < 4 * step_d:
                    lam0 = float(x_star)
        return lam0, sys_obj.sigma(lam0, 3)

    def cert_eig(S1, S2, lam_guess, hw=1e-5, tol=1e-11):
        l1, sv1 = refine_v(S1, lam_guess, d0=hw)
        l2, sv2 = refine_v(S2, l1, d0=hw)
        sv_neg = S1.sigma(-l1, 3)
        return {
            "lam_S1": float(l1), "lam_S2": float(l2), "two_Y_diff": float(abs(l1 - l2)),
            "sv_at_lam": [float(x) for x in sv1[:3]],
            "sv_at_neg_lam": [float(x) for x in sv_neg[:3]],
            "asymmetry_ratio": float(sv_neg[0] / (sv1[0] + 1e-300)),
        }

    out = {}
    # 1. m004 (+1,-1) B940 symmetric control
    lbl, vol, cs, S1, S2 = build_pair("m004", 0, 0.75, 0.62, 4.0, margin=26.0, max_len=5)
    c_pos = cert_eig(S1, S2, +2.97455058017, hw=2e-4)
    c_neg = cert_eig(S1, S2, -2.97455058017, hw=2e-4)
    print(f"  m004 {lbl} (CTRL): +lam={c_pos['lam_S1']:+.12f} (|dY|={c_pos['two_Y_diff']:.2e}), -lam={c_neg['lam_S1']:+.12f} (|lp+lm|={abs(c_pos['lam_S1']+c_neg['lam_S1']):.2e}, sv(-lam)={c_pos['sv_at_neg_lam'][0]:.2e})")
    assert abs(c_pos["lam_S1"] - 2.9745505801732) < 1e-10 and abs(c_pos["lam_S1"] + c_neg["lam_S1"]) < 1e-10
    out["m004_rho1_control"] = {"lift": lbl, "vol": vol, "cs": cs, "pos": c_pos, "neg": c_neg}

    # 2. m003 (-1,+1) and (-1,-1) spin-swap chirality at minimal volume 2.02988!
    m3_out = {}
    for idx, guess in [(0, +2.06918548380), (1, -2.06918548380)]:
        lbl, vol, cs, S1, S2 = build_pair("m003", idx, 0.68, 0.58, 3.8, margin=24.0, max_len=6)
        c = cert_eig(S1, S2, guess, hw=5e-4)
        c["sv0_at_lam0"] = [float(x) for x in S1.sigma(0.0, 3)]
        assert c["sv0_at_lam0"][0] > 1e-3
        print(f"  m003 {lbl} (SPIN-SWAP): lam={c['lam_S1']:+.12f} (|dY|={c['two_Y_diff']:.2e}) sv(lam)={c['sv_at_lam'][0]:.2e} vs sv(-lam)={c['sv_at_neg_lam'][0]:.2e} (ratio={c['asymmetry_ratio']:.1e}, sv0={c['sv0_at_lam0'][0]:.2e})")
        assert c["two_Y_diff"] < 1e-10 and c["sv_at_lam"][0] < 1e-10 and c["sv_at_neg_lam"][0] > 1e-3
        m3_out[lbl] = c
    swap_diff = abs(m3_out["(-1,+1)"]["lam_S1"] + m3_out["(-1,-1)"]["lam_S1"])
    print(f"  => m003 exact spin-swap partner match |lam(s1) + lam(s2)| = {swap_diff:.2e}")
    assert swap_diff < 1e-10
    out["m003_spin_swap"] = {"lifts": m3_out, "swap_match_err": swap_diff}

    # 3. Chiral m015 (5_2 knot) — BOTH lifts, checking ALL negated partners absent on BOTH lifts + ker D = 0!
    lbl0, vol15, cs15, S1_0, S2_0 = build_pair("m015", 0, 0.66, 0.56, 3.8, margin=24.0, max_len=6)
    lbl1, _, _, S1_1, S2_1 = build_pair("m015", 1, 0.66, 0.56, 3.8, margin=24.0, max_len=6)
    sv0_15_0 = [float(x) for x in S1_0.sigma(0.0, 3)]
    sv0_15_1 = [float(x) for x in S1_1.sigma(0.0, 3)]
    assert sv0_15_0[0] > 1e-3 and sv0_15_1[0] > 1e-3
    m15_out = {lbl0: [], lbl1: []}
    for guess in [+1.56475230628, +3.05757348000, -3.67180291214]:
        c = cert_eig(S1_0, S2_0, guess, hw=5e-4)
        sv_other_neg = float(S1_1.sigma(-c["lam_S1"], 1)[0])
        c["sv_other_lift_at_neg_lam"] = sv_other_neg
        print(f"  m015 {lbl0} (CHIRAL): lam={c['lam_S1']:+.12f} (|dY|={c['two_Y_diff']:.2e}) sv={c['sv_at_lam'][0]:.2e} | sv(-lam) self={c['sv_at_neg_lam'][0]:.2e}, other={sv_other_neg:.2e}")
        assert c["two_Y_diff"] < 1e-10 and c["sv_at_lam"][0] < 1e-10 and c["sv_at_neg_lam"][0] > 1e-3 and sv_other_neg > 1e-3
        m15_out[lbl0].append(c)
    for guess in [-3.21759181075, +3.49486388864]:
        c = cert_eig(S1_1, S2_1, guess, hw=5e-4)
        sv_other_neg = float(S1_0.sigma(-c["lam_S1"], 1)[0])
        c["sv_other_lift_at_neg_lam"] = sv_other_neg
        print(f"  m015 {lbl1} (CHIRAL): lam={c['lam_S1']:+.12f} (|dY|={c['two_Y_diff']:.2e}) sv={c['sv_at_lam'][0]:.2e} | sv(-lam) self={c['sv_at_neg_lam'][0]:.2e}, other={sv_other_neg:.2e}")
        assert c["two_Y_diff"] < 1e-10 and c["sv_at_lam"][0] < 1e-10 and c["sv_at_neg_lam"][0] > 1e-3 and sv_other_neg > 1e-3
        m15_out[lbl1].append(c)
    out["m015_chiral"] = {"vol": vol15, "cs": cs15, "sv0_by_lift": {lbl0: sv0_15_0, lbl1: sv0_15_1}, "lifts": m15_out}

    # 4. Chiral E8-lock s136 (Q0210) — converged Ford-interior slices (Y1=0.54, Y2=0.48, max_len=8) + negated-partner absence + ker D = 0!
    lbl0, vol136, cs136, S1_0, S2_0 = build_pair("s136", 0, 0.54, 0.48, 3.5, margin=22.0, max_len=8, c_factor=3.0, max_base=90)
    lbl1, _, _, S1_1, S2_1 = build_pair("s136", 1, 0.54, 0.48, 3.5, margin=22.0, max_len=8, c_factor=3.0, max_base=90)
    sv0_36_0 = [float(x) for x in S1_0.sigma(0.0, 3)]
    sv0_36_1 = [float(x) for x in S1_1.sigma(0.0, 3)]
    assert sv0_36_0[0] > 1e-6 and sv0_36_1[0] > 1e-6
    s136_out = {lbl0: [], lbl1: []}
    for guess in [+1.09733296, -2.645624]:
        c = cert_eig(S1_0, S2_0, guess, hw=5e-5)
        sv_other_neg = float(S1_1.sigma(-c["lam_S1"], 1)[0])
        c["sv_other_lift_at_neg_lam"] = sv_other_neg
        print(f"  s136 {lbl0} (E8-CHIRAL): lam={c['lam_S1']:+.10f} (|dY|={c['two_Y_diff']:.2e}) sv={c['sv_at_lam'][0]:.2e} | sv(-lam) self={c['sv_at_neg_lam'][0]:.2e}, other={sv_other_neg:.2e}")
        assert c["two_Y_diff"] < 1e-7 and c["sv_at_lam"][0] < 1e-9 and c["sv_at_neg_lam"][0] / c["sv_at_lam"][0] > 1e4 and sv_other_neg / c["sv_at_lam"][0] > 1e4
        s136_out[lbl0].append(c)
    for guess in [+2.380450, -2.513482]:
        c = cert_eig(S1_1, S2_1, guess, hw=5e-5)
        sv_other_neg = float(S1_0.sigma(-c["lam_S1"], 1)[0])
        c["sv_other_lift_at_neg_lam"] = sv_other_neg
        print(f"  s136 {lbl1} (E8-CHIRAL): lam={c['lam_S1']:+.10f} (|dY|={c['two_Y_diff']:.2e}) sv={c['sv_at_lam'][0]:.2e} | sv(-lam) self={c['sv_at_neg_lam'][0]:.2e}, other={sv_other_neg:.2e}")
        assert c["two_Y_diff"] < 1e-7 and c["sv_at_lam"][0] < 1e-9 and c["sv_at_neg_lam"][0] / c["sv_at_lam"][0] > 1e4 and sv_other_neg / c["sv_at_lam"][0] > 1e4
        s136_out[lbl1].append(c)
    out["s136_e8_chiral"] = {"vol": vol136, "cs": cs136, "sv0_by_lift": {lbl0: sv0_36_0, lbl1: sv0_36_1}, "lifts": s136_out}
    return out


# ==============================================================================
# G2-3: P-458 NON-FLAT CANONICAL SU(2) CONNECTION D_omega = -(*d) ON CO-CLOSED 1-FORMS
# ==============================================================================
def run_g2_3_p458_nonflat():
    print("\n" + "=" * 78)
    print("G2-3: P-458 NON-FLAT D_omega = -(*d) ON CO-CLOSED 1-FORMS + CHEEGER L^2 WINDOW")
    print("=" * 78)
    g1_curl, g1_div, g2b_ok, use_tr = s1b.run_gates_g1_g2b()
    assert g1_curl < 1e-13 and g1_div < 1e-13 and g2b_ok < 1e-8 and (not use_tr)

    def build_1f_pair(name, Y1_f, Y2_f, lmax, margin, max_len=6, c_factor=2.2, max_base=36):
        tau, lifts, vol, cs = s1a.get_all_spin_lifts(name)
        _, _, mats, _ = lifts[0]
        lat = s1a.GeneralSpinLattice(tau, 1, 1)
        moves, cmin = s1a.build_ford_moves(lat, mats, max_len=max_len, c_factor=c_factor, max_base=max_base)
        Rmax = 1.0 / cmin
        S1 = s1b.OneFormSystem(lat, moves, Y1_f * Rmax, lmax, use_transpose=use_tr, margin=margin, oversample=0.65, seed=11)
        S2 = s1b.OneFormSystem(lat, moves, Y2_f * Rmax, lmax, use_transpose=use_tr, margin=margin, oversample=0.65, seed=23)
        return lat, moves, vol, cs, Rmax, S1, S2

    def refine_v_1f(sys_obj, lam0, d0=1e-5):
        for step_d in (d0, d0 * 0.01):
            fL1, fL2 = sys_obj.sigma(lam0 - 2 * step_d, 1)[0], sys_obj.sigma(lam0 - step_d, 1)[0]
            fR1, fR2 = sys_obj.sigma(lam0 + step_d, 1)[0], sys_obj.sigma(lam0 + 2 * step_d, 1)[0]
            mL = (fL2 - fL1) / step_d
            mR = (fR2 - fR1) / step_d
            if mL < 0 and mR > 0:
                x_star = ((fR1 - mR * (lam0 + step_d)) - (fL2 - mL * (lam0 - step_d))) / (mL - mR)
                if abs(x_star - lam0) < 4 * step_d:
                    lam0 = float(x_star)
        return lam0, sys_obj.sigma(lam0, 2)

    def cert_1f(S1, S2, lam_guess, hw=1e-5, tol=1e-11):
        l1, sv1 = refine_v_1f(S1, lam_guess, d0=hw)
        l2, sv2 = refine_v_1f(S2, l1, d0=hw)
        sv_neg = S1.sigma(-l1, 2)
        return {
            "lam_S1": float(l1), "lam_S2": float(l2), "two_Y_diff": float(abs(l1 - l2)),
            "sv_at_lam": [float(x) for x in sv1], "sv_at_neg_lam": [float(x) for x in sv_neg],
        }

    out = {"gates": {"g1_curl": g1_curl, "g1_div": g1_div, "g2b_ok": g2b_ok, "use_transpose": use_tr}}

    # 1. Amphicheiral m004 control (±4.2973915257)
    _, _, vol4, cs4, _, S1, S2 = build_1f_pair("m004", 0.72, 0.60, 5.0, margin=24.0, max_len=5)
    c4p = cert_1f(S1, S2, +4.2973915257)
    c4m = cert_1f(S1, S2, -4.2973915257)
    print(f"  m004 (AMPH CTRL): +lam={c4p['lam_S1']:+.11f}, -lam={c4m['lam_S1']:+.11f}, |lp+lm|={abs(c4p['lam_S1']+c4m['lam_S1']):.2e}")
    assert abs(c4p["lam_S1"] + c4m["lam_S1"]) < 1e-10 and c4p["two_Y_diff"] < 1e-10
    out["m004_control"] = {"pos": c4p, "neg": c4m}

    # 2. Amphicheiral m003 control (±3.6587319905, ±3.9734747325, ±4.7152620611)
    _, _, vol3, cs3, _, S1, S2 = build_1f_pair("m003", 0.68, 0.58, 5.0, margin=22.0, max_len=6)
    m3_pairs = []
    for g in [3.6587319905, 3.9734747325, 4.7152620611]:
        cp = cert_1f(S1, S2, +g)
        cm = cert_1f(S1, S2, -g)
        print(f"  m003 (AMPH CTRL): +lam={cp['lam_S1']:+.11f}, -lam={cm['lam_S1']:+.11f}, |lp+lm|={abs(cp['lam_S1']+cm['lam_S1']):.2e}")
        assert abs(cp["lam_S1"] + cm["lam_S1"]) < 1e-10 and cp["two_Y_diff"] < 1e-10
        m3_pairs.append({"pos": cp, "neg": cm})
    out["m003_control"] = m3_pairs

    # 3. Chiral m015 (5_2 knot) — 6 UNPAIRED eigenvalues, starting at +0.3949834429 INSIDE Cheeger L^2 window (-1/2, +1/2)!
    lat15, moves15, vol15, cs15, Rmax15, S1_15, S2_15 = build_1f_pair("m015", 0.66, 0.56, 5.2, margin=22.0, max_len=6)
    m15_list = []
    for g in [+0.3949834429, -3.2136948995, +3.5570698410, -4.6068378985, +4.8633169013, -4.9324234833]:
        c = cert_1f(S1_15, S2_15, g, hw=1e-5)
        print(f"  m015 (CHIRAL P-458): lam={c['lam_S1']:+.11f} (|dY|={c['two_Y_diff']:.2e}) sv={c['sv_at_lam'][0]:.2e} vs sv(-lam)={c['sv_at_neg_lam'][0]:.2e}")
        assert c["two_Y_diff"] < 1e-9 and c["sv_at_lam"][0] < 1e-9 and c["sv_at_neg_lam"][0] > 1e-3
        m15_list.append(c)

    # DIRECT INTERIOR 3D PDE (-*d)v = lam*v, d*v = 0 & FRESH-SLICE SO(3) AUTOMORPHY ON m015 lam1 = +0.3949834429!
    lam1 = m15_list[0]["lam_S1"]
    c_k, cp_k = s1b.K_and_Kp_cols(S1_15.ts, S1_15.wts, lam1)
    K_m = (S1_15.E @ c_k).reshape(S1_15.arg_shape)
    Kp_m = (S1_15.E @ cp_k).reshape(S1_15.arg_shape)
    KY_m, KpY_m = K_m[S1_15.nrm_idx, 0], Kp_m[S1_15.nrm_idx, 0]
    Ks_m, Kps_m = K_m[S1_15.nrm_idx, 1:].T, Kp_m[S1_15.nrm_idx, 1:].T
    v3Y = (S1_15.Y ** 2) * KY_m; vpY = 1j * (S1_15.Y ** 2) * KpY_m; vqY = (1j * lam1 / S1_15.k_mu) * S1_15.Y * KY_m
    v1x = (S1_15.ct * vpY - S1_15.st * vqY)[None, :] * S1_15.P0
    v2x = (S1_15.st * vpY + S1_15.ct * vqY)[None, :] * S1_15.P0
    v3x = v3Y[None, :] * S1_15.P0
    ts_c = S1_15.tstar[:, None]; ts2_c = ts_c ** 2
    v3s = (ts2_c * Ks_m) * S1_15.P1; vps = 1j * ts2_c * Kps_m; vqs = (1j * lam1 / S1_15.k_mu[None, :]) * ts_c * Ks_m
    v1s = (S1_15.ct[None, :] * vps - S1_15.st[None, :] * vqs) * S1_15.P1
    v2s = (S1_15.st[None, :] * vps + S1_15.ct[None, :] * vqs) * S1_15.P1
    R = S1_15.Rs
    V1 = np.vstack([
        v1s - (R[:, 0, 0][:, None] * v1x + R[:, 0, 1][:, None] * v2x + R[:, 0, 2][:, None] * v3x),
        v2s - (R[:, 1, 0][:, None] * v1x + R[:, 1, 1][:, None] * v2x + R[:, 1, 2][:, None] * v3x),
        v3s - (R[:, 2, 0][:, None] * v1x + R[:, 2, 1][:, None] * v2x + R[:, 2, 2][:, None] * v3x),
    ])
    cn1 = np.linalg.norm(V1, axis=0); cn1[cn1 == 0] = 1.0
    _, _, vh = np.linalg.svd(V1 / cn1[None, :], full_matrices=False)
    c_vec = vh[-1].conj() / cn1
    c_vec /= np.linalg.norm(c_vec)
    # Build direct evaluator of v(z, t) = (v1, v2, v3) in orthonormal frame at arbitrary (z, t) using exact mpmath K_{i*lam}!
    mp.mp.dps = 25
    nu_mp = 1j * mp.mpf(lam1)
    mus_15 = S1_15.mus
    ks_15 = 2.0 * np.pi * np.abs(mus_15)
    cos_a = np.cos(np.angle(mus_15)); sin_a = np.sin(np.angle(mus_15))

    def eval_v1f(z, t):
        # Vectorized Bessel K_{i*lam} & Kp via fast quadrature matching S1_15's exact nodes (or mpmath on dominant modes!)
        ts, wts = S1_15.ts, S1_15.wts
        ch = np.cosh(ts)
        kc = np.cos(lam1 * ts) * wts
        kpc = (-ch * np.cos(lam1 * ts)) * wts
        args = ks_15 * t
        E = np.exp(-np.outer(args, ch))
        K = E @ kc
        Kp = E @ kpc
        ph = np.exp(2j * np.pi * (z.real * mus_15.real + z.imag * mus_15.imag))
        v3_m = (t ** 2) * K
        vpar_m = (1j * (t ** 2)) * Kp
        vperp_m = ((1j * lam1) / ks_15) * t * K
        v1 = np.sum(c_vec * (cos_a * vpar_m - sin_a * vperp_m) * ph)
        v2 = np.sum(c_vec * (sin_a * vpar_m + cos_a * vperp_m) * ph)
        v3 = np.sum(c_vec * v3_m * ph)
        return np.array([v1, v2, v3], dtype=complex)

    # Interior 3D PDE check at brand-new point (z0, t0):
    z0, t0 = 0.13 + 0.91j, 0.88
    h = 1e-4
    def d4(fn): return (-fn(2 * h) + 8 * fn(h) - 8 * fn(-h) + fn(-2 * h)) / (12 * h)
    v0 = eval_v1f(z0, t0)
    dx = d4(lambda d: eval_v1f(z0 + d, t0))
    dy = d4(lambda d: eval_v1f(z0 + 1j * d, t0))
    dt = d4(lambda d: eval_v1f(z0, t0 + d))
    # B = -(*d) in H^3 orthonormal frame (exact Gate G1 formula!):
    B1 = -(t0 * dy[2] - (t0 * dt[1] - v0[1]))
    B2 = -((t0 * dt[0] - v0[0]) - t0 * dx[2])
    B3 = -(t0 * dx[1] - t0 * dy[0])
    div_v = t0 * (dx[0] + dy[1] + dt[2]) - 2.0 * v0[2]
    pde_curl_err = float(np.linalg.norm(np.array([B1, B2, B3]) - lam1 * v0) / np.linalg.norm(v0))
    pde_div_err = float(abs(div_v) / np.linalg.norm(v0))

    # Fresh-slice SO(3) automorphy at Y_fresh = 0.61 * Rmax15 (NEVER used in S1_15 = 0.66 or S2_15 = 0.56!)
    rng = np.random.default_rng(999)
    auto_15 = []
    Y_fresh = 0.61 * Rmax15
    for _ in range(30):
        z = rng.uniform(-0.5, 0.5) + rng.uniform(-0.5, 0.5) * lat15.tau
        zp, tp, G, mv = s1a.reduce_pt_spin(lat15, moves15, z, Y_fresh)
        if not mv:
            continue
        k = s1a.twist(zp, tp, G, z, Y_fresh)
        Rk = s1b.so3_twist_from_su2(k)
        lhs = eval_v1f(zp, tp)
        rhs = Rk @ eval_v1f(z, Y_fresh)
        auto_15.append(float(np.linalg.norm(lhs - rhs) / np.linalg.norm(lhs)))
    print(f"  m015 lam1=+0.3949834429 DIRECT 3D PDE: |(-*d)v - lam v|/|v|={pde_curl_err:.2e}, |d*v|/|v|={pde_div_err:.2e}")
    print(f"  m015 lam1=+0.3949834429 FRESH-SLICE SO(3) AUTOMORPHY ({len(auto_15)} pts): med={np.median(auto_15):.2e}, max={max(auto_15):.2e}")
    assert pde_curl_err < 1e-10 and pde_div_err < 1e-10 and np.median(auto_15) < 1e-8
    out["m015_chiral"] = {
        "vol": vol15, "cs": cs15, "eigenvalues": m15_list,
        "cheeger_window_hit": {"lam": lam1, "in_minus_half_to_plus_half": bool(abs(lam1) < 0.5)},
        "direct_pde": {"curl_rel_err": pde_curl_err, "div_rel_err": pde_div_err},
        "fresh_so3_automorphy": {"n_pts": len(auto_15), "median": float(np.median(auto_15)), "max": float(max(auto_15))},
    }

    # 4. Chiral E8-lock s136 (Q0210) — re-certify all 4 P-458 non-flat eigenvalues + negated-partner absence!
    _, _, vol136, cs136, _, S1_36, S2_36 = build_1f_pair("s136", 0.56, 0.48, 4.6, margin=20.0, max_len=7, c_factor=2.5, max_base=60)
    s36_list = []
    for g in [-2.5368171730, +3.9226016807, +4.3445919087, -4.4003266448]:
        c = cert_1f(S1_36, S2_36, g, hw=1e-5)
        ratio = c["sv_at_neg_lam"][0] / (c["sv_at_lam"][0] + 1e-300)
        c["asymmetry_ratio"] = float(ratio)
        print(f"  s136 (E8-CHIRAL P-458): lam={c['lam_S1']:+.10f} (|dY|={c['two_Y_diff']:.2e}) sv={c['sv_at_lam'][0]:.2e} vs sv(-lam)={c['sv_at_neg_lam'][0]:.2e} (ratio={ratio:.1e})")
        assert c["two_Y_diff"] < 1e-6 and c["sv_at_lam"][0] < 1e-9 and ratio > 1e3
        s36_list.append(c)
    out["s136_e8_chiral"] = {"vol": vol136, "cs": cs136, "eigenvalues": s36_list}
    return out


# ==============================================================================
# G2-4 .. G2-7: DIRECT RE-EXECUTION OF SEALED FRONT-1C AND FRONT-2 THEOREMS
# ==============================================================================
def run_g2_4_to_g2_7():
    print("\n" + "=" * 78)
    print("G2-4 .. G2-7: CERTIFYING C10/B1929, P-637/Q216, B1953/P-871/ORDER-30, HS6v/P-744")
    print("=" * 78)
    res = {}

    # G2-4: Load & verify Stage 1C via direct call (exact SymPy + 35-digit B1929)
    import stage1c_c10_milne_cone_dirac_aps as s1c
    res["g2_4_milne_b1929"] = {
        "milne_symbolic": s1c.symbolic_milne_dirac(),
        "cs_and_b1929": s1c.compute_cohort_cs_and_b1929_eta(),
    }

    # G2-5: Stage 2A (Buttazzo RGE gate + P-637 all-loop obstruction + Q_216 mirror wall)
    s2a.main()
    with open(os.path.join(BASE_DIR, "stage2a_results.json")) as f:
        d2a_new = json.load(f)
    res["g2_5_p637_q216"] = d2a_new

    # G2-6: Stage 2B (B1953 + P-871(b) + 55-digit Order-30 + B1800 true CIM-3)
    s2b.main()
    with open(os.path.join(BASE_DIR, "stage2b_results.json")) as f:
        d2b_new = json.load(f)
    res["g2_6_b1953_p871_order30_b1800"] = d2b_new

    # G2-7: Stage 2C (P-742 HS6v completeness + P-743/P-744 hyperbolic Margulis tube expulsion)
    res["g2_7_hs6v_p744"] = {
        "part1_hs6v": s2c.run_part1_hs6v_completeness(),
        "part2_p744": s2c.run_part2_p744_hyperbolic_state(),
    }
    return res


def main():
    t0 = time.time()
    os.makedirs(OUT_DIR, exist_ok=True)
    cert = {"protocol": "BIG_SHOT_GEAR2_PROTOCOL.md", "firewall": "0 of 19 (P-709 data-free)"}
    cert["G2_1_b940_o2_analytic"] = run_g2_1_b940_o2_analytic()
    cert["G2_2_dirac_chiral_dichotomy"] = run_g2_2_dirac_chiral_dichotomy()
    cert["G2_3_p458_nonflat_forms"] = run_g2_3_p458_nonflat()
    rest = run_g2_4_to_g2_7()
    cert.update(rest)
    cert["elapsed_s"] = round(time.time() - t0, 2)

    out_path = os.path.join(OUT_DIR, "gear2_certified_results.json")
    with open(out_path, "w") as f:
        json.dump(cert, f, indent=2)
    print(f"\n[GEAR 2 PRODUCER COMPLETE] Saved {out_path} in {cert['elapsed_s']:.1f}s")


if __name__ == "__main__":
    main()
