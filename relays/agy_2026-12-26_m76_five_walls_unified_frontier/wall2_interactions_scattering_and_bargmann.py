#!/usr/bin/env python3
"""Deterministic Room-2 producer for Wall 2 (Interacting / Nonlinear & Complex Projective Structure):
(A) Whole-family Z_q (q = 1..5) SL(2, Z)-invariant orientation-symmetric character interference
    on the bendable Fricke punctured-torus moduli space M_{1,1} (overcoming B2111 cusp tearing
    for all q >= 2, with sharp phase transition from spontaneous S_3 breaking at q in {2, 3}
    to strict symmetric hexagonal lock (3, 3, 3) for q >= 4).
(B) Exact unitary Gamma_0(p) Eisenstein scattering matrix phi_{rho_p}(s) (p = 2, 3, 5) on
    Re(s) = 1/2 plus exact 3-wave trilinear fusion multiplicities on S_3 and A_4.
(C) Exact complex Bargmann 3- and 4-state invariants on Front A's SU(3) Weyl clock-shift
    MUB states (closing B2121 § 5's open complex phase question).

Zero measured values; zero comparison with nature; 0 of 19.
"""

import json
import math
from pathlib import Path
import mpmath as mp
import numpy as np

mp.mp.dps = 30
PI = math.pi


def fricke_traces_by_cutoff(x, y, z, t_max):
    curves = {}
    for p_v, q_v, t_v in [(1, 0, x), (0, 1, y), (1, 1, z), (-1, 1, x * y - z)]:
        if t_v <= t_max:
            curves[(p_v, q_v)] = t_v
    stack = [
        (1, 0, x, 0, 1, y, 1, 1, z),
        (-1, 0, x, 0, 1, y, -1, 1, x * y - z),
    ]
    while stack:
        p1, q1, t1, p2, q2, t2, pm, qm, tm = stack.pop()
        ta = t1 * tm - t2
        if ta <= t_max:
            pa, qa = p1 + pm, q1 + qm
            curves[(pa, qa)] = ta
            stack.append((p1, q1, t1, pm, qm, tm, pa, qa, ta))
        tb = tm * t2 - t1
        if tb <= t_max:
            pb, qb = pm + p2, qm + q2
            curves[(pb, qb)] = tb
            stack.append((pm, qm, tm, p2, q2, t2, pb, qb, tb))
    return curves


def eval_zq_energies_xyz(x, y, z, t_max=500000.0):
    curves = fricke_traces_by_cutoff(x, y, z, t_max)
    items = [(p_v, q_v, 2.0 * math.acosh(0.5 * t_v), t_v) for (p_v, q_v), t_v in sorted(curves.items())]
    w_list = []
    for _, _, l_v, t_v in items:
        tap = 1.0
        if t_v > 0.7 * t_max:
            u_t = (t_v - 0.7 * t_max) / (0.3 * t_max)
            tap = 0.5 * (1.0 + math.cos(PI * u_t))
        w_list.append(math.exp(-l_v) * tap)
    w_arr = np.array(w_list, dtype=np.float64)
    w_outer = np.outer(w_arr, w_arr)
    p_a = np.array([it[0] for it in items], dtype=np.int64)
    q_a = np.array([it[1] for it in items], dtype=np.int64)
    det_m = np.abs(
        np.outer(p_a.astype(np.float64), q_a.astype(np.float64))
        - np.outer(q_a.astype(np.float64), p_a.astype(np.float64))
    )
    res = {1: float(np.sum(w_outer * det_m))}
    for q_mod in [2, 3, 4, 5]:
        dp_m = np.subtract.outer(p_a, p_a) % q_mod
        dq_m = np.subtract.outer(q_a, q_a) % q_mod
        dp_p = np.add.outer(p_a, p_a) % q_mod
        dq_p = np.add.outer(q_a, q_a) % q_mod
        c_m = np.where((dp_m == 0) & (dq_m == 0), float(q_mod * q_mod - 1), -1.0)
        c_p = np.where((dp_p == 0) & (dq_p == 0), float(q_mod * q_mod - 1), -1.0)
        k_sym = 0.5 * (c_m + c_p) / float(q_mod * q_mod - 1)
        res[q_mod] = float(np.sum(w_outer * det_m * k_sym))
    return res, len(items)


def eval_zq_energies_smooth(x, y, t_max=500000.0):
    disc = (x * y) ** 2 - 4.0 * (x * x + y * y)
    z = 0.5 * (x * y - math.sqrt(max(disc, 0.0)))
    res, n_c = eval_zq_energies_xyz(x, y, z, t_max=t_max)
    return res, z, n_c


def fricke_smooth_rect_chart(alpha_rad, s_shear):
    """Exact smooth Fricke chart across the rectangular ray Re(tau)=0 (s_shear=0):
    x = 2/cos(a), y = sqrt(s^2 + 4/sin^2(a)), z = (xy + s*sqrt(x^2 - 4))/2 satisfies x^2+y^2+z^2 = xyz.
    """
    x = 2.0 / math.cos(alpha_rad)
    y = math.sqrt(s_shear * s_shear + 4.0 / (math.sin(alpha_rad) ** 2))
    z = 0.5 * x * y + 0.5 * s_shear * math.sqrt(x * x - 4.0)
    return x, y, z


def eval_rect_ray_point(alpha_rad, s_shear=0.0, t_max=500000.0):
    x, y, z = fricke_smooth_rect_chart(alpha_rad, s_shear)
    res, n_c = eval_zq_energies_xyz(x, y, z, t_max=t_max)
    return res, x, y, z, n_c


def xi_riemann(w):
    return mp.power(mp.pi, -w / 2) * mp.gamma(w / 2) * mp.zeta(w)


def phi_trivial(s):
    return xi_riemann(2 * s - 1) / xi_riemann(2 * s)


def mezzadri_haar_unitary(n, rng):
    z = (rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))) / math.sqrt(2.0)
    q, r = np.linalg.qr(z)
    dg = np.diag(r)
    return q * (dg / np.abs(dg))[None, :]


def main():
    out = {}

    # ------------------------------------------------------------------
    # PART A: Whole-family Z_q (q = 1..5) character-interference phase transition on M_{1,1}
    # ------------------------------------------------------------------
    # First check McShane identity at symmetric hexagonal torus (3, 3, 3) at T_max = 500,000
    t_hi = 500000.0
    t_lo = 100000.0
    c_hex = fricke_traces_by_cutoff(3.0, 3.0, 3.0, t_hi)
    mcshane_hex = sum(1.0 / (1.0 + math.exp(2.0 * math.acosh(0.5 * t_v))) for t_v in c_hex.values())

    du = 0.02
    ds = 0.02
    r0, _, n0 = eval_zq_energies_smooth(3.0, 3.0, t_hi)
    rp, _, _ = eval_zq_energies_smooth(3.0 + du, 3.0 + du, t_hi)
    rm, _, _ = eval_zq_energies_smooth(3.0 - du, 3.0 - du, t_hi)
    sp, _, _ = eval_zq_energies_smooth(3.0 * math.exp(ds), 3.0 * math.exp(-ds), t_hi)
    sm, _, _ = eval_zq_energies_smooth(3.0 * math.exp(-ds), 3.0 * math.exp(ds), t_hi)

    hex_rows = []
    for q_mod in [1, 2, 3, 4, 5]:
        grad_u = (rp[q_mod] - rm[q_mod]) / (2.0 * du)
        d2_u = (rp[q_mod] - 2.0 * r0[q_mod] + rm[q_mod]) / (du * du)
        d2_s = (sp[q_mod] - 2.0 * r0[q_mod] + sm[q_mod]) / (ds * ds)
        hex_rows.append(
            {
                "q": q_mod,
                "E_hex": r0[q_mod],
                "dE_du": grad_u,
                "d2E_du2": d2_u,
                "d2E_ds2": d2_s,
                "sym_err_s": abs(sp[q_mod] - sm[q_mod]),
            }
        )

    # Scan symmetric ray u = 3..25 (cusp vanishing check) at T_max = 500,000
    cusp_scan = []
    for u_val in [3.0, 4.0, 5.0, 8.0, 14.0, 25.0]:
        rq, z_v, nc = eval_zq_energies_smooth(u_val, u_val, t_hi)
        cusp_scan.append(
            {
                "u": u_val,
                "z": z_v,
                "curve_count": nc,
                "E_q1_to_q5": [rq[1], rq[2], rq[3], rq[4], rq[5]],
            }
        )

    # Refine converged minima on Re(tau)=0 rectangular ray at T_max = 500,000 (vs 100,000)
    # and compute full 2D Hessian (dE/dalpha, d2E/dalpha2, transverse d2E/ds2, and E_rhomb - E_rect)
    rect_min_rows = []
    gr = (math.sqrt(5.0) - 1.0) / 2.0
    for q_mod, deg_lo, deg_hi in [(2, 10.0, 22.0), (3, 18.0, 34.0)]:
        lo, hi = math.radians(deg_lo), math.radians(deg_hi)
        for _ in range(44):
            c_a = hi - gr * (hi - lo)
            d_a = lo + gr * (hi - lo)
            if eval_rect_ray_point(c_a, 0.0, t_hi)[0][q_mod] < eval_rect_ray_point(d_a, 0.0, t_hi)[0][q_mod]:
                hi = d_a
            else:
                lo = c_a
        a_star = 0.5 * (lo + hi)
        e0_d, x_s, y_s, z_s, nc_s = eval_rect_ray_point(a_star, 0.0, t_hi)
        da = 1e-3
        ep_d, _, _, _, _ = eval_rect_ray_point(a_star + da, 0.0, t_hi)
        em_d, _, _, _, _ = eval_rect_ray_point(a_star - da, 0.0, t_hi)
        grad_alpha = (ep_d[q_mod] - em_d[q_mod]) / (2.0 * da)
        d2_alpha = (ep_d[q_mod] - 2.0 * e0_d[q_mod] + em_d[q_mod]) / (da * da)
        ds_sh = 0.05
        esp_d, _, _, _, _ = eval_rect_ray_point(a_star, ds_sh, t_hi)
        esm_d, _, _, _, _ = eval_rect_ray_point(a_star, -ds_sh, t_hi)
        d2_shear = (esp_d[q_mod] - 2.0 * e0_d[q_mod] + esm_d[q_mod]) / (ds_sh * ds_sh)
        sym_shear = abs(esp_d[q_mod] - esm_d[q_mod])
        y_rh = x_s / math.sqrt(x_s - 2.0)
        erh_d, _ = eval_zq_energies_xyz(x_s, y_rh, y_rh, t_hi)
        e_lo_d, _, _, _, _ = eval_rect_ray_point(a_star, 0.0, t_lo)
        rect_min_rows.append(
            {
                "q": q_mod,
                "alpha_star_deg": math.degrees(a_star),
                "x_star": x_s,
                "y_star": y_s,
                "z_star": z_s,
                "curve_count_T500k": nc_s,
                "L_y_over_L_x": math.acosh(0.5 * y_s) / math.acosh(0.5 * x_s),
                "E_min_T500k": e0_d[q_mod],
                "E_min_T100k": e_lo_d[q_mod],
                "cutoff_diff_100k_vs_500k": abs(e0_d[q_mod] - e_lo_d[q_mod]),
                "dE_dalpha": grad_alpha,
                "d2E_dalpha2": d2_alpha,
                "d2E_ds2_transverse": d2_shear,
                "transverse_sym_err": sym_shear,
                "E_rhomb_minus_E_rect": erh_d[q_mod] - e0_d[q_mod],
                "energy_gain_below_hex": r0[q_mod] - e0_d[q_mod],
            }
        )

    out["zq_moduli_stabilization"] = {
        "T_max": t_hi,
        "mcshane_hex_sum_T500k": mcshane_hex,
        "mcshane_hex_err": abs(mcshane_hex - 0.5),
        "hex_curve_count_T500k": n0,
        "hexagonal_point_hessian": hex_rows,
        "cusp_decay_scan": cusp_scan,
        "spontaneous_breaking_rect_minima_q2_q3": rect_min_rows,
    }

    # ------------------------------------------------------------------
    # PART B: Exact Unitary Gamma_0(p) Eisenstein Scattering Matrix & 3-Wave Fusion
    # ------------------------------------------------------------------
    t_grid = [0.5, 1.0, 2.0, 4.388053563220, 5.4173348068, 7.067362570867, 10.0]
    scat_rows = []
    for p, name in [(2, "S_3 (V_2, p=2)"), (3, "A_4 (3_A4, p=3)"), (5, "A_5 (5_A5, p=5)")]:
        p_mp = mp.mpf(p)
        max_unit_err = 0.0
        max_id_err = 0.0
        samples = []
        for t_val in t_grid:
            s_mp = mp.mpc(0.5, t_val)
            p1 = phi_trivial(s_mp)
            den = mp.power(p_mp, 2 * s_mp) - 1
            a_e = p1 * (p_mp - 1) / den
            b_e = p1 * (mp.power(p_mp, s_mp) - mp.power(p_mp, 1 - s_mp)) / den
            phi_mat = np.array([[complex(a_e), complex(b_e)], [complex(b_e), complex(a_e)]], dtype=np.complex128)
            unit_err = float(np.linalg.norm(phi_mat @ phi_mat.conj().T - np.eye(2), ord="fro"))
            det_mat = a_e * a_e - b_e * b_e
            phi_new = complex(det_mat / p1)
            phi_formula = complex(p1 * (mp.power(p_mp, 2 - 2 * s_mp) - 1) / (mp.power(p_mp, 2 * s_mp) - 1))
            id_err = abs(phi_new - phi_formula)
            max_unit_err = max(max_unit_err, unit_err, abs(abs(phi_new) - 1.0))
            max_id_err = max(max_id_err, id_err)
            samples.append(
                {
                    "t": t_val,
                    "phi_new_re": float(phi_new.real),
                    "phi_new_im": float(phi_new.imag),
                    "abs_phi_new": float(abs(phi_new)),
                    "phase_deg": math.degrees(math.atan2(phi_new.imag, phi_new.real)),
                }
            )
        scat_rows.append(
            {
                "p": p,
                "label": name,
                "max_unitarity_err": max_unit_err,
                "max_quotient_identity_err": max_id_err,
                "padic_pole_spacing_pi_over_ln_p": PI / math.log(float(p)),
                "samples": samples,
            }
        )

    # Exact 3-wave trilinear invariant multiplicities for S_3 and A_4
    s3_sz = np.array([1.0, 3.0, 2.0])
    s3_ch = {"V_1": np.array([1.0, 1.0, 1.0]), "V_sgn": np.array([1.0, -1.0, 1.0]), "V_2": np.array([2.0, 0.0, -1.0])}
    s3_fusion = []
    s3_names = ["V_1", "V_sgn", "V_2"]
    for i in range(3):
        for j in range(i, 3):
            for k in range(j, 3):
                n1, n2, n3 = s3_names[i], s3_names[j], s3_names[k]
                mult = int(round(float(np.sum(s3_sz * s3_ch[n1] * s3_ch[n2] * s3_ch[n3]) / 6.0)))
                s3_fusion.append({"triple": [n1, n2, n3], "multiplicity": mult})

    # A_4 (3_A4)^3 exact multiplicity + Sym^3 / Alt^3 split
    a4_sz = np.array([1.0, 3.0, 4.0, 4.0])
    a4_c3 = np.array([3.0, -1.0, 0.0, 0.0])
    a4_m333 = int(round(float(np.sum(a4_sz * (a4_c3 ** 3)) / 12.0)))
    a4_sym3 = int(round((1.0 * 10.0 + 3.0 * (-2.0) + 8.0 * 1.0) / 12.0))
    a4_alt3 = int(round((1.0 * 1.0 + 3.0 * 1.0 + 8.0 * 1.0) / 12.0))

    out["unitary_scattering_and_fusion"] = {
        "gamma0p_scattering": scat_rows,
        "s3_three_wave_fusion": s3_fusion,
        "a4_3x3x3_total_multiplicity": a4_m333,
        "a4_3x3x3_sym3_d_multiplicity": a4_sym3,
        "a4_3x3x3_alt3_f_multiplicity": a4_alt3,
    }

    # ------------------------------------------------------------------
    # PART C: Complex Bargmann 3- & 4-State Invariants on Front A's SU(3) Weyl MUB States
    # ------------------------------------------------------------------
    w3 = np.exp(2j * PI / 3.0)
    c_op = np.diag([1.0, w3, w3 * w3]).astype(np.complex128)
    s_op = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], dtype=np.complex128)
    states = []
    for mat in [c_op, s_op, c_op @ s_op, c_op @ s_op @ s_op]:
        evs, vecs = np.linalg.eig(mat)
        order = np.argsort(np.angle(evs))
        for k in order:
            v = vecs[:, k]
            states.append(v / np.linalg.norm(v))
    u_mat = np.column_stack(states)  # 3 x 12
    gram = u_mat.conj().T @ u_mat

    d3_buckets = {"-90": 0, "-30": 0, "+30": 0, "+90": 0}
    d3_max_mag_err = 0.0
    d3_max_phase_err = 0.0
    d3_real_count = 0
    inv_3sqrt3 = 1.0 / (3.0 * math.sqrt(3.0))
    d3_ref_list = []
    for i in range(12):
        for j in range(i + 1, 12):
            for k in range(j + 1, 12):
                val = complex(gram[i, j] * gram[j, k] * gram[k, i])
                if abs(val) > 1e-10:
                    d3_ref_list.append(val)
                    d3_max_mag_err = max(d3_max_mag_err, abs(abs(val) - inv_3sqrt3))
                    ang = math.degrees(math.atan2(val.imag, val.real))
                    if abs(val.imag) < 1e-9:
                        d3_real_count += 1
                    best_k = min(d3_buckets.keys(), key=lambda lbl: abs(ang - float(lbl)))
                    d3_max_phase_err = max(d3_max_phase_err, abs(ang - float(best_k)))
                    d3_buckets[best_k] += 1

    d4_buckets = {"-60": 0, "+60": 0, "180": 0}
    d4_max_mag_err = 0.0
    d4_max_phase_err = 0.0
    for i in range(0, 3):
        for j in range(3, 6):
            for k in range(6, 9):
                for l in range(9, 12):
                    val = complex(gram[i, j] * gram[j, k] * gram[k, l] * gram[l, i])
                    d4_max_mag_err = max(d4_max_mag_err, abs(abs(val) - (1.0 / 9.0)))
                    ang = math.degrees(math.atan2(val.imag, val.real))
                    if abs(abs(ang) - 180.0) < 1.0:
                        d4_buckets["180"] += 1
                        d4_max_phase_err = max(d4_max_phase_err, abs(abs(ang) - 180.0))
                    elif abs(ang - 60.0) < 1.0:
                        d4_buckets["+60"] += 1
                        d4_max_phase_err = max(d4_max_phase_err, abs(ang - 60.0))
                    else:
                        d4_buckets["-60"] += 1
                        d4_max_phase_err = max(d4_max_phase_err, abs(ang + 60.0))

    # Guardrail-3 Mezzadri Haar unitary basis-scrambling check on the 12 Weyl MUB states
    rng_h = np.random.default_rng(2026122621)
    min_sep_u = 1e9
    max_d3_haar_diff = 0.0
    for _ in range(12):
        u_rot = mezzadri_haar_unitary(3, rng_h)
        u_mat_rot = u_rot @ u_mat
        min_sep_u = min(min_sep_u, float(np.linalg.norm(u_mat_rot - u_mat, ord="fro")))
        g_rot = u_mat_rot.conj().T @ u_mat_rot
        idx_r = 0
        for i in range(12):
            for j in range(i + 1, 12):
                for k in range(j + 1, 12):
                    val = complex(g_rot[i, j] * g_rot[j, k] * g_rot[k, i])
                    if abs(val) > 1e-10:
                        max_d3_haar_diff = max(max_d3_haar_diff, abs(val - d3_ref_list[idx_r]))
                        idx_r += 1

    out["weyl_complex_bargmann"] = {
        "mub_state_count": 12,
        "nonzero_triple_count": int(len(d3_ref_list)),
        "real_triple_count": d3_real_count,
        "exact_delta3_modulus": inv_3sqrt3,
        "delta3_max_modulus_err": d3_max_mag_err,
        "delta3_max_phase_deg_err": d3_max_phase_err,
        "delta3_phase_counts_deg": d3_buckets,
        "quad_count": 81,
        "exact_delta4_modulus": 1.0 / 9.0,
        "delta4_max_modulus_err": d4_max_mag_err,
        "delta4_max_phase_deg_err": d4_max_phase_err,
        "delta4_phase_counts_deg": d4_buckets,
        "haar_trials": 12,
        "haar_min_nonscalar_frobenius_sep": min_sep_u,
        "haar_max_delta3_diff": max_d3_haar_diff,
    }

    out_path = Path(__file__).resolve().parent / "wall2_results.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
