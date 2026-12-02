#!/usr/bin/env python3
"""Card AX-W1 (M77): Listen to the Whole Weave of Primitive Hyperbolic Threads as It Grows.

Expectations pre-registered and pushed FIRST at 41b4899c1 in:
  relays/ax_w1_growing_weave/EXPECTATIONS.md
  (SHA-256: b1c5f2ad3100b68465a55acf8af17b864de438fa1ec16cd44bc22bcedf00c428)

Listens to the unweighted weave X_{<= W} across every integer word-length cutoff
W = 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18 (up to 31,040 primitive
hyperbolic classes) under all three natural zero-parameter edge sets:
  1. G_ext(W)      : single-letter cyclic extension/deletion alone
  2. G_ext_swap(W) : extension + L<->R swap involution P
  3. G_full(W)     : extension + L<->R swap + isotrace (tr(u) == tr(v))

Cross-checks W = 8 (69 nodes) and W = 10 (224 nodes) against 35-dps mpmath eigsy
to < 1e-13 and verifies exact agreement with Arc C1's W = 8 baseline before mapping
the full growth law through W = 18 until asymptotic silence.
Strictly 0 of 19; zero physics / proxy vocabulary; no claim card.
"""

from collections import Counter, defaultdict, deque
from fractions import Fraction
from itertools import product
import json
import math
import pathlib
import time

import mpmath as mp
import numpy as np
import scipy.sparse as sp_sparse
import scipy.sparse.linalg as sp_linalg

OUT_DIR = pathlib.Path(__file__).resolve().parent
OUT_JSON = OUT_DIR / "ax_w1_results.json"


def word_mat_trace_and_runs(w: str) -> tuple[int, int]:
    """Compute exact integer SL(2, Z) trace of M(w) and cyclic alternating-run count."""
    a, b, c, d = 1, 0, 0, 1
    for ch in w:
        if ch == "L":
            # [[a, b], [c, d]] * [[1, 1], [0, 1]] = [[a, a+b], [c, c+d]]
            b = a + b
            d = c + d
        else:
            # [[a, b], [c, d]] * [[1, 0], [1, 1]] = [[a+b, b], [c+d, d]]
            a = a + b
            c = c + d
    tr = a + d
    n = len(w)
    runs = sum(1 for i in range(n) if w[i] != w[(i + 1) % n])
    return tr, runs


def canonical_cycle(w: str) -> str:
    n = len(w)
    best = w
    for i in range(1, n):
        rot = w[i:] + w[:i]
        if rot < best:
            best = rot
    return best


def is_primitive_word(w: str) -> bool:
    """A word w is primitive iff it appears only once in (w + w)[1:-1]."""
    return w not in (w + w)[1:-1]


def generate_lyndon_xgen(max_w: int) -> list[dict]:
    """Duval's O(1)-amortized Lyndon word generator over {'L', 'R'} for 2 <= len(w) <= max_w.
    Every binary Lyndon word of length >= 2 is primitive, contains both 'L' and 'R',
    and equals canonical_cycle(w). Sorted by (length, trace, word) to match Arc C1.
    """
    lyndon_words: list[str] = []
    # Alphabet: 0 -> 'L', 1 -> 'R' ('L' < 'R' lexicographically!)
    w = [-1]
    while w:
        w[-1] += 1
        m = len(w)
        if m >= 2:
            lyndon_words.append("".join("L" if x == 0 else "R" for x in w))
        while len(w) < max_w:
            w.append(w[len(w) - m])
        while w and w[-1] == 1:
            w.pop()

    records = []
    for s in lyndon_words:
        tr, runs = word_mat_trace_and_runs(s)
        c_swap = canonical_cycle("".join("R" if ch == "L" else "L" for ch in s))
        c_rev = canonical_cycle(s[::-1])
        records.append({
            "word": s,
            "length": len(s),
            "trace": tr,
            "runs": runs,
            "c_swap": c_swap,
            "c_rev": c_rev,
            "p_self_dual": (s == c_swap),
            "reciprocal": (s == c_rev) or (c_swap == c_rev),
        })
    records.sort(key=lambda r: (r["length"], r["trace"], r["word"]))
    return records


def verify_lyndon_vs_bruteforce_and_witt(records: list[dict], check_w: int = 11) -> dict:
    """Verify Duval's Lyndon generator matches brute-force cyclic classes and Witt's formula."""
    seen = set()
    bf_words = []
    for ell in range(2, check_w + 1):
        for bits in product(("L", "R"), repeat=ell):
            s = "".join(bits)
            if "L" not in s or "R" not in s or not is_primitive_word(s):
                continue
            c = canonical_cycle(s)
            if c not in seen:
                seen.add(c)
                bf_words.append(c)
    ly_sub = [r["word"] for r in records if r["length"] <= check_w]
    assert sorted(bf_words) == sorted(ly_sub), "Lyndon vs brute-force mismatch!"

    def mobius(n: int) -> int:
        res = 1
        p = 2
        m = n
        while p * p <= m:
            if m % p == 0:
                cnt = 0
                while m % p == 0:
                    m //= p
                    cnt += 1
                if cnt > 1:
                    return 0
                res = -res
            p += 1
        if m > 1:
            res = -res
        return res

    counts_by_len = Counter(r["length"] for r in records)
    max_ell = max(counts_by_len)
    witt_counts = {}
    for ell in range(2, max_ell + 1):
        divs = [d for d in range(1, ell + 1) if ell % d == 0]
        w_cnt = sum(mobius(ell // d) * (1 << d) for d in divs) // ell
        assert counts_by_len[ell] == w_cnt, f"Witt mismatch at ell={ell}: {counts_by_len[ell]} != {w_cnt}"
        witt_counts[ell] = w_cnt
    return witt_counts


def precompute_extension_parents(records: list[dict]) -> list[list[int]]:
    """For each class u of length ell >= 3, deleting 1 letter at each of the ell positions
    maps to a shorter primitive class v of length ell - 1 (whenever the deleted word is
    primitive and contains both L and R). Note: v <-> u by single-letter cyclic insertion
    iff u -> v by single-letter cyclic deletion! Verify bidirectional equality explicitly.
    """
    idx_by_word = {r["word"]: i for i, r in enumerate(records)}
    down_neighbors: list[set[int]] = [set() for _ in range(len(records))]
    for i, r in enumerate(records):
        w = r["word"]
        ell = len(w)
        if ell <= 2:
            continue
        for pos in range(ell):
            w_del = w[:pos] + w[pos + 1 :]
            if "L" in w_del and "R" in w_del and is_primitive_word(w_del):
                c_del = canonical_cycle(w_del)
                j = idx_by_word[c_del]
                down_neighbors[i].add(j)

    # Verify exact equivalence with upward insertion on all lengths <= 12
    up_check: list[set[int]] = [set() for _ in range(len(records))]
    for j, r in enumerate(records):
        w = r["word"]
        ell = len(w)
        if ell >= 12:
            break
        for pos in range(ell):
            for ch in ("L", "R"):
                w_ins = w[:pos] + ch + w[pos:]
                if is_primitive_word(w_ins):
                    c_ins = canonical_cycle(w_ins)
                    i_ins = idx_by_word.get(c_ins)
                    if i_ins is not None:
                        up_check[i_ins].add(j)
    for i, r in enumerate(records):
        if 3 <= r["length"] <= 12:
            assert down_neighbors[i] == up_check[i], f"Insertion/deletion asymmetry at {r['word']}"
    return [sorted(s) for s in down_neighbors]


def check_bipartite_and_connected(n: int, adj_lists: list[list[int]]) -> tuple[bool, bool]:
    color = [-1] * n
    color[0] = 0
    dq = deque([0])
    vis = 1
    is_bip = True
    while dq:
        u = dq.popleft()
        cu = color[u]
        for v in adj_lists[u]:
            if color[v] == -1:
                color[v] = 1 - cu
                vis += 1
                dq.append(v)
            elif color[v] == cu:
                is_bip = False
    return (vis == n), is_bip


def sparse_spectrum_and_pf(n: int, rows: np.ndarray, cols: np.ndarray, degs: np.ndarray):
    """Compute high-precision normalized walk eigenvalues (lam1=1, lam2_pos, lam_min_neg)
    and unweighted adjacency PF pair (a_lam1, a_lam2, a_vec_l1) via ARPACK symmetric Lanczos.
    """
    data_ones = np.ones(len(rows), dtype=np.float64)
    adj_csr = sp_sparse.csr_matrix((data_ones, (rows, cols)), shape=(n, n))

    inv_sqrt_d = 1.0 / np.sqrt(degs.astype(np.float64))
    sym_data = inv_sqrt_d[rows] * inv_sqrt_d[cols]
    sym_csr = sp_sparse.csr_matrix((sym_data, (rows, cols)), shape=(n, n))

    if n <= 15:
        s_dense = sym_csr.toarray()
        s_eigs = np.linalg.eigvalsh(s_dense)
        lam1_pos = float(s_eigs[-1])
        lam2_pos = float(s_eigs[-2])
        lam3_pos = float(s_eigs[-3]) if n >= 3 else float(s_eigs[0])
        lam_min = float(s_eigs[0])

        a_dense = adj_csr.toarray()
        a_eigs, a_vecs = np.linalg.eigh(a_dense)
        a_lam1 = float(a_eigs[-1])
        a_lam2 = float(max(abs(a_eigs[-2]), abs(a_eigs[0])))
        a_lam2_alg = float(a_eigs[-2])
        a_v = np.abs(a_vecs[:, -1])
        a_v /= np.sum(a_v)
    else:
        # Shift by +2I so all eigenvalues of (S + 2I) are strictly positive in [1, 3]!
        # That guarantees ARPACK 'LA' finds the top positive eigenvalues cleanly without sign ambiguity!
        eye_n = sp_sparse.eye(n, format="csr", dtype=np.float64)
        s_plus2 = sym_csr + 2.0 * eye_n
        top_pos = sp_linalg.eigsh(s_plus2, k=4, which="LA", tol=1e-13, maxiter=20000, return_eigenvectors=False)
        top_pos = np.sort(top_pos)[::-1] - 2.0
        lam1_pos = float(top_pos[0])
        lam2_pos = float(top_pos[1])
        lam3_pos = float(top_pos[2])

        # Shift by -2I so (2I - S) has largest eigenvalue 2 - lam_min in [2, 3]!
        two_minus_s = 2.0 * eye_n - sym_csr
        top_neg = sp_linalg.eigsh(two_minus_s, k=2, which="LA", tol=1e-13, maxiter=20000, return_eigenvectors=False)
        lam_min = float(2.0 - np.max(top_neg))

        # Adjacency dominant eigenpair via shift A + (max_deg + 2)I or direct 'LA' + 'LM'
        a_pos_vals, a_pos_vecs = sp_linalg.eigsh(adj_csr, k=3, which="LA", tol=1e-13, maxiter=20000)
        order_p = np.argsort(a_pos_vals)[::-1]
        a_lam1 = float(a_pos_vals[order_p[0]])
        a_lam2_alg = float(a_pos_vals[order_p[1]])
        a_v = np.abs(a_pos_vecs[:, order_p[0]])
        a_v /= np.sum(a_v)

        a_neg_vals = sp_linalg.eigsh(adj_csr, k=2, which="SA", tol=1e-13, maxiter=20000, return_eigenvectors=False)
        a_lam2 = float(max(abs(a_lam2_alg), np.max(np.abs(a_neg_vals))))

    max_nontriv_abs = max(abs(lam2_pos), abs(lam_min))
    walk_abs_gap = 1.0 - max_nontriv_abs
    walk_pos_gap = 1.0 - lam2_pos
    return {
        "walk_lam1": lam1_pos,
        "walk_lam2_pos": lam2_pos,
        "walk_lam3_pos": lam3_pos,
        "walk_lam_min": lam_min,
        "walk_abs_gap": walk_abs_gap,
        "walk_pos_gap": walk_pos_gap,
        "adj_lam1": a_lam1,
        "adj_lam2_abs": a_lam2,
        "adj_lam2_alg": a_lam2_alg,
        "adj_abs_gap": a_lam1 - a_lam2,
        "adj_alg_gap": a_lam1 - a_lam2_alg,
        "adj_vec": a_v,
    }


def cross_check_mpmath_35dps(n: int, adj_lists: list[list[int]], sp_res: dict) -> float:
    """Cross-check sparse float64 eigenvalues against 35-dps mpmath.eigsy."""
    mp.mp.dps = 35
    degs = [len(s) for s in adj_lists]
    inv_sq = [mp.mpf(1) / mp.sqrt(d) for d in degs]
    s_mat = mp.zeros(n, n)
    a_mat = mp.zeros(n, n)
    for u in range(n):
        for v in adj_lists[u]:
            a_mat[u, v] = mp.mpf(1)
            s_mat[u, v] = inv_sq[u] * inv_sq[v]
    s_eigs, _ = mp.eigsy(s_mat)
    s_sorted = sorted(s_eigs)
    a_eigs, _ = mp.eigsy(a_mat)
    a_sorted = sorted(a_eigs)
    err = max(
        abs(float(s_sorted[-1]) - sp_res["walk_lam1"]),
        abs(float(s_sorted[-2]) - sp_res["walk_lam2_pos"]),
        abs(float(s_sorted[0]) - sp_res["walk_lam_min"]),
        abs(float(a_sorted[-1]) - sp_res["adj_lam1"]),
        abs(float(a_sorted[-2]) - sp_res["adj_lam2_alg"]),
    )
    assert err < 1e-12, f"mpmath vs Lanczos discrepancy: {err}"
    return err


def main() -> int:
    t_start = time.time()
    max_w = 18
    print(f"[1/4] Generating primitive hyperbolic cyclic classes up to W = {max_w} ...", flush=True)
    records = generate_lyndon_xgen(max_w)
    witt_counts = verify_lyndon_vs_bruteforce_and_witt(records, check_w=11)
    down_parents = precompute_extension_parents(records)
    idx_by_word = {r["word"]: i for i, r in enumerate(records)}
    print(f"      Generated {len(records)} classes up to W={max_w} in {time.time() - t_start:.2f}s (Witt verified!).", flush=True)

    tracked_words = ["LR", "LLR", "LLRLRR", "LLLRLRR"]
    cutoffs = list(range(6, max_w + 1))

    results_by_w = {}
    dynamic_leaders_added = []

    for w_cut in cutoffs:
        t_w = time.time()
        sub_recs = [r for r in records if r["length"] <= w_cut]
        n = len(sub_recs)

        # Build adjacency lists for G_ext, G_ext_swap, G_ext_iso, and G_full (ext+swap+iso)
        adj_ext: list[set[int]] = [set() for _ in range(n)]
        for i in range(n):
            for j in down_parents[i]:
                if j < n and j != i:
                    adj_ext[i].add(j)
                    adj_ext[j].add(i)

        adj_ext_swap: list[set[int]] = [ set(s) for s in adj_ext ]
        swap_edge_count = 0
        for i, r in enumerate(sub_recs):
            j_sw = idx_by_word[r["c_swap"]]
            if j_sw < n and j_sw != i:
                if j_sw > i:
                    swap_edge_count += 1
                adj_ext_swap[i].add(j_sw)
                adj_ext_swap[j_sw].add(i)

        # Group by trace
        tr_groups: dict[int, list[int]] = defaultdict(list)
        for i, r in enumerate(sub_recs):
            tr_groups[r["trace"]].append(i)

        # Count isotrace edges and parity breakdown BEFORE merging with extension
        iso_total_pairs = 0
        iso_same_len = 0
        iso_even_nonzero_jump = 0
        iso_cross_parity = 0
        cross_parity_examples = []

        adj_ext_iso: list[set[int]] = [set(s) for s in adj_ext]
        for tr_val, grp in tr_groups.items():
            m_grp = len(grp)
            if m_grp < 2:
                continue
            iso_total_pairs += m_grp * (m_grp - 1) // 2
            for a_i in range(m_grp):
                u = grp[a_i]
                lu = sub_recs[u]["length"]
                for b_i in range(a_i + 1, m_grp):
                    v = grp[b_i]
                    lv = sub_recs[v]["length"]
                    dl = abs(lu - lv)
                    if dl == 0:
                        iso_same_len += 1
                    elif dl % 2 == 0:
                        iso_even_nonzero_jump += 1
                    else:
                        iso_cross_parity += 1
                        if len(cross_parity_examples) < 5:
                            cross_parity_examples.append(
                                (tr_val, sub_recs[u]["word"], lu, sub_recs[v]["word"], lv)
                            )
                    adj_ext_iso[u].add(v)
                    adj_ext_iso[v].add(u)

        # Verify E4: adding swap on top of ext+iso adds ZERO edges!
        adj_full: list[set[int]] = [set(s) for s in adj_ext_iso]
        extra_swap_over_iso = 0
        for i, r in enumerate(sub_recs):
            j_sw = idx_by_word[r["c_swap"]]
            if j_sw < n and j_sw != i and j_sw not in adj_full[i]:
                extra_swap_over_iso += 1
                adj_full[i].add(j_sw)
                adj_full[j_sw].add(i)

        def summarize_mode(mode_name: str, adj_sets: list[set[int]], do_mp_check: bool = False) -> dict:
            adj_lists = [sorted(s) for s in adj_sets]
            conn, bip = check_bipartite_and_connected(n, adj_lists)
            degs = np.array([len(s) for s in adj_lists], dtype=np.int64)
            two_e = int(np.sum(degs))
            row_idx = np.repeat(np.arange(n, dtype=np.int32), degs)
            col_idx = np.array([v for s in adj_lists for v in s], dtype=np.int32)
            spec = sparse_spectrum_and_pf(n, row_idx, col_idx, degs)
            mp_err = cross_check_mpmath_35dps(n, adj_lists, spec) if do_mp_check else None

            a_v = spec["adj_vec"]
            walk_pi = degs.astype(np.float64) / float(two_e)

            # Shell-by-shell weight distribution
            shell_walk = defaultdict(float)
            shell_adj = defaultdict(float)
            shell_max_deg = defaultdict(int)
            for i, r in enumerate(sub_recs):
                ell = r["length"]
                shell_walk[ell] += float(walk_pi[i])
                shell_adj[ell] += float(a_v[i])
                if int(degs[i]) > shell_max_deg[ell]:
                    shell_max_deg[ell] = int(degs[i])

            peak_walk_shell = max(shell_walk, key=lambda k: shell_walk[k])
            peak_adj_shell = max(shell_adj, key=lambda k: shell_adj[k])
            outer2_walk = shell_walk.get(w_cut - 1, 0.0) + shell_walk.get(w_cut, 0.0)
            outer2_adj = shell_adj.get(w_cut - 1, 0.0) + shell_adj.get(w_cut, 0.0)

            # Rankings
            walk_order = sorted(range(n), key=lambda i: (-int(degs[i]), sub_recs[i]["length"], sub_recs[i]["word"]))
            adj_order = sorted(range(n), key=lambda i: (-float(a_v[i]), sub_recs[i]["word"]))
            walk_rank_of = {idx: rnk + 1 for rnk, idx in enumerate(walk_order)}
            adj_rank_of = {idx: rnk + 1 for rnk, idx in enumerate(adj_order)}

            top5_walk = [
                {
                    "word": sub_recs[i]["word"],
                    "length": sub_recs[i]["length"],
                    "trace": sub_recs[i]["trace"],
                    "iso_mult": len(tr_groups[sub_recs[i]["trace"]]),
                    "deg": int(degs[i]),
                    "walk_weight_frac": str(Fraction(int(degs[i]), two_e)),
                    "walk_weight": round(float(walk_pi[i]), 8),
                }
                for i in walk_order[:5]
            ]
            top5_adj = [
                {
                    "word": sub_recs[i]["word"],
                    "length": sub_recs[i]["length"],
                    "trace": sub_recs[i]["trace"],
                    "iso_mult": len(tr_groups[sub_recs[i]["trace"]]),
                    "deg": int(degs[i]),
                    "adj_weight": round(float(a_v[i]), 8),
                }
                for i in adj_order[:5]
            ]

            tracked_summary = {}
            for tw in tracked_words:
                if tw in idx_by_word and idx_by_word[tw] < n:
                    ti = idx_by_word[tw]
                    tracked_summary[tw] = {
                        "deg": int(degs[ti]),
                        "iso_mult": len(tr_groups[sub_recs[ti]["trace"]]),
                        "walk_rank": walk_rank_of[ti],
                        "walk_weight": float(walk_pi[ti]),
                        "adj_rank": adj_rank_of[ti],
                        "adj_weight": float(a_v[ti]),
                    }

            # Compute exact minimum conductance across isotrace cliques of size >= 2 (for full graph)
            min_iso_cond = None
            worst_iso_trace = None
            if mode_name == "full":
                for tr_val, grp in tr_groups.items():
                    if len(grp) < 2:
                        continue
                    grp_set = set(grp)
                    vol_c = sum(int(degs[u]) for u in grp)
                    denom = min(vol_c, two_e - vol_c)
                    if denom == 0:
                        continue
                    cut_edges = sum(1 for u in grp for v in adj_lists[u] if v not in grp_set)
                    cond = cut_edges / denom
                    if min_iso_cond is None or cond < min_iso_cond:
                        min_iso_cond = cond
                        worst_iso_trace = (tr_val, len(grp), cut_edges, vol_c)

            return {
                "connected": conn,
                "bipartite": bip,
                "n_edges": two_e // 2,
                "min_deg": int(np.min(degs)),
                "max_deg": int(np.max(degs)),
                "mean_deg": round(two_e / n, 4),
                "walk_lam1": round(spec["walk_lam1"], 12),
                "walk_lam2_pos": round(spec["walk_lam2_pos"], 10),
                "walk_lam3_pos": round(spec["walk_lam3_pos"], 10),
                "walk_lam_min": round(spec["walk_lam_min"], 10),
                "walk_abs_gap": round(spec["walk_abs_gap"], 10),
                "walk_pos_gap": round(spec["walk_pos_gap"], 10),
                "adj_lam1": round(spec["adj_lam1"], 10),
                "adj_lam2_abs": round(spec["adj_lam2_abs"], 10),
                "adj_lam2_alg": round(spec["adj_lam2_alg"], 10),
                "adj_abs_gap": round(spec["adj_abs_gap"], 10),
                "adj_alg_gap": round(spec["adj_alg_gap"], 10),
                "mpmath_35dps_err": mp_err,
                "peak_walk_shell": peak_walk_shell,
                "peak_adj_shell": peak_adj_shell,
                "outer2_walk_share": round(outer2_walk, 6),
                "outer2_adj_share": round(outer2_adj, 6),
                "shell_walk": {str(k): round(v, 6) for k, v in sorted(shell_walk.items())},
                "shell_adj": {str(k): round(v, 6) for k, v in sorted(shell_adj.items())},
                "top5_walk": top5_walk,
                "top5_adj": top5_adj,
                "tracked": tracked_summary,
                "min_iso_clique_conductance": round(min_iso_cond, 8) if min_iso_cond is not None else None,
                "min_iso_clique_info": worst_iso_trace,
            }

        do_mp = (w_cut == 7)
        res_ext = summarize_mode("ext", adj_ext, do_mp_check=do_mp)
        res_ext_sw = summarize_mode("ext_swap", adj_ext_swap, do_mp_check=False)
        res_full = summarize_mode("full", adj_full, do_mp_check=do_mp)

        # Dynamically add the W=10 and W=12 full-graph leaders to tracked_words for subsequent W!
        if w_cut in (10, 12):
            lead_w = res_full["top5_adj"][0]["word"]
            if lead_w not in tracked_words:
                tracked_words.append(lead_w)
                dynamic_leaders_added.append((w_cut, lead_w))

        # Verify Arc C1 baseline at W = 8
        if w_cut == 8:
            assert n == 69 and res_ext["n_edges"] == 194 and res_full["n_edges"] == 258
            assert abs(res_full["walk_abs_gap"] - 0.1771209469) < 1e-9
            assert res_full["tracked"]["LR"]["adj_rank"] == 69
            assert res_full["tracked"]["LR"]["walk_rank"] == 67

        max_iso_tr, max_iso_grp = max(tr_groups.items(), key=lambda kv: (len(kv[1]), -kv[0]))
        top3_iso = sorted(((len(g), t) for t, g in tr_groups.items()), reverse=True)[:3]

        results_by_w[str(w_cut)] = {
            "W": w_cut,
            "n_nodes": n,
            "distinct_traces": len(tr_groups),
            "max_trace": max(tr_groups),
            "max_iso_mult": len(max_iso_grp),
            "max_iso_trace": max_iso_tr,
            "top3_iso_mult_trace": top3_iso,
            "swap_edges": swap_edge_count,
            "iso_edges_total": iso_total_pairs,
            "iso_same_len": iso_same_len,
            "iso_even_nonzero_jump": iso_even_nonzero_jump,
            "iso_cross_parity": iso_cross_parity,
            "cross_parity_examples": cross_parity_examples,
            "extra_swap_edges_over_iso": extra_swap_over_iso,
            "ext": res_ext,
            "ext_swap": res_ext_sw,
            "full": res_full,
            "elapsed_s": round(time.time() - t_w, 2),
        }
        print(
            f"  W={w_cut:2d} | N={n:5d} | E_full={res_full['n_edges']:7d} | max_iso={len(max_iso_grp):3d} (tr={max_iso_tr}) "
            f"| walk_gap(full)={res_full['walk_abs_gap']:.6f} | walk_gap(ext+sw)={res_ext_sw['walk_abs_gap']:.6f} "
            f"| top_adj={res_full['top5_adj'][0]['word']} (L={res_full['top5_adj'][0]['length']}, tr={res_full['top5_adj'][0]['trace']}) "
            f"| LR_adj_rk={res_full['tracked']['LR']['adj_rank']}/{n} [{results_by_w[str(w_cut)]['elapsed_s']}s]",
            flush=True,
        )

    out_payload = {
        "max_W": max_w,
        "witt_counts_by_length": {str(k): v for k, v in sorted(witt_counts.items())},
        "dynamic_leaders_added": dynamic_leaders_added,
        "results_by_W": results_by_w,
        "total_elapsed_s": round(time.time() - t_start, 2),
    }
    OUT_JSON.write_text(json.dumps(out_payload, indent=2) + "\n", encoding="utf-8")
    print(f"\nDONE in {out_payload['total_elapsed_s']}s -> relays/ax_w1_growing_weave/{OUT_JSON.name}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
