#!/usr/bin/env python3
"""Deterministic Room-2 producer for Wall 4 (Unifying Front A + Front C):
Non-abelian finite-index unitary twists (S_3 p=2, A_4 p=3 [Front A Weyl orbit],
A_5 p=5) of the {L, P} Mayer transfer operator on the critical line Re(s) = 1/2,
plus continuous SU(3)^2 // SU(3) chiral-layer {L, R} Nielsen dynamics across
Delta_w6 = i c, c in [0, 3*sqrt(3)].

Zero measured values; zero comparison with nature; 0 of 19.
"""

import json
import math
from pathlib import Path
import mpmath as mp
import numpy as np

mp.mp.dps = 20
PI = math.pi
THREE_SQRT3 = 3.0 * math.sqrt(3.0)


def build_pgl2_fq_std_rep(p):
    """Exact p-dim irreducible orthogonal rep of PGL(2, F_p) on P^1(F_p) minus trivial line."""
    dim = p + 1
    inf_idx = p
    p_t = np.zeros((dim, dim), dtype=np.float64)
    p_j = np.zeros((dim, dim), dtype=np.float64)
    p_s = np.zeros((dim, dim), dtype=np.float64)
    for x in range(dim):
        tx = inf_idx if x == inf_idx else (x + 1) % p
        p_t[tx, x] = 1.0
        jx = inf_idx if x == 0 else (0 if x == inf_idx else pow(x, p - 2, p))
        p_j[jx, x] = 1.0
        sx = inf_idx if x == 0 else (0 if x == inf_idx else (-pow(x, p - 2, p)) % p)
        p_s[sx, x] = 1.0
    q_mat = np.zeros((dim, p), dtype=np.float64)
    for k in range(p):
        q_mat[: k + 1, k] = 1.0
        q_mat[k + 1, k] = -float(k + 1)
        q_mat[:, k] /= np.linalg.norm(q_mat[:, k])
    return q_mat.T @ p_t @ q_mat, q_mat.T @ p_j @ q_mat, q_mat.T @ p_s @ q_mat


def group_closure_stats(gens, tol=1e-8, max_sz=200):
    d = gens[0].shape[0]
    elems = [np.eye(d, dtype=np.float64)]
    queue = [elems[0]]
    while queue and len(elems) < max_sz:
        g = queue.pop()
        for h in gens:
            gh = g @ h
            if not any(np.allclose(gh, e, atol=tol) for e in elems):
                elems.append(gh)
                queue.append(gh)
    chi2 = sum(float(np.trace(g)) ** 2 for g in elems) / float(len(elems))
    return int(len(elems)), chi2


def build_mayer_periodic_mp(s, n_ord, p, rho_t, rho_j):
    """Exact Mayer transfer matrix in Taylor basis around z0 = 1 via mpmath Hurwitz zeta."""
    d = rho_t.shape[0]
    s_mp = mp.mpc(s)
    p_mp = mp.mpf(p)
    g_list = []
    t_inv = rho_t.T
    cur = np.eye(d, dtype=np.float64)
    for _ in range(p):
        cur = cur @ t_inv
        g_list.append(cur @ rho_j)

    max_t = 2 * n_ord - 2
    z_blocks = np.zeros((max_t + 1, d, d), dtype=np.complex128)
    for r in range(1, p + 1):
        shift = mp.mpf(r + 1) / p_mp
        g_r = g_list[r - 1]
        for t_idx in range(max_t + 1):
            arg = 2 * s_mp + t_idx
            val = complex(mp.power(p_mp, -arg) * mp.zeta(arg, shift))
            z_blocks[t_idx] += val * g_r

    binom = np.zeros((n_ord, n_ord), dtype=np.float64)
    for k in range(n_ord):
        binom[k, 0] = 1.0
        for m in range(1, k + 1):
            binom[k, m] = binom[k - 1, m - 1] + binom[k - 1, m]

    two_s = complex(2.0 * s)
    c_mat = np.zeros((n_ord, n_ord), dtype=np.complex128)
    for m in range(n_ord):
        c_mat[0, m] = 1.0
        for j in range(1, n_ord):
            c_mat[j, m] = c_mat[j - 1, m] * (-(two_s + float(m + j - 1)) / float(j))

    b_signed = np.zeros((n_ord, n_ord), dtype=np.float64)
    for k in range(n_ord):
        for m in range(k + 1):
            b_signed[m, k] = ((-1.0) ** (k - m)) * binom[k, m]

    idx_jm = np.add.outer(np.arange(n_ord), np.arange(n_ord))
    cz = c_mat[:, :, None, None] * z_blocks[idx_jm]
    blocks = np.einsum("jmab,mk->jkab", cz, b_signed)
    return blocks.transpose(0, 2, 1, 3).reshape(n_ord * d, n_ord * d)


def fredholm_pm_mp(s, n_ord, p, rho_t, rho_j):
    mat = build_mayer_periodic_mp(s, n_ord, p, rho_t, rho_j)
    eye = np.eye(mat.shape[0], dtype=np.complex128)
    return complex(np.linalg.det(eye - mat)), complex(np.linalg.det(eye + mat))


def refine_root_mp(s0, branch, n_ord, p, rho_t, rho_j):
    def eval_f(s_val):
        dm, dp = fredholm_pm_mp(s_val, n_ord, p, rho_t, rho_j)
        return dm if branch == "even" else dp

    sa, sb = complex(s0), complex(s0) + 0.004j
    fa, fb = eval_f(sa), eval_f(sb)
    for _ in range(18):
        if abs(fb - fa) < 1e-16:
            break
        sc = sb - fb * (sb - sa) / (fb - fa)
        sa, fa = sb, fb
        sb, fb = sc, eval_f(sc)
        if abs(fb) < 1e-13:
            break
    return sb, abs(fb)


def cauchy_winding_mp(x0, x1, y0, y1, nx, ny, n_ord, p, rho_t, rho_j):
    old_dps = mp.mp.dps
    mp.mp.dps = 15
    pts = []
    for k in range(nx):
        pts.append(complex(x0 + (x1 - x0) * float(k) / float(nx), y0))
    for k in range(ny):
        pts.append(complex(x1, y0 + (y1 - y0) * float(k) / float(ny)))
    for k in range(nx):
        pts.append(complex(x1 - (x1 - x0) * float(k) / float(nx), y1))
    for k in range(ny):
        pts.append(complex(x0, y1 - (y1 - y0) * float(k) / float(ny)))
    pts.append(pts[0])
    d_m, d_p = [], []
    for s_pt in pts:
        dm, dp = fredholm_pm_mp(s_pt, n_ord, p, rho_t, rho_j)
        d_m.append(dm)
        d_p.append(dp)
    mp.mp.dps = old_dps

    def calc_wind(vals):
        ang = 0.0
        max_da = 0.0
        for i in range(len(vals) - 1):
            r = vals[i + 1] / vals[i]
            da = math.atan2(r.imag, r.real)
            ang += da
            max_da = max(max_da, abs(da))
        return ang / (2.0 * PI), max_da

    wm, sm = calc_wind(d_m)
    wp, sp = calc_wind(d_p)
    return wm, sm, wp, sp


def haar_su3(rng):
    z = (rng.standard_normal((3, 3)) + 1j * rng.standard_normal((3, 3))) / math.sqrt(2.0)
    q, r = np.linalg.qr(z)
    dg = np.diag(r)
    q = q * (dg / np.abs(dg))[None, :]
    det = np.linalg.det(q)
    return q * (det ** (-1.0 / 3.0))


def project_su3(mat):
    u_m, _, vt_m = np.linalg.svd(mat)
    q_m = u_m @ vt_m
    return q_m * (np.linalg.det(q_m) ** (-1.0 / 3.0))


def delta_w6_su3(a_mat, b_mat):
    """Return -Im(Delta_{w_6}(A, B)) = Im(Delta_{w_6}(B, A)) = 2 Im(tr(A B A^H B^H)) on SU(3)."""
    comm = a_mat @ b_mat @ a_mat.conj().T @ b_mat.conj().T
    return 2.0 * float(np.imag(np.trace(comm)))


def mezzadri_haar_unitary(n, rng):
    z = (rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))) / math.sqrt(2.0)
    q, r = np.linalg.qr(z)
    dg = np.diag(r)
    return q * (dg / np.abs(dg))[None, :]


def main():
    out = {}

    # ------------------------------------------------------------------
    # 1. Whole-family non-abelian finite-index unitary twists: p = 2, 3, 5
    # ------------------------------------------------------------------
    rep_rows = []
    reps = {}
    for p, label in [(2, "S_3 (dim 2, p=2)"), (3, "A_4 (dim 3, p=3)"), (5, "A_5 (dim 5, p=5)")]:
        rho_t, rho_j, rho_s = build_pgl2_fq_std_rep(p)
        reps[p] = (rho_t, rho_j, rho_s)
        ord_psl, chi2_psl = group_closure_stats([rho_t, rho_s])
        ord_pgl, chi2_pgl = group_closure_stats([rho_t, rho_j, rho_s])
        # s = 1 Perron-Frobenius mixing spectrum
        n_s1 = 24 if p <= 3 else 20
        m_s1 = build_mayer_periodic_mp(1.0, n_s1, p, rho_t, rho_j)
        evs = sorted(np.linalg.eigvals(m_s1), key=lambda z: -abs(z))
        lead = evs[0]
        rep_rows.append(
            {
                "p": p,
                "label": label,
                "dim": p,
                "psl_order": ord_psl,
                "psl_chi2_norm": chi2_psl,
                "tsj_order": ord_pgl,
                "tsj_chi2_norm": chi2_pgl,
                "s1_leading_re": float(lead.real),
                "s1_leading_im": float(abs(lead.imag)),
                "s1_leading_abs": float(abs(lead)),
                "s1_second_abs": float(abs(evs[2])) if abs(lead.imag) > 1e-6 else float(abs(evs[1])),
            }
        )
    out["nonabelian_twists_s1"] = rep_rows

    # ------------------------------------------------------------------
    # 2. Exact critical-line roots & Cauchy winding for A_4 (dim 3, p=3) and A_5 (dim 5, p=5)
    # ------------------------------------------------------------------
    t3, j3, _ = reps[3]
    a4_seeds = [
        ("odd", 4.388),
        ("even", 5.099),
        ("odd", 6.121),
        ("odd", 6.757),
    ]
    a4_roots = []
    for br, t_seed in a4_seeds:
        r26, e26 = refine_root_mp(complex(0.5, t_seed), br, 26, 3, t3, j3)
        r34, e34 = refine_root_mp(r26, br, 34, 3, t3, j3)
        a4_roots.append(
            {
                "branch": br,
                "s_N26_re": float(r26.real),
                "s_N26_im": float(r26.imag),
                "res_N26": float(e26),
                "s_N34_re": float(r34.real),
                "s_N34_im": float(r34.imag),
                "res_N34": float(e34),
                "re_minus_half_N34": abs(float(r34.real) - 0.5),
                "convergence_diff": float(abs(r34 - r26)),
                "laplacian_eigenvalue": 0.25 + float(r34.imag) ** 2,
            }
        )

    wm_off3, sm_off3, wp_off3, sp_off3 = cauchy_winding_mp(0.55, 1.05, 0.1, 7.5, 6, 30, 18, 3, t3, j3)
    wm_on3, sm_on3, wp_on3, sp_on3 = cauchy_winding_mp(0.45, 0.55, 0.1, 7.5, 5, 48, 18, 3, t3, j3)

    t5, j5, _ = reps[5]
    a5_seeds = [
        ("odd", 3.028),
        ("odd", 4.103),
        ("even", 4.132),
        ("odd", 4.897),
        ("even", 5.436),
    ]
    a5_roots = []
    for br, t_seed in a5_seeds:
        r22, e22 = refine_root_mp(complex(0.5, t_seed), br, 22, 5, t5, j5)
        r28, e28 = refine_root_mp(r22, br, 28, 5, t5, j5)
        a5_roots.append(
            {
                "branch": br,
                "s_N22_re": float(r22.real),
                "s_N22_im": float(r22.imag),
                "res_N22": float(e22),
                "s_N28_re": float(r28.real),
                "s_N28_im": float(r28.imag),
                "res_N28": float(e28),
                "re_minus_half_N28": abs(float(r28.real) - 0.5),
                "convergence_diff": float(abs(r28 - r22)),
                "laplacian_eigenvalue": 0.25 + float(r28.imag) ** 2,
            }
        )

    wm_off5, sm_off5, wp_off5, sp_off5 = cauchy_winding_mp(0.55, 1.05, 0.1, 5.5, 5, 26, 16, 5, t5, j5)

    out["a4_critical_line"] = {
        "roots": a4_roots,
        "offline_box": [0.55, 1.05, 0.1, 7.5],
        "offline_wind_even": wm_off3,
        "offline_wind_odd": wp_off3,
        "offline_max_step_even": sm_off3,
        "offline_max_step_odd": sp_off3,
        "critical_strip_box": [0.45, 0.55, 0.1, 7.5],
        "critical_wind_even": wm_on3,
        "critical_wind_odd": wp_on3,
        "critical_max_step_even": sm_on3,
        "critical_max_step_odd": sp_on3,
    }
    out["a5_critical_line"] = {
        "roots": a5_roots,
        "offline_box": [0.55, 1.05, 0.1, 5.5],
        "offline_wind_even": wm_off5,
        "offline_wind_odd": wp_off5,
        "offline_max_step_even": sm_off5,
        "offline_max_step_odd": sp_off5,
    }

    # ------------------------------------------------------------------
    # 3. Continuous SU(3)^2 // SU(3) chiral-layer {L, R} Nielsen dynamics
    # ------------------------------------------------------------------
    s_shift = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], dtype=np.complex128)
    slice_rows = []
    for frac in [0.0, 0.25, 0.50, 0.75, 0.90, 0.99, 1.0]:
        th = frac * (2.0 * PI / 3.0)
        a_m = np.diag([1.0, np.exp(1j * th), np.exp(-1j * th)]).astype(np.complex128)
        b_m = s_shift.copy()
        c0 = delta_w6_su3(a_m, b_m)
        rng_s = np.random.default_rng(4200 + int(round(frac * 1000)))
        tr2_list = []
        max_dr = 0.0
        for _ in range(1500):
            if rng_s.random() < 0.5:
                a_m = project_su3(a_m @ b_m)
            else:
                b_m = project_su3(b_m @ a_m)
            cn = delta_w6_su3(a_m, b_m)
            max_dr = max(max_dr, abs(abs(cn) - abs(c0)))
            tr2_list.append(abs(complex(np.trace(a_m))) ** 2)
        arr_t = np.array(tr2_list, dtype=np.float64)
        slice_rows.append(
            {
                "theta_frac_of_2pi_over_3": frac,
                "c_delta_w6": c0,
                "gap_to_3sqrt3": THREE_SQRT3 - c0,
                "max_invariance_drift": max_dr,
                "max_abs_tr_A": float(math.sqrt(float(np.max(arr_t)))),
                "mean_abs_tr_A_sq": float(np.mean(arr_t)),
            }
        )

    # Generic Haar SU(3)^2 baseline across chiral-layer bins (testing interior mixing flatness)
    rng_h = np.random.default_rng(2026122610)
    n_haar = 10000
    cs = np.empty(n_haar, dtype=np.float64)
    tr2_h = np.empty(n_haar, dtype=np.float64)
    bins = [(0.0, 1.0), (1.0, 2.0), (2.0, 3.0), (3.0, 4.0), (4.0, 5.2)]
    bin_seeds = {b: None for b in bins}
    for i in range(n_haar):
        a_h = haar_su3(rng_h)
        b_h = haar_su3(rng_h)
        c_val = abs(delta_w6_su3(a_h, b_h))
        cs[i] = c_val
        tr2_h[i] = 0.5 * (abs(complex(np.trace(a_h))) ** 2 + abs(complex(np.trace(b_h))) ** 2)
        for b in bins:
            if bin_seeds[b] is None and b[0] <= c_val < b[1]:
                bin_seeds[b] = (a_h.copy(), b_h.copy(), c_val)

    haar_bin_rows = []
    rng_walk = np.random.default_rng(2026122611)
    for lo, hi in bins:
        mask = (cs >= lo) & (cs < hi)
        a_w, b_w, c0 = bin_seeds[(lo, hi)]
        vals = []
        max_dr = 0.0
        for _ in range(1800):
            if rng_walk.random() < 0.5:
                a_w = project_su3(a_w @ b_w)
            else:
                b_w = project_su3(b_w @ a_w)
            max_dr = max(max_dr, abs(abs(delta_w6_su3(a_w, b_w)) - c0))
            vals.append(abs(complex(np.trace(a_w))) ** 2)
        v_arr = np.array(vals, dtype=np.float64)
        xc = v_arr - np.mean(v_arr)
        den = float(np.dot(xc, xc))
        ac1 = float(np.dot(xc[:-1], xc[1:]) / den) if den > 1e-12 else 0.0
        haar_bin_rows.append(
            {
                "c_lo": lo,
                "c_hi": hi,
                "haar_count": int(np.sum(mask)),
                "haar_mean_tr_sq": float(np.mean(tr2_h[mask])),
                "walk_seed_c": c0,
                "walk_max_drift": max_dr,
                "walk_mean_tr_sq": float(np.mean(v_arr)),
                "walk_var_tr_sq": float(np.var(v_arr)),
                "walk_lag1_autocorr": ac1,
            }
        )

    out["su3_chiral_layers_nielsen"] = {
        "max_bound_3sqrt3": THREE_SQRT3,
        "diagonal_shift_slice": slice_rows,
        "haar_total_samples": n_haar,
        "haar_mean_abs_delta_w6": float(np.mean(cs)),
        "haar_max_abs_delta_w6": float(np.max(cs)),
        "haar_bins": haar_bin_rows,
    }

    # ------------------------------------------------------------------
    # 4. Guardrail-3 Mezzadri Haar unitary basis-scrambling check on A_4 Mayer operator
    # ------------------------------------------------------------------
    m_a4_test = build_mayer_periodic_mp(complex(0.5, 4.388053563220), 16, 3, t3, j3)
    sv_orig = np.linalg.svd(m_a4_test, compute_uv=False)
    det_orig = complex(np.linalg.det(np.eye(m_a4_test.shape[0]) + m_a4_test))
    rng_u = np.random.default_rng(2026122612)
    min_sep = 1e9
    max_sv_diff = 0.0
    max_det_diff = 0.0
    for _ in range(10):
        u_m = mezzadri_haar_unitary(m_a4_test.shape[0], rng_u)
        m_rot = u_m @ m_a4_test @ u_m.conj().T
        min_sep = min(min_sep, float(np.linalg.norm(m_rot - m_a4_test, ord="fro")))
        sv_rot = np.linalg.svd(m_rot, compute_uv=False)
        det_rot = complex(np.linalg.det(np.eye(m_rot.shape[0]) + m_rot))
        max_sv_diff = max(max_sv_diff, float(np.max(np.abs(sv_rot - sv_orig))))
        max_det_diff = max(max_det_diff, float(abs(det_rot - det_orig)))

    out["haar_scrambling_check"] = {
        "trials": 10,
        "matrix_dim": int(m_a4_test.shape[0]),
        "min_nonscalar_frobenius_sep": min_sep,
        "max_singular_value_diff": max_sv_diff,
        "max_fredholm_det_diff": max_det_diff,
    }

    out_path = Path(__file__).resolve().parent / "wall4_results.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
