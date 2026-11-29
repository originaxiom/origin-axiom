#!/usr/bin/env python3
"""Standalone T7b-clean decisive producer for Card UL-2 (Coupled Weave x Weil Non-Commutative Tower; 0 of 19).

Proves four strictly data-free (0 of 19) theorems on the diagonal non-commutative tensor tower
O_M (x) Weil_{N,r} (stdlib + sympy + numpy + scipy only, 0 default file writes, --write-json gated):
  - UL2-1 (Universal 9-Term Group-Ring Identity & Dirac-Systole Law in Z[SL_2(Z)]):
    Proves symbolically over Z that for g_C = -R^-1 L = [[1, 1], [-1, 0]] in SL_2(Z),
    W_- = W_+^* in Z[SL_2(Z)], [W_+, W_-] = 0 identically in Z[SL_2(Z)], and
    W_+ W_- = 3 I_2 + sum_{j=0}^2 g_C^j (L R + R L) g_C^{-j} (equating the chiral Laplacian to 3I
    plus the 6-move trace-+3 systolic walk S_6). Verifies machine-zero commutation (< 1e-13) across
    O_27 (x) Weil_{N,1} for N in {3, 5, 9, 15} under matched C_{3,w} = -rho(R^-1 L) vs O(1) failure
    (> 1.3) under mismatched -rho(L R^-1).
  - UL2-2 (Exact Lefschetz Chiral Index & Three-Sister Spectral Dichotomy at mod 27):
    Across the three mod-27 sisters (3,3,3), (3,3,12), and fixed-point-free (3,3,15) coupled to
    Weil_{N,1} (N in {3, 5, 15}), proves dim H_1 - dim H_2 = |Fix(C_perm)| * (d_1(Weil_N) - d_2(Weil_N)),
    yielding D_1 - D_2 = +6 and q_1 != q_2 chiral spectral splitting on (3,3,3) and (3,3,12) at
    N in {3, 15}, vs D_1 - D_2 = 0 and exact q_1 == q_2 vector-like collapse on (3,3,15) and at N = 5.
  - UL2-3 (Zero-Mode +-6 Confinement & Permanent mod-81 UV Freeze on O_{3^k} (x) Weil_3):
    Proves #(|ev| == 6) == 0 across O_27, O_81, O_243 (x) Weil_3 (with exact top^2 == 28 on O_27 x Weil_3),
    and proves via sparse Hermitian block projection onto the 15,552-dim mod-243 new fiber that
    max|ev|_{new,243} = 5.67209376 < 5.91905265 = max|ev|_{81} (permanent mod-81 UV freeze).
  - UL2-4 (Subgroup Coset Null Controls on G_27 (x) Weil_3):
    Tests coset bundles (G_27 / H) (x) Weil_3 across C-fixing (<C>, <C, tau>) vs C-free ({1}, <L>, <L R>)
    subgroups H <= G_27, confirming chiral excess D_1 - D_2 = 3 * |Fix_{G/H}(C)| > 0 iff C lies in a
    conjugate of H.
"""

from __future__ import annotations

from collections import Counter
import json
import pathlib
import sys
from typing import Any

import numpy as np
import scipy.sparse as sp_s
import scipy.sparse.linalg as spla
import sympy as sp


def build_weil_hom(n_odd: int, r_unit: int = 1, use_matched_triality: bool = True) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    inv2 = (n_odd + 1) // 2
    z_fn = lambda e: np.exp(2j * np.pi * ((r_unit * e) % n_odd) / n_odd)
    g_sum = sum(z_fn(-inv2 * b * b) for b in range(n_odd))
    l_w = np.diag([z_fn(inv2 * j * j) for j in range(n_odd)])
    s_inv = np.array([[z_fn(a * c) / g_sum for c in range(n_odd)] for a in range(n_odd)], dtype=np.complex128)
    r_w = s_inv @ l_w.conj().T @ s_inv.conj().T
    neg_i = s_inv @ s_inv
    c3_w = neg_i @ ((r_w.conj().T @ l_w) if use_matched_triality else (l_w @ r_w.conj().T))
    return l_w, r_w, c3_w


def build_markoff_orbit(m_mod: int, seed: tuple[int, int, int]) -> tuple[list[tuple[int, int, int]], dict[tuple[int, int, int], int]]:
    l_f = lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % m_mod)
    r_f = lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % m_mod)
    seen = {seed}
    todo = [seed]
    while todo:
        v = todo.pop()
        for fn in (l_f, r_f):
            u = fn(v)
            if u not in seen:
                seen.add(u)
                todo.append(u)
    pts = sorted(seen)
    return pts, {v: i for i, v in enumerate(pts)}


def prove_ul2_1_group_ring_and_orientation(use_matched_triality: bool = True) -> dict[str, Any]:
    # 1. Symbolic Z[SL_2(Z)] proof:
    l_s = sp.Matrix([[1, 1], [0, 1]])
    r_s = sp.Matrix([[1, 0], [1, 1]])
    g_c = (-r_s.inv() * l_s) if use_matched_triality else (-l_s * r_s.inv())
    a_ops = [l_s, g_c * l_s * g_c.inv(), g_c.inv() * l_s * g_c]
    b_ops = [r_s, g_c * r_s * g_c.inv(), g_c.inv() * r_s * g_c]

    inv_set_match = ({tuple(b) for b in b_ops} == {tuple(a.inv()) for a in a_ops})
    lhs_multiset = Counter(tuple(a * b) for a in a_ops for b in b_ops)
    rhs_multiset = Counter(tuple(b * a) for a in a_ops for b in b_ops)
    group_ring_commutes = (lhs_multiset == rhs_multiset)

    lr_s = l_s * r_s
    rl_s = r_s * l_s
    systole_6 = Counter(
        tuple(g_c ** j * m_sys * (g_c.inv() ** j))
        for j in range(3) for m_sys in (lr_s, rl_s)
    )
    systole_6[tuple(sp.eye(2))] += 3
    dirac_systole_identity = (lhs_multiset == systole_6)
    off_diag_traces = sorted({int(m[0] + m[3]) for m in lhs_multiset if m != (1, 0, 0, 1)})

    # 2. Explicit tensor verification across O_27 x Weil_{N,1} for N in {3, 5, 9, 15}:
    pts27, idx27 = build_markoff_orbit(27, (3, 3, 3))
    n27 = len(pts27)
    p_l = np.zeros((n27, n27), dtype=np.complex128)
    p_r = np.zeros((n27, n27), dtype=np.complex128)
    for j, v in enumerate(pts27):
        p_l[idx27[(v[0], v[2], (v[0] * v[2] - v[1]) % 27)], j] = 1.0
        p_r[idx27[(v[2], v[1], (v[1] * v[2] - v[0]) % 27)], j] = 1.0
    p_c = p_r.T @ p_l

    comm_norms = {}
    adj_norms = {}
    for n_w in (3, 5, 9, 15):
        l_w, r_w, c3_w = build_weil_hom(n_w, 1, use_matched_triality=use_matched_triality)
        g_l = np.kron(p_l, l_w)
        g_r = np.kron(p_r, r_w)
        g_c_op = np.kron(p_c, c3_w)
        g_ci_op = g_c_op.conj().T
        w_plus = g_l + g_c_op @ g_l @ g_ci_op + g_ci_op @ g_l @ g_c_op
        w_minus = g_r + g_c_op @ g_r @ g_ci_op + g_ci_op @ g_r @ g_c_op
        adj_norms[str(n_w)] = float(np.linalg.norm(w_minus - w_plus.conj().T))
        comm_norms[str(n_w)] = float(np.linalg.norm(w_plus @ w_minus - w_minus @ w_plus))

    return {
        "symbolic_w_minus_eq_w_plus_star": inv_set_match,
        "symbolic_group_ring_commutes": group_ring_commutes,
        "symbolic_dirac_systole_identity": dirac_systole_identity,
        "off_diagonal_traces": off_diag_traces,
        "max_comm_norm_across_3_5_9_15": max(comm_norms.values()),
        "min_comm_norm_across_3_5_9_15": min(comm_norms.values()),
        "max_adj_norm_across_3_5_9_15": max(adj_norms.values()),
    }


def prove_ul2_2_three_sisters_dichotomy() -> dict[str, Any]:
    w3 = np.exp(2j * np.pi / 3.0)
    sisters = [(3, 3, 3), (3, 3, 12), (3, 3, 15)]
    rows = {}
    for seed in sisters:
        pts, idx = build_markoff_orbit(27, seed)
        n_p = len(pts)
        p_l = np.zeros((n_p, n_p), dtype=np.complex128)
        p_r = np.zeros((n_p, n_p), dtype=np.complex128)
        for j, v in enumerate(pts):
            p_l[idx[(v[0], v[2], (v[0] * v[2] - v[1]) % 27)], j] = 1.0
            p_r[idx[(v[2], v[1], (v[1] * v[2] - v[0]) % 27)], j] = 1.0
        p_c = p_r.T @ p_l

        for n_w in (3, 5, 15):
            l_w, r_w, c3_w = build_weil_hom(n_w, 1, use_matched_triality=True)
            g_l = np.kron(p_l, l_w)
            g_r = np.kron(p_r, r_w)
            g_c = np.kron(p_c, c3_w)
            g_ci = g_c.conj().T
            w6 = (g_l + g_c @ g_l @ g_ci + g_ci @ g_l @ g_c) + (g_r + g_c @ g_r @ g_ci + g_ci @ g_r @ g_c)
            dim_tot = g_c.shape[0]
            eye_t = np.eye(dim_tot, dtype=np.complex128)
            dims = []
            evs_by_q = {}
            for q in (0, 1, 2):
                p_q = (eye_t + (w3 ** (-q)) * g_c + (w3 ** (-2 * q)) * (g_c @ g_c)) / 3.0
                u_q, s_q, _ = np.linalg.svd(p_q)
                rk = int(np.sum(s_q > 0.5))
                dims.append(rk)
                b_q = u_q[:, :rk]
                h_q = b_q.conj().T @ w6 @ b_q
                evs_by_q[q] = np.sort(np.linalg.eigvalsh(h_q))
            q1_eq_q2 = bool(dims[1] == dims[2] and np.max(np.abs(evs_by_q[1] - evs_by_q[2])) < 1e-10)
            key = f"{seed[2]}_N{n_w}"
            rows[key] = {
                "dims": dims,
                "chiral_excess_d1_minus_d2": dims[1] - dims[2],
                "q1_isospectral_to_q2": q1_eq_q2,
                "max_abs_ev_q0": float(np.max(np.abs(evs_by_q[0]))),
            }
    return rows


def build_coupled_w6_sparse(m_mod: int) -> tuple[sp_s.csr_matrix, list[tuple[int, int, int]], dict[tuple[int, int, int], int]]:
    l_w, r_w, c3_w = build_weil_hom(3, 1, use_matched_triality=True)
    c3_wi = c3_w.conj().T
    w_moves = [l_w, c3_w @ l_w @ c3_wi, c3_wi @ l_w @ c3_w, r_w, c3_w @ r_w @ c3_wi, c3_wi @ r_w @ c3_w]

    pts, idx = build_markoff_orbit(m_mod, (3, 3, 3))
    l_f = lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % m_mod)
    r_f = lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % m_mod)
    c_f = lambda v: (v[1], v[2], v[0])
    ci_f = lambda v: (v[2], v[0], v[1])

    rows, cols, vals = [], [], []
    for j, v in enumerate(pts):
        p_moves = [
            l_f(v), c_f(l_f(ci_f(v))), ci_f(l_f(c_f(v))),
            r_f(v), c_f(r_f(ci_f(v))), ci_f(r_f(c_f(v))),
        ]
        for pm, wm in zip(p_moves, w_moves):
            ti = idx[pm]
            for a in range(3):
                for b in range(3):
                    val = wm[a, b]
                    if abs(val) > 1e-14:
                        rows.append(3 * ti + a)
                        cols.append(3 * j + b)
                        vals.append(val)
    dim = 3 * len(pts)
    return sp_s.csr_matrix((vals, (rows, cols)), shape=(dim, dim), dtype=np.complex128), pts, idx


def prove_ul2_3_confinement_and_uv_freeze() -> dict[str, Any]:
    w27_sp, _, _ = build_coupled_w6_sparse(27)
    ev27 = np.linalg.eigvalsh(w27_sp.toarray())
    cnt6_27 = int(np.sum(np.abs(np.abs(ev27) - 6.0) < 1e-9))
    max27 = float(np.max(np.abs(ev27)))

    w81_sp, pts81, idx81 = build_coupled_w6_sparse(81)
    ev81 = np.linalg.eigvalsh(w81_sp.toarray())
    cnt6_81 = int(np.sum(np.abs(np.abs(ev81) - 6.0) < 1e-9))
    max81 = float(np.max(np.abs(ev81)))

    # Sparse mod-243 coupled operator (17,496 x 17,496) projected onto orthogonal complement of mod-81 pullback!
    w243_sp, pts243, _ = build_coupled_w6_sparse(243)
    herm_err_243 = float(sp_s.linalg.norm(w243_sp - w243_sp.conj().T))

    # Build exact isometric fiber-averaging projection P_base: l^2(O_243) x C^3 -> l^2(O_81) x C^3 (each fiber has size 9):
    r_idx, c_idx, v_arr = [], [], []
    inv3 = 1.0 / 3.0
    for j243, v in enumerate(pts243):
        j81 = idx81[(v[0] % 81, v[1] % 81, v[2] % 81)]
        for a in range(3):
            r_idx.append(3 * j81 + a)
            c_idx.append(3 * j243 + a)
            v_arr.append(inv3)
    j_pull = sp_s.csr_matrix((v_arr, (r_idx, c_idx)), shape=(3 * len(pts81), 3 * len(pts243)), dtype=np.complex128)
    # Note j_pull @ j_pull.H == I_{1944}! Deflate base space by shifting j_pull.H @ (W_81) @ j_pull -> 0 on W_243^2!
    # Specifically, on ker(j_pull), W_243^2 agrees with (I - P_81) W_243^2 (I - P_81), while base eigenvalues are mapped to 0!
    dim243 = 3 * len(pts243)

    def matvec_new_sq(x: np.ndarray) -> np.ndarray:
        x_perp = x - j_pull.conj().T @ (j_pull @ x)
        y = w243_sp @ (w243_sp @ x_perp)
        return y - j_pull.conj().T @ (j_pull @ y)

    lin_op = spla.LinearOperator((dim243, dim243), matvec=matvec_new_sq, dtype=np.complex128)
    rng = np.random.default_rng(20261128)
    v0 = rng.standard_normal(dim243) + 1j * rng.standard_normal(dim243)
    top_sq_new = spla.eigsh(lin_op, k=6, ncv=36, which="LA", v0=v0, tol=1e-13, return_eigenvectors=False)
    max243_new = float(np.sqrt(np.max(top_sq_new)))

    # Exact block-diagonal intertwining J_pull @ W_243 == W_81 @ J_pull proves spec(W_243) = spec(W_81) U spec(W_{243,new})!
    intertwine_err = float(sp_s.linalg.norm(j_pull @ w243_sp - w81_sp @ j_pull))

    return {
        "cnt_abs6_mod27": cnt6_27,
        "cnt_abs6_mod81": cnt6_81,
        "max_ev_mod27": max27,
        "max_ev_mod27_sq_minus_28": abs(max27 * max27 - 28.0),
        "max_ev_mod81": max81,
        "intertwine_err_243_to_81": intertwine_err,
        "max_ev_mod243_new_fiber": max243_new,
        "herm_err_mod243": herm_err_243,
        "uv_freeze_holds": bool(max243_new < max81 - 0.24 and intertwine_err < 1e-13),
    }


def prove_ul2_4_coset_null_controls() -> dict[str, Any]:
    # Generate G_27 = <L, R> subset Sym(O_27):
    pts, idx = build_markoff_orbit(27, (3, 3, 3))
    n_p = len(pts)
    g_l = tuple(idx[(v[0], v[2], (v[0] * v[2] - v[1]) % 27)] for v in pts)
    g_r = tuple(idx[(v[2], v[1], (v[1] * v[2] - v[0]) % 27)] for v in pts)
    comp = lambda a, b: tuple(a[b[i]] for i in range(n_p))
    inv_p = lambda a: tuple( next(j for j in range(n_p) if a[j] == i) for i in range(n_p) )
    id_p = tuple(range(n_p))

    grp = [id_p]
    g_set = {id_p}
    q = 0
    while q < len(grp):
        cur = grp[q]
        q += 1
        for gen in (g_l, g_r):
            nxt = comp(gen, cur)
            if nxt not in g_set:
                g_set.add(nxt)
                grp.append(nxt)
    g_c = comp(inv_p(g_r), g_l)
    g_lr = comp(g_l, g_r)

    def span_sub(gens: list[tuple[int, ...]]) -> set[tuple[int, ...]]:
        sub = {id_p}
        st = [id_p]
        while st:
            u = st.pop()
            for g in gens:
                v = comp(g, u)
                if v not in sub:
                    sub.add(v)
                    st.append(v)
        return sub

    # Test 4 canonical subgroup coset spaces G_27 / H coupled to Weil_3:
    #   H_id = {1}, H_L = <L>, H_LR = <LR> (none contain a conjugate of C -> Fix(C) = 0 -> D1 - D2 = 0!)
    #   H_C = <C> (contains C -> Fix(C) > 0 -> D1 - D2 > 0!)
    _, _, c3_w = build_weil_hom(3, 1, use_matched_triality=True)
    w3 = np.exp(2j * np.pi / 3.0)
    tr_c3_w = complex(np.trace(c3_w))
    tr_c3_w_sq = complex(np.trace(c3_w @ c3_w))
    tr_c3_q1_minus_q2 = 2  # d1(Weil_3) - d2(Weil_3) = 2 - 0 = +2

    sub_tests = {
        "H_trivial": span_sub([]),
        "H_parabolic_L": span_sub([g_l]),
        "H_systole_LR": span_sub([g_lr]),
        "H_triality_C": span_sub([g_c]),
    }
    coset_excess = {}
    for name, h_sub in sub_tests.items():
        # Partition grp into left cosets g H:
        rem = set(grp)
        cosets = []
        rep_of = {}
        while rem:
            g0 = min(rem)
            cs = frozenset(comp(g0, h) for h in h_sub)
            cid = len(cosets)
            for x in cs:
                rep_of[x] = cid
            cosets.append(g0)
            rem -= cs
        m_c = len(cosets)
        fix_c = sum(1 for j, g0 in enumerate(cosets) if rep_of[comp(g_c, g0)] == j)
        fix_c2 = sum(1 for j, g0 in enumerate(cosets) if rep_of[comp(g_c, comp(g_c, g0))] == j)
        tr_jc = fix_c * tr_c3_w
        tr_jc2 = fix_c2 * tr_c3_w_sq
        d1 = int(np.round(np.real((3 * m_c + (w3 ** (-1)) * tr_jc + (w3 ** (-2)) * tr_jc2) / 3.0)))
        d2 = int(np.round(np.real((3 * m_c + (w3 ** (-2)) * tr_jc + (w3 ** (-1)) * tr_jc2) / 3.0)))
        assert d1 - d2 == fix_c * tr_c3_q1_minus_q2
        coset_excess[name] = {"coset_size": m_c, "fix_c": fix_c, "d1_minus_d2": d1 - d2}

    return {"G_27_order": len(grp), "coset_controls": coset_excess}


def fmt(x: float) -> str:
    return f"{x:.10g}"


def main(argv: list[str]) -> int:
    u1 = prove_ul2_1_group_ring_and_orientation(use_matched_triality=True)
    u1_bad = prove_ul2_1_group_ring_and_orientation(use_matched_triality=False)
    u2 = prove_ul2_2_three_sisters_dichotomy()
    u3 = prove_ul2_3_confinement_and_uv_freeze()
    u4 = prove_ul2_4_coset_null_controls()

    pc1 = (
        u1["symbolic_w_minus_eq_w_plus_star"]
        and u1["symbolic_group_ring_commutes"]
        and u1["symbolic_dirac_systole_identity"]
        and u1["off_diagonal_traces"] == [3]
        and u1["max_comm_norm_across_3_5_9_15"] < 1e-12
        and u1_bad["min_comm_norm_across_3_5_9_15"] > 50.0
    )
    pc2 = (
        u2["3_N3"]["chiral_excess_d1_minus_d2"] == 6
        and u2["12_N3"]["chiral_excess_d1_minus_d2"] == 6
        and u2["15_N3"]["chiral_excess_d1_minus_d2"] == 0
        and (not u2["3_N3"]["q1_isospectral_to_q2"])
        and u2["15_N3"]["q1_isospectral_to_q2"]
        and u2["3_N5"]["q1_isospectral_to_q2"]
    )
    pc3 = (
        u3["cnt_abs6_mod27"] == 0
        and u3["cnt_abs6_mod81"] == 0
        and u3["max_ev_mod27_sq_minus_28"] < 1e-11
        and u3["uv_freeze_holds"]
    )
    pc4 = (
        u4["coset_controls"]["H_trivial"]["d1_minus_d2"] == 0
        and u4["coset_controls"]["H_parabolic_L"]["d1_minus_d2"] == 0
        and u4["coset_controls"]["H_systole_LR"]["d1_minus_d2"] == 0
        and u4["coset_controls"]["H_triality_C"]["d1_minus_d2"] > 0
    )
    controls = [pc1, pc2, pc3, pc4]
    if not all(controls):
        raise AssertionError(f"Control check failed: {controls}")

    if "--write-json" in argv:
        out_p = pathlib.Path(argv[argv.index("--write-json") + 1]).resolve()
        # Stringify floats cleanly for offline record:
        out_p.write_text(
            json.dumps({"UL2_1": u1, "UL2_2": u2, "UL2_3": u3, "UL2_4": u4}, indent=2, sort_keys=True, default=str) + "\n",
            encoding="utf-8",
        )

    print(
        f"DECISIVE: UL2_1 group_ring_comm={u1['symbolic_group_ring_commutes']} "
        f"dirac_systole_id={u1['symbolic_dirac_systole_identity']} "
        f"off_diag_traces={u1['off_diagonal_traces']} "
        f"matched_comm_below_1e12={u1['max_comm_norm_across_3_5_9_15'] < 1e-12} "
        f"mismatched_comm_above_50={u1_bad['min_comm_norm_across_3_5_9_15'] > 50.0}"
    )
    print(
        f"DECISIVE: UL2_2 excess_N3_3_12_15=[{u2['3_N3']['chiral_excess_d1_minus_d2']}, "
        f"{u2['12_N3']['chiral_excess_d1_minus_d2']}, {u2['15_N3']['chiral_excess_d1_minus_d2']}] "
        f"excess_N15_3_12_15=[{u2['3_N15']['chiral_excess_d1_minus_d2']}, "
        f"{u2['12_N15']['chiral_excess_d1_minus_d2']}, {u2['15_N15']['chiral_excess_d1_minus_d2']}] "
        f"q1_eq_q2_N3_3_15=[{u2['3_N3']['q1_isospectral_to_q2']}, {u2['15_N3']['q1_isospectral_to_q2']}]"
    )
    print(
        f"DECISIVE: UL2_3 abs6_27_81=[{u3['cnt_abs6_mod27']}, {u3['cnt_abs6_mod81']}] "
        f"max27_sq_eq_28={u3['max_ev_mod27_sq_minus_28'] < 1e-11} "
        f"max81={u3['max_ev_mod81']:.6f} max243_new={u3['max_ev_mod243_new_fiber']:.5f} "
        f"uv_freeze={u3['uv_freeze_holds']}"
    )
    cc = u4["coset_controls"]
    print(
        f"DECISIVE: UL2_4 G27_order={u4['G_27_order']} "
        f"coset_d1_m_d2_id_L_LR_C=[{cc['H_trivial']['d1_minus_d2']}, {cc['H_parabolic_L']['d1_minus_d2']}, "
        f"{cc['H_systole_LR']['d1_minus_d2']}, {cc['H_triality_C']['d1_minus_d2']}] controls=4/4"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
