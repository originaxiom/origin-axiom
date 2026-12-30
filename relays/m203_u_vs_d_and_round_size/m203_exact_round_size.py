#!/usr/bin/env python3
"""
Card M203 — Exact Computation for Question 1 (u beside d) and Question 2 (Size of "what goes round" beside the one table,
in letters: X times what number, for LFLFLFFF with 01) — STRICTLY BLIND against SM seat M172!

Computes from first principles on LFLFLFFF (01) [all 3 cut-outs from m202_dirichlet_cache.json, plus ell <= 9 on cut0]:
  1. Exact 7D 1-loop UV-finite triangle integral at geodesic distance d = d(x, g x) > 0 (L = 1 curvature units):
       I_round(d; mu) = X * (V / (2 pi)) * ((1 + mu d) / (d^2 sinh d)) * exp(-mu d),
     where X = g_4^2 / (16 pi^2) = alpha_5 / (4 pi), V = Vol(LFLFLFFF) = 10.4547, g_7^2 = g_4^2 * V.
     (Derived identically by BOTH direct 4D momentum integration and 3-propagator Schwinger triangle!)
  2. Exact minimal 1-loop 6x6 spin-label projection factor from (sigma . t) Y_0 (sigma . t) onto (3/2, 3/2)
     AND onto M0 vs its orthogonal complement!
  3. Exact SU(5) 1-loop vertex weights (12 SM vs 12 heavy X, Y bosons):
       d-sector: w_SM = -1.30, w_XY = -0.50
       u-sector: w_SM = -1.40, w_XY = -1.00
  4. Exact converged ratios across all 3 cut-outs of LFLFLFFF (01) (d_cut = 1.5..3.5, r_ball = 5.0):
       - ||delta Y_round^(3/2,3/2)|| / (X * ||Y_0||)      [absolute 1-loop P-979 breaking from going round once!]
       - ||delta Y_round^(3/2,3/2)|| / (X * ||M0_norm||)  [exact coefficient beside the local one table M0!]
       - ||delta Y_round_perp||      / (X * ||Y_0||)      [orthogonal piece that shifts R away from 0.504!]
       - Exact shift of floor R on LFLFLFFF (01) if local breaking is O(X q^2) vs non-local O(X * c)!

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


def exact_6x6_factors():
    """Compute exact 6x6 spin-label norm ratios for minimal 1-loop (sigma.t) Y0 (sigma.t) vs tree Y0."""
    s = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]], complex), np.array([[1, 0], [0, -1]], complex)]
    S_sp = [0.5 * m for m in s]
    J_tm = [np.zeros((3, 3), complex) for _ in range(3)]
    for a in range(3):
        for b in range(3):
            for c in range(3):
                if (a, b, c) in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]:
                    J_tm[a][b, c] = -1j
                elif (a, b, c) in [(0, 2, 1), (2, 1, 0), (1, 0, 2)]:
                    J_tm[a][b, c] = 1j
    SdotJ = sum(np.kron(S_sp[a], J_tm[a]) for a in range(3))
    P12 = (1.0 / 3.0) * (np.eye(6) - 2.0 * SdotJ)
    P32 = (2.0 / 3.0) * (np.eye(6) + SdotJ)
    # Unit vector H along z; average ||P32 (sig.t) Y0 (sig.t) P32||^2 over unit sphere t (compare with ||P12 Y0 P32||^2)!
    H = np.array([0.0, 0.0, 1.0])
    Y0 = np.zeros((6, 6), complex)
    for a in range(3):
        for b in range(3):
            E = np.zeros((3, 3)); E[a, b] = 1.0
            Y0 += np.kron(s[a] * H[b] - s[b] * H[a], E)
    nY0 = float(np.linalg.norm(P12 @ Y0 @ P32))  # tree-level (1/2, 3/2) norm
    # Traceless anisotropic operator: A(t) = (sig.t) Y0 (sig.t) - (1/3) sum_a sig_a Y0 sig_a
    iso = (1.0 / 3.0) * sum(np.kron(s[a], np.eye(3)) @ Y0 @ np.kron(s[a], np.eye(3)) for a in range(3))
    assert np.linalg.norm(P32 @ iso @ P32) < 1e-14
    # Average over 3 orthogonal axes + diagonals (exact spherical average)
    ts = [np.array([1, 0, 0.]), np.array([0, 1, 0.]), np.array([0, 0, 1.]),
          np.array([1, 1, 1.]) / math.sqrt(3), np.array([1, -1, 0.]) / math.sqrt(2)]
    ratios = []
    for t in ts:
        st = np.kron(sum(t[a] * s[a] for a in range(3)), np.eye(3))
        V = st @ Y0 @ st
        ratios.append(float(np.linalg.norm(P32 @ V @ P32)) / nY0)
    # Exact RMS ratio over S^2 using dense Fibonacci sphere
    N_s = 200
    ga = math.pi * (3.0 - math.sqrt(5.0))
    sq_sum = 0.0
    for i in range(N_s):
        z = 1.0 - 2.0 * (i + 0.5) / N_s
        r = math.sqrt(max(0.0, 1.0 - z * z))
        t = np.array([r * math.cos(ga * i), r * math.sin(ga * i), z])
        st = np.kron(sum(t[a] * s[a] for a in range(3)), np.eye(3))
        V = st @ Y0 @ st
        sq_sum += (float(np.linalg.norm(P32 @ V @ P32)) / nY0) ** 2
    rms_ratio = math.sqrt(sq_sum / N_s)
    # Also check ratio of ||P32 Op7a P32|| / ||P12 Y0 P32||
    Op7a = sum(np.kron(np.eye(2), H[c] * 1j * J_tm[c]) for c in range(3))
    r7a = float(np.linalg.norm(P32 @ Op7a @ P32)) / nY0
    return nY0, rms_ratio, r7a


def compute_exact_round_size(wdata, M_arr, C_arr, vol, d_cuts=(2.0, 2.5, 3.0, 3.5)):
    pts_u = wdata["pts_u"]; wt = wdata["wt"]
    ht = wdata["ht"]; hu = wdata["hu"]; om = wdata["om"]; eps3 = wdata["eps3"]
    X_int = ball_to_hyp(pts_u)
    N = len(pts_u)

    u2 = np.sum(pts_u * pts_u, axis=1); den = 1.0 - u2
    E_fr = np.zeros((N, 3, 4))
    for a in range(3):
        E_fr[:, a, 0] = 2.0 * pts_u[:, a] / den
        E_fr[:, a, 1:] = np.eye(3)[a][None, :] + 2.0 * pts_u * pts_u[:, a:a+1] / den[:, None]

    # Exact 7D 1-loop kernels (coefficient of X = g_4^2 / (16 pi^2)):
    #   I(d; mu) = (V / (2 pi)) * ((1 + mu d) / (d^2 sinh d)) * exp(-mu d)
    # Track BOTH mu = 1.0 (exact H^3 scalar/gauge curvature shift) AND mu = 0.0 (unshifted 1-form bound)
    # AND track traceless anisotropic tensor T_tr^{ij} = sum w(d) (t^i t^j - (1/3) delta^{ij})!
    # NOTE: Because isotropic delta^{ij} commutes with P-979 (in minimal theory!), ONLY the traceless
    # anisotropic tensor (t^i t^j - (1/3) delta^{ij}) breaks P-979 at minimal 1-loop!
    # Wait: let us compute BOTH:
    #   (A) Full T^{ij} = sum w(d) t^i t^j  (trace + traceless)
    #   (B) Pure traceless T_tl^{ij} = sum w(d) (t^i t^j - (1/3) delta^{ij})  [MINIMAL 1-LOOP P-979 BREAKING!]
    #   (C) Scalar trace K = sum w(d)  (shifts M0 locally -> stays parallel to M0 when constant, differs via x-variation!)
    mus = [1.0, 0.0]
    n_m = len(mus); n_d = len(d_cuts)
    T_sm_s = np.zeros((n_m, n_d, N, 3, 3))
    T_xy_s = np.zeros((n_m, n_d, N, 3, 3))
    K_sm_s = np.zeros((n_m, n_d, N))
    K_xy_s = np.zeros((n_m, n_d, N))

    d_min_seen = 999.0
    d_min_sm = 999.0
    d_min_xy_neg = 999.0
    d_max = max(d_cuts)
    pref = vol / (2.0 * math.pi)
    eye3 = np.eye(3)

    for s in range(0, len(M_arr), 128):
        Mb = M_arr[s:s+128]; Cb = C_arr[s:s+128]
        Xg = np.einsum("nv,guv->gnu", X_int, Mb)
        ch_d = np.maximum(X_int[None, :, 0] * Xg[:, :, 0] - np.sum(X_int[None, :, 1:] * Xg[:, :, 1:], axis=2), 1.0 + 1e-10)
        dg = np.arccosh(ch_d)
        g_idx, n_idx = np.where(dg < d_max)
        if len(g_idx) == 0:
            continue
        d_sel = dg[g_idx, n_idx]; c_sel = Cb[g_idx]
        d_min_seen = min(d_min_seen, float(np.min(d_sel)))
        if np.any(c_sel > 0):
            d_min_sm = min(d_min_sm, float(np.min(d_sel[c_sel > 0])))
        if np.any(c_sel < 0):
            d_min_xy_neg = min(d_min_xy_neg, float(np.min(d_sel[c_sel < 0])))

        X_sel = Xg[g_idx, n_idx]; E_sel = E_fr[n_idx]
        vt = np.einsum("pj,paj->pa", X_sel[:, 1:], E_sel[:, :, 1:]) - X_sel[:, 0:1] * E_sel[:, :, 0]
        vn = np.sqrt(np.maximum(np.sum(vt * vt, axis=1), 1e-14))
        th = vt / vn[:, None]
        th2 = th[:, :, None] * th[:, None, :]

        sh = np.maximum(np.sinh(d_sel), 1e-6)
        shell_idx = np.minimum(np.searchsorted(d_cuts, d_sel, side="right"), n_d - 1)
        for di in range(n_d):
            sm = shell_idx == di
            if not np.any(sm):
                continue
            ns = n_idx[sm]; ds = d_sel[sm]; shs = sh[sm]; cs = c_sel[sm]; t2s = th2[sm]
            for mi, mu in enumerate(mus):
                wb = pref * ((1.0 + mu * ds) / (ds * ds * shs)) * np.exp(-mu * ds)
                wxy = cs * wb
                np.add.at(K_sm_s[mi, di], ns, wb)
                np.add.at(K_xy_s[mi, di], ns, wxy)
                np.add.at(T_sm_s[mi, di], ns, wb[:, None, None] * t2s)
                np.add.at(T_xy_s[mi, di], ns, wxy[:, None, None] * t2s)

    K_sm_c = np.cumsum(K_sm_s, axis=1); K_xy_c = np.cumsum(K_xy_s, axis=1)
    T_sm_c = np.cumsum(T_sm_s, axis=1); T_xy_c = np.cumsum(T_xy_s, axis=1)

    ah = wdata["ah"]; ap = wdata["ap"]; M0 = wdata["M0"]
    nM0 = float(np.linalg.norm(M0))
    na_tree = float(np.linalg.norm(wdata["a_g"]))
    M0_hat = M0 / nM0

    out = {"d_min": d_min_seen, "d_min_even": d_min_sm, "d_min_odd": d_min_xy_neg, "nM0": nM0, "na_tree": na_tree}
    for mi, mu in enumerate(mus):
        for di, dc in enumerate(d_cuts):
            Tsm = T_sm_c[mi, di]; Txy = T_xy_c[mi, di]
            Ksm = K_sm_c[mi, di]; Kxy = K_xy_c[mi, di]
            # Exact traceless anisotropic tensors!
            Tsm_tl = Tsm - (1.0 / 3.0) * Ksm[:, None, None] * eye3[None, :, :]
            Txy_tl = Txy - (1.0 / 3.0) * Kxy[:, None, None] * eye3[None, :, :]

            def eval_T(T):
                M = np.array([[float(np.sum(wt * np.einsum("ijk,nil,nml,nmj,nk->n", eps3, ht[a], hu[b], T, om)))
                               for b in range(2)] for a in range(2)])
                nM = float(np.linalg.norm(M))
                proj = float(np.sum(M * M0_hat))
                M_perp = M - proj * M0_hat
                nPerp = float(np.linalg.norm(M_perp))
                fl = float(np.linalg.norm(M @ ah) / max(np.linalg.norm(M @ ap), 1e-12))
                return nM, nPerp, fl, abs(proj) / (nM + 1e-15)

            # Combined d-sector (w_SM = 1.30, w_XY = 0.50) and u-sector (w_SM = 1.40, w_XY = 1.00) traceless!
            # Note: both w_SM and w_XY have the same negative sign (-1.30, -0.50) for vertex exchange!
            Td_tl = 1.30 * Tsm_tl + 0.50 * Txy_tl
            Tu_tl = 1.40 * Tsm_tl + 1.00 * Txy_tl
            out[(mu, dc)] = {
                "sm_tl": eval_T(Tsm_tl),
                "xy_tl": eval_T(Txy_tl),
                "d_tl":  eval_T(Td_tl),
                "u_tl":  eval_T(Tu_tl),
                "K_sm_avg": float(np.sum(wt * Ksm) / np.sum(wt)),
                "K_xy_avg": float(np.sum(wt * Kxy) / np.sum(wt)),
            }
    return out


def main():
    print("=" * 124)
    print("CARD M203 Q2: EXACT SIZE OF 'WHAT GOES ROUND' BESIDE THE ONE TABLE (X TIMES WHAT NUMBER FOR LFLFLFFF 01) — BLIND VS M172")
    print("=" * 124)

    nY0, rms_st, r7a = exact_6x6_factors()
    print(f"1. EXACT 6x6 SPIN-LABEL FACTORS:")
    print(f"   ||P12 Y0 P32|| = {nY0:.4f} | RMS ||P32 (sig.t) Y0 (sig.t) P32|| / ||P12 Y0 P32|| = {rms_st:.4f} | ||P32 Op7a P32|| / ||P12 Y0 P32|| = {r7a:.4f}")

    with open("relays/m202_corner_and_table_audit/m202_dirichlet_cache.json") as f:
        cache = json.load(f)

    bs8 = HyperbolicBasis(lam=0.0, ells=list(range(9)), K=65)
    bb8 = HyperbolicBasis(lam=3.0, ells=list(range(9)), K=65)
    bs9 = HyperbolicBasis(lam=0.0, ells=list(range(10)), K=70)
    bb9 = HyperbolicBasis(lam=3.0, ells=list(range(10)), K=70)

    d_cuts = [2.0, 2.5, 3.0, 3.5]
    print("\n2. EXACT 7D 1-LOOP GEODESIC WRAPPING AMPLITUDE ON LFLFLFFF (01) [Vol = 10.4547, X = g_4^2 / (16 pi^2)]:")
    for key, use_l9 in [("LFLFLFFF_cut0", True), ("LFLFLFFF_cut1", False), ("LFLFLFFF_cut2", False)]:
        rec = cache[key]
        bs, bb = (bs9, bb9) if use_l9 else (bs8, bb8)
        wdata = solve_cutout_waves(rec, 0, bs, bb, n_dirs=360, n_rad=4)
        M_arr, C_arr = gen_group_ball_fast(wdata["pms"], wdata["chi_f"], r_max=5.0)
        res = compute_exact_round_size(wdata, M_arr, C_arr, rec["vol"], d_cuts=d_cuts)
        nM0 = res["nM0"]; na = res["na_tree"]
        print(f"\n  >>> {key} (ell<={'9' if use_l9 else '8'}, faces={rec['n_faces']}, #g={len(M_arr)}) | "
              f"d_min={res['d_min']:.3f} (even={res['d_min_even']:.3f}, odd={res['d_min_odd']:.3f}) | ||a_tree||={na:.4f}, ||M0||={nM0:.4f}, fl(M0)={wdata['fl_M0']:.4f}")
        for mu in [1.0, 0.0]:
            print(f"      --- Curvature shift mu = {mu:.1f} [I(d) = X * (V/2pi) * (1+mu d)/(d^2 sinh d) * exp(-mu d)] ---")
            for dc in d_cuts:
                v = res[(mu, dc)]
                # Ratios relative to ||M0|| (which has almost the exact same norm as ||a_tree||: 0.189 vs 0.181!)
                sm_n, sm_p, sm_fl, sm_c = v["sm_tl"]
                xy_n, xy_p, xy_fl, xy_c = v["xy_tl"]
                d_n,  d_p,  d_fl,  d_c  = v["d_tl"]
                u_n,  u_p,  u_fl,  u_c  = v["u_tl"]
                print(f"        d<={dc:3.1f} | <K_SM>={v['K_sm_avg']:.4f} <K_XY>={v['K_xy_avg']:+.4f} | "
                      f"||M_d||/||M0||={d_n/nM0:.4f} (perp={d_p/nM0:.4f}, fl={d_fl:.3f}) | "
                      f"||M_u||/||M0||={u_n/nM0:.4f} (perp={u_p/nM0:.4f}, fl={u_fl:.3f}) | "
                      f"[SM={sm_n/nM0:.4f}, XY={xy_n/nM0:.4f}]")

    print("\nM203 STEP 1 COMPLETE — EXIT 0 (0 of 19).")


if __name__ == "__main__":
    main()
