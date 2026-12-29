#!/usr/bin/env python3
"""Independent countercheck of six_angles.py (M82; P-974). Imports nothing from the producer, no mpmath,
no SymPy. Methods that differ:
- words: all binary strings up to 12 (and 16) letters, classes by rotation;
- the six angles: every pair (chi(S), chi(U)) of sixth roots of unity tried against the relations;
  chi on any element of <l, r> through a table on PSL(2, Z/6) (the commutator subgroup contains
  Gamma(6)), built by a breadth-first search and checked to be well defined;
- the two-dimensional weight with the exchange: induced on the two cosets {1, b} by that table;
- the one sum: Chebyshev collocation on [0, 2] in pure NumPy, n split by residue modulo the period,
  tails by Euler-Maclaurin (no Hurwitz zeta, no Taylor basis), independent root scan and argument-
  principle winding both on-line [0.45, 0.55] x [0.1, 7.5] and off-line [0.55, 1.05] x [0.1, 7.5],
  plus a Haar-scrambled 2x2 basis check of det(I - L) = det(I + L);
- the tones in the histories: the sum over all closed histories up to 16 letters, soft cut;
- planted faults: mutated copies of the producer's JSON plus pipeline faults.
Writes six_angles_countercheck_results.json. Data-free; 0 of 19.
"""
import os

os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")

import cmath
import copy
import itertools
import json
import math
from collections import deque
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PI = math.pi


# ======================================================================= words
def classes(lmax):
    out = {}
    for n in range(2, lmax + 1):
        for bits in itertools.product((0, 1), repeat=n):
            if 0 not in bits or 1 not in bits:
                continue
            if any(n % p == 0 and bits == bits[:p] * (n // p) for p in range(1, n)):
                continue
            key = min(bits[i:] + bits[:i] for i in range(n))
            out.setdefault(key, bits)
    return out


def imat(w):
    m = ((1, 0), (0, 1))
    for x in w:
        g = ((1, 1), (0, 1)) if x == 0 else ((1, 0), (1, 1))
        m = ((m[0][0] * g[0][0] + m[0][1] * g[1][0], m[0][0] * g[0][1] + m[0][1] * g[1][1]),
             (m[1][0] * g[0][0] + m[1][1] * g[1][0], m[1][0] * g[0][1] + m[1][1] * g[1][1]))
    return m


# ======================================================================= chi through PSL(2, Z/6)
A = ((-1, 0), (0, 1))
B = ((0, 1), (1, 0))
C = ((-1, 1), (0, 1))


def mul(x, y, n=None):
    z = ((x[0][0] * y[0][0] + x[0][1] * y[1][0], x[0][0] * y[0][1] + x[0][1] * y[1][1]),
         (x[1][0] * y[0][0] + x[1][1] * y[1][0], x[1][0] * y[0][1] + x[1][1] * y[1][1]))
    if n is None:
        return z
    return tuple(tuple(v % n for v in row) for row in z)


def key6(m):
    a = tuple(v % 6 for row in m for v in row)
    b = tuple((-v) % 6 for row in m for v in row)
    return min(a, b)


def chi_table(es, eu):
    """Exponent table e(h) in Z/6 with chi(h) = exp(i pi e / 3), for h in PSL(2, Z/6), from Z/6 exponents
    (es, eu) for chi(S) = exp(i pi es / 3) and chi(U) = exp(i pi eu / 3). Returns None if inconsistent."""
    S = mul(A, B)
    U = mul(B, C)
    es = es % 6
    eu = eu % 6
    table = {key6(((1, 0), (0, 1))): 0}
    dq = deque([(((1, 0), (0, 1)), 0)])
    while dq:
        m, e = dq.popleft()
        for g, eg in ((S, es), (U, eu)):
            m2 = mul(m, g, 6)
            k2 = key6(m2)
            e2 = (e + eg) % 6
            if k2 in table:
                if table[k2] != e2:
                    return None
            else:
                table[k2] = e2
                dq.append((m2, e2))
    return table


def six_angles_check():
    """Try all 36 pairs (es, eu) of sixth roots of unity on PSL(2, Z/6); retain those that define a character."""
    found = []
    for es in range(6):
        for eu in range(6):
            tab = chi_table(es, eu)
            if tab is None:
                continue
            lk = tab[key6(((1, 1), (0, 1)))]
            rk = tab[key6(((1, 0), (1, 1)))]
            found.append((lk, rk))
    return found


# ======================================================================= the one sum by Chebyshev collocation
def cheb_cache(n_nodes, m_direct, period, p_max=12):
    j = np.arange(n_nodes)
    x = 1.0 + np.cos(PI * j / (n_nodes - 1))
    t_inv = np.linalg.inv(np.cos(np.outer(j, j) * PI / (n_nodes - 1)))
    ns = np.arange(1, m_direct + 1, dtype=float)
    y = 1.0 / (ns[:, None] + x[None, :])
    cos_t = np.cos(np.arange(n_nodes)[:, None, None] * np.arccos(y - 1.0)[None, :, :])
    logs = np.log(ns[:, None] + x[None, :])
    poly = np.zeros((n_nodes, p_max + 1))
    poly[0, 0] = 1.0
    poly[1, 0], poly[1, 1] = -1.0, 1.0
    for k in range(1, n_nodes - 1):
        poly[k + 1, 0] = -2.0 * poly[k, 0] - poly[k - 1, 0]
        for p in range(1, p_max + 1):
            poly[k + 1, p] = 2.0 * poly[k, p - 1] - 2.0 * poly[k, p] - poly[k - 1, p]
    return {"x": x, "t_inv": t_inv, "ns": ns, "cos_t": cos_t, "logs": logs, "poly": poly,
            "period": period, "m_direct": m_direct, "p_max": p_max, "n_nodes": n_nodes}


def em_tail(a, big_a):
    """sum_{q >= 0} (big_a + q)^(-a), Euler-Maclaurin (analytic in a)."""
    out = np.exp((1.0 - a) * np.log(big_a)) / (a - 1.0) + 0.5 * np.exp(-a * np.log(big_a))
    bern = (1.0 / 6.0, -1.0 / 30.0, 1.0 / 42.0, -1.0 / 30.0)
    rising = a
    for jj, b2j in enumerate(bern, start=1):
        out = out + (b2j / math.factorial(2 * jj)) * rising * np.exp((-a - 2 * jj + 1) * np.log(big_a))
        rising = rising * (a + 2 * jj - 1) * (a + 2 * jj)
    return out


def cheb_operator(s, cache, rho_l, rho_b):
    per = cache["period"]
    d = rho_l.shape[0]
    n_nodes = cache["n_nodes"]
    w = np.exp(-2.0 * s * cache["logs"])
    linv = np.linalg.inv(rho_l)
    total = np.zeros((d * n_nodes, d * n_nodes), dtype=complex)
    for r in range(1, per + 1):
        sel = (cache["ns"].astype(int) % per) == (r % per)
        raw = np.einsum("ij,kij->jk", w[sel], cache["cos_t"][:, sel, :])
        q0 = int(math.floor((cache["m_direct"] - r) / per)) + 1
        sums = np.zeros((n_nodes, cache["p_max"] + 1), dtype=complex)
        for p in range(cache["p_max"] + 1):
            a = 2.0 * s + p
            big_a = q0 + (cache["x"] + r) / per
            sums[:, p] = np.exp(-a * math.log(per)) * em_tail(a, big_a)
        raw = raw + sums @ cache["poly"].T
        m_r = np.linalg.matrix_power(linv, r) @ rho_b
        total = total + np.kron(m_r, raw @ cache["t_inv"])
    return total


def cheb_dets(s, cache, rho_l, rho_b):
    m = cheb_operator(s, cache, rho_l, rho_b)
    e = np.eye(m.shape[0])
    return complex(np.linalg.det(e - m)), complex(np.linalg.det(e + m))


def cheb_refine(r0, side, cache, rho_l, rho_b):
    def f(sv):
        dm, dp = cheb_dets(sv, cache, rho_l, rho_b)
        return dm if side == "minus" else dp
    s0, s1 = complex(0.5, r0 - 0.003), complex(0.5, r0 + 0.003)
    f0, f1 = f(s0), f(s1)
    for _ in range(25):
        if abs(f1 - f0) < 1e-300:
            break
        s2 = s1 - f1 * (s1 - s0) / (f1 - f0)
        s0, f0 = s1, f1
        s1, f1 = s2, f(s2)
        if abs(s1 - s0) < 1e-12:
            break
    return s1, abs(f1)


def cheb_scan_roots(cache, rho_l, rho_b, r_lo=0.1, r_hi=7.5, step=0.05):
    rs = np.arange(r_lo, r_hi + 1e-9, step)
    vm, vp = [], []
    for r in rs:
        dm, dp = cheb_dets(complex(0.5, float(r)), cache, rho_l, rho_b)
        vm.append(abs(dm))
        vp.append(abs(dp))
    found = {"minus": [], "plus": []}
    for side, v in (("minus", vm), ("plus", vp)):
        for i in range(1, len(v) - 1):
            if v[i] < v[i - 1] and v[i] < v[i + 1]:
                z, res = cheb_refine(float(rs[i]), side, cache, rho_l, rho_b)
                if res < 1e-8 and abs(z.real - 0.5) < 1e-8 and r_lo < z.imag < r_hi:
                    if not any(abs(z.imag - prev) < 1e-3 for prev in found[side]):
                        found[side].append(float(z.imag))
        found[side].sort()
    return found


def cheb_winding(cache, rho_l, rho_b, x0, x1, y0, y1, nx=16, ny=180):
    pts = [complex(x0 + (x1 - x0) * k / nx, y0) for k in range(nx)]
    pts += [complex(x1, y0 + (y1 - y0) * k / ny) for k in range(ny)]
    pts += [complex(x1 - (x1 - x0) * k / nx, y1) for k in range(nx)]
    pts += [complex(x0, y1 - (y1 - y0) * k / ny) for k in range(ny)]
    pts.append(pts[0])
    vals = [cheb_dets(p, cache, rho_l, rho_b) for p in pts]
    out = {}
    for i, side in enumerate(("minus", "plus")):
        ang, mx = 0.0, 0.0
        for a_, b_ in zip(vals[:-1], vals[1:]):
            da = cmath.phase(b_[i] / a_[i])
            ang += da
            mx = max(mx, abs(da))
        out[side] = (ang / (2.0 * PI), mx)
    return out


# ======================================================================= the tones in the histories
def history_peaks(cls16, k, cut=10.5, width=4.2):
    data = []
    for w in cls16.values():
        m = imat(w)
        t = m[0][0] + m[1][1]
        data.append((2.0 * math.acosh(0.5 * t), w.count(0) - w.count(1)))
    grid = np.linspace(0.5, 9.5, 361)
    amp = np.zeros_like(grid, dtype=complex)
    for ell, phi in data:
        m = 1
        while m * ell <= cut:
            ml = m * ell
            win = math.exp(-0.5 * (ml / width) ** 2)
            wt = (ell / (2.0 * math.sinh(0.5 * ml))) * win * cmath.exp(1j * PI * k * m * phi / 3.0)
            amp += wt * np.cos(grid * ml)
            m += 1
    re_amp = amp.real
    peaks = [(float(grid[i]), float(re_amp[i])) for i in range(1, len(grid) - 1)
             if re_amp[i] > re_amp[i - 1] and re_amp[i] > re_amp[i + 1] and re_amp[i] > 1.0]
    return sorted(peaks, key=lambda p: -p[1])[:8], float(np.max(np.abs(amp.imag)))


# ======================================================================= validation
def is_fin(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def nonneg_lt(v, hi):
    return is_fin(v) and 0.0 <= v < hi


def nonneg_le(v, hi):
    return is_fin(v) and 0.0 <= v <= hi


def validate(pj, own):
    fails = []
    angles, cls, phi, induced_err, sums, scan_cc, bench_cc, wind_off_cc, wind_on_cc, peaks_cc, peak_im_cc, det_sym, n_cls16 = own
    # S1
    ks = sorted(r["k"] for r in pj["six_angles"])
    if ks != [0, 1, 2, 3, 4, 5] or sorted(lk for lk, _ in angles) != [0, 1, 2, 3, 4, 5]:
        fails.append("S1: six angles")
    if any((lk + rk) % 6 for lk, rk in angles):
        fails.append("S1: chi(r) is not conj chi(l)")
    for r in pj["six_angles"]:
        if not (nonneg_le(r["chi_l_minus_exp"], 1e-12) and nonneg_le(r["chi_r_minus_conj_chi_l"], 1e-12)):
            fails.append("S1: producer angle row")
    # S2-S4
    h = pj["histories"]
    if h["primitive_classes"] != len(cls):
        fails.append("S2: class count")
    if not (nonneg_lt(h["max_product_minus_formula"], 1e-12) and nonneg_lt(h["max_reverse_difference"], 1e-12)):
        fails.append("S2/S4")
    pairs = sum(1 for w in cls.values() if min(tuple(1 - x for x in w)[i:] + tuple(1 - x for x in w)[:i]
                                                 for i in range(len(w))) != min(w[i:] + w[:i] for i in range(len(w))))
    if sorted(r["k"] for r in h["mirror"]) != [0, 1, 2, 3, 4, 5]:
        fails.append("S3: mirror k set")
    for r in h["mirror"]:
        k = r["k"]
        told = sum(1 for w in cls.values() if (k * phi[w]) % 3 != 0)
        if r["classes_whose_mirror_is_another_class"] != pairs:
            fails.append(f"S3: pairs at k={k}")
        if not (r["told_from_mirror_numerically"] == r["told_by_3_not_dividing_k_phi"] == told):
            fails.append(f"S3: told at k={k}")
    if not all(r["told_by_3_not_dividing_k_phi"] == 0 for r in h["mirror"] if r["k"] in (0, 3)):
        fails.append("S3: k = 0 or 3 hears")
    # S5
    we = pj["with_the_exchange"]
    if not all(nonneg_lt(we[x], 1e-12) for x in ("odd", "even_minus_2cos", "mirror", "relations")):
        fails.append("S5: producer")
    if max(induced_err.values()) > 1e-12:
        fails.append("S5: countercheck induced weight")
    # S6
    so = pj["sum_over_histories"]
    if not (nonneg_lt(so["imag"], 1e-10) and nonneg_lt(so["k_vs_6_minus_k"], 1e-10)) or max(sums) > 1e-10:
        fails.append("S6")
    # S7-S9
    os_ = pj["one_sum"]
    for k in ("1", "2"):
        blk = os_[k]
        if not nonneg_lt(blk["max_det_minus_minus_det_plus"], 1e-10):
            fails.append(f"S7 at k={k}")
        if not nonneg_lt(blk["max_det_diff_scrambled_basis"], 1e-10):
            fails.append(f"S7 scrambled at k={k}")
        if not all(t.get("side") in ("minus", "plus") for t in blk["tones"]):
            fails.append(f"S8 invalid side k={k}")
        if not all(is_fin(t.get("r_40")) for t in blk["tones"]):
            fails.append(f"S8 non-finite r_40 k={k}")
        else:
            for side in ("minus", "plus"):
                prod_r = sorted(t["r_40"] for t in blk["tones"] if t["side"] == side)
                cc_r = scan_cc[k][side]
                w_on_cc, step_on_cc = wind_on_cc[k][side]
                w_off_cc, step_off_cc = wind_off_cc[k][side]
                if abs(w_off_cc) > 0.05 or step_off_cc > 1.0:
                    fails.append(f"Chebyshev off-line winding k={k} {side}")
                if abs(w_on_cc - len(cc_r)) > 0.05 or step_on_cc > 1.0:
                    fails.append(f"Chebyshev on-line winding mismatch k={k} {side}")
                if len(prod_r) != len(cc_r):
                    fails.append(f"S8 tone count mismatch k={k} {side}: {len(prod_r)} vs {len(cc_r)}")
                else:
                    for pr, cr in zip(prod_r, cc_r):
                        if abs(pr - cr) > 5e-6:
                            fails.append(f"Chebyshev disagrees at k={k} {side}: {pr} vs {cr}")
                wp_off = blk["winding"][side]
                wp_on = blk["winding_on_line"][side]
                if not (is_fin(wp_off["winding"]) and nonneg_le(wp_off["largest_step_radians"], 1.0)):
                    fails.append(f"S9 off-line invalid k={k} {side}")
                elif abs(wp_off["winding"]) > 0.05:
                    fails.append(f"S9 off-line k={k} {side}")
                if not (is_fin(wp_on["winding"]) and nonneg_le(wp_on["largest_step_radians"], 1.0)):
                    fails.append(f"S9 on-line invalid k={k} {side}")
                elif abs(wp_on["winding"] - len(cc_r)) > 0.05:
                    fails.append(f"S9 on-line k={k} {side}")
            rs = sorted(t["r_40"] for t in blk["tones"] if t["side"] == "minus")
            rp = sorted(t["r_40"] for t in blk["tones"] if t["side"] == "plus")
            if [round(x, 6) for x in rs] != [round(x, 6) for x in rp]:
                fails.append(f"S8 at k={k}: the two sides differ")
        for t in blk["tones"]:
            req = ("r_24", "r_32", "r_40", "re_minus_half_32", "re_minus_half_40",
                   "residual_32", "residual_40", "truncation_difference", "truncation_difference_32_40")
            if not all(is_fin(t.get(f)) for f in req):
                fails.append(f"S8 non-finite tone field k={k}")
                continue
            if not (nonneg_le(t["re_minus_half_40"], 1e-6) and nonneg_le(t["re_minus_half_32"], 1e-3)
                    and nonneg_le(t["residual_40"], 1e-8) and nonneg_le(t["residual_32"], 1e-6)
                    and nonneg_le(t["truncation_difference"], 1e-2)):
                fails.append(f"S8 root quality k={k} {t['r_40']}")
            if not nonneg_le(t["truncation_difference_32_40"], 5e-5):
                fails.append(f"S8 truncation_difference_32_40 out of range k={k} {t['r_40']}")
            if abs(t["r_40"] - t["r_32"]) > t["truncation_difference_32_40"] + 1e-8:
                fails.append(f"S8 r_40/r_32 inconsistent k={k} {t['r_40']}")
        if not (is_fin(blk["smallest_abs_det_on_real_axis"]) and blk["smallest_abs_det_on_real_axis"] > 1e-3):
            fails.append(f"S9 real axis at k={k}")
    for k, side, ref in (("0", "plus", 9.53369526135), ("3", "minus", 3.70330780122), ("3", "plus", 5.87935415776)):
        if not all(t.get("side") in ("minus", "plus") for t in os_[k]["tones"]):
            fails.append(f"S8 benchmark invalid side k={k}")
        ts = [x for x in os_[k]["tones"] if x.get("side") == side]
        own_r = bench_cc[(k, side)]
        if len(ts) != 1:
            fails.append(f"S8 benchmark missing k={k} {side}")
        else:
            t = ts[0]
            if not (is_fin(t.get("r_40")) and nonneg_le(t.get("re_minus_half_40"), 1e-6)
                    and nonneg_le(t.get("residual_40"), 1e-8) and nonneg_le(t.get("truncation_difference_32_40"), 5e-5)):
                fails.append(f"S8 benchmark invalid k={k} {side}")
            elif abs(t["r_40"] - own_r) > 5e-6:
                fails.append(f"S8 benchmark mismatch k={k} {side}")
        if abs(own_r - ref) > 1e-7:
            fails.append(f"Chebyshev misses reference k={k} {side}")
    if max(det_sym) > 1e-10:
        fails.append("Chebyshev: det(I - L) != det(I + L) or basis-dependent")
    # S10
    hp = pj["history_peaks"]
    if hp["max_letters"] != 16 or hp["primitive_classes"] != n_cls16:
        fails.append("S10: producer word count")
    if not nonneg_lt(hp["max_abs_imag"], 1e-11) or max(peak_im_cc.values()) > 1e-11:
        fails.append("S10: imaginary part did not cancel")
    for k, targets in ((1, (2.956, 4.514)), (2, (3.536, 5.504))):
        p_prod = hp["peaks"][str(k)]
        p_cc = [[round(p, 3), round(a, 3)] for p, a in peaks_cc[k]]
        if len(p_prod) != len(p_cc) or any(abs(a[0] - b[0]) > 1e-3 or abs(a[1] - b[1]) > 1e-2 for a, b in zip(p_prod, p_cc)):
            fails.append(f"S10: producer vs countercheck peaks k={k}")
        for tgt in targets:
            if not any(abs(p - tgt) <= 0.1 for p, _ in peaks_cc[k]):
                fails.append(f"S10 at k={k}: no peak near {tgt}")
    return fails


def s8_as_written(pj):
    """S8 of EXPECTATIONS_SIX.md, literally: expected lowest tones within 2e-5 and truncations 24/32 within 1e-6."""
    rows = []
    exp = {"1": [2.95646, 4.51371, 5.81485], "2": [3.53600, 5.50406, 6.64660]}
    for k, vals in exp.items():
        got = sorted((t["r_32"], t["truncation_difference"]) for t in pj["one_sum"][k]["tones"] if t["side"] == "minus")
        for e, (r, td) in zip(vals, got):
            rows.append({"k": k, "expected": e, "r_32": r, "within_2e-5": int(abs(r - e) <= 2e-5),
                         "truncations_within_1e-6": int(td <= 1e-6)})
    for k, side, e in (("0", "plus", 9.53370), ("3", "minus", 3.70331), ("3", "plus", 5.87935)):
        t = [x for x in pj["one_sum"][k]["tones"] if x["side"] == side][0]
        rows.append({"k": k, "expected": e, "r_32": t["r_32"], "within_2e-5": int(abs(t["r_32"] - e) <= 2e-5),
                     "truncations_within_1e-6": int(t["truncation_difference"] <= 1e-6)})
    return rows


def faults(pj, own):
    out = []
    def mut(name, fn):
        p2 = copy.deepcopy(pj)
        fn(p2)
        out.append((name, len(validate(p2, own)) > 0))
    mut("angle k missing", lambda p: p["six_angles"].pop(2))
    mut("angle row error", lambda p: p["six_angles"][1].__setitem__("chi_l_minus_exp", 1e-6))
    mut("class count", lambda p: p["histories"].__setitem__("primitive_classes", 744))
    mut("reverse heard", lambda p: p["histories"].__setitem__("max_reverse_difference", 0.5))
    mut("product formula", lambda p: p["histories"].__setitem__("max_product_minus_formula", 1e-6))
    mut("mirror told k=1", lambda p: p["histories"]["mirror"][1].__setitem__("told_from_mirror_numerically", 1))
    mut("mirror told k=3", lambda p: p["histories"]["mirror"][3].__setitem__("told_by_3_not_dividing_k_phi", 5))
    mut("mirror pairs k=2", lambda p: p["histories"]["mirror"][2].__setitem__("classes_whose_mirror_is_another_class", 1))
    mut("odd not silent", lambda p: p["with_the_exchange"].__setitem__("odd", 0.3))
    mut("even not 2cos", lambda p: p["with_the_exchange"].__setitem__("even_minus_2cos", 1e-5))
    mut("mirror heard with exchange", lambda p: p["with_the_exchange"].__setitem__("mirror", 0.2))
    mut("relations", lambda p: p["with_the_exchange"].__setitem__("relations", 1e-4))
    mut("sum imag", lambda p: p["sum_over_histories"].__setitem__("imag", 1e-3))
    mut("k vs 6-k", lambda p: p["sum_over_histories"].__setitem__("k_vs_6_minus_k", 1e-3))
    mut("sides differ k=1", lambda p: p["one_sum"]["1"].__setitem__("max_det_minus_minus_det_plus", 1e-3))
    mut("scrambled basis diff k=2", lambda p: p["one_sum"]["2"].__setitem__("max_det_diff_scrambled_basis", 1e-3))
    mut("tone moved k=1", lambda p: p["one_sum"]["1"]["tones"][0].__setitem__("r_40", 2.9570))
    mut("tone moved k=2", lambda p: [t.__setitem__("r_40", t["r_40"] + 1e-3) for t in p["one_sum"]["2"]["tones"] if t["side"] == "minus"][:1])
    mut("tone dropped k=1 (5th tone missing)", lambda p: p["one_sum"]["1"]["tones"].pop(4))
    mut("tone dropped k=2", lambda p: p["one_sum"]["2"].__setitem__("tones", [t for t in p["one_sum"]["2"]["tones"] if t["side"] == "plus"]))
    mut("plus side moved k=1", lambda p: [t.__setitem__("r_40", t["r_40"] + 1e-4) for t in p["one_sum"]["1"]["tones"] if t["side"] == "plus"][:1])
    mut("off line k=2", lambda p: p["one_sum"]["2"]["tones"][0].__setitem__("re_minus_half_40", 1e-3))
    mut("residual_40 bad k=1", lambda p: p["one_sum"]["1"]["tones"][0].__setitem__("residual_40", 1e-5))
    mut("truncation_diff_32_40 inflated k=1", lambda p: (p["one_sum"]["1"]["tones"][0].__setitem__("truncation_difference_32_40", 10.0),
                                                          p["one_sum"]["1"]["tones"][0].__setitem__("r_40", 3.5)))
    mut("winding step too coarse k=2", lambda p: p["one_sum"]["2"]["winding"]["plus"].__setitem__("largest_step_radians", 2.5))
    mut("winding off-line k=1", lambda p: p["one_sum"]["1"]["winding"]["minus"].__setitem__("winding", 1.0))
    mut("winding on-line k=1 wrong count", lambda p: p["one_sum"]["1"]["winding_on_line"]["minus"].__setitem__("winding", 4.0))
    mut("real axis k=2", lambda p: p["one_sum"]["2"].__setitem__("smallest_abs_det_on_real_axis", 0.0))
    mut("benchmark k=0", lambda p: p["one_sum"]["0"]["tones"][0].__setitem__("r_40", 9.5340))
    mut("benchmark k=3", lambda p: p["one_sum"]["3"]["tones"][1].__setitem__("r_40", 5.8800))
    mut("history_peaks word count", lambda p: p["history_peaks"].__setitem__("primitive_classes", 8797))
    mut("history_peaks imag nonzero", lambda p: p["history_peaks"].__setitem__("max_abs_imag", 1e-3))
    mut("history_peaks shifted k=1", lambda p: p["history_peaks"]["peaks"]["1"][0].__setitem__(0, 9.999))
    mut("mirror row missing k=5", lambda p: p["histories"]["mirror"].pop())
    mut("negative error norm", lambda p: p["with_the_exchange"].__setitem__("odd", -1.0))
    mut("unknown tone side bogus", lambda p: p["one_sum"]["1"]["tones"].append({**p["one_sum"]["1"]["tones"][0], "side": "bogus"}))
    mut("tone r_40 is None", lambda p: p["one_sum"]["1"]["tones"][0].__setitem__("r_40", None))
    # 3 pipeline faults inside own state
    own_bad_b = list(own)
    own_bad_b[6] = {**own[6], ("0", "plus"): 9.54}
    out.append(("pipeline: benchmark shifted", len(validate(pj, tuple(own_bad_b))) > 0))
    own_bad_w = list(own)
    own_bad_w[7] = copy.deepcopy(own[7])
    own_bad_w[7]["1"]["minus"] = (1.0, 0.2)
    out.append(("pipeline: off-line winding nonzero", len(validate(pj, tuple(own_bad_w))) > 0))
    own_bad_s = list(own)
    own_bad_s[11] = [1e-4]
    out.append(("pipeline: basis symmetry broken", len(validate(pj, tuple(own_bad_s))) > 0))
    return out


def haar_u2(rng):
    z = (rng.standard_normal((2, 2)) + 1j * rng.standard_normal((2, 2))) / math.sqrt(2.0)
    q, r = np.linalg.qr(z)
    d = np.diag(r)
    return q * (d / np.abs(d))[None, :]


def main():
    pj = json.loads((HERE / "six_angles_results.json").read_text())
    angles = six_angles_check()
    cls = classes(12)
    phi = {w: w.count(0) - w.count(1) for w in cls.values()}
    # S5 by the PSL(2, Z/6) table
    induced_err = {"odd": 0.0, "even": 0.0, "mirror": 0.0, "relations": 0.0, "table_vs_phi": 0.0}
    sums = []
    for s_val in (1, -1):
        for u_idx in (0, 1, 2):
            tab = chi_table(0 if s_val == 1 else 3, 2 * u_idx)
            k = tab[key6(((1, 1), (0, 1)))]
            z = cmath.exp(1j * PI * k / 3)

            def chi(m):
                return cmath.exp(1j * PI * tab[key6(m)] / 3)

            def rho(g):
                out = np.zeros((2, 2), dtype=complex)
                for jj, tj in enumerate((((1, 0), (0, 1)), B)):
                    gt = mul(g, tj)
                    det = gt[0][0] * gt[1][1] - gt[0][1] * gt[1][0]
                    ii = 0 if det == 1 else 1
                    ti = (((1, 0), (0, 1)), B)[ii]
                    hh = mul(ti, gt) if ii == 1 else gt
                    out[ii, jj] = chi(hh)
                return out
            ra, rb, rc = rho(A), rho(B), rho(C)
            e = np.eye(2)
            induced_err["relations"] = max(induced_err["relations"], max(
                float(np.max(np.abs(x))) for x in (ra @ ra - e, rb @ rb - e, rc @ rc - e,
                                                    np.linalg.matrix_power(ra @ rb, 2) - e,
                                                    np.linalg.matrix_power(rb @ rc, 3) - e)))
            rl = rc @ ra
            rr = rb @ rl @ rb
            tot = 0j
            for w in cls.values():
                m = np.eye(2, dtype=complex)
                for x in w:
                    m = m @ (rl if x == 0 else rr)
                t = complex(np.trace(m))
                induced_err["even"] = max(induced_err["even"], abs(t - 2 * math.cos(PI * k * phi[w] / 3)))
                induced_err["table_vs_phi"] = max(induced_err["table_vs_phi"], abs(chi(imat(w)) - z ** phi[w]))
                mm = np.eye(2, dtype=complex)
                for x in w:
                    mm = mm @ (rr if x == 0 else rl)
                induced_err["mirror"] = max(induced_err["mirror"], abs(t - complex(np.trace(mm))))
                induced_err["odd"] = max(induced_err["odd"], abs(complex(np.trace(m @ rb))), abs(complex(np.trace(ra @ m))))
                ell = 2.0 * math.acosh(0.5 * (imat(w)[0][0] + imat(w)[1][1]))
                tot += (z ** phi[w]) * math.exp(-ell / 4.0) * (ell < 12.0)
            sums.append(abs(tot.imag))

    # the one sum by Chebyshev (independent root scan + on/off-line winding + Haar-scrambled basis)
    def weight(k):
        if k == 0:
            return np.array([[1.0 + 0j]]), np.array([[1.0 + 0j]]), 1
        if k == 3:
            return np.array([[-1.0 + 0j]]), np.array([[1.0 + 0j]]), 2
        z = cmath.exp(1j * PI * k / 3)
        return np.diag([z, np.conj(z)]), np.array([[0, 1], [1, 0]], dtype=complex), 6 // math.gcd(6, k)

    rng_h = np.random.default_rng(771228)
    scan_cc, wind_off_cc, wind_on_cc = {}, {}, {}
    det_sym = []
    for k in (1, 2):
        rl, rb, per = weight(k)
        cache = cheb_cache(40, 600, per)
        scan_cc[str(k)] = cheb_scan_roots(cache, rl, rb, 0.1, 7.5, 0.05)
        wind_off_cc[str(k)] = cheb_winding(cache, rl, rb, 0.55, 1.05, 0.1, 7.5, 16, 180)
        wind_on_cc[str(k)] = cheb_winding(cache, rl, rb, 0.45, 0.55, 0.1, 7.5, 16, 200)
        u2 = haar_u2(rng_h)
        rl_s, rb_s = u2 @ rl @ u2.conj().T, u2 @ rb @ u2.conj().T
        for rr_ in (1.3, 2.2, 4.1, 6.0):
            dm, dp = cheb_dets(complex(0.5, rr_), cache, rl, rb)
            dms, dps = cheb_dets(complex(0.5, rr_), cache, rl_s, rb_s)
            denom = max(1.0, abs(dm))
            det_sym.append(max(abs(dm - dp), abs(dms - dps), abs(dm - dms)) / denom)

    bench_cc = {}
    for k_str, side, ref in (("0", "plus", 9.53369526), ("3", "minus", 3.70331), ("3", "plus", 5.87935)):
        rl, rb, per = weight(int(k_str))
        cache = cheb_cache(40, 600, per)
        z_own, _ = cheb_refine(ref, side, cache, rl, rb)
        bench_cc[(k_str, side)] = float(z_own.imag)

    cls16 = classes(16)
    peaks_cc, peak_im_cc = {}, {}
    for k in (1, 2):
        peaks_cc[k], peak_im_cc[k] = history_peaks(cls16, k)

    own = (angles, cls, phi, induced_err, sums, scan_cc, bench_cc, wind_off_cc, wind_on_cc,
           peaks_cc, peak_im_cc, det_sym, len(cls16))
    fails = validate(pj, own)
    fl = faults(pj, own)
    out = {
        "discrepancies": fails,
        "classes": len(cls),
        "classes_16": len(cls16),
        "angles_found": sorted(angles),
        "induced_errors": {k: float(f"{v:.3e}") for k, v in induced_err.items()},
        "max_abs_imag_sum": float(f"{max(sums):.3e}"),
        "chebyshev_scanned_tones": {k: {s: [float(f"{r:.9f}") for r in v] for s, v in d.items()} for k, d in scan_cc.items()},
        "chebyshev_benchmarks": {f"{k}|{s}": float(f"{r:.9f}") for (k, s), r in sorted(bench_cc.items())},
        "chebyshev_winding_off_line": {k: {s: [float(f"{w:.3e}"), float(f"{st:.4f}")] for s, (w, st) in d.items()} for k, d in wind_off_cc.items()},
        "chebyshev_winding_on_line": {k: {s: [float(f"{w:.6f}"), float(f"{st:.4f}")] for s, (w, st) in d.items()} for k, d in wind_on_cc.items()},
        "chebyshev_det_symmetry_and_haar": float(f"{max(det_sym):.3e}"),
        "history_peaks": {str(k): [[round(p, 3), round(a, 3)] for p, a in v] for k, v in peaks_cc.items()},
        "history_peaks_max_imag": {str(k): float(f"{v:.3e}") for k, v in peak_im_cc.items()},
        "expectation_S8_as_written": s8_as_written(pj),
        "planted_faults_caught": sum(1 for _, ok in fl if ok),
        "planted_faults_total": len(fl),
        "planted_faults_missed": [n for n, ok in fl if not ok],
    }
    (HERE / "six_angles_countercheck_results.json").write_text(json.dumps(out, indent=1, sort_keys=True) + "\n")
    print("discrepancies:", fails)
    print("planted:", out["planted_faults_caught"], "of", out["planted_faults_total"], out["planted_faults_missed"])
    print("cheb scanned:", out["chebyshev_scanned_tones"])
    print("cheb wind on:", out["chebyshev_winding_on_line"], "off:", out["chebyshev_winding_off_line"])
    print("det sym + haar:", out["chebyshev_det_symmetry_and_haar"])


if __name__ == "__main__":
    main()
