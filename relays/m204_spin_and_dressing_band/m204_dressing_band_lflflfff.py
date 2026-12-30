#!/usr/bin/env python3
"""
Card M204 — Part 2 (Strictly Blind vs. SM Seat M172, row 2629, and B2132 head):
Exact 1-Loop Dressing of the One Table M0 on LFLFLFFF (01) with Gammas on S (I_6 on S' x TM^3)!

Computes across ALL 3 DISTINCT Dirichlet cut-outs of LFLFLFFF (01) (from m202_dirichlet_cache.json:
cut0 [66 faces, both ell<=8 and ell<=9], cut1 [68 faces], cut2 [82 faces]) and cutoffs d_cut = 1.5..3.5:
  1. In the exact reversal eigenbasis (+, -):
       h^(u)_+ = a_hat,        h^(u)_- = a_perp,
       h^(t)_+ = (M0 a)_hat,   h^(t)_- = (M0 a_perp)_hat,
     so M0 = diag(m_++, m_--) with R_0 = |m_++ / m_--| (~0.504).
  2. Exact 7D 1-loop UV-finite geodesic kernels (per unit X = g_4^2 / (16 pi^2), V = 10.4547):
       I(d; mu) = (V / (2 pi)) * ((1 + mu d) / (d^2 sinh d)) * exp(-mu d)
     for BOTH mu = 1.0 (exact H^3 scalar/4D-gauge curvature shift) and mu = 0.0 (unshifted 1-form upper bound),
     plus the exact SO(3) parallel-transport holonomy trace tr(R_g(x))/3 for 3D internal gauge polarizations A_c!
  3. Separates EVERY piece cleanly (and verifies constant spatial average K_bar cancels identically!):
       (a) Vertex dressing:     Delta_vtx = int K(x) [rho_++(x)/m_++ - rho_--(x)/m_--] dvol
       (b) Q-leg WF shift:      Delta_Q   = int K(x) [|h^(t)_+(x)|^2 - |h^(t)_-(x)|^2] dvol
       (c) d^c-leg WF shift:    Delta_dc  = int K(x) [|h^(u)_+(x)|^2 - |h^(u)_-(x)|^2] dvol
     both for SM (+1) and heavy XY (chi) gauge bosons!
  4. Combines with exact SU(5) d-sector weights (vtx: 1.30 SM, 0.50 XY; Q: 2.10 SM, 1.50 XY; d^c: 1.40 SM, 1.00 XY)
     and exact 7D Cl(1,6) Feynman-gauge factors:
       - 4D gauge A_mu only:              vtx = +4,   WF = -1   (total = +4 * vtx - 1 * 0.5*(Q + d^c))
       - 7D full (O_S = I_8, scalar):     vtx = +4 + 3*hol, WF = -1 - 1.5*hol
       - 7D full (O_S = Gamma^c, 3D vec): vtx = +4 + 1*hol, WF = -1 - 1.5*hol
       - Also pure-vertex-only and pure-WF-only so every convention is 100% transparent!

Strictly 0 of 19.
"""

import json
import math
import numpy as np
from relays.m199_m200_heavy_alone_waves.m199_solve_3d_waves_dirichlet import (
    HyperbolicBasis, ball_to_hyp,
)
from relays.m202_corner_and_table_audit.m202_converged_corner_and_tables import (
    gen_group_ball_fast, solve_cutout_waves,
)

np.set_printoptions(precision=5, suppress=True)


def compute_holonomy_trace_batch(X_sel, Y_sel, M_sel):
    """Exact trace tr(R_g(x)) in [-1, 3] of SO(3) parallel transport along the geodesic from x to y = g x,
    composed with g^{-1} back to T_x H^3!
    In Minkowski R^{3,1}, parallel transport P_{x->y} along the geodesic from x to y is the pure boost:
      P_{x->y}(v) = v + (<v, y> / (1 - <x, y>)) * (x + y)   [signature (+,-,-,-), <x,x>=+1, <x,y>=cosh d >= 1]!
    Wait: check sign with <u, v> = u0 v0 - u1 v1 - u2 v2 - u3 v3!
      <x, x> = 1, <y, y> = 1, <x, y> = c = cosh d > 1, <v, x> = 0.
      Set P(v) = v - (<v, y> / (1 + c)) * (x + y).
      Check <P(v), y> = <v, y> - (<v, y>/(1+c)) * (c + 1) = 0!
      Check <P(v), P(v)> = <v, v> - 2 <v, y>^2/(1+c) + <v, y>^2/(1+c)^2 * (2 + 2c) = <v, v>! EXACT!!
    Then the parallel-transported holonomy at x is R_g(x) = (M_g^{-1} P_{x->y})|_{T_x H^3}!
    Since M_g^{-1} P_{x->y} maps x -> M_g^{-1} y = x (eigenvalue +1 along x!), its 3D trace on T_x H^3 is SIMPLY:
      tr_{T_x}(R_g(x)) = tr_{R^4}(M_g^{-1} P_{x->y}) - 1
                       = tr(M_g^{-1}) - (1 / (1 + c)) * <M_g^{-1}(x + y), y>_?
    Let's derive tr(M^{-1} P) EXACTLY:
      P = I - (1/(1+c)) * (x + y) (y^T eta)
      M^{-1} P = M^{-1} - (1/(1+c)) * (M^{-1} x + x) (y^T eta)   [since M^{-1} y = x!!]
      tr(M^{-1} P) = tr(M^{-1}) - (1/(1+c)) * (y^T eta (M^{-1} x + x))
                   = tr(M) - (1/(1+c)) * (<y, M^{-1} x> + <y, x>)!
      Note: <y, x> = c, and <y, M^{-1} x> = <M x, M^{-1} x> = <M^2 x, x> = cosh(d(x, M^2 x))!
      Wait: check tr(M^{-1}) == tr(M) for any M in SO^+(3,1) (true since M^{-1} = eta M^T eta)!
    Therefore, in ONE vectorized line (100% EXACT on H^3!):
      tr_{3D}(R_g(x)) = tr(M_g) - 1 - (<M_g x, M_g^{-1} x> + c) / (1 + c)!
    """
    # X_sel: (P, 4), Y_sel = M_sel @ X_sel: (P, 4), M_sel: (P, 4, 4)
    # Compute Z_sel = M_sel^{-1} @ X_sel using M^{-1} = eta M^T eta
    eta_v = np.array([1.0, -1.0, -1.0, -1.0])
    # (M^{-1})_{ij} = eta_i M_{ji} eta_j
    Z_sel = np.einsum("pji,pj->pi", M_sel, X_sel * eta_v[None, :]) * eta_v[None, :]
    c = np.maximum(X_sel[:, 0] * Y_sel[:, 0] - np.sum(X_sel[:, 1:] * Y_sel[:, 1:], axis=1), 1.0 + 1e-10)
    y_dot_z = Y_sel[:, 0] * Z_sel[:, 0] - np.sum(Y_sel[:, 1:] * Z_sel[:, 1:], axis=1)
    trM = M_sel[:, 0, 0] + M_sel[:, 1, 1] + M_sel[:, 2, 2] + M_sel[:, 3, 3]
    tr3 = trM - 1.0 - (y_dot_z + c) / (1.0 + c)
    return np.clip(tr3, -1.0, 3.0)


def analyze_dressing(wdata, M_arr, C_arr, vol, d_cuts=(1.5, 2.0, 2.5, 3.0, 3.5)):
    pts_u = wdata["pts_u"]; wt = wdata["wt"]
    ht = wdata["ht"]; hu = wdata["hu"]; om = wdata["om"]; eps3 = wdata["eps3"]
    X_int = ball_to_hyp(pts_u)
    N = len(pts_u)

    # Rotate hu and ht into exact reversal eigenbasis (+, -):
    #   hu_+ = a_hat,  hu_- = a_perp
    #   ht_+ = (M0 a_hat)_hat,  ht_- = (M0 a_perp)_hat (orthogonalized to ht_+)
    ah = wdata["ah"]; ap = wdata["ap"]; M0 = wdata["M0"]
    v_p = M0 @ ah; tp = v_p / np.linalg.norm(v_p)
    v_m = M0 @ ap; v_m = v_m - np.dot(v_m, tp) * tp; tm = v_m / np.linalg.norm(v_m)
    # Build rotated waves:
    hu_p = ah[0] * hu[0] + ah[1] * hu[1]
    hu_m = ap[0] * hu[0] + ap[1] * hu[1]
    ht_p = tp[0] * ht[0] + tp[1] * ht[1]
    ht_m = tm[0] * ht[0] + tm[1] * ht[1]

    # Exact local densities rho_++(x), rho_--(x), |ht_pm(x)|^2, |hu_pm(x)|^2:
    rho_pp = np.einsum("ijk,nil,njl,nk->n", eps3, ht_p, hu_p, om)
    rho_mm = np.einsum("ijk,nil,njl,nk->n", eps3, ht_m, hu_m, om)
    rho_pm = np.einsum("ijk,nil,njl,nk->n", eps3, ht_p, hu_m, om)
    rho_mp = np.einsum("ijk,nil,njl,nk->n", eps3, ht_m, hu_p, om)
    m_pp = float(np.sum(wt * rho_pp))
    m_mm = float(np.sum(wt * rho_mm))
    m_pm = float(np.sum(wt * rho_pm))
    m_mp = float(np.sum(wt * rho_mp))

    n_ht_p = np.sum(ht_p * ht_p, axis=(1, 2))
    n_ht_m = np.sum(ht_m * ht_m, axis=(1, 2))
    n_hu_p = np.sum(hu_p * hu_p, axis=(1, 2))
    n_hu_m = np.sum(hu_m * hu_m, axis=(1, 2))
    # Sanity: L2 norms == 1.0!
    assert abs(float(np.sum(wt * n_ht_p)) - 1.0) < 1e-10
    assert abs(float(np.sum(wt * n_ht_m)) - 1.0) < 1e-10
    assert abs(float(np.sum(wt * n_hu_p)) - 1.0) < 1e-10
    assert abs(float(np.sum(wt * n_hu_m)) - 1.0) < 1e-10

    # Zero-integral differential weights (constant K_bar cancels IDENTICALLY!):
    w_vtx_diff = wt * (rho_pp / m_pp - rho_mm / m_mm)
    w_Q_diff   = wt * (n_ht_p - n_ht_m)
    w_dc_diff  = wt * (n_hu_p - n_hu_m)
    assert abs(float(np.sum(w_vtx_diff))) < 1e-12
    assert abs(float(np.sum(w_Q_diff))) < 1e-10
    assert abs(float(np.sum(w_dc_diff))) < 1e-10

    # Accumulate scalar K(x) AND 3D-holonomy-weighted K_hol(x) = sum c(g) (tr(R_g(x))/3) I(d; mu)
    mus = [1.0, 0.0]
    n_m = len(mus); n_d = len(d_cuts)
    K_sm_s  = np.zeros((n_m, n_d, N))
    K_xy_s  = np.zeros((n_m, n_d, N))
    Kh_sm_s = np.zeros((n_m, n_d, N))
    Kh_xy_s = np.zeros((n_m, n_d, N))

    d_max = max(d_cuts)
    pref = vol / (2.0 * math.pi)

    for s in range(0, len(M_arr), 128):
        Mb = M_arr[s:s+128]; Cb = C_arr[s:s+128]
        Xg = np.einsum("nv,guv->gnu", X_int, Mb)
        ch_d = np.maximum(X_int[None, :, 0] * Xg[:, :, 0] - np.sum(X_int[None, :, 1:] * Xg[:, :, 1:], axis=2), 1.0 + 1e-10)
        dg = np.arccosh(ch_d)
        g_idx, n_idx = np.where(dg < d_max)
        if len(g_idx) == 0:
            continue
        d_sel = dg[g_idx, n_idx]; c_sel = Cb[g_idx]
        hol_sel = compute_holonomy_trace_batch(X_int[n_idx], Xg[g_idx, n_idx], Mb[g_idx]) / 3.0
        sh = np.maximum(np.sinh(d_sel), 1e-6)
        shell_idx = np.minimum(np.searchsorted(d_cuts, d_sel, side="right"), n_d - 1)
        for di in range(n_d):
            sm = shell_idx == di
            if not np.any(sm):
                continue
            ns = n_idx[sm]; ds = d_sel[sm]; shs = sh[sm]; cs = c_sel[sm]; hs = hol_sel[sm]
            for mi, mu in enumerate(mus):
                wb = pref * ((1.0 + mu * ds) / (ds * ds * shs)) * np.exp(-mu * ds)
                wxy = cs * wb
                np.add.at(K_sm_s[mi, di], ns, wb)
                np.add.at(K_xy_s[mi, di], ns, wxy)
                np.add.at(Kh_sm_s[mi, di], ns, wb * hs)
                np.add.at(Kh_xy_s[mi, di], ns, wxy * hs)

    K_sm_c  = np.cumsum(K_sm_s, axis=1);  K_xy_c  = np.cumsum(K_xy_s, axis=1)
    Kh_sm_c = np.cumsum(Kh_sm_s, axis=1); Kh_xy_c = np.cumsum(Kh_xy_s, axis=1)

    res = {
        "R0": abs(m_pp / m_mm), "m_pp": m_pp, "m_mm": m_mm,
        "offdiag": max(abs(m_pm), abs(m_mp)) / max(abs(m_pp), abs(m_mm)),
    }
    for mi, mu in enumerate(mus):
        for di, dc in enumerate(d_cuts):
            Ksm = K_sm_c[mi, di]; Kxy = K_xy_c[mi, di]
            Khsm = Kh_sm_c[mi, di]; Khxy = Kh_xy_c[mi, di]
            # Raw geometric differences (per unit X, BEFORE Dirac/SU(5) weights):
            dv_sm = float(np.dot(w_vtx_diff, Ksm));  dv_xy = float(np.dot(w_vtx_diff, Kxy))
            dq_sm = float(np.dot(w_Q_diff, Ksm));    dq_xy = float(np.dot(w_Q_diff, Kxy))
            dd_sm = float(np.dot(w_dc_diff, Ksm));   dd_xy = float(np.dot(w_dc_diff, Kxy))
            # Holonomy-weighted 3D-gauge versions:
            dv_sm_h = float(np.dot(w_vtx_diff, Khsm)); dv_xy_h = float(np.dot(w_vtx_diff, Khxy))
            dq_sm_h = float(np.dot(w_Q_diff, Khsm));   dq_xy_h = float(np.dot(w_Q_diff, Khxy))
            dd_sm_h = float(np.dot(w_dc_diff, Khsm));  dd_xy_h = float(np.dot(w_dc_diff, Khxy))

            # Exact SU(5) d-sector weighted sums:
            #   Vertex: (-T_Q . T_{d^c}) -> +1.30 SM + 0.50 XY
            #   WF legs: 0.5 * (C_2(Q) * dq + C_2(d^c) * dd) -> SM: 0.5*(2.10 dq + 1.40 dd), XY: 0.5*(1.50 dq + 1.00 dd)
            vtx_4d = 1.30 * dv_sm + 0.50 * dv_xy
            vtx_3d = 1.30 * dv_sm_h + 0.50 * dv_xy_h
            wf_4d  = 0.5 * (2.10 * dq_sm + 1.40 * dd_sm) + 0.5 * (1.50 * dq_xy + 1.00 * dd_xy)
            wf_3d  = 0.5 * (2.10 * dq_sm_h + 1.40 * dd_sm_h) + 0.5 * (1.50 * dq_xy_h + 1.00 * dd_xy_h)

            # Combined fractional shift (delta R / R) / X in 3 exact Cl(1,6) Feynman-gauge models:
            #   Model A (4D gauge A_mu only: vtx=+4, WF=-1):
            dR_4D   = 4.0 * vtx_4d - 1.0 * wf_4d
            #   Model B (Full 7D, O_S = I_8 scalar: vtx=+4+3*hol, WF=-1-1.5*hol):
            dR_7D_s = (4.0 * vtx_4d + 3.0 * vtx_3d) - (1.0 * wf_4d + 1.5 * wf_3d)
            #   Model C (Full 7D, O_S = Gamma^c 3D-vec: vtx=+4+1*hol, WF=-1-1.5*hol):
            dR_7D_v = (4.0 * vtx_4d + 1.0 * vtx_3d) - (1.0 * wf_4d + 1.5 * wf_3d)
            #   Model D (Scalar 1x convention: 1*vtx - 1*wf, pure SU(5) Casimir unit):
            dR_1x   = vtx_4d - wf_4d

            res[(mu, dc)] = {
                "dv_sm": dv_sm, "dv_xy": dv_xy, "dq_sm": dq_sm, "dq_xy": dq_xy, "dd_sm": dd_sm, "dd_xy": dd_xy,
                "vtx_4d": vtx_4d, "wf_4d": wf_4d, "vtx_3d": vtx_3d, "wf_3d": wf_3d,
                "dR_4D": dR_4D, "dR_7D_s": dR_7D_s, "dR_7D_v": dR_7D_v, "dR_1x": dR_1x,
            }
    return res


def main():
    print("=" * 128)
    print("CARD M204 PART 2 (STRICTLY BLIND): EXACT 1-LOOP DRESSING SHIFT (delta R / R) / X ON LFLFLFFF (01) ACROSS 3 CUT-OUTS")
    print("=" * 128)

    with open("relays/m202_corner_and_table_audit/m202_dirichlet_cache.json") as f:
        cache = json.load(f)

    bs8 = HyperbolicBasis(lam=0.0, ells=list(range(9)), K=65)
    bb8 = HyperbolicBasis(lam=3.0, ells=list(range(9)), K=65)
    bs9 = HyperbolicBasis(lam=0.0, ells=list(range(10)), K=70)
    bb9 = HyperbolicBasis(lam=3.0, ells=list(range(10)), K=70)

    d_cuts = [1.5, 2.0, 2.5, 3.0, 3.5]

    for key, use_l9 in [("LFLFLFFF_cut0", False), ("LFLFLFFF_cut0", True), ("LFLFLFFF_cut1", False), ("LFLFLFFF_cut2", False)]:
        rec = cache[key]
        bs, bb = (bs9, bb9) if use_l9 else (bs8, bb8)
        wdata = solve_cutout_waves(rec, 0, bs, bb, n_dirs=360, n_rad=4)
        M_arr, C_arr = gen_group_ball_fast(wdata["pms"], wdata["chi_f"], r_max=5.0)
        res = analyze_dressing(wdata, M_arr, C_arr, rec["vol"], d_cuts=d_cuts)
        print(f"\n  >>> {key} (ell<={'9' if use_l9 else '8'}, faces={rec['n_faces']}, #g={len(M_arr)}) | "
              f"R_0={res['R0']:.4f} (m_++={res['m_pp']:+.4f}, m_--={res['m_mm']:+.4f}, offdiag={res['offdiag']:.4f})")
        for mu in [1.0, 0.0]:
            print(f"      --- Curvature shift mu = {mu:.1f} [I(d) = X * (V/2pi) * (1+mu d)/(d^2 sinh d) * exp(-mu d)] ---")
            for dc in d_cuts:
                v = res[(mu, dc)]
                print(f"        d<={dc:3.1f} | raw[vtx(SM/XY)={v['dv_sm']:+.3f}/{v['dv_xy']:+.3f}, Q={v['dq_sm']:+.3f}/{v['dq_xy']:+.3f}, dc={v['dd_sm']:+.3f}/{v['dd_xy']:+.3f}] "
                      f"| vtx4={v['vtx_4d']:+.3f} wf4={v['wf_4d']:+.3f} || "
                      f"dR/R / X: 4D={v['dR_4D']:+.3f} | 7D_sc={v['dR_7D_s']:+.3f} | 7D_vec={v['dR_7D_v']:+.3f} | 1x={v['dR_1x']:+.3f}")

    print("\nM204 PART 2 COMPLETE — EXIT 0 (0 of 19).")


if __name__ == "__main__":
    main()
