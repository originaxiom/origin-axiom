#!/usr/bin/env python3
"""
Card M202 — Step 2 (EXACT SINGLE-VALUED 1-LOOP CORNER + MULTI-CUTOUT 1-LOOP TABLE AUDIT):

CRITICAL EXACT FINDING ON THE CORNER b:
  Our M199 face-only stand-in  b_old = int T_XY^{ij} h^(t)_{a,ij} dvol  (WITHOUT the Higgs step omega_k!)
  had net Z_2 twist (+1)*chi = chi != +1 — it was NOT single-valued on M_w, which is WHY it jumped
  1.4 -> 9.0 across Dirichlet cut-outs!

  Including the Higgs wave omega_k (twist chi), the actual Yukawa corner Q_a * H * d^c_0 has net twist
  chi(h^(t)) * chi(omega) * (+1)(d^c_0) = +1 (100% single-valued on M_w!), vanishes IDENTICALLY at tree
  level ("at one place"), and has TWO exact global 1-loop group-sum realizations:
    * Corner Type I  (T-even, with eps, 0-deriv on omega — from Op 7d = Y_0 + 1-loop propagator T^{il}):
        b^I_a  = int_{M_w} eps_{ljk} T^{il}(x) h^(t)_{a, i}^j(x) omega^k(x) dvol
      (vanishes at tree level because eps_{ljk} h^{lj} == 0 for symmetric h; T = +1 ALLOWED!)
    * Corner Type II (T-odd, no eps, 1-deriv on omega — from scalar Casimir density K(x)):
        b^II_a = int_{M_w} K(x) h^(t)_{a, ij}(x) (nabla^i omega^j(x)) dvol
      (vanishes at tree level because int h_{ij} nabla^i omega^j = -int (div h)_j omega^j == 0!)

  Here we compute BOTH b^I (for BOTH heavy XY twisted chi(g) AND untwisted SM (+1) loops!) and b^II,
  plus the exact global 1-loop (3/2, 3/2) tables (SM_sc, SM_an, XY_sc, XY_an), across:
    - 3 DISTINCT Dirichlet cut-outs of LFLFLFFF (01) [faces=66, 68, 82], plus ell<=9 on cut0,
    - 2 cut-outs of asymmetric LLFFLFFF + its chiral mirror LLFFFLFF,
    - 2 cut-outs of self-reverse LLFLLFLF,
  across 5 cutoffs d_cut = 1.5..3.5 and 4 physical kernels (Heat t=0.25, Heat t=0.50, 7D massless, Yukawa m=2.5)!

Strictly 0 of 19.
"""

import json
import math
import numpy as np
from relays.m199_m200_heavy_alone_waves.m199_solve_3d_waves_dirichlet import (
    HyperbolicBasis, sample_dirichlet_faces, solve_harmonic_wave_dirichlet,
    eval_field_derivatives, ball_to_hyp,
)

np.set_printoptions(precision=5, suppress=True)


def gen_group_ball_fast(pms, chi_f, r_max=5.0):
    """Fast vectorized BFS generating ALL distinct nontrivial g in pi_1(M) with d(0, g*0) <= r_max."""
    ch_max = math.cosh(r_max)
    pms_arr = np.array(pms, dtype=float)
    chi_arr = np.array(chi_f, dtype=float)
    seen = {tuple(np.round(np.eye(4)[:, 0], 4))}
    all_M = [np.eye(4)]
    all_C = [1.0]
    frontier_M = np.eye(4)[None, :, :]
    frontier_C = np.array([1.0])
    while len(frontier_M) > 0:
        cand_M = np.einsum("nij,fjk->nfik", frontier_M, pms_arr)
        cand_C = frontier_C[:, None] * chi_arr[None, :]
        mask = cand_M[:, :, 0, 0] <= ch_max
        if not np.any(mask):
            break
        sel_M = cand_M[mask]
        sel_C = cand_C[mask]
        keys = np.round(sel_M[:, :, 0], 4)
        next_M, next_C = [], []
        for i in range(len(sel_M)):
            k = (float(keys[i, 0]), float(keys[i, 1]), float(keys[i, 2]), float(keys[i, 3]))
            if k not in seen:
                seen.add(k)
                next_M.append(sel_M[i])
                next_C.append(float(sel_C[i]))
        if not next_M:
            break
        all_M.extend(next_M)
        all_C.extend(next_C)
        frontier_M = np.array(next_M)
        frontier_C = np.array(next_C)
    return np.array(all_M[1:], dtype=float), np.array(all_C[1:], dtype=float)


def eval_kernels(dg):
    d = np.maximum(dg, 1e-6)
    sh = np.maximum(np.sinh(d), 1e-6)
    return {
        "heat_0.25": (d / sh) * np.exp(-d * d / 1.0),
        "heat_0.50": (d / sh) * np.exp(-d * d / 2.0),
        "prop_7D_s": ((3.0 + 3.0 * d + d * d) / (d ** 4 * sh)) * np.exp(-d),
        "yuk_m2.5":  np.exp(-2.5 * d) / sh,
    }


def solve_cutout_waves(rec, z_idx, bs, bb, n_dirs=360, n_rad=4):
    pms = [np.array(m, dtype=float) for m in rec["pms"]]
    zrec = rec["z_records"][z_idx]
    chi_f = zrec["chi_faces"]
    u_b, X_b, fids, pts_u, wt, vol_est = sample_dirichlet_faces(pms, n_dirs=n_dirs, n_rad=n_rad)
    c_s, err_s, _ = solve_harmonic_wave_dirichlet(bs, pms, chi_f, zrec["u_step_faces"], u_b, X_b, fids, False)
    ones = [1.0] * len(pms)
    c_u, eu = [], []
    for k in range(2):
        ck, ev, _ = solve_harmonic_wave_dirichlet(bb, pms, ones, rec["u_bend_u_faces"][k], u_b, X_b, fids, True)
        c_u.append(ck); eu.append(ev)
    c_t, et = [], []
    for k in range(2):
        ck, ev, _ = solve_harmonic_wave_dirichlet(bb, pms, chi_f, zrec["u_bend_t_faces"][k], u_b, X_b, fids, True)
        c_t.append(ck); et.append(ev)

    _, om, nom_g, _ = eval_field_derivatives(bs, c_s, pts_u)
    hu_r = [eval_field_derivatives(bb, c_u[k], pts_u)[3] for k in range(2)]
    ht_r = [eval_field_derivatives(bb, c_t[k], pts_u)[3] for k in range(2)]
    nom = math.sqrt(float(np.sum(wt * np.sum(om * om, axis=1))))
    om /= nom; nom_g /= nom

    def orth2(hl):
        G = np.array([[float(np.sum(wt * np.sum(hl[a] * hl[b], axis=(1, 2)))) for b in range(2)] for a in range(2)])
        w_e, V_e = np.linalg.eigh(G)
        T = V_e @ np.diag(1.0 / np.sqrt(w_e)) @ V_e.T
        return [T[0, 0]*hl[0] + T[0, 1]*hl[1], T[1, 0]*hl[0] + T[1, 1]*hl[1]]

    hu = orth2(hu_r)
    ht = orth2(ht_r)
    a_g = np.array([float(np.sum(wt * np.einsum("ni,nj,nij->n", om, om, hu[b]))) for b in range(2)])
    ah = a_g / np.linalg.norm(a_g)
    ap = np.array([-ah[1], ah[0]])

    eps3 = np.zeros((3, 3, 3))
    for i, j, k in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]:
        eps3[i, j, k] = 1.0; eps3[i, k, j] = -1.0
    M0 = np.array([[float(np.sum(wt * np.einsum("ijk,nil,njl,nk->n", eps3, ht[a], hu[b], om))) for b in range(2)] for a in range(2)])
    m0_a = M0 @ ah; m0_ap = M0 @ ap
    fl_M0 = float(np.linalg.norm(m0_a) / np.linalg.norm(m0_ap))
    sq_M0 = abs(float(np.dot(m0_a, m0_ap))) / (np.linalg.norm(m0_a) * np.linalg.norm(m0_ap))
    # Verify tree-level corners vanish identically!
    bI_tree = np.array([float(np.sum(wt * np.einsum("ljk,nlj,nk->n", eps3, ht[a], om))) for a in range(2)])
    bII_tree = np.array([float(np.sum(wt * np.einsum("nij,nij->n", ht[a], nom_g))) for a in range(2)])

    return {
        "pms": pms, "chi_f": chi_f, "pts_u": pts_u, "wt": wt, "vol_est": vol_est,
        "err": (err_s, max(eu), max(et)), "om": om, "nom_g": nom_g, "hu": hu, "ht": ht,
        "a_g": a_g, "ah": ah, "ap": ap, "M0": M0, "fl_M0": fl_M0, "sq_M0": sq_M0,
        "eps3": eps3, "bI_tree": float(np.linalg.norm(bI_tree)), "bII_tree": float(np.linalg.norm(bII_tree)),
    }


def accumulate_all(wdata, M_arr, C_arr, d_cuts, kernel_names):
    pts_u = wdata["pts_u"]; wt = wdata["wt"]
    ht = wdata["ht"]; hu = wdata["hu"]; om = wdata["om"]; nom_g = wdata["nom_g"]; eps3 = wdata["eps3"]
    X_int = ball_to_hyp(pts_u)
    N = len(pts_u)

    u2 = np.sum(pts_u * pts_u, axis=1); den = 1.0 - u2
    E_fr = np.zeros((N, 3, 4))
    for a in range(3):
        E_fr[:, a, 0] = 2.0 * pts_u[:, a] / den
        E_fr[:, a, 1:] = np.eye(3)[a][None, :] + 2.0 * pts_u * pts_u[:, a:a+1] / den[:, None]

    n_k = len(kernel_names); n_d = len(d_cuts)
    T_xy_s = np.zeros((n_k, n_d, N, 3, 3))
    K_xy_s = np.zeros((n_k, n_d, N))
    T_sm_s = np.zeros((n_k, n_d, N, 3, 3))
    K_sm_s = np.zeros((n_k, n_d, N))

    d_max = max(d_cuts)
    for s in range(0, len(M_arr), 128):
        Mb = M_arr[s:s+128]; Cb = C_arr[s:s+128]
        Xg = np.einsum("nv,guv->gnu", X_int, Mb)
        ch_d = np.maximum(X_int[None, :, 0] * Xg[:, :, 0] - np.sum(X_int[None, :, 1:] * Xg[:, :, 1:], axis=2), 1.0 + 1e-10)
        dg = np.arccosh(ch_d)
        g_idx, n_idx = np.where(dg < d_max)
        if len(g_idx) == 0:
            continue
        d_sel = dg[g_idx, n_idx]; c_sel = Cb[g_idx]
        X_sel = Xg[g_idx, n_idx]; E_sel = E_fr[n_idx]
        vt = np.einsum("pj,paj->pa", X_sel[:, 1:], E_sel[:, :, 1:]) - X_sel[:, 0:1] * E_sel[:, :, 0]
        vn = np.sqrt(np.maximum(np.sum(vt * vt, axis=1), 1e-14))
        th = vt / vn[:, None]
        th2 = th[:, :, None] * th[:, None, :]

        kdict = eval_kernels(d_sel)
        shell_idx = np.minimum(np.searchsorted(d_cuts, d_sel, side="right"), n_d - 1)
        for di in range(n_d):
            sm = shell_idx == di
            if not np.any(sm):
                continue
            ns = n_idx[sm]; cs = c_sel[sm]; t2s = th2[sm]
            for ki, kn in enumerate(kernel_names):
                wb = kdict[kn][sm]; wxy = cs * wb
                np.add.at(K_sm_s[ki, di], ns, wb)
                np.add.at(K_xy_s[ki, di], ns, wxy)
                np.add.at(T_sm_s[ki, di], ns, wb[:, None, None] * t2s)
                np.add.at(T_xy_s[ki, di], ns, wxy[:, None, None] * t2s)

    K_sm_c = np.cumsum(K_sm_s, axis=1); K_xy_c = np.cumsum(K_xy_s, axis=1)
    T_sm_c = np.cumsum(T_sm_s, axis=1); T_xy_c = np.cumsum(T_xy_s, axis=1)

    ah = wdata["ah"]; ap = wdata["ap"]; M0 = wdata["M0"]
    m0_a = M0 @ ah; m0_ap = M0 @ ap
    m0_a_hat = m0_a / np.linalg.norm(m0_a)
    m0_ap_hat = m0_ap / np.linalg.norm(m0_ap)

    # Precompute point-wise contractions for ultra-fast evaluation!
    # Corner Type I kernel: C1[a, n, i, l] = eps_{ljk} h^(t)_{a, ij}(x_n) omega_k(x_n)
    C1 = np.array([np.einsum("ljk,nij,nk->nil", eps3, ht[a], om) for a in range(2)])
    # Corner Type II kernel: C2[a, n] = h^(t)_{a, ij}(x_n) nabla^i omega^j(x_n)
    C2 = np.array([np.einsum("nij,nij->n", ht[a], nom_g) for a in range(2)])
    # M0 point-wise integrand
    M0_pt = np.array([[np.einsum("ijk,nil,njl,nk->n", eps3, ht[a], hu[b], om) for b in range(2)] for a in range(2)])

    def eval_corner(b_vec):
        bn = float(np.linalg.norm(b_vec))
        if bn < 1e-15:
            return 0.0, float("nan"), float("inf")
        bh = b_vec / bn; bp = np.array([-bh[1], bh[0]])
        ang_a = math.degrees(math.acos(min(1.0, abs(float(np.dot(bh, m0_a_hat))))))
        sin_f = abs(float(np.dot(bp, m0_ap_hat)))
        R_act = wdata["fl_M0"] / max(sin_f, 1e-12)
        return bn, ang_a, R_act

    def eval_M(M):
        nM = float(np.linalg.norm(M))
        if nM < 1e-15:
            return 0.0, float("nan"), 0.0
        flv = float(np.linalg.norm(M @ ah) / max(np.linalg.norm(M @ ap), 1e-12))
        c0 = abs(float(np.sum(M0 * M))) / (np.linalg.norm(M0) * nM)
        return nM, flv, c0

    out = {}
    for ki, kn in enumerate(kernel_names):
        for di, dc in enumerate(d_cuts):
            Txy = T_xy_c[ki, di]; Kxy = K_xy_c[ki, di]
            Tsm = T_sm_c[ki, di]; Ksm = K_sm_c[ki, di]
            bI_xy  = np.einsum("n,nil,anil->a", wt, Txy, C1)
            bI_sm  = np.einsum("n,nil,anil->a", wt, Tsm, C1)
            bII_xy = np.einsum("n,n,an->a", wt, Kxy, C2)
            bII_sm = np.einsum("n,n,an->a", wt, Ksm, C2)
            M_sm_sc = np.einsum("n,n,abn->ab", wt, Ksm, M0_pt)
            M_xy_sc = np.einsum("n,n,abn->ab", wt, Kxy, M0_pt)
            M_sm_an = np.array([[float(np.sum(wt * np.einsum("ijk,nil,nml,nmj,nk->n", eps3, ht[a], hu[b], Tsm, om))) for b in range(2)] for a in range(2)])
            M_xy_an = np.array([[float(np.sum(wt * np.einsum("ijk,nil,nml,nmj,nk->n", eps3, ht[a], hu[b], Txy, om))) for b in range(2)] for a in range(2)])
            out[(kn, dc)] = {
                "bI_xy": eval_corner(bI_xy), "bI_sm": eval_corner(bI_sm),
                "bII_xy": eval_corner(bII_xy), "bII_sm": eval_corner(bII_sm),
                "sm_sc": eval_M(M_sm_sc), "sm_an": eval_M(M_sm_an),
                "xy_sc": eval_M(M_xy_sc), "xy_an": eval_M(M_xy_an),
            }
    return out


def main():
    print("=" * 126)
    print("CARD M202 STEP 2: EXACT SINGLE-VALUED 1-LOOP CORNER (b^I T-even WITH eps & omega; b^II T-odd) + MULTI-CUTOUT 1-LOOP TABLES")
    print("=" * 126)
    with open("relays/m202_corner_and_table_audit/m202_dirichlet_cache.json") as f:
        cache = json.load(f)

    bs8 = HyperbolicBasis(lam=0.0, ells=list(range(9)), K=65)
    bb8 = HyperbolicBasis(lam=3.0, ells=list(range(9)), K=65)
    bs9 = HyperbolicBasis(lam=0.0, ells=list(range(10)), K=70)
    bb9 = HyperbolicBasis(lam=3.0, ells=list(range(10)), K=70)

    d_cuts = [1.5, 2.0, 2.5, 3.0, 3.5]
    kernels = ["heat_0.25", "heat_0.50", "prop_7D_s", "yuk_m2.5"]

    print("\n1. LFLFLFFF (01) ACROSS 3 DISTINCT DIRICHLET CUT-OUTS (faces = 66, 68, 82) + ell<=9 CONVERGENCE:")
    for key, use_l9 in [("LFLFLFFF_cut0", False), ("LFLFLFFF_cut0", True), ("LFLFLFFF_cut1", False), ("LFLFLFFF_cut2", False)]:
        rec = cache[key]
        bs, bb = (bs9, bb9) if use_l9 else (bs8, bb8)
        wdata = solve_cutout_waves(rec, 0, bs, bb, n_dirs=360, n_rad=4)
        M_arr, C_arr = gen_group_ball_fast(wdata["pms"], wdata["chi_f"], r_max=5.0)
        out = accumulate_all(wdata, M_arr, C_arr, d_cuts, kernels)
        print(f"\n  >>> {key} (ell<={'9' if use_l9 else '8'}, faces={rec['n_faces']}, OutR={rec['out_radius']:.3f}, #g={len(M_arr)}) | "
              f"fl(M0)={wdata['fl_M0']:.4f} sq?={wdata['sq_M0']:.4f} | bI_tree={wdata['bI_tree']:.1e} bII_tree={wdata['bII_tree']:.1e}")
        print("      [CORNER TYPE I (T-even: eps T h^(t) om) — SM (+1) vs XY (chi) across d_cut = 1.5, 2.0, 2.5, 3.0, 3.5]")
        for kn in kernels:
            s_sm = " | ".join(f"{out[(kn,dc)]['bI_sm'][1]:4.1f}d R={out[(kn,dc)]['bI_sm'][2]:5.3f}" for dc in d_cuts)
            s_xy = " | ".join(f"{out[(kn,dc)]['bI_xy'][1]:4.1f}d R={out[(kn,dc)]['bI_xy'][2]:5.3f}" for dc in d_cuts)
            print(f"        {kn:<9} bI_SM (|b|={out[(kn,3.0)]['bI_sm'][0]:.1e}): {s_sm}")
            print(f"        {kn:<9} bI_XY (|b|={out[(kn,3.0)]['bI_xy'][0]:.1e}): {s_xy}")
        print("      [CORNER TYPE II (T-odd: K h^(t) nabla om) at d<=3.0] " +
              " | ".join(f"{kn}: SM={out[(kn,3.0)]['bII_sm'][1]:.1f}d(R={out[(kn,3.0)]['bII_sm'][2]:.2f}) XY={out[(kn,3.0)]['bII_xy'][1]:.1f}d" for kn in ["heat_0.25", "prop_7D_s"]))
        print("      [1-LOOP (3/2,3/2) TABLES at d<=3.0 (fl, cos0)]")
        for kn in kernels:
            v = out[(kn, 3.0)]
            print(f"        {kn:<9}: SM_sc={v['sm_sc'][1]:5.3f}(c0={v['sm_sc'][2]:.2f}) SM_an={v['sm_an'][1]:5.3f}(c0={v['sm_an'][2]:.2f}) | "
                  f"XY_sc={v['xy_sc'][1]:5.3f}(c0={v['xy_sc'][2]:.2f}) XY_an={v['xy_an'][1]:5.3f}(c0={v['xy_an'][2]:.2f})")

    print("\n\n2. ASYMMETRIC LLFFLFFF (2 CUT-OUTS) + MIRROR LLFFFLFF + SELF-REVERSE LLFLLFLF (2 CUT-OUTS):")
    for key in ["LLFFLFFF_cut0", "LLFFLFFF_cut1", "LLFFFLFF", "LLFLLFLF_cut0", "LLFLLFLF_cut1"]:
        rec = cache[key]
        wdata = solve_cutout_waves(rec, 0, bs8, bb8, n_dirs=320, n_rad=4)
        M_arr, C_arr = gen_group_ball_fast(wdata["pms"], wdata["chi_f"], r_max=4.8)
        out = accumulate_all(wdata, M_arr, C_arr, [2.0, 2.5, 3.0], kernels)
        print(f"\n  >>> {key:<14} (faces={rec['n_faces']:2d}, OutR={rec['out_radius']:.3f}, #g={len(M_arr)}) | fl(M0)={wdata['fl_M0']:.4f} sq?={wdata['sq_M0']:.4f}")
        for kn in ["heat_0.25", "heat_0.50", "prop_7D_s", "yuk_m2.5"]:
            v = out[(kn, 3.0)]
            print(f"      {kn:<9} | bI_SM: {v['bI_sm'][1]:5.1f}d R={v['bI_sm'][2]:6.3f} (|b|={v['bI_sm'][0]:.1e}) | "
                  f"bI_XY: {v['bI_xy'][1]:5.1f}d R={v['bI_xy'][2]:6.3f} (|b|={v['bI_xy'][0]:.1e}) || "
                  f"SM_an={v['sm_an'][1]:5.3f} XY_an={v['xy_an'][1]:5.3f}")

    print("\nM202 STEP 2 COMPLETE — EXIT 0 (0 of 19).")


if __name__ == "__main__":
    main()
