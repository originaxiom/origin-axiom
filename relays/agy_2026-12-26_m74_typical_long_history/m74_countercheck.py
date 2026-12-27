#!/usr/bin/env python3
"""Zero-trust disjoint countercheck for Card M74 (P-961).

Zero shared imports with m74_typical_history_producer.py.
Uses only Python stdlib, numpy, and snappy.
Independently re-derives exact constants, re-enumerates primitive rings via a
disjoint BFS + L^a R^b pair-matrix algorithm, independently recomputes SnapPy
volumes, Mobius-invariant FV spectra, Benjamini-Schramm local tetrahedron volume
statistics, and Haar unitary invariance, while enforcing strict schema,
finiteness, no-bool, crash-free malformed-input handling, and tight consistency gates.
"""

import warnings

warnings.filterwarnings("ignore", category=UserWarning, module="plink")

import json
import math
from pathlib import Path
import sys
import numpy as np
import snappy


def load_json_safe(path):
    try:
        raw = path.read_text(encoding="utf-8")
        obj = json.loads(raw)
    except (OSError, UnicodeDecodeError, ValueError, TypeError, OverflowError, RecursionError):
        return None
    return obj


def scan_no_bools(root):
    """Iterative stack-based scan rejecting any bool anywhere in JSON."""
    stack = [root]
    while stack:
        cur = stack.pop()
        if isinstance(cur, bool):
            return 1
        if isinstance(cur, dict):
            for k, v in cur.items():
                if isinstance(k, bool) or isinstance(v, bool):
                    return 1
                stack.append(v)
        elif isinstance(cur, list):
            for item in cur:
                if isinstance(item, bool):
                    return 1
                stack.append(item)
    return 0


def is_clean_float(val, bound=1e9):
    if isinstance(val, bool) or not isinstance(val, (int, float)):
        return False
    try:
        fv = float(val)
    except (OverflowError, ValueError):
        return False
    return math.isfinite(fv) and abs(fv) <= bound


def is_clean_int(val, lo=-10**9, hi=10**9):
    if isinstance(val, bool) or not isinstance(val, int):
        return False
    return lo <= val <= hi


def check_exact_keys(d, expected_keys):
    if not isinstance(d, dict):
        return 1
    if set(d.keys()) != set(expected_keys):
        return 1
    return 0


def independent_khinchin():
    """Direct series evaluation of Khinchin's constant via Euler-Maclaurin accelerated log2 sum."""
    n_cut = 40000
    ns = np.arange(1, n_cut, dtype=np.float64)
    s_head = float(np.sum(np.log2(ns) * np.log1p(1.0 / (ns * (ns + 2.0)))))
    a_lo = float(n_cut) - 0.5
    ln2 = math.log(2.0)
    tail = (math.log(a_lo) + 1.0) / (a_lo * ln2) - (2.0 * math.log(a_lo) + 1.0) / (2.0 * a_lo * a_lo * ln2)
    return math.exp(s_head + tail)


def independent_v3_and_voct():
    """Compute v3 = 3/2 * Cl_2(pi/3) and v_oct = 4 * G independently via alternating series."""
    k1 = np.arange(0, 4000, dtype=np.float64)
    sgn1 = np.where((np.arange(0, 4000) % 2) == 0, 1.0, -1.0)
    g_part = float(np.sum(sgn1 / ((2.0 * k1 + 1.0) ** 2)))
    g_val = g_part + 0.5 / (8001.0 ** 2)
    j = np.arange(0, 8000, dtype=np.float64)
    s_chi3 = float(np.sum(1.0 / ((3.0 * j + 1.0) ** 2) - 1.0 / ((3.0 * j + 2.0) ** 2)))
    s_chi3 += 1.0 / (27.0 * (8000.0 ** 2))
    v3_val = 1.5 * (math.sqrt(3.0) / 2.0) * s_chi3
    return v3_val, 4.0 * g_val


def independent_ring_enumeration(t_max):
    """Disjoint BFS enumeration of primitive cyclic {L, R} rings via L^a R^b pair blocks."""
    seen = {}
    queue = [(1, 0, 0, 1, ())]
    while queue:
        next_q = []
        for p, q, r, s, seq in queue:
            a = 1
            while True:
                tr_b1 = (p * a + q) + p + r * a + s
                if tr_b1 > t_max:
                    break
                b = 1
                while True:
                    m00 = p * (1 + a * b) + q * b
                    m01 = p * a + q
                    m10 = r * (1 + a * b) + s * b
                    m11 = r * a + s
                    tr = m00 + m11
                    if tr > t_max:
                        break
                    new_seq = seq + (a, b)
                    n = len(new_seq)
                    prim = 1
                    for d in range(2, n, 2):
                        if n % d == 0 and new_seq == new_seq[:d] * (n // d):
                            prim = 0
                            break
                    if prim == 1:
                        canon = min(new_seq[i:] + new_seq[:i] for i in range(0, n, 2))
                        seen[canon] = tr
                    if (m00 + m01) + m00 + m10 + m11 <= t_max:
                        next_q.append((m00, m01, m10, m11, new_seq))
                    b += 1
                a += 1
        queue = next_q
    return sorted(seen.items())


def independent_length_from_syllables(seq):
    """Exact log-domain trace calculation using L^a R^b pair matrices."""
    m = np.eye(2, dtype=np.float64)
    log_s = 0.0
    for idx in range(0, len(seq), 2):
        a = float(seq[idx])
        b = float(seq[idx + 1])
        step = np.array([[1.0 + a * b, a], [b, 1.0]], dtype=np.float64)
        m = m @ step
        sc = float(np.max(np.abs(m)))
        if sc > 1e80:
            m /= sc
            log_s += math.log(sc)
    tr = float(m[0, 0] + m[1, 1])
    if log_s == 0.0 and tr < 1e8:
        return 2.0 * math.acosh(0.5 * tr)
    return 2.0 * (log_s + math.log(tr))


def independent_tet_vol_and_dist(z):
    """Disjoint computation of ideal tet volume (composite Simpson) & Mobius face distance."""
    def lob(theta):
        if theta <= 1e-14 or theta >= math.pi - 1e-14:
            return 0.0
        sgn = 1.0
        th = theta
        if th > 0.5 * math.pi:
            th = math.pi - th
            sgn = -1.0
        n_pan = 256
        h = th / float(n_pan)
        ts = np.linspace(0.0, th, n_pan + 1, dtype=np.float64)
        vals = np.empty(n_pan + 1, dtype=np.float64)
        vals[0] = 0.0
        vals[1:] = np.log(np.sin(ts[1:]) / ts[1:])
        simp = (h / 3.0) * (
            vals[0]
            + vals[-1]
            + 4.0 * float(np.sum(vals[1:-1:2]))
            + 2.0 * float(np.sum(vals[2:-2:2]))
        )
        return sgn * (th * (1.0 - math.log(2.0 * th)) - simp)

    ang1 = math.atan2(z.imag, z.real)
    z2 = 1.0 / (1.0 - z)
    ang2 = math.atan2(z2.imag, z2.real)
    z3 = 1.0 - 1.0 / z
    ang3 = math.atan2(z3.imag, z3.real)
    vol = lob(ang1) + lob(ang2) + lob(ang3)

    # Explicit V_4 involutions in PSL(2, C) fixing the unique Mobius barycenter
    a1 = np.array([[0.0, z], [1.0, 0.0]], dtype=np.complex128) / np.sqrt(-z)
    a2 = np.array([[z, -z], [1.0, -z]], dtype=np.complex128) / np.sqrt(-z * (z - 1.0))
    a3 = np.array([[1.0, -z], [1.0, -1.0]], dtype=np.complex128) / np.sqrt(z - 1.0)
    h_mat = np.eye(2, dtype=np.complex128) + a1 @ a1.conj().T + a2 @ a2.conj().T + a3 @ a3.conj().T
    det_h = float(np.real(h_mat[0, 0] * h_mat[1, 1] - h_mat[0, 1] * h_mat[1, 0]))
    h_mat /= math.sqrt(max(det_h, 1e-300))
    t_h = 1.0 / float(np.real(h_mat[1, 1]))
    w_h = h_mat[0, 1] * t_h
    dist = math.asinh(abs(w_h.imag) / t_h)
    return vol, dist


def independent_fv_spectrum(manifold):
    """Independent parsing of SnapPy triangulation + FV generalized spectrum."""
    txt = manifold._to_string()
    ntet = manifold.num_tetrahedra()
    lines = txt.splitlines()
    pos = 0
    while pos < len(lines) and lines[pos].strip() != str(ntet):
        pos += 1
    pos += 1
    adj = []
    while len(adj) < ntet and pos < len(lines):
        toks = lines[pos].strip().split()
        if len(toks) == 4 and all(t.isdigit() for t in toks):
            adj.append([int(t) for t in toks])
            pos += 1
            while pos < len(lines) and lines[pos].strip() != "":
                pos += 1
        else:
            pos += 1
    shapes = [complex(z) for z in manifold.tetrahedra_shapes("rect")]
    vols = np.zeros(ntet, dtype=np.float64)
    dists = np.zeros(ntet, dtype=np.float64)
    for i, z in enumerate(shapes):
        v, d = independent_tet_vol_and_dist(z)
        vols[i] = max(v, 1e-12)
        dists[i] = max(d, 1e-12)
    l_fv = np.zeros((ntet, ntet), dtype=np.float64)
    l_unw = np.zeros((ntet, ntet), dtype=np.float64)
    for i in range(ntet):
        for nb in adj[i]:
            if nb != i:
                w = math.pi / (dists[i] + dists[nb])
                l_fv[i, i] += 0.5 * w
                l_fv[nb, nb] += 0.5 * w
                l_fv[i, nb] -= 0.5 * w
                l_fv[nb, i] -= 0.5 * w
                l_unw[i, i] += 0.5
                l_unw[nb, nb] += 0.5
                l_unw[i, nb] -= 0.5
                l_unw[nb, i] -= 0.5
    d_inv = 1.0 / np.sqrt(vols)
    sym_op = (l_fv * d_inv[:, None]) * d_inv[None, :]
    return np.linalg.eigvalsh(sym_op), np.linalg.eigvalsh(l_unw), sym_op, vols


def sample_independent_gauss(m, rng):
    """Disjoint stationary Gauss chain via independent seed."""
    y = math.exp(math.log(2.0) * float(rng.random())) - 1.0
    out = []
    for _ in range(m):
        u = min(float(rng.random()), 1.0 - 1e-15)
        k = int(math.floor(u * (1.0 + y) / (1.0 - u))) + 1
        out.append(k)
        y = 1.0 / (float(k) + y)
    return out


def main():
    base = Path(__file__).resolve().parent
    src_path = base / "m74_typical_history_results.json"
    out_path = base / "m74_countercheck_results.json"

    discrepancies = []

    def fail(msg):
        discrepancies.append(msg)

    data = load_json_safe(src_path)
    if data is None or not isinstance(data, dict):
        report = {"discrepancy_count": 1, "discrepancies": ["invalid_or_unreadable_json"]}
        out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        sys.exit(1)

    if scan_no_bools(data) != 0:
        fail("json_contains_boolean_value")

    top_keys = [
        "exact_hand_constants",
        "benchmarks",
        "exhaustive_b2107_census",
        "gauss_markov_asymptotics",
        "hyperbolic_3manifold_scaling",
        "inside_view_and_low_tower",
    ]
    if check_exact_keys(data, top_keys) != 0:
        fail("top_level_key_mismatch")

    if discrepancies:
        report = {"discrepancy_count": len(discrepancies), "discrepancies": discrepancies}
        out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        sys.exit(1)

    pi = math.pi
    ln2 = math.log(2.0)
    phi = 0.5 * (1.0 + math.sqrt(5.0))
    v3_ind, voct_ind = independent_v3_and_voct()
    k0_ind = independent_khinchin()
    exch_exact = 6.0 * ln2 / (pi * pi)
    cauchy_exact = 3.0 / pi
    cauchy_q25_exact = cauchy_exact * math.tan(pi / 8.0)
    cauchy_q75_exact = cauchy_exact * math.tan(3.0 * pi / 8.0)
    frechet_med_exact = 6.0 / (pi * pi * ln2)

    # ------------------------------------------------------------------
    # 1. Independently check all exact hand constants
    # ------------------------------------------------------------------
    ehc = data["exact_hand_constants"]
    ehc_keys = [
        "exchanges_per_L",
        "pairs_per_L",
        "letters_over_L_ln_L",
        "cauchy_scale_psi_over_L",
        "cauchy_abs_q25",
        "cauchy_abs_q75",
        "frechet_amax_per_L_median",
        "khinchin_K0",
        "gauss_kuzmin_p1_to_p4",
        "v3_regular_ideal_tet",
        "v_oct_regular_ideal_oct",
        "vol_per_L_lr_floor_ref",
        "vol_per_L_upper_bound",
        "L_lr_exact",
        "vol_m004_exact",
    ]
    if check_exact_keys(ehc, ehc_keys) != 0:
        fail("exact_hand_constants_key_mismatch")
    else:
        expected_scalars = {
            "exchanges_per_L": (exch_exact, 1e-12),
            "pairs_per_L": (3.0 * ln2 / (pi * pi), 1e-12),
            "letters_over_L_ln_L": (6.0 / (pi * pi), 1e-12),
            "cauchy_scale_psi_over_L": (cauchy_exact, 1e-12),
            "cauchy_abs_q25": (cauchy_q25_exact, 1e-12),
            "cauchy_abs_q75": (cauchy_q75_exact, 1e-12),
            "frechet_amax_per_L_median": (frechet_med_exact, 1e-12),
            "khinchin_K0": (k0_ind, 1e-8),
            "v3_regular_ideal_tet": (v3_ind, 1e-8),
            "v_oct_regular_ideal_oct": (voct_ind, 1e-8),
            "vol_per_L_lr_floor_ref": (v3_ind * exch_exact, 1e-8),
            "vol_per_L_upper_bound": (voct_ind * exch_exact, 1e-8),
            "L_lr_exact": (4.0 * math.log(phi), 1e-12),
            "vol_m004_exact": (2.0 * v3_ind, 1e-8),
        }
        for k, (ref, tol) in expected_scalars.items():
            if not is_clean_float(ehc[k]) or abs(float(ehc[k]) - ref) > tol:
                fail(f"ehc_mismatch:{k}")
        gk_list = ehc["gauss_kuzmin_p1_to_p4"]
        if not isinstance(gk_list, list) or len(gk_list) != 4:
            fail("ehc_gk_shape")
        else:
            for idx in range(4):
                n_v = idx + 1
                ref_gk = math.log((n_v + 1) ** 2 / float(n_v * (n_v + 2))) / ln2
                if not is_clean_float(gk_list[idx]) or abs(float(gk_list[idx]) - ref_gk) > 1e-12:
                    fail(f"ehc_gk_mismatch:{n_v}")

    # ------------------------------------------------------------------
    # 2. Independently check benchmarks, Mobius invariance, & Whitehead L^a R series
    # ------------------------------------------------------------------
    bm = data["benchmarks"]
    bm_keys = [
        "L_lr_computed",
        "vol_lr_computed",
        "vol_llrr_computed",
        "vol_llrr_minus_v_oct",
        "reg_tet_face_dist",
        "reg_tet_face_dist_err",
        "max_mobius_perm_diff",
        "whitehead_L_a_R_series",
    ]
    if check_exact_keys(bm, bm_keys) != 0:
        fail("benchmarks_key_mismatch")
    else:
        l_lr_ref = independent_length_from_syllables([1, 1])
        vol_lr_ref = float(snappy.Manifold("b++LR").volume())
        vol_llrr_ref = float(snappy.Manifold("b++LLRR").volume())
        z_reg = complex(0.5, math.sqrt(3.0) / 2.0)
        _, d_reg_ref = independent_tet_vol_and_dist(z_reg)
        # Independently check Mobius permutation invariance across 4 distinct shapes!
        ind_mobius_diff = 0.0
        for z_t in [z_reg, 1j, complex(1.0, 0.02), complex(0.4, 3.5)]:
            _, d1 = independent_tet_vol_and_dist(z_t)
            _, d2 = independent_tet_vol_and_dist(1.0 / (1.0 - z_t))
            _, d3 = independent_tet_vol_and_dist(1.0 - 1.0 / z_t)
            ind_mobius_diff = max(ind_mobius_diff, abs(d1 - d2), abs(d1 - d3))
        if ind_mobius_diff > 1e-12:
            fail("bm_ind_mobius_perm")
        if not is_clean_float(bm["L_lr_computed"]) or abs(float(bm["L_lr_computed"]) - l_lr_ref) > 1e-12:
            fail("bm_L_lr")
        if not is_clean_float(bm["vol_lr_computed"]) or abs(float(bm["vol_lr_computed"]) - vol_lr_ref) > 1e-9:
            fail("bm_vol_lr")
        if abs(vol_lr_ref - 2.0 * v3_ind) > 1e-7:
            fail("bm_vol_lr_exact")
        if not is_clean_float(bm["vol_llrr_computed"]) or abs(float(bm["vol_llrr_computed"]) - vol_llrr_ref) > 1e-9:
            fail("bm_vol_llrr")
        elif not is_clean_float(bm["vol_llrr_minus_v_oct"]) or abs(float(bm["vol_llrr_minus_v_oct"]) - abs(float(bm["vol_llrr_computed"]) - voct_ind)) > 1e-8:
            fail("bm_vol_llrr_diff")
        if not is_clean_float(bm["vol_llrr_minus_v_oct"]) or float(bm["vol_llrr_minus_v_oct"]) < 0.0 or float(bm["vol_llrr_minus_v_oct"]) > 1e-8:
            fail("bm_vol_llrr_diff_bound")
        if not is_clean_float(bm["reg_tet_face_dist"]) or abs(float(bm["reg_tet_face_dist"]) - d_reg_ref) > 1e-12:
            fail("bm_reg_tet_dist")
        elif not is_clean_float(bm["reg_tet_face_dist_err"]) or abs(float(bm["reg_tet_face_dist_err"]) - abs(float(bm["reg_tet_face_dist"]) - 0.5 * ln2)) > 1e-12:
            fail("bm_reg_tet_dist_err")
        if not is_clean_float(bm["reg_tet_face_dist_err"]) or float(bm["reg_tet_face_dist_err"]) < 0.0 or float(bm["reg_tet_face_dist_err"]) > 1e-12:
            fail("bm_reg_tet_dist_err_bound")
        if not is_clean_float(bm["max_mobius_perm_diff"]) or float(bm["max_mobius_perm_diff"]) < 0.0 or float(bm["max_mobius_perm_diff"]) > 1e-12:
            fail("bm_mobius_perm")

        wh_rows = bm["whitehead_L_a_R_series"]
        expected_as = [1, 2, 3, 5, 8, 12, 16, 20, 30, 50]
        wh_keys = [
            "a", "ntet", "L", "volume", "volume_l5a1_match_err",
            "v_sum_bloch_wigner", "lambda1_fv", "lambda1_unw", "systole", "systole_times_a2",
        ]
        if not isinstance(wh_rows, list) or len(wh_rows) != len(expected_as):
            fail("bm_whitehead_len")
        else:
            last_row_ok = 0
            for idx_w, (row, a_exp) in enumerate(zip(wh_rows, expected_as)):
                if check_exact_keys(row, wh_keys) != 0:
                    fail(f"bm_wh_keys:{a_exp}")
                    continue
                if not is_clean_int(row["a"]) or row["a"] != a_exp:
                    fail(f"bm_wh_a:{a_exp}")
                    continue
                if not is_clean_int(row["ntet"]) or row["ntet"] != a_exp + 1:
                    fail(f"bm_wh_ntet:{a_exp}")
                l_ref = independent_length_from_syllables([a_exp, 1])
                if not is_clean_float(row["L"]) or abs(float(row["L"]) - l_ref) > 1e-12:
                    fail(f"bm_wh_L:{a_exp}")
                m_w = snappy.Manifold("b++" + ("L" * a_exp) + "R")
                v_ref = float(m_w.volume())
                ev_f, ev_u, _, tv_ref = independent_fv_spectrum(m_w)
                if not is_clean_float(row["volume"]) or abs(float(row["volume"]) - v_ref) > 1e-8:
                    fail(f"bm_wh_vol:{a_exp}")
                m_l5 = snappy.Manifold("L5a1")
                m_l5.dehn_fill((a_exp, 1), 1)
                v_l5 = float(m_l5.volume())
                sys_ref = float(m_l5.cusp_info(1)["core_length"].real)
                if not is_clean_float(row["volume_l5a1_match_err"]) or float(row["volume_l5a1_match_err"]) < 0.0 or float(row["volume_l5a1_match_err"]) > 1e-9 or abs(v_ref - v_l5) > 1e-9:
                    fail(f"bm_wh_l5a1_err:{a_exp}")
                if not is_clean_float(row["v_sum_bloch_wigner"]) or abs(float(row["v_sum_bloch_wigner"]) - float(np.sum(tv_ref))) > 1e-8:
                    fail(f"bm_wh_vsum:{a_exp}")
                if not is_clean_float(row["lambda1_fv"]) or abs(float(row["lambda1_fv"]) - float(ev_f[1])) > 1e-8:
                    fail(f"bm_wh_l1fv:{a_exp}")
                if not is_clean_float(row["lambda1_unw"]) or abs(float(row["lambda1_unw"]) - float(ev_u[1])) > 1e-9:
                    fail(f"bm_wh_l1unw:{a_exp}")
                if not is_clean_float(row["systole"]) or abs(float(row["systole"]) - sys_ref) > 1e-9:
                    fail(f"bm_wh_sys:{a_exp}")
                elif not is_clean_float(row["systole_times_a2"]) or abs(float(row["systole_times_a2"]) - float(row["systole"]) * float(a_exp * a_exp)) > 1e-9:
                    fail(f"bm_wh_sys_a2:{a_exp}")
                if not is_clean_float(row["systole_times_a2"]):
                    fail(f"bm_wh_sys_a2_type:{a_exp}")
                if idx_w == len(expected_as) - 1:
                    last_row_ok = 1
            if last_row_ok == 1:
                last_r = wh_rows[-1]
                if is_clean_float(last_r["lambda1_fv"]) and float(last_r["lambda1_fv"]) < 15.0:
                    fail("bm_wh_l1fv_not_o1")
                if is_clean_float(last_r["lambda1_unw"]) and float(last_r["lambda1_unw"]) > 0.05:
                    fail("bm_wh_l1unw_not_small")

    # ------------------------------------------------------------------
    # 3. Independently re-enumerate ALL primitive rings tr <= 150 and check census
    # ------------------------------------------------------------------
    cen = data["exhaustive_b2107_census"]
    cen_keys = ["ring_count_tr_le_45", "ring_count_tr_le_150", "cumulative_cutoffs", "length_shells"]
    cnt45 = 0
    cnt150 = 0
    if check_exact_keys(cen, cen_keys) != 0:
        fail("census_key_mismatch")
    else:
        ind_rings = independent_ring_enumeration(150)
        ind_rows = []
        for seq, tr in ind_rings:
            l_v = 2.0 * math.acosh(0.5 * float(tr))
            m_v = float(len(seq))
            w_v = float(sum(seq))
            psi_v = float(abs(sum(seq[0::2]) - sum(seq[1::2])))
            s_str = "b++" + "".join(("L" if i % 2 == 0 else "R") * int(aj) for i, aj in enumerate(seq))
            v_v = float(snappy.Manifold(s_str).volume())
            ind_rows.append((l_v, m_v, w_v, psi_v, v_v, float(tr)))
        ind_arr = np.array(ind_rows, dtype=np.float64)
        ls, ms, ws, psis, vols, trs = ind_arr.T

        cnt45 = int(np.sum(trs <= 45.0))
        cnt150 = int(len(ind_rings))
        if not is_clean_int(cen["ring_count_tr_le_45"]) or cen["ring_count_tr_le_45"] != 291 or cnt45 != 291:
            fail("census_count_45")
        if not is_clean_int(cen["ring_count_tr_le_150"]) or cen["ring_count_tr_le_150"] != cnt150:
            fail("census_count_150")

        cum_list = cen["cumulative_cutoffs"]
        expected_ts = [15, 30, 45, 75, 100, 150]
        cum_keys = [
            "trace_max", "ring_count", "e_minus_L_exch_per_L", "e_minus_L_letters_per_L",
            "e_minus_L_vol_per_L", "L_e_minus_L_exch_per_L", "L_e_minus_L_vol_per_L", "L_e_minus_L_vol_per_m",
        ]
        if not isinstance(cum_list, list) or len(cum_list) != len(expected_ts):
            fail("census_cum_len")
        else:
            for row, t_cut in zip(cum_list, expected_ts):
                if check_exact_keys(row, cum_keys) != 0:
                    fail(f"census_cum_keys:{t_cut}")
                    continue
                mask = trs <= float(t_cut)
                w_e = np.exp(-ls[mask])
                w_le = ls[mask] * w_e
                if not is_clean_int(row["trace_max"]) or row["trace_max"] != t_cut:
                    fail(f"census_cum_tmax:{t_cut}")
                if not is_clean_int(row["ring_count"]) or row["ring_count"] != int(np.sum(mask)):
                    fail(f"census_cum_rcnt:{t_cut}")
                refs = {
                    "e_minus_L_exch_per_L": float(np.sum(w_e * (ms[mask] / ls[mask])) / np.sum(w_e)),
                    "e_minus_L_letters_per_L": float(np.sum(w_e * (ws[mask] / ls[mask])) / np.sum(w_e)),
                    "e_minus_L_vol_per_L": float(np.sum(w_e * (vols[mask] / ls[mask])) / np.sum(w_e)),
                    "L_e_minus_L_exch_per_L": float(np.sum(w_le * (ms[mask] / ls[mask])) / np.sum(w_le)),
                    "L_e_minus_L_vol_per_L": float(np.sum(w_le * (vols[mask] / ls[mask])) / np.sum(w_le)),
                    "L_e_minus_L_vol_per_m": float(np.sum(w_le * (vols[mask] / ms[mask])) / np.sum(w_le)),
                }
                for k, rv in refs.items():
                    if not is_clean_float(row[k]) or abs(float(row[k]) - rv) > 1e-8:
                        fail(f"census_cum_val:{t_cut}:{k}")

        sh_list = cen["length_shells"]
        sh_bounds = [(1.5, 4.0), (4.0, 6.0), (6.0, 7.5), (7.5, 8.5), (8.5, 9.5), (9.5, 10.05)]
        sh_keys = ["L_lo", "L_hi", "ring_count", "exch_per_L", "letters_per_L", "vol_per_L", "vol_per_m", "median_abs_psi_per_L"]
        if not isinstance(sh_list, list) or len(sh_list) != len(sh_bounds):
            fail("census_shell_len")
        else:
            for row, (lo, hi) in zip(sh_list, sh_bounds):
                if check_exact_keys(row, sh_keys) != 0:
                    fail(f"census_sh_keys:{lo}")
                    continue
                if not is_clean_float(row["L_lo"]) or abs(float(row["L_lo"]) - lo) > 1e-12:
                    fail(f"census_sh_lo:{lo}")
                if not is_clean_float(row["L_hi"]) or abs(float(row["L_hi"]) - hi) > 1e-12:
                    fail(f"census_sh_hi:{lo}")
                mask = (ls >= lo) & (ls < hi)
                w_e = np.exp(-ls[mask])
                if not is_clean_int(row["ring_count"]) or row["ring_count"] != int(np.sum(mask)):
                    fail(f"census_sh_cnt:{lo}")
                refs = {
                    "exch_per_L": float(np.sum(w_e * (ms[mask] / ls[mask])) / np.sum(w_e)),
                    "letters_per_L": float(np.sum(w_e * (ws[mask] / ls[mask])) / np.sum(w_e)),
                    "vol_per_L": float(np.sum(w_e * (vols[mask] / ls[mask])) / np.sum(w_e)),
                    "vol_per_m": float(np.sum(w_e * (vols[mask] / ms[mask])) / np.sum(w_e)),
                    "median_abs_psi_per_L": float(np.median(psis[mask] / ls[mask])),
                }
                for k, rv in refs.items():
                    if not is_clean_float(row[k]) or abs(float(row[k]) - rv) > 1e-8:
                        fail(f"census_sh_val:{lo}:{k}")

    # ------------------------------------------------------------------
    # 4. Independently check Gauss-Markov asymptotics with tight law gates
    # ------------------------------------------------------------------
    gm_list = data["gauss_markov_asymptotics"]
    gm_expected_ms = [(20, 2000), (100, 2000), (400, 2000), (2000, 500), (10000, 150)]
    gm_keys = [
        "m_exchanges", "n_samples", "exch_per_L_mean", "exch_per_L_se",
        "letters_per_L_median", "letters_per_L_mean", "letters_over_L_ln_L_median",
        "abs_psi_per_L_q25", "abs_psi_per_L_median", "abs_psi_per_L_q75",
        "amax_per_L_q25", "amax_per_L_median", "amax_per_L_q75",
        "khinchin_gmean", "gauss_kuzmin_emp_p1_to_p4",
        "odd_letter_parity_frac", "three_kind_shares_mean", "three_kind_shares_std",
    ]
    if not isinstance(gm_list, list) or len(gm_list) != len(gm_expected_ms):
        fail("gm_len")
    else:
        prev_med_w = 0.0
        for row, (m_exp, n_exp) in zip(gm_list, gm_expected_ms):
            if check_exact_keys(row, gm_keys) != 0:
                fail(f"gm_keys:{m_exp}")
                continue
            if not is_clean_int(row["m_exchanges"]) or row["m_exchanges"] != m_exp:
                fail(f"gm_m:{m_exp}")
            if not is_clean_int(row["n_samples"]) or row["n_samples"] != n_exp:
                fail(f"gm_n:{m_exp}")
            float_ok = 1
            for fk in [
                "exch_per_L_mean", "exch_per_L_se", "letters_per_L_median",
                "letters_per_L_mean", "letters_over_L_ln_L_median",
                "abs_psi_per_L_q25", "abs_psi_per_L_median", "abs_psi_per_L_q75",
                "amax_per_L_q25", "amax_per_L_median", "amax_per_L_q75",
                "khinchin_gmean", "odd_letter_parity_frac",
            ]:
                if not is_clean_float(row[fk]) or float(row[fk]) <= 0.0:
                    fail(f"gm_float:{m_exp}:{fk}")
                    float_ok = 0
            if not isinstance(row["gauss_kuzmin_emp_p1_to_p4"], list) or len(row["gauss_kuzmin_emp_p1_to_p4"]) != 4:
                fail(f"gm_gk_len:{m_exp}")
            else:
                for idx, pv in enumerate(row["gauss_kuzmin_emp_p1_to_p4"]):
                    ref_p = math.log2(1.0 + 1.0 / ((idx + 1) * (idx + 3)))
                    if not is_clean_float(pv) or abs(float(pv) - ref_p) > 0.015:
                        fail(f"gm_gk_val:{m_exp}:{idx}")
            if not isinstance(row["three_kind_shares_mean"], list) or len(row["three_kind_shares_mean"]) != 3:
                fail(f"gm_3k_len:{m_exp}")
            elif not all(is_clean_float(x) for x in row["three_kind_shares_mean"]):
                fail(f"gm_3k_vals:{m_exp}")
            else:
                s3 = sum(float(x) for x in row["three_kind_shares_mean"])
                if abs(s3 - 1.0) > 1e-12:
                    fail(f"gm_3k_sum:{m_exp}")
                for x in row["three_kind_shares_mean"]:
                    if abs(float(x) - 1.0 / 3.0) > 0.02:
                        fail(f"gm_3k_third:{m_exp}")
            if not isinstance(row["three_kind_shares_std"], list) or len(row["three_kind_shares_std"]) != 3:
                fail(f"gm_3ks_len:{m_exp}")
            else:
                lo_s = 0.08 / math.sqrt(float(m_exp))
                hi_s = 0.45 / math.sqrt(float(m_exp))
                for x in row["three_kind_shares_std"]:
                    if not is_clean_float(x) or not (lo_s <= float(x) <= hi_s):
                        fail(f"gm_3ks_scale:{m_exp}")
            if float_ok == 0:
                continue
            # Tight theoretical law checks on Cauchy quartiles, Frechet quantiles, and logarithmic letter growth
            pq25, pmed, pq75 = float(row["abs_psi_per_L_q25"]), float(row["abs_psi_per_L_median"]), float(row["abs_psi_per_L_q75"])
            if not (pq25 < pmed < pq75):
                fail(f"gm_psi_q_order:{m_exp}")
            if abs(pq25 - cauchy_q25_exact) > 0.15 or abs(pmed - cauchy_exact) > 0.25 or abs(pq75 - cauchy_q75_exact) > 0.85:
                fail(f"gm_cauchy_law:{m_exp}")
            aq25, amed, aq75 = float(row["amax_per_L_q25"]), float(row["amax_per_L_median"]), float(row["amax_per_L_q75"])
            if not (aq25 < amed < aq75):
                fail(f"gm_amax_q_order:{m_exp}")
            if not (0.25 <= aq25 <= 0.70) or abs(amed - frechet_med_exact) > 0.25 or not (1.10 <= aq75 <= 3.50):
                fail(f"gm_frechet_law:{m_exp}")
            wmed, wmean, wllnl = float(row["letters_per_L_median"]), float(row["letters_per_L_mean"]), float(row["letters_over_L_ln_L_median"])
            if wmean < wmed or wmean > 200.0:
                fail(f"gm_let_mean_range:{m_exp}")
            if wmed <= prev_med_w:
                fail(f"gm_let_not_growing:{m_exp}")
            prev_med_w = wmed
            # Consistency between W/L median and W/(L ln L) median at typical L_typ = m / exch_exact
            l_typ = float(m_exp) / exch_exact
            if abs(wmed / math.log(l_typ) - wllnl) > 0.08:
                fail(f"gm_let_llnl_consistency:{m_exp}")
            if abs(wllnl - 6.0 / (pi * pi)) > 0.08:
                fail(f"gm_llnl:{m_exp}")
            if abs(float(row["odd_letter_parity_frac"]) - 0.5) > 0.12:
                fail(f"gm_odd_parity:{m_exp}")
            if abs(float(row["khinchin_gmean"]) - k0_ind) > (0.15 if m_exp == 20 else 0.04):
                fail(f"gm_khinchin:{m_exp}")
            tol_e = 0.025 if m_exp == 20 else (0.008 if m_exp == 100 else 0.003)
            if abs(float(row["exch_per_L_mean"]) - exch_exact) > tol_e:
                fail(f"gm_exch_conv:{m_exp}")
            mn_sqrt = math.sqrt(float(m_exp * n_exp))
            if not (0.18 / mn_sqrt <= float(row["exch_per_L_se"]) <= 0.55 / mn_sqrt):
                fail(f"gm_exch_se_range:{m_exp}")

    # Disjoint independent Gauss-Markov ensemble (completely independent seed 99991111):
    # Recomputes exchanges/L, Cauchy median, Vol/L, FV l1*L^2, and BS local tetrahedron volumes!
    rng_ind = np.random.default_rng(99991111)
    ind_exch = []
    ind_psi = []
    ind_vol_l = []
    ind_l1_l2 = []
    ind_bs_tvols = []
    for _ in range(300):
        seq_ind = sample_independent_gauss(200, rng_ind)
        l_ind = independent_length_from_syllables(seq_ind)
        ind_exch.append(200.0 / l_ind)
        ind_psi.append(abs(sum(seq_ind[0::2]) - sum(seq_ind[1::2])) / l_ind)
    for _ in range(35):
        seq_v = sample_independent_gauss(40, rng_ind)
        l_v = independent_length_from_syllables(seq_v)
        s_str = "b++" + "".join(("L" if i % 2 == 0 else "R") * min(aj, 60) for i, aj in enumerate(seq_v))
        m_v = snappy.Manifold(s_str)
        v_v = float(m_v.volume())
        ind_vol_l.append(v_v / l_v)
        ev_f, _, _, tvs = independent_fv_spectrum(m_v)
        ind_l1_l2.append(float(ev_f[1]) * l_v * l_v)
        ind_bs_tvols.extend(tvs.tolist())
    ind_exch_mean = float(np.mean(ind_exch))
    ind_psi_med = float(np.median(ind_psi))
    ind_vol_l_mean = float(np.mean(ind_vol_l))
    ind_l1_l2_mean = float(np.mean(ind_l1_l2))
    ind_bs_mean = float(np.mean(ind_bs_tvols))
    ind_bs_med = float(np.median(ind_bs_tvols))
    if abs(ind_exch_mean - exch_exact) > 0.006:
        fail("ind_gm_exch_mismatch")
    if abs(ind_psi_med - cauchy_exact) > 0.20:
        fail("ind_gm_cauchy_mismatch")

    # ------------------------------------------------------------------
    # 5. Check hyperbolic 3-manifold volume & lowest tone section (crash-safe)
    # ------------------------------------------------------------------
    h3 = data["hyperbolic_3manifold_scaling"]
    h3_keys = [
        "cap_nz_per_syl_asymptote",
        "cap_ref_L400_R60_delta",
        "by_exchange_count",
        "pooled_m64_m128_vol_per_L",
        "pooled_m64_m128_vol_per_L_se",
        "pooled_m64_m128_vol_per_m",
        "pooled_m64_m128_vol_per_m_se",
        "product_v_syl_times_exact_exch_per_L",
    ]
    if check_exact_keys(h3, h3_keys) != 0:
        fail("h3_key_mismatch")
    else:
        cap_nz_ref = 2.0 * pi * pi / 3600.0
        cap_b_ok = is_clean_float(h3["cap_nz_per_syl_asymptote"]) and abs(float(h3["cap_nz_per_syl_asymptote"]) - cap_nz_ref) <= 1e-12
        if not cap_b_ok:
            fail("h3_cap_nz")
        cap_ref_l400 = (
            float(snappy.Manifold("b++" + ("L" * 400) + ("R" * 60)).volume())
            - float(snappy.Manifold("b++" + ("L" * 60) + ("R" * 60)).volume())
        )
        if not is_clean_float(h3["cap_ref_L400_R60_delta"]) or abs(float(h3["cap_ref_L400_R60_delta"]) - cap_ref_l400) > 1e-7:
            fail("h3_cap_ref_l400")
        for pk in [
            "pooled_m64_m128_vol_per_L",
            "pooled_m64_m128_vol_per_L_se",
            "pooled_m64_m128_vol_per_m",
            "pooled_m64_m128_vol_per_m_se",
            "product_v_syl_times_exact_exch_per_L",
        ]:
            if not is_clean_float(h3[pk]) or float(h3[pk]) <= 0.0:
                fail(f"h3_pooled_field_type:{pk}")
        by_m = h3["by_exchange_count"]
        exp_geo = [(8, 80, 1), (16, 100, 1), (32, 100, 1), (64, 80, 1), (128, 60, 0)]
        geo_keys = [
            "m_exchanges", "n_samples", "cap_run", "capped_syllable_count",
            "capped_inv_L_sum", "cap_bias_nz_vol_per_L_est",
            "vol_per_L_mean", "vol_per_L_se", "vol_per_L_median",
            "vol_per_m_mean", "vol_per_m_se",
            "laplacian_sample_count", "l1_fv_times_L2_mean", "l1_fv_times_L2_se",
            "l1_fv_times_L2_median", "l1_fv_times_m2_mean", "l2_over_l1_median",
            "l1_unw_times_L2_median",
        ]
        rows_valid = [0] * len(exp_geo)
        if not isinstance(by_m, list) or len(by_m) != len(exp_geo):
            fail("h3_by_m_len")
        else:
            for idx_g, (row, (m_e, n_e, do_l)) in enumerate(zip(by_m, exp_geo)):
                if check_exact_keys(row, geo_keys) != 0:
                    fail(f"h3_row_keys:{m_e}")
                    continue
                rows_valid[idx_g] = 1
                if not is_clean_int(row["m_exchanges"]) or row["m_exchanges"] != m_e:
                    fail(f"h3_m:{m_e}")
                if not is_clean_int(row["n_samples"]) or row["n_samples"] != n_e:
                    fail(f"h3_n:{m_e}")
                if not is_clean_int(row["cap_run"]) or row["cap_run"] != 60:
                    fail(f"h3_cap:{m_e}")
                cnt_ok = is_clean_int(row["capped_syllable_count"], 1, m_e * n_e)
                if not cnt_ok:
                    fail(f"h3_cap_cnt:{m_e}")
                inv_ok = is_clean_float(row["capped_inv_L_sum"]) and float(row["capped_inv_L_sum"]) > 0.0
                if not inv_ok:
                    fail(f"h3_cap_invL:{m_e}")
                elif cnt_ok:
                    c_cnt = float(row["capped_syllable_count"])
                    inv_l = float(row["capped_inv_L_sum"])
                    if not (c_cnt / (8.0 * float(m_e)) <= inv_l <= c_cnt / float(m_e)):
                        fail(f"h3_cap_cnt_invL_coupling:{m_e}")
                if inv_ok and cap_b_ok:
                    exp_cb = (float(row["capped_inv_L_sum"]) / float(n_e)) * cap_nz_ref
                    if not is_clean_float(row["cap_bias_nz_vol_per_L_est"]) or abs(float(row["cap_bias_nz_vol_per_L_est"]) - exp_cb) > 1e-12:
                        fail(f"h3_cap_bias:{m_e}")
                if not is_clean_float(row["cap_bias_nz_vol_per_L_est"]) or float(row["cap_bias_nz_vol_per_L_est"]) <= 0.0 or float(row["cap_bias_nz_vol_per_L_est"]) > 5e-4:
                    fail(f"h3_cap_bias_bound:{m_e}")
                if not is_clean_float(row["vol_per_L_mean"]) or not (0.72 <= float(row["vol_per_L_mean"]) <= 0.88):
                    fail(f"h3_vL:{m_e}")
                if not is_clean_float(row["vol_per_L_se"]) or not (1e-3 <= float(row["vol_per_L_se"]) <= 0.04):
                    fail(f"h3_vL_se:{m_e}")
                if not is_clean_float(row["vol_per_L_median"]) or not (0.72 <= float(row["vol_per_L_median"]) <= 0.88):
                    fail(f"h3_vL_med:{m_e}")
                if not is_clean_float(row["vol_per_m_mean"]) or not (1.70 <= float(row["vol_per_m_mean"]) <= 2.05):
                    fail(f"h3_vm:{m_e}")
                if not is_clean_float(row["vol_per_m_se"]) or not (2e-3 <= float(row["vol_per_m_se"]) <= 0.08):
                    fail(f"h3_vm_se:{m_e}")
                if do_l == 1:
                    if not is_clean_int(row["laplacian_sample_count"]) or row["laplacian_sample_count"] != n_e:
                        fail(f"h3_lcnt:{m_e}")
                    if not is_clean_float(row["l1_fv_times_L2_mean"]) or not (420.0 <= float(row["l1_fv_times_L2_mean"]) <= 620.0):
                        fail(f"h3_l1L2:{m_e}")
                    if not is_clean_float(row["l1_fv_times_L2_se"]) or not (1.0 <= float(row["l1_fv_times_L2_se"]) <= 35.0):
                        fail(f"h3_l1L2_se:{m_e}")
                    if not is_clean_float(row["l1_fv_times_L2_median"]) or not (400.0 <= float(row["l1_fv_times_L2_median"]) <= 620.0):
                        fail(f"h3_l1L2_med:{m_e}")
                    if not is_clean_float(row["l1_fv_times_m2_mean"]) or not (75.0 <= float(row["l1_fv_times_m2_mean"]) <= 130.0):
                        fail(f"h3_l1m2:{m_e}")
                    if is_clean_float(row["l1_fv_times_L2_mean"]) and is_clean_float(row["l1_fv_times_m2_mean"]) and float(row["l1_fv_times_m2_mean"]) > 1.0:
                        rat_lm = float(row["l1_fv_times_L2_mean"]) / float(row["l1_fv_times_m2_mean"])
                        if not (4.2 <= rat_lm <= 6.8):
                            fail(f"h3_l1_ratio_Lm:{m_e}")
                    if m_e == 64 and is_clean_float(row["l1_fv_times_L2_mean"]):
                        if abs(float(row["l1_fv_times_L2_mean"]) - ind_l1_l2_mean) / max(ind_l1_l2_mean, 1.0) > 0.15:
                            fail("h3_ind_l1L2_disagree")
                    if not is_clean_float(row["l2_over_l1_median"]) or not (1.0 <= float(row["l2_over_l1_median"]) <= 1.20):
                        fail(f"h3_l2l1:{m_e}")
                    if not is_clean_float(row["l1_unw_times_L2_median"]) or not (1.0 <= float(row["l1_unw_times_L2_median"]) <= 60.0):
                        fail(f"h3_l1unw:{m_e}")
                else:
                    if not is_clean_int(row["laplacian_sample_count"]) or row["laplacian_sample_count"] != 0:
                        fail(f"h3_lcnt0:{m_e}")
                    for zk in [
                        "l1_fv_times_L2_mean", "l1_fv_times_L2_se", "l1_fv_times_L2_median",
                        "l1_fv_times_m2_mean", "l2_over_l1_median", "l1_unw_times_L2_median",
                    ]:
                        if not is_clean_float(row[zk]) or abs(float(row[zk])) > 1e-12:
                            fail(f"h3_zero:{m_e}:{zk}")

            # Crash-safe exact internal consistency of pooled m=64 & m=128 inverse-variance means (no silent bypass!)
            if rows_valid[3] == 1 and rows_valid[4] == 1:
                r64, r128 = by_m[3], by_m[4]
                if (
                    is_clean_float(r64["vol_per_L_mean"]) and is_clean_float(r64["vol_per_L_se"]) and float(r64["vol_per_L_se"]) >= 1e-3
                    and is_clean_float(r128["vol_per_L_mean"]) and is_clean_float(r128["vol_per_L_se"]) and float(r128["vol_per_L_se"]) >= 1e-3
                ):
                    w64 = 1.0 / (float(r64["vol_per_L_se"]) ** 2)
                    w128 = 1.0 / (float(r128["vol_per_L_se"]) ** 2)
                    ref_c = (w64 * float(r64["vol_per_L_mean"]) + w128 * float(r128["vol_per_L_mean"])) / (w64 + w128)
                    ref_se = 1.0 / math.sqrt(w64 + w128)
                    if not is_clean_float(h3["pooled_m64_m128_vol_per_L"]) or abs(float(h3["pooled_m64_m128_vol_per_L"]) - ref_c) > 1e-12:
                        fail("h3_pooled_vL")
                    if not is_clean_float(h3["pooled_m64_m128_vol_per_L_se"]) or abs(float(h3["pooled_m64_m128_vol_per_L_se"]) - ref_se) > 1e-12:
                        fail("h3_pooled_vL_se")
                    if abs(ref_c - ind_vol_l_mean) > 0.04:
                        fail("h3_ind_vol_disagree")
                else:
                    fail("h3_pooled_vL_prereq_bad")
                if (
                    is_clean_float(r64["vol_per_m_mean"]) and is_clean_float(r64["vol_per_m_se"]) and float(r64["vol_per_m_se"]) >= 2e-3
                    and is_clean_float(r128["vol_per_m_mean"]) and is_clean_float(r128["vol_per_m_se"]) and float(r128["vol_per_m_se"]) >= 2e-3
                ):
                    w64m = 1.0 / (float(r64["vol_per_m_se"]) ** 2)
                    w128m = 1.0 / (float(r128["vol_per_m_se"]) ** 2)
                    ref_vm = (w64m * float(r64["vol_per_m_mean"]) + w128m * float(r128["vol_per_m_mean"])) / (w64m + w128m)
                    ref_vmse = 1.0 / math.sqrt(w64m + w128m)
                    if not is_clean_float(h3["pooled_m64_m128_vol_per_m"]) or abs(float(h3["pooled_m64_m128_vol_per_m"]) - ref_vm) > 1e-12:
                        fail("h3_pooled_vm")
                    if not is_clean_float(h3["pooled_m64_m128_vol_per_m_se"]) or abs(float(h3["pooled_m64_m128_vol_per_m_se"]) - ref_vmse) > 1e-12:
                        fail("h3_pooled_vm_se")
                    if not is_clean_float(h3["product_v_syl_times_exact_exch_per_L"]) or abs(float(h3["product_v_syl_times_exact_exch_per_L"]) - ref_vm * exch_exact) > 1e-12:
                        fail("h3_product_check")
                else:
                    fail("h3_pooled_vm_prereq_bad")

    # ------------------------------------------------------------------
    # 6. Exact independent replay of m=120 low-eigenvalue tower, BS inside view, & Haar test
    # ------------------------------------------------------------------
    iv = data["inside_view_and_low_tower"]
    iv_keys = [
        "m120_syllables", "m120_ntet", "m120_L", "m120_volume",
        "m120_lowest_6_nonzero_eigs", "m120_ratios_to_lambda1", "m120_heat_kernel_ds",
        "bs_group_a_tet_count", "bs_group_b_tet_count",
        "bs_group_a_mean_tet_vol", "bs_group_b_mean_tet_vol",
        "bs_quantile_grid", "bs_group_a_quantiles", "bs_group_b_quantiles",
        "bs_two_half_ks_distance",
        "haar_trials", "haar_min_nonscalar_frobenius_sep", "haar_max_eigenvalue_diff",
    ]
    if check_exact_keys(iv, iv_keys) != 0:
        fail("iv_key_mismatch")
    else:
        sylls = iv["m120_syllables"]
        if not isinstance(sylls, list) or len(sylls) != 120 or not all(is_clean_int(x, 1, 60) for x in sylls):
            fail("iv_m120_sylls")
        else:
            s_low = "b++" + "".join(("L" if i % 2 == 0 else "R") * int(aj) for i, aj in enumerate(sylls))
            m_low = snappy.Manifold(s_low)
            l_low_ref = independent_length_from_syllables(sylls)
            v_low_ref = float(m_low.volume())
            ev_low_all, _, _, _ = independent_fv_spectrum(m_low)
            evs_low = ev_low_all[1:]
            if not is_clean_int(iv["m120_ntet"]) or iv["m120_ntet"] != m_low.num_tetrahedra():
                fail("iv_m120_ntet")
            if not is_clean_float(iv["m120_L"]) or abs(float(iv["m120_L"]) - l_low_ref) > 1e-11:
                fail("iv_m120_L")
            if not is_clean_float(iv["m120_volume"]) or abs(float(iv["m120_volume"]) - v_low_ref) > 1e-7:
                fail("iv_m120_vol")
            e6 = iv["m120_lowest_6_nonzero_eigs"]
            r6 = iv["m120_ratios_to_lambda1"]
            if not isinstance(e6, list) or len(e6) != 6 or not isinstance(r6, list) or len(r6) != 6:
                fail("iv_m120_e6_len")
            else:
                e6_ok = [1 if is_clean_float(e6[k]) else 0 for k in range(6)]
                for k in range(6):
                    if e6_ok[k] == 0 or abs(float(e6[k]) - float(evs_low[k])) > 1e-8:
                        fail(f"iv_m120_eig:{k}")
                    if e6_ok[0] == 1 and e6_ok[k] == 1 and float(e6[0]) > 1e-12:
                        if not is_clean_float(r6[k]) or abs(float(r6[k]) - float(e6[k]) / float(e6[0])) > 1e-12:
                            fail(f"iv_m120_rat:{k}")
                    elif not is_clean_float(r6[k]):
                        fail(f"iv_m120_rat_type:{k}")
            ds_list = iv["m120_heat_kernel_ds"]
            exp_taus = [0.02, 0.1, 1.0, 5.0, 20.0, 100.0]
            if not isinstance(ds_list, list) or len(ds_list) != len(exp_taus):
                fail("iv_ds_len")
            else:
                for row, tau_e in zip(ds_list, exp_taus):
                    if check_exact_keys(row, ["tau", "d_s_full"]) != 0:
                        fail(f"iv_ds_keys:{tau_e}")
                        continue
                    if not is_clean_float(row["tau"]) or abs(float(row["tau"]) - tau_e) > 1e-12:
                        fail(f"iv_ds_tau:{tau_e}")
                    wt = np.exp(-tau_e * evs_low)
                    ds_ref = 2.0 * tau_e * float(np.sum(evs_low * wt)) / (1.0 + float(np.sum(wt)))
                    if not is_clean_float(row["d_s_full"]) or abs(float(row["d_s_full"]) - ds_ref) > 1e-8:
                        fail(f"iv_ds_val:{tau_e}")

        # Benjamini-Schramm inside quantiles, independent ensemble cross-check, & KS distance
        ca_ok = is_clean_int(iv["bs_group_a_tet_count"], 5000, 10**6)
        cb_ok = is_clean_int(iv["bs_group_b_tet_count"], 5000, 10**6)
        if not ca_ok or not cb_ok:
            fail("iv_bs_cnt")
        else:
            cnt_ratio = float(iv["bs_group_a_tet_count"]) / float(iv["bs_group_b_tet_count"])
            if not (0.7 <= cnt_ratio <= 1.4):
                fail("iv_bs_cnt_ratio")
        for bk in ["bs_group_a_mean_tet_vol", "bs_group_b_mean_tet_vol"]:
            if not is_clean_float(iv[bk]) or abs(float(iv[bk]) - ind_bs_mean) > 0.08:
                fail(f"iv_bs_mean:{bk}")
        if is_clean_float(iv["bs_group_a_mean_tet_vol"]) and is_clean_float(iv["bs_group_b_mean_tet_vol"]):
            if abs(float(iv["bs_group_a_mean_tet_vol"]) - float(iv["bs_group_b_mean_tet_vol"])) > 0.05:
                fail("iv_bs_mean_diff")
        q_exp = [0.1, 0.25, 0.5, 0.75, 0.9]
        if not isinstance(iv["bs_quantile_grid"], list) or len(iv["bs_quantile_grid"]) != 5:
            fail("iv_bs_qgrid")
        else:
            for qv, qe in zip(iv["bs_quantile_grid"], q_exp):
                if not is_clean_float(qv) or abs(float(qv) - qe) > 1e-12:
                    fail("iv_bs_qgrid_val")
        qa_l = iv["bs_group_a_quantiles"]
        qb_l = iv["bs_group_b_quantiles"]
        qa_ok = isinstance(qa_l, list) and len(qa_l) == 5 and all(is_clean_float(x) for x in qa_l)
        qb_ok = isinstance(qb_l, list) and len(qb_l) == 5 and all(is_clean_float(x) for x in qb_l)
        if not qa_ok or not qb_ok:
            fail("iv_bs_q_bad")
        else:
            for q_tag, ql in [("a", qa_l), ("b", qb_l)]:
                for i in range(5):
                    fv = float(ql[i])
                    if not (0.0 < fv <= v3_ind + 1e-6):
                        fail(f"iv_bs_q_range:{q_tag}:{i}")
                for i in range(4):
                    if float(ql[i]) >= float(ql[i + 1]):
                        fail(f"iv_bs_q_mono:{q_tag}")
                # Check median against disjoint independent BS ensemble median!
                if abs(float(ql[2]) - ind_bs_med) > 0.08:
                    fail(f"iv_bs_med_ind:{q_tag}")
            for i in range(5):
                if abs(float(qa_l[i]) - float(qb_l[i])) > 0.05:
                    fail(f"iv_bs_q_ab_diff:{i}")
        if not is_clean_float(iv["bs_two_half_ks_distance"]) or not (1e-6 < float(iv["bs_two_half_ks_distance"]) <= 0.06):
            fail("iv_bs_ks")

        # Independent Guardrail-3 Haar unitary scrambling check on L^5 R FV operator
        m_h = snappy.Manifold("b++LLLLLR")
        ev_h_ref, _, op_h_ref, _ = independent_fv_spectrum(m_h)
        rng_ch = np.random.default_rng(77771234)
        ind_haar_diff = 0.0
        ind_min_sep = 1e9
        for _ in range(12):
            z_g = (rng_ch.standard_normal((6, 6)) + 1j * rng_ch.standard_normal((6, 6))) / math.sqrt(2.0)
            q_m, r_m = np.linalg.qr(z_g)
            dg = np.diag(r_m)
            u_m = q_m * (dg / np.abs(dg))[None, :]
            rot = u_m @ op_h_ref @ u_m.conj().T
            ind_min_sep = min(ind_min_sep, float(np.linalg.norm(rot - op_h_ref, ord="fro")))
            ind_haar_diff = max(ind_haar_diff, float(np.max(np.abs(np.linalg.eigvalsh(rot) - ev_h_ref))))
        if not is_clean_int(iv["haar_trials"]) or iv["haar_trials"] != 12:
            fail("iv_haar_trials")
        if not is_clean_float(iv["haar_min_nonscalar_frobenius_sep"]) or not (100.0 <= float(iv["haar_min_nonscalar_frobenius_sep"]) <= 500.0) or ind_min_sep < 100.0:
            fail("iv_haar_sep")
        if not is_clean_float(iv["haar_max_eigenvalue_diff"]) or float(iv["haar_max_eigenvalue_diff"]) < 0.0 or float(iv["haar_max_eigenvalue_diff"]) > 1e-11 or ind_haar_diff > 1e-11:
            fail("iv_haar_diff")

    report = {
        "discrepancy_count": len(discrepancies),
        "discrepancies": discrepancies,
        "independent_ring_count_tr_le_45": cnt45,
        "independent_ring_count_tr_le_150": cnt150,
        "independent_gm_exch_per_L": ind_exch_mean,
        "independent_gm_cauchy_median": ind_psi_med,
        "independent_gm_vol_per_L": ind_vol_l_mean,
        "independent_gm_l1_fv_times_L2": ind_l1_l2_mean,
        "independent_bs_mean_tet_vol": ind_bs_mean,
        "independent_bs_median_tet_vol": ind_bs_med,
    }
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    sys.exit(0 if len(discrepancies) == 0 else 1)


if __name__ == "__main__":
    main()
