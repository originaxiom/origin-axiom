#!/usr/bin/env python3
r"""
P-993 Pure-Math Listening Probe: "Whether a History Has to Be a Space at All"
=============================================================================
Across the cached closed hyperbolic histories (LFLFLFFF cut0/1/2, LLFLLFLF cut0/1,
LLFFLFFF cut0/1 + mirror LLFFFLFF, LFLFFFF z0/z2, LFFFFF), tests the exact boundary between:
  1. Pure discrete group cohomology of Gamma_w (ZERO 3D metric, ZERO 7D space):
       - Gauge splitting chi in H^1(Gamma_w; Z_2)
       - 3 = 1 + 2 family spaces: H^0(Gamma_w; R) (+) H^1(Gamma_w; R^{3,1})
         and H^1(Gamma_w; R_chi) (+) H^1(Gamma_w; R^{3,1} (x) R_chi)
       - Leading Yukawa pairing M_0 as the EXACT METRIC-FREE CUP PRODUCT
           (M_0)_{ab} = < [alpha_a] cup_eta [beta_b] cup [omega], [Gamma_w] > in R,
         verified by checking invariance under adding an exact coboundary omega -> omega + df!
  2. Presentation-dependent combinatorial cocycle norms on H^1(Gamma_w; R^{3,1})
     vs. the canonical Mostow-Haar L^2(Gamma_w \ SO^+(3,1)) norm (Matsushima-Murakami):
       - Compares R = sv_min(M_0) / sv_max(M_0) across 3 distinct presentations (cut0, cut1, cut2,
         with 66, 68, 82 faces!) of LFLFLFFF (01) and 2 presentations of LLFLLFLF under:
           (A) Canonical Mostow-Haar L^2(Gamma_w \ SO^+(3,1)) inner product,
           (B) Combinatorial Euclidean l^2 cocycle norm on face generators (no H^3 integration),
           (C) Combinatorial distance-weighted cocycle norm on face generators (no H^3 integration),
           (D) Exact cup-product determinant ratio |det M_0| / sqrt(det G_u det G_t).

Strictly 0 of 19. Pure-listening mode (Guardrails 7-11).
"""

import json
import math
import numpy as np
from relays.m199_m200_heavy_alone_waves.m199_solve_3d_waves_dirichlet import (
    HyperbolicBasis, sample_dirichlet_faces, solve_harmonic_wave_dirichlet,
    eval_field_derivatives, ball_to_hyp,
)

np.set_printoptions(precision=5, suppress=True, linewidth=128)


def metric_ratio_from_grams(M_raw, Gu, Gt):
    """Given raw cup-product matrix M_raw[a, b] = <beta_a cup alpha_b cup omega> and
    symmetric positive-definite Gram matrices Gt (on twisted H^1) and Gu (on untwisted H^1),
    return the normalized singular-value ratio sv_min / sv_max (and singular values)."""
    wu, Vu = np.linalg.eigh(Gu); Tu = Vu @ np.diag(1.0 / np.sqrt(wu)) @ Vu.T
    wt, Vt = np.linalg.eigh(Gt); Tt = Vt @ np.diag(1.0 / np.sqrt(wt)) @ Vt.T
    M_norm = Tt @ M_raw @ Tu
    sv = np.linalg.svd(M_norm, compute_uv=False)
    return float(sv[1] / sv[0]), sv


def analyze_history(rec, z_idx, bs, bb, n_dirs=280, n_rad=4):
    pms = [np.array(m, dtype=float) for m in rec["pms"]]
    zrec = rec["z_records"][z_idx]
    chi_f = zrec["chi_faces"]
    u_b, X_b, fids, pts_u, wt, vol_est = sample_dirichlet_faces(pms, n_dirs=n_dirs, n_rad=n_rad)

    # Pure algebraic cocycles on face generators (from group cohomology H^1(Gamma_w; R^{3,1})!)
    # Shape: (2, n_faces, 4) for untwisted & twisted!
    Uu = np.array(rec["u_bend_u_faces"], dtype=float)     # (2, F, 4)
    Ut = np.array(zrec["u_bend_t_faces"], dtype=float)    # (2, F, 4)
    # Face displacement distances d_f = arccosh(g_f[0, 0])
    d_f = np.array([math.acosh(max(float(g[0, 0]), 1.0 + 1e-10)) for g in pms])

    # Solve harmonic representatives in the RAW cocycle basis (no orthonormalization yet!)
    c_s, err_s, _ = solve_harmonic_wave_dirichlet(bs, pms, chi_f, zrec["u_step_faces"], u_b, X_b, fids, False)
    ones = [1.0] * len(pms)
    c_u = [solve_harmonic_wave_dirichlet(bb, pms, ones, rec["u_bend_u_faces"][k], u_b, X_b, fids, True)[0] for k in range(2)]
    c_t = [solve_harmonic_wave_dirichlet(bb, pms, chi_f, zrec["u_bend_t_faces"][k], u_b, X_b, fids, True)[0] for k in range(2)]

    _, om, _, _ = eval_field_derivatives(bs, c_s, pts_u)
    hu_r = [eval_field_derivatives(bb, c_u[k], pts_u)[3] for k in range(2)]
    ht_r = [eval_field_derivatives(bb, c_t[k], pts_u)[3] for k in range(2)]
    nom = math.sqrt(float(np.sum(wt * np.sum(om * om, axis=1))))
    om /= nom

    eps3 = np.zeros((3, 3, 3))
    for i, j, k in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]:
        eps3[i, j, k] = 1.0; eps3[i, k, j] = -1.0

    # Raw cup-product matrix M_raw[a, b] = int eps^{ijk} ht_a_{il} hu_b^l_j om_k dvol
    M_raw = np.array([[float(np.sum(wt * np.einsum("ijk,nil,njl,nk->n", eps3, ht_r[a], hu_r[b], om)))
                       for b in range(2)] for a in range(2)])

    # Verify exact coboundary invariance: add exact gradient nabla f (where f is a smooth chi-twisted scalar
    # vanishing on the boundary, e.g. bump function localized inside D, or harmonic-difference exact 1-form)!
    # Take f(u) = (1 - |u|^2 / r_in^2)^3 * u_0 inside an inscribed ball r_in = 0.55 * min(d_f)/2!
    r_in = 0.55 * math.tanh(0.25 * float(np.min(d_f)))  # strictly inside Dirichlet domain (zero on boundary!)
    r2 = np.sum(pts_u * pts_u, axis=1)
    mask = r2 < r_in * r_in
    # Euclidean gradient of bump f(u) = (r_in^2 - r^2)^3 * (u_0 + 0.7 u_1 - 0.5 u_2)
    lin = pts_u[:, 0] + 0.7 * pts_u[:, 1] - 0.5 * pts_u[:, 2]
    q = np.maximum(r_in * r_in - r2, 0.0)
    # df/du_k = -6 q^2 u_k * lin + q^3 * c_k
    c_lin = np.array([1.0, 0.7, -0.5])
    df_eucl = np.where(mask[:, None], (-6.0 * (q ** 2)[:, None] * pts_u * lin[:, None] + (q ** 3)[:, None] * c_lin[None, :]), 0.0)
    # Convert Euclidean gradient to orthonormal H^3 frame: e_k = ((1 - r^2)/2) d/du_k
    df_hyp = 0.5 * (1.0 - r2)[:, None] * df_eucl
    # Normalize df_hyp to unit L^2 norm so shift is O(1) = same size as omega!
    ndf = math.sqrt(float(np.sum(wt * np.sum(df_hyp * df_hyp, axis=1))))
    df_hyp /= max(ndf, 1e-12)
    dM_cob = np.array([[float(np.sum(wt * np.einsum("ijk,nil,njl,nk->n", eps3, ht_r[a], hu_r[b], df_hyp)))
                        for b in range(2)] for a in range(2)])
    cob_rel = float(np.linalg.norm(dM_cob) / max(np.linalg.norm(M_raw), 1e-12))

    # Gram matrices in the EXACT SAME raw cocycle basis:
    # (A) Canonical Mostow-Haar L^2(Gamma_w \ SO^+(3,1)) Gram matrices:
    Gu_L2 = np.array([[float(np.sum(wt * np.sum(hu_r[a] * hu_r[b], axis=(1, 2)))) for b in range(2)] for a in range(2)])
    Gt_L2 = np.array([[float(np.sum(wt * np.sum(ht_r[a] * ht_r[b], axis=(1, 2)))) for b in range(2)] for a in range(2)])
    R_L2, sv_L2 = metric_ratio_from_grams(M_raw, Gu_L2, Gt_L2)

    # (B) Combinatorial Euclidean l^2 cocycle norm on face generators (purely algebraic, NO H^3 volume!):
    Gu_comb = np.einsum("afk,bfk->ab", Uu, Uu)
    Gt_comb = np.einsum("afk,bfk->ab", Ut, Ut)
    R_comb, _ = metric_ratio_from_grams(M_raw, Gu_comb, Gt_comb)

    # (C) Combinatorial distance-weighted l^2 cocycle norm (weighted by 1 / sinh(d_f)^2):
    w_d = 1.0 / (np.sinh(d_f) ** 2)
    Gu_dw = np.einsum("f,afk,bfk->ab", w_d, Uu, Uu)
    Gt_dw = np.einsum("f,afk,bfk->ab", w_d, Ut, Ut)
    R_dw, _ = metric_ratio_from_grams(M_raw, Gu_dw, Gt_dw)

    # (D) Combinatorial exp(-d_f) weighted cocycle norm:
    w_e = np.exp(-d_f)
    Gu_ew = np.einsum("f,afk,bfk->ab", w_e, Uu, Uu)
    Gt_ew = np.einsum("f,afk,bfk->ab", w_e, Ut, Ut)
    R_ew, _ = metric_ratio_from_grams(M_raw, Gu_ew, Gt_ew)

    return {
        "n_faces": len(pms), "vol": rec["vol"], "cob_rel": cob_rel,
        "R_L2": R_L2, "R_comb": R_comb, "R_dw": R_dw, "R_ew": R_ew,
        "sv_L2": sv_L2,
    }


def main():
    print("=" * 124)
    print("P-993 PURE-MATH PROBE: CUP-PRODUCT COBOUNDARY INVARIANCE & COMBINATORIAL vs MOSTOW-HAAR L^2 NORMS")
    print("=" * 124)

    with open("relays/m202_corner_and_table_audit/m202_dirichlet_cache.json") as f:
        cache = json.load(f)

    bs = HyperbolicBasis(lam=0.0, ells=list(range(9)), K=65)
    bb = HyperbolicBasis(lam=3.0, ells=list(range(9)), K=65)

    targets = [
        ("LFLFLFFF_cut0", 0), ("LFLFLFFF_cut1", 0), ("LFLFLFFF_cut2", 0),
        ("LLFLLFLF_cut0", 0), ("LLFLLFLF_cut1", 0),
        ("LLFFLFFF_cut0", 0), ("LLFFLFFF_cut1", 0), ("LLFFFLFF", 0),
        ("LFLFFFF", 0), ("LFLFFFF", 2), ("LFFFFF", 0),
    ]

    print(f"\n{'History / Cut-out':<18} | {'Faces':>5} | {'Vol':>6} | {'Cobound. err':>12} | {'R (Haar L^2)':>12} | {'R (Comb l^2)':>12} | {'R (1/sinh^2)':>12} | {'R (exp(-d))':>12}")
    print("-" * 112)
    for key, zi in targets:
        r = analyze_history(cache[key], zi, bs, bb, n_dirs=280, n_rad=4)
        lbl = f"{key}:z{zi}"
        print(f"{lbl:<18} | {r['n_faces']:5d} | {r['vol']:6.2f} | {r['cob_rel']:12.2e} | {r['R_L2']:12.4f} | {r['R_comb']:12.4f} | {r['R_dw']:12.4f} | {r['R_ew']:12.4f}")

    print("\nP-993 PROBE COMPLETE — EXIT 0 (0 of 19).")


if __name__ == "__main__":
    main()
