#!/usr/bin/env python3
"""Card A2-V1 — Listening Further to Voice 1 on the 3-Adic Markoff Tower (M95, 0 of 19).

Run with: python3 relays/a2_v1_voice1_tower/a2_v1_tower.py
Standalone, zero-parameter, deterministic pure-listening script (zero RNG, no Claim Card, 0 of 19).
Covers:
  - Full Markoff orbit M_{3^n} for n = 1..7 (Markoff mod 3..2,187; Trace mod 9..6,561; sizes 8 .. 4,251,528):
      exact connectivity, bipartiteness, BFS eccentricity & shell profile (T_V and W_sym),
      shortest cycles at (1,1,1) & in its ball (with exact Z-lift v_3 lifetimes), pair-cycle lengths 4*3^(n-1),
      full 1-coordinate lumped chain M_a across 100% of states (uniformity, branching, multi-tier weights,
      global & new-fiber spectrum), and full-space new-fiber T_V / W_sym eigenvalues.
  - Exact 9x-reduced orthogonal gauge decomposition V_new(n) = 3 H_a(n) (+) H_mix(n) over M_{3^(n-1)}
      for n = 2..8 (up to Markoff mod 6,561 / Trace mod 19,683 / 38,263,752 points), cross-checked to
      8 digits against full-space T_V|_{V_new} through n = 7.
  - Direct exact 1D fiber count of M_a from a = 1 for n = 4..10 (up to Markoff mod 59,049).
  - Exact operator verification of the all-level (3*lam +- 1)/4 map from S_3-symmetric T_V modes to W_sym.
"""

import collections
import hashlib
import json
import math
import pathlib
import sys
import time
from typing import Any, Dict, List, Tuple

import numpy as np
from scipy import sparse
from scipy.linalg import eigh_tridiagonal

SCRIPT_PATH = pathlib.Path(__file__).resolve()
OUT_JSON_PATH = SCRIPT_PATH.with_name("a2_v1_out.json")
OUT_SHA_PATH = SCRIPT_PATH.with_name("OUTPUT_SHA256.txt")
RAMANUJAN_3REG = 2.0 * math.sqrt(2.0) / 3.0


# ---------------------------------------------------------------------------
# Vectorized Hensel-Lift Construction & Hierarchical Fiber Encoding
# ---------------------------------------------------------------------------

def build_variety_vectorized(n: int) -> Tuple[np.ndarray, np.ndarray, np.ndarray, int]:
    a = np.array([1, 1, 1, 1, 2, 2, 2, 2], dtype=np.int64)
    b = np.array([1, 1, 2, 2, 1, 1, 2, 2], dtype=np.int64)
    c = np.array([1, 2, 1, 2, 1, 2, 1, 2], dtype=np.int64)
    p = 3
    u_grid = np.array([0, 0, 0, 1, 1, 1, 2, 2, 2], dtype=np.int64)
    v_grid = np.array([0, 1, 2, 0, 1, 2, 0, 1, 2], dtype=np.int64)
    for _ in range(2, n + 1):
        F = a * a + b * b + c * c - 3 * a * b * c
        assert np.all(F % p == 0)
        q = (F // p) % 3
        a3 = a % 3
        b3 = b % 3
        c3 = c % 3
        w = ((q[:, None] - a3[:, None] * u_grid[None, :] - b3[:, None] * v_grid[None, :]) * c3[:, None]) % 3
        a = (a[:, None] + p * u_grid[None, :]).ravel()
        b = (b[:, None] + p * v_grid[None, :]).ravel()
        c = (c[:, None] + p * w).ravel()
        p *= 3
    assert np.all((a * a + b * b + c * c - 3 * a * b * c) % p == 0)
    return a, b, c, p


def encode_coords(a: np.ndarray, b: np.ndarray, c: np.ndarray, n: int) -> np.ndarray:
    idx = (((a % 3) - 1) << 2) | (((b % 3) - 1) << 1) | ((c % 3) - 1)
    p = 3
    for _ in range(1, n):
        idx = idx * 9 + 3 * ((a // p) % 3) + ((b // p) % 3)
        p *= 3
    return idx.astype(np.int32)


def fast_bfs_stats(nbrs_tuple: Tuple[np.ndarray, ...], start_idx: int) -> Dict[str, Any]:
    N = len(nbrs_tuple[0])
    dist = np.full(N, -1, dtype=np.int32)
    dist[start_idx] = 0
    frontier = np.array([start_idx], dtype=np.int32)
    shells = [1]
    d = 0
    bipartite = True
    while frontier.size > 0:
        cand = np.concatenate([nbr[frontier] for nbr in nbrs_tuple])
        if np.any(dist[cand] == d):
            bipartite = False
        unvis = cand[dist[cand] == -1]
        if unvis.size == 0:
            break
        uniq = np.unique(unvis)
        d += 1
        dist[uniq] = d
        shells.append(int(uniq.size))
        frontier = uniq
    visited = int(np.sum(dist >= 0))
    assert visited == N, f"Graph disconnected: {visited} != {N}"
    return {
        "visited": visited,
        "ecc_from_111": int(d),
        "mean_dist": round(float(np.mean(dist)), 6),
        "bipartite": bipartite,
        "shells": shells,
    }


def shortest_cycles_near_111(n: int, max_depth: int = 12) -> Dict[str, Any]:
    mod = 3 ** n
    start = (1, 1, 1)
    dist = {start: 0}
    parent = {start: (None, -1)}
    q = collections.deque([start])
    best_111 = None
    best_ball = None

    def path_from_root(u):
        moves, nodes = [], [u]
        cur = u
        while parent[cur][0] is not None:
            p, mv = parent[cur]
            moves.append(mv)
            nodes.append(p)
            cur = p
        return moves[::-1], nodes[::-1]

    while q:
        u = q.popleft()
        du = dist[u]
        if best_111 is not None and 2 * du + 1 > len(best_111):
            break
        a, b, c = u
        nbrs = (
            ((3 * b * c - a) % mod, b, c),
            (a, (3 * a * c - b) % mod, c),
            (a, b, (3 * a * b - c) % mod),
        )
        prev_p = parent[u][0]
        for mv, v in enumerate(nbrs):
            if v == prev_p:
                continue
            if v not in dist:
                if du < max_depth:
                    dist[v] = du + 1
                    parent[v] = (u, mv)
                    q.append(v)
            else:
                pu, nu = path_from_root(u)
                pv, nv = path_from_root(v)
                lca = 0
                while lca + 1 < len(nu) and lca + 1 < len(nv) and nu[lca + 1] == nv[lca + 1]:
                    lca += 1
                word = pu[lca:] + [mv] + pv[lca:][::-1]
                base = nu[lca]
                if best_ball is None or len(word) < len(best_ball[0]):
                    best_ball = (word, base)
                if lca == 0 and (best_111 is None or len(word) < len(best_111)):
                    best_111 = word

    def z_lifetime(base, word):
        a, b, c = base
        for i, mv in enumerate(word):
            if i > 0:
                assert mv != word[i - 1]
            if mv == 0:
                a = 3 * b * c - a
            elif mv == 1:
                b = 3 * a * c - b
            else:
                c = 3 * a * b - c
        assert word[0] != word[-1]
        diffs = (a - base[0], b - base[1], c - base[2])
        assert all(d % mod == 0 for d in diffs)
        def v3(x):
            if x == 0:
                return 999
            r = 0
            while x % 3 == 0:
                x //= 3
                r += 1
            return r
        return min(v3(d) for d in diffs)

    assert best_111 is not None and best_ball is not None
    v3_111 = z_lifetime(start, best_111)
    v3_ball = z_lifetime(best_ball[1], best_ball[0])
    return {
        "cycle_through_111_len": len(best_111),
        "cycle_through_111_word": "".join(str(x) for x in best_111),
        "cycle_through_111_z_v3_lifetime": v3_111,
        "ball_shortest_len": len(best_ball[0]),
        "ball_shortest_word": "".join(str(x) for x in best_ball[0]),
        "ball_shortest_base": list(best_ball[1]),
        "ball_shortest_z_v3_lifetime": v3_ball,
    }


def pair_cycle_len(mod: int) -> int:
    a, b, steps = 1, 1, 0
    while True:
        a = (3 * b - a) % mod
        steps += 1
        b = (3 * a - b) % mod
        steps += 1
        if a == 1 and b == 1:
            return steps


# ---------------------------------------------------------------------------
# 1-Coordinate Lumped Chain M_a (Full All-State + Direct 1D Fiber Count)
# ---------------------------------------------------------------------------

def analyze_1coord_all_states(a: np.ndarray, b: np.ndarray, c: np.ndarray, n: int, mod: int) -> Dict[str, Any]:
    m = 2 * (3 ** (n - 1))
    ia = (a - (a // 3) - 1).astype(np.int32)
    a_next = (3 * b * c - a) % mod
    ja = (a_next - (a_next // 3) - 1).astype(np.int32)
    cnt = len(a) // m
    C_mat = sparse.coo_matrix((np.ones(len(a), dtype=np.int64), (ia, ja)), shape=(m, m)).tocsr()

    deg_dist = collections.Counter()
    wprof_dist = collections.Counter()
    for row in range(m):
        vals = C_mat.data[C_mat.indptr[row]:C_mat.indptr[row + 1]]
        deg_dist[len(vals)] += 1
        prof = tuple(sorted(collections.Counter(int(v) for v in vals).items()))
        wprof_dist[prof] += 1
    assert len(deg_dist) == 1 and len(wprof_dist) == 1, "M_a not uniform across all states!"
    deg = next(iter(deg_dist))
    tiers = [[int(w), int(k)] for w, k in next(iter(wprof_dist))]

    def dec_state(s):
        return (s // 2) * 3 + (1 if (s % 2 == 0) else 2)

    M_a = (2.0 / 3.0) * sparse.eye(m, format="csr") + (1.0 / (3.0 * cnt)) * C_mat.astype(np.float64)
    evals = np.sort(np.linalg.eigvalsh(M_a.toarray()))[::-1]
    lam2 = round(float(evals[1]), 10)
    lam_min = round(float(evals[-1]), 10)
    if n >= 2:
        prev_mod = 3 ** (n - 1)
        states = np.array([dec_state(s) for s in range(m)], dtype=np.int64)
        order = np.lexsort((states, states % prev_mod))
        M_ord = M_a[order][:, order].toarray()
        nblk = m // 3
        Q = np.zeros((m, 2 * nblk))
        s2, s6 = 1.0 / math.sqrt(2.0), 1.0 / math.sqrt(6.0)
        for bi in range(nblk):
            Q[3 * bi, 2 * bi] = s2
            Q[3 * bi + 1, 2 * bi] = -s2
            Q[3 * bi, 2 * bi + 1] = s6
            Q[3 * bi + 1, 2 * bi + 1] = s6
            Q[3 * bi + 2, 2 * bi + 1] = -2 * s6
        ev_new = np.sort(np.linalg.eigvalsh(Q.T @ M_ord @ Q))[::-1]
        new_top = round(float(ev_new[0]), 10)
        new_min = round(float(ev_new[-1]), 10)
        asymptotic_amp = 3.0 ** (-(n - 1) / 2.0)
        amp_ratio = round((new_top - 2.0 / 3.0) / asymptotic_amp, 8)
    else:
        new_top = lam2
        new_min = lam_min
        amp_ratio = None

    return {
        "states": m,
        "uniform_across_all_states": True,
        "branching_degree": deg,
        "weight_tiers": tiers,
        "global_lam2": lam2,
        "global_lam_min": lam_min,
        "new_fiber_max": new_top,
        "new_fiber_min": new_min,
        "new_fiber_sum_max_plus_min": round(new_top + new_min, 10),
        "new_amp_over_3_pow_neg_nm1_over_2": amp_ratio,
    }


def direct_1coord_from_a1(n: int) -> Dict[str, Any]:
    mod = 3 ** n
    bs = np.array([x for x in range(1, mod) if x % 3 != 0], dtype=np.int64)
    b_arr = np.repeat(bs, 2)
    c_arr = np.tile(np.array([1, 2], dtype=np.int64), len(bs))
    p = 3
    for _ in range(2, n + 1):
        F = c_arr * c_arr - 3 * b_arr * c_arr + b_arr * b_arr + 1
        assert np.all(F % p == 0)
        q = (F // p) % 3
        c_arr = c_arr + ((q * (c_arr % 3)) % 3) * p
        p *= 3
    assert np.all((c_arr * c_arr - 3 * b_arr * c_arr + b_arr * b_arr + 1) % mod == 0)
    a_next = (3 * b_arr * c_arr - 1) % mod
    uniq, counts = np.unique(a_next, return_counts=True)
    prof = sorted(collections.Counter(int(x) for x in counts).items())
    # Exact closed-form degree 2 * S(n-1)
    m_sq = n - 1
    s_formula = 1 + sum(3 ** (m_sq - 1 - 2 * k) for k in range(1, (m_sq - 1) // 2 + 1))
    assert len(uniq) == 2 * s_formula
    return {
        "n": n,
        "markoff_mod": mod,
        "trace_mod": 3 * mod,
        "branching_degree": int(len(uniq)),
        "formula_2S": int(2 * s_formula),
        "weight_sum": int(counts.sum()),
        "weight_tiers": [[int(w), int(k)] for w, k in prof],
    }


# ---------------------------------------------------------------------------
# Full-Space New-Fiber Lanczos & Exact 9x-Reduced Gauge Sectors H_a(n), H_mix(n)
# ---------------------------------------------------------------------------

def full_space_bipartite_lanczos(a: np.ndarray, b: np.ndarray, c: np.ndarray, n: int, mod: int, steps_v: int, steps_w: int) -> Dict[str, Any]:
    N = len(a)
    half = N // 2
    blk = N // 8
    full_to_half = np.empty(N, dtype=np.int32)
    pos_idx = np.empty(half, dtype=np.int32)
    for k, bi in enumerate((0, 3, 5, 6)):
        pos_idx[k * blk:(k + 1) * blk] = np.arange(bi * blk, (bi + 1) * blk, dtype=np.int32)
        full_to_half[bi * blk:(bi + 1) * blk] = np.arange(k * blk, (k + 1) * blk, dtype=np.int32)
    for k, bi in enumerate((1, 2, 4, 7)):
        full_to_half[bi * blk:(bi + 1) * blk] = np.arange(k * blk, (k + 1) * blk, dtype=np.int32)

    ap, bp, cp = a[pos_idx], b[pos_idx], c[pos_idx]
    a0 = (3 * bp * cp - ap) % mod
    b1 = (3 * ap * cp - bp) % mod
    c2 = (3 * ap * bp - cp) % mod

    def run_op(indices_cols: Tuple[np.ndarray, ...], weight: float, steps: int):
        deg = len(indices_cols)
        indptr = np.arange(0, deg * half + 1, deg, dtype=np.int32)
        indices = np.empty(deg * half, dtype=np.int32)
        for r, col in enumerate(indices_cols):
            indices[r::deg] = col
        B = sparse.csr_matrix((np.full(deg * half, weight, dtype=np.float64), indices, indptr), shape=(half, half))
        BT = B.T.tocsr()

        def proj(x):
            y = x.reshape(-1, 9)
            return (y - y.mean(axis=1, keepdims=True)).ravel()

        idx = np.arange(1, half + 1, dtype=np.float64)
        v = proj(np.cos(idx * 0.6366197723675814) + np.sin(idx * 1.4142135623730951) + 0.5 * np.cos(idx * idx * 0.137))
        v /= np.linalg.norm(v)
        v_prev = np.zeros_like(v)
        alphas = np.zeros(steps)
        betas = np.zeros(steps)
        beta = 0.0
        m_done = 0
        for j in range(steps):
            w = proj(BT.dot(B.dot(v)))
            if j > 0:
                w -= beta * v_prev
            alpha = float(np.dot(v, w))
            w -= alpha * v
            bn = float(np.linalg.norm(w))
            alphas[j] = alpha
            betas[j] = bn
            m_done = j + 1
            if bn < 1e-13:
                break
            v_prev = v
            v = w / bn
            beta = bn
        evals, evecs = eigh_tridiagonal(alphas[:m_done], betas[:m_done - 1])
        lam = math.sqrt(max(0.0, float(evals[-1])))
        res = betas[m_done - 1] * abs(float(evecs[-1, -1])) / (2.0 * max(lam, 1e-12))
        return round(lam, 8), round(res, 8)

    v0 = full_to_half[encode_coords(a0, bp, cp, n)]
    v1 = full_to_half[encode_coords(ap, b1, cp, n)]
    v2 = full_to_half[encode_coords(ap, bp, c2, n)]
    lam_v, res_v = run_op((v0, v1, v2), 1.0 / 3.0, steps_v)

    w0 = full_to_half[encode_coords(ap, cp, b1, n)]
    w1 = full_to_half[encode_coords(ap, c2, bp, n)]
    w2 = full_to_half[encode_coords(cp, bp, a0, n)]
    w3 = full_to_half[encode_coords(c2, bp, ap, n)]
    lam_w, res_w = run_op((w0, w1, w2, w3), 0.25, steps_w)

    return {
        "full_new_T_V": lam_v,
        "full_new_T_V_res": res_v,
        "full_new_W_sym": lam_w,
        "full_new_W_sym_res": res_w,
        "gap_W_over_gap_V": round((1.0 - lam_w) / (1.0 - lam_v), 8),
    }


def solve_gauge_sectors(n: int, steps_a: int, steps_mix: int) -> Dict[str, Any]:
    """Exact 9x-reduced new-fiber gauge sectors H_a(n) (6/9, O(2)) and H_mix(n) (2/9, U(1)) over M_{3^(n-1)}."""
    t0 = time.time()
    m = n - 1
    a, b, c, mod_prev = build_variety_vectorized(m)
    mod = 3 * mod_prev
    N_prev = len(a)
    half = N_prev // 2
    blk = N_prev // 8

    full_to_half = np.empty(N_prev, dtype=np.int32)
    pos_idx = np.empty(half, dtype=np.int32)
    neg_idx = np.empty(half, dtype=np.int32)
    for k, bi in enumerate((0, 3, 5, 6)):
        pos_idx[k * blk:(k + 1) * blk] = np.arange(bi * blk, (bi + 1) * blk, dtype=np.int32)
        full_to_half[bi * blk:(bi + 1) * blk] = np.arange(k * blk, (k + 1) * blk, dtype=np.int32)
    for k, bi in enumerate((1, 2, 4, 7)):
        neg_idx[k * blk:(k + 1) * blk] = np.arange(bi * blk, (bi + 1) * blk, dtype=np.int32)
        full_to_half[bi * blk:(bi + 1) * blk] = np.arange(k * blk, (k + 1) * blk, dtype=np.int32)

    phases_pos = np.array([1.0 + 0j, np.exp(2j * math.pi / 3.0), np.exp(4j * math.pi / 3.0)], dtype=np.complex128)
    phases_neg = np.conj(phases_pos)

    def hmaps(sub):
        as_, bs_, cs_ = a[sub], b[sub], c[sub]
        raw0 = (3 * bs_ * cs_ - as_) % mod
        a0, d0 = raw0 % mod_prev, (raw0 // mod_prev).astype(np.int8)
        raw1 = (3 * as_ * cs_ - bs_) % mod
        b1, d1 = raw1 % mod_prev, (raw1 // mod_prev).astype(np.int8)
        c2 = (3 * as_ * bs_ - cs_) % mod_prev
        j0 = full_to_half[encode_coords(a0, bs_, cs_, m)]
        j1 = full_to_half[encode_coords(as_, b1, cs_, m)]
        j2 = full_to_half[encode_coords(as_, bs_, c2, m)]
        ph_a0 = phases_neg[d0]
        ph_m0 = phases_pos[((-as_ * d0) % 3).astype(np.int8)]
        ph_m1 = phases_pos[((bs_ * d1) % 3).astype(np.int8)]
        return j0, j1, j2, ph_a0, ph_m0, ph_m1

    p_j0, p_j1, p_j2, p_pha0, p_phm0, p_phm1 = hmaps(pos_idx)
    n_j0, n_j1, n_j2, n_pha0, n_phm0, n_phm1 = hmaps(neg_idx)
    assert np.max(np.abs(p_pha0 - n_pha0[p_j0])) < 1e-13
    assert np.max(np.abs(p_phm0 * n_phm0[p_j0] - 1.0)) < 1e-13
    assert np.max(np.abs(p_phm1 * n_phm1[p_j1] - 1.0)) < 1e-13
    del a, b, c, full_to_half, pos_idx, neg_idx

    def lanczos_generic(apply_sq, steps: int, seed_mode: int = 0):
        idx = np.arange(1, half + 1, dtype=np.float64)
        if seed_mode == 0:
            v = np.cos(idx * 0.6366197723675814) + 1j * np.sin(idx * 1.4142135623730951) + 0.5 * np.cos(idx * idx * 0.137)
        else:
            v = np.sin(idx * 2.23606797749979) - 0.7j * np.cos(idx * 3.141592653589793) + 0.3 * np.sin((idx % 97) * 0.73)
        v /= math.sqrt(float(np.vdot(v, v).real))
        vp = np.zeros_like(v)
        alphas = np.zeros(steps)
        betas = np.zeros(steps)
        beta = 0.0
        m_done = 0
        for j in range(steps):
            w = apply_sq(v)
            if j > 0:
                w -= beta * vp
            alpha = float(np.vdot(v, w).real)
            w -= alpha * v
            bn = math.sqrt(max(0.0, float(np.vdot(w, w).real)))
            alphas[j] = alpha
            betas[j] = bn
            m_done = j + 1
            if bn < 1e-13:
                break
            vp = v
            v = w / bn
            beta = bn
        evals, evecs = eigh_tridiagonal(alphas[:m_done], betas[:m_done - 1])
        tops = []
        for k in range(m_done - 1, -1, -1):
            lam = math.sqrt(max(0.0, float(evals[k])))
            if not tops or abs(lam - tops[-1][0]) > 1e-5:
                res = betas[m_done - 1] * abs(float(evecs[-1, k])) / (2.0 * max(lam, 1e-12))
                tops.append([round(lam, 8), round(res, 8)])
            if len(tops) >= 3:
                break
        return tops

    def apply_Ha_sq(phi):
        psi = (phi[n_j1] + phi[n_j2] + n_pha0 * np.conj(phi[n_j0])) * (1.0 / 3.0)
        return (psi[p_j1] + psi[p_j2] + p_pha0 * np.conj(psi[p_j0])) * (1.0 / 3.0)

    def apply_Hmix_sq(phi):
        psi = (n_phm0 * phi[n_j0] + n_phm1 * phi[n_j1] + phi[n_j2]) * (1.0 / 3.0)
        return (p_phm0 * psi[p_j0] + p_phm1 * psi[p_j1] + psi[p_j2]) * (1.0 / 3.0)

    ha_s0 = lanczos_generic(apply_Ha_sq, steps_a, 0)
    ha_s1 = lanczos_generic(apply_Ha_sq, min(steps_a, 250), 1)
    hm_s0 = lanczos_generic(apply_Hmix_sq, steps_mix, 0)
    hm_s1 = lanczos_generic(apply_Hmix_sq, min(steps_mix, 250), 1)

    top_ha = ha_s0[0][0]
    top_hm = hm_s0[0][0]
    winner = "H_mix" if top_hm > top_ha else "H_a"
    best = max(top_ha, top_hm)
    return {
        "n": n,
        "markoff_mod": mod,
        "trace_mod": 3 * mod,
        "orbit_size": 8 * (9 ** (n - 1)),
        "H_a_top3": ha_s0,
        "H_a_seed_diff": round(abs(ha_s0[0][0] - ha_s1[0][0]), 10),
        "H_mix_top3": hm_s0,
        "H_mix_seed_diff": round(abs(hm_s0[0][0] - hm_s1[0][0]), 10),
        "combined_max_new_T_V": best,
        "dominant_sector": winner,
        "vs_ramanujan_3reg": round(best - RAMANUJAN_3REG, 8),
        "seconds": round(time.time() - t0, 2),
    }


def verify_exact_3over4_theorem(n: int = 3) -> Dict[str, Any]:
    """Verify W_sym (f +- V_2 f) = ((3*lam +- 1)/4) (f +- V_2 f) for every S_3-symmetric T_V eigenfunction."""
    a, b, c, mod = build_variety_vectorized(n)
    N = len(a)
    TV = np.zeros((N, N))
    WS = np.zeros((N, N))
    V2 = np.zeros((N, N))
    P_sym = np.zeros((N, N))
    a0 = (3 * b * c - a) % mod
    b1 = (3 * a * c - b) % mod
    c2 = (3 * a * b - c) % mod
    i_v0 = encode_coords(a0, b, c, n)
    i_v1 = encode_coords(a, b1, c, n)
    i_v2 = encode_coords(a, b, c2, n)
    i_w0 = encode_coords(a, c, b1, n)
    i_w1 = encode_coords(a, c2, b, n)
    i_w2 = encode_coords(c, b, a0, n)
    i_w3 = encode_coords(c2, b, a, n)
    rows = np.arange(N)
    TV[rows, i_v0] += 1.0 / 3.0; TV[rows, i_v1] += 1.0 / 3.0; TV[rows, i_v2] += 1.0 / 3.0
    WS[rows, i_w0] += 0.25; WS[rows, i_w1] += 0.25; WS[rows, i_w2] += 0.25; WS[rows, i_w3] += 0.25
    V2[rows, i_v2] = 1.0
    for perm in ((a, b, c), (b, c, a), (c, a, b), (b, a, c), (a, c, b), (c, b, a)):
        P_sym[rows, encode_coords(perm[0], perm[1], perm[2], n)] += 1.0 / 6.0

    # Orthonormal basis of S_3-symmetric subspace
    evals_p, evecs_p = np.linalg.eigh(P_sym)
    Q_sym = evecs_p[:, evals_p > 0.5]
    ev_tv, u_tv = np.linalg.eigh(Q_sym.T @ TV @ Q_sym)
    max_err_plus = 0.0
    max_err_minus = 0.0
    for j in range(Q_sym.shape[1]):
        f = Q_sym @ u_tv[:, j]
        lam = float(ev_tv[j])
        gp = f + V2 @ f
        gm = f - V2 @ f
        if np.linalg.norm(gp) > 1e-10:
            max_err_plus = max(max_err_plus, float(np.linalg.norm(WS @ gp - ((3.0 * lam + 1.0) / 4.0) * gp)) / float(np.linalg.norm(gp)))
        if np.linalg.norm(gm) > 1e-10:
            max_err_minus = max(max_err_minus, float(np.linalg.norm(WS @ gm - ((3.0 * lam - 1.0) / 4.0) * gm)) / float(np.linalg.norm(gm)))
    assert max_err_plus < 1e-13 and max_err_minus < 1e-13
    return {
        "n": n,
        "orbit_size": N,
        "S3_symmetric_dim": int(Q_sym.shape[1]),
        "max_rel_err_plus_branch": max_err_plus,
        "max_rel_err_minus_branch": max_err_minus,
    }


def main() -> int:
    t_all = time.time()
    out: Dict[str, Any] = {
        "card": "A2-V1",
        "firewall": "0 of 19",
        "ramanujan_3reg": round(RAMANUJAN_3REG, 12),
        "full_orbit_levels_n1_to_n7": [],
        "gauge_sector_decomposition_n2_to_n8": [],
        "direct_1coord_M_a_n4_to_n10": [],
        "exact_3over4_theorem_checks": [],
    }

    print("=== 1. Exact 3/4 Spectral Map Theorem (n=2, 3) ===", flush=True)
    for n in (2, 3):
        chk = verify_exact_3over4_theorem(n)
        out["exact_3over4_theorem_checks"].append(chk)
        print(f"  n={n} dim(S3-sym)={chk['S3_symmetric_dim']}: err+={chk['max_rel_err_plus_branch']:.2e}, err-={chk['max_rel_err_minus_branch']:.2e}", flush=True)

    print("\n=== 2. Full Markoff Orbit Tower n = 1..7 (8 to 4,251,528 points) ===", flush=True)
    full_spec_by_n = {}
    for n in range(1, 8):
        t0 = time.time()
        a, b, c, mod = build_variety_vectorized(n)
        N = len(a)
        a0 = (3 * b * c - a) % mod
        b1 = (3 * a * c - b) % mod
        c2 = (3 * a * b - c) % mod
        n0 = encode_coords(a0, b, c, n)
        n1 = encode_coords(a, b1, c, n)
        n2 = encode_coords(a, b, c2, n)
        bfs_v = fast_bfs_stats((n0, n1, n2), 0)

        w0 = encode_coords(a, c, b1, n)
        w1 = encode_coords(a, c2, b, n)
        w2 = encode_coords(c, b, a0, n)
        w3 = encode_coords(c2, b, a, n)
        bfs_w = fast_bfs_stats((w0, w1, w2, w3), 0)
        assert bfs_v["shells"] == bfs_w["shells"], "T_V and W_sym BFS shells differ!"

        cyc = shortest_cycles_near_111(n, max_depth=12)
        pcyc = pair_cycle_len(mod)
        assert pcyc == 4 * (3 ** (n - 1))
        ma = analyze_1coord_all_states(a, b, c, n, mod)

        if n >= 2:
            sv = 150 if n <= 4 else (300 if n == 5 else (450 if n == 6 else 220))
            sw = 150 if n <= 4 else (300 if n == 5 else (350 if n == 6 else 220))
            fspec = full_space_bipartite_lanczos(a, b, c, n, mod, steps_v=sv, steps_w=sw)
            full_spec_by_n[n] = fspec
        else:
            fspec = {"full_new_T_V": round(1.0 / 3.0, 8), "full_new_T_V_res": 0.0, "full_new_W_sym": 0.5, "full_new_W_sym_res": 0.0, "gap_W_over_gap_V": 0.75}

        row = {
            "n": n,
            "markoff_mod": mod,
            "trace_mod": 3 * mod,
            "orbit_size": N,
            "T_V_bfs": {k: v for k, v in bfs_v.items() if k != "shells"},
            "T_V_shells_tail8": bfs_v["shells"][-8:],
            "W_sym_shells_identical_to_T_V": True,
            "W_sym_bipartite": bfs_w["bipartite"],
            "pair_cycle_V0V1": pcyc,
            "shortest_cycles": cyc,
            "lumped_M_a": ma,
            "full_new_fiber_spec": fspec,
            "seconds": round(time.time() - t0, 2),
        }
        out["full_orbit_levels_n1_to_n7"].append(row)
        print(
            f"  n={n} M={mod:4d} (T={3*mod:4d}) |O|={N:9,d} ecc={bfs_v['ecc_from_111']:2d} mean={bfs_v['mean_dist']:.4f} "
            f"cyc111={cyc['cycle_through_111_len']:2d}(v3={cyc['cycle_through_111_z_v3_lifetime']}) "
            f"ball={cyc['ball_shortest_len']:2d}(v3={cyc['ball_shortest_z_v3_lifetime']}) "
            f"Ma_deg={ma['branching_degree']:2d} full_new_TV={fspec['full_new_T_V']:.8f} [{row['seconds']:.1f}s]",
            flush=True,
        )

    print("\n=== 3. Exact 9x-Reduced Gauge Decomposition V_new(n) = 3 H_a(n) (+) H_mix(n) for n = 2..8 ===", flush=True)
    for n, sa, sm in ((2, 60, 60), (3, 120, 120), (4, 200, 200), (5, 300, 300), (6, 350, 350), (7, 300, 250), (8, 300, 300)):
        g = solve_gauge_sectors(n, steps_a=sa, steps_mix=sm)
        if n in full_spec_by_n:
            diff_full = abs(g["combined_max_new_T_V"] - full_spec_by_n[n]["full_new_T_V"])
            g["match_vs_full_new_T_V_err"] = round(diff_full, 10)
            assert diff_full < 5e-6, f"Mismatch full vs gauge at n={n}: {diff_full}"
        out["gauge_sector_decomposition_n2_to_n8"].append(g)
        print(
            f"  n={n} M={g['markoff_mod']:4d} (|O|={g['orbit_size']:10,d}): "
            f"H_a={g['H_a_top3'][0][0]:.8f} (res {g['H_a_top3'][0][1]:.1e}), "
            f"H_mix={g['H_mix_top3'][0][0]:.8f} (res {g['H_mix_top3'][0][1]:.1e}) -> "
            f"MAX={g['combined_max_new_T_V']:.8f} [{g['dominant_sector']}] (vs Ram {g['vs_ramanujan_3reg']:+.8f}) [{g['seconds']:.1f}s]",
            flush=True,
        )

    print("\n=== 4. Direct Exact 1D M_a Branching & Tiers n = 4..10 ===", flush=True)
    for n in range(4, 11):
        d1 = direct_1coord_from_a1(n)
        out["direct_1coord_M_a_n4_to_n10"].append(d1)
        print(f"  n={n:2d} M={d1['markoff_mod']:6d}: deg={d1['branching_degree']:5d} tiers={d1['weight_tiers']}", flush=True)

    out["total_seconds"] = round(time.time() - t_all, 2)
    OUT_JSON_PATH.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    sha = hashlib.sha256(OUT_JSON_PATH.read_bytes()).hexdigest()
    OUT_SHA_PATH.write_text(f"{sha}  {OUT_JSON_PATH.name}\n", encoding="utf-8")
    print(f"\nWROTE {OUT_JSON_PATH.name} (SHA-256 {sha[:16]}) in {out['total_seconds']:.2f}s", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
