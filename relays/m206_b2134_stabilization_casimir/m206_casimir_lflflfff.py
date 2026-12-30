#!/usr/bin/env python3
"""
Card M206 — Step 1: Exact 7D 1-Loop Casimir Group Sums on LFLFLFFF (01) [all 3 cut-outs from m202_dirichlet_cache.json]
and Comparison Histories (LFFFFF, LFLFFFF, LLFLLFLF, LLFFLFFF)!

Tests BOTH Question (2) parts directly from the exact 3,148-3,319 group-element sums:
  1. Exact 7D massless 1-loop Casimir coefficients C_i (in V_Cas^{Jordan}(L) = C_i / L^4, V_Cas^{Einstein}(L) = C_i L_0^6 / L^{10}):
       - Scalar real boson (mu=1, exact H^3 curvature shift):
           v_s(d) = -(1 / (16 pi^3)) * ((15 + 15 d + 6 d^2 + d^3) / (d^6 sinh d)) * exp(-d)
       - Unshifted scalar / 3D vector component (mu=0):
           v_0(d) = -(15 / (16 pi^3)) / (d^6 sinh d)
       - Exact SO(3) parallel-transport holonomy trace tr(R_g(x)) = 1 + 2 cos(theta) for vector polarizations,
         and tr(R_g^2) = 1 + 2 cos(2 theta) for symmetric 2-tensor (graviton) polarizations!
       - 7D SU(5) gauge bosons (5 physical polarizations = 2 4D-transverse [mu=1] + 3 3D-vector [mu=0, tr(R)]):
           12 untwisted SM (+1) + 12 twisted heavy X, Y (chi(g))
       - 7D Graviton (14 physical polarizations = 2 4D-tensor [mu=1] + 6 4D-vec/3D-vec [2*tr(R)] + 6 3D-sym2 [(tr(R)^2+tr(R^2))/2])
       - 7D Matter fermions on S (x) S' (x) TM^3 (Camporesi 1992 exact H^3 spinor heat kernel cosh(d/2), mu=0, + overall Fermi sign!):
           Notice S (x) S' has canonical SO(3) trace (2 cos(theta/2))^2 = 1 + tr(R) (NO spin-structure sign ambiguity!!),
           times TM^3 trace tr(R) => (1 + tr(R)) * tr(R) [equals 12 at R=I] * 2 (4D Weyl) = 24 real d.o.f. per SU(5) component!
           In SU(5) with Z_2 Wilson line chi:
             * Untwisted components (+1): u^c(3) + d^c(3) + e^c(1) [+ nu^c(1)] = 7 (or 8) states
             * Twisted components (chi):  Q(6) + L(2) = 8 states
           (Also compute plain Dirac spin-1/2 without S' x TM^3 holonomy for comparison!)
       - 7D Higgs doublet 5_H (10 real d.o.f.: 4 doublet twisted [chi] + 6 triplet untwisted [+1], or 4 doublet only):
           ALSO evaluate with a bulk scalar mass m_H (exact massive heat-kernel Bessel integral K_{7/2}(sqrt(m_H^2 + mu^2) d))
           to test whether a massive Higgs breaks single-power scaling enough to create ANY Minkowski valley!
  2. Exact verification of the algebraic no-valley theorem for V(u) = a u^3 + b u^5 + c u^{10} (b > 0),
     AND exact check of the cheapest 1-line door: negative-tension O3-planes at x_1, x_2 (p_1 = 6, c_1 < 0)
     stabilized by EXISTING positive fermion-dominated Casimir energy (p_2 = 10, c_2 > 0)!

Strictly 0 of 19.
"""

import json
import math
import numpy as np
from relays.m199_m200_heavy_alone_waves.m199_solve_3d_waves_dirichlet import (
    sample_dirichlet_faces, ball_to_hyp,
)
from relays.m202_corner_and_table_audit.m202_converged_corner_and_tables import gen_group_ball_fast

np.set_printoptions(precision=5, suppress=True)


def compute_holonomy_trace_exact(X_sel, Y_sel, M_sel):
    """Exact trace tr_{T_x H^3}(R_g(x)) in [-1, 3] of SO(3) parallel transport along the geodesic [x, g x]
    composed with g^{-1} back to T_x H^3.
    Pure boost B_{x->y}(u) = u - (<u, x+y>/(1+c))(x+y) + 2 <u,x> y satisfies B(x)=y and B|_{T_x} = P_{x->y}.
    Hence tr_{R^4}(M^{-1} B) = tr(M) + 1 - (<M^{-1}x, Mx> + c)/(1+c), so
      tr_{T_x H^3}(R_g(x)) = tr_{R^4}(M^{-1} B) - 1 = tr(M) - (<M^{-1}x, Mx> + c)/(1+c).
    Verified by unit test on pure boost (tr = +3) and loxodromic (tr = 1 + 2 cos theta)!
    """
    eta_v = np.array([1.0, -1.0, -1.0, -1.0])
    Z_sel = np.einsum("pji,pj->pi", M_sel, X_sel * eta_v[None, :]) * eta_v[None, :]
    c = np.maximum(X_sel[:, 0] * Y_sel[:, 0] - np.sum(X_sel[:, 1:] * Y_sel[:, 1:], axis=1), 1.0 + 1e-10)
    y_dot_z = Y_sel[:, 0] * Z_sel[:, 0] - np.sum(Y_sel[:, 1:] * Z_sel[:, 1:], axis=1)
    trM = M_sel[:, 0, 0] + M_sel[:, 1, 1] + M_sel[:, 2, 2] + M_sel[:, 3, 3]
    tr3 = trM - (y_dot_z + c) / (1.0 + c)
    return np.clip(tr3, -1.0, 3.0)


# Unit test on exact loxodromic element (ell=0.705, theta=105.8 deg) on-axis:
def _unit_test_holonomy():
    for ell, th in [(0.705, 0.0), (0.705, math.radians(105.8)), (1.2, math.radians(140.0))]:
        ch, sh, ct, st = math.cosh(ell), math.sinh(ell), math.cos(th), math.sin(th)
        M = np.array([[ch, sh, 0, 0], [sh, ch, 0, 0], [0, 0, ct, -st], [0, 0, st, ct]], dtype=float)
        x = np.array([[1.0, 0.0, 0.0, 0.0]])
        y = (M @ x.T).T
        tr3 = compute_holonomy_trace_exact(x, y, M[None, :, :])[0]
        assert abs(tr3 - (1.0 + 2.0 * ct)) < 1e-12, f"Holonomy test failed: {tr3} vs {1+2*ct}"
_unit_test_holonomy()


def casimir_massive_scalar(d, m_eff):
    """Exact 7D 1-loop Casimir density per real bosonic d.o.f. for effective mass m_eff = sqrt(m^2 + mu^2):
      v(d; m_eff) = -(1 / (16 pi^3)) * ((15 + 15 x + 6 x^2 + x^3) / (d^6 sinh d)) * exp(-x),  x = m_eff * d!
    Check: as m_eff -> 0, x -> 0 => -15 / (16 pi^3 d^6 sinh d). Exact!
    """
    x = m_eff * d
    sh = np.maximum(np.sinh(d), 1e-8)
    return -(1.0 / (16.0 * math.pi ** 3)) * ((15.0 + 15.0 * x + 6.0 * x * x + x ** 3) / (d ** 6 * sh)) * np.exp(-x)


def compute_casimir_for_cutout(rec, z_idx=0, n_dirs=320, n_rad=4, r_ball=5.0, d_cuts=(1.5, 2.0, 2.5, 3.0, 3.5)):
    pms = [np.array(m, dtype=float) for m in rec["pms"]]
    chi_f = rec["z_records"][z_idx]["chi_faces"]
    _, _, _, pts_u, wt, vol_est = sample_dirichlet_faces(pms, n_dirs=n_dirs, n_rad=n_rad)
    X_int = ball_to_hyp(pts_u)
    M_arr, C_arr = gen_group_ball_fast(pms, chi_f, r_max=r_ball)

    n_d = len(d_cuts)
    d_max = max(d_cuts)
    # Accumulate volume-integrated Casimir coefficients C_k = int_{M_w} rho_k(x) dvol(x) in disjoint shells
    # Keys:
    #   s1_un, s1_tw : 1 real scalar d.o.f., mu=1 (untwisted +1, twisted chi)
    #   s0_un, s0_tw : 1 real scalar d.o.f., mu=0 (untwisted +1, twisted chi)
    #   v0_un, v0_tw : 3D vector holonomy tr(R) * v_0 (3 d.o.f. at R=I)
    #   g_un         : 7D graviton (14 d.o.f. at R=I: 2*v_1 + 2*tr(R)*v_0 + sym2(R)*v_0)
    #   f_un, f_tw   : 1 SU(5) fermion multiplet component on S (x) S' (x) TM^3 (24 real d.o.f. at R=I; + Fermi sign!)
    #   f_plain_un, f_plain_tw : plain 24 d.o.f. without holonomy (upper-bound check!)
    keys = ["s1_un", "s1_tw", "s0_un", "s0_tw", "v0_un", "v0_tw", "g_un",
            "f_un", "f_tw", "f_plain_un", "f_plain_tw"]
    acc = {k: np.zeros(n_d) for k in keys}
    # Also scan massive Higgs scalar m_H L in [0, 0.5, 1, 2, 3, 5, 10]
    mH_grid = [0.0, 0.5, 1.0, 2.0, 3.0, 5.0, 10.0]
    acc_h_un = np.zeros((len(mH_grid), n_d))
    acc_h_tw = np.zeros((len(mH_grid), n_d))

    for s in range(0, len(M_arr), 128):
        Mb = M_arr[s:s+128]; Cb = C_arr[s:s+128]
        Xg = np.einsum("nv,guv->gnu", X_int, Mb)
        ch_d = np.maximum(X_int[None, :, 0] * Xg[:, :, 0] - np.sum(X_int[None, :, 1:] * Xg[:, :, 1:], axis=2), 1.0 + 1e-10)
        dg = np.arccosh(ch_d)
        g_idx, n_idx = np.where(dg < d_max)
        if len(g_idx) == 0:
            continue
        d_sel = dg[g_idx, n_idx]; c_sel = Cb[g_idx]; w_sel = wt[n_idx]
        trR = compute_holonomy_trace_exact(X_int[n_idx], Xg[g_idx, n_idx], Mb[g_idx])  # exact in [-1, 3]
        # cos(theta) = (trR - 1)/2, cos(2 theta) = 2 cos^2 - 1, tr(R^2) = 1 + 2 cos(2 theta)
        cos_t = np.clip(0.5 * (trR - 1.0), -1.0, 1.0)
        trR2 = 1.0 + 2.0 * (2.0 * cos_t * cos_t - 1.0)
        tr_sym2 = 0.5 * (trR * trR + trR2)   # = 6 at R=I
        tr_SSp_TM = (1.0 + trR) * trR        # = 12 at R=I (canonical SO(3) trace on S x S' x TM^3!)

        v1 = casimir_massive_scalar(d_sel, 1.0)
        v0 = casimir_massive_scalar(d_sel, 0.0)
        ch_half = np.cosh(0.5 * d_sel)       # Camporesi H^3 spinor heat kernel factor!
        # Fermion carries opposite (-) sign to boson! (-v0 > 0)
        vf_hol = (-v0) * ch_half * (2.0 * tr_SSp_TM)       # 24 d.o.f. at R=I
        vf_pln = (-v0) * ch_half * 24.0                    # 24 d.o.f. without holonomy cancellation

        shell_idx = np.minimum(np.searchsorted(d_cuts, d_sel, side="right"), n_d - 1)
        for di in range(n_d):
            sm = shell_idx == di
            if not np.any(sm):
                continue
            ws = w_sel[sm]; cs = c_sel[sm]
            acc["s1_un"][di] += float(np.sum(ws * v1[sm]))
            acc["s1_tw"][di] += float(np.sum(ws * cs * v1[sm]))
            acc["s0_un"][di] += float(np.sum(ws * v0[sm]))
            acc["s0_tw"][di] += float(np.sum(ws * cs * v0[sm]))
            acc["v0_un"][di] += float(np.sum(ws * v0[sm] * trR[sm]))
            acc["v0_tw"][di] += float(np.sum(ws * cs * v0[sm] * trR[sm]))
            acc["g_un"][di]  += float(np.sum(ws * (2.0 * v1[sm] + (2.0 * trR[sm] + tr_sym2[sm]) * v0[sm])))
            acc["f_un"][di]  += float(np.sum(ws * vf_hol[sm]))
            acc["f_tw"][di]  += float(np.sum(ws * cs * vf_hol[sm]))
            acc["f_plain_un"][di] += float(np.sum(ws * vf_pln[sm]))
            acc["f_plain_tw"][di] += float(np.sum(ws * cs * vf_pln[sm]))
            for mi, mH in enumerate(mH_grid):
                vm = casimir_massive_scalar(d_sel[sm], math.sqrt(mH * mH + 1.0))
                acc_h_un[mi, di] += float(np.sum(ws * vm))
                acc_h_tw[mi, di] += float(np.sum(ws * cs * vm))

    for k in keys:
        acc[k] = np.cumsum(acc[k])
    acc_h_un = np.cumsum(acc_h_un, axis=1)
    acc_h_tw = np.cumsum(acc_h_tw, axis=1)
    return acc, acc_h_un, acc_h_tw, mH_grid, len(M_arr), vol_est


def summarize_species(acc, di):
    # 12 SM gauge bosons (untwisted: 2*s1_un + v0_un each) + 12 heavy XY gauge bosons (twisted: 2*s1_tw + v0_tw each)
    C_SM = 12.0 * (2.0 * acc["s1_un"][di] + acc["v0_un"][di])
    C_XY = 12.0 * (2.0 * acc["s1_tw"][di] + acc["v0_tw"][di])
    C_grav = acc["g_un"][di]
    # Higgs 5_H: 4 twisted doublet + 6 untwisted triplet (and doublet-only = 4 twisted)
    C_H5 = 4.0 * acc["s1_tw"][di] + 6.0 * acc["s1_un"][di]
    # Matter fermions: 15 (7 untwisted + 8 twisted) or 16 (8 untwisted + 8 twisted) states in 10 + 5bar (+ 1)
    C_F15_hol = 7.0 * acc["f_un"][di] + 8.0 * acc["f_tw"][di]
    C_F16_hol = 8.0 * acc["f_un"][di] + 8.0 * acc["f_tw"][di]
    C_F15_pln = 7.0 * acc["f_plain_un"][di] + 8.0 * acc["f_plain_tw"][di]
    C_bos = C_SM + C_XY + C_grav + C_H5
    return {
        "C_SM": C_SM, "C_XY": C_XY, "C_grav": C_grav, "C_H5": C_H5, "C_bos": C_bos,
        "C_F15_hol": C_F15_hol, "C_F16_hol": C_F16_hol, "C_F15_pln": C_F15_pln,
        "C_tot_15_hol": C_bos + C_F15_hol,
        "C_tot_16_hol": C_bos + C_F16_hol,
        "C_tot_15_pln": C_bos + C_F15_pln,
        "C_force_only": C_SM + C_XY,
    }


def main():
    print("=" * 126)
    print("CARD M206 STEP 1: EXACT 7D 1-LOOP CASIMIR COEFFICIENTS ON LFLFLFFF (01) [3 CUT-OUTS] + COMPARISON HISTORIES")
    print("  Convention: V_Cas^{Jordan}(L) = C / L^4,  V_Cas^{Einstein}(L) = C L_0^6 / L^{10}  (C < 0 pulls, C > 0 pushes!)")
    print("=" * 126)

    with open("relays/m202_corner_and_table_audit/m202_dirichlet_cache.json") as f:
        cache = json.load(f)

    d_cuts = (1.5, 2.0, 2.5, 3.0, 3.5)

    # 1. LFLFLFFF (01) across ALL 3 cut-outs!
    print("\n1. LFLFLFFF (01) CONVERGENCE ACROSS 3 DISTINCT DIRICHLET CUT-OUTS (faces = 66, 68, 82):")
    for key in ["LFLFLFFF_cut0", "LFLFLFFF_cut1", "LFLFLFFF_cut2"]:
        rec = cache[key]
        acc, ah_un, ah_tw, mH_grid, ng, vest = compute_casimir_for_cutout(rec, 0, n_dirs=320, n_rad=4, r_ball=5.0, d_cuts=d_cuts)
        print(f"\n  >>> {key} (faces={rec['n_faces']}, Vol={rec['vol']:.4f}, est={vest:.4f}, #g={ng}):")
        print(f"      {'d_cut':<6} | {'C_SM(12)':>9} | {'C_XY(12)':>9} | {'C_grav':>8} | {'C_H5':>8} | {'C_F15(hol)':>10} | {'C_F16(hol)':>10} | {'C_tot(15)':>10} | {'C_tot(16)':>10} | {'C_tot(pln)':>10}")
        print("      " + "-" * 114)
        for di, dc in enumerate(d_cuts):
            s = summarize_species(acc, di)
            print(f"      d<={dc:3.1f} | {s['C_SM']:+9.4f} | {s['C_XY']:+9.4f} | {s['C_grav']:+8.4f} | {s['C_H5']:+8.4f} | "
                  f"{s['C_F15_hol']:+10.4f} | {s['C_F16_hol']:+10.4f} | {s['C_tot_15_hol']:+10.4f} | {s['C_tot_16_hol']:+10.4f} | {s['C_tot_15_pln']:+10.4f}")
        if key == "LFLFLFFF_cut0":
            print("      [Massive Higgs 5_H scan C_H5(m_H L) at d<=3.5]: " +
                  " | ".join(f"mL={mH:g}:{(4*ah_tw[mi,-1]+6*ah_un[mi,-1]):+.5f}" for mi, mH in enumerate(mH_grid)))

    # 2. Comparison histories!
    print("\n2. COMPARISON HISTORIES (at d <= 3.5, r_ball = 4.8):")
    print(f"  {'History':<14} | {'Vol':>6} | {'C_SM(12)':>9} | {'C_XY(12)':>9} | {'C_grav':>8} | {'C_F15(hol)':>10} | {'C_tot(15)':>10} | {'C_tot(16)':>10} | {'Sign of C_tot'}")
    print("  " + "-" * 106)
    for key, zi in [("LFFFFF", 0), ("LFLFFFF", 0), ("LFLFFFF", 2), ("LLFLLFLF_cut0", 0), ("LLFFLFFF_cut0", 0)]:
        rec = cache[key]
        acc, _, _, _, ng, _ = compute_casimir_for_cutout(rec, zi, n_dirs=280, n_rad=4, r_ball=4.8, d_cuts=d_cuts)
        s = summarize_species(acc, -1)
        lbl = f"{key}:z{zi}"
        sgn = "POSITIVE (PUSHES!)" if s["C_tot_15_hol"] > 0 else "NEGATIVE (PULLS!)"
        print(f"  {lbl:<14} | {rec['vol']:>6.2f} | {s['C_SM']:+9.4f} | {s['C_XY']:+9.4f} | {s['C_grav']:+8.4f} | "
              f"{s['C_F15_hol']:+10.4f} | {s['C_tot_15_hol']:+10.4f} | {s['C_tot_16_hol']:+10.4f} | {sgn}")

    # 3. Exact algebraic check: V(u) = a u^3 + b u^5 + c_1 u^6 + c_2 u^{10} (negative tension at x1,x2 + POSITIVE Casimir!)
    print("\n3. EXACT CHEAPEST-DOOR CHECK (Negative tension c_1 < 0 at x_1, x_2 [p_1=6] + EXISTING Positive Casimir c_2 > 0 [p_2=10]):")
    # Set u_* = 1, b = 1 (curvature). At V(1) = V'(1) = 0:
    #   2*b + 3*c_1 + 7*c_2 = 0  =>  c_1 = -(2 + 7 c_2)/3 < 0
    #   a = -b - c_1 - c_2 = (-1 + 4 c_2)/3
    #   V''(1) = (6-3)(6-5) c_1 + (10-3)(10-5) c_2 = 3 c_1 + 35 c_2 = -2 + 28 c_2!
    #   => MINKOWSKI VALLEY (V=0, V'=0, V''>0) EXISTS FOR EVERY c_2 > 1/14 (with c_1 < -5/6)!!
    for c2 in [0.1, 0.5, 2.0]:
        c1 = -(2.0 + 7.0 * c2) / 3.0
        a  = -(1.0 + c1 + c2)
        V0 = a + 1.0 + c1 + c2
        V1 = 3*a + 5.0 + 6*c1 + 10*c2
        V2 = 6*a + 20.0 + 30*c1 + 90*c2
        assert abs(V0) < 1e-13 and abs(V1) < 1e-13 and abs(V2 - (-2.0 + 28.0 * c2)) < 1e-12 and V2 > 0
        print(f"   c_2={c2:4.1f} (Casimir > 0) => c_1={c1:+7.4f} (O3-tension < 0), a={a:+7.4f} (Lambda_7) | V(1)={V0:.1e}, V'(1)={V1:.1e}, V''(1)={V2:+.3f} > 0 [MINKOWSKI VALLEY!]")

    print("\nM206 STEP 1 COMPLETE — EXIT 0 (0 of 19).")


if __name__ == "__main__":
    main()
