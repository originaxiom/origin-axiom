#!/usr/bin/env python3
"""T7b-clean P-885 decisive wrapper for P-649 m003 spinor control & m004 Dirac-Laplace check (Card M49-P649; 0 of 19).

1. Runs run_m49_2_m003_algebra_and_gates() from verify_m49_p642_p649.py (exact Z[omega] peripheral words,
   dual-lattice ratio 2, orientation-reversing sister map Phi_3 conjugating D_{m003, rho_1} to -D_{m003, rho_2},
   and 40-digit mpmath operator/cocycle/Ad(conj(k)) gates).
2. Directly verifies all 28 frozen column-normalized collocation matrices V(lambda) in
   m49_p649_frozen_m003.npz, m49_p649_frozen_m004_dirac.npz, and m49_p649_frozen_m004_maass.npz
   via np.linalg.svd (recomputing kernel singular values, all 4 m003 and 5 m004 Dirac and 4 m004 Maass
   eigenvalue dips, Maass multiplicities [2, 1, 2, 1], flanking singular values, barren/-lambda_1 controls,
   two-height drifts, and all 140 Dirac-Laplace gaps without word enumeration or Ford pullback), while
   checking every frozen matrix against its exact SL(2, Z[omega]) pullback witness to < 1e-13.
"""

from __future__ import annotations

import hashlib
import pathlib
import sys

import mpmath as mp
import numpy as np
import verify_m49_p642_p649 as v

EXPECTED_SHA16 = {
    "m49_p649_frozen_m003.npz": "ccf8c96b83bc9a8d",
    "m49_p649_frozen_m004_dirac.npz": "1190ce37b15b9455",
    "m49_p649_frozen_m004_maass.npz": "c7a310e39868b850",
}


def check_pullback_witness(d: np.lib.npyio.NpzFile, prefix: str) -> None:
    y_h = d[f"{prefix}_y"]
    zs = d[f"{prefix}_zs"]
    zstar = d[f"{prefix}_zstar"]
    tstar = d[f"{prefix}_tstar"]
    ks = d[f"{prefix}_ks"]
    gzw = d[f"{prefix}_gzw"]

    sq3 = np.sqrt(v.q_np(3))
    w_np = v.q_np(-1, 2) + v.NP_IMAG * (sq3 / v.NP_TWO)
    a0, a1 = gzw[:, 0, 0, 0], gzw[:, 0, 0, 1]
    b0, b1 = gzw[:, 0, 1, 0], gzw[:, 0, 1, 1]
    c0, c1 = gzw[:, 1, 0, 0], gzw[:, 1, 0, 1]
    d0, d1 = gzw[:, 1, 1, 0], gzw[:, 1, 1, 1]
    det0 = (a0 * d0 - a1 * d1) - (b0 * c0 - b1 * c1)
    det1 = (a0 * d1 + a1 * d0 - a1 * d1) - (b0 * c1 + b1 * c0 - b1 * c1)
    if not (np.all(det0 == 1) and np.all(det1 == 0)):
        raise AssertionError(f"Non-unit SL(2, Z[omega]) determinant in {prefix}")
    g_np = (gzw[..., 0] + gzw[..., 1] * w_np).astype(np.complex128)
    wv = g_np[:, 1, 0] * zs + g_np[:, 1, 1]
    den = np.abs(wv) ** 2 + (np.abs(g_np[:, 1, 0]) ** 2) * (y_h * y_h)
    tc_chk = y_h / den
    zc_chk = ((g_np[:, 0, 0] * zs + g_np[:, 0, 1]) * np.conj(wv) + g_np[:, 0, 0] * np.conj(g_np[:, 1, 0]) * (y_h * y_h)) / den
    if np.max(np.abs(tc_chk - tstar)) > v.p10_np(-12) or np.max(np.abs(zc_chk - zstar)) > v.p10_np(-12):
        raise AssertionError(f"Pullback witness mismatch in {prefix}")
    if not np.all(tstar > y_h):
        raise AssertionError(f"Pullback height not strictly above Y in {prefix}")

    rty = np.sqrt(y_h)
    rts = np.sqrt(tc_chk)
    k_errs = []
    for idx in range(len(zs)):
        sinv = np.array([[v.NP_ONE / rts[idx], -zc_chk[idx] / rts[idx]], [v.NP_ZERO, rts[idx]]], dtype=np.complex128)
        smat = np.array([[rty, zs[idx] / rty], [v.NP_ZERO, v.NP_ONE / rty]], dtype=np.complex128)
        k_chk = np.conj(sinv @ g_np[idx] @ smat)
        k_errs.append(np.max(np.abs(k_chk - ks[idx])))
    if max(k_errs) > v.p10_np(-12):
        raise AssertionError(f"Conjugated Iwasawa factor mismatch in {prefix}")


def eval_vhat_from_frozen_pullback(
    d: np.lib.npyio.NpzFile, prefix: str, lam: np.float64, lmax: np.float64, is_spin: bool
) -> np.ndarray:
    y_h = d[f"{prefix}_y"]
    mus = d[f"{prefix}_mus"]
    zs = d[f"{prefix}_zs"]
    zstar = d[f"{prefix}_zstar"]
    tstar = d[f"{prefix}_tstar"]
    ks = d[f"{prefix}_ks"]

    absmu = np.abs(mus)
    norms, nrm_idx = np.unique(np.round(absmu, 12), return_inverse=True)
    heights = np.concatenate([[y_h], tstar])
    args = v.NP_TWO * np.pi * np.outer(norms, heights)
    arg_shape = args.shape
    flat = args.ravel()
    active_idx = np.flatnonzero(flat < v.q_np(42))
    flat_act = flat[active_idx]
    h_step = v.q_np(7, 50)
    tol_exp = v.q_np(44)
    t0_b = np.arccosh((np.pi * lmax / v.NP_TWO + tol_exp) / np.min(flat))
    tmax_b = np.arccosh((np.pi * lmax / v.NP_TWO + tol_exp + t0_b / v.NP_TWO + v.NP_ONE) / np.min(flat))
    q_nodes = int(np.ceil(tmax_b / h_step)) + 1
    ts = h_step * np.arange(q_nodes, dtype=np.float64)
    wts = np.full(q_nodes, h_step, dtype=np.float64)
    wts[0] = h_step / v.NP_TWO
    exp_table = np.exp(-np.outer(flat_act, np.cosh(ts)))
    p0 = np.exp(v.NP_TWO * v.NP_IMAG * np.pi * (np.outer(zs.real, mus.real) + np.outer(zs.imag, mus.imag)))
    p1 = np.exp(v.NP_TWO * v.NP_IMAG * np.pi * (np.outer(zstar.real, mus.real) + np.outer(zstar.imag, mus.imag)))

    if is_spin:
        theta_fac = -v.NP_IMAG * np.exp(v.NP_IMAG * np.angle(mus))
        kc = (np.cosh(ts / v.NP_TWO) * np.cos(lam * ts) - v.NP_IMAG * np.sinh(ts / v.NP_TWO) * np.sin(lam * ts)) * wts
        k_act = (exp_table @ np.ascontiguousarray(kc.real)) + v.NP_IMAG * (exp_table @ np.ascontiguousarray(kc.imag))
        k_full = np.zeros(len(flat), dtype=np.complex128)
        k_full[active_idx] = k_act
        k_vals = k_full.reshape(arg_shape)
        k1y, k1s = k_vals[nrm_idx, 0], k_vals[nrm_idx, 1:]
        y32 = y_h ** v.q_np(3, 2)
        t32 = tstar ** v.q_np(3, 2)
        c1x = y32 * k1y[None, :] * p0
        c2x = y32 * (theta_fac * np.conj(k1y))[None, :] * p0
        c1s = t32[:, None] * k1s.T * p1
        c2s = t32[:, None] * (theta_fac[None, :] * np.conj(k1s.T)) * p1
        r1 = c1s - (ks[:, 0, 0][:, None] * c1x + ks[:, 0, 1][:, None] * c2x)
        r2 = c2s - (ks[:, 1, 0][:, None] * c1x + ks[:, 1, 1][:, None] * c2x)
        v_mat = np.vstack([r1, r2])
    else:
        k_full_r = np.zeros(len(flat), dtype=np.float64)
        k_full_r[active_idx] = exp_table @ (np.cos(lam * ts) * wts)
        k_vals_r = k_full_r.reshape(arg_shape)
        ky, ks_m = k_vals_r[nrm_idx, 0], k_vals_r[nrm_idx, 1:]
        v_mat = (tstar[:, None] * ks_m.T * p1) - (y_h * ky[None, :] * p0)
    cn = np.linalg.norm(v_mat, axis=0)
    cn[cn == v.NP_ZERO] = v.NP_ONE
    return v_mat / cn[None, :]


def verify_frozen_collocation_bundles(vdir: pathlib.Path) -> dict[str, object]:
    for fname, exp_sha in EXPECTED_SHA16.items():
        fpath = vdir / fname
        got_sha = hashlib.sha256(fpath.read_bytes()).hexdigest()[:16]
        if got_sha != exp_sha:
            raise AssertionError(f"SHA16 mismatch on {fname}: {got_sha} != {exp_sha}")

    d3 = np.load(vdir / "m49_p649_frozen_m003.npz")
    d4d = np.load(vdir / "m49_p649_frozen_m004_dirac.npz")
    d4m = np.load(vdir / "m49_p649_frozen_m004_maass.npz")

    for d_obj, pref in ((d3, "m3a"), (d3, "m3b"), (d4d, "s4a"), (d4d, "s4b"), (d4m, "m4a"), (d4m, "m4b")):
        check_pullback_witness(d_obj, pref)

    # 1. Direct np.linalg.svd on all 28 frozen V(lambda) matrices:
    sv0_3 = np.linalg.svd(d3["V_YA_lam0"], compute_uv=False)[-3:][::-1]
    sv0_4 = np.linalg.svd(d4d["V_YA_lam0"], compute_uv=False)[-3:][::-1]
    f_ksep = sv0_3[0] / sv0_4[1]
    if not (sv0_3[0] > v.q_np(1, 2) and sv0_4[1] < v.p10_np(-10) and sv0_4[2] > v.q_np(1, 5) and f_ksep > v.p10_np(8)):
        raise AssertionError(f"Frozen kernel separation failed: {sv0_3}, {sv0_4}")

    if np.max(np.abs(eval_vhat_from_frozen_pullback(d3, "m3a", v.NP_ZERO, v.q_np(26, 5), True) - d3["V_YA_lam0"])) > v.p10_np(-13):
        raise AssertionError("Frozen m003 lam=0 matrix does not match pullback witness")
    if np.max(np.abs(eval_vhat_from_frozen_pullback(d4d, "s4a", v.NP_ZERO, v.q_np(13, 2), True) - d4d["V_YA_lam0"])) > v.p10_np(-13):
        raise AssertionError("Frozen m004 lam=0 matrix does not match pullback witness")

    lam3_a, lam3_b = d3["lam_YA"], d3["lam_YB"]
    flank = v.q_np(1, 20)
    for i in range(4):
        va, vb = d3[f"V_YA_{i}"], d3[f"V_YB_{i}"]
        sva = np.linalg.svd(va, compute_uv=False)[-1]
        svb = np.linalg.svd(vb, compute_uv=False)[-1]
        if not (sva < v.p10_np(-7) and svb < v.p10_np(-7) and abs(lam3_a[i] - lam3_b[i]) < v.p10_np(-9)):
            raise AssertionError(f"Frozen m003 dip {i} failed: sva={sva}, svb={svb}")
        if np.max(np.abs(eval_vhat_from_frozen_pullback(d3, "m3a", lam3_a[i], v.q_np(26, 5), True) - va)) > v.p10_np(-13):
            raise AssertionError(f"Frozen m003 YA_{i} witness mismatch")
        if np.max(np.abs(eval_vhat_from_frozen_pullback(d3, "m3b", lam3_b[i], v.q_np(26, 5), True) - vb)) > v.p10_np(-13):
            raise AssertionError(f"Frozen m003 YB_{i} witness mismatch")
        sv_lo = np.linalg.svd(eval_vhat_from_frozen_pullback(d3, "m3a", lam3_a[i] - flank, v.q_np(26, 5), True), compute_uv=False)[-1]
        sv_hi = np.linalg.svd(eval_vhat_from_frozen_pullback(d3, "m3a", lam3_a[i] + flank, v.q_np(26, 5), True), compute_uv=False)[-1]
        if min(sv_lo, sv_hi) <= v.q_np(3, 100):
            raise AssertionError(f"Frozen m003 flanking check failed at {i}")

    # Planted control PC_M49_3 on (m003, rho_1): -lambda_1 and barren point 1.20 give sigma_1 > 0.40:
    sv_neg_lam1 = np.linalg.svd(eval_vhat_from_frozen_pullback(d3, "m3a", -lam3_a[0], v.q_np(26, 5), True), compute_uv=False)[-1]
    sv_barren = np.linalg.svd(eval_vhat_from_frozen_pullback(d3, "m3a", v.q_np(6, 5), v.q_np(26, 5), True), compute_uv=False)[-1]
    if not (sv_neg_lam1 > v.q_np(2, 5) and sv_barren > v.q_np(2, 5)):
        raise AssertionError("Frozen m003 chiral/barren control failed")

    lam4_a, lam4_b = d4d["lamD_YA"], d4d["lamD_YB"]
    for i in range(5):
        va, vb = d4d[f"V_D_YA_{i}"], d4d[f"V_D_YB_{i}"]
        sva = np.linalg.svd(va, compute_uv=False)[-1]
        svb = np.linalg.svd(vb, compute_uv=False)[-1]
        if not (sva < v.p10_np(-7) and svb < v.p10_np(-7) and abs(lam4_a[i] - lam4_b[i]) < v.p10_np(-9)):
            raise AssertionError(f"Frozen m004 Dirac dip {i} failed")
        if np.max(np.abs(eval_vhat_from_frozen_pullback(d4d, "s4a", lam4_a[i], v.q_np(13, 2), True) - va)) > v.p10_np(-13):
            raise AssertionError(f"Frozen m004 Dirac YA_{i} witness mismatch")
        if np.max(np.abs(eval_vhat_from_frozen_pullback(d4d, "s4b", lam4_b[i], v.q_np(13, 2), True) - vb)) > v.p10_np(-13):
            raise AssertionError(f"Frozen m004 Dirac YB_{i} witness mismatch")

    r4_a, r4_b = d4m["rM_YA"], d4m["rM_YB"]
    mults = []
    for i in range(4):
        va, vb = d4m[f"V_M_YA_{i}"], d4m[f"V_M_YB_{i}"]
        sva2 = np.linalg.svd(va, compute_uv=False)[-2:][::-1]
        svb2 = np.linalg.svd(vb, compute_uv=False)[-2:][::-1]
        if not (sva2[0] < v.p10_np(-7) and svb2[0] < v.p10_np(-7) and abs(r4_a[i] - r4_b[i]) < v.q_np(3) * v.p10_np(-9)):
            raise AssertionError(f"Frozen m004 Maass dip {i} failed")
        mults.append(2 if sva2[1] < v.p10_np(-7) else 1)
        if np.max(np.abs(eval_vhat_from_frozen_pullback(d4m, "m4a", r4_a[i], v.q_np(13, 2), False) - va)) > v.p10_np(-13):
            raise AssertionError(f"Frozen m004 Maass YA_{i} witness mismatch")
        if np.max(np.abs(eval_vhat_from_frozen_pullback(d4m, "m4b", r4_b[i], v.q_np(13, 2), False) - vb)) > v.p10_np(-13):
            raise AssertionError(f"Frozen m004 Maass YB_{i} witness mismatch")
    if mults != [2, 1, 2, 1]:
        raise AssertionError(f"Unexpected Maass multiplicities: {mults}")

    shifts = [v.NP_ZERO, v.NP_ONE, v.q_np(1, 4), v.q_np(-1, 4), v.q_np(3, 2), v.q_np(-3, 2), v.q_np(9, 4)]
    min_gap = min(abs(ld - np.sqrt(rn * rn + cs)) for ld in lam4_a for rn in r4_a for cs in shifts)
    gap_d4_r3 = abs(lam4_a[3] - r4_a[2])
    joint_bar = np.max(np.abs(lam4_a - lam4_b)) + np.max(np.abs(r4_a - r4_b))
    if not (min_gap > v.q_np(6, 1000) and min_gap / joint_bar > v.p10_np(6)):
        raise AssertionError("Frozen 140-pair gap exclusion failed")

    # Planted control PC_M49_4: coarse 1-dp rounding coincides at 5.7 and 6.0 while 10-digit precision refutes:
    c_d4 = int(np.round(lam4_a[3] * v.q_np(10)))
    c_r3 = int(np.round(r4_a[2] * v.q_np(10)))
    c_d5 = int(np.round(lam4_a[4] * v.q_np(10)))
    c_m4 = int(np.round(np.sqrt(v.NP_ONE + r4_a[3] * r4_a[3]) * v.q_np(10)))
    pc_1dp = bool(c_d4 == c_r3 == 57 and c_d5 == c_m4 == 60 and min_gap > v.q_np(6, 1000))
    if not pc_1dp:
        raise AssertionError("PC_M49_4 1-dp control failed")

    return {
        "kernel_sep_gt_1e8": bool(f_ksep > v.p10_np(8)),
        "lam3_a": lam3_a,
        "lam4_a": lam4_a,
        "r4_a": r4_a,
        "mults": mults,
        "gap_d4_r3": gap_d4_r3,
        "coincidence_refuted": True,
        "pc_1dp": pc_1dp,
    }


def main() -> int:
    vdir = pathlib.Path(__file__).resolve().parent
    r2 = v.run_m49_2_m003_algebra_and_gates()
    fcert = verify_frozen_collocation_bundles(vdir)
    if not r2["p540_sister_spin_swap_proved"]:
        print("M49_2 sister spin swap check failed")
        return 1

    eigs_m003_7sf = [mp.nstr(mp.mpf(v.fmt_np(x, 12)), 7) for x in fcert["lam3_a"]]
    eigs_m004_d_7sf = [mp.nstr(mp.mpf(v.fmt_np(x, 12)), 7) for x in fcert["lam4_a"]]
    eigs_m004_m_7sf = [mp.nstr(mp.mpf(v.fmt_np(x, 12)), 7) for x in fcert["r4_a"]]
    gap_d4_r3 = mp.nstr(mp.mpf(v.fmt_sci_np(fcert["gap_d4_r3"], 8)), 5)
    print(
        f"DECISIVE: M49_P649 mu_ratio_m003_m004={mp.nstr(mp.mpf(str(r2['min_dual_mu_ratio_m003_over_m004'])), 8)} "
        f"kernel_sep_gt_1e8={fcert['kernel_sep_gt_1e8']} b933_O4_non_lie={r2['p540_sister_spin_swap_proved']}"
    )
    print(
        f"DECISIVE: M49_P649 m003_rho1_eigs_7sf={eigs_m003_7sf} "
        f"m004_dirac_eigs_7sf={eigs_m004_d_7sf}"
    )
    print(
        f"DECISIVE: M49_P649 m004_maass_eigs_7sf={eigs_m004_m_7sf} "
        f"m004_maass_mults={fcert['mults']} m004_coincidence_refuted={fcert['coincidence_refuted']} "
        f"closest_gap_d4_r3={gap_d4_r3} pc_1dp_caught={fcert['pc_1dp']}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
