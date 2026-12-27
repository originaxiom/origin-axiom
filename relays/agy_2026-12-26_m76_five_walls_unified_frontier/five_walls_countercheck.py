#!/usr/bin/env python3
"""Zero-trust disjoint pure-NumPy + stdlib countercheck for the Five-Walls Unified Frontier Suite.

Zero shared imports with wall4/wall2/wall1 producers.
Zero mpmath, zero scipy, zero sympy, zero snappy.
Audits wall4_results.json, wall2_results.json, and wall1_results.json with
independent algorithms, strict schema & no-bool checks, bounded finite floats,
and tight internal-consistency cross-checks.
"""

import json
import math
from pathlib import Path
import sys
import numpy as np

PI = math.pi
B2K = [
    (2, 1.0 / 6.0),
    (4, -1.0 / 30.0),
    (6, 1.0 / 42.0),
    (8, -1.0 / 30.0),
    (10, 5.0 / 66.0),
    (12, -691.0 / 2730.0),
]


def load_json_safe(path):
    try:
        raw = path.read_text(encoding="utf-8")
        return json.loads(raw)
    except (OSError, UnicodeDecodeError, ValueError, TypeError, OverflowError, RecursionError):
        return None


def scan_no_bools(root):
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


def check_keys(obj, expected):
    if not isinstance(obj, dict) or set(obj.keys()) != set(expected):
        return 1
    return 0


def hurwitz_em_np(s_val, a_val, m_cut=16):
    """Pure-NumPy Euler-Maclaurin Hurwitz zeta(s, a) with B_2..B_12 (rel err < 4e-12 across audited calls)."""
    s_c = complex(s_val)
    if abs(s_c - 1.0) < 1e-12 or abs(s_c.real) > 100.0 or abs(s_c.imag) > 100.0:
        return complex(float("nan"), float("nan"))
    ns = np.arange(0, m_cut, dtype=np.float64) + float(a_val)
    total = complex(np.sum(ns ** (-s_c)))
    ma = float(m_cut) + float(a_val)
    inv_ma = 1.0 / ma
    ma_ms = ma ** (-s_c)
    total += ma * ma_ms / (s_c - 1.0) + 0.5 * ma_ms
    poch = s_c
    inv_pow = inv_ma
    fact = 2.0
    for idx, (two_k, b_val) in enumerate(B2K):
        if idx > 0:
            poch *= (s_c + float(two_k - 3)) * (s_c + float(two_k - 2))
            inv_pow *= inv_ma * inv_ma
            fact *= float((two_k - 1) * two_k)
        total += (b_val / fact) * poch * ma_ms * inv_pow
    return total


def lanczos_gamma_complex(z):
    """Pure-NumPy complex Lanczos approximation for Gamma(z) (g=7, 9-term, rel err < 1e-13 on audited strip)."""
    p = [
        0.99999999999980993,
        676.5203681218851,
        -1259.1392167224028,
        771.32342877765313,
        -176.61502916214059,
        12.507343278686905,
        -0.13857109526572012,
        9.9843695780195716e-6,
        1.5056327351493116e-7,
    ]
    z = complex(z)
    if z.real < 0.5:
        return PI / (np.sin(PI * z) * lanczos_gamma_complex(1.0 - z))
    zm1 = z - 1.0
    x = complex(p[0])
    for idx in range(1, len(p)):
        x += p[idx] / (zm1 + float(idx))
    t = zm1 + 7.5
    return np.sqrt(2.0 * PI) * (t ** (zm1 + 0.5)) * np.exp(-t) * x


def xi_riemann_np(w):
    """Completed Riemann xi_R(w) = pi^{-w/2} Gamma(w/2) zeta(w) via pure NumPy."""
    w = complex(w)
    if w.real < 0.5:
        return xi_riemann_np(1.0 - w)
    return (PI ** (-0.5 * w)) * lanczos_gamma_complex(0.5 * w) * hurwitz_em_np(w, 1.0, m_cut=18)


def build_pgl2_rep_disjoint(p):
    """Disjoint construction via Gram-Schmidt on shifted indicator vectors of P^1(F_p)."""
    dim = p + 1
    p_t = np.zeros((dim, dim), dtype=np.float64)
    p_j = np.zeros((dim, dim), dtype=np.float64)
    p_s = np.zeros((dim, dim), dtype=np.float64)
    for x in range(dim):
        p_t[p if x == p else (x + 1) % p, x] = 1.0
        p_j[p if x == 0 else (0 if x == p else pow(x, p - 2, p)), x] = 1.0
        p_s[p if x == 0 else (0 if x == p else (-pow(x, p - 2, p)) % p), x] = 1.0
    # Orthogonal complement of all-ones via QR on [1, e_0, ..., e_{p-1}]
    raw = np.zeros((dim, dim), dtype=np.float64)
    raw[:, 0] = 1.0
    for k in range(p):
        raw[k, k + 1] = 1.0
    q_full, _ = np.linalg.qr(raw)
    q_sub = q_full[:, 1:]
    return q_sub.T @ p_t @ q_sub, q_sub.T @ p_j @ q_sub, q_sub.T @ p_s @ q_sub


def mayer_np_eval(s_val, n_ord, p, rho_t, rho_j):
    d = rho_t.shape[0]
    g_list = []
    cur = np.eye(d, dtype=np.float64)
    for _ in range(p):
        cur = cur @ rho_t.T
        g_list.append(cur @ rho_j)
    max_t = 2 * n_ord - 2
    z_bl = np.zeros((max_t + 1, d, d), dtype=np.complex128)
    two_s = complex(2.0 * s_val)
    p_f = float(p)
    for r in range(1, p + 1):
        sh = float(r + 1) / p_f
        gr = g_list[r - 1]
        for t_i in range(max_t + 1):
            arg = two_s + float(t_i)
            z_bl[t_i] += ((p_f ** (-arg)) * hurwitz_em_np(arg, sh, m_cut=16)) * gr
    binom = np.zeros((n_ord, n_ord), dtype=np.float64)
    for k in range(n_ord):
        binom[k, 0] = 1.0
        for m in range(1, k + 1):
            binom[k, m] = binom[k - 1, m - 1] + binom[k - 1, m]
    c_m = np.zeros((n_ord, n_ord), dtype=np.complex128)
    for m in range(n_ord):
        c_m[0, m] = 1.0
        for j in range(1, n_ord):
            c_m[j, m] = c_m[j - 1, m] * (-(two_s + float(m + j - 1)) / float(j))
    b_s = np.zeros((n_ord, n_ord), dtype=np.float64)
    for k in range(n_ord):
        for m in range(k + 1):
            b_s[m, k] = ((-1.0) ** (k - m)) * binom[k, m]
    idx_jm = np.add.outer(np.arange(n_ord), np.arange(n_ord))
    blocks = np.einsum("jmab,mk->jkab", c_m[:, :, None, None] * z_bl[idx_jm], b_s)
    return blocks.transpose(0, 2, 1, 3).reshape(n_ord * d, n_ord * d)


def fdet_np(s_val, n_ord, p, rho_t, rho_j):
    mat = mayer_np_eval(s_val, n_ord, p, rho_t, rho_j)
    eye = np.eye(mat.shape[0], dtype=np.complex128)
    return complex(np.linalg.det(eye - mat)), complex(np.linalg.det(eye + mat))


def wind_np(x0, x1, y0, y1, nx, ny, n_ord, p, rho_t, rho_j):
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
    dm_l, dp_l = [], []
    for s_p in pts:
        dm, dp = fdet_np(s_p, n_ord, p, rho_t, rho_j)
        dm_l.append(dm)
        dp_l.append(dp)

    def wc(vs):
        ang = 0.0
        m_da = 0.0
        for i in range(len(vs) - 1):
            r = vs[i + 1] / vs[i]
            da = math.atan2(r.imag, r.real)
            ang += da
            m_da = max(m_da, abs(da))
        return ang / (2.0 * PI), m_da

    wm, sm = wc(dm_l)
    wp, sp = wc(dp_l)
    return wm, sm, wp, sp


def fricke_bfs_disjoint(x, y, z, t_max):
    curves = {(1, 0): x, (0, 1): y, (1, 1): z, (-1, 1): x * y - z}
    curves = {k: v for k, v in curves.items() if v <= t_max}
    q = [
        (1, 0, x, 0, 1, y, 1, 1, z),
        (-1, 0, x, 0, 1, y, -1, 1, x * y - z),
    ]
    while q:
        nxt = []
        for p1, q1, t1, p2, q2, t2, pm, qm, tm in q:
            ta = t1 * tm - t2
            if ta <= t_max:
                curves[(p1 + pm, q1 + qm)] = ta
                nxt.append((p1, q1, t1, pm, qm, tm, p1 + pm, q1 + qm, ta))
            tb = tm * t2 - t1
            if tb <= t_max:
                curves[(pm + p2, qm + q2)] = tb
                nxt.append((pm, qm, tm, p2, q2, t2, pm + p2, qm + q2, tb))
        q = nxt
    return curves


def eval_zq_xyz_disjoint(x, y, z, t_max=500000.0):
    curves = fricke_bfs_disjoint(x, y, z, t_max)
    its = [(p_v, q_v, 2.0 * math.acosh(0.5 * t_v), t_v) for (p_v, q_v), t_v in sorted(curves.items())]
    ws = []
    for _, _, l_v, t_v in its:
        tap = 1.0 if t_v <= 0.7 * t_max else 0.5 * (1.0 + math.cos(PI * (t_v - 0.7 * t_max) / (0.3 * t_max)))
        ws.append(math.exp(-l_v) * tap)
    w = np.array(ws, dtype=np.float64)
    w_outer = np.outer(w, w)
    pa = np.array([it[0] for it in its], dtype=np.int64)
    qa = np.array([it[1] for it in its], dtype=np.int64)
    det_m = np.abs(np.outer(pa.astype(np.float64), qa.astype(np.float64)) - np.outer(qa.astype(np.float64), pa.astype(np.float64)))
    out = {1: float(np.sum(w_outer * det_m))}
    for q_m in [2, 3, 4, 5]:
        dpm = np.subtract.outer(pa, pa) % q_m
        dqm = np.subtract.outer(qa, qa) % q_m
        dpp = np.add.outer(pa, pa) % q_m
        dqp = np.add.outer(qa, qa) % q_m
        cm = np.where((dpm == 0) & (dqm == 0), float(q_m * q_m - 1), -1.0)
        cp = np.where((dpp == 0) & (dqp == 0), float(q_m * q_m - 1), -1.0)
        out[q_m] = float(np.sum(w_outer * det_m * (0.5 * (cm + cp) / float(q_m * q_m - 1))))
    return out, len(its)


def eval_zq_disjoint(x, y, t_max=500000.0):
    disc = (x * y) ** 2 - 4.0 * (x * x + y * y)
    z = 0.5 * (x * y - math.sqrt(max(disc, 0.0)))
    out, n_c = eval_zq_xyz_disjoint(x, y, z, t_max=t_max)
    return out, z, n_c


def fricke_rect_chart_disjoint(alpha_rad, s_shear):
    x = 2.0 / math.cos(alpha_rad)
    y = math.sqrt(s_shear * s_shear + 4.0 / (math.sin(alpha_rad) ** 2))
    z = 0.5 * x * y + 0.5 * s_shear * math.sqrt(x * x - 4.0)
    return x, y, z


def haar_su3_disjoint(rng):
    z = (rng.standard_normal((3, 3)) + 1j * rng.standard_normal((3, 3))) / math.sqrt(2.0)
    q, r = np.linalg.qr(z)
    dg = np.diag(r)
    q = q * (dg / np.abs(dg))[None, :]
    return q * (np.linalg.det(q) ** (-1.0 / 3.0))


def proj_su3_disjoint(mat):
    u_m, _, vt_m = np.linalg.svd(mat)
    q_m = u_m @ vt_m
    return q_m * (np.linalg.det(q_m) ** (-1.0 / 3.0))


def c_dw6_disjoint(a_m, b_m):
    return 2.0 * float(np.imag(np.trace(a_m @ b_m @ a_m.conj().T @ b_m.conj().T)))


def i0e_midpoint_disjoint(x_arr):
    """Disjoint pure-NumPy e^{-x} I_0(x) via 128-point midpoint rule (x <= 25) + Hankel (x > 25)."""
    x_arr = np.asarray(x_arr, dtype=np.float64)
    out = np.empty_like(x_arr)
    sm = x_arr <= 25.0
    if np.any(sm):
        n_m = 128
        th = (np.arange(n_m, dtype=np.float64) + 0.5) * (PI / float(n_m))
        omc = 1.0 - np.cos(th)
        out[sm] = np.mean(np.exp(-x_arr[sm][:, None] * omc[None, :]), axis=1)
    if np.any(~sm):
        xl = x_arr[~sm]
        u = 1.0 / (8.0 * xl)
        poly = 1.0 + u * (1.0 + u * (4.5 + u * (37.5 + u * (459.375 + u * (7441.875 + u * 150077.8125)))))
        out[~sm] = poly / np.sqrt(2.0 * PI * xl)
    return out


def rw_crossings_disjoint(t_val, dim):
    # Composite trapezoidal quadrature on [0, 1], [1, T] (log-transform s = e^u), [T, 2T]
    s0 = np.linspace(0.0, 1.0, 500)
    i0 = float(np.trapezoid((i0e_midpoint_disjoint(s0) ** dim) * s0, s0))
    u_g = np.linspace(0.0, math.log(t_val), 3500)
    s1 = np.exp(u_g)
    i1 = float(np.trapezoid((i0e_midpoint_disjoint(s1) ** dim) * s1 * s1, u_g))
    s2 = np.linspace(t_val, 2.0 * t_val, 2500)
    i2 = float(np.trapezoid((i0e_midpoint_disjoint(s2) ** dim) * (2.0 * t_val - s2), s2))
    return i0 + i1 + i2


def main():
    base = Path(__file__).resolve().parent
    out_path = base / "five_walls_countercheck_results.json"
    discrepancies = []

    def fail(tag):
        discrepancies.append(tag)

    d4 = load_json_safe(base / "wall4_results.json")
    d2 = load_json_safe(base / "wall2_results.json")
    d1 = load_json_safe(base / "wall1_results.json")

    for lbl, obj in [("wall4", d4), ("wall2", d2), ("wall1", d1)]:
        if obj is None or not isinstance(obj, dict):
            fail(f"{lbl}_unreadable_or_not_dict")
        elif scan_no_bools(obj) != 0:
            fail(f"{lbl}_contains_bool")

    if discrepancies:
        rep = {"discrepancy_count": len(discrepancies), "discrepancies": discrepancies}
        out_path.write_text(json.dumps(rep, indent=2) + "\n", encoding="utf-8")
        sys.exit(1)

    # ==================================================================
    # AUDIT WALL 4 (Non-abelian Mayer A_4/A_5 + SU(3) chiral layers)
    # ==================================================================
    w4_keys = ["nonabelian_twists_s1", "a4_critical_line", "a5_critical_line", "su3_chiral_layers_nielsen", "haar_scrambling_check"]
    if check_keys(d4, w4_keys) != 0:
        fail("w4_top_keys")
    else:
        reps_d = {p: build_pgl2_rep_disjoint(p) for p in [2, 3, 5]}
        tw = d4["nonabelian_twists_s1"]
        tw_keys = ["p", "label", "dim", "psl_order", "psl_chi2_norm", "tsj_order", "tsj_chi2_norm",
                   "s1_leading_re", "s1_leading_im", "s1_leading_abs", "s1_second_abs"]
        exp_ord = {2: (6, 6), 3: (12, 24), 5: (60, 60)}
        exp_tw_lbl = {2: "S_3 (dim 2, p=2)", 3: "A_4 (dim 3, p=3)", 5: "A_5 (dim 5, p=5)"}
        if not isinstance(tw, list) or len(tw) != 3:
            fail("w4_tw_len")
        else:
            for row, p_e in zip(tw, [2, 3, 5]):
                if check_keys(row, tw_keys) != 0:
                    fail(f"w4_tw_keys:{p_e}")
                    continue
                if not is_clean_int(row["p"]) or row["p"] != p_e or not is_clean_int(row["dim"]) or row["dim"] != p_e:
                    fail(f"w4_tw_pdim:{p_e}")
                if not isinstance(row["label"], str) or row["label"] != exp_tw_lbl[p_e]:
                    fail(f"w4_tw_label:{p_e}")
                if not is_clean_int(row["psl_order"]) or row["psl_order"] != exp_ord[p_e][0]:
                    fail(f"w4_tw_psl_ord:{p_e}")
                if not is_clean_int(row["tsj_order"]) or row["tsj_order"] != exp_ord[p_e][1]:
                    fail(f"w4_tw_tsj_ord:{p_e}")
                if not is_clean_float(row["psl_chi2_norm"]) or abs(float(row["psl_chi2_norm"]) - 1.0) > 1e-10:
                    fail(f"w4_tw_chi2:{p_e}")
                if not is_clean_float(row["tsj_chi2_norm"]) or abs(float(row["tsj_chi2_norm"]) - 1.0) > 1e-10:
                    fail(f"w4_tw_tsj_chi2:{p_e}")
                rt, rj, _ = reps_d[p_e]
                m1 = mayer_np_eval(1.0, 22 if p_e <= 3 else 18, p_e, rt, rj)
                evs = sorted(np.linalg.eigvals(m1), key=lambda z: -abs(z))
                lead = evs[0]
                sec_abs = float(abs(evs[2])) if abs(lead.imag) > 1e-6 else float(abs(evs[1]))
                if not is_clean_float(row["s1_leading_re"]) or abs(float(row["s1_leading_re"]) - float(lead.real)) > 1e-7:
                    fail(f"w4_s1_re:{p_e}")
                if not is_clean_float(row["s1_leading_im"]) or abs(float(row["s1_leading_im"]) - abs(float(lead.imag))) > 1e-7:
                    fail(f"w4_s1_im:{p_e}")
                if not is_clean_float(row["s1_leading_abs"]) or abs(float(row["s1_leading_abs"]) - abs(lead)) > 1e-7:
                    fail(f"w4_s1_abs:{p_e}")
                if is_clean_float(row["s1_leading_re"]) and is_clean_float(row["s1_leading_im"]) and is_clean_float(row["s1_leading_abs"]):
                    if abs(math.hypot(float(row["s1_leading_re"]), float(row["s1_leading_im"])) - float(row["s1_leading_abs"])) > 1e-12:
                        fail(f"w4_s1_hypot:{p_e}")
                if not is_clean_float(row["s1_second_abs"]) or abs(float(row["s1_second_abs"]) - sec_abs) > 1e-6:
                    fail(f"w4_s1_sec:{p_e}")

        # Audit A_4 roots & Cauchy winding via disjoint pure-NumPy Euler-Maclaurin
        a4 = d4["a4_critical_line"]
        a4_keys = ["roots", "offline_box", "offline_wind_even", "offline_wind_odd",
                   "offline_max_step_even", "offline_max_step_odd", "critical_strip_box",
                   "critical_wind_even", "critical_wind_odd", "critical_max_step_even", "critical_max_step_odd"]
        if check_keys(a4, a4_keys) != 0:
            fail("w4_a4_keys")
        else:
            rt3, rj3, _ = reps_d[3]
            r_keys = ["branch", "s_N26_re", "s_N26_im", "res_N26", "s_N34_re", "s_N34_im",
                      "res_N34", "re_minus_half_N34", "convergence_diff", "laplacian_eigenvalue"]
            if not isinstance(a4["roots"], list) or len(a4["roots"]) != 4:
                fail("w4_a4_roots_len")
            else:
                a4_br_cnt = {"even": 0, "odd": 0}
                prev_im4 = -1.0
                for idx_r, row in enumerate(a4["roots"]):
                    if check_keys(row, r_keys) != 0:
                        fail(f"w4_a4_rkeys:{idx_r}")
                        continue
                    br = row["branch"]
                    if br not in ("even", "odd"):
                        fail(f"w4_a4_br:{idx_r}")
                        continue
                    a4_br_cnt[br] += 1
                    if not all(is_clean_float(row[k]) for k in r_keys if k != "branch"):
                        fail(f"w4_a4_floats:{idx_r}")
                        continue
                    im34 = float(row["s_N34_im"])
                    if im34 <= prev_im4 + 0.1:
                        fail(f"w4_a4_distinct:{idx_r}")
                    prev_im4 = im34
                    s34 = complex(float(row["s_N34_re"]), im34)
                    s26 = complex(float(row["s_N26_re"]), float(row["s_N26_im"]))
                    re_diff34 = abs(s34.real - 0.5)
                    if abs(re_diff34 - float(row["re_minus_half_N34"])) > 1e-12:
                        fail(f"w4_a4_rehalf:{idx_r}")
                        continue
                    if re_diff34 > 1e-7 or not (0.05 < im34 < 25.0):
                        fail(f"w4_a4_offline:{idx_r}")
                        continue
                    if abs(s26.real - 0.5) > 1e-4 or not (0.05 < s26.imag < 25.0):
                        fail(f"w4_a4_s26_range:{idx_r}")
                        continue
                    if abs(abs(s34 - s26) - float(row["convergence_diff"])) > 1e-12 or float(row["convergence_diff"]) > 1e-5:
                        fail(f"w4_a4_conv:{idx_r}")
                        continue
                    if abs((0.25 + im34 ** 2) - float(row["laplacian_eigenvalue"])) > 1e-11:
                        fail(f"w4_a4_lam:{idx_r}")
                    if float(row["res_N26"]) < 0.0 or float(row["res_N26"]) > 2e-11 or float(row["res_N34"]) < 0.0 or float(row["res_N34"]) > 1e-11:
                        fail(f"w4_a4_res:{idx_r}")
                    dm, dp = fdet_np(s34, 34, 3, rt3, rj3)
                    f_val = abs(dm if br == "even" else dp)
                    if not math.isfinite(f_val) or f_val > 1e-7:
                        fail(f"w4_a4_ind_eval:{idx_r}")
                    dm26, dp26 = fdet_np(s26, 26, 3, rt3, rj3)
                    f_val26 = abs(dm26 if br == "even" else dp26)
                    if not math.isfinite(f_val26) or f_val26 > 1e-7:
                        fail(f"w4_a4_ind_eval26:{idx_r}")
                if a4_br_cnt != {"even": 1, "odd": 3}:
                    fail("w4_a4_branch_counts")
            wm_off, sm_off, wp_off, sp_off = wind_np(0.55, 1.05, 0.1, 7.5, 6, 30, 18, 3, rt3, rj3)
            wm_on, sm_on, wp_on, sp_on = wind_np(0.45, 0.55, 0.1, 7.5, 5, 48, 18, 3, rt3, rj3)
            if a4["offline_box"] != [0.55, 1.05, 0.1, 7.5] or a4["critical_strip_box"] != [0.45, 0.55, 0.1, 7.5]:
                fail("w4_a4_boxes")
            for k, rv in [("offline_wind_even", wm_off), ("offline_wind_odd", wp_off),
                          ("critical_wind_even", wm_on), ("critical_wind_odd", wp_on)]:
                if not is_clean_float(a4[k]) or abs(float(a4[k]) - rv) > 1e-3:
                    fail(f"w4_a4_wind:{k}")
            if abs(wm_off) > 1e-3 or abs(wp_off) > 1e-3 or abs(wm_on - 1.0) > 1e-3 or abs(wp_on - 3.0) > 1e-3:
                fail("w4_a4_wind_int")
            for sk, sref in [
                ("offline_max_step_even", sm_off), ("offline_max_step_odd", sp_off),
                ("critical_max_step_even", sm_on), ("critical_max_step_odd", sp_on),
            ]:
                if not is_clean_float(a4[sk]) or not (0.0 < float(a4[sk]) < PI) or abs(float(a4[sk]) - sref) > 0.05:
                    fail(f"w4_a4_step:{sk}")

        # Audit A_5 roots & off-line winding
        a5 = d4["a5_critical_line"]
        a5_keys = ["roots", "offline_box", "offline_wind_even", "offline_wind_odd", "offline_max_step_even", "offline_max_step_odd"]
        if check_keys(a5, a5_keys) != 0:
            fail("w4_a5_keys")
        else:
            rt5, rj5, _ = reps_d[5]
            r5_keys = ["branch", "s_N22_re", "s_N22_im", "res_N22", "s_N28_re", "s_N28_im",
                       "res_N28", "re_minus_half_N28", "convergence_diff", "laplacian_eigenvalue"]
            if not isinstance(a5["roots"], list) or len(a5["roots"]) != 5:
                fail("w4_a5_roots_len")
            else:
                a5_br_cnt = {"even": 0, "odd": 0}
                prev_im5 = -1.0
                for idx_r, row in enumerate(a5["roots"]):
                    if check_keys(row, r5_keys) != 0:
                        fail(f"w4_a5_rkeys:{idx_r}")
                        continue
                    br = row["branch"]
                    if br not in ("even", "odd") or not all(is_clean_float(row[k]) for k in r5_keys if k != "branch"):
                        fail(f"w4_a5_vals:{idx_r}")
                        continue
                    a5_br_cnt[br] += 1
                    im28 = float(row["s_N28_im"])
                    if im28 <= prev_im5 + 0.01:
                        fail(f"w4_a5_distinct:{idx_r}")
                    prev_im5 = im28
                    s28 = complex(float(row["s_N28_re"]), im28)
                    s22 = complex(float(row["s_N22_re"]), float(row["s_N22_im"]))
                    re_diff28 = abs(s28.real - 0.5)
                    if abs(re_diff28 - float(row["re_minus_half_N28"])) > 1e-12:
                        fail(f"w4_a5_rehalf:{idx_r}")
                        continue
                    if re_diff28 > 1e-6 or not (0.05 < im28 < 25.0):
                        fail(f"w4_a5_offline:{idx_r}")
                        continue
                    if abs(s22.real - 0.5) > 1e-4 or not (0.05 < s22.imag < 25.0):
                        fail(f"w4_a5_s22_range:{idx_r}")
                        continue
                    if abs(abs(s28 - s22) - float(row["convergence_diff"])) > 1e-12 or float(row["convergence_diff"]) > 1e-4:
                        fail(f"w4_a5_conv:{idx_r}")
                        continue
                    if abs((0.25 + im28 ** 2) - float(row["laplacian_eigenvalue"])) > 1e-11:
                        fail(f"w4_a5_lam:{idx_r}")
                    if float(row["res_N22"]) < 0.0 or float(row["res_N22"]) > 2e-12 or float(row["res_N28"]) < 0.0 or float(row["res_N28"]) > 5e-12:
                        fail(f"w4_a5_res:{idx_r}")
                    dm, dp = fdet_np(s28, 26, 5, rt5, rj5)
                    f_val5 = abs(dm if br == "even" else dp)
                    if not math.isfinite(f_val5) or f_val5 > 1e-5:
                        fail(f"w4_a5_ind_eval:{idx_r}")
                    dm22, dp22 = fdet_np(s22, 22, 5, rt5, rj5)
                    f_val22 = abs(dm22 if br == "even" else dp22)
                    if not math.isfinite(f_val22) or f_val22 > 1e-5:
                        fail(f"w4_a5_ind_eval22:{idx_r}")
                if a5_br_cnt != {"even": 2, "odd": 3}:
                    fail("w4_a5_branch_counts")
            wm5, sm5, wp5, sp5 = wind_np(0.55, 1.05, 0.1, 5.5, 5, 26, 16, 5, rt5, rj5)
            if a5["offline_box"] != [0.55, 1.05, 0.1, 5.5]:
                fail("w4_a5_box")
            if not is_clean_float(a5["offline_wind_even"]) or abs(float(a5["offline_wind_even"]) - wm5) > 1e-3 or abs(wm5) > 1e-3:
                fail("w4_a5_wind_even")
            if not is_clean_float(a5["offline_wind_odd"]) or abs(float(a5["offline_wind_odd"]) - wp5) > 1e-3 or abs(wp5) > 1e-3:
                fail("w4_a5_wind_odd")
            for sk, sref in [("offline_max_step_even", sm5), ("offline_max_step_odd", sp5)]:
                if not is_clean_float(a5[sk]) or not (0.0 < float(a5[sk]) < PI) or abs(float(a5[sk]) - sref) > 0.05:
                    fail(f"w4_a5_step:{sk}")

        # Audit SU(3) chiral layer shrinkage & Haar baseline
        su3 = d4["su3_chiral_layers_nielsen"]
        su3_keys = ["max_bound_3sqrt3", "diagonal_shift_slice", "haar_total_samples",
                    "haar_mean_abs_delta_w6", "haar_max_abs_delta_w6", "haar_bins"]
        if check_keys(su3, su3_keys) != 0:
            fail("w4_su3_keys")
        else:
            b3 = 3.0 * math.sqrt(3.0)
            if not is_clean_float(su3["max_bound_3sqrt3"]) or abs(float(su3["max_bound_3sqrt3"]) - b3) > 1e-12:
                fail("w4_su3_b3")
            sl = su3["diagonal_shift_slice"]
            sl_keys = ["theta_frac_of_2pi_over_3", "c_delta_w6", "gap_to_3sqrt3",
                       "max_invariance_drift", "max_abs_tr_A", "mean_abs_tr_A_sq"]
            if not isinstance(sl, list) or len(sl) != 7:
                fail("w4_su3_sl_len")
            else:
                s_sh = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], dtype=np.complex128)
                rng_sl = np.random.default_rng(88882026)
                prev_max_tr = 10.0
                prev_mean_tr2 = 20.0
                for row, fr_e in zip(sl, [0.0, 0.25, 0.50, 0.75, 0.90, 0.99, 1.0]):
                    if check_keys(row, sl_keys) != 0 or not all(is_clean_float(row[k]) for k in sl_keys):
                        fail(f"w4_su3_sl_row:{fr_e}")
                        continue
                    if abs(float(row["theta_frac_of_2pi_over_3"]) - fr_e) > 1e-12:
                        fail(f"w4_su3_fr:{fr_e}")
                    th = fr_e * 2.0 * PI / 3.0
                    am = np.diag([1.0, np.exp(1j * th), np.exp(-1j * th)]).astype(np.complex128)
                    c_ref = c_dw6_disjoint(am, s_sh)
                    if abs(float(row["c_delta_w6"]) - c_ref) > 1e-12:
                        fail(f"w4_su3_c:{fr_e}")
                    if abs(float(row["gap_to_3sqrt3"]) - (b3 - float(row["c_delta_w6"]))) > 1e-12:
                        fail(f"w4_su3_gap:{fr_e}")
                    if float(row["max_invariance_drift"]) < 0.0 or float(row["max_invariance_drift"]) > 1e-11:
                        fail(f"w4_su3_drift:{fr_e}")
                    mtr = float(row["max_abs_tr_A"])
                    mtr2 = float(row["mean_abs_tr_A_sq"])
                    if not (0.0 <= mtr <= 3.0 + 1e-9) or mtr >= prev_max_tr:
                        fail(f"w4_su3_maxtr:{fr_e}")
                    prev_max_tr = mtr
                    if not (0.0 <= mtr2 <= 9.0 + 1e-9) or mtr2 >= prev_mean_tr2:
                        fail(f"w4_su3_meantr:{fr_e}")
                    prev_mean_tr2 = mtr2
                    # Independent 400-step Nielsen walk on this exact chiral layer
                    aw, bw = am.copy(), s_sh.copy()
                    tr2_ind = []
                    for _ in range(400):
                        if rng_sl.random() < 0.5:
                            aw = proj_su3_disjoint(aw @ bw)
                        else:
                            bw = proj_su3_disjoint(bw @ aw)
                        tr2_ind.append(abs(complex(np.trace(aw))) ** 2)
                    ind_max_tr = math.sqrt(max(tr2_ind))
                    ind_mean_tr2 = float(np.mean(tr2_ind))
                    tol_m = 0.02 if fr_e >= 0.9 else 0.35
                    tol_s = 0.02 if fr_e >= 0.9 else 0.45
                    if abs(mtr - ind_max_tr) > tol_m:
                        fail(f"w4_su3_ind_maxtr:{fr_e}")
                    if abs(mtr2 - ind_mean_tr2) > tol_s:
                        fail(f"w4_su3_ind_meantr:{fr_e}")
                if isinstance(sl[0], dict) and is_clean_float(sl[0].get("max_abs_tr_A")) and float(sl[0]["max_abs_tr_A"]) < 2.5:
                    fail("w4_su3_zero_tr_lo")
                if isinstance(sl[-1], dict) and is_clean_float(sl[-1].get("max_abs_tr_A")) and float(sl[-1]["max_abs_tr_A"]) > 1e-11:
                    fail("w4_su3_weyl_zero")
                if isinstance(sl[-1], dict) and is_clean_float(sl[-1].get("mean_abs_tr_A_sq")) and float(sl[-1]["mean_abs_tr_A_sq"]) > 1e-11:
                    fail("w4_su3_weyl_sq_zero")
            # Independent 1,200-sample Haar SU(3)^2 baseline audit
            rng_hb = np.random.default_rng(88882027)
            ind_cs = np.empty(1200, dtype=np.float64)
            ind_tr2 = np.empty(1200, dtype=np.float64)
            for idx_h in range(1200):
                ah = haar_su3_disjoint(rng_hb)
                bh = haar_su3_disjoint(rng_hb)
                ind_cs[idx_h] = abs(c_dw6_disjoint(ah, bh))
                ind_tr2[idx_h] = 0.5 * (abs(complex(np.trace(ah))) ** 2 + abs(complex(np.trace(bh))) ** 2)
            if not is_clean_int(su3["haar_total_samples"]) or su3["haar_total_samples"] != 10000:
                fail("w4_su3_ntot")
            if not is_clean_float(su3["haar_mean_abs_delta_w6"]) or abs(float(su3["haar_mean_abs_delta_w6"]) - float(np.mean(ind_cs))) > 0.12:
                fail("w4_su3_hmean")
            if not is_clean_float(su3["haar_max_abs_delta_w6"]) or not (3.5 <= float(su3["haar_max_abs_delta_w6"]) <= b3 + 1e-12):
                fail("w4_su3_hmax")
            hb = su3["haar_bins"]
            hb_keys = ["c_lo", "c_hi", "haar_count", "haar_mean_tr_sq", "walk_seed_c",
                       "walk_max_drift", "walk_mean_tr_sq", "walk_var_tr_sq", "walk_lag1_autocorr"]
            exp_bins = [
                (0.0, 1.0, 6200, 7400, 0.85, 1.45, 0.70, 2.20),
                (1.0, 2.0, 1850, 2750, 0.50, 1.00, 0.35, 1.15),
                (2.0, 3.0, 500, 1000, 0.30, 0.70, 0.20, 0.80),
                (3.0, 4.0, 70, 240, 0.15, 0.50, 0.08, 0.55),
                (4.0, 5.2, 1, 40, 0.03, 0.35, 0.02, 0.45),
            ]
            if not isinstance(hb, list) or len(hb) != 5:
                fail("w4_su3_hb_len")
            else:
                cnt_sum = 0
                prev_cnt = 10001
                prev_tr2 = 1e9
                for idx_b, (row, (blo, bhi, c_min, c_max, h_min, h_max, w_min, w_max)) in enumerate(zip(hb, exp_bins)):
                    if check_keys(row, hb_keys) != 0:
                        fail(f"w4_su3_hb_keys:{idx_b}")
                        continue
                    if not is_clean_int(row["haar_count"], c_min, c_max) or row["haar_count"] >= prev_cnt:
                        fail(f"w4_su3_hb_cnt:{idx_b}")
                        continue
                    prev_cnt = row["haar_count"]
                    cnt_sum += row["haar_count"]
                    if not all(is_clean_float(row[k]) for k in hb_keys if k != "haar_count"):
                        fail(f"w4_su3_hb_fl:{idx_b}")
                        continue
                    if abs(float(row["c_lo"]) - blo) > 1e-12 or abs(float(row["c_hi"]) - bhi) > 1e-12:
                        fail(f"w4_su3_hb_edges:{idx_b}")
                    if not (h_min <= float(row["haar_mean_tr_sq"]) <= h_max) or float(row["haar_mean_tr_sq"]) >= prev_tr2:
                        fail(f"w4_su3_hb_mono:{idx_b}")
                    mask_ind = (ind_cs >= blo) & (ind_cs < bhi)
                    if int(np.sum(mask_ind)) >= 25:
                        if abs(float(row["haar_mean_tr_sq"]) - float(np.mean(ind_tr2[mask_ind]))) > 0.20:
                            fail(f"w4_su3_hb_ind_tr2:{idx_b}")
                    prev_tr2 = float(row["haar_mean_tr_sq"])
                    if float(row["walk_max_drift"]) < 0.0 or float(row["walk_max_drift"]) > 1e-11:
                        fail(f"w4_su3_hb_drift:{idx_b}")
                    if not (float(row["c_lo"]) <= float(row["walk_seed_c"]) < float(row["c_hi"])):
                        fail(f"w4_su3_hb_seedc:{idx_b}")
                    if not (w_min <= float(row["walk_mean_tr_sq"]) <= w_max) or not (0.005 <= float(row["walk_var_tr_sq"]) <= 4.0):
                        fail(f"w4_su3_hb_walk:{idx_b}")
                    if not (0.15 <= float(row["walk_lag1_autocorr"]) <= 0.60):
                        fail(f"w4_su3_hb_ac:{idx_b}")
                if cnt_sum != 10000:
                    fail("w4_su3_hb_sum")

        hs4 = d4["haar_scrambling_check"]
        hs4_keys = ["trials", "matrix_dim", "min_nonscalar_frobenius_sep", "max_singular_value_diff", "max_fredholm_det_diff"]
        if check_keys(hs4, hs4_keys) != 0:
            fail("w4_haar_keys")
        else:
            if not is_clean_int(hs4["trials"]) or hs4["trials"] != 10 or not is_clean_int(hs4["matrix_dim"]) or hs4["matrix_dim"] != 48:
                fail("w4_haar_dims")
            if not is_clean_float(hs4["min_nonscalar_frobenius_sep"]) or not (20.0 <= float(hs4["min_nonscalar_frobenius_sep"]) <= 200.0):
                fail("w4_haar_sep")
            if not is_clean_float(hs4["max_singular_value_diff"]) or float(hs4["max_singular_value_diff"]) < 0.0 or float(hs4["max_singular_value_diff"]) > 1e-11:
                fail("w4_haar_sv")
            if not is_clean_float(hs4["max_fredholm_det_diff"]) or float(hs4["max_fredholm_det_diff"]) < 0.0 or float(hs4["max_fredholm_det_diff"]) > 1e-11:
                fail("w4_haar_det")

    # ==================================================================
    # AUDIT WALL 2 (Z_q moduli stabilization, Gamma_0(p) scattering, Weyl Bargmann)
    # ==================================================================
    w2_keys = ["zq_moduli_stabilization", "unitary_scattering_and_fusion", "weyl_complex_bargmann"]
    if check_keys(d2, w2_keys) != 0:
        fail("w2_top_keys")
    else:
        zq = d2["zq_moduli_stabilization"]
        zq_keys = ["T_max", "mcshane_hex_sum_T500k", "mcshane_hex_err", "hex_curve_count_T500k",
                   "hexagonal_point_hessian", "cusp_decay_scan", "spontaneous_breaking_rect_minima_q2_q3"]
        if check_keys(zq, zq_keys) != 0:
            fail("w2_zq_keys")
        else:
            t_hi = 500000.0
            t_lo = 100000.0
            if not is_clean_float(zq["T_max"]) or abs(float(zq["T_max"]) - t_hi) > 1e-12:
                fail("w2_tmax")
            c_h500 = fricke_bfs_disjoint(3.0, 3.0, 3.0, t_hi)
            mc_ref = sum(1.0 / (1.0 + math.exp(2.0 * math.acosh(0.5 * t_v))) for t_v in c_h500.values())
            if not is_clean_float(zq["mcshane_hex_sum_T500k"]) or abs(float(zq["mcshane_hex_sum_T500k"]) - mc_ref) > 1e-12:
                fail("w2_mcshane_sum")
            if not is_clean_float(zq["mcshane_hex_err"]) or abs(float(zq["mcshane_hex_err"]) - abs(mc_ref - 0.5)) > 1e-12:
                fail("w2_mcshane_err")
            r0, _, n0_ref = eval_zq_disjoint(3.0, 3.0, t_hi)
            rp, _, _ = eval_zq_disjoint(3.02, 3.02, t_hi)
            rm, _, _ = eval_zq_disjoint(2.98, 2.98, t_hi)
            sp, _, _ = eval_zq_disjoint(3.0 * math.exp(0.02), 3.0 * math.exp(-0.02), t_hi)
            sm, _, _ = eval_zq_disjoint(3.0 * math.exp(-0.02), 3.0 * math.exp(0.02), t_hi)
            if not is_clean_int(zq["hex_curve_count_T500k"]) or zq["hex_curve_count_T500k"] != n0_ref:
                fail("w2_hex_nc")
            hh = zq["hexagonal_point_hessian"]
            hh_keys = ["q", "E_hex", "dE_du", "d2E_du2", "d2E_ds2", "sym_err_s"]
            if not isinstance(hh, list) or len(hh) != 5:
                fail("w2_hh_len")
            else:
                for row, q_e in zip(hh, [1, 2, 3, 4, 5]):
                    if check_keys(row, hh_keys) != 0 or not is_clean_int(row["q"]) or row["q"] != q_e:
                        fail(f"w2_hh_row:{q_e}")
                        continue
                    gu = (rp[q_e] - rm[q_e]) / 0.04
                    hu = (rp[q_e] - 2.0 * r0[q_e] + rm[q_e]) / 0.0004
                    hs = (sp[q_e] - 2.0 * r0[q_e] + sm[q_e]) / 0.0004
                    if not is_clean_float(row["E_hex"]) or abs(float(row["E_hex"]) - r0[q_e]) > 1e-11:
                        fail(f"w2_hh_E:{q_e}")
                    if not is_clean_float(row["dE_du"]) or abs(float(row["dE_du"]) - gu) > 1e-9:
                        fail(f"w2_hh_gu:{q_e}")
                    if not is_clean_float(row["d2E_du2"]) or abs(float(row["d2E_du2"]) - hu) > 1e-7:
                        fail(f"w2_hh_hu:{q_e}")
                    if not is_clean_float(row["d2E_ds2"]) or abs(float(row["d2E_ds2"]) - hs) > 1e-7:
                        fail(f"w2_hh_hs:{q_e}")
                    if not is_clean_float(row["sym_err_s"]) or float(row["sym_err_s"]) < 0.0 or float(row["sym_err_s"]) > 1e-12:
                        fail(f"w2_hh_sym:{q_e}")
                    if q_e <= 3 and (hu >= 0.0 or hs >= 0.0):
                        fail(f"w2_hh_sign_lo:{q_e}")
                    if q_e >= 4 and (hu <= 0.0 or hs <= 0.0):
                        fail(f"w2_hh_sign_hi:{q_e}")

            cs_list = zq["cusp_decay_scan"]
            if not isinstance(cs_list, list) or len(cs_list) != 6:
                fail("w2_cusp_len")
            else:
                for row, u_e in zip(cs_list, [3.0, 4.0, 5.0, 8.0, 14.0, 25.0]):
                    if check_keys(row, ["u", "z", "curve_count", "E_q1_to_q5"]) != 0:
                        fail(f"w2_cusp_keys:{u_e}")
                        continue
                    rq, zr, ncr = eval_zq_disjoint(u_e, u_e, t_hi)
                    if not is_clean_float(row["u"]) or abs(float(row["u"]) - u_e) > 1e-12:
                        fail(f"w2_cusp_u:{u_e}")
                    if not is_clean_float(row["z"]) or abs(float(row["z"]) - zr) > 1e-12:
                        fail(f"w2_cusp_z:{u_e}")
                    if not is_clean_int(row["curve_count"]) or row["curve_count"] != ncr:
                        fail(f"w2_cusp_nc:{u_e}")
                    el = row["E_q1_to_q5"]
                    if not isinstance(el, list) or len(el) != 5:
                        fail(f"w2_cusp_el:{u_e}")
                    else:
                        for qi in range(5):
                            if not is_clean_float(el[qi]) or abs(float(el[qi]) - rq[qi + 1]) > 1e-11:
                                fail(f"w2_cusp_val:{u_e}:{qi+1}")

            rm_list = zq["spontaneous_breaking_rect_minima_q2_q3"]
            rm_keys = [
                "q", "alpha_star_deg", "x_star", "y_star", "z_star", "curve_count_T500k",
                "L_y_over_L_x", "E_min_T500k", "E_min_T100k", "cutoff_diff_100k_vs_500k",
                "dE_dalpha", "d2E_dalpha2", "d2E_ds2_transverse", "transverse_sym_err",
                "E_rhomb_minus_E_rect", "energy_gain_below_hex",
            ]
            if not isinstance(rm_list, list) or len(rm_list) != 2:
                fail("w2_rm_len")
            else:
                for row, q_e in zip(rm_list, [2, 3]):
                    if check_keys(row, rm_keys) != 0 or not is_clean_int(row["q"]) or row["q"] != q_e:
                        fail(f"w2_rm_row:{q_e}")
                        continue
                    if not is_clean_int(row["curve_count_T500k"], 10, 10000):
                        fail(f"w2_rm_nc:{q_e}")
                        continue
                    if not all(is_clean_float(row[k]) for k in rm_keys if k not in ("q", "curve_count_T500k")):
                        fail(f"w2_rm_fl:{q_e}")
                        continue
                    a_r = math.radians(float(row["alpha_star_deg"]))
                    if not (0.05 < a_r < 0.78):
                        fail(f"w2_rm_alpha:{q_e}")
                        continue
                    xs, ys, zs = fricke_rect_chart_disjoint(a_r, 0.0)
                    e500, nc_ref = eval_zq_xyz_disjoint(xs, ys, zs, t_hi)
                    e100, _ = eval_zq_xyz_disjoint(xs, ys, zs, t_lo)
                    if row["curve_count_T500k"] != nc_ref:
                        fail(f"w2_rm_nc_val:{q_e}")
                    if abs(float(row["x_star"]) - xs) > 1e-11 or abs(float(row["y_star"]) - ys) > 1e-11 or abs(float(row["z_star"]) - zs) > 1e-10:
                        fail(f"w2_rm_xyz:{q_e}")
                    if abs(float(row["L_y_over_L_x"]) - (math.acosh(0.5 * ys) / math.acosh(0.5 * xs))) > 1e-11:
                        fail(f"w2_rm_ratio:{q_e}")
                    if abs(float(row["E_min_T500k"]) - e500[q_e]) > 1e-12 or abs(float(row["E_min_T100k"]) - e100[q_e]) > 1e-12:
                        fail(f"w2_rm_E:{q_e}")
                    if abs(float(row["cutoff_diff_100k_vs_500k"]) - abs(e500[q_e] - e100[q_e])) > 1e-13 or abs(e500[q_e] - e100[q_e]) > 1e-7:
                        fail(f"w2_rm_cdiff:{q_e}")
                    if abs(float(row["energy_gain_below_hex"]) - (r0[q_e] - e500[q_e])) > 1e-11 or (r0[q_e] - e500[q_e]) <= 0.0:
                        fail(f"w2_rm_gain:{q_e}")
                    # Independently check first-derivative stationarity AND 2nd-derivative radial curvature
                    da_fd = 1e-3
                    ep, _ = eval_zq_xyz_disjoint(*fricke_rect_chart_disjoint(a_r + da_fd, 0.0), t_hi)
                    em, _ = eval_zq_xyz_disjoint(*fricke_rect_chart_disjoint(a_r - da_fd, 0.0), t_hi)
                    ga_ref = (ep[q_e] - em[q_e]) / (2.0 * da_fd)
                    d2a_ref = (ep[q_e] - 2.0 * e500[q_e] + em[q_e]) / (da_fd * da_fd)
                    if abs(float(row["dE_dalpha"]) - ga_ref) > 1e-8 or abs(ga_ref) > 1e-5 or ep[q_e] <= e500[q_e] or em[q_e] <= e500[q_e]:
                        fail(f"w2_rm_stationary:{q_e}")
                    if abs(float(row["d2E_dalpha2"]) - d2a_ref) > 1e-5 or d2a_ref <= 0.0:
                        fail(f"w2_rm_d2a:{q_e}")
                    # Independently check smooth transverse shear curvature d2E/ds2 and rhombic difference
                    ds_sh = 0.05
                    esp, _ = eval_zq_xyz_disjoint(*fricke_rect_chart_disjoint(a_r, ds_sh), t_hi)
                    esm, _ = eval_zq_xyz_disjoint(*fricke_rect_chart_disjoint(a_r, -ds_sh), t_hi)
                    d2s_ref = (esp[q_e] - 2.0 * e500[q_e] + esm[q_e]) / (ds_sh * ds_sh)
                    if abs(float(row["d2E_ds2_transverse"]) - d2s_ref) > 1e-10:
                        fail(f"w2_rm_d2s:{q_e}")
                    if float(row["transverse_sym_err"]) < 0.0 or float(row["transverse_sym_err"]) > 1e-12:
                        fail(f"w2_rm_tsym:{q_e}")
                    y_rh = xs / math.sqrt(xs - 2.0)
                    erh, _ = eval_zq_xyz_disjoint(xs, y_rh, y_rh, t_hi)
                    rh_diff_ref = erh[q_e] - e500[q_e]
                    if abs(float(row["E_rhomb_minus_E_rect"]) - rh_diff_ref) > 1e-12:
                        fail(f"w2_rm_rhomb:{q_e}")
                    if q_e == 3 and (d2s_ref <= 1e-8 or rh_diff_ref <= 1e-9):
                        fail("w2_rm_q3_strict2d")
                    if q_e == 2 and abs(rh_diff_ref) > 1e-8:
                        fail("w2_rm_q2_flat_twist")

        # Audit Part B: Unitary scattering matrix (via pure-NumPy Lanczos + Euler-Maclaurin!) & fusion
        usf = d2["unitary_scattering_and_fusion"]
        usf_keys = ["gamma0p_scattering", "s3_three_wave_fusion", "a4_3x3x3_total_multiplicity",
                    "a4_3x3x3_sym3_d_multiplicity", "a4_3x3x3_alt3_f_multiplicity"]
        if check_keys(usf, usf_keys) != 0:
            fail("w2_usf_keys")
        else:
            sc_list = usf["gamma0p_scattering"]
            exp_sc_lbls = {2: "S_3 (V_2, p=2)", 3: "A_4 (3_A4, p=3)", 5: "A_5 (5_A5, p=5)"}
            if not isinstance(sc_list, list) or len(sc_list) != 3:
                fail("w2_sc_len")
            else:
                for row, p_e in zip(sc_list, [2, 3, 5]):
                    if check_keys(row, ["p", "label", "max_unitarity_err", "max_quotient_identity_err", "padic_pole_spacing_pi_over_ln_p", "samples"]) != 0:
                        fail(f"w2_sc_keys:{p_e}")
                        continue
                    if not is_clean_int(row["p"]) or row["p"] != p_e or not isinstance(row["label"], str) or row["label"] != exp_sc_lbls[p_e]:
                        fail(f"w2_sc_p:{p_e}")
                    if not is_clean_float(row["max_unitarity_err"]) or float(row["max_unitarity_err"]) < 0.0 or float(row["max_unitarity_err"]) > 1e-15:
                        fail(f"w2_sc_uerr:{p_e}")
                    if not is_clean_float(row["max_quotient_identity_err"]) or float(row["max_quotient_identity_err"]) < 0.0 or float(row["max_quotient_identity_err"]) > 1e-15:
                        fail(f"w2_sc_iderr:{p_e}")
                    if not is_clean_float(row["padic_pole_spacing_pi_over_ln_p"]) or abs(float(row["padic_pole_spacing_pi_over_ln_p"]) - PI / math.log(float(p_e))) > 1e-12:
                        fail(f"w2_sc_padic:{p_e}")
                    samps = row["samples"]
                    t_exp_sc = [0.5, 1.0, 2.0, 4.388053563220, 5.4173348068, 7.067362570867, 10.0]
                    if not isinstance(samps, list) or len(samps) != len(t_exp_sc):
                        fail(f"w2_sc_slen:{p_e}")
                    else:
                        for sr, t_e in zip(samps, t_exp_sc):
                            if check_keys(sr, ["t", "phi_new_re", "phi_new_im", "abs_phi_new", "phase_deg"]) != 0 or not all(is_clean_float(sr[k]) for k in sr):
                                fail(f"w2_sc_srow:{p_e}")
                                continue
                            if abs(float(sr["t"]) - t_e) > 1e-9:
                                fail(f"w2_sc_t:{p_e}")
                                continue
                            s_c = complex(0.5, t_e)
                            phi1_np = xi_riemann_np(2.0 * s_c - 1.0) / xi_riemann_np(2.0 * s_c)
                            p_f = float(p_e)
                            phi_new_ref = phi1_np * ((p_f ** (2.0 - 2.0 * s_c)) - 1.0) / ((p_f ** (2.0 * s_c)) - 1.0)
                            if abs(complex(float(sr["phi_new_re"]), float(sr["phi_new_im"])) - phi_new_ref) > 1e-11:
                                fail(f"w2_sc_val:{p_e}")
                            if abs(float(sr["abs_phi_new"]) - 1.0) > 1e-12:
                                fail(f"w2_sc_abs1:{p_e}")
                            ph_ref = math.degrees(math.atan2(float(sr["phi_new_im"]), float(sr["phi_new_re"])))
                            if abs(float(sr["phase_deg"]) - ph_ref) > 1e-9:
                                fail(f"w2_sc_ph:{p_e}")

            s3_f = usf["s3_three_wave_fusion"]
            exp_s3 = [
                (["V_1", "V_1", "V_1"], 1), (["V_1", "V_1", "V_sgn"], 0), (["V_1", "V_1", "V_2"], 0),
                (["V_1", "V_sgn", "V_sgn"], 1), (["V_1", "V_sgn", "V_2"], 0), (["V_1", "V_2", "V_2"], 1),
                (["V_sgn", "V_sgn", "V_sgn"], 0), (["V_sgn", "V_sgn", "V_2"], 0),
                (["V_sgn", "V_2", "V_2"], 1), (["V_2", "V_2", "V_2"], 1),
            ]
            if not isinstance(s3_f, list) or len(s3_f) != len(exp_s3):
                fail("w2_s3f_len")
            else:
                for row, (tr_e, m_e) in zip(s3_f, exp_s3):
                    if check_keys(row, ["triple", "multiplicity"]) != 0 or row["triple"] != tr_e or not is_clean_int(row["multiplicity"]) or row["multiplicity"] != m_e:
                        fail(f"w2_s3f_row:{tr_e}")
            if not is_clean_int(usf["a4_3x3x3_total_multiplicity"]) or usf["a4_3x3x3_total_multiplicity"] != 2:
                fail("w2_a4_m333")
            if not is_clean_int(usf["a4_3x3x3_sym3_d_multiplicity"]) or usf["a4_3x3x3_sym3_d_multiplicity"] != 1:
                fail("w2_a4_sym3")
            if not is_clean_int(usf["a4_3x3x3_alt3_f_multiplicity"]) or usf["a4_3x3x3_alt3_f_multiplicity"] != 1:
                fail("w2_a4_alt3")

        # Audit Part C: Disjoint explicit closed-form construction of the 4 MUBs in C^3 (no eig!)
        wb = d2["weyl_complex_bargmann"]
        wb_keys = [
            "mub_state_count", "nonzero_triple_count", "real_triple_count",
            "exact_delta3_modulus", "delta3_max_modulus_err", "delta3_max_phase_deg_err",
            "delta3_phase_counts_deg", "quad_count", "exact_delta4_modulus",
            "delta4_max_modulus_err", "delta4_max_phase_deg_err", "delta4_phase_counts_deg",
            "haar_trials", "haar_min_nonscalar_frobenius_sep", "haar_max_delta3_diff",
        ]
        if check_keys(wb, wb_keys) != 0:
            fail("w2_wb_keys")
        else:
            # Explicit closed-form 4 MUBs in C^3:
            # B0: I_3; B1: w^{jk}/sqrt(3); B2: w^{j(j+2k)}/sqrt(3) (diagonal quadratic phase!); B3: w^{2j^2+2jk}/sqrt(3)
            # Equivalently, B_a column k has entry j = w^{a * j^2 + j * k} / sqrt(3) for a in {0, 1, 2} (exact Alltop/Wootters-Fields MUBs for p=3!)
            w3 = np.exp(2j * PI / 3.0)
            mub_cols = [np.eye(3, dtype=np.complex128)[:, k] for k in range(3)]
            for a_idx in range(3):
                for k_idx in range(3):
                    vec = np.array([w3 ** ((a_idx * j * j + j * k_idx) % 3) for j in range(3)], dtype=np.complex128) / math.sqrt(3.0)
                    mub_cols.append(vec)
            u_mub = np.column_stack(mub_cols)
            g_mub = u_mub.conj().T @ u_mub
            cnt_d3 = {"-90": 0, "-30": 0, "+30": 0, "+90": 0}
            real_cnt = 0
            nz_cnt = 0
            inv_3s3 = 1.0 / (3.0 * math.sqrt(3.0))
            for i in range(12):
                for j in range(i + 1, 12):
                    for k in range(j + 1, 12):
                        v = complex(g_mub[i, j] * g_mub[j, k] * g_mub[k, i])
                        if abs(v) > 1e-10:
                            nz_cnt += 1
                            if abs(abs(v) - inv_3s3) > 1e-12:
                                fail("w2_wb_ind_d3_mag")
                            if abs(v.imag) < 1e-9:
                                real_cnt += 1
                            ang = math.degrees(math.atan2(v.imag, v.real))
                            bk = min(cnt_d3.keys(), key=lambda lbl: abs(ang - float(lbl)))
                            cnt_d3[bk] += 1
            if not is_clean_int(wb["mub_state_count"]) or wb["mub_state_count"] != 12:
                fail("w2_wb_n")
            if not is_clean_int(wb["nonzero_triple_count"]) or wb["nonzero_triple_count"] != nz_cnt or nz_cnt != 108:
                fail("w2_wb_nz")
            if not is_clean_int(wb["real_triple_count"]) or wb["real_triple_count"] != real_cnt or real_cnt != 0:
                fail("w2_wb_real")
            if not is_clean_float(wb["exact_delta3_modulus"]) or abs(float(wb["exact_delta3_modulus"]) - inv_3s3) > 1e-12:
                fail("w2_wb_d3mod")
            if not is_clean_float(wb["delta3_max_modulus_err"]) or float(wb["delta3_max_modulus_err"]) < 0.0 or float(wb["delta3_max_modulus_err"]) > 1e-12:
                fail("w2_wb_d3err")
            if not is_clean_float(wb["delta3_max_phase_deg_err"]) or float(wb["delta3_max_phase_deg_err"]) < 0.0 or float(wb["delta3_max_phase_deg_err"]) > 1e-10:
                fail("w2_wb_d3perr")
            d3c = wb["delta3_phase_counts_deg"]
            if not isinstance(d3c, dict) or not all(is_clean_int(v) for v in d3c.values()) or d3c != cnt_d3 or cnt_d3 != {"-90": 18, "-30": 36, "+30": 36, "+90": 18}:
                fail("w2_wb_d3cnts")
            # Disjoint quad recomputation on the 4 MUBs
            cnt_d4 = {"-60": 0, "+60": 0, "180": 0}
            q_cnt = 0
            for i in range(0, 3):
                for j in range(3, 6):
                    for k in range(6, 9):
                        for l_i in range(9, 12):
                            v4 = complex(g_mub[i, j] * g_mub[j, k] * g_mub[k, l_i] * g_mub[l_i, i])
                            q_cnt += 1
                            if abs(abs(v4) - 1.0 / 9.0) > 1e-12:
                                fail("w2_wb_ind_d4_mag")
                            a4 = math.degrees(math.atan2(v4.imag, v4.real))
                            if abs(abs(a4) - 180.0) < 1.0:
                                cnt_d4["180"] += 1
                            elif abs(a4 - 60.0) < 1.0:
                                cnt_d4["+60"] += 1
                            else:
                                cnt_d4["-60"] += 1
            if not is_clean_int(wb["quad_count"]) or wb["quad_count"] != q_cnt or q_cnt != 81:
                fail("w2_wb_qcnt")
            if not is_clean_float(wb["exact_delta4_modulus"]) or abs(float(wb["exact_delta4_modulus"]) - 1.0 / 9.0) > 1e-12:
                fail("w2_wb_d4mod")
            if not is_clean_float(wb["delta4_max_modulus_err"]) or float(wb["delta4_max_modulus_err"]) < 0.0 or float(wb["delta4_max_modulus_err"]) > 1e-12:
                fail("w2_wb_d4err")
            if not is_clean_float(wb["delta4_max_phase_deg_err"]) or float(wb["delta4_max_phase_deg_err"]) < 0.0 or float(wb["delta4_max_phase_deg_err"]) > 1e-10:
                fail("w2_wb_d4perr")
            d4c = wb["delta4_phase_counts_deg"]
            if not isinstance(d4c, dict) or not all(is_clean_int(v) for v in d4c.values()) or d4c != cnt_d4 or cnt_d4 != {"-60": 36, "+60": 36, "180": 9}:
                fail("w2_wb_d4cnts")
            if not is_clean_int(wb["haar_trials"]) or wb["haar_trials"] != 12:
                fail("w2_wb_htrials")
            if not is_clean_float(wb["haar_min_nonscalar_frobenius_sep"]) or not (1.0 <= float(wb["haar_min_nonscalar_frobenius_sep"]) <= 12.0):
                fail("w2_wb_hsep")
            if not is_clean_float(wb["haar_max_delta3_diff"]) or float(wb["haar_max_delta3_diff"]) < 0.0 or float(wb["haar_max_delta3_diff"]) > 1e-12:
                fail("w2_wb_hdiff")

    # ==================================================================
    # AUDIT WALL 1 (Weyl 2D d_s, B2117 d=2..6 crossings, SL(n) n=2..5 signature)
    # ==================================================================
    w1_keys = ["modular_weyl_spectral_dim", "b2117_critical_dimension_crossing", "sln_signature_and_uniqueness"]
    if check_keys(d1, w1_keys) != 0:
        fail("w1_top_keys")
    else:
        mw = d1["modular_weyl_spectral_dim"]
        if check_keys(mw, ["gamma0_3_area", "a4_lowest_4_laplacian_eigs", "heat_kernel_ds_profile"]) != 0:
            fail("w1_mw_keys")
        else:
            if not is_clean_float(mw["gamma0_3_area"]) or abs(float(mw["gamma0_3_area"]) - 4.0 * PI / 3.0) > 1e-12:
                fail("w1_mw_area")
            l4 = mw["a4_lowest_4_laplacian_eigs"]
            if not isinstance(l4, list) or len(l4) != 4 or not all(is_clean_float(x) and 0.25 < float(x) < 400.0 for x in l4):
                fail("w1_mw_l4")
            else:
                # Cross-check against wall4's A_4 roots (safely guarded against malformed d4!)
                a4_c = d4.get("a4_critical_line") if isinstance(d4, dict) else None
                a4_rs = a4_c.get("roots") if isinstance(a4_c, dict) else None
                if isinstance(a4_rs, list) and len(a4_rs) == 4:
                    for idx_l in range(4):
                        r_item = a4_rs[idx_l]
                        lam_w4 = r_item.get("laplacian_eigenvalue") if isinstance(r_item, dict) else None
                        if is_clean_float(lam_w4) and abs(float(l4[idx_l]) - float(lam_w4)) > 1e-7:
                            fail(f"w1_mw_cross_w4:{idx_l}")
                # Also independently check each l4 is strictly increasing and solves disjoint A_4 Fredholm det!
                rt3_w1, rj3_w1, _ = build_pgl2_rep_disjoint(3)
                prev_lam = 0.25
                for idx_l, lam_v in enumerate(l4):
                    if float(lam_v) <= prev_lam + 1.0:
                        fail(f"w1_mw_l4_order:{idx_l}")
                        continue
                    prev_lam = float(lam_v)
                    t_ind = math.sqrt(float(lam_v) - 0.25)
                    dm_i, dp_i = fdet_np(complex(0.5, t_ind), 26, 3, rt3_w1, rj3_w1)
                    mi_val = min(abs(dm_i), abs(dp_i))
                    if not math.isfinite(mi_val) or mi_val > 1e-5:
                        fail(f"w1_mw_l4_fdet:{idx_l}")
                lam_t = np.concatenate([np.array([0.0] + [float(x) for x in l4]), 3.0 * np.arange(16, 4000, dtype=np.float64)])
                prof = mw["heat_kernel_ds_profile"]
                exp_taus = [0.001, 0.002, 0.005, 0.01, 0.02, 0.05]
                if not isinstance(prof, list) or len(prof) != len(exp_taus):
                    fail("w1_mw_prof_len")
                else:
                    for row, te in zip(prof, exp_taus):
                        if check_keys(row, ["tau", "d_s_weyl_2d"]) != 0 or not is_clean_float(row["tau"]) or abs(float(row["tau"]) - te) > 1e-12:
                            fail(f"w1_mw_tau:{te}")
                            continue
                        wt = np.exp(-te * lam_t)
                        ds_r = 2.0 * te * float(np.sum(lam_t * wt)) / float(np.sum(wt))
                        if not is_clean_float(row["d_s_weyl_2d"]) or abs(float(row["d_s_weyl_2d"]) - ds_r) > 1e-9:
                            fail(f"w1_mw_ds:{te}")

        bc = d1["b2117_critical_dimension_crossing"]
        if check_keys(bc, ["i0e_x0_exact", "i0e_split_continuity_err", "d4_exact_log_coeff_1_over_4pi2", "by_dimension"]) != 0:
            fail("w1_bc_keys")
        else:
            if not is_clean_float(bc["i0e_x0_exact"]) or abs(float(bc["i0e_x0_exact"]) - 1.0) > 1e-12:
                fail("w1_bc_x0")
            cont_ref = float(abs(i0e_midpoint_disjoint([25.0])[0] - i0e_midpoint_disjoint([25.000001])[0]))
            if not is_clean_float(bc["i0e_split_continuity_err"]) or float(bc["i0e_split_continuity_err"]) <= 0.0 or abs(float(bc["i0e_split_continuity_err"]) - cont_ref) > 1e-10:
                fail("w1_bc_cont")
            if not is_clean_float(bc["d4_exact_log_coeff_1_over_4pi2"]) or abs(float(bc["d4_exact_log_coeff_1_over_4pi2"]) - 1.0 / (4.0 * PI * PI)) > 1e-12:
                fail("w1_bc_logc")
            bd = bc["by_dimension"]
            t_exp = [10.0, 50.0, 200.0, 1000.0, 5000.0]
            bd_keys = ["dimension", "T_grid", "expected_intersections", "asymptotic_power_slope", "theory_power_exponent", "log_increment_slope"]
            if not isinstance(bd, list) or len(bd) != 5:
                fail("w1_bc_len")
            else:
                for row, dim_e in zip(bd, [2, 3, 4, 5, 6]):
                    if check_keys(row, bd_keys) != 0 or not is_clean_int(row["dimension"]) or row["dimension"] != dim_e:
                        fail(f"w1_bc_row:{dim_e}")
                        continue
                    if row["T_grid"] != t_exp or not isinstance(row["expected_intersections"], list) or len(row["expected_intersections"]) != 5:
                        fail(f"w1_bc_grid:{dim_e}")
                        continue
                    if not all(is_clean_float(v) and 1e-6 <= float(v) <= 1e6 for v in row["expected_intersections"]):
                        fail(f"w1_bc_vals:{dim_e}")
                        continue
                    refs = [rw_crossings_disjoint(tv, dim_e) for tv in t_exp]
                    iv_ok = 1
                    for idx_t in range(5):
                        if abs(float(row["expected_intersections"][idx_t]) - refs[idx_t]) / max(refs[idx_t], 1e-12) > 5e-4:
                            fail(f"w1_bc_iv:{dim_e}:{idx_t}")
                            iv_ok = 0
                    if iv_ok == 0:
                        continue
                    sl_ref = math.log(float(row["expected_intersections"][-1]) / float(row["expected_intersections"][-2])) / math.log(5.0)
                    ls_ref = (float(row["expected_intersections"][-1]) - float(row["expected_intersections"][-2])) / math.log(5.0)
                    if not is_clean_float(row["asymptotic_power_slope"]) or abs(float(row["asymptotic_power_slope"]) - sl_ref) > 1e-10:
                        fail(f"w1_bc_slope:{dim_e}")
                    if not is_clean_float(row["theory_power_exponent"]) or abs(float(row["theory_power_exponent"]) - max(0.0, 2.0 - 0.5 * float(dim_e))) > 1e-12:
                        fail(f"w1_bc_th:{dim_e}")
                    if not is_clean_float(row["log_increment_slope"]) or abs(float(row["log_increment_slope"]) - ls_ref) > 1e-10:
                        fail(f"w1_bc_lslope:{dim_e}")
                    if dim_e == 4 and abs(ls_ref - 1.0 / (4.0 * PI * PI)) > 2e-3:
                        fail("w1_bc_d4_log")

        sl_sec = d1["sln_signature_and_uniqueness"]
        sl_top = ["by_n", "n2_det_hermitian_hessian_eigs", "n2_det_hermitian_n_pos", "n2_det_hermitian_n_neg",
                  "haar_trials", "haar_min_nonscalar_frobenius_sep", "haar_max_meeting_inv_diff"]
        if check_keys(sl_sec, sl_top) != 0:
            fail("w1_sl_keys")
        else:
            bn = sl_sec["by_n"]
            bn_keys = ["n", "sl_n_dim", "killing_n_pos", "killing_n_neg", "det_hermitian_degree",
                       "meeting_norm_min_over_max_sv", "meeting_norm_min_sv_vector", "n3_exact_identity_max_err"]
            rng_s = np.random.default_rng(9876543)
            if not isinstance(bn, list) or len(bn) != 4:
                fail("w1_sl_len")
            else:
                for row, n_e in zip(bn, [2, 3, 4, 5]):
                    if check_keys(row, bn_keys) != 0 or not is_clean_int(row["n"]) or row["n"] != n_e:
                        fail(f"w1_sl_row:{n_e}")
                        continue
                    exp_dim = n_e * n_e - 1
                    exp_pos = n_e * (n_e + 1) // 2 - 1
                    exp_neg = n_e * (n_e - 1) // 2
                    if (
                        not is_clean_int(row["sl_n_dim"]) or row["sl_n_dim"] != exp_dim
                        or not is_clean_int(row["killing_n_pos"]) or row["killing_n_pos"] != exp_pos
                        or not is_clean_int(row["killing_n_neg"]) or row["killing_n_neg"] != exp_neg
                        or not is_clean_int(row["det_hermitian_degree"]) or row["det_hermitian_degree"] != n_e
                    ):
                        fail(f"w1_sl_sig:{n_e}")
                    if not is_clean_float(row["meeting_norm_min_over_max_sv"]) or float(row["meeting_norm_min_over_max_sv"]) < 0.0:
                        fail(f"w1_sl_sv:{n_e}")
                        continue
                    if not isinstance(row["meeting_norm_min_sv_vector"], list) or len(row["meeting_norm_min_sv_vector"]) != 4 or not all(is_clean_float(x) for x in row["meeting_norm_min_sv_vector"]):
                        fail(f"w1_sl_vec:{n_e}")
                        continue
                    if not is_clean_float(row["n3_exact_identity_max_err"]) or float(row["n3_exact_identity_max_err"]) < 0.0:
                        fail(f"w1_sl_n3e:{n_e}")
                        continue
                    # Independent 400-sample SVD check of meeting-norm closure
                    s_rows = []
                    for _ in range(400):
                        a_r = rng_s.standard_normal((n_e, n_e)) + 1j * rng_s.standard_normal((n_e, n_e))
                        a_r = 0.5 * (a_r + a_r.conj().T)
                        a_r -= (np.trace(a_r) / float(n_e)) * np.eye(n_e)
                        b_r = rng_s.standard_normal((n_e, n_e)) + 1j * rng_s.standard_normal((n_e, n_e))
                        b_r = 0.5 * (b_r + b_r.conj().T)
                        b_r -= (np.trace(b_r) / float(n_e)) * np.eye(n_e)
                        dm = a_r @ b_r + b_r @ a_r - (2.0 / float(n_e)) * np.trace(a_r @ b_r) * np.eye(n_e)
                        fm = a_r @ b_r - b_r @ a_r
                        s_rows.append([
                            float(np.real(np.trace(dm @ dm))),
                            float(np.real(np.trace(fm @ fm))),
                            float(np.real(np.trace(a_r @ a_r) * np.trace(b_r @ b_r))),
                            float(np.real(np.trace(a_r @ b_r) ** 2)),
                        ])
                    s_arr = np.array(s_rows, dtype=np.float64)
                    _, sv_ind, vt_ind = np.linalg.svd(s_arr, full_matrices=False)
                    rat_ind = float(sv_ind[-1] / sv_ind[0])
                    if n_e in (2, 3):
                        if float(row["meeting_norm_min_over_max_sv"]) > 1e-12 or rat_ind > 1e-12:
                            fail(f"w1_sl_closed:{n_e}")
                        if n_e == 3:
                            v3 = [float(x) for x in row["meeting_norm_min_sv_vector"]]
                            if abs(v3[0] - 1.0) > 1e-10 or abs(v3[1] + 1.0 / 3.0) > 1e-10 or abs(v3[2] + 2.0 / 3.0) > 1e-10 or abs(v3[3]) > 1e-10:
                                fail("w1_sl_n3_coeffs")
                            if float(row["n3_exact_identity_max_err"]) > 1e-11:
                                fail("w1_sl_n3_err")
                        else:
                            v2 = [float(x) for x in row["meeting_norm_min_sv_vector"]]
                            if abs(v2[0] - 1.0) > 1e-10 or abs(v2[1]) > 1e-10 or abs(v2[2]) > 1e-10 or abs(v2[3]) > 1e-10:
                                fail("w1_sl_n2_coeffs")
                            if float(row["n3_exact_identity_max_err"]) != 0.0:
                                fail("w1_sl_non3_err")
                    else:
                        if float(row["meeting_norm_min_over_max_sv"]) < 0.02 or float(row["meeting_norm_min_over_max_sv"]) > 0.5 or rat_ind < 0.02 or abs(float(row["meeting_norm_min_over_max_sv"]) - rat_ind) > 0.03:
                            fail(f"w1_sl_open:{n_e}")
                        vn = np.array([float(x) for x in row["meeting_norm_min_sv_vector"]], dtype=np.float64)
                        vn_norm = float(np.linalg.norm(vn))
                        if abs(float(vn[0]) - 1.0) > 1e-12 or vn_norm > 50.0 or vn_norm < 1.0 - 1e-12:
                            fail(f"w1_sl_open_vec:{n_e}")
                        else:
                            res_vn = float(np.linalg.norm(s_arr @ vn) / (vn_norm * float(sv_ind[0])))
                            cos_vn = abs(float(np.dot(vn / vn_norm, vt_ind[-1])))
                            if res_vn / rat_ind > 1.35 or cos_vn < 0.70:
                                fail(f"w1_sl_open_vec_align:{n_e}")
                        if float(row["n3_exact_identity_max_err"]) != 0.0:
                            fail(f"w1_sl_non3_err:{n_e}")

            he = sl_sec["n2_det_hermitian_hessian_eigs"]
            if not isinstance(he, list) or len(he) != 4 or not all(is_clean_float(x) for x in he):
                fail("w1_n2_he")
            else:
                for ev_g, ev_r in zip(sorted(float(x) for x in he), [-2.0, -2.0, -2.0, 2.0]):
                    if abs(ev_g - ev_r) > 1e-12:
                        fail("w1_n2_he_val")
            if not is_clean_int(sl_sec["n2_det_hermitian_n_pos"]) or sl_sec["n2_det_hermitian_n_pos"] != 1:
                fail("w1_n2_npos")
            if not is_clean_int(sl_sec["n2_det_hermitian_n_neg"]) or sl_sec["n2_det_hermitian_n_neg"] != 3:
                fail("w1_n2_nneg")
            if not is_clean_int(sl_sec["haar_trials"]) or sl_sec["haar_trials"] != 12:
                fail("w1_haar_tr")
            if not is_clean_float(sl_sec["haar_min_nonscalar_frobenius_sep"]) or not (1.0 <= float(sl_sec["haar_min_nonscalar_frobenius_sep"]) <= 15.0):
                fail("w1_haar_sep")
            if not is_clean_float(sl_sec["haar_max_meeting_inv_diff"]) or float(sl_sec["haar_max_meeting_inv_diff"]) < 0.0 or float(sl_sec["haar_max_meeting_inv_diff"]) > 1e-12:
                fail("w1_haar_diff")

    rep = {
        "discrepancy_count": len(discrepancies),
        "discrepancies": discrepancies,
        "audited_walls": [4, 2, 1],
    }
    out_path.write_text(json.dumps(rep, indent=2) + "\n", encoding="utf-8")
    sys.exit(0 if len(discrepancies) == 0 else 1)


if __name__ == "__main__":
    main()
