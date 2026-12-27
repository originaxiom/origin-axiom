#!/usr/bin/env python3
"""Deterministic Room-2 producer for Card M74 (P-961): Typical Long Histories
under B2107's e^{-L} Measure, Hyperbolic 3-Manifold Volumes, Lowest Tones,
and the Benjamini-Schramm Inside View.

Zero measured values; zero comparison with nature; 0 of 19.
"""

import warnings

warnings.filterwarnings("ignore", category=UserWarning, module="plink")

import json
import math
from pathlib import Path
import numpy as np
import snappy

PI = math.pi
LN2 = math.log(2.0)
PHI = 0.5 * (1.0 + math.sqrt(5.0))
V3_EXACT = 1.0149416064096536
CATALAN_G = 0.9159655941772190
V_OCT_EXACT = 4.0 * CATALAN_G
EXCH_PER_L_EXACT = 6.0 * LN2 / (PI * PI)
PAIRS_PER_L_EXACT = 3.0 * LN2 / (PI * PI)
LETTERS_LLNL_EXACT = 6.0 / (PI * PI)
CAUCHY_SCALE_EXACT = 3.0 / PI
KHINCHIN_EXACT = 2.6854520010653064
GL16_X, GL16_W = np.polynomial.legendre.leggauss(16)


def sample_gauss_word(m, rng):
    """Exact stationary Gauss-Markov sampler via contracting backwards coordinate."""
    y = (2.0 ** float(rng.random())) - 1.0
    a = np.empty(m, dtype=np.int64)
    for j in range(m):
        u = float(rng.random())
        if u >= 1.0 - 1e-15:
            u = 1.0 - 1e-15
        aj = int(math.floor(u * (1.0 + y) / (1.0 - u))) + 1
        a[j] = aj
        y = 1.0 / (float(aj) + y)
    return a


def word_hyperbolic_length(a):
    """Exact hyperbolic length L(H) = 2 * ln(lambda_max(prod C(a_j))) without overflow."""
    m00, m01, m10, m11 = 1.0, 0.0, 0.0, 1.0
    log_scale = 0.0
    for aj in a:
        af = float(aj)
        n00 = m00 * af + m01
        n01 = m00
        n10 = m10 * af + m11
        n11 = m10
        m00, m01, m10, m11 = n00, n01, n10, n11
        nrm = max(abs(m00), abs(m01), abs(m10), abs(m11))
        if nrm > 1e100:
            inv = 1.0 / nrm
            m00 *= inv
            m01 *= inv
            m10 *= inv
            m11 *= inv
            log_scale += math.log(nrm)
    tr_s = m00 + m11
    if log_scale == 0.0 and tr_s < 1e8:
        lam = 0.5 * (tr_s + math.sqrt(tr_s * tr_s - 4.0))
        return 2.0 * math.log(lam)
    return 2.0 * (log_scale + math.log(tr_s))


def syllables_to_snappy_str(a):
    parts = []
    for idx, aj in enumerate(a):
        ch = "L" if (idx % 2 == 0) else "R"
        parts.append(ch * int(aj))
    return "b++" + "".join(parts)


def enumerate_primitive_rings(t_max):
    """Exact exhaustive enumeration of all primitive cyclic {l, r} rings with tr <= t_max."""
    rings = set()

    def is_primitive_even(seq):
        n = len(seq)
        for d in range(2, n, 2):
            if n % d == 0 and seq == seq[:d] * (n // d):
                return False
        return True

    def canon_even(seq):
        n = len(seq)
        return min(seq[i:] + seq[:i] for i in range(0, n, 2))

    stack = [(1, 0, 0, 1, ())]
    while stack:
        p, q, r, s, seq = stack.pop()
        m = len(seq)
        if m >= 2 and m % 2 == 0:
            tr = p + s
            if tr <= t_max and is_primitive_even(seq):
                rings.add((canon_even(seq), tr))
        a = 1
        while True:
            np_ = p * a + q
            nq_ = p
            nr_ = r * a + s
            ns_ = r
            min_tr = (np_ + nq_ + nr_) if (m % 2 == 0) else (np_ + ns_)
            if min_tr > t_max:
                break
            stack.append((np_, nq_, nr_, ns_, seq + (a,)))
            a += 1
    return sorted(rings)


def bloch_wigner(z):
    """Exact ideal hyperbolic tetrahedron volume via analytic singularity-subtracted Lobachevsky integral."""
    if z.imag <= 0.0:
        return 0.0

    def lob(theta):
        if theta <= 1e-15 or theta >= PI - 1e-15:
            return 0.0
        sgn = 1.0
        th = theta
        if th > 0.5 * PI:
            th = PI - th
            sgn = -1.0
        # Exact identity: -int_0^th ln(2 sin t) dt = th*(1 - ln(2*th)) - int_0^th ln(sin(t)/t) dt
        t = 0.5 * th * (GL16_X + 1.0)
        w = 0.5 * th * GL16_W
        smooth = float(np.sum(w * np.log(np.sin(t) / t)))
        return sgn * (th * (1.0 - math.log(2.0 * th)) - smooth)

    ang_a = math.atan2(z.imag, z.real)
    z2 = 1.0 / (1.0 - z)
    ang_b = math.atan2(z2.imag, z2.real)
    z3 = 1.0 - 1.0 / z
    ang_c = math.atan2(z3.imag, z3.real)
    return lob(ang_a) + lob(ang_b) + lob(ang_c)


def tet_face_distance(z):
    """Exact V_4-invariant hyperbolic distance from Mobius barycenter to each ideal face."""
    s1 = np.sqrt(complex(-z))
    m1 = np.array([[0.0, z], [1.0, 0.0]], dtype=np.complex128) / s1
    s2 = np.sqrt(complex(-z * (z - 1.0)))
    m2 = np.array([[z, -z], [1.0, -z]], dtype=np.complex128) / s2
    m3 = m1 @ m2
    h_mat = np.eye(2, dtype=np.complex128)
    for g in (m1, m2, m3):
        h_mat = h_mat + g @ g.conj().T
    det_h = float(np.real(h_mat[0, 0] * h_mat[1, 1] - h_mat[0, 1] * h_mat[1, 0]))
    h_mat = h_mat / math.sqrt(max(det_h, 1e-300))
    t_h = 1.0 / float(np.real(h_mat[1, 1]))
    w_h = h_mat[0, 1] * t_h
    return math.asinh(abs(w_h.imag) / t_h)


def parse_dual_edges_from_snappy(manifold):
    lines = manifold._to_string().splitlines()
    ntet = manifold.num_tetrahedra()
    edges = []
    idx = 0
    while idx < len(lines) and lines[idx].strip() != str(ntet):
        idx += 1
    idx += 1
    tet_idx = 0
    while tet_idx < ntet and idx < len(lines):
        s = lines[idx].strip()
        if not s:
            idx += 1
            continue
        parts = s.split()
        if len(parts) == 4 and all(tok.isdigit() for tok in parts):
            for nb_tok in parts:
                nb = int(nb_tok)
                if nb != tet_idx:
                    edges.append((tet_idx, nb))
            tet_idx += 1
            idx += 1
            while idx < len(lines) and lines[idx].strip() != "":
                idx += 1
        else:
            idx += 1
    return ntet, edges


def compute_fv_spectrum(manifold):
    """Build unweighted dual-graph Laplacian and Mobius-metric finite-volume Laplacian."""
    ntet, dir_edges = parse_dual_edges_from_snappy(manifold)
    shapes = [complex(z) for z in manifold.tetrahedra_shapes("rect")]
    vols = np.array([max(bloch_wigner(z), 1e-12) for z in shapes], dtype=np.float64)
    dists = np.array([max(tet_face_distance(z), 1e-12) for z in shapes], dtype=np.float64)
    l_unw = np.zeros((ntet, ntet), dtype=np.float64)
    l_fv = np.zeros((ntet, ntet), dtype=np.float64)
    for i, j in dir_edges:
        l_unw[i, i] += 0.5
        l_unw[j, j] += 0.5
        l_unw[i, j] -= 0.5
        l_unw[j, i] -= 0.5
        w = PI / (dists[i] + dists[j])
        l_fv[i, i] += 0.5 * w
        l_fv[j, j] += 0.5 * w
        l_fv[i, j] -= 0.5 * w
        l_fv[j, i] -= 0.5 * w
    inv_sqrt_v = 1.0 / np.sqrt(vols)
    op_fv = (l_fv * inv_sqrt_v[:, None]) * inv_sqrt_v[None, :]
    ev_fv = np.linalg.eigvalsh(op_fv)
    ev_unw = np.linalg.eigvalsh(l_unw)
    return ev_fv, ev_unw, op_fv, vols


def mezzadri_haar_unitary(n, rng):
    """Exact Mezzadri (2007) Haar-distributed unitary matrix in U(n)."""
    z = (rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))) / math.sqrt(2.0)
    q, r = np.linalg.qr(z)
    diag = np.diag(r)
    phases = diag / np.abs(diag)
    return q * phases[None, :]


def main():
    out = {}

    # ------------------------------------------------------------------
    # 1. Exact hand constants & literature/geometry benchmarks
    # ------------------------------------------------------------------
    gk_exact = [math.log2(1.0 + 1.0 / (n * (n + 2))) for n in range(1, 5)]
    vol_bracket_lo = V3_EXACT * EXCH_PER_L_EXACT
    vol_bracket_hi = V_OCT_EXACT * EXCH_PER_L_EXACT
    cauchy_q25_exact = CAUCHY_SCALE_EXACT * math.tan(PI / 8.0)
    cauchy_q75_exact = CAUCHY_SCALE_EXACT * math.tan(3.0 * PI / 8.0)

    out["exact_hand_constants"] = {
        "exchanges_per_L": EXCH_PER_L_EXACT,
        "pairs_per_L": PAIRS_PER_L_EXACT,
        "letters_over_L_ln_L": LETTERS_LLNL_EXACT,
        "cauchy_scale_psi_over_L": CAUCHY_SCALE_EXACT,
        "cauchy_abs_q25": cauchy_q25_exact,
        "cauchy_abs_q75": cauchy_q75_exact,
        "frechet_amax_per_L_median": 6.0 / (PI * PI * LN2),
        "khinchin_K0": KHINCHIN_EXACT,
        "gauss_kuzmin_p1_to_p4": gk_exact,
        "v3_regular_ideal_tet": V3_EXACT,
        "v_oct_regular_ideal_oct": V_OCT_EXACT,
        "vol_per_L_lr_floor_ref": vol_bracket_lo,
        "vol_per_L_upper_bound": vol_bracket_hi,
        "L_lr_exact": 4.0 * math.log(PHI),
        "vol_m004_exact": 2.0 * V3_EXACT,
    }

    # Check Mobius invariance of tet_face_distance on 4 shapes + exact 0.5*ln(2) on regular tet
    z_reg = complex(0.5, math.sqrt(3.0) / 2.0)
    d_reg = tet_face_distance(z_reg)
    max_mobius_perm_diff = 0.0
    for z_test in [z_reg, 1j, complex(1.0, 0.02), complex(0.4, 3.5)]:
        d1 = tet_face_distance(z_test)
        d2 = tet_face_distance(1.0 / (1.0 - z_test))
        d3 = tet_face_distance(1.0 - 1.0 / z_test)
        max_mobius_perm_diff = max(max_mobius_perm_diff, abs(d1 - d2), abs(d1 - d3))

    # Check Whitehead limit L^a R (volume saturation, Margulis core systole via exact L5a1(a,1), FV vs unweighted lambda_1)
    la_r_rows = []
    for a_val in [1, 2, 3, 5, 8, 12, 16, 20, 30, 50]:
        m_man = snappy.Manifold("b++" + ("L" * a_val) + "R")
        vol = float(m_man.volume())
        l_len = word_hyperbolic_length([a_val, 1])
        ev_fv, ev_unw, _, tvols = compute_fv_spectrum(m_man)
        m_wh = snappy.Manifold("L5a1")
        m_wh.dehn_fill((a_val, 1), 1)
        vol_wh = float(m_wh.volume())
        sys_len = float(m_wh.cusp_info(1)["core_length"].real)
        la_r_rows.append(
            {
                "a": a_val,
                "ntet": int(m_man.num_tetrahedra()),
                "L": l_len,
                "volume": vol,
                "volume_l5a1_match_err": abs(vol - vol_wh),
                "v_sum_bloch_wigner": float(np.sum(tvols)),
                "lambda1_fv": float(ev_fv[1]),
                "lambda1_unw": float(ev_unw[1]),
                "systole": sys_len,
                "systole_times_a2": sys_len * float(a_val * a_val),
            }
        )

    m_llrr = snappy.Manifold("b++LLRR")
    vol_llrr = float(m_llrr.volume())

    out["benchmarks"] = {
        "L_lr_computed": word_hyperbolic_length([1, 1]),
        "vol_lr_computed": la_r_rows[0]["volume"],
        "vol_llrr_computed": vol_llrr,
        "vol_llrr_minus_v_oct": abs(vol_llrr - V_OCT_EXACT),
        "reg_tet_face_dist": d_reg,
        "reg_tet_face_dist_err": abs(d_reg - 0.5 * LN2),
        "max_mobius_perm_diff": max_mobius_perm_diff,
        "whitehead_L_a_R_series": la_r_rows,
    }

    # ------------------------------------------------------------------
    # 2. Exhaustive B2107 e^{-L}-weighted primitive ring census (tr <= 150)
    # ------------------------------------------------------------------
    rings = enumerate_primitive_rings(150)
    ring_rows = []
    for seq, tr in rings:
        lam = 0.5 * (float(tr) + math.sqrt(float(tr * tr - 4)))
        l_val = 2.0 * math.log(lam)
        m_val = len(seq)
        w_val = sum(seq)
        psi_val = sum(seq[0::2]) - sum(seq[1::2])
        man = snappy.Manifold(syllables_to_snappy_str(seq))
        v_val = float(man.volume())
        ring_rows.append((l_val, float(m_val), float(w_val), float(abs(psi_val)), v_val, float(tr)))

    arr = np.array(ring_rows, dtype=np.float64)
    ls, ms, ws, psis, vols, trs = arr.T

    cum_rows = []
    for t_cut in [15, 30, 45, 75, 100, 150]:
        mask = trs <= float(t_cut)
        w_e = np.exp(-ls[mask])
        w_le = ls[mask] * w_e
        cum_rows.append(
            {
                "trace_max": t_cut,
                "ring_count": int(np.sum(mask)),
                "e_minus_L_exch_per_L": float(np.sum(w_e * (ms[mask] / ls[mask])) / np.sum(w_e)),
                "e_minus_L_letters_per_L": float(np.sum(w_e * (ws[mask] / ls[mask])) / np.sum(w_e)),
                "e_minus_L_vol_per_L": float(np.sum(w_e * (vols[mask] / ls[mask])) / np.sum(w_e)),
                "L_e_minus_L_exch_per_L": float(np.sum(w_le * (ms[mask] / ls[mask])) / np.sum(w_le)),
                "L_e_minus_L_vol_per_L": float(np.sum(w_le * (vols[mask] / ls[mask])) / np.sum(w_le)),
                "L_e_minus_L_vol_per_m": float(np.sum(w_le * (vols[mask] / ms[mask])) / np.sum(w_le)),
            }
        )

    shell_bounds = [(1.5, 4.0), (4.0, 6.0), (6.0, 7.5), (7.5, 8.5), (8.5, 9.5), (9.5, 10.05)]
    shell_rows = []
    for lo, hi in shell_bounds:
        mask = (ls >= lo) & (ls < hi)
        w_e = np.exp(-ls[mask])
        shell_rows.append(
            {
                "L_lo": lo,
                "L_hi": hi,
                "ring_count": int(np.sum(mask)),
                "exch_per_L": float(np.sum(w_e * (ms[mask] / ls[mask])) / np.sum(w_e)),
                "letters_per_L": float(np.sum(w_e * (ws[mask] / ls[mask])) / np.sum(w_e)),
                "vol_per_L": float(np.sum(w_e * (vols[mask] / ls[mask])) / np.sum(w_e)),
                "vol_per_m": float(np.sum(w_e * (vols[mask] / ms[mask])) / np.sum(w_e)),
                "median_abs_psi_per_L": float(np.median(psis[mask] / ls[mask])),
            }
        )

    out["exhaustive_b2107_census"] = {
        "ring_count_tr_le_45": int(np.sum(trs <= 45.0)),
        "ring_count_tr_le_150": int(len(rings)),
        "cumulative_cutoffs": cum_rows,
        "length_shells": shell_rows,
    }

    # ------------------------------------------------------------------
    # 3. Long Gauss-Markov stationary trajectories (Q1, Q4a, Q4b, Q4c, Q4d, Q4e)
    # ------------------------------------------------------------------
    rng_gm = np.random.default_rng(2026122601)
    gm_rows = []
    for m_exch, n_samp in [(20, 2000), (100, 2000), (400, 2000), (2000, 500), (10000, 150)]:
        exch_l = np.empty(n_samp, dtype=np.float64)
        let_l = np.empty(n_samp, dtype=np.float64)
        let_llnl = np.empty(n_samp, dtype=np.float64)
        psi_l = np.empty(n_samp, dtype=np.float64)
        amax_l = np.empty(n_samp, dtype=np.float64)
        gmean_a = np.empty(n_samp, dtype=np.float64)
        gk_emp = np.zeros(4, dtype=np.float64)
        kind_shares = np.zeros((n_samp, 3), dtype=np.float64)
        odd_w_count = 0

        for s_idx in range(n_samp):
            a = sample_gauss_word(m_exch, rng_gm)
            l_val = word_hyperbolic_length(a)
            w_val = int(np.sum(a))
            psi_val = int(np.sum(a[0::2]) - np.sum(a[1::2]))
            exch_l[s_idx] = float(m_exch) / l_val
            let_l[s_idx] = float(w_val) / l_val
            let_llnl[s_idx] = float(w_val) / (l_val * math.log(l_val))
            psi_l[s_idx] = float(abs(psi_val)) / l_val
            amax_l[s_idx] = float(int(np.max(a))) / l_val
            gmean_a[s_idx] = math.exp(float(np.mean(np.log(a.astype(np.float64)))))
            for k_val in range(1, 5):
                gk_emp[k_val - 1] += float(np.mean(a == k_val))
            odd_w_count += w_val & 1
            p_m, q_m, r_m, s_m = 1, 0, 0, 1
            c0, c1, c2 = 0, 0, 0
            for aj in a:
                am = int(aj) & 1
                p_m, q_m, r_m, s_m = (p_m * am + q_m) & 1, p_m, (r_m * am + s_m) & 1, r_m
                if p_m == 1 and r_m == 0:
                    c0 += 1
                elif p_m == 0 and r_m == 1:
                    c1 += 1
                else:
                    c2 += 1
            inv_m = 1.0 / float(m_exch)
            kind_shares[s_idx, 0] = c0 * inv_m
            kind_shares[s_idx, 1] = c1 * inv_m
            kind_shares[s_idx, 2] = c2 * inv_m

        gk_emp /= float(n_samp)
        gm_rows.append(
            {
                "m_exchanges": m_exch,
                "n_samples": n_samp,
                "exch_per_L_mean": float(np.mean(exch_l)),
                "exch_per_L_se": float(np.std(exch_l, ddof=1) / math.sqrt(float(n_samp))),
                "letters_per_L_median": float(np.median(let_l)),
                "letters_per_L_mean": float(np.mean(let_l)),
                "letters_over_L_ln_L_median": float(np.median(let_llnl)),
                "abs_psi_per_L_q25": float(np.quantile(psi_l, 0.25)),
                "abs_psi_per_L_median": float(np.median(psi_l)),
                "abs_psi_per_L_q75": float(np.quantile(psi_l, 0.75)),
                "amax_per_L_q25": float(np.quantile(amax_l, 0.25)),
                "amax_per_L_median": float(np.median(amax_l)),
                "amax_per_L_q75": float(np.quantile(amax_l, 0.75)),
                "khinchin_gmean": float(np.mean(gmean_a)),
                "gauss_kuzmin_emp_p1_to_p4": [float(x) for x in gk_emp],
                "odd_letter_parity_frac": float(odd_w_count) / float(n_samp),
                "three_kind_shares_mean": [float(x) for x in np.mean(kind_shares, axis=0)],
                "three_kind_shares_std": [float(x) for x in np.std(kind_shares, axis=0, ddof=1)],
            }
        )

    out["gauss_markov_asymptotics"] = gm_rows

    # ------------------------------------------------------------------
    # 4. Hyperbolic 3-manifold volume & lowest tone across m = 8..128
    # ------------------------------------------------------------------
    rng_geo = np.random.default_rng(2026122602)
    cap_run = 60
    cap_nz_per_syl_asymptote = 2.0 * PI * PI / float(cap_run * cap_run)
    cap_ref_l400_r60_delta = (
        float(snappy.Manifold("b++" + ("L" * 400) + ("R" * cap_run)).volume())
        - float(snappy.Manifold("b++" + ("L" * cap_run) + ("R" * cap_run)).volume())
    )
    geo_rows = []
    bs_tet_vol_group_a = []
    bs_tet_vol_group_b = []
    for m_exch, n_samp, do_lap in [(8, 80, 1), (16, 100, 1), (32, 100, 1), (64, 80, 1), (128, 60, 0)]:
        vol_l = []
        vol_m = []
        l1fv_l2 = []
        l1fv_m2 = []
        l2_over_l1 = []
        l1unw_l2 = []
        n_capped = 0
        capped_inv_l_sum = 0.0
        for s_idx in range(n_samp):
            a = sample_gauss_word(m_exch, rng_geo)
            l_val = word_hyperbolic_length(a)
            n_cap_i = int(np.sum(a > cap_run))
            n_capped += n_cap_i
            if n_cap_i > 0:
                capped_inv_l_sum += float(n_cap_i) / l_val
            a_use = np.minimum(a, cap_run)
            man = snappy.Manifold(syllables_to_snappy_str(a_use))
            v_val = float(man.volume())
            vol_l.append(v_val / l_val)
            vol_m.append(v_val / float(m_exch))
            if do_lap == 1:
                ev_fv, ev_unw, _, tvols = compute_fv_spectrum(man)
                if abs(float(np.sum(tvols)) - v_val) < 0.05 * v_val:
                    l1fv_l2.append(float(ev_fv[1]) * l_val * l_val)
                    l1fv_m2.append(float(ev_fv[1]) * float(m_exch * m_exch))
                    if ev_fv[1] > 1e-12:
                        l2_over_l1.append(float(ev_fv[2] / ev_fv[1]))
                    l1unw_l2.append(float(ev_unw[1]) * l_val * l_val)
                    if m_exch == 64:
                        if s_idx < 40:
                            bs_tet_vol_group_a.extend(tvols.tolist())
                        else:
                            bs_tet_vol_group_b.extend(tvols.tolist())

        cap_bias_nz_est = (capped_inv_l_sum / float(n_samp)) * cap_nz_per_syl_asymptote
        row = {
            "m_exchanges": m_exch,
            "n_samples": n_samp,
            "cap_run": cap_run,
            "capped_syllable_count": n_capped,
            "capped_inv_L_sum": capped_inv_l_sum,
            "cap_bias_nz_vol_per_L_est": cap_bias_nz_est,
            "vol_per_L_mean": float(np.mean(vol_l)),
            "vol_per_L_se": float(np.std(vol_l, ddof=1) / math.sqrt(float(n_samp))),
            "vol_per_L_median": float(np.median(vol_l)),
            "vol_per_m_mean": float(np.mean(vol_m)),
            "vol_per_m_se": float(np.std(vol_m, ddof=1) / math.sqrt(float(n_samp))),
            "laplacian_sample_count": int(len(l1fv_l2)),
            "l1_fv_times_L2_mean": float(np.mean(l1fv_l2)) if l1fv_l2 else 0.0,
            "l1_fv_times_L2_se": float(np.std(l1fv_l2, ddof=1) / math.sqrt(float(len(l1fv_l2)))) if len(l1fv_l2) > 1 else 0.0,
            "l1_fv_times_L2_median": float(np.median(l1fv_l2)) if l1fv_l2 else 0.0,
            "l1_fv_times_m2_mean": float(np.mean(l1fv_m2)) if l1fv_m2 else 0.0,
            "l2_over_l1_median": float(np.median(l2_over_l1)) if l2_over_l1 else 0.0,
            "l1_unw_times_L2_median": float(np.median(l1unw_l2)) if l1unw_l2 else 0.0,
        }
        geo_rows.append(row)

    # Pooled large-m (m=64 and m=128) inverse-variance weighted estimate of c_vol and v_bar_syl
    r64, r128 = geo_rows[3], geo_rows[4]
    w64_v = 1.0 / (r64["vol_per_L_se"] ** 2)
    w128_v = 1.0 / (r128["vol_per_L_se"] ** 2)
    c_vol_est = (w64_v * r64["vol_per_L_mean"] + w128_v * r128["vol_per_L_mean"]) / (w64_v + w128_v)
    c_vol_se = 1.0 / math.sqrt(w64_v + w128_v)

    w64_m = 1.0 / (r64["vol_per_m_se"] ** 2)
    w128_m = 1.0 / (r128["vol_per_m_se"] ** 2)
    v_syl_est = (w64_m * r64["vol_per_m_mean"] + w128_m * r128["vol_per_m_mean"]) / (w64_m + w128_m)
    v_syl_se = 1.0 / math.sqrt(w64_m + w128_m)

    out["hyperbolic_3manifold_scaling"] = {
        "cap_nz_per_syl_asymptote": cap_nz_per_syl_asymptote,
        "cap_ref_L400_R60_delta": cap_ref_l400_r60_delta,
        "by_exchange_count": geo_rows,
        "pooled_m64_m128_vol_per_L": c_vol_est,
        "pooled_m64_m128_vol_per_L_se": c_vol_se,
        "pooled_m64_m128_vol_per_m": v_syl_est,
        "pooled_m64_m128_vol_per_m_se": v_syl_se,
        "product_v_syl_times_exact_exch_per_L": v_syl_est * EXCH_PER_L_EXACT,
    }

    # ------------------------------------------------------------------
    # 5. Deterministic m=120 low-eigenvalue harmonic tower, Benjamini-Schramm inside view,
    #    and Guardrail-3 Mezzadri Haar unitary basis-scrambling check
    # ------------------------------------------------------------------
    rng_low = np.random.default_rng(12345)
    a_low = np.minimum(sample_gauss_word(120, rng_low), 30)
    m_low = snappy.Manifold(syllables_to_snappy_str(a_low))
    ev_low_all, _, _, _ = compute_fv_spectrum(m_low)
    evs_low = ev_low_all[1:]
    low_ratios = [float(evs_low[k] / evs_low[0]) for k in range(6)]

    ds_profile = []
    for tau in [0.02, 0.1, 1.0, 5.0, 20.0, 100.0]:
        w_t = np.exp(-tau * evs_low)
        z_t = float(np.sum(w_t))
        dz_t = float(np.sum(evs_low * w_t))
        ds_full = 2.0 * tau * dz_t / (1.0 + z_t)
        ds_profile.append({"tau": tau, "d_s_full": ds_full})

    # Inside Benjamini-Schramm universality: compare independent halves of m=64 ensemble
    arr_a = np.sort(np.array(bs_tet_vol_group_a, dtype=np.float64))
    arr_b = np.sort(np.array(bs_tet_vol_group_b, dtype=np.float64))
    q_grid = [0.1, 0.25, 0.5, 0.75, 0.9]
    qa = [float(np.quantile(arr_a, q)) for q in q_grid]
    qb = [float(np.quantile(arr_b, q)) for q in q_grid]
    # Exact two-sample empirical CDF max distance (KS statistic)
    all_pts = np.union1d(arr_a, arr_b)
    cdf_a = np.searchsorted(arr_a, all_pts, side="right") / float(len(arr_a))
    cdf_b = np.searchsorted(arr_b, all_pts, side="right") / float(len(arr_b))
    ks_dist = float(np.max(np.abs(cdf_a - cdf_b)))

    # Guardrail-3 Mezzadri Haar unitary basis-scrambling check on non-scalar FV operator (L^5 R, ntet=6)
    m_haar = snappy.Manifold("b++LLLLLR")
    ev_h_orig, _, op_h, _ = compute_fv_spectrum(m_haar)
    rng_h = np.random.default_rng(2026122603)
    max_haar_spec_diff = 0.0
    min_nonscalar_sep = 1e9
    for _ in range(12):
        u_h = mezzadri_haar_unitary(op_h.shape[0], rng_h)
        op_rot = u_h @ op_h @ u_h.conj().T
        sep = float(np.linalg.norm(op_rot - op_h, ord="fro"))
        min_nonscalar_sep = min(min_nonscalar_sep, sep)
        ev_rot = np.linalg.eigvalsh(op_rot)
        max_haar_spec_diff = max(max_haar_spec_diff, float(np.max(np.abs(ev_rot - ev_h_orig))))

    out["inside_view_and_low_tower"] = {
        "m120_syllables": [int(x) for x in a_low.tolist()],
        "m120_ntet": int(m_low.num_tetrahedra()),
        "m120_L": word_hyperbolic_length(a_low),
        "m120_volume": float(m_low.volume()),
        "m120_lowest_6_nonzero_eigs": [float(evs_low[k]) for k in range(6)],
        "m120_ratios_to_lambda1": low_ratios,
        "m120_heat_kernel_ds": ds_profile,
        "bs_group_a_tet_count": int(len(arr_a)),
        "bs_group_b_tet_count": int(len(arr_b)),
        "bs_group_a_mean_tet_vol": float(np.mean(arr_a)),
        "bs_group_b_mean_tet_vol": float(np.mean(arr_b)),
        "bs_quantile_grid": q_grid,
        "bs_group_a_quantiles": qa,
        "bs_group_b_quantiles": qb,
        "bs_two_half_ks_distance": ks_dist,
        "haar_trials": 12,
        "haar_min_nonscalar_frobenius_sep": min_nonscalar_sep,
        "haar_max_eigenvalue_diff": max_haar_spec_diff,
    }

    out_path = Path(__file__).resolve().parent / "m74_typical_history_results.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
