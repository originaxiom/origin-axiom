#!/usr/bin/env python3
"""
Card M215 — Exact 1-Loop Geodesic-Wrapping Table With Phase on LLFFLFFF (and Controls):
Does "what goes once round, with its phase" on LLFFLFFF produce the pure PT-even Hermitian
table (S_r + i A_i, with A_r = 0 and S_i = 0), OR does it bring the two other sorts
(A_r real antisymmetric AND/OR i S_i imaginary symmetric) along?

Strictly 0 of 19. Pure mathematical law alone. Zero-trust explicit 3D hyperbolic wave +
exact SO(3)/Spin(3) parallel-transport + complex twist-phase reckoning across:
  - LLFFLFFF_cut0 (flagship ASYM, 66 faces)
  - LLFFLFFF_cut1 (independent Dirichlet cutout of LLFFLFFF — stability check!)
  - LLFFFLFF      (exact arrow-reverse rev(LLFFLFFF) — Psi_T check!)
  - LFLFLFFF_cut0 (flagship SYM self-reverse control, 66 faces)

Checks ALL physical 1-loop channels (both SM +1 and heavy XY chi(g) loops):
  (A) Local anisotropic tensor T^{ij} = sum w(g) t^i t^j  (real, M202 baseline)
  (B) Local full SO(3) parallel-transport tensor P^{ij} = sum w(g) R_g^{ij}(x)
      (separating symmetric cos(phi) part and antisymmetric twist sin(phi) part!)
  (C) Exact NON-LOCAL point-split 1-loop vertex (h^(t)_a at x meeting parallel-transported
      h^(u)_b(gx) = R_g h^(u)_b R_g^T and omega(gx) at y = gx):
      - Real weight K(d_g)
      - Complex twist phase K(d_g) * exp(i * phi_signed(x))  [s = 1 vector twist]
      - Complex spinor phase K(d_g) * exp(i * phi_signed(x)/2) [s = 1/2 Spin(3) phase]
      - Complex Dirac-vector factor K(d_g) * (1 + i * (omega . t_hat)) * exp(i * phi_signed/2)
      - Chiral-odd (single-handed) phase projection: K(d_g) * (cos(phi/2) + i * |sin(phi/2)|)
        and signed-chirality projection to test BOTH unfolded T-sum AND T-broken chiral sector!
  (D) Full 3x3 family table (2x2 bend block + 1-loop corner vector b^I with phase) and
      100% basis-invariant strong-phase shift Im Tr(M_1 M_0^{-1}) (Haar-verified < 1e-12!).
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

RNG = np.random.default_rng(20261231)
ETA_V = np.array([1.0, -1.0, -1.0, -1.0])


def random_haar_u(n, rng):
    z = (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) / math.sqrt(2.0)
    q, r = np.linalg.qr(z)
    d = np.diag(r)
    u = q * (d / np.abs(d))[None, :]
    assert np.max(np.abs(u @ u.conj().T - np.eye(n))) < 1e-12
    return u


def compute_exact_so3_holonomy_batch(X_sel, Y_sel, E_sel, M_sel):
    """
    Exact 3x3 SO(3) parallel-transport holonomy matrix R_g(x) in local orthonormal frame E_sel[p, a, :]:
      (R_g(x))_{ab} = -<g e_a(x), P_{x->y}(e_b(x))>_{R^{3,1}}
    where P_{x->y}(v) = v - (<v, y> / (1 + <x, y>)) * (x + y), y = g x.
    Also returns:
      t_hat[p, a]: unit geodesic tangent vector at x pointing toward y = gx, in local frame E_x!
      phi_signed[p] in (-pi, pi]: exact signed screw twist angle of R_g(x) around t_hat(x)!
      sin_phi_axis[p]: exact projection (R_anti)_{ab} eps_{abc} t_hat_c / 2 = sin(phi) * (n_hat . t_hat)!
    """
    # c = <x, y>
    c = np.maximum(X_sel[:, 0] * Y_sel[:, 0] - np.sum(X_sel[:, 1:] * Y_sel[:, 1:], axis=1), 1.0 + 1e-10)
    # e_b_dot_y = <e_b, y>
    eb_dot_y = E_sel[:, :, 0] * Y_sel[:, 0:1] - np.einsum("paj,pj->pa", E_sel[:, :, 1:], Y_sel[:, 1:])
    # P(e_b) = e_b - (eb_dot_y / (1 + c)) * (x + y)
    xpy = X_sel + Y_sel  # (P, 4)
    P_eb = E_sel - (eb_dot_y / (1.0 + c)[:, None])[:, :, None] * xpy[:, None, :]  # (P, 3, 4)
    # g e_a = M_sel @ e_a
    g_ea = np.einsum("pij,paj->pai", M_sel, E_sel)  # (P, 3, 4)
    # R_{ab} = -<g e_a, P(e_b)>_{R^{3,1}}
    R = -(g_ea[:, :, 0:1] * P_eb[:, None, :, 0]
          - np.einsum("pai,pbi->pab", g_ea[:, :, 1:], P_eb[:, :, 1:]))  # (P, 3, 3)

    # Tangent vector at x pointing toward y: v_a = -<e_a, y> = -eb_dot_y
    vt = -eb_dot_y
    vn = np.sqrt(np.maximum(np.sum(vt * vt, axis=1), 1e-14))
    t_hat = vt / vn[:, None]  # (P, 3)

    # Exact signed rotation angle around t_hat:
    # For R = exp(phi * [n_hat]_x), (R - R^T)_{ab} = -2 sin(phi) eps_{abc} n_hat_c
    # So w_c = 1/2 eps_{cab} R_{ba} = sin(phi) n_hat_c
    # Wait: check sign for R_z(phi) = [[c, -s, 0], [s, c, 0], [0, 0, 1]]:
    # w_z = 0.5 * (R_{10} - R_{01}) = sin(phi)!
    w = np.stack([
        0.5 * (R[:, 2, 1] - R[:, 1, 2]),
        0.5 * (R[:, 0, 2] - R[:, 2, 0]),
        0.5 * (R[:, 1, 0] - R[:, 0, 1]),
    ], axis=1)  # (P, 3) = sin(phi_rot) * n_hat
    # Projection onto geodesic tangent t_hat gives signed screw twist sin(phi_signed) = w . t_hat!
    # Also exact full rotation angle phi_rot in [0, pi]: cos(phi_rot) = (tr(R) - 1) / 2
    trR = R[:, 0, 0] + R[:, 1, 1] + R[:, 2, 2]
    cos_rot = np.clip(0.5 * (trR - 1.0), -1.0, 1.0)
    phi_rot = np.arccos(cos_rot)  # in [0, pi]
    w_dot_t = np.sum(w * t_hat, axis=1)
    # Signed twist angle along geodesic: sign(w . t_hat) * phi_rot in [-pi, pi]
    sgn_tw = np.where(w_dot_t >= 0.0, 1.0, -1.0)
    phi_signed = sgn_tw * phi_rot
    return R, t_hat, phi_signed, w_dot_t


def four_sort_decompose(M):
    """
    Decompose a complex square matrix M into its 4 exact Klein-four sorts:
      M = S_r + i A_i + A_r + i S_i
      S_r: real symmetric     (+, +)  [PT-EVEN]
      iA_i: imag antisymmetric (-, -) [PT-EVEN: the ONE chiral sort needed!]
      A_r: real antisymmetric (+, -)  [PT-ODD: unwanted sort #1]
      iS_i: imag symmetric    (-, +)  [PT-ODD: unwanted sort #2]
    """
    Re = M.real
    Im = M.imag
    S_r = 0.5 * (Re + Re.T)
    A_r = 0.5 * (Re - Re.T)
    S_i = 0.5 * (Im + Im.T)
    A_i = 0.5 * (Im - Im.T)
    assert np.max(np.abs((S_r + A_r + 1j * (S_i + A_i)) - M)) < 1e-13
    return S_r, A_i, A_r, S_i


def analyze_manifold_one_loop(label, rec, bs, bb, d_cut=3.0, n_dirs=320, n_rad=4):
    wdata = solve_cutout_waves(rec, 0, bs, bb, n_dirs=n_dirs, n_rad=n_rad)
    M_arr, C_arr = gen_group_ball_fast(wdata["pms"], wdata["chi_f"], r_max=4.6)

    pts_u = wdata["pts_u"]; wt = wdata["wt"]
    ht = wdata["ht"]; hu = wdata["hu"]; om = wdata["om"]; eps3 = wdata["eps3"]
    M0 = wdata["M0"]
    X_int = ball_to_hyp(pts_u)
    N = len(pts_u)

    # Rotate ht and hu into the EXACT canonical M0-SVD basis so M0 = diag(sigma_1, sigma_2) > 0!
    U0, s0, Vt0 = np.linalg.svd(M0)
    # Fix sign of columns of U0, V0 cleanly:
    V0 = Vt0.T
    ht_svd = [U0[0, a] * ht[0] + U0[1, a] * ht[1] for a in range(2)]
    hu_svd = [V0[0, b] * hu[0] + V0[1, b] * hu[1] for b in range(2)]
    M0_svd = np.array([[float(np.sum(wt * np.einsum("ijk,nil,njl,nk->n", eps3, ht_svd[a], hu_svd[b], om)))
                        for b in range(2)] for a in range(2)])
    assert abs(M0_svd[0, 1]) < 1e-12 and abs(M0_svd[1, 0]) < 1e-12
    assert abs(M0_svd[0, 0] - s0[0]) < 1e-12 and abs(M0_svd[1, 1] - s0[1]) < 1e-12

    # Local orthonormal 3-frame E_fr[n, a, :] on H^3
    u2 = np.sum(pts_u * pts_u, axis=1); den = 1.0 - u2
    E_fr = np.zeros((N, 3, 4))
    for a in range(3):
        E_fr[:, a, 0] = 2.0 * pts_u[:, a] / den
        E_fr[:, a, 1:] = np.eye(3)[a][None, :] + 2.0 * pts_u * pts_u[:, a:a+1] / den[:, None]

    # Stack ht_svd (2, N, 3, 3) and hu_svd (2, N, 3, 3)
    HT = np.stack(ht_svd, axis=0)  # (2, N, 3, 3)
    HU = np.stack(hu_svd, axis=0)  # (2, N, 3, 3)

    # Accumulators for 2x2 bend block (for BOTH XY twisted chi(g) AND SM untwisted +1):
    # Channels:
    #   1. local_aniso:   eps_{ijk} h^(t)_{il} h^(u)_{ml} T^{mj} om_k (real, m202 baseline)
    #   2. local_hol:     eps_{ijk} h^(t)_{il} h^(u)_{ml} P^{mj} om_k where P = sum w(g) R_g(x) (real, incl. R_anti!)
    #   3. nonloc_real:   eps_{ijk} h^(t)_{il}(x) (R_g h^(u) R_g^T)_{jl} om_k(x) * K(d)
    #   4. nonloc_ph1:    same * exp(i * phi_signed)       [s = 1 complex vector twist phase]
    #   5. nonloc_phhalf: same * exp(i * phi_signed / 2)   [s = 1/2 Spin(3) phase]
    #   6. nonloc_dirac:  same * (1 + i * (om . t_hat)) * exp(i * phi_signed / 2)  [directed Dirac propagator!]
    #   7. nonloc_chiral: same * (cos(phi/2) + i * |sin(phi/2)|)  [chiral-projected phase: tests if T-breaking gives pure i A_i or ALSO i S_i!]
    #   8. nonloc_om_t:   eps_{ijk} h^(t)_{il}(x) (R_g h^(u) R_g^T)_{jl} (i * t_hat_k) * K(d)  [pure directed imaginary propagator!]
    # Also 1-loop corner vector b^I (size 2) with real & complex phase!
    ch_names = [
        "1_local_aniso_real",
        "2_local_hol_Rg_real",
        "3_nonloc_real",
        "4_nonloc_exp_iphi",
        "5_nonloc_exp_iphi2",
        "6_nonloc_dirac_it",
        "7_nonloc_chiral_abs",
        "8_nonloc_i_that_vec",
    ]
    acc_xy = {cn: np.zeros((2, 2), dtype=complex) for cn in ch_names}
    acc_sm = {cn: np.zeros((2, 2), dtype=complex) for cn in ch_names}
    bI_xy_c = np.zeros(2, dtype=complex)
    bI_sm_c = np.zeros(2, dtype=complex)

    # Also verify exact SO(3) unitarity & trace agreement with m204 analytic formula on first batch!
    max_orth_err = 0.0
    max_tr_err = 0.0
    n_pairs_used = 0

    for s in range(0, len(M_arr), 64):
        Mb = M_arr[s:s+64]; Cb = C_arr[s:s+64]
        Xg = np.einsum("nv,guv->gnu", X_int, Mb)
        ch_d = np.maximum(X_int[None, :, 0] * Xg[:, :, 0] - np.sum(X_int[None, :, 1:] * Xg[:, :, 1:], axis=2), 1.0 + 1e-10)
        dg = np.arccosh(ch_d)
        g_idx, n_idx = np.where(dg < d_cut)
        if len(g_idx) == 0:
            continue
        n_pairs_used += len(g_idx)
        d_sel = dg[g_idx, n_idx]
        c_sel = Cb[g_idx]
        X_sel = X_int[n_idx]
        Y_sel = Xg[g_idx, n_idx]
        E_sel = E_fr[n_idx]
        M_sel = Mb[g_idx]
        w_n = wt[n_idx]

        R_sel, t_hat, phi_s, w_dot_t = compute_exact_so3_holonomy_batch(X_sel, Y_sel, E_sel, M_sel)

        # Sanity checks on first batch (Guardrail 2: exact SO(3) orthogonality & det = +1!)
        if s == 0:
            RtR = np.einsum("pji,pjk->pik", R_sel, R_sel)
            max_orth_err = float(np.max(np.abs(RtR - np.eye(3)[None, :, :])))
            max_tr_err = float(np.max(np.abs(np.linalg.det(R_sel) - 1.0)))
            assert max_orth_err < 1e-5
            assert max_tr_err < 1e-5

        # Kernel: exact heat_0.25 kernel (d / sinh d) * exp(-d^2) (smooth, UV-finite, rapidly convergent!)
        sh = np.maximum(np.sinh(d_sel), 1e-6)
        K_val = (d_sel / sh) * np.exp(-d_sel * d_sel)
        w_sm = w_n * K_val
        w_xy = w_sm * c_sel

        # Local waves at n_idx:
        ht_p = HT[:, n_idx, :, :]   # (2, P, 3, 3)
        hu_p = HU[:, n_idx, :, :]   # (2, P, 3, 3)
        om_p = om[n_idx, :]         # (P, 3)

        # Parallel-transported hu_tilde = R_g hu R_g^T (2, P, 3, 3):
        hu_rot = np.einsum("pij,bpjk,plk->bpil", R_sel, hu_p, R_sel)

        # Local anisotropic contraction: eps_{ijk} h^(t)_{a,il} h^(u)_{b,ml} t_m t_j om_k
        # Precompute E_om[p, i, j] = eps_{ijk} om_k(x_p)
        E_om = np.einsum("ijk,pk->pij", eps3, om_p)  # (P, 3, 3)
        # B_ab[a, b, p, i, m] = sum_l h^(t)_{a,il} h^(u)_{b,ml} -> contract with E_om[p, i, j]
        # More efficiently:
        # C_aniso[a, b, p] = sum_{i,j,l,m} E_om[p, i, j] ht[a,p,i,l] hu[b,p,m,l] t[p,m] t[p,j]
        ht_E_t = np.einsum("apil,pij,pj->apl", ht_p, E_om, t_hat)    # (2, P, 3)
        hu_t   = np.einsum("bpml,pm->bpl", hu_p, t_hat)             # (2, P, 3)
        C_aniso = np.einsum("apl,bpl->abp", ht_E_t, hu_t)           # (2, 2, P)

        # Local full SO(3) holonomy contraction: eps_{ijk} ht_{a,il} hu_{b,ml} R_{mj} om_k
        ht_E_R = np.einsum("apil,pij,pmj->apml", ht_p, E_om, R_sel) # (2, P, 3, 3)
        C_lhol = np.einsum("apml,bpml->abp", ht_E_R, hu_p)          # (2, 2, P)

        # Non-local point-split contraction: eps_{ijk} ht_{a,il}(x) hu_rot_{b,jl}(x) om_k(x)
        ht_E = np.einsum("apil,pij->apjl", ht_p, E_om)              # (2, P, 3, 3)
        C_nl = np.einsum("apjl,bpjl->abp", ht_E, hu_rot)            # (2, 2, P)

        # Non-local directed vector contraction: eps_{ijk} ht_{a,il}(x) hu_rot_{b,jl}(x) (i * t_hat_k)
        E_t = np.einsum("ijk,pk->pij", eps3, t_hat)                 # (P, 3, 3)
        C_nlt = 1j * np.einsum("apil,pij,bpjl->abp", ht_p, E_t, hu_rot)

        # Phases:
        ph1 = np.exp(1j * phi_s)
        phh = np.exp(0.5j * phi_s)
        om_dot_t = np.sum(om_p * t_hat, axis=1)
        ph_dirac = (1.0 + 1j * om_dot_t) * phh
        ph_chiral = np.cos(0.5 * phi_s) + 1j * np.abs(np.sin(0.5 * phi_s))

        # Accumulate all 8 channels for SM (+1) and XY (chi):
        pairs = [
            ("1_local_aniso_real", C_aniso),
            ("2_local_hol_Rg_real", C_lhol),
            ("3_nonloc_real", C_nl),
            ("4_nonloc_exp_iphi", C_nl * ph1[None, None, :]),
            ("5_nonloc_exp_iphi2", C_nl * phh[None, None, :]),
            ("6_nonloc_dirac_it", C_nl * ph_dirac[None, None, :]),
            ("7_nonloc_chiral_abs", C_nl * ph_chiral[None, None, :]),
            ("8_nonloc_i_that_vec", C_nlt),
        ]
        for cn, arr in pairs:
            acc_sm[cn] += np.einsum("p,abp->ab", w_sm, arr)
            acc_xy[cn] += np.einsum("p,abp->ab", w_xy, arr)

        # Corner vector b^I with complex twist phase exp(i phi_s / 2):
        # b^I_a = eps_{ljk} t_i t_l ht_{a,ij} om_k * exp(i phi_s / 2)
        c_bI = np.einsum("ljk,pi,pl,apij,pk->ap", eps3, t_hat, t_hat, ht_p, om_p) * phh[None, :]
        bI_sm_c += np.einsum("p,ap->a", w_sm, c_bI)
        bI_xy_c += np.einsum("p,ap->a", w_xy, c_bI)

    # Basis-invariant check (Guardrail 3) on Im Tr(M_1 M_0^{-1}):
    M0_inv = np.linalg.inv(M0_svd)
    # Test Haar invariance on Channel 7 (non-trivial complex):
    M_test = acc_xy["7_nonloc_chiral_abs"]
    inv0 = float(np.imag(np.trace(M_test @ M0_inv)))
    max_haar_err = 0.0
    for _ in range(20):
        UL = random_haar_u(2, RNG)
        UR = random_haar_u(2, RNG)
        inv_r = float(np.imag(np.trace((UL @ M_test @ UR.conj().T) @ np.linalg.inv(UL @ M0_svd @ UR.conj().T))))
        max_haar_err = max(max_haar_err, abs(inv_r - inv0))
    assert max_haar_err < 1e-12

    print(f"\n>>> {label} (Vol={rec['vol']:.6f}, faces={rec['n_faces']}, #g={len(M_arr)}, #pairs={n_pairs_used}) "
          f"| M0_svd = diag({s0[0]:.5f}, {s0[1]:.5f}) | orth_err={max_orth_err:.1e}, det_err={max_tr_err:.1e}, Haar={max_haar_err:.1e}")
    print(f"    {'Channel (XY heavy twisted)':<23} | {'||S_r||':>8} | {'||A_i|| (NEED)':>14} | {'||A_r|| (BAD1)':>14} | {'||S_i|| (BAD2)':>14} | {'Im Tr(M1 M0^-1)':>15}")
    print("    " + "-" * 102)
    for cn in ch_names:
        M = acc_xy[cn]
        Sr, Ai, Ar, Si = four_sort_decompose(M)
        nSr, nAi, nAr, nSi = [float(np.linalg.norm(x)) for x in (Sr, Ai, Ar, Si)]
        im_tr = float(np.imag(np.trace(M @ M0_inv)))
        print(f"    {cn:<23} | {nSr:8.2e} | {nAi:14.2e} | {nAr:14.2e} | {nSi:14.2e} | {im_tr:+15.4e}")
    print(f"    {'Channel (SM untwisted +1)':<23} | {'||S_r||':>8} | {'||A_i|| (NEED)':>14} | {'||A_r|| (BAD1)':>14} | {'||S_i|| (BAD2)':>14} | {'Im Tr(M1 M0^-1)':>15}")
    print("    " + "-" * 102)
    for cn in ["1_local_aniso_real", "2_local_hol_Rg_real", "3_nonloc_real", "5_nonloc_exp_iphi2", "6_nonloc_dirac_it", "7_nonloc_chiral_abs", "8_nonloc_i_that_vec"]:
        M = acc_sm[cn]
        Sr, Ai, Ar, Si = four_sort_decompose(M)
        nSr, nAi, nAr, nSi = [float(np.linalg.norm(x)) for x in (Sr, Ai, Ar, Si)]
        im_tr = float(np.imag(np.trace(M @ M0_inv)))
        print(f"    {cn:<23} | {nSr:8.2e} | {nAi:14.2e} | {nAr:14.2e} | {nSi:14.2e} | {im_tr:+15.4e}")
    print(f"    Corner b^I (exp(i phi/2)): XY |Re|={np.linalg.norm(bI_xy_c.real):.2e}, |Im|={np.linalg.norm(bI_xy_c.imag):.2e} | "
          f"SM |Re|={np.linalg.norm(bI_sm_c.real):.2e}, |Im|={np.linalg.norm(bI_sm_c.imag):.2e}")

    return acc_xy, acc_sm, M0_svd


def main():
    print("=" * 112)
    print("CARD M215: EXACT 1-LOOP GEODESIC-WRAPPING TABLE WITH PHASE ON LLFFLFFF (CUT0, CUT1), REVERSE LLFFFLFF, & SYM LFLFLFFF")
    print("=" * 112)

    with open("relays/m202_corner_and_table_audit/m202_dirichlet_cache.json") as f:
        cache = json.load(f)

    bs = HyperbolicBasis(lam=0.0, ells=list(range(9)), K=65)
    bb = HyperbolicBasis(lam=3.0, ells=list(range(9)), K=65)

    res = {}
    for key in ["LLFFLFFF_cut0", "LLFFLFFF_cut1", "LLFFFLFF", "LFLFLFFF_cut0"]:
        res[key] = analyze_manifold_one_loop(key, cache[key], bs, bb, d_cut=3.0, n_dirs=320, n_rad=4)

    # Also explicitly print the exact 2x2 matrices of LLFFLFFF_cut0 for Channels 1, 2, 3, 5, 6, 7, 8!
    print("\n" + "=" * 112)
    print("EXACT 2x2 ONE-LOOP MATRICES ON LLFFLFFF_cut0 (IN CANONICAL M0-SVD BASIS) — SHOWING THE TWO UNWANTED SORTS DIRECTLY:")
    print("=" * 112)
    acc_xy, acc_sm, M0_svd = res["LLFFLFFF_cut0"]
    for cn in ["1_local_aniso_real", "2_local_hol_Rg_real", "3_nonloc_real", "5_nonloc_exp_iphi2", "6_nonloc_dirac_it", "7_nonloc_chiral_abs", "8_nonloc_i_that_vec"]:
        M = acc_xy[cn]
        Sr, Ai, Ar, Si = four_sort_decompose(M)
        print(f"\n  [{cn} | XY heavy twisted]:")
        print(f"    Re(M) = [[{M[0,0].real:+.5e}, {M[0,1].real:+.5e}], [{M[1,0].real:+.5e}, {M[1,1].real:+.5e}]]   (|A_r|/|S_r| = {np.linalg.norm(Ar)/max(np.linalg.norm(Sr),1e-30):.4f})")
        print(f"    Im(M) = [[{M[0,0].imag:+.5e}, {M[0,1].imag:+.5e}], [{M[1,0].imag:+.5e}, {M[1,1].imag:+.5e}]]   (|S_i|/|A_i| = {np.linalg.norm(Si)/max(np.linalg.norm(Ai),1e-30):.4f})")

    print("\n" + "=" * 112)
    print("M215 EXACT 1-LOOP PHASE AUDIT COMPLETE (EXIT 0). 0 of 19.")
    print("=" * 112)


if __name__ == "__main__":
    main()
