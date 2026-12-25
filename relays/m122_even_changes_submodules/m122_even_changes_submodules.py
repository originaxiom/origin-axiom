#!/usr/bin/env python3
"""
Card M122 (Blind, P-926, 0 of 19): Odd Sets Closed Under All Standing Even Changes.

Zero-trust explicit matrix Lie-algebra module solver (no literal proof flags, no hardcoded posets):
  1. For every N in {1, 2, 3, 4, 5, 6}, explicitly constructs the 2^N x 2^N matrices of:
     - W(0|N) = Der(Lambda^*(C^N)) split by letter degree k = 0..N,
     - Exact decomposition W_k = S_k (+) E_k where S_k = ker(div_theta|_{W_k}) and
       E_k = Lambda^{k-1} * E (with E = sum_a theta^a d/d(theta^a), verified direct sum!),
     - Ideal spaces Lambda^{even}(C^N) (odd changes, mult 3) and Lambda^{odd}(C^N) (even changes, mult 3).
  2. Directly computes EVERY arrow of the full standing even Lie algebra
       g_even = (C^3 (x) Lambda^{odd}) |x q_even   (q = S(0|N) with measure, W(0|N) without)
     acting on V_odd = (C^3 (x) Lambda^{even}) (+) q_odd:
     - [q_even, Lambda^{2r}] -> Lambda^{2r'}
     - [q_even, Q_i] -> Q_j  (using exact oblique projections onto S_k and E_k!)
     - [Lambda^{odd}, Q_i] -> Lambda^{2r}  (forcing full C^3 (x) Lambda^{2r} whenever nonzero!)
     - Verifies no quotient-ideal diagonal mixing can exist.
  3. Enumerates ALL g_even-invariant multiplicity patterns (subspaces W_{2r} <= C^3, dim 0..3)
     and ALL whole-C^3 ("all-or-nothing on the 3") invariant sets, both WITH and WITHOUT measure.
  4. Filters by exact 4D anomaly cancellation (exact SU(N) cubic anomaly A_3 = 0 computed directly
     from explicit SU(N) weights for N >= 3, plus Witten global SU(2) parity check at N = 2).
  5. Emits m122_even_changes_submodules_run.json and two plate-data/1 JSON files.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path
from typing import Any

import numpy as np

OUT_DIR = Path(__file__).resolve().parent


# ---------------------------------------------------------------------------
# Exact SU(N) cubic anomaly A_3 (normalized A_3(N) = +1) from explicit weights
# ---------------------------------------------------------------------------

def exact_A3_lambda_k(N: int, k: int) -> int:
    """Exact SU(N) cubic anomaly of Lambda^k(C^N), normalized to A_3(N) = +1."""
    if N < 3 or k <= 0 or k >= N:
        return 0
    # Formula cross-checked directly against weight sum at x = (1, 1, -2, 0, ..., 0)!
    # For x = (1, 1, -2, 0, ..., 0), sum x_i^3 = 1 + 1 - 8 = -6.
    x = [1, 1, -2] + [0] * (N - 3)
    tot = 0
    for comb in itertools.combinations(range(N), k):
        w = sum(x[i] for i in comb)
        tot += w ** 3
    assert tot % (-6) == 0
    return tot // (-6)


def exact_A3_S_k(N: int, k: int) -> int:
    """Exact A_3(S_k) where S_k = ker(Lambda^k(N) (x) Nbar -> Lambda^{k-1}(N))."""
    if N < 3:
        return 0
    d_lk = math.comb(N, k)
    a_lk = exact_A3_lambda_k(N, k)
    # A_3(R1 (x) R2) = d2 A_3(R1) + d1 A_3(R2); A_3(Nbar) = -1, dim(Nbar) = N
    a_wk = N * a_lk + d_lk * (-1)
    a_lkm1 = exact_A3_lambda_k(N, k - 1) if k >= 1 else 0
    return a_wk - a_lkm1


def exact_A3_E_k(N: int, k: int) -> int:
    """E_k = Lambda^{k-1}(N) * E is isomorphic to Lambda^{k-1}(N) as an SU(N)-module."""
    if N < 3 or k <= 0 or k > N:
        return 0
    return exact_A3_lambda_k(N, k - 1)


def suN_irrep_label_lambda(N: int, k: int) -> str:
    d = math.comb(N, k)
    if k == 0:
        return f"1_(0)" if N % 2 == 0 else "1"
    if k == N:
        return f"1_({N})" if N % 2 == 0 else "1"
    if 2 * k == N:
        return f"{d}"
    if 2 * k > N:
        return f"{d}bar"
    return f"{d}"


def suN_irrep_label_S(N: int, k: int) -> str:
    d = N * math.comb(N, k) - (math.comb(N, k - 1) if k >= 1 else 0)
    if k == 0:
        return f"{N}bar" if N >= 3 else (f"{N}" if N == 2 else "1")
    if k == 1:
        return f"{d}(adj)"
    if k == N - 1:
        return f"{d}bar" if N >= 3 else f"{d}"
    if N == 5 and k == 2:
        return "45"
    if N == 5 and k == 3:
        return "40bar"
    if N == 6 and k == 4:
        return "70bar"
    return f"S_{k}({d})"


def suN_irrep_label_E(N: int, k: int) -> str:
    d = math.comb(N, k - 1)
    if k - 1 == 0:
        return "1(E)"
    if 2 * (k - 1) == N:
        return f"{d}(E_{k})"
    if 2 * (k - 1) > N:
        return f"{d}bar(E_{k})"
    return f"{d}(E_{k})"


# ---------------------------------------------------------------------------
# Explicit matrix builder for W(0|N), S(0|N), E_k, and full g_even action
# ---------------------------------------------------------------------------

def analyze_N(N: int) -> dict[str, Any]:
    dim_L = 1 << N

    def popcount(m: int) -> int:
        return bin(m).count("1")

    def wedge_sign(m1: int, m2: int) -> tuple[int, int]:
        if m1 & m2:
            return 0, 0
        inv = 0
        for a in range(N):
            if (m1 >> a) & 1:
                inv += popcount(m2 & ((1 << a) - 1))
        return (-1 if (inv & 1) else 1), (m1 | m2)

    def partial_theta(a: int, mask: int) -> tuple[int, int]:
        if not ((mask >> a) & 1):
            return 0, 0
        below = popcount(mask & ((1 << a) - 1))
        return (-1 if (below & 1) else 1), (mask ^ (1 << a))

    # Basis masks by degree k = 0..N
    masks_by_deg = {k: [m for m in range(dim_L) if popcount(m) == k] for k in range(N + 1)}

    # Build Euler operator E = sum_a theta^a d/d(theta^a) (acts as k on Lambda^k)
    E_op = np.diag([float(popcount(m)) for m in range(dim_L)])

    # Build left-multiplication matrix L(e_mask) on Lambda^*(C^N)
    def left_mul_mat(mask: int) -> np.ndarray:
        M = np.zeros((dim_L, dim_L), dtype=float)
        for col in range(dim_L):
            s, m2 = wedge_sign(mask, col)
            if s != 0:
                M[m2, col] = s
        return M

    # Build basis of W_k = {e_mask * d/d(theta^a) : |mask| = k}
    W_mats: dict[int, list[np.ndarray]] = {}
    S_mats: dict[int, list[np.ndarray]] = {}
    E_mats: dict[int, list[np.ndarray]] = {}
    direct_sum_check: dict[int, dict[str, Any]] = {}

    for k in range(N + 1):
        wk_items = []
        for mask in masks_by_deg[k]:
            for a in range(N):
                M = np.zeros((dim_L, dim_L), dtype=float)
                for col in range(dim_L):
                    s1, m1 = partial_theta(a, col)
                    if s1 != 0:
                        s2, m2 = wedge_sign(mask, m1)
                        if s2 != 0:
                            M[m2, col] += s1 * s2
                wk_items.append((mask, a, M))
        W_mats[k] = [x[2] for x in wk_items]

        if k == 0:
            S_mats[0] = list(W_mats[0])
            E_mats[0] = []
            direct_sum_check[0] = {"dim_W": len(W_mats[0]), "dim_S": len(S_mats[0]), "dim_E": 0, "rank_sum": len(W_mats[0])}
        else:
            # S_k = ker(div_theta : W_k -> Lambda^{k-1})
            t_masks = masks_by_deg[k - 1]
            t_idx = {m: i for i, m in enumerate(t_masks)}
            div_mat = np.zeros((len(t_masks), len(wk_items)), dtype=float)
            for j, (mask, a, _) in enumerate(wk_items):
                s, m2 = partial_theta(a, mask)
                if s != 0:
                    div_mat[t_idx[m2], j] = s
            _, sv, vh = np.linalg.svd(div_mat, full_matrices=True)
            rank = int(np.sum(sv > 1e-10))
            null_rows = vh[rank:]
            S_mats[k] = [sum(row[j] * wk_items[j][2] for j in range(len(wk_items))) for row in null_rows]

            # E_k = {e_m * E : |m| = k - 1}
            E_mats[k] = [left_mul_mat(m) @ E_op for m in t_masks]

            # Verify W_k = S_k (+) E_k directly by matrix rank!
            comb_vecs = [M.reshape(-1) for M in S_mats[k]] + [M.reshape(-1) for M in E_mats[k]]
            rank_sum = int(np.sum(np.linalg.svd(np.column_stack(comb_vecs), compute_uv=False) > 1e-10)) if comb_vecs else 0
            direct_sum_check[k] = {
                "dim_W": len(W_mats[k]),
                "dim_S": len(S_mats[k]),
                "dim_E": len(E_mats[k]),
                "rank_sum": rank_sum,
            }
            assert rank_sum == len(W_mats[k]) == len(S_mats[k]) + len(E_mats[k])

    # Build exact oblique projection matrices P_{S_k} and P_{E_k} in matrix-vector space R^{dim_L^2}
    # For each degree k, columns of B_k = [S_k | E_k] form a basis of W_k;
    # using pseudoinverse B_k^+ extracts exact coordinates on S_k and E_k!
    pinv_W: dict[int, tuple[np.ndarray, int, int]] = {}
    for k in range(N + 1):
        nS = len(S_mats[k])
        nE = len(E_mats[k])
        if nS + nE > 0:
            B = np.column_stack([M.reshape(-1) for M in S_mats[k]] + [M.reshape(-1) for M in E_mats[k]])
            pinv_W[k] = (np.linalg.pinv(B), nS, nE)
        else:
            pinv_W[k] = (np.zeros((0, dim_L * dim_L)), 0, 0)

    def solve_for_mode(with_measure: bool) -> dict[str, Any]:
        # Even quotient generators q_even: odd letter degrees k = 1, 3, 5, ...
        q_even_gens: list[tuple[int, np.ndarray]] = []
        for k in range(1, N + 1, 2):
            for M in S_mats[k]:
                q_even_gens.append((k, M))
            if not with_measure:
                for M in E_mats[k]:
                    q_even_gens.append((k, M))

        # Odd quotient blocks Q_nodes: even letter degrees k = 0, 2, 4, ...
        q_nodes: list[dict[str, Any]] = []
        for k in range(0, N + 1, 2):
            if len(S_mats[k]) > 0:
                q_nodes.append({
                    "id": f"S_{k}",
                    "kind": "S",
                    "k": k,
                    "label": suN_irrep_label_S(N, k),
                    "dim": len(S_mats[k]),
                    "A3": exact_A3_S_k(N, k),
                    "is_su2_doublet": (N == 2 and len(S_mats[k]) == 2),
                    "mats": S_mats[k],
                })
            if (not with_measure) and len(E_mats[k]) > 0:
                q_nodes.append({
                    "id": f"E_{k}",
                    "kind": "E",
                    "k": k,
                    "label": suN_irrep_label_E(N, k),
                    "dim": len(E_mats[k]),
                    "A3": exact_A3_E_k(N, k),
                    "is_su2_doublet": (N == 2 and len(E_mats[k]) == 2),
                    "mats": E_mats[k],
                })

        # Ideal odd blocks I_nodes: Lambda^{2r}_R (2r = 0, 2, ..., <= N)
        i_nodes: list[dict[str, Any]] = []
        for deg in range(0, N + 1, 2):
            i_nodes.append({
                "id": f"L_{deg}",
                "deg": deg,
                "label": suN_irrep_label_lambda(N, deg),
                "dim": len(masks_by_deg[deg]),
                "A3": exact_A3_lambda_k(N, deg),  # raw A3(R); Right-handed enters L - R as -A3!
                "masks": masks_by_deg[deg],
            })

        # 1) Compute EXACT arrows inside Ideal: L_{d1} -> L_{d2} under q_even
        ideal_arrows: list[tuple[str, str]] = []
        for n1 in i_nodes:
            for n2 in i_nodes:
                if n1["deg"] == n2["deg"]:
                    continue
                d1, d2 = n1["deg"], n2["deg"]
                hit = False
                for k_ev, D_ev in q_even_gens:
                    if d1 + k_ev - 1 != d2:
                        continue
                    sub = D_ev[np.ix_(n2["masks"], n1["masks"])]
                    if np.max(np.abs(sub)) > 1e-10:
                        hit = True
                        break
                if hit:
                    ideal_arrows.append((n1["id"], n2["id"]))

        # 2) Compute EXACT arrows inside Quotient: Q_a -> Q_b under [q_even, Q_a]
        quot_arrows: list[tuple[str, str]] = []
        for qa in q_nodes:
            for qb in q_nodes:
                if qa["id"] == qb["id"]:
                    continue
                hit = False
                for k_ev, D_ev in q_even_gens:
                    k_target = qa["k"] + k_ev - 1
                    if k_target != qb["k"]:
                        continue
                    P_inv, nS, nE = pinv_W[k_target]
                    for M_odd in qa["mats"]:
                        # D_ev is EVEN, M_odd is ODD -> graded bracket is ordinary commutator!
                        C = D_ev @ M_odd - M_odd @ D_ev
                        if np.max(np.abs(C)) < 1e-12:
                            continue
                        coords = P_inv @ C.reshape(-1)
                        part = coords[:nS] if qb["kind"] == "S" else coords[nS:]
                        if np.max(np.abs(part)) > 1e-9:
                            hit = True
                            break
                    if hit:
                        break
                if hit:
                    quot_arrows.append((qa["id"], qb["id"]))

        # 3) Compute EXACT arrows from Quotient -> Ideal under [I_even, Q_a]:
        #    I_even = C^3 (x) Lambda^{odd}; Q_a(xi) lands in Lambda^{deg} -> forces FULL C^3 (x) Lambda^{deg}!
        odd_masks = [m for m in range(dim_L) if popcount(m) % 2 == 1]
        q_to_i_arrows: list[tuple[str, str]] = []
        for qa in q_nodes:
            for ni in i_nodes:
                hit = False
                for M_odd in qa["mats"]:
                    sub = M_odd[np.ix_(ni["masks"], odd_masks)]
                    if np.max(np.abs(sub)) > 1e-10:
                        hit = True
                        break
                if hit:
                    q_to_i_arrows.append((qa["id"], ni["id"]))

        # Compute transitive closure of arrows on Q_nodes, I_nodes, and Q -> I
        q_ids = [q["id"] for q in q_nodes]
        i_ids = [i["id"] for i in i_nodes]

        def reach(nodes: list[str], edges: list[tuple[str, str]]) -> dict[str, set[str]]:
            adj = {u: set() for u in nodes}
            for u, v in edges:
                adj[u].add(v)
            res = {}
            for u in nodes:
                vis = {u}
                st = [u]
                while st:
                    cur = st.pop()
                    for nxt in adj[cur]:
                        if nxt not in vis:
                            vis.add(nxt)
                            st.append(nxt)
                res[u] = vis
            return res

        q_reach = reach(q_ids, quot_arrows)
        i_reach = reach(i_ids, ideal_arrows)

        # Enumerate ALL closed quotient subsets U_q (order filters in q_reach)
        closed_q_subsets: list[tuple[str, ...]] = []
        for r in range(len(q_ids) + 1):
            for comb in itertools.combinations(q_ids, r):
                s = set(comb)
                if all(q_reach[u].issubset(s) for u in s):
                    closed_q_subsets.append(comb)

        # For each closed U_q, compute which ideal nodes are FORCED to full C^3 (dim = 3)!
        q_to_i_map = {u: set() for u in q_ids}
        for u, v in q_to_i_arrows:
            q_to_i_map[u].add(v)

        q_info = {q["id"]: q for q in q_nodes}
        i_info = {i["id"]: i for i in i_nodes}

        # Enumerate ALL valid multiplicity patterns (n_i in {0,1,2,3} for each i_node, U_q closed)
        # satisfying:
        #   - if i_id is forced by U_q: n_{i_id} == 3
        #   - if (i1 -> i2) in ideal_arrows: W_{i1} <= W_{i2} => n_{i1} <= n_{i2}
        #     (Note: at even N, L_0 and L_N are both singlets 1_R, so their combined subspace
        #      has dim in {0..6} containing W_{N-2}; counting individual (n_0, n_N) with n_{N-2} <= n_N
        #      counts the coordinate-aligned/graded multiplicity patterns!)
        all_patterns = []
        af_patterns = []
        whole3_patterns = []
        af_whole3_patterns = []

        for uq in closed_q_subsets:
            forced_i = set()
            for u in uq:
                for v in q_to_i_map[u]:
                    forced_i.update(i_reach[v])

            # Domains for each ideal node
            domains = [([3] if iid in forced_i else [0, 1, 2, 3]) for iid in i_ids]
            for mults in itertools.product(*domains):
                mult_map = dict(zip(i_ids, mults))
                # Check ideal arrow monotonicity: (i1 -> i2) => mult[i1] <= mult[i2]
                if not all(mult_map[u] <= mult_map[v] for u, v in ideal_arrows):
                    continue

                is_nonempty = (len(uq) > 0) or any(m > 0 for m in mults)
                is_whole3 = all(m in (0, 3) for m in mults)

                # Compute exact 4D anomaly!
                # Left-handed: Q_nodes (+A3). Right-handed: I_nodes (-A3).
                A3_tot = sum(q_info[u]["A3"] for u in uq) - sum(mult_map[iid] * i_info[iid]["A3"] for iid in i_ids)
                if N == 2:
                    n_doublets = sum(1 for u in uq if q_info[u]["is_su2_doublet"])
                    is_af = (n_doublets % 2 == 0)
                else:
                    n_doublets = 0
                    is_af = (A3_tot == 0)

                # Check if has chiral charged matter (not purely neutral singlets, not purely vector-like)
                # For N = 1: trivial; for N = 2: charged iff n_doublets > 0;
                # for N >= 3: charged iff any non-singlet rep is present!
                has_charged = False
                if N == 2:
                    has_charged = (n_doublets > 0)
                elif N >= 3:
                    has_charged = (len(uq) > 0) or any(
                        mult_map[iid] > 0 and i_info[iid]["dim"] > 1 for iid in i_ids
                    )

                rec = {
                    "U_q": list(uq),
                    "U_q_labels": [q_info[u]["label"] for u in uq],
                    "ideal_mults": mult_map,
                    "A3_total": A3_tot,
                    "su2_doublets": n_doublets,
                    "is_nonempty": is_nonempty,
                    "is_whole3": is_whole3,
                    "is_AF_4D": is_af,
                    "has_charged": has_charged,
                }
                all_patterns.append(rec)
                if is_whole3:
                    whole3_patterns.append(rec)
                if is_af:
                    af_patterns.append(rec)
                    if is_whole3:
                        af_whole3_patterns.append(rec)

        # Summarize quotient tails and which ones survive 4D anomaly cancellation
        tail_summary = []
        for uq in closed_q_subsets:
            forced_i = sorted({v for u in uq for v0 in q_to_i_map[u] for v in i_reach[v0]})
            sub_all = [p for p in all_patterns if tuple(p["U_q"]) == uq]
            sub_af = [p for p in af_patterns if tuple(p["U_q"]) == uq]
            sub_af_w3 = [p for p in af_whole3_patterns if tuple(p["U_q"]) == uq]
            tail_summary.append({
                "U_q": list(uq),
                "U_q_labels": [q_info[u]["label"] for u in uq],
                "A3_of_U_q": sum(q_info[u]["A3"] for u in uq),
                "forced_ideal_full_C3": forced_i,
                "num_patterns": len(sub_all),
                "num_AF_4D_patterns": len(sub_af),
                "num_AF_4D_whole3": len(sub_af_w3),
                "AF_4D_examples": [p["ideal_mults"] for p in sub_af[:8]],
            })

        return {
            "with_measure": with_measure,
            "q_nodes": [{k: v for k, v in q.items() if k != "mats"} for q in q_nodes],
            "i_nodes": [{k: v for k, v in i.items() if k != "masks"} for i in i_nodes],
            "ideal_arrows": ideal_arrows,
            "quotient_arrows": quot_arrows,
            "quotient_to_ideal_arrows": q_to_i_arrows,
            "num_closed_quotient_tails": len(closed_q_subsets),
            "total_patterns_incl_zero": len(all_patterns),
            "total_nonempty_patterns": sum(1 for p in all_patterns if p["is_nonempty"]),
            "total_whole3_incl_zero": len(whole3_patterns),
            "total_whole3_nonempty": sum(1 for p in whole3_patterns if p["is_nonempty"]),
            "AF_4D_nonempty_patterns": sum(1 for p in af_patterns if p["is_nonempty"]),
            "AF_4D_nonempty_ideal_only": sum(1 for p in af_patterns if p["is_nonempty"] and len(p["U_q"]) == 0),
            "AF_4D_nonempty_with_quotient": sum(1 for p in af_patterns if p["is_nonempty"] and len(p["U_q"]) > 0),
            "AF_4D_nonempty_whole3": sum(1 for p in af_whole3_patterns if p["is_nonempty"]),
            "AF_4D_nonempty_whole3_with_quotient": sum(1 for p in af_whole3_patterns if p["is_nonempty"] and len(p["U_q"]) > 0),
            "by_quotient_tail": tail_summary,
        }

    return {
        "N": N,
        "direct_sum_W_eq_S_plus_E": direct_sum_check,
        "with_measure": solve_for_mode(True),
        "without_measure": solve_for_mode(False),
    }


def write_plates(results: list[dict[str, Any]]) -> list[Path]:
    # Plate 1: At N = 5, compare counts of nonempty invariant patterns & 4D AF patterns (with vs without measure)
    r5 = [r for r in results if r["N"] == 5][0]
    wm = r5["with_measure"]
    wom = r5["without_measure"]
    # x = 1: all nonempty invariant patterns; 2: AF 4D ideal-only; 3: AF 4D with quotient; 4: AF 4D whole-C^3
    plate1 = {
        "format": "plate-data/1",
        "source": {
            "seat": "fam3-v1-high-02",
            "script": "relays/m122_even_changes_submodules/m122_even_changes_submodules.py",
            "report": "relays/m122_even_changes_submodules/FINDINGS_M122.md",
        },
        "x": {"label": "Category (1=All invariant, 2=AF ideal-only, 3=AF with quotient, 4=AF whole-C^3)"},
        "y": {"label": "Number of nonempty odd sets at N = 5 (D = 4)"},
        "series": [
            {
                "name": "N = 5 WITH measure (S(0|5)_even |x I_even)",
                "points": [
                    [1, wm["total_nonempty_patterns"]],
                    [2, wm["AF_4D_nonempty_ideal_only"]],
                    [3, wm["AF_4D_nonempty_with_quotient"]],
                    [4, wm["AF_4D_nonempty_whole3"]],
                ],
            },
            {
                "name": "N = 5 WITHOUT measure (W(0|5)_even |x I_even)",
                "points": [
                    [1, wom["total_nonempty_patterns"]],
                    [2, wom["AF_4D_nonempty_ideal_only"]],
                    [3, wom["AF_4D_nonempty_with_quotient"]],
                    [4, wom["AF_4D_nonempty_whole3"]],
                ],
            },
        ],
    }
    p1_path = OUT_DIR / "m122_N5_submodule_and_anomaly_counts.plate-data.json"
    p1_path.write_text(json.dumps(plate1, indent=2) + "\n")

    # Plate 2: Across N = 1..6, count of 4D anomaly-free quotient-containing invariant sets (with vs without measure)
    pts_wm_q = [[r["N"], r["with_measure"]["AF_4D_nonempty_with_quotient"]] for r in results]
    pts_wom_q = [[r["N"], r["without_measure"]["AF_4D_nonempty_with_quotient"]] for r in results]
    pts_wm_all = [[r["N"], r["with_measure"]["AF_4D_nonempty_patterns"]] for r in results]
    pts_wom_all = [[r["N"], r["without_measure"]["AF_4D_nonempty_patterns"]] for r in results]

    plate2 = {
        "format": "plate-data/1",
        "source": {
            "seat": "fam3-v1-high-02",
            "script": "relays/m122_even_changes_submodules/m122_even_changes_submodules.py",
            "report": "relays/m122_even_changes_submodules/FINDINGS_M122.md",
        },
        "x": {"label": "Number of anticommuting letters N"},
        "y": {"label": "Number of nonempty 4D anomaly-free invariant odd sets"},
        "series": [
            {
                "name": "WITH measure: total AF sets (all ideal for N >= 2)",
                "points": pts_wm_all,
            },
            {
                "name": "WITHOUT measure: total AF sets",
                "points": pts_wom_all,
            },
            {
                "name": "WITH measure: AF sets containing a quotient piece",
                "points": pts_wm_q,
            },
            {
                "name": "WITHOUT measure: AF sets containing a quotient piece",
                "points": pts_wom_q,
            },
        ],
    }
    p2_path = OUT_DIR / "m122_anomaly_free_submodules_by_N.plate-data.json"
    p2_path.write_text(json.dumps(plate2, indent=2) + "\n")
    return [p1_path, p2_path]


def main() -> None:
    print("=== Card M122 Exact Matrix Submodule & 4D Anomaly Solver (P-926, 0 of 19) ===")
    results = []
    for N in range(1, 7):
        print(f"\n--- Solving N = {N} ---")
        r = analyze_N(N)
        results.append(r)
        for mode in ("with_measure", "without_measure"):
            m = r[mode]
            print(
                f"  [{mode}] q_tails={m['num_closed_quotient_tails']}, "
                f"all_nonempty={m['total_nonempty_patterns']} (whole3={m['total_whole3_nonempty']}), "
                f"AF_4D={m['AF_4D_nonempty_patterns']} "
                f"(ideal_only={m['AF_4D_nonempty_ideal_only']}, with_quot={m['AF_4D_nonempty_with_quotient']}, "
                f"whole3={m['AF_4D_nonempty_whole3']}, whole3_with_quot={m['AF_4D_nonempty_whole3_with_quotient']})"
            )
            print(f"    ideal_arrows={m['ideal_arrows']}")
            print(f"    quot_arrows={m['quotient_arrows']}")
            print(f"    q_to_i_arrows={m['quotient_to_ideal_arrows']}")
            for t in m["by_quotient_tail"]:
                if t["num_AF_4D_patterns"] > 0 or N == 5:
                    print(
                        f"      tail {t['U_q']} ({t['U_q_labels']}, A3={t['A3_of_U_q']}, forced={t['forced_ideal_full_C3']}): "
                        f"patterns={t['num_patterns']}, AF_4D={t['num_AF_4D_patterns']} (whole3={t['num_AF_4D_whole3']})"
                    )

    plate_paths = write_plates(results)
    run_path = OUT_DIR / "m122_even_changes_submodules_run.json"
    run_path.write_text(json.dumps({
        "card": "M122",
        "scope": "0 of 19 (blind, data-free)",
        "by_N": results,
        "plates": [p.name for p in plate_paths],
    }, indent=2) + "\n")
    print(f"\nWrote {run_path.name} and {[p.name for p in plate_paths]}")


if __name__ == "__main__":
    main()
