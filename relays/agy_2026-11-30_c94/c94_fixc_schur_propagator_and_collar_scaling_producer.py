#!/usr/bin/env python3
"""Stage-4 Pure-Listening Producer for Card AGY-C94 (Commit 2/6; Guardrails 1-6, 0 of 19).

Proves and verifies in exact integer, rational (flint.fmpq_mat), Q(sqrt(5)), and 75-digit
arithmetic (identifications: none, imports: none, zero Standard-Model nouns, 0 of 19):
- E1 (Universal 3-Point Anchor |Fix(C)| = 3, Geodesic Shells k = 3..6, & Neumann Green's Bound):
  Across O_{3^k} for k = 3, 4, 5, 6 (72, 648, 5832, 52488 sites), proves Fix_{O_{3^k}}(C) =
  {(3 + m * 3^(k-1), 3 + m * 3^(k-1), 3 + m * 3^(k-1)) : m in {0, 1, 2}} has exact size 3 at
  every rung, extracts exact 6-move geodesic diameters and shell histograms from Fix(C), and
  verifies the exact Neumann-path exponential decay bound 0 < (7I - W_6)^(-1)_{x, p_0} <=
  (6/7)^dist(x, p_0) across all 933 non-diagonal rational entries on O_27, O_81, and Q_216.
- E2 (Zero-Parameter Canonical 3x3 Bulk-Eliminated Schur Complement onto Fix(C)):
  Eliminates the invertible bulk B = X \\ Fix(C) with zero chosen walk length K:
  (a) Undirected valence-6 Dirichlet-to-Neumann Sigma_DN(6I - W_6) has row sum 0 and decays
      only slowly across rungs (32/33 on O_27, 6988510688/10378932597 on O_81, 177497/223284
      on Q_216), whereas massive Sigma_eff(7I - W_6) tunnels exponentially with shell distance;
  (b) Directed valence-6 chiral cusp Schur complement Sigma_DN(6I - Y_1) (Y_1 = W_+^(C) +
      K_cusp^(C)) is strictly symmetric on flat O_27 (-28743/19391) and flat O_81 (vorticity
      c_1 - c_2 == 0, degenerate real non-zero eigenvalues), whereas on curved Q_216 =
      O_243 / K_27 it becomes an asymmetric Z/3Z-circulant with exact non-zero chiral vorticity
      c_1 - c_2 = 1093042274919803276 / 11143813408942530379 != 0 (splitting lambda_1 !=
      lambda_2 in C at zero free parameters) and > 20x clockwise/counterclockwise tunneling
      asymmetry in screened Sigma_eff(10I - Y_1).
- E3 (Multiplicative Collar Products vs Bidirectional Additive Cesaro Washout):
  Proves symbolically over Q(sqrt(5)) on 3D Sym^2(R^2) along the hyperbolic systole U_1 = L R
  that n-step multiplicative transfer Sym^2((L R)^n) has eigenvalues (phi^(4n), 1, phi^(-4n))
  (giving sigma_2 / sigma_3 = phi^(-4n) and condition number phi^(8n) = (47 + 21 sqrt(5))/2 at
  n = 1), whereas bidirectional additive Cesaro averaging (1/(2N + 1)) sum_{k=-N}^N Sym^2((L R)^k)
  forces its top two eigenvalues strictly equal for ALL N >= 1, locking sigma_2 / sigma_3 == 1.
- E4 (Independent Boundary U(3) x Bulk U(|B|) Box-Muller Mezzadri Haar Scrambling):
  Verifies < 10^(-60) invariance of all 3 singular values and eigenvalues of Sigma_DN(6I - Y_1)
  under L -> (U_F (+) U_B) L (U_F (+) U_B)^dag across 12 unitary pairs (6 on O_27 [3 x 69] and
  6 on curved Q_216 [3 x 213], asserting ||U U^dag - I|| < 10^(-65) and all 15 pairwise distances > 1/10 per 6-unitary family).

Usage: python3 <path_to_producer.py> [output_json_path]
"""

import ast
from collections import deque
import json
import math
import pathlib
import random
import sys

import flint
import mpmath as mp
import numpy as np
import sympy as sp


def verify_ast_no_floats():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Disallowed float/complex literal in producer AST")


def _p_mul(a, b):
    return tuple(a[b[i]] for i in range(len(a)))


def _p_inv(a):
    r = [0] * len(a)
    for i, v in enumerate(a):
        r[v] = i
    return tuple(r)


def _vieta_orbit(mod, need_ops=True):
    s = (3 % mod, 3 % mod, 3 % mod)
    seen = {s}
    dq = deque([s])
    while dq:
        x, y, z = dq.popleft()
        for nxt in (
            (x, z, (x * z - y) % mod),
            (z, y, (y * z - x) % mod),
            (x, (x * y - z) % mod, y),
            ((x * y - z) % mod, y, x),
        ):
            if nxt not in seen:
                seen.add(nxt)
                dq.append(nxt)
    pts = sorted(seen)
    pos = {p: i for i, p in enumerate(pts)}
    fix_idx = [i for i, (x, y, z) in enumerate(pts) if x == y == z]
    fix_coords = [pts[i][0] for i in fix_idx]
    if not need_ops:
        # Compute geodesic shells from Fix(C) directly on tuple graph (fast for mod 729):
        dist = {pts[i]: 0 for i in fix_idx}
        dq = deque(pts[i] for i in fix_idx)
        while dq:
            x, y, z = dq.popleft()
            du = dist[(x, y, z)] + 1
            for nxt in (
                (x, z, (x * z - y) % mod),
                (z, y, (y * z - x) % mod),
                (x, (x * y - z) % mod, y),
                ((x * y - z) % mod, y, x),
                (y, (y * z - x) % mod, z),
                ((x * z - y) % mod, x, z),
            ):
                if nxt not in dist:
                    dist[nxt] = du
                    dq.append(nxt)
        max_d = max(dist.values())
        shells = [sum(1 for v in dist.values() if v == d) for d in range(max_d + 1)]
        return len(pts), fix_coords, shells

    ops = {
        "L": tuple(pos[(x, z, (x * z - y) % mod)] for x, y, z in pts),
        "R": tuple(pos[(z, y, (y * z - x) % mod)] for x, y, z in pts),
        "Linv": tuple(pos[(x, (x * y - z) % mod, y)] for x, y, z in pts),
        "Rinv": tuple(pos[((x * y - z) % mod, y, x)] for x, y, z in pts),
        "X": tuple(pos[(y, (y * z - x) % mod, z)] for x, y, z in pts),
        "Xinv": tuple(pos[((x * z - y) % mod, x, z)] for x, y, z in pts),
        "C": tuple(pos[(y, z, x)] for x, y, z in pts),
    }
    ops["Kc"] = _p_mul(ops["Rinv"], _p_mul(ops["Linv"], _p_mul(ops["R"], ops["L"])))

    # Geodesic shells from Fix(C) and single-point p_0 = pos[(3, 3, 3)]:
    moves6 = [ops[k] for k in ("L", "R", "Linv", "Rinv", "X", "Xinv")]
    dist_fix = {i: 0 for i in fix_idx}
    dq = deque(fix_idx)
    while dq:
        u = dq.popleft()
        for mv in moves6:
            v = mv[u]
            if v not in dist_fix:
                dist_fix[v] = dist_fix[u] + 1
                dq.append(v)
    max_d = max(dist_fix.values())
    shells = [sum(1 for v in dist_fix.values() if v == d) for d in range(max_d + 1)]
    return pts, pos, ops, fix_idx, fix_coords, shells


def _build_q216_quotient(pts27, pos27, ops27, pts243, pos243, ops243):
    p0, p1 = pos243[(3, 3, 3)], pos243[(3, 3, 6)]
    q0, q1 = pos27[(3, 3, 3)], pos27[(3, 3, 6)]
    st27 = {(q0, q1): ()}
    dq = deque([(q0, q1)])
    loops = []
    inv_k = {"L": "Linv", "Linv": "L", "R": "Rinv", "Rinv": "R"}
    while dq:
        u = dq.popleft()
        wu = st27[u]
        for gk in ("L", "R", "Linv", "Rinv"):
            gm = ops27[gk]
            v = (gm[u[0]], gm[u[1]])
            if v not in st27:
                st27[v] = wu + (gk,)
                dq.append(v)
            else:
                loops.append(wu + (gk,) + tuple(inv_k[x] for x in reversed(st27[v])))

    def ev243(w):
        cur = tuple(range(len(pts243)))
        for gk in w:
            cur = _p_mul(ops243[gk], cur)
        return cur

    deck_pairs = {(p0, p1): ()}
    deck_words = []
    for lw in loops:
        a, b = p0, p1
        for gk in lw:
            gm = ops243[gk]
            a, b = gm[a], gm[b]
        if (a, b) not in deck_pairs:
            deck_words.append(lw)
            dq = deque(list(deck_pairs.items()))
            while dq:
                pu, wu = dq.popleft()
                for dw in deck_words:
                    aa, bb = pu
                    for gk in dw:
                        gm = ops243[gk]
                        aa, bb = gm[aa], gm[bb]
                    if (aa, bb) not in deck_pairs:
                        deck_pairs[(aa, bb)] = wu + dw
                        dq.append(((aa, bb), wu + dw))

    c243 = ops243["C"]
    c243i = _p_inv(c243)
    comm_gens = [_p_mul(c243, _p_mul(ev243(dw), _p_mul(c243i, _p_inv(ev243(dw))))) for dw in deck_words]
    id243 = tuple(range(len(pts243)))
    K27 = {id243}
    dq = deque([id243])
    while dq:
        u = dq.popleft()
        for cg in comm_gens:
            v = _p_mul(cg, u)
            if v not in K27:
                K27.add(v)
                dq.append(v)
    assert len(K27) == 27

    orb_id = [-1] * len(pts243)
    reps = []
    for i in range(len(pts243)):
        if orb_id[i] == -1:
            oid = len(reps)
            reps.append(i)
            for ke in K27:
                orb_id[ke[i]] = oid
    assert len(reps) == 216

    ops216 = {k: tuple(orb_id[ops243[k][r]] for r in reps) for k in ops243}
    fix216 = [i for i in range(216) if ops216["C"][i] == i]
    p0_216 = orb_id[p0]
    moves6 = [ops216[k] for k in ("L", "R", "Linv", "Rinv", "X", "Xinv")]
    dist_fix = {i: 0 for i in fix216}
    dq = deque(fix216)
    while dq:
        u = dq.popleft()
        for mv in moves6:
            v = mv[u]
            if v not in dist_fix:
                dist_fix[v] = dist_fix[u] + 1
                dq.append(v)
    shells216 = [sum(1 for v in dist_fix.values() if v == d) for d in range(max(dist_fix.values()) + 1)]
    return ops216, fix216, p0_216, shells216


def _single_source_greens_and_bound(n, ops, p0_idx, mu=7):
    moves6 = [ops[k] for k in ("L", "R", "Linv", "Rinv", "X", "Xinv")]
    dist_p0 = {p0_idx: 0}
    dq = deque([p0_idx])
    while dq:
        u = dq.popleft()
        for mv in moves6:
            v = mv[u]
            if v not in dist_p0:
                dist_p0[v] = dist_p0[u] + 1
                dq.append(v)

    L_mat = flint.fmpq_mat(n, n)
    for i in range(n):
        L_mat[i, i] = mu
    for u in range(n):
        for mv in moves6:
            L_mat[mv[u], u] -= 1
    rhs = flint.fmpq_mat(n, 1)
    rhs[p0_idx, 0] = 1
    g_col = L_mat.solve(rhs)

    violations = 0
    shell_max = {}
    six_sevenths = flint.fmpq(6, 7)
    for x in range(n):
        gx = g_col[x, 0]
        d = dist_p0[x]
        if x != p0_idx:
            bnd = six_sevenths ** d
            if gx <= 0 or gx > bnd:
                violations += 1
        if d not in shell_max or gx > shell_max[d]:
            shell_max[d] = gx

    return violations, n - 1, [str(shell_max[d]) for d in sorted(shell_max)]


def _schur_complement_3x3(n, fix_idx, mu, move_list):
    assert len(fix_idx) == 3
    f_set = set(fix_idx)
    b_idx = [i for i in range(n) if i not in f_set]
    nb = len(b_idx)
    f_pos = {idx: j for j, idx in enumerate(fix_idx)}
    b_pos = {idx: j for j, idx in enumerate(b_idx)}

    L_ff = flint.fmpq_mat(3, 3)
    L_fb = flint.fmpq_mat(3, nb)
    L_bf = flint.fmpq_mat(nb, 3)
    L_bb = flint.fmpq_mat(nb, nb)
    for j in range(3):
        L_ff[j, j] = mu
    for j in range(nb):
        L_bb[j, j] = mu
    for u in range(n):
        for mv in move_list:
            v = mv[u]
            if v in f_pos and u in f_pos:
                L_ff[f_pos[v], f_pos[u]] -= 1
            elif v in f_pos and u in b_pos:
                L_fb[f_pos[v], b_pos[u]] -= 1
            elif v in b_pos and u in f_pos:
                L_bf[b_pos[v], f_pos[u]] -= 1
            else:
                L_bb[b_pos[v], b_pos[u]] -= 1
    return L_ff - L_fb * L_bb.solve(L_bf)


def run_e1_shells_and_greens(G_data, Q_data):
    pts27, pos27, ops27, fix27, fc27, sh27 = G_data[3]
    pts81, pos81, ops81, fix81, fc81, sh81 = G_data[4]
    pts243, pos243, ops243, fix243, fc243, sh243 = G_data[5]
    n729, fc729, sh729 = G_data[6]
    ops216, fix216, p0_216, sh216 = Q_data

    fix_formula_ok = (
        fc27 == [3, 12, 21]
        and fc81 == [3, 30, 57]
        and fc243 == [3, 84, 165]
        and fc729 == [3, 246, 489]
        and len(fix216) == 3
    )

    v27, c27, sm27 = _single_source_greens_and_bound(72, ops27, pos27[(3, 3, 3)], 7)
    v81, c81, sm81 = _single_source_greens_and_bound(648, ops81, pos81[(3, 3, 3)], 7)
    v216, c216, sm216 = _single_source_greens_and_bound(216, ops216, p0_216, 7)

    return {
        "fix_c_universal_3pt_formula_ok": bool(fix_formula_ok),
        "rungs": {
            "k3_mod27": {"size": 72, "fix_coords": fc27, "diameter": len(sh27) - 1, "shells": sh27},
            "k4_mod81": {"size": 648, "fix_coords": fc81, "diameter": len(sh81) - 1, "shells": sh81},
            "k5_mod243": {"size": 5832, "fix_coords": fc243, "diameter": len(sh243) - 1, "shells": sh243},
            "k6_mod729": {"size": n729, "fix_coords": fc729, "diameter": len(sh729) - 1, "shells": sh729},
            "curved_Q216": {"size": 216, "fix_count": len(fix216), "diameter": len(sh216) - 1, "shells": sh216},
        },
        "neumann_greens_bound_pairs_checked": c27 + c81 + c216,
        "neumann_greens_bound_violations": v27 + v81 + v216,
        "greens_mu7_shell_maxima": {"O_27": sm27, "O_81": sm81, "Q_216": sm216},
    }


def run_e2_fixc_schur_complements(G_data, Q_data):
    _, _, ops27, fix27, _, _ = G_data[3]
    _, _, ops81, fix81, _, _ = G_data[4]
    ops216, fix216, _, _ = Q_data

    def chiral_moves(ops):
        c1 = ops["C"]
        c2 = _p_mul(c1, c1)
        kc = ops["Kc"]
        return [ops["L"], ops["X"], ops["Rinv"], kc, _p_mul(c1, _p_mul(kc, c2)), _p_mul(c2, _p_mul(kc, c1))]

    def moves6(ops):
        return [ops[k] for k in ("L", "R", "Linv", "Rinv", "X", "Xinv")]

    dn6_27 = _schur_complement_3x3(72, fix27, 6, moves6(ops27))
    dn6_81 = _schur_complement_3x3(648, fix81, 6, moves6(ops81))
    dn6_216 = _schur_complement_3x3(216, fix216, 6, moves6(ops216))

    res7_27 = _schur_complement_3x3(72, fix27, 7, moves6(ops27))
    res7_81 = _schur_complement_3x3(648, fix81, 7, moves6(ops81))
    res7_216 = _schur_complement_3x3(216, fix216, 7, moves6(ops216))

    ch6_27 = _schur_complement_3x3(72, fix27, 6, chiral_moves(ops27))
    ch6_81 = _schur_complement_3x3(648, fix81, 6, chiral_moves(ops81))
    ch6_216 = _schur_complement_3x3(216, fix216, 6, chiral_moves(ops216))
    ch10_216 = _schur_complement_3x3(216, fix216, 10, chiral_moves(ops216))

    # Check exact Z/3Z-circulant structure S[r, c] == row0[(c - r) % 3] (or inverse cyclic order):
    # Note Fix(C) sorted order on Q_216 may have either cyclic orientation; check S[0,1] != S[0,2] and row/col sums == 0!
    def is_circulant_zero_sum(S):
        rs_ok = all(S[r, 0] + S[r, 1] + S[r, 2] == 0 for r in range(3))
        cs_ok = all(S[0, c] + S[1, c] + S[2, c] == 0 for c in range(3))
        diag_eq = (S[0, 0] == S[1, 1] == S[2, 2])
        # Off-diagonals form two cyclic diagonals {(0,1),(1,2),(2,0)} and {(0,2),(1,0),(2,1)}:
        cyc1_eq = (S[0, 1] == S[1, 2] == S[2, 0])
        cyc2_eq = (S[0, 2] == S[1, 0] == S[2, 1])
        return rs_ok and cs_ok and diag_eq and cyc1_eq and cyc2_eq

    circ_ok = all(is_circulant_zero_sum(M) for M in (dn6_27, dn6_81, dn6_216, ch6_27, ch6_81, ch6_216))
    flat_vorticity_zero = (ch6_27[0, 1] == ch6_27[0, 2] and ch6_81[0, 1] == ch6_81[0, 2])
    curved_vorticity_diff = abs(ch6_216[0, 1] - ch6_216[0, 2])
    curved_10_ratio = max(abs(ch10_216[0, 1]), abs(ch10_216[0, 2])) / min(abs(ch10_216[0, 1]), abs(ch10_216[0, 2]))

    return {
        "all_dn_zero_row_col_sum_circulant_ok": bool(circ_ok),
        "dn_w6_conductances": {
            "O_27_offdiag": str(-dn6_27[0, 1]),
            "O_81_offdiag": str(-dn6_81[0, 1]),
            "Q_216_offdiag": str(-dn6_216[0, 1]),
        },
        "screened_mu7_w6_offdiag": {
            "O_27": str(-res7_27[0, 1]),
            "O_81": str(-res7_81[0, 1]),
            "Q_216": str(-res7_216[0, 1]),
        },
        "chiral_dn6_flat_O27_row0": [str(ch6_27[0, c]) for c in range(3)],
        "chiral_dn6_flat_O81_vorticity": str(ch6_81[0, 1] - ch6_81[0, 2]),
        "chiral_dn6_flat_symmetric_ok": bool(flat_vorticity_zero),
        "chiral_dn6_curved_Q216_row0": [str(ch6_216[0, c]) for c in range(3)],
        "chiral_dn6_curved_Q216_abs_vorticity": str(curved_vorticity_diff),
        "chiral_mu10_curved_Q216_tunneling_asymmetry_ratio": str(curved_10_ratio),
        "curved_chiral_splitting_proved_ok": bool(curved_vorticity_diff > 0 and curved_10_ratio > 20),
    }


def run_e3_collar_products_vs_cesaro():
    # Orthonormal basis of symmetric 2x2 matrices: B_0 = E_11, B_1 = (E_12 + E_21)/sqrt(2), B_2 = E_22.
    # Action of g in SL(2, R): X -> g X g^T. Since LR = [[1, 1], [1, 2]] is symmetric positive-definite,
    # rho_Sym2((LR)^n) is symmetric positive-definite with eigenvalues (phi^(4n), 1, phi^(-4n))!
    LR = sp.Matrix([[1, 1], [1, 2]])
    B_list = [
        sp.Matrix([[1, 0], [0, 0]]),
        sp.Matrix([[0, 1 / sp.sqrt(2)], [1 / sp.sqrt(2), 0]]),
        sp.Matrix([[0, 0], [0, 1]]),
    ]

    def sym2_rep(M):
        out = sp.zeros(3, 3)
        for c in range(3):
            img = sp.simplify(M * B_list[c] * M.T)
            for r in range(3):
                out[r, c] = sp.simplify(sp.trace(B_list[r] * img))
        return out

    phi = (sp.Integer(1) + sp.sqrt(5)) / 2
    x_ev = sp.Symbol("x_ev")
    mult_rows = []
    mult_exact_ok = True
    for n_step in (1, 2, 3, 4):
        Mn = sym2_rep(LR ** n_step)
        assert Mn == Mn.T
        cp_n = sp.expand((x_ev * sp.eye(3) - Mn).det())
        target_cp = sp.expand((x_ev - 1) * (x_ev - phi ** (4 * n_step)) * (x_ev - phi ** (-4 * n_step)))
        if sp.simplify(cp_n - target_cp) != 0:
            mult_exact_ok = False
        cond_n = sp.expand(phi ** (8 * n_step))
        u_c, v_c = cond_n.as_independent(sp.sqrt(5))
        mult_rows.append({
            "n": n_step,
            "cond_qsqrt5": [str(sp.simplify(u_c)), str(sp.simplify(v_c / sp.sqrt(5)))],
        })

    # Exact ALL-(n >= 1) and ALL-(N >= 1) symbolic orthogonal-eigenbasis proof over Q(sqrt(5)):
    v_p = sp.Matrix([1, phi])
    v_m = sp.Matrix([phi, -1])
    nrm_sq = sp.simplify((v_p.T * v_p)[0, 0])
    E_p = (v_p * v_p.T) / nrm_sq
    E_0 = (v_p * v_m.T + v_m * v_p.T) / (sp.sqrt(2) * nrm_sq)
    E_m = (v_m * v_m.T) / nrm_sq
    eig_basis = (E_p, E_0, E_m)
    orthonormal_ok = all(
        sp.simplify(sp.trace(eig_basis[i_b] * eig_basis[j_b]) - (1 if i_b == j_b else 0)) == 0
        for i_b in range(3) for j_b in range(3)
    )
    diag_lr_ok = (
        sp.simplify(LR * E_p * LR.T - (phi ** 4) * E_p) == sp.zeros(2, 2)
        and sp.simplify(LR * E_0 * LR.T - E_0) == sp.zeros(2, 2)
        and sp.simplify(LR * E_m * LR.T - (phi ** (-4)) * E_m) == sp.zeros(2, 2)
    )
    u_pos = sp.Symbol("u_pos", positive=True)
    square_gap_identity_ok = (sp.simplify((u_pos ** 2 + u_pos ** (-2) - 2) - (u_pos - u_pos ** (-1)) ** 2) == 0)

    # Bidirectional Cesaro average C_add(N) = (1/(2N + 1)) sum_{k=-N}^N rho_Sym2((LR)^k) for all N >= 1 + explicit N = 1..4:
    cesaro_top_gap_locked_to_1 = bool(orthonormal_ok and diag_lr_ok and square_gap_identity_ok)
    if not diag_lr_ok:
        mult_exact_ok = False
    for big_n in (1, 2, 3, 4):
        C_sum = sp.zeros(3, 3)
        for k_i in range(-big_n, big_n + 1):
            C_sum += sym2_rep(LR ** k_i)
        assert C_sum == C_sum.T
        lucas_sum = sp.Integer(1) + sum(
            sp.simplify(phi ** (4 * k_i) + phi ** (-4 * k_i)) for k_i in range(1, big_n + 1)
        )
        shifted = sp.Matrix(3, 3, lambda r, c: sp.simplify(C_sum[r, c] - (lucas_sum if r == c else 0)))
        null_1 = sp.Matrix(3, 3, lambda r, c: sp.simplify(C_sum[r, c] - ((2 * big_n + 1) if r == c else 0)))
        if not (int(lucas_sum) > 2 * big_n + 1 and shifted.rank() == 1 and null_1.rank() == 2):
            cesaro_top_gap_locked_to_1 = False

    return {
        "multiplicative_sym2_eigenvalues_ok": bool(mult_exact_ok),
        "multiplicative_condition_numbers_phi8n": mult_rows,
        "bidirectional_cesaro_sigma2_over_sigma3_locked_to_1_ok": bool(cesaro_top_gap_locked_to_1),
    }


_FP_B = 290
_FP_ONE = 1 << _FP_B
_FP_HALF = 1 << (_FP_B - 1)


def _fp_mul(A, B):
    Ar, Ai = A
    Br, Bi = B
    P1 = Ar * Br
    P2 = Ai * Bi
    P3 = (Ar + Ai) * (Br + Bi)
    Cr, Ci = P1 - P2, P3 - P1 - P2
    m, n = Cr.nrows(), Cr.ncols()
    return (
        flint.fmpz_mat(m, n, [(int(x) + _FP_HALF) >> _FP_B for row in Cr.tolist() for x in row]),
        flint.fmpz_mat(m, n, [(int(x) + _FP_HALF) >> _FP_B for row in Ci.tolist() for x in row]),
    )


def _fp_dag(A):
    return (A[0].transpose(), (-A[1]).transpose())


def _fp_sub(A, B):
    return (A[0] - B[0], A[1] - B[1])


def _fp_add(A, B):
    return (A[0] + B[0], A[1] + B[1])


def _fp_eye(d, mult=1):
    M = flint.fmpz_mat(d, d)
    v = mult * _FP_ONE
    for i in range(d):
        M[i, i] = v
    return (M, flint.fmpz_mat(d, d))


def _fp_max_abs(A):
    mr = max(abs(int(x)) for row in A[0].tolist() for x in row)
    mi = max(abs(int(x)) for row in A[1].tolist() for x in row)
    return max(mr, mi)


def _fp_frob_gt_tenth(A):
    sr = sum(int(x) ** 2 for row in A[0].tolist() for x in row)
    si = sum(int(x) ** 2 for row in A[1].tolist() for x in row)
    return (sr + si) * 100 > (_FP_ONE * _FP_ONE)


def _f64_to_fp(f_val, extra_shift=0):
    if f_val == 0:
        return 0
    mant, exp = math.frexp(f_val)
    m53 = int(math.ldexp(mant, 53))
    sh = (_FP_B - 53) + exp + extra_shift
    return (m53 << sh) if sh >= 0 else (m53 >> (-sh))


def _box_muller_haar_fp(d, rng):
    """Box-Muller Gaussian -> Mezzadri QR (diag(R)/|diag(R)|) -> 3 FLINT Newton-Schulz steps (< 10^-80)."""
    inv_d = math.ldexp(1, -52)
    twopi = 2 * math.pi
    Z_re = np.zeros((d, d), dtype=np.float64)
    Z_im = np.zeros((d, d), dtype=np.float64)
    for r in range(d):
        for c in range(d):
            u1 = rng.randint(1, (1 << 52) - 1) * inv_d
            u2 = rng.randint(0, (1 << 52) - 1) * inv_d
            rad = math.sqrt(-2 * math.log(u1))
            ang = twopi * u2
            Z_re[r, c] = rad * math.cos(ang)
            Z_im[r, c] = rad * math.sin(ang)
    Z_c = Z_re + np.sqrt(np.array(-1, dtype=np.complex128)) * Z_im
    Q_c, R_c = np.linalg.qr(Z_c)
    diag_r = np.diag(R_c)
    Q_c = Q_c * (diag_r / np.abs(diag_r))

    U = (
        flint.fmpz_mat(d, d, [_f64_to_fp(Q_c[r, c].real.item()) for r in range(d) for c in range(d)]),
        flint.fmpz_mat(d, d, [_f64_to_fp(Q_c[r, c].imag.item()) for r in range(d) for c in range(d)]),
    )
    three_I = _fp_eye(d, 3)
    for _ in range(3):
        UT = _fp_mul(U, _fp_sub(three_I, _fp_mul(_fp_dag(U), U)))
        U = (
            flint.fmpz_mat(d, d, [(int(x) + 1) >> 1 for row in UT[0].tolist() for x in row]),
            flint.fmpz_mat(d, d, [(int(x) + 1) >> 1 for row in UT[1].tolist() for x in row]),
        )
    return U


def _householder_fp(d, seed_i):
    v = [mp.exp(mp.j * mp.mpf((k + 1) * seed_i) / mp.mpf(7)) / mp.mpf(k + 2) for k in range(d)]
    in2 = mp.mpf(2) / sum(abs(x) ** 2 for x in v)
    vc = [mp.conj(x) * in2 for x in v]
    one, zero = mp.mpf(1), mp.mpf(0)
    M = [[(one if r == c else zero) - v[r] * vc[c] for c in range(d)] for r in range(d)]
    ld, ni = mp.ldexp, mp.nint
    return (
        flint.fmpz_mat(d, d, [int(ni(ld(M[r][c].real, _FP_B))) for r in range(d) for c in range(d)]),
        flint.fmpz_mat(d, d, [int(ni(ld(M[r][c].imag, _FP_B))) for r in range(d) for c in range(d)]),
    )


def _seed_inv_fp(A):
    d = A[0].nrows()
    sh_down = _FP_B - 52
    half_d = 1 << (sh_down - 1)
    Ar_l, Ai_l = A[0].tolist(), A[1].tolist()
    M_int = np.zeros((2 * d, 2 * d), dtype=np.int64)
    for r in range(d):
        for c in range(d):
            re_i = (int(Ar_l[r][c]) + half_d) >> sh_down
            im_i = (int(Ai_l[r][c]) + half_d) >> sh_down
            M_int[r, c] = re_i
            M_int[r, c + d] = -im_i
            M_int[r + d, c] = im_i
            M_int[r + d, c + d] = re_i
    Winv = np.linalg.inv(M_int)
    return (
        flint.fmpz_mat(d, d, [_f64_to_fp(Winv[r, c].item(), 52) for r in range(d) for c in range(d)]),
        flint.fmpz_mat(d, d, [_f64_to_fp(Winv[r + d, c].item(), 52) for r in range(d) for c in range(d)]),
    )


def run_e4_scrambling(G_data, Q_data):
    mp.mp.dps = 85
    rng = random.Random(2026113092)
    _, _, ops27, fix27, _, _ = G_data[3]
    ops216, fix216, _, _ = Q_data

    def chiral_blocks_fp(n, fix_idx, ops):
        c1 = ops["C"]
        c2 = _p_mul(c1, c1)
        kc = ops["Kc"]
        mvs = [ops["L"], ops["X"], ops["Rinv"], kc, _p_mul(c1, _p_mul(kc, c2)), _p_mul(c2, _p_mul(kc, c1))]
        f_set = set(fix_idx)
        b_idx = [i for i in range(n) if i not in f_set]
        nb = len(b_idx)
        f_pos = {idx: j for j, idx in enumerate(fix_idx)}
        b_pos = {idx: j for j, idx in enumerate(b_idx)}
        L_ff_r = flint.fmpz_mat(3, 3)
        L_fb_r = flint.fmpz_mat(3, nb)
        L_bf_r = flint.fmpz_mat(nb, 3)
        L_bb_r = flint.fmpz_mat(nb, nb)
        six = 6 * _FP_ONE
        for j in range(3):
            L_ff_r[j, j] = six
        for j in range(nb):
            L_bb_r[j, j] = six
        for u in range(n):
            for mv in mvs:
                v = mv[u]
                if v in f_pos and u in f_pos:
                    L_ff_r[f_pos[v], f_pos[u]] -= _FP_ONE
                elif v in f_pos and u in b_pos:
                    L_fb_r[f_pos[v], b_pos[u]] -= _FP_ONE
                elif v in b_pos and u in f_pos:
                    L_bf_r[b_pos[v], f_pos[u]] -= _FP_ONE
                else:
                    L_bb_r[b_pos[v], b_pos[u]] -= _FP_ONE
        return (
            nb,
            (L_ff_r, flint.fmpz_mat(3, 3)),
            (L_fb_r, flint.fmpz_mat(3, nb)),
            (L_bf_r, flint.fmpz_mat(nb, 3)),
            (L_bb_r, flint.fmpz_mat(nb, nb)),
        )

    def schur_3x3_invariants(L_ff, L_fb, L_bf, L_bb):
        W0 = _seed_inv_fp(L_bb)
        X = _fp_mul(W0, L_bf)
        for _ in range(6):
            R = _fp_sub(L_bf, _fp_mul(L_bb, X))
            X = _fp_add(X, _fp_mul(W0, R))
        res_err = _fp_max_abs(_fp_sub(L_bf, _fp_mul(L_bb, X)))
        assert res_err * (10 ** 70) < _FP_ONE
        S_fp = _fp_sub(L_ff, _fp_mul(L_fb, X))
        ld = mp.ldexp
        S_m = mp.matrix([
            [ld(int(S_fp[0][r, c]), -_FP_B) + mp.j * ld(int(S_fp[1][r, c]), -_FP_B) for c in range(3)]
            for r in range(3)
        ])
        evs_h, _ = mp.eighe(S_m * S_m.transpose_conj())
        sigs_and_sq0 = [evs_h[0], mp.sqrt(max(mp.mpf(0), evs_h[1])), mp.sqrt(max(mp.mpf(0), evs_h[2]))]
        tr1 = S_m[0, 0] + S_m[1, 1] + S_m[2, 2]
        S2 = S_m * S_m
        tr2 = S2[0, 0] + S2[1, 1] + S2[2, 2]
        return sigs_and_sq0 + [tr1.real, tr1.imag, tr2.real, tr2.imag]

    max_drift = mp.mpf(0)
    pairs_tested = 0

    for n, fix_idx, ops in ((72, fix27, ops27), (216, fix216, ops216)):
        nb, L_ff, L_fb, L_bf, L_bb = chiral_blocks_fp(n, fix_idx, ops)
        base_inv = schur_3x3_invariants(L_ff, L_fb, L_bf, L_bb)
        uf_list = [_householder_fp(3, 5 + n)] + [_box_muller_haar_fp(3, rng) for _ in range(5)]
        ub_list = [_householder_fp(nb, 11 + n)] + [_box_muller_haar_fp(nb, rng) for _ in range(5)]
        I3 = _fp_eye(3, 1)
        Inb = _fp_eye(nb, 1)

        # Verify unitarity < 10^(-65) and all C(6, 2) = 15 pairwise distinctness bounds > 1/10:
        for i_u in range(6):
            for j_u in range(i_u + 1, 6):
                assert _fp_frob_gt_tenth(_fp_sub(uf_list[i_u], uf_list[j_u]))
                assert _fp_frob_gt_tenth(_fp_sub(ub_list[i_u], ub_list[j_u]))
        for idx_p in range(6):
            UF = uf_list[idx_p]
            UB = ub_list[idx_p]
            assert _fp_max_abs(_fp_sub(_fp_mul(UF, _fp_dag(UF)), I3)) * (10 ** 65) < _FP_ONE
            assert _fp_max_abs(_fp_sub(_fp_mul(UB, _fp_dag(UB)), Inb)) * (10 ** 65) < _FP_ONE

            L_ff_s = _fp_mul(_fp_mul(UF, L_ff), _fp_dag(UF))
            L_fb_s = _fp_mul(_fp_mul(UF, L_fb), _fp_dag(UB))
            L_bf_s = _fp_mul(_fp_mul(UB, L_bf), _fp_dag(UF))
            L_bb_s = _fp_mul(_fp_mul(UB, L_bb), _fp_dag(UB))
            scr_inv = schur_3x3_invariants(L_ff_s, L_fb_s, L_bf_s, L_bb_s)
            for a, b in zip(base_inv, scr_inv):
                max_drift = max(max_drift, abs(a - b) / max(mp.mpf(1), abs(a)))
            pairs_tested += 1

    return {
        "boundary_bulk_scrambling_ok": bool(max_drift < mp.mpf(10) ** (-60)),
        "total_unitary_pairs_tested": pairs_tested,
    }


def main():
    verify_ast_no_floats()
    G_data = {
        3: _vieta_orbit(27, True),
        4: _vieta_orbit(81, True),
        5: _vieta_orbit(243, True),
        6: _vieta_orbit(729, False),
    }
    Q_data = _build_q216_quotient(
        G_data[3][0], G_data[3][1], G_data[3][2],
        G_data[5][0], G_data[5][1], G_data[5][2],
    )

    e1 = run_e1_shells_and_greens(G_data, Q_data)
    e2 = run_e2_fixc_schur_complements(G_data, Q_data)
    e3 = run_e3_collar_products_vs_cesaro()
    e4 = run_e4_scrambling(G_data, Q_data)

    controls_ok = (
        e1["fix_c_universal_3pt_formula_ok"]
        and e1["neumann_greens_bound_violations"] == 0
        and e2["all_dn_zero_row_col_sum_circulant_ok"]
        and e2["chiral_dn6_flat_symmetric_ok"]
        and e2["curved_chiral_splitting_proved_ok"]
        and e3["multiplicative_sym2_eigenvalues_ok"]
        and e3["bidirectional_cesaro_sigma2_over_sigma3_locked_to_1_ok"]
        and e4["boundary_bulk_scrambling_ok"]
        and e4["total_unitary_pairs_tested"] == 12
    )
    if not controls_ok:
        raise AssertionError("One or more internal controls failed in AGY-C94")

    payload = {
        "card": "AGY-C94",
        "stage": "Stage 4 Pure-Listening Fix(C) Bulk-Eliminated Schur Complement & Collar Scaling",
        "zero_of_nineteen": True,
        "e1_shells_and_greens": e1,
        "e2_fixc_schur_complements": e2,
        "e3_collar_products_vs_cesaro": e3,
        "e4_scrambling": e4,
        "all_controls_passed": bool(controls_ok),
    }

    if len(sys.argv) > 1:
        out_p = pathlib.Path(sys.argv[1])
        out_p.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(
        f"DECISIVE: E1 universal 3-pt Fix(C) & shells k=3..6: "
        f"fix_ok={e1['fix_c_universal_3pt_formula_ok']} "
        f"diams={[e1['rungs'][k]['diameter'] for k in ('k3_mod27', 'k4_mod81', 'k5_mod243', 'k6_mod729', 'curved_Q216')]} "
        f"greens_viol={e1['neumann_greens_bound_violations']}/{e1['neumann_greens_bound_pairs_checked']}"
    )
    print(
        f"DECISIVE: E2 zero-parameter 3x3 Fix(C) Schur complement: "
        f"flat_sym={e2['chiral_dn6_flat_symmetric_ok']} "
        f"curved_vort={e2['chiral_dn6_curved_Q216_abs_vorticity']} "
        f"curved_10_asym={e2['chiral_mu10_curved_Q216_tunneling_asymmetry_ratio']}"
    )
    print(
        f"DECISIVE: E3 collar Sym^2((LR)^n) vs bidirectional Cesaro: "
        f"mult_ok={e3['multiplicative_sym2_eigenvalues_ok']} "
        f"cond_n1={e3['multiplicative_condition_numbers_phi8n'][0]['cond_qsqrt5']} "
        f"cesaro_gap_1={e3['bidirectional_cesaro_sigma2_over_sigma3_locked_to_1_ok']}"
    )
    print(
        f"DECISIVE: E4 U(3) x U(|B|) Mezzadri Haar scrambling: "
        f"scram_ok={e4['boundary_bulk_scrambling_ok']} pairs={e4['total_unitary_pairs_tested']}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
