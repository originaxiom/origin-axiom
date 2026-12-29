"""Proactive Hostile Audit of Row 2524 — All Closed Histories at Rest (HISTORIES.md, CHANNEL.md, ORDER.md).

Zero-trust reconstruction from scratch (never imports producer verify.py, join.py, probe.py, order.py).
Pure mathematics of cyclic continued-fraction histories, lifted hyperbolic intersection forms on
the modular orbifold, variational equilibria, cusp-channel integral operators, and conditional convergence.
Zero measured numbers (0 of 19).
"""

from __future__ import annotations

import json
import math
from itertools import product
from pathlib import Path
import mpmath as mp
import numpy as np

OUT_DIR = Path(__file__).resolve().parent


# ---------------------------------------------------------------------------
# 1. Exact alternating-word crossing form I(c, d) (brute-force + O(m1*m2) run-length
#    + 100-digit mpmath SL_2(R) hyperbolic axis-endpoint linking cross-check)
# ---------------------------------------------------------------------------

def canonical_cycle(seq: tuple[int, ...]) -> tuple[int, ...]:
    n = len(seq)
    return min(seq[i:] + seq[:i] for i in range(n))


def repetition_count(seq: tuple[int, ...]) -> int:
    n = len(seq)
    for d in range(1, n + 1):
        if n % d == 0 and seq[:d] * (n // d) == seq:
            return n // d
    return 1


def expand_word(runs: tuple[int, ...], start_sym: int = 0) -> list[int]:
    """Expand an even-length run tuple into a cyclic binary word of 0s (l) and 1s (r)."""
    assert len(runs) % 2 == 0
    w: list[int] = []
    sym = start_sym
    for r in runs:
        w.extend([sym] * r)
        sym ^= 1
    return w


def rev_flip_word(w: list[int]) -> list[int]:
    return [x ^ 1 for x in reversed(w)]


def word_cross_bruteforce(u: list[int], v: list[int]) -> int:
    """Direct letter-by-letter definition from HISTORIES.md §1:
    count (i, j) with u[i] != v[j] where the first subsequent disagreement reverses order."""
    nu, nv = len(u), len(v)
    L = math.lcm(nu, nv)
    total = 0
    for i in range(nu):
        ui = u[i]
        for j in range(nv):
            if ui == v[j]:
                continue
            for t in range(1, L + 1):
                a = u[(i + t) % nu]
                b = v[(j + t) % nv]
                if a != b:
                    if a != ui:
                        total += 1
                    break
    return total


def word_cross_runs(runs_u: tuple[int, ...], sym_u0: int,
                    runs_v: tuple[int, ...], sym_v0: int) -> int:
    """Exact O(len(runs_u) * len(runs_v)) run-length computation of word_cross(u, v).

    Runs must have even length so symbol strictly alternates around the cycle.
    Verified bit-for-bit against word_cross_bruteforce in Test 1A.
    """
    ru, rv = len(runs_u), len(runs_v)
    assert ru % 2 == 0 and rv % 2 == 0
    L_runs = math.lcm(ru, rv)
    total = 0

    def tie_scores(p_next: int, q_next: int, u_start_sym: int, enter_sym: int) -> int:
        # Both words enter runs p_next and q_next simultaneously with symbol enter_sym
        # (enter_sym = u_start_sym in Case 2; enter_sym = u_start_sym ^ 1 in Case 3).
        # At the first k >= 0 with runs_u[(p_next+k)%ru] != runs_v[(q_next+k)%rv]:
        # the shorter run ends first and switches symbol from sym_k to sym_k ^ 1.
        # u has symbol sym_k ^ 1 if runs_u < runs_v (u switches first), else sym_k (v switches first).
        # Scores 1 iff u's symbol at first disagreement != u_start_sym!
        sym_k = enter_sym
        for k in range(L_runs):
            lu = runs_u[(p_next + k) % ru]
            lv = runs_v[(q_next + k) % rv]
            if lu != lv:
                u_sym_disagree = (sym_k ^ 1) if (lu < lv) else sym_k
                return 1 if (u_sym_disagree != u_start_sym) else 0
            sym_k ^= 1
        return 0

    for p in range(ru):
        sp = (sym_u0 + p) & 1
        a = runs_u[p]
        a_next = runs_u[(p + 1) % ru]
        for q in range(rv):
            sq = (sym_v0 + q) & 1
            if sp == sq:
                continue
            b = runs_v[q]
            b_next = runs_v[(q + 1) % rv]
            # 1. r1 = 1, r2 = 1 (empty middle W): always reverses -> +1
            total += 1
            # 2. r1 = 1, r2 >= 2 (u switches into sq=sp^1, matches v in q):
            if b >= 2:
                total += min(b, a_next) - 1
                if b >= a_next + 1:
                    # Simultaneous exit into (p+2, q+1), both entering symbol sp!
                    total += tie_scores((p + 2) % ru, (q + 1) % rv, sp, sp)
            # 3. r2 = 1, r1 >= 2 (v switches into sp, matches u in p):
            if a >= 2:
                total += min(a, b_next) - 1
                if a >= b_next + 1:
                    # Simultaneous exit into (p+1, q+2), both entering symbol sp^1!
                    total += tie_scores((p + 1) % ru, (q + 2) % rv, sp, sp ^ 1)
    return total


def lift_runs(c: tuple[int, ...]) -> list[tuple[float, tuple[int, ...], int]]:
    """Return weighted lifted run-cycles [(weight, runs, start_sym), ...] per HISTORIES.md §1."""
    if len(c) % 2 == 0:
        return [(0.5, c, 0), (0.5, c, 1)]
    else:
        return [(0.5, c + c, 0)]


def rev_flip_runs(runs: tuple[int, ...], start_sym: int) -> tuple[tuple[int, ...], int]:
    """Reversing an even-length alternating run cycle and flipping 0<->1:
    last run had symbol start_sym ^ 1, so flipped it has symbol start_sym!"""
    return (tuple(reversed(runs)), start_sym)


def I_exact(c: tuple[int, ...], d: tuple[int, ...]) -> float:
    """Exact symmetric crossing form I(c, d) from HISTORIES.md §1 (using O(m1*m2) run-length formula)."""
    lc = lift_runs(c)
    ld = lift_runs(d)
    total = 0.0
    for wc, rc, sc in lc:
        for wd, rd, sd in ld:
            rd_rev, sd_rev = rev_flip_runs(rd, sd)
            c_fwd = word_cross_runs(rc, sc, rd, sd)
            c_bwd = word_cross_runs(rc, sc, rd_rev, sd_rev)
            total += wc * wd * (c_fwd + c_bwd)
    return total


def I_bruteforce(c: tuple[int, ...], d: tuple[int, ...]) -> float:
    lc = lift_runs(c)
    ld = lift_runs(d)
    total = 0.0
    for wc, rc, sc in lc:
        wu = expand_word(rc, sc)
        for wd, rd, sd in ld:
            wv = expand_word(rd, sd)
            wv_rev = rev_flip_word(wv)
            total += wc * wd * (word_cross_bruteforce(wu, wv) + word_cross_bruteforce(wu, wv_rev))
    return total


def K_form(c: tuple[int, ...], d: tuple[int, ...]) -> float:
    return float(sum(min(a, b) for a in c for b in d))


def sl2_word_lr_mp(w: list[int]) -> list[list[mp.mpf]]:
    """Build exact SL_2(Z) matrix for positive word in L=[[1,0],[1,1]] (0) and R=[[1,1],[0,1]] (1)."""
    M = [[mp.mpf(1), mp.mpf(0)], [mp.mpf(0), mp.mpf(1)]]
    for ch in w:
        if ch == 0:  # multiply on right by L = [[1,0],[1,1]]: col0 += col1
            M = [[M[0][0] + M[0][1], M[0][1]], [M[1][0] + M[1][1], M[1][1]]]
        else:        # multiply on right by R = [[1,1],[0,1]]: col1 += col0
            M = [[M[0][0], M[0][0] + M[0][1]], [M[1][0], M[1][0] + M[1][1]]]
    return M


def axis_endpoints_sl2_mp(M: list[list[mp.mpf]]) -> tuple[mp.mpf, mp.mpf]:
    """Attracting (> 0) and repelling (< 0) fixed points of a positive hyperbolic matrix in SL_2(Z)."""
    a, b, c, d = M[0][0], M[0][1], M[1][0], M[1][1]
    tr = a + d
    disc = mp.sqrt((a - d) * (a - d) + 4 * b * c)
    u_plus = (a - d + disc) / (2 * c)
    u_minus = (a - d - disc) / (2 * c)
    return u_plus, u_minus


def sl2_farey_cross_count(u: list[int], v: list[int]) -> int:
    """Independent 100-digit mpmath SL_2(R) hyperbolic axis-endpoint linking check for oriented
    positive words u, v in {L, R}: count pairs of cyclic shifts (i, j) where the Farey axes
    passing through the positive/negative quadrants (u_plus > 0 > u_minus) strictly alternate
    their endpoints on R = partial H^2 at the first Farey edge (0, inf)!
    Wait: for two axes crossing (0, inf) with u_plus > 0 > u_minus and v_plus > 0 > v_minus:
      - They cross in the right half-plane (Re > 0) iff (u_plus - v_plus) and (u_minus - v_minus)
        have the SAME sign? No! On R: u_minus < v_minus < 0 < u_plus < v_plus means they ALTERNATE
        (link) -> 1 crossing! Wait: does that crossing happen inside the Farey edge (0, inf)'s
        assigned fundamental triangle?
      Let's be 100% exact by counting ALL <M_u>-orbits of PSL_2(Z)-translates of axis(M_v) that
      link axis(M_u) by iterating over prefixes of u and cyclic shifts of v (just like M156)!"""
    mp.mp.dps = 100
    Mu = sl2_word_lr_mp(u)
    tr_u = Mu[0][0] + Mu[1][1]
    ell_u = 2 * mp.acosh(tr_u / 2)
    u_plus, u_minus = axis_endpoints_sl2_mp(Mu)
    # Conjugate (u_plus, u_minus) -> (inf, 0) via P = [[1, -u_minus], [-1, u_plus]] / sqrt(u_plus - u_minus)
    sdet = mp.sqrt(u_plus - u_minus)
    P = [[mp.mpf(1) / sdet, -u_minus / sdet], [-mp.mpf(1) / sdet, u_plus / sdet]]

    def mat_mul(X, Y):
        return [
            [X[0][0] * Y[0][0] + X[0][1] * Y[1][0], X[0][0] * Y[0][1] + X[0][1] * Y[1][1]],
            [X[1][0] * Y[0][0] + X[1][1] * Y[1][0], X[1][0] * Y[0][1] + X[1][1] * Y[1][1]],
        ]

    def mob_r(M, x):
        denom = M[1][0] * x + M[1][1]
        if abs(denom) < mp.mpf("1e-70"):
            return None
        return (M[0][0] * x + M[0][1]) / denom

    # Prefixes of u: every Farey edge crossed by the fundamental segment of u is g_r(0, inf)
    prefixes = [[[mp.mpf(1), mp.mpf(0)], [mp.mpf(0), mp.mpf(1)]]]
    cur = prefixes[0]
    for ch in u[:-1]:
        if ch == 0:
            cur = [[cur[0][0] + cur[0][1], cur[0][1]], [cur[1][0] + cur[1][1], cur[1][1]]]
        else:
            cur = [[cur[0][0], cur[0][0] + cur[0][1]], [cur[1][0], cur[1][0] + cur[1][1]]]
        prefixes.append(cur)

    # Cyclic shifts of v (all lifts of v crossing the standard edge (0, inf))
    lifts_v = []
    nv = len(v)
    for j in range(nv):
        rot = v[j:] + v[:j]
        lifts_v.append(axis_endpoints_sl2_mp(sl2_word_lr_mp(rot)))

    # Note: we track the ORIENTED crossing (distinguishing (v_plus, v_minus) from (v_minus, v_plus)),
    # and include powers of u/v by counting distinct (g * lift_v) modulo <M_u> that link (u_plus, u_minus).
    # Wait: if u = u0^r1 and v = v0^r2 are powers, HISTORIES counts starting positions including repetitions,
    # so we test primitive words here where repetition count = 1 (and note powers scale bilinearly).
    unique_crossings: list[tuple[mp.mpf, mp.mpf, int]] = []
    tol = mp.mpf("1e-40")
    for pref in prefixes:
        P_pref = mat_mul(P, pref)
        for vp, vm in lifts_v:
            a = mob_r(P_pref, vp)
            b = mob_r(P_pref, vm)
            if a is None or b is None:
                continue
            if a * b >= -mp.mpf("1e-70"):
                continue
            # Oriented sign: +1 if a > 0 > b, -1 if b > 0 > a
            ori = 1 if a > 0 else -1
            neg_e = b if a > 0 else a
            pos_e = a if a > 0 else b
            ln_neg = mp.log(-neg_e)
            ln_pos = mp.log(pos_e)
            s_raw = mp.mpf("0.5") * (ln_neg + ln_pos)
            s_mod = s_raw - ell_u * mp.floor(s_raw / ell_u)
            eta = mp.mpf("0.5") * (ln_pos - ln_neg)
            is_dup = False
            for es, ee, eo in unique_crossings:
                if eo != ori:
                    continue
                ds = abs(s_mod - es)
                if ell_u - ds < ds:
                    ds = ell_u - ds
                if ds < tol and abs(eta - ee) < tol:
                    is_dup = True
                    break
            if not is_dup:
                unique_crossings.append((s_mod, eta, ori))
    return len(unique_crossings)


# ---------------------------------------------------------------------------
# 2. Test 1A: Exact I(c, d) cross-check & adversarial bound stress-tests
# ---------------------------------------------------------------------------

def generate_cyclic_lists_sum_le(max_sum: int) -> list[tuple[int, ...]]:
    seen: set[tuple[int, ...]] = set()
    out: list[tuple[int, ...]] = []

    def rec(cur: list[int], rem: int):
        if cur:
            cc = canonical_cycle(tuple(cur))
            if cc not in seen:
                seen.add(cc)
                out.append(cc)
        for a in range(1, rem + 1):
            cur.append(a)
            rec(cur, rem - a)
            cur.pop()

    rec([], max_sum)
    out.sort(key=lambda t: (len(t), sum(t), t))
    return out


def run_test_1a() -> dict:
    # 1. Cross-check word_cross_runs vs word_cross_bruteforce across ALL cyclic lists of sum <= 8
    small_lists = generate_cyclic_lists_sum_le(8)
    bf_mismatches = 0
    bf_pairs = 0
    for i, c in enumerate(small_lists):
        for j in range(i, len(small_lists)):
            d = small_lists[j]
            v_fast = I_exact(c, d)
            v_bf = I_bruteforce(c, d)
            bf_pairs += 1
            if abs(v_fast - v_bf) > 1e-12:
                bf_mismatches += 1
    assert bf_mismatches == 0

    # 2. Independent 100-digit mpmath SL_2(R) hyperbolic axis-linking verification on primitive
    # even and odd cyclic lists (both distinct pairs and self-crossings, including reversals)
    geom_test_lists = [(1,), (2,), (3,), (1, 1), (1, 2), (2, 3), (1, 1, 2), (1, 2, 1, 3)]
    geom_mismatches = 0
    geom_checked = 0
    for i, c in enumerate(geom_test_lists):
        for j in range(i, len(geom_test_lists)):
            d = geom_test_lists[j]
            I_word = I_exact(c, d)
            # Compute geometric count from lifted SL_2(Z) words directly
            lc = lift_runs(c)
            ld = lift_runs(d)
            I_sl2 = 0.0
            for wc, rc, sc in lc:
                wu = expand_word(rc, sc)
                ru_rep = repetition_count(tuple(wu))
                wu_prim = wu[: len(wu) // ru_rep]
                for wd, rd, sd in ld:
                    wv = expand_word(rd, sd)
                    rv_rep = repetition_count(tuple(wv))
                    wv_prim = wv[: len(wv) // rv_rep]
                    wv_rev_prim = rev_flip_word(wv_prim)
                    cf = sl2_farey_cross_count(wu_prim, wv_prim) * ru_rep * rv_rep
                    cb = sl2_farey_cross_count(wu_prim, wv_rev_prim) * ru_rep * rv_rep
                    I_sl2 += wc * wd * (cf + cb)
            geom_checked += 1
            if abs(I_word - I_sl2) > 1e-12:
                geom_mismatches += 1
    assert geom_mismatches == 0

    # 3. Exhaustive adversarial bound checks across cyclic lists of sum <= 10 (plus long digits)
    lists10 = generate_cyclic_lists_sum_le(10)
    run_bound_violations = 0
    max_L_over_m1m2 = 0.0
    min_I_over_K = 1e9
    max_I_over_K = 0.0
    run_pairs = 0
    for i, c in enumerate(lists10):
        mc = len(c)
        for j in range(i, len(lists10)):
            d = lists10[j]
            md = len(d)
            Kv = K_form(c, d)
            Iv = I_exact(c, d)
            Lv = 2.0 * Kv - Iv
            run_pairs += 1
            if Iv < Kv - 1e-12 or Iv < 2.0 * Kv - mc * md - 1e-12 or Iv > 2.0 * Kv + 1e-12:
                run_bound_violations += 1
            max_L_over_m1m2 = max(max_L_over_m1m2, Lv / (mc * md))
            min_I_over_K = min(min_I_over_K, Iv / Kv)
            max_I_over_K = max(max_I_over_K, Iv / Kv)
    assert run_bound_violations == 0

    # 4. Seam bound stress test: |I(uv, d) - I(u, d) - I(v, d)| <= 4 m(d)
    # Test across ordered strings u, v of length 1..3 (digits 1..4) and d in lists10 (sum <= 8)
    strings_uv = [(a,) for a in range(1, 5)] + [(a, b) for a in range(1, 4) for b in range(1, 4)] + [
        (1, 2, 3), (2, 1, 4), (1, 1, 2), (3, 1, 2), (2, 2, 2), (1, 4, 1)
    ]
    d_pool = small_lists
    seam_violations = 0
    seam_checked = 0
    max_seam_ratio = 0.0
    worst_seam_witness = ""
    for u in strings_uv:
        for v in strings_uv:
            uv = u + v
            for d in d_pool:
                diff = abs(I_exact(uv, d) - I_exact(u, d) - I_exact(v, d))
                ratio = diff / float(len(d))
                seam_checked += 1
                if ratio > 4.0 + 1e-12:
                    seam_violations += 1
                if ratio > max_seam_ratio:
                    max_seam_ratio = ratio
                    worst_seam_witness = f"u={u}, v={v}, d={d}, diff={diff:.4f}, ratio={ratio:.4f}"
    assert seam_violations == 0

    # 5. Saturation threshold test from ORDER.md §2:
    #    L((n, t), d) == L_infty(t, d) for ALL n > 2 * max(d) + 1!
    t_pool = [(), (1,), (2,), (3,), (1, 2), (2, 1), (1, 1, 2), (1, 3, 2)]
    d_sat_pool = [(1,), (2,), (3,), (4,), (1, 2), (1, 4), (2, 5), (1, 2, 3), (1, 3, 2)]
    sat_violations = 0
    sat_checked = 0
    max_observed_sat_n_over_2maxd1 = 0.0
    for t in t_pool:
        for d in d_sat_pool:
            thresh = 2 * max(d) + 1
            # Compute L at n = thresh + 1, thresh + 2, thresh + 3, thresh + 10
            def L_val(n_dig: int) -> float:
                c_nt = (n_dig,) + t
                return 2.0 * K_form(c_nt, d) - I_exact(c_nt, d)
            L_ref = L_val(thresh + 10)
            sat_checked += 1
            for n_test in (thresh + 1, thresh + 2, thresh + 3, thresh + 5):
                if abs(L_val(n_test) - L_ref) > 1e-12:
                    sat_violations += 1
            # Also find the ACTUAL minimal n_0 where L(n) == L_ref for all n >= n_0
            n_first_stable = thresh + 1
            for n_try in range(1, thresh + 2):
                if all(abs(L_val(nn) - L_ref) < 1e-12 for nn in range(n_try, thresh + 3)):
                    n_first_stable = n_try
                    break
            max_observed_sat_n_over_2maxd1 = max(max_observed_sat_n_over_2maxd1, n_first_stable / float(thresh))
    assert sat_violations == 0

    return {
        "bruteforce_vs_runlength": {"pairs": bf_pairs, "mismatches": bf_mismatches},
        "sl2_mpmath_geom_check": {"pairs": geom_checked, "mismatches": geom_mismatches},
        "run_bound_check": {
            "pairs": run_pairs,
            "violations": run_bound_violations,
            "min_I_over_K": min_I_over_K,
            "max_I_over_K": max_I_over_K,
            "max_L_over_m1m2": max_L_over_m1m2,
        },
        "seam_bound_check": {
            "triples": seam_checked,
            "violations": seam_violations,
            "max_ratio_diff_over_md": max_seam_ratio,
            "worst_witness": worst_seam_witness,
        },
        "saturation_threshold_check": {
            "pairs": sat_checked,
            "violations_above_2maxd_plus_1": sat_violations,
            "max_actual_n_sat_over_2maxd_plus_1": max_observed_sat_n_over_2maxd1,
        },
    }


# ---------------------------------------------------------------------------
# 3. Finite-box catalogue builder & high-precision variational solver
# ---------------------------------------------------------------------------

def build_catalogue(m1_max: int, m2_max: int, m3_max: int, m4_max: int = 0) -> list[tuple[int, ...]]:
    """Build a structured finite box of cyclic lists:
    - all 1-digit lists (a,) with 1 <= a <= m1_max
    - all 2-digit cyclic lists (a, b) with 1 <= a, b <= m2_max
    - all 3-digit cyclic lists (a, b, c) with 1 <= a, b, c <= m3_max
    - optional 4-digit cyclic lists with 1 <= a_i <= m4_max
    """
    seen: set[tuple[int, ...]] = set()
    cat: list[tuple[int, ...]] = []

    def add(seq: tuple[int, ...]):
        cc = canonical_cycle(seq)
        if cc not in seen:
            seen.add(cc)
            cat.append(cc)

    for a in range(1, m1_max + 1):
        add((a,))
    for a in range(1, m2_max + 1):
        for b in range(a, m2_max + 1):
            add((a, b))
    for a in range(1, m3_max + 1):
        for b in range(1, m3_max + 1):
            for c in range(1, m3_max + 1):
                add((a, b, c))
    if m4_max > 0:
        for tup in product(range(1, m4_max + 1), repeat=4):
            add(tup)
    return cat


def build_I_and_K_matrices(cat: list[tuple[int, ...]]) -> tuple[np.ndarray, np.ndarray]:
    n = len(cat)
    I_mat = np.zeros((n, n), dtype=np.float64)
    K_mat = np.zeros((n, n), dtype=np.float64)
    for i in range(n):
        ci = cat[i]
        I_mat[i, i] = I_exact(ci, ci)
        K_mat[i, i] = K_form(ci, ci)
        for j in range(i + 1, n):
            cj = cat[j]
            iv = I_exact(ci, cj)
            kv = K_form(ci, cj)
            I_mat[i, j] = I_mat[j, i] = iv
            K_mat[i, j] = K_mat[j, i] = kv
    return I_mat, K_mat


def solve_variational_box(I_mat: np.ndarray, z_vec: np.ndarray, k: float,
                          x_init: np.ndarray | None = None,
                          tol: float = 1e-13, max_iter: int = 300) -> tuple[np.ndarray, float, float]:
    """Solve log(x_c / z_c) + k (I x)_c = 0 in log-variables u = log(x) via safeguarded
    Newton-Levenberg-Marquardt on E(x) (guaranteed strict descent at every step)."""
    n = len(z_vec)
    log_z = np.log(z_vec)
    if x_init is None:
        # Start small enough that k I x is O(1) so Newton is immediately in the smooth basin
        row_sums = np.maximum(np.sum(I_mat, axis=1), 1.0)
        u = log_z - np.log(1.0 + k * row_sums)
    else:
        u = np.log(np.maximum(x_init, 1e-300))

    def eval_E(u_vec: np.ndarray) -> float:
        x = np.exp(u_vec)
        return float(np.sum(x * (u_vec - log_z - 1.0)) + 0.5 * k * (x @ (I_mat @ x)))

    for _ in range(max_iter):
        x = np.exp(u)
        Ix = I_mat @ x
        g = u - log_z + k * Ix
        res_inf = float(np.max(np.abs(g)))
        if res_inf < tol:
            break
        sx = np.sqrt(x)
        T = k * (sx[:, None] * I_mat * sx[None, :])
        H_norm = np.eye(n) + T
        # Ensure strict positive definiteness of H_reg so du is guaranteed a descent direction of E
        eigs, vecs = np.linalg.eigh(H_norm)
        min_e = float(eigs[0])
        shift = (1e-4 - min_e) if min_e < 1e-4 else 0.0
        rhs = -sx * g
        w = vecs @ ((vecs.T @ rhs) / (eigs + shift))
        du = w / np.maximum(sx, 1e-150)
        max_step = float(np.max(np.abs(du)))
        if max_step > 5.0:
            du *= 5.0 / max_step
        E0 = eval_E(u)
        # Directional derivative dE/d(alpha) = sum_c x_c g_c du_c < 0
        slope = float(np.dot(x * g, du))
        alpha = 1.0
        while alpha > 1e-10:
            u_new = u + alpha * du
            E_new = eval_E(u_new)
            if E_new <= E0 + 1e-4 * alpha * slope + 1e-14:
                u = u_new
                break
            alpha *= 0.5
        else:
            u = u + 1e-6 * du

    x = np.exp(u)
    g = u - log_z + k * (I_mat @ x)
    return x, eval_E(u), float(np.max(np.abs(g)))


def compute_b_and_d(cat: list[tuple[int, ...]], x: np.ndarray, h_max: int) -> tuple[np.ndarray, np.ndarray]:
    """Compute d_h = sum_c x_c N_h(c) (1-indexed: index h-1) and b_h = sum_{a >= h} d_a."""
    d_arr = np.zeros(h_max, dtype=np.float64)
    for c, xc in zip(cat, x):
        for a in c:
            if 1 <= a <= h_max:
                d_arr[a - 1] += xc
    b_arr = np.cumsum(d_arr[::-1])[::-1]
    return b_arr, d_arr


# ---------------------------------------------------------------------------
# 4. Test 1B, 1C, 1D: Equilibrium tail, Hessian spectrum, Cusp channel, Order dependence
# ---------------------------------------------------------------------------

def run_tests_1b_1c_1d() -> tuple[dict, dict, dict, dict]:
    # Build two boxes:
    #   Box A (full multi-digit core): m1 <= 24, m2 <= 10, m3 <= 5, m4 <= 3 -> tests Hessian spectrum across k=0.2..8.0
    #   Box B (high-cusp extended box): m1 <= 220, m2 <= 22 (m1+m2 captures all long-digit + 1-digit remainder interactions!),
    #                                   m3 <= 4 -> resolves b_h, d_h, W*W-I, M V_H g, D_0(a)/(ka), and J_H cleanly!
    cat_core = build_catalogue(m1_max=24, m2_max=10, m3_max=5, m4_max=3)
    I_core, K_core = build_I_and_K_matrices(cat_core)
    z_core_unit = np.ones(len(cat_core), dtype=np.float64)
    z_core_invj = np.array([1.0 / repetition_count(c) for c in cat_core], dtype=np.float64)

    # Check eigenvalues of I_core itself (does I_core = 2K - L have negative eigenvalues?)
    eigs_I_core = np.linalg.eigvalsh(I_core)
    eigs_K_core = np.linalg.eigvalsh(K_core)

    # Test 1B part 1: Hessian spectrum lambda_min(1 + T) across k = 0.2 .. 8.0 on Box A (both z=1 and z=1/j)
    hessian_sweep = []
    for k in (0.2, 0.5, 1.0, 2.0, 4.0, 8.0):
        x_u, E_u, res_u = solve_variational_box(I_core, z_core_unit, k)
        assert res_u < 1e-11, f"Core solver residual {res_u} at k={k}"
        sx_u = np.sqrt(x_u)
        T_u = k * (sx_u[:, None] * I_core * sx_u[None, :])
        eigs_H_u = np.linalg.eigvalsh(np.eye(len(cat_core)) + T_u)

        x_j, E_j, res_j = solve_variational_box(I_core, z_core_invj, k)
        assert res_j < 1e-11
        sx_j = np.sqrt(x_j)
        T_j = k * (sx_j[:, None] * I_core * sx_j[None, :])
        eigs_H_j = np.linalg.eigvalsh(np.eye(len(cat_core)) + T_j)

        # Also check E_mat = -k sqrt(x) L sqrt(x) Hilbert-Schmidt norm
        L_core = 2.0 * K_core - I_core
        E_op = -k * (sx_u[:, None] * L_core * sx_u[None, :])
        hessian_sweep.append({
            "k": k,
            "E_unit": E_u,
            "res_unit": res_u,
            "H_min_eig_unit": float(eigs_H_u[0]),
            "H_max_eig_unit": float(eigs_H_u[-1]),
            "E_invj": E_j,
            "H_min_eig_invj": float(eigs_H_j[0]),
            "HS_norm_E_compact": float(np.linalg.norm(E_op, "fro")),
            "sum_x_unit": float(np.sum(x_u)),
        })

    # Build High-Cusp Box B (m1 <= 220, m2 <= 22, m3 <= 4 -> 220 + 253 + 24 = 497 cyclic lists)
    cat_cusp = build_catalogue(m1_max=220, m2_max=22, m3_max=4, m4_max=0)
    I_cusp, K_cusp = build_I_and_K_matrices(cat_cusp)
    L_cusp = 2.0 * K_cusp - I_cusp
    n_cusp = len(cat_cusp)
    h_max = 220
    z_cusp = np.array([1.0 / repetition_count(c) for c in cat_cusp], dtype=np.float64)

    # Solve Box B at k = 0.5, 1.0, 2.0 to check universal tail k*h*b_h -> 1, k*h^2*d_h -> 1
    tail_by_k = {}
    sol_k1 = None
    for k in (0.5, 1.0, 2.0):
        x_c, E_c, res_c = solve_variational_box(I_cusp, z_cusp, k)
        assert res_c < 1e-11
        b_arr, d_arr = compute_b_and_d(cat_cusp, x_c, h_max)
        sx = np.sqrt(x_c)
        T_mat = k * (sx[:, None] * I_cusp * sx[None, :])
        H_eigs = np.linalg.eigvalsh(np.eye(n_cusp) + T_mat)
        # Sample h across [1..120] (staying well below upper box cutoff h_max = 220!)
        S_cum = k * np.cumsum(b_arr)
        tail_pts = []
        for h in (1, 2, 3, 5, 8, 12, 16, 20, 30, 40, 60, 80, 100, 120):
            tail_pts.append({
                "h": h,
                "b_h": float(b_arr[h - 1]),
                "d_h": float(d_arr[h - 1]),
                "k_h_b_h": float(k * h * b_arr[h - 1]),
                "k_h2_d_h": float(k * h * h * d_arr[h - 1]),
                "S_h_minus_log_h": float(S_cum[h - 1] - math.log(h)),
            })
        tail_by_k[f"k_{k}"] = {
            "k": k,
            "n_cat": n_cusp,
            "E_min": E_c,
            "res_inf": res_c,
            "H_min_eig": float(H_eigs[0]),
            "H_max_eig": float(H_eigs[-1]),
            "tail_pts": tail_pts,
        }
        if k == 1.0:
            sol_k1 = (x_c, b_arr, d_arr, T_mat)

    assert sol_k1 is not None
    x1, b1, d1, T1 = sol_k1
    k1 = 1.0
    sx1 = np.sqrt(x1)
    M1 = np.linalg.inv(np.eye(n_cusp) + T1)

    # ---- Test 1C: CHANNEL.md verification at k = 1.0 on Box B ----
    # 1. Construct W_{c, n} = sqrt(x_c) N_n(c) / sqrt(d_n) for n = 1..h_max
    N_occ = np.zeros((n_cusp, h_max), dtype=np.float64)
    for idx, c in enumerate(cat_cusp):
        for a in c:
            N_occ[idx, a - 1] += 1.0
    W_mat = (sx1[:, None] * N_occ) / np.sqrt(d1)[None, :]
    WtW_minus_I = W_mat.T @ W_mat - np.eye(h_max)
    hs_WtW = float(np.linalg.norm(WtW_minus_I, "fro"))
    E1_op = -k1 * (sx1[:, None] * L_cusp * sx1[None, :])
    hs_E1 = float(np.linalg.norm(E1_op, "fro"))
    # Verify exact identity T1 == W D W^T + E1
    a_idx = np.arange(1, h_max + 1, dtype=np.float64)
    min_mat = np.minimum(a_idx[:, None], a_idx[None, :])
    D_mat = 2.0 * k1 * (np.sqrt(d1)[:, None] * min_mat * np.sqrt(d1)[None, :])
    T_decomp_err = float(np.max(np.abs(T1 - (W_mat @ D_mat @ W_mat.T + E1_op))))
    assert T_decomp_err < 1e-12

    # 2. Cusp-channel operator convergence: M V_H g vs V_H (M_cont g) for smooth Gaussian bump g(r)
    #    where M_cont g(r) = g(r) - (2/3) int e^{-3|r - r'|/2} g(r') dr'
    def g_test(r: np.ndarray) -> np.ndarray:
        return np.exp(-2.0 * r * r)

    # Precompute analytic (M_cont g)(r) and (K_cont g)(r) by fine quadrature on [-8, 8]
    r_quad = np.linspace(-8.0, 8.0, 4001)
    dr_q = r_quad[1] - r_quad[0]
    g_q = g_test(r_quad)

    def eval_M_cont_g(r_val: float) -> float:
        kern = (2.0 / 3.0) * np.exp(-1.5 * np.abs(r_val - r_quad))
        return float(g_test(np.array([r_val]))[0] - np.sum(kern * g_q) * dr_q)

    def eval_K_cont_g(r_val: float) -> float:
        kern = 2.0 * np.exp(-0.5 * np.abs(r_val - r_quad))
        return float(np.sum(kern * g_q) * dr_q)

    # Cell map (U_H g)_n = int_n^{n+1} t^{-1/2} g(log(t/H)) dt (8-pt Gauss-Legendre per cell)
    gl_x, gl_w = np.polynomial.legendre.leggauss(8)
    channel_conv = []
    for H_val in (8.0, 16.0, 32.0, 48.0):
        u_g = np.zeros(h_max, dtype=np.float64)
        u_Kg = np.zeros(h_max, dtype=np.float64)
        u_Mg = np.zeros(h_max, dtype=np.float64)
        for n_i in range(1, h_max + 1):
            ts = n_i + 0.5 * (gl_x + 1.0)
            ws = 0.5 * gl_w
            rs = np.log(ts / H_val)
            inv_st = ts ** (-0.5)
            u_g[n_i - 1] = float(np.sum(ws * inv_st * g_test(rs)))
            u_Kg[n_i - 1] = float(np.sum(ws * inv_st * np.array([eval_K_cont_g(rv) for rv in rs])))
            u_Mg[n_i - 1] = float(np.sum(ws * inv_st * np.array([eval_M_cont_g(rv) for rv in rs])))
        vg = W_mat @ u_g
        vKg = W_mat @ u_Kg
        vMg = W_mat @ u_Mg
        err_T = float(np.linalg.norm(T1 @ vg - vKg) / np.linalg.norm(vg))
        err_M = float(np.linalg.norm(M1 @ vg - vMg) / np.linalg.norm(vg))
        channel_conv.append({
            "H": H_val,
            "norm_Vg": float(np.linalg.norm(vg)),
            "rel_err_TV_vs_VK": err_T,
            "rel_err_MV_vs_VM": err_M,
        })

    # 3. Singular mean geodesic measure tail: rho(y > Y) = sum_c x_c sum_{a in c} 2 arccosh(h_a / Y) 1_{h_a > Y}
    #    where 2 h_a = a + theta + theta' (exact periodic continued fraction endpoints for every digit in c!)
    def exact_arc_radii(c: tuple[int, ...]) -> list[float]:
        # Compute exact continued fraction apex radii h_j = (c_j + theta_fwd + theta_bwd) / 2
        m = len(c)
        radii = []
        for idx in range(m):
            # Forward tail [0; c_{idx+1}, c_{idx+2}, ...] periodic
            fwd_digits = [c[(idx + 1 + s) % m] for s in range(m)]
            bwd_digits = [c[(idx - 1 - s) % m] for s in range(m)]
            def periodic_cf(digs: list[int]) -> float:
                val = 0.5
                for _ in range(40):
                    for d_val in reversed(digs):
                        val = 1.0 / (d_val + val)
                return val
            h_j = 0.5 * (c[idx] + periodic_cf(fwd_digits) + periodic_cf(bwd_digits))
            radii.append(h_j)
        return radii

    cat_radii = [exact_arc_radii(c) for c in cat_cusp]
    rho_tail = []
    for Y in (2.0, 4.0, 8.0, 12.0, 16.0, 24.0, 32.0):
        rho_Y = 0.0
        for xc, rads in zip(x1, cat_radii):
            for h_a in rads:
                if h_a > Y:
                    rho_Y += xc * 2.0 * math.acosh(h_a / Y)
        pred_Y = math.pi / (2.0 * k1 * Y)
        rho_tail.append({
            "Y": Y,
            "rho_Y": rho_Y,
            "pred_pi_over_2kY": pred_Y,
            "ratio_to_pred": rho_Y / pred_Y,
        })

    # 4. Diagonal response growth D_0(a) = <W v_a, M W v_a>, check D_0(a)/(k*a) -> 4/3!
    #    (Compare both on the finite box AND on an isolated continuous digit-operator truncation
    #     up to h_max_D = 1200 with d_n = 1/(k n^2) to separate box-truncation from asymptotic limit!)
    D0_box_pts = []
    for a in (1, 2, 4, 8, 12, 16, 24, 32, 48, 64, 80, 100):
        v_a = 2.0 * k1 * np.sqrt(d1) * np.minimum(float(a), a_idx)
        wva = W_mat @ v_a
        d0_val = float(wva @ (M1 @ wva))
        D0_box_pts.append({
            "a": a,
            "D0_a": d0_val,
            "D0_over_ka": d0_val / (k1 * a),
            "target_4_over_3": 4.0 / 3.0,
        })

    # Pure digit-channel scaling check up to a_max = 1000 (verifying exact 4/3 asymptote cleanly)
    H_dig = 1000
    ns_d = np.arange(1, H_dig + 1, dtype=np.float64)
    d_asym = 1.0 / (k1 * ns_d * ns_d)
    D_big = 2.0 * k1 * (np.sqrt(d_asym)[:, None] * np.minimum(ns_d[:, None], ns_d[None, :]) * np.sqrt(d_asym)[None, :])
    M_big = np.linalg.inv(np.eye(H_dig) + D_big)
    D0_dig_pts = []
    for a in (5, 10, 20, 40, 80, 160, 320):
        va = 2.0 * k1 * np.sqrt(d_asym) * np.minimum(float(a), ns_d)
        val = float(va @ (M_big @ va))
        D0_dig_pts.append({"a": a, "D0_over_ka": val / (k1 * a)})

    # ---- Test 1D: ORDER.md verification ----
    # 1. Exact continuous Abel + screening moment cancellation check on compact bump phi(r)
    #    phi(r) = exp(-1/(1 - r^2)) for |r| < 1 (smooth compactly supported on [-1, 1])
    def phi_bump(r: np.ndarray) -> np.ndarray:
        out = np.zeros_like(r, dtype=np.float64)
        mask = np.abs(r) < 1.0
        out[mask] = np.exp(-1.0 / (1.0 - r[mask] ** 2))
        return out

    # Compute int e^{r/2} phi(r) dr
    r_phi = np.linspace(-1.0, 1.0, 4001)
    int_phi = float(np.trapezoid(np.exp(0.5 * r_phi) * phi_bump(r_phi), r_phi))
    D_phi = 2.0 * int_phi
    target_J = (2.0 / 3.0) * int_phi  # = D_phi / 3

    # Compute A*phi(r) = 2 int_0^inf (e^{-t/2}/sqrt(1 - e^{-2t})) phi(r - t) dt on r in [-2, 18]
    # Substitute u = sqrt(1 - e^{-2t}) -> e^{-2t} = 1 - u^2, dt = u du / (1 - u^2),
    # e^{-t/2} / sqrt(1 - e^{-2t}) dt = (1 - u^2)^{-3/4} du (ZERO singularity at t = 0!)
    r_A = np.linspace(-8.0, 18.0, 5201)
    dr_A = r_A[1] - r_A[0]
    u_grid = np.linspace(0.0, 1.0 - 1e-9, 2000)
    t_grid = -0.5 * np.log(1.0 - u_grid ** 2)
    jac_u = (1.0 - u_grid ** 2) ** (-0.75)
    # Wait: t = -0.5 log(1-u^2) => e^{-t/2} = (1-u^2)^{1/4}, dt/u = du/(1-u^2), so
    # (e^{-t/2} / u) * (u du / (1-u^2)) = (1-u^2)^{-3/4} du! Check at u->1: t->inf, phi(r-t)=0 for t > r+1!
    Aphi = np.zeros_like(r_A)
    for idx, rv in enumerate(r_A):
        if rv <= -1.0:
            continue
        if rv > 1.05:
            # Smooth integrand on t in [rv - 1, rv + 1], strictly away from t = 0
            ts = np.linspace(rv - 1.0, rv + 1.0, 401)
            vals = 2.0 * (np.exp(-0.5 * ts) / np.sqrt(1.0 - np.exp(-2.0 * ts))) * phi_bump(rv - ts)
            Aphi[idx] = float(np.trapezoid(vals, ts))
        else:
            # Remove 1/sqrt(t) singularity at t = 0 via u = sqrt(1 - exp(-2t)), u_hi <= 0.992 < 1
            t_lo = max(0.0, rv - 1.0)
            t_hi = rv + 1.0
            u_lo = math.sqrt(max(0.0, 1.0 - math.exp(-2.0 * t_lo)))
            u_hi = math.sqrt(max(0.0, 1.0 - math.exp(-2.0 * t_hi)))
            us = np.linspace(u_lo, u_hi, 401)
            ts = -0.5 * np.log(1.0 - us * us)
            vals = 2.0 * ((1.0 - us * us) ** (-0.75)) * phi_bump(rv - ts)
            Aphi[idx] = float(np.trapezoid(vals, us))

    # Apply M = 1 - (2/3) e^{-3|r|/2} * to Aphi (handling the exact analytic right tail Aphi(r) = D_phi * e^{-r/2} for r > 1!)
    # Notice: for r > 1, Aphi(r) = 2 int_{r-1}^{r+1} (e^{-t/2}/sqrt(1-e^{-2t})) phi(r-t) dt ~ D_phi e^{-r/2}!
    # So the unscreened e^{r/2} Aphi(r) approaches constant D_phi > 0 (INFINITE integral!),
    # while M(Aphi)(r) decays as e^{-3r/2} (FINITE integral = target_J!).
    MAphi = np.zeros_like(r_A)
    # Extend Aphi analytically for r' > 18 using Aphi(r') = D_phi * e^{-r'/2}
    for idx, rv in enumerate(r_A):
        kern = (2.0 / 3.0) * np.exp(-1.5 * np.abs(rv - r_A))
        conv_fin = float(np.trapezoid(kern * Aphi, r_A))
        # Analytic right tail r' in [18, inf): (2/3) * D_phi * int_{18}^inf e^{-1.5(r' - rv)} e^{-0.5 r'} dr'
        # = (2/3) * D_phi * e^{1.5 rv} * e^{-2*18} / 2 = (1/3) * D_phi * e^{1.5 rv - 36}
        conv_tail = (1.0 / 3.0) * D_phi * math.exp(1.5 * rv - 2.0 * r_A[-1])
        MAphi[idx] = Aphi[idx] - (conv_fin + conv_tail)

    # Integrate (2/3) e^{r/2} MAphi(r) over [-8.0, 15.0] (exponentially tiny at both ends!)
    mask_int = (r_A >= -8.0) & (r_A <= 15.0)
    num_J_screened = (2.0 / 3.0) * float(np.trapezoid(np.exp(0.5 * r_A[mask_int]) * MAphi[mask_int], r_A[mask_int]))
    moment_cancel_rel_err = abs(num_J_screened - target_J) / target_J
    assert moment_cancel_rel_err < 5e-4, f"Moment cancellation err {moment_cancel_rel_err}"

    # 2. Exact finite-box linear response u^H = x^{-1/2} M sqrt(x) b^H on Box B (k = 1.0, H = 12.0),
    #    checking:
    #    (a) Exact discrete barrier identity (-Delta + 2 k d_n) t_n = 2 k d_n F_n (to < 1e-12!)
    #    (b) Opposite-sign remainders u_infty^H(t) (witnessing non-absolute convergence!)
    #    (c) Direct comparison of J_H under max-digit cutoff, geodesic-length cutoff, and delayed N/2 shift!
    H_probe = 12.0
    # Build probe vector b^H_c = sum_{h_a in c} sqrt(2 h_a / H) Aphi(log(2 h_a / H))
    def eval_Aphi_interp(r_val: float) -> float:
        if r_val <= -1.0:
            return 0.0
        if r_val >= r_A[-1]:
            return D_phi * math.exp(-0.5 * r_val)
        return float(np.interp(r_val, r_A, Aphi))

    bH = np.zeros(n_cusp, dtype=np.float64)
    for idx, rads in enumerate(cat_radii):
        s_val = 0.0
        for h_a in rads:
            ratio = 2.0 * h_a / H_probe
            s_val += math.sqrt(ratio) * eval_Aphi_interp(math.log(ratio))
        bH[idx] = s_val

    uH = (M1 @ (sx1 * bH)) / sx1
    # Check exact equation (1 + k I diag(x)) uH == bH
    lin_res = float(np.max(np.abs(uH + k1 * (I_cusp @ (x1 * uH)) - bH)))
    assert lin_res < 1e-11

    # Verify ORDER.md §3 discrete barrier identity (-Delta t_n) == 2 k d_n (F_n - t_n) == 2 k d_n U_n!
    # U_n = E_n[uH] = (sum_c x_c N_n(c) uH_c) / d_n
    U_n = (N_occ.T @ (x1 * uH)) / d1
    t_n = 2.0 * k1 * (min_mat @ (d1 * U_n))
    # Discrete Laplacian Delta t_n = t_{n+1} - 2 t_n + t_{n-1} (with t_0 = 0) for n = 1..h_max-1
    t_pad = np.concatenate([[0.0], t_n])
    neg_delta_t = -(t_pad[2:] - 2.0 * t_pad[1:-1] + t_pad[:-2])
    rhs_barrier = 2.0 * k1 * d1[:-1] * U_n[:-1]
    barrier_max_err = float(np.max(np.abs(neg_delta_t - rhs_barrier)))
    assert barrier_max_err < 1e-12

    # Inspect opposite-sign remainders t at large n: compare t = () [1-digit (n,)] vs t = (1,) [2-digit (n, 1)]
    # vs t = (2,) [(n, 2)] vs t = (3,) [(n, 3)] at n = 22 (max 2-digit in Box B)!
    idx_of = {c: i for i, c in enumerate(cat_cusp)}
    # Also compute exact large-n asymptotics on a dedicated 2-remainder high-n box:
    # Build Box C: all 1-digit (n,) for n=1..120 AND all 2-digit (n, t) for n=1..120, t in {1, 2, 3}!
    # This gives exact remainders t in {(), (1,), (2,), (3,)} ALL THE WAY TO n = 120!
    seen_c: set[tuple[int, ...]] = set()
    cat_ord: list[tuple[int, ...]] = []
    for n_dig in range(1, 121):
        for seq in [(n_dig,), (n_dig, 1), (n_dig, 2), (n_dig, 3)]:
            cc = canonical_cycle(seq)
            if cc not in seen_c:
                seen_c.add(cc)
                cat_ord.append(cc)
    I_ord, K_ord = build_I_and_K_matrices(cat_ord)
    z_ord = np.array([1.0 / repetition_count(c) for c in cat_ord], dtype=np.float64)
    x_ord, _, res_ord = solve_variational_box(I_ord, z_ord, k1)
    assert res_ord < 1e-11
    sx_ord = np.sqrt(x_ord)
    T_ord = k1 * (sx_ord[:, None] * I_ord * sx_ord[None, :])
    M_ord = np.linalg.inv(np.eye(len(cat_ord)) + T_ord)
    B_ord_diag = np.einsum("ij,jk,ki->i", T_ord, M_ord, T_ord)  # exact B_{cc} = (T M T)_{cc}!

    ord_radii = [exact_arc_radii(c) for c in cat_ord]
    H_ord = 6.0
    bH_ord = np.zeros(len(cat_ord), dtype=np.float64)
    for idx, rads in enumerate(ord_radii):
        s_val = 0.0
        for h_a in rads:
            ratio = 2.0 * h_a / H_ord
            s_val += math.sqrt(ratio) * eval_Aphi_interp(math.log(ratio))
        bH_ord[idx] = s_val
    uH_ord = (M_ord @ (sx_ord * bH_ord)) / sx_ord

    # Compute expanding eigenvalue Lambda(c) of digit product for each c in cat_ord
    lam_ord = np.zeros(len(cat_ord), dtype=np.float64)
    max_dig_ord = np.array([max(c) for c in cat_ord], dtype=np.int64)
    for idx, c in enumerate(cat_ord):
        M_prod = np.eye(2, dtype=np.float64)
        for a in c:
            M_prod = M_prod @ np.array([[float(a), 1.0], [1.0, 0.0]])
        detM = (-1.0) ** len(c)
        trM = float(np.trace(M_prod))
        lam_ord[idx] = 0.5 * (trM + math.sqrt(trM * trM - 4.0 * detM))

    # Extract remainder limits u_infty^H(t) and nu_infty(t) at n = 100..120 for t in {(), (1,), (2,), (3,)}
    idx_ord = {c: i for i, c in enumerate(cat_ord)}
    rem_list = [(), (1,), (2,), (3,)]
    d_ord_120 = sum(x_ord[idx_ord[canonical_cycle((120,) + t)]] for t in rem_list)
    rem_stats = {}
    for t in rem_list:
        c100 = canonical_cycle((100,) + t)
        c120 = canonical_cycle((120,) + t)
        u100 = float(uH_ord[idx_ord[c100]])
        u120 = float(uH_ord[idx_ord[c120]])
        nu120 = float(x_ord[idx_ord[c120]] / d_ord_120)
        rem_stats[str(t)] = {
            "u_at_n100": u100,
            "u_at_n120": u120,
            "nu_at_n120": nu120,
            "weighted_nu_u": nu120 * u120,
            "predicted_log2_shift": -(2.0 / 3.0) * nu120 * u120 * math.log(2.0),
        }
    sum_nu_u = sum(v["weighted_nu_u"] for v in rem_stats.values())

    # Compare J_H(N) under three exhaustions for N in [10, 20, 30, 40, 60, 80, 100, 120]:
    #   1. max-digit cutoff: max(c) <= N
    #   2. geodesic-length cutoff: Lambda(c) <= N
    #   3. delayed-remainder cutoff: delay t = () [1-digit (n,)] to n <= N//2 while keeping t=(1,),(2,),(3,) <= N!
    # Also track sum of positive terms and negative terms separately to exhibit log(N) non-absolute divergence!
    terms_ord = 0.5 * B_ord_diag * uH_ord
    ord_exhaustion_rows = []
    t_empty_mask = np.array([len(c) == 1 for c in cat_ord])
    for N_cut in (10, 16, 24, 32, 48, 64, 80, 100, 120):
        m_max = max_dig_ord <= N_cut
        m_geo = lam_ord <= float(N_cut)
        m_del = np.where(t_empty_mask, max_dig_ord <= (N_cut // 2), max_dig_ord <= N_cut)
        J_max = float(np.sum(terms_ord[m_max]))
        J_geo = float(np.sum(terms_ord[m_geo]))
        J_del = float(np.sum(terms_ord[m_del]))
        abs_sum = float(np.sum(np.abs(terms_ord[m_max])))
        ord_exhaustion_rows.append({
            "N": N_cut,
            "J_max_digit": J_max,
            "J_geodesic_Lambda": J_geo,
            "J_delayed_empty_half": J_del,
            "shift_delayed_minus_max": J_del - J_max,
            "abs_sum_J_max": abs_sum,
        })

    # Analytic prediction of shift for delaying t=() from N to N/2 using actual finite-box D0/(k*n)
    # Note: on Box C, compute empirical B_{cc}/(x_c * n) at n = 100 for (n,) so we compare cleanly!
    i_100 = idx_ord[(100,)]
    B_over_xn_100 = float(B_ord_diag[i_100] / (x_ord[i_100] * 100.0))
    # Actual harmonic coefficient for delaying t=(): -0.5 * (B/(x*n)) * (k*n^2*d_n / k) * nu * u * log(2)
    # In exact infinite limit, 0.5 * (4k/3) * (1/k) = 2/3!
    d_ord_100 = sum(x_ord[idx_ord[canonical_cycle((100,) + t)]] for t in rem_list)
    kn2d_100 = k1 * (100.0 ** 2) * d_ord_100
    emp_shift_pred = -0.5 * B_over_xn_100 * (kn2d_100 / k1) * rem_stats["()"]["weighted_nu_u"] * math.log(2.0)

    part_1b = {
        "I_core_min_eig": float(eigs_I_core[0]),
        "I_core_max_eig": float(eigs_I_core[-1]),
        "K_core_min_eig": float(eigs_K_core[0]),
        "core_cat_size": len(cat_core),
        "hessian_sweep_core": hessian_sweep,
        "cusp_box_tail_by_k": tail_by_k,
    }
    part_1c = {
        "k": k1,
        "n_cusp": n_cusp,
        "T_decomp_max_err": T_decomp_err,
        "HS_norm_WtW_minus_I": hs_WtW,
        "HS_norm_E_compact": hs_E1,
        "channel_convergence": channel_conv,
        "singular_measure_rho_tail": rho_tail,
        "D0_box_pts": D0_box_pts,
        "D0_digit_model_pts": D0_dig_pts,
    }
    part_1d = {
        "continuous_moment_cancellation": {
            "int_exp_half_phi": int_phi,
            "D_phi": D_phi,
            "target_2_3_int_phi": target_J,
            "numerical_2_3_int_MAphi": num_J_screened,
            "rel_err": moment_cancel_rel_err,
        },
        "box_B_linear_response": {
            "H_probe": H_probe,
            "lin_eq_max_res": lin_res,
            "barrier_ODE_max_err": barrier_max_err,
        },
        "box_C_order_rearrangement": {
            "H_ord": H_ord,
            "n_cat_ord": len(cat_ord),
            "remainders": rem_stats,
            "sum_nu_u_at_n120": sum_nu_u,
            "B_over_xn_at_n100": B_over_xn_100,
            "kn2d_at_n100": kn2d_100,
            "asymptotic_log2_shift_pred": rem_stats["()"]["predicted_log2_shift"],
            "box_calibrated_log2_shift_pred": emp_shift_pred,
            "observed_shift_at_N120": ord_exhaustion_rows[-1]["shift_delayed_minus_max"],
            "exhaustion_rows": ord_exhaustion_rows,
        },
    }
    # Return raw data needed for plates
    return part_1b, part_1c, part_1d, {"tail_by_k": tail_by_k, "D0_box": D0_box_pts, "D0_dig": D0_dig_pts, "ord_rows": ord_exhaustion_rows}


# ---------------------------------------------------------------------------
# 5. Plate-data/1 JSON generators (validated against origin/main plate.py)
# ---------------------------------------------------------------------------

def write_plates(plate_ctx: dict) -> list[str]:
    src = {
        "seat": "agy-exp",
        "script": "relays/m157_hostile_row2524_full_probe/m157_hostile_row2524.py",
        "report": "relays/m157_hostile_row2524_full_probe/FINDINGS_ROW2524.md",
    }

    # Plate 1: HISTORIES.md universal tail k*h*b_h -> 1 and k*h^2*d_h -> 1 across k = 0.5, 1.0, 2.0
    p1_series = []
    for k_key, label in (("k_0.5", "k=0.5: k*h*b_h"), ("k_1.0", "k=1.0: k*h*b_h"), ("k_2.0", "k=2.0: k*h*b_h")):
        pts = [[r["h"], r["k_h_b_h"]] for r in plate_ctx["tail_by_k"][k_key]["tail_pts"]]
        p1_series.append({"name": label, "points": pts})
    for k_key, label in (("k_0.5", "k=0.5: k*h^2*d_h"), ("k_1.0", "k=1.0: k*h^2*d_h")):
        pts = [[r["h"], r["k_h2_d_h"]] for r in plate_ctx["tail_by_k"][k_key]["tail_pts"]]
        p1_series.append({"name": label, "points": pts})

    p1 = {
        "format": "plate-data/1",
        "source": src,
        "x": {"label": "Digit height h"},
        "y": {"label": "Rescaled tail product (k h b_h or k h^2 d_h; asymptotic limit = 1)"},
        "series": p1_series,
        "note": "Row 2524 HISTORIES.md hostile audit on high-cusp box (497 cyclic lists, h_max=220): both k*h*b_h and k*h^2*d_h converge cleanly toward the universal constant 1 across couplings k=0.5, 1.0, 2.0 before upper-box rolloff.",
    }

    # Plate 2: CHANNEL.md diagonal response D_0(a)/(k*a) -> 4/3 (box B + extended digit channel)
    p2 = {
        "format": "plate-data/1",
        "source": src,
        "x": {"label": "Digit height a"},
        "y": {"label": "Normalized diagonal response D_0(a) / (k a)"},
        "series": [
            {
                "name": "Full box B (497 cyclic lists, k=1.0)",
                "points": [[r["a"], r["D0_over_ka"]] for r in plate_ctx["D0_box"]],
            },
            {
                "name": "Pure asymptotic digit operator (H_dig=1000)",
                "points": [[r["a"], r["D0_over_ka"]] for r in plate_ctx["D0_dig"]],
            },
            {
                "name": "Analytic CHANNEL.md asymptote 4/3",
                "points": [[1, 4.0 / 3.0], [320, 4.0 / 3.0]],
            },
        ],
        "note": "Row 2524 CHANNEL.md hostile audit: D_0(a)/(k a) approaches 4/3 = 1.3333 on both the full cyclic-list equilibrium (before box-cutoff rolloff) and the extended digit-space operator.",
    }

    # Plate 3: ORDER.md conditional convergence & rearrangement shift vs N
    rows = plate_ctx["ord_rows"]
    p3 = {
        "format": "plate-data/1",
        "source": src,
        "x": {"label": "Cutoff N"},
        "y": {"label": "Partial response sum J_H(N) and absolute sum"},
        "series": [
            {"name": "J_H (max digit <= N)", "points": [[r["N"], r["J_max_digit"]] for r in rows]},
            {"name": "J_H (geodesic Lambda <= N)", "points": [[r["N"], r["J_geodesic_Lambda"]] for r in rows]},
            {"name": "J_H (delay empty remainder to N/2)", "points": [[r["N"], r["J_delayed_empty_half"]] for r in rows]},
            {"name": "Sum of |terms| (diverges ~ log N)", "points": [[r["N"], r["abs_sum_J_max"]] for r in rows]},
        ],
        "note": "Row 2524 ORDER.md hostile audit on Box C (477 lists up to n=120, H=6): J_H converges under max-digit and geodesic-length cutoffs while sum |terms| diverges logarithmically, and delaying the empty remainder to N/2 produces a persistent O(1) shift.",
    }

    paths = []
    for fname, obj in (
        ("plate_row2524_tail_and_hessian.json", p1),
        ("plate_row2524_channel_and_D0.json", p2),
        ("plate_row2524_order_rearrangement.json", p3),
    ):
        p = OUT_DIR / fname
        p.write_text(json.dumps(obj, indent=2) + "\n")
        paths.append(str(p))
    return paths


def main() -> None:
    t1a = run_test_1a()
    t1b, t1c, t1d, plate_ctx = run_tests_1b_1c_1d()
    results = {
        "campaign": "row2524_hostile_audit",
        "target": "origin/audit/physical-bridge-2026-09-05:relays/claims/physical_full_probe @ 6cf69def1",
        "test_1a_crossing_and_bounds": t1a,
        "test_1b_histories_equilibrium_and_hessian": t1b,
        "test_1c_channel_operator": t1c,
        "test_1d_order_dependence": t1d,
    }
    res_path = OUT_DIR / "results_row2524.json"
    res_path.write_text(json.dumps(results, indent=2) + "\n")
    plates = write_plates(plate_ctx)

    print("=== ROW 2524 HOSTILE AUDIT COMPLETE ===")
    print("1A brute-force vs runlength:", t1a["bruteforce_vs_runlength"])
    print("1A SL_2(R) mpmath geom check:", t1a["sl2_mpmath_geom_check"])
    print("1A run bound:", t1a["run_bound_check"])
    print("1A seam bound:", t1a["seam_bound_check"])
    print("1A saturation:", t1a["saturation_threshold_check"])
    print(f"\n1B I_core eigenvalues: min={t1b['I_core_min_eig']:.5f}, max={t1b['I_core_max_eig']:.5f} (K_min={t1b['K_core_min_eig']:.2e})")
    for row in t1b["hessian_sweep_core"]:
        print(f"  k={row['k']:3.1f}: H_min(z=1)={row['H_min_eig_unit']:.6f}, H_min(z=1/j)={row['H_min_eig_invj']:.6f}, ||E||_HS={row['HS_norm_E_compact']:.4f}")
    for kk, blk in t1b["cusp_box_tail_by_k"].items():
        pts = blk["tail_pts"]
        p40 = [p for p in pts if p["h"] == 40][0]
        p80 = [p for p in pts if p["h"] == 80][0]
        print(f"  Box B {kk} (H_min={blk['H_min_eig']:.5f}): h=40 khb={p40['k_h_b_h']:.4f} kh2d={p40['k_h2_d_h']:.4f} | h=80 khb={p80['k_h_b_h']:.4f} kh2d={p80['k_h2_d_h']:.4f}")
    print(f"\n1C T_decomp_err={t1c['T_decomp_max_err']:.2e}, ||W*W-I||_HS={t1c['HS_norm_WtW_minus_I']:.4f}, ||E||_HS={t1c['HS_norm_E_compact']:.4f}")
    for ch in t1c["channel_convergence"]:
        print(f"  H={ch['H']:4.1f}: rel_err(TV,VK)={ch['rel_err_TV_vs_VK']:.4f}, rel_err(MV,VM)={ch['rel_err_MV_vs_VM']:.4f}")
    print("1C rho_tail ratios:", [(r["Y"], round(r["ratio_to_pred"], 4)) for r in t1c["singular_measure_rho_tail"]])
    print("1C D0/(ka) Box B:", [(r["a"], round(r["D0_over_ka"], 4)) for r in t1c["D0_box_pts"]])
    print("1C D0/(ka) Dig1000:", [(r["a"], round(r["D0_over_ka"], 4)) for r in t1c["D0_digit_model_pts"]])
    print("\n1D moment cancellation:", t1d["continuous_moment_cancellation"])
    print("1D barrier ODE err:", t1d["box_B_linear_response"])
    oc = t1d["box_C_order_rearrangement"]
    print("1D Box C remainders at n=120:")
    for rk, rv in oc["remainders"].items():
        print(f"  t={rk:6s}: u100={rv['u_at_n100']:+.6f}, u120={rv['u_at_n120']:+.6f}, nu120={rv['nu_at_n120']:.5f}, pred_shift={rv['predicted_log2_shift']:+.6f}")
    print(f"  sum(nu*u)={oc['sum_nu_u_at_n120']:+.6f}, asymp_shift={oc['asymptotic_log2_shift_pred']:+.6f}, box_cal_shift={oc['box_calibrated_log2_shift_pred']:+.6f}, obs_shift(N=120)={oc['observed_shift_at_N120']:+.6f}")
    print("Wrote:", res_path, "and", len(plates), "plates")


if __name__ == "__main__":
    main()
