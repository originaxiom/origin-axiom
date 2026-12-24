#!/usr/bin/env python3
"""Shared Construction Producer for Card AGY-C111 (M51 Shared Construction; Guardrails 1-6, 0 of 19).

Constructs explicitly and self-containedly (pure stdlib + sympy, 0 AST float/complex/lambda
literals, 0 JSON floats, strictly 0 of 19) the common finite-group and Clifford-Mackey objects
used across Q0077 (AGY-C77), Q0102 (AGY-C83), Q0127 (AGY-C87), and Q0135 (AGY-C90):

- E1 (O_243, A_243, K_27, Q_216, and Canonical Basis of A_243 / K_27):
  Constructs O_{3^k} = <L, R> . (3, 3, 3) mod 3^k for k in {2, 3, 5} (|O_9| = 8, |O_27| = 72,
  |O_243| = 5832), H_5 = Stab_{G_5}(3, 3, 3) = <C> x <K_p> ~= Z_3 x Z_3 with explicit word
  K_p = K_cusp^(-3) o (L^4 o R^(-4))^9 (K_p(3, 3, 6) = (165, 84, 6) mod 243), A_243 =
  ker(G_5 -> G_3) (order 243, abelian), and K_27 = [C, A_243] (order 27, normal in G_5, free on
  O_243). Proves Q_216 = O_243 / K_27 has 216 points, |G_5 / K_27| = 1944, and A_243 / K_27 =
  <K_p K_27> x <L^12 K_27> ~= Z_3 x Z_3 (with K_cusp^3 == (L R)^3 == K_p^(-1) mod K_27 and
  R^12 == (L^4 R^(-4))^3 == L^(-12) mod K_27).

- E2 (Nine 72-Dim Clifford-Mackey Summands B_{m, c_2} over Q_216 & Explicit Holonomies):
  Shows the three 216-dim K_27-invariant bundles B_{0, m}^{K_27} = Ind_{H_5 K_27 / K_27}^{G_5 / K_27}(psi_{0, m})
  (m in {0, 1, 2}, total dim 3 * 216 = 648 = |G_5 / K_27 : <C>| = 9 * 72) decompose across the
  9 characters eta_{m, c_2}(K_p^b (L^12)^d) = omega^(m b + c_2 d) ((m, c_2) in (Z / 3 Z)^2) of
  C-centralized A_243 / K_27 into 9 induced 72-dim unitary representations B_{m, c_2} =
  Ind_{(A_243 / K_27) x <C>}^{G_5 / K_27}(eta_{0, m, c_2}). Constructs explicit 72 x 72 Z[omega]
  unitary matrices for all 9 holonomies {L, R, L^(-1), R^(-1), X, X^(-1), C, K_cusp, K_cusp^(-1)},
  verifies exact group relations, unitarity, transversal gauge-invariance, and the exact C-sector
  dimension law: [26, 23, 23] iff m + c_2 == 0 mod 3 (blocks (0, 0), (1, 2), (2, 1)) and
  [24, 24, 24] on the other 6 blocks.

- E3 (Active Block B_{0, 1}^act, C_sym, Y_1, Y_2, H_a, and K_skew Exact Signatures):
  Isolates the canonical active chiral block B_{0, 1}^act := B_{1, 2} (unique [26, 23, 23] block
  inside B_{0, 1}^{K_27}, selected coordinate-freely by eta(K_p) = omega and eta(K_p L^12) = 1),
  constructs C_sym(w) = sum_{r=0}^2 C^r w C^(-r), W_+^(C) = L + X + R^(-1), W_-^(C) = R + L^(-1) +
  X^(-1), K_cusp^(C) = C_sym(K_cusp), Y_1 = W_+^(C) + K_cusp^(C), Y_2 = W_-^(C) + K_cusp^(C),
  H_a = Y_a Y_a^dag, and K_skew = (2 omega + 1)[H_1, H_2], verifying [C_sym(w), C] = [Y_a, C] =
  [K_skew, C] = 0, exact Z[omega] traces tr(K_skew|_q^2) = [0, 55404, 43740], tr(K_skew|_q^3) =
  [0, -839808, 308367] (net -531441 = -3^12) vs flat B_{0, 0} (K_skew == 0) and inactive curved
  B_{1, 0}, B_{1, 1} (net cubic trace 0).

- E4 (Mod-729 k = 6 Split [34992, 17280, 216] and 216-Dim C-Fixed Core Across All 81 Bundles):
  Constructs O_729 (52488 points), G_6 (order 114791256), L_6 = ker(G_6 -> G_5) ~= F_3^7, A_6 =
  ker(G_6 -> G_3) (order 531441), and H_6 = Stab_{G_6}(3, 3, 3) (order 2187), proving [A_6, L_6] = 1,
  |[A_6, A_6]| = 3, [A_6, A_6] cap H_6 = {1}, [A_6, A_6] <= [C, Z(A_6)], |[H_6, H_6]| = 27,
  H_6^{ab} ~= [3, 3, 9], A_6^{ab} ~= [3, 3, 3, 3, 9, 9, 27], A_6 / <[A_6, A_6], [C, A_6]> ~= [3, 3, 9]
  (81 C-fixed 1D characters surjecting 3-to-1 onto 27 stabilizer restrictions), and proving for all
  81 rank-1 native bundles Ind_{H_6}^{G_6}(chi) the exact split [34992, 17280, 216] and 216-dim
  C-fixed core of summed dims [74, 71, 71] at j = 0 (three 72-dim summands splitting [23, 24, 25]
  on all 54 ninth-root bundles vs [[23, 23, 26], [24, 24, 24], [24, 24, 24]] on all 27 order <= 3
  bundles).

Usage: python3 <path_to_producer.py> [output_json_path]
"""

import ast
from collections import deque
import itertools
import json
import pathlib
import sys

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form


def verify_ast_clean():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Forbidden float/complex literal in c111 producer AST")
        if isinstance(node, ast.Lambda):
            raise AssertionError("Forbidden lambda in c111 producer AST")


def _comp(p, q):
    return tuple(p[x] for x in q)


def _invp(p):
    r = [0] * len(p)
    for i, v in enumerate(p):
        r[v] = i
    return tuple(r)


def _ppow(p, e):
    if e < 0:
        p, e = _invp(p), -e
    r = tuple(range(len(p)))
    b = p
    while e:
        if e & 1:
            r = _comp(r, b)
        b = _comp(b, b)
        e >>= 1
    return r


def _comm(a, b):
    return _comp(a, _comp(b, _comp(_invp(a), _invp(b))))


def _build_3adic_orbit(mod):
    seed = (3 % mod, 3 % mod, 3 % mod)
    pts = [seed]
    idx = {seed: 0}
    dq = deque([seed])
    while dq:
        x, y, z = dq.popleft()
        for nx in (
            (x, z, (x * z - y) % mod),
            (z, y, (y * z - x) % mod),
            (x, (x * y - z) % mod, y),
            ((x * y - z) % mod, y, x),
        ):
            if nx not in idx:
                idx[nx] = len(pts)
                pts.append(nx)
                dq.append(nx)
    L = tuple(idx[(x, z, (x * z - y) % mod)] for (x, y, z) in pts)
    R = tuple(idx[(z, y, (y * z - x) % mod)] for (x, y, z) in pts)
    C = tuple(idx[(y, z, x)] for (x, y, z) in pts)
    Linv = _invp(L)
    Rinv = _invp(R)
    Cinv = _invp(C)
    X = _comp(C, _comp(L, Cinv))
    Xinv = _invp(X)
    return pts, idx, {
        "L": L, "R": R, "Linv": Linv, "Rinv": Rinv,
        "C": C, "Cinv": Cinv, "X": X, "Xinv": Xinv,
    }


def _eval_word_on_pts(P, w, base_pts):
    cur = list(base_pts)
    for k in w:
        pk = P[k]
        cur = [pk[x] for x in cur]
    return tuple(cur)


def _eval_word(P, w):
    res = tuple(range(len(P["L"])))
    for k in w:
        res = _comp(P[k], res)
    return res


# Exact Eisenstein Z[omega] matrix arithmetic (n x n) stored as (A, B) representing A + B * omega:
def _e_zero(n):
    return ([[0] * n for _ in range(n)], [[0] * n for _ in range(n)])


def _e_id(n):
    A = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    B = [[0] * n for _ in range(n)]
    return (A, B)


def _e_add(X, Y):
    A1, B1 = X
    A2, B2 = Y
    n = len(A1)
    return (
        [[A1[i][j] + A2[i][j] for j in range(n)] for i in range(n)],
        [[B1[i][j] + B2[i][j] for j in range(n)] for i in range(n)],
    )


def _e_sub(X, Y):
    A1, B1 = X
    A2, B2 = Y
    n = len(A1)
    return (
        [[A1[i][j] - A2[i][j] for j in range(n)] for i in range(n)],
        [[B1[i][j] - B2[i][j] for j in range(n)] for i in range(n)],
    )


def _e_mul(X, Y):
    A1, B1 = X
    A2, B2 = Y
    n = len(A1)
    A = [[0] * n for _ in range(n)]
    B = [[0] * n for _ in range(n)]
    for i in range(n):
        a1i, b1i = A1[i], B1[i]
        ai, bi = A[i], B[i]
        for k in range(n):
            a1 = a1i[k]
            b1 = b1i[k]
            if a1 == 0 and b1 == 0:
                continue
            a2k, b2k = A2[k], B2[k]
            for j in range(n):
                a2 = a2k[j]
                b2 = b2k[j]
                if a2 == 0 and b2 == 0:
                    continue
                ai[j] += a1 * a2 - b1 * b2
                bi[j] += a1 * b2 + b1 * a2 - b1 * b2
    return (A, B)


def _e_dag(X):
    A, B = X
    n = len(A)
    return (
        [[A[j][i] - B[j][i] for j in range(n)] for i in range(n)],
        [[-B[j][i] for j in range(n)] for i in range(n)],
    )


def _e_scale_w(X, r):
    r = r % 3
    A, B = X
    n = len(A)
    if r == 0:
        return ([row[:] for row in A], [row[:] for row in B])
    if r == 1:
        return ([[-B[i][j] for j in range(n)] for i in range(n)],
                [[A[i][j] - B[i][j] for j in range(n)] for i in range(n)])
    return ([[B[i][j] - A[i][j] for j in range(n)] for i in range(n)],
            [[-A[i][j] for j in range(n)] for i in range(n)])


def _e_mul_2w1(X):
    # Multiply by (2 omega + 1) = i sqrt(3): (a + b w)(1 + 2 w) = (a - 2b) + (2a - b) w
    A, B = X
    n = len(A)
    return (
        [[A[i][j] - 2 * B[i][j] for j in range(n)] for i in range(n)],
        [[2 * A[i][j] - B[i][j] for j in range(n)] for i in range(n)],
    )


def _e_tr(X):
    A, B = X
    n = len(A)
    return (sum(A[i][i] for i in range(n)), sum(B[i][i] for i in range(n)))


def _build_hol_matrix(hol_list, m_val, c2_val, j_val=0):
    n = len(hol_list)
    A = [[0] * n for _ in range(n)]
    B = [[0] * n for _ in range(n)]
    for col, (row, ap, bp, dp) in enumerate(hol_list):
        pw = (j_val * ap + m_val * bp + c2_val * dp) % 3
        if pw == 0:
            A[row][col] = 1
        elif pw == 1:
            B[row][col] = 1
        else:
            A[row][col] = -1
            B[row][col] = -1
    return (A, B)


def _c_sym(C_mat, Cinv_mat, W_mat):
    w1 = _e_mul(C_mat, _e_mul(W_mat, Cinv_mat))
    w2 = _e_mul(Cinv_mat, _e_mul(W_mat, C_mat))
    return _e_add(W_mat, _e_add(w1, w2))


def run_e1_e2_e3_q216_construction():
    pts2, idx2, P2 = _build_3adic_orbit(9)
    pts3, idx3, P3 = _build_3adic_orbit(27)
    pts5, idx5, P5 = _build_3adic_orbit(243)

    id2 = tuple(range(len(pts2)))
    id3 = tuple(range(len(pts3)))
    id5 = tuple(range(len(pts5)))
    ord_L9 = next(r for r in range(1, 25) if _ppow(P2["L"], r) == id2)
    ord_L27 = next(r for r in range(1, 100) if _ppow(P3["L"], r) == id3)

    i0_5, i1_5 = idx5[(3, 3, 3)], idx5[(3, 3, 6)]
    Kc5 = _comm(P5["Rinv"], P5["Linv"])
    L4_5 = _ppow(P5["L"], ord_L9)
    R4_5 = _ppow(P5["R"], ord_L9)
    Kp5 = _comp(_ppow(Kc5, -3), _ppow(_comp(L4_5, _invp(R4_5)), 9))
    g2_5 = _ppow(P5["L"], ord_L27)  # canonical explicit generator L^12

    kp5_fixes_base = (Kp5[i0_5] == i0_5 and pts5[Kp5[i1_5]] == (165, 84, 6) and _ppow(Kp5, 3) == id5)

    # Enumerate G_3 and Schreier generators of A_243 = ker(G_5 -> G_3):
    step_keys = ("L", "R", "Linv", "Rinv")
    inv_map = {"L": "Linv", "Linv": "L", "R": "Rinv", "Rinv": "R"}
    words3 = {id3: ()}
    dq = deque([id3])
    schreier_A_words = []
    while dq:
        u3 = dq.popleft()
        wu = words3[u3]
        for k in step_keys:
            v3 = _comp(P3[k], u3)
            if v3 not in words3:
                words3[v3] = wu + (k,)
                dq.append(v3)
            else:
                schreier_A_words.append(wu + (k,) + tuple(inv_map[x] for x in reversed(words3[v3])))

    A_pair = {(i0_5, i1_5): ()}
    A_wg = []
    for sw in schreier_A_words:
        p2 = _eval_word_on_pts(P5, sw, (i0_5, i1_5))
        if p2 not in A_pair:
            A_wg.append(sw)
            dq = deque(list(A_pair.items()))
            while dq:
                pu, wu = dq.popleft()
                for gw in A_wg:
                    pv = _eval_word_on_pts(P5, gw, pu)
                    if pv not in A_pair:
                        A_pair[pv] = wu + gw
                        dq.append((pv, wu + gw))

    A5_gens = [_eval_word(P5, w) for w in A_wg]
    A243 = [id5]
    A243_set = {id5}
    dq = deque([id5])
    while dq:
        u = dq.popleft()
        for g in A5_gens:
            v = _comp(g, u)
            if v not in A243_set:
                A243_set.add(v)
                A243.append(v)
                dq.append(v)
    a243_abelian = all(_comp(g, h) == _comp(h, g) for g in A5_gens for h in A5_gens)

    # K_27 = [C, A_243]:
    C5, C5i = P5["C"], P5["Cinv"]
    c_comm_gens = [_comm(C5, g) for g in A5_gens]
    K27 = {id5}
    dq = deque([id5])
    while dq:
        u = dq.popleft()
        for cg in c_comm_gens:
            v = _comp(cg, u)
            if v not in K27:
                K27.add(v)
                dq.append(v)

    k27_normal_in_g5 = all(
        _comp(P5[k], _comp(g, P5[inv_map[k]])) in K27 for k in step_keys for g in K27
    )
    k27_contains_cubes = all(_ppow(g, 3) in K27 for g in A5_gens)
    # Verify K_27 acts freely on O_243 and |Q_216| = 216:
    k27_free = all(g[pt] != pt for g in K27 if g != id5 for pt in range(len(pts5)))
    pt_to_q = [-1] * len(pts5)
    q_count = 0
    for pt in range(len(pts5)):
        if pt_to_q[pt] == -1:
            for g in K27:
                pt_to_q[g[pt]] = q_count
            q_count += 1

    # Verify A_243 / K_27 = <Kp K_27> x <L^12 K_27> ~= Z_3 x Z_3 and canonical coset identities:
    ab_lk = {}
    for bp in range(3):
        Kb = _ppow(Kp5, bp)
        for dp in range(3):
            Kbd = _comp(Kb, _ppow(g2_5, dp))
            for ap in range(3):
                KbdC = _comp(Kbd, _ppow(C5, ap))
                for ke in K27:
                    tot = _comp(ke, KbdC)
                    ab_lk[(tot[i0_5], tot[i1_5])] = (ap, bp, dp)

    g5_order = len(words3) * len(A243)
    g5_mod_k27_order = g5_order // len(K27)
    rel_kc3 = ab_lk[(_ppow(Kc5, 3)[i0_5], _ppow(Kc5, 3)[i1_5])]
    rel_lr3 = ab_lk[(_ppow(_comp(P5["L"], P5["R"]), 3)[i0_5], _ppow(_comp(P5["L"], P5["R"]), 3)[i1_5])]
    rel_r12 = ab_lk[(_ppow(P5["R"], 12)[i0_5], _ppow(P5["R"], 12)[i1_5])]
    rel_l4r4_3 = ab_lk[(_ppow(_comp(L4_5, _invp(R4_5)), 3)[i0_5], _ppow(_comp(L4_5, _invp(R4_5)), 3)[i1_5])]
    canonical_rels_ok = (
        len(ab_lk) == 729
        and rel_kc3 == (0, 2, 0)
        and rel_lr3 == (0, 2, 0)
        and rel_r12 == (0, 0, 2)
        and rel_l4r4_3 == (0, 0, 2)
    )

    e1_holds = bool(
        len(pts2) == 8
        and len(pts3) == 72
        and len(pts5) == 5832
        and len(words3) == 216
        and ord_L9 == 4
        and ord_L27 == 12
        and kp5_fixes_base
        and len(A243) == 243
        and a243_abelian
        and len(K27) == 27
        and k27_normal_in_g5
        and k27_contains_cubes
        and k27_free
        and q_count == 216
        and g5_order == 52488
        and g5_mod_k27_order == 1944
        and canonical_rels_ok
    )

    # E2: Build Schreier transversal t3 for O_27 = G_5 / (A_243 rtimes <C>) and explicit 9-holonomy table:
    i0_3 = idx3[(3, 3, 3)]
    proj5to3 = tuple(idx3[(x % 27, y % 27, z % 27)] for (x, y, z) in pts5)
    t3 = {i0_3: id5}
    dq = deque([i0_3])
    while dq:
        u3 = dq.popleft()
        pu = t3[u3]
        for k in step_keys:
            np_u = _comp(P5[k], pu)
            v3 = proj5to3[np_u[i0_5]]
            if v3 not in t3:
                t3[v3] = np_u
                dq.append(v3)
    t3_inv = {u3: _invp(pu) for u3, pu in t3.items()}

    ops_5 = {
        "L": P5["L"], "R": P5["R"], "Linv": P5["Linv"], "Rinv": P5["Rinv"],
        "X": P5["X"], "Xinv": P5["Xinv"], "C": P5["C"], "Kc": Kc5, "Kci": _invp(Kc5),
    }

    def build_hol_from_transversal(t_map, ti_map):
        out = {}
        for ok, gp in ops_5.items():
            hl = []
            for uc in range(72):
                gt = _comp(gp, t_map[uc])
                vr = proj5to3[gt[i0_5]]
                hol = _comp(ti_map[vr], gt)
                hl.append((vr,) + ab_lk[(hol[i0_5], hol[i1_5])])
            out[ok] = hl
        return out

    hol_72 = build_hol_from_transversal(t3, t3_inv)

    # Second shifted transversal t3_alt[u] = t3[u] o Kp^(u mod 3) o (L^12)^((u // 3) mod 3) to prove gauge invariance:
    t3_alt = {}
    for uc in range(72):
        shift = _comp(_ppow(Kp5, uc % 3), _ppow(g2_5, (uc // 3) % 3))
        t3_alt[uc] = _comp(t3[uc], shift)
    t3_alt_inv = {u3: _invp(pu) for u3, pu in t3_alt.items()}
    hol_72_alt = build_hol_from_transversal(t3_alt, t3_alt_inv)

    I72 = _e_id(72)
    Z72 = _e_zero(72)
    all_9_blocks = {}
    active_blocks = []
    relations_and_unitarity_ok = True
    gauge_invariance_ok = True

    def block_ops(hol_tbl, m_v, c2_v):
        M = {k: _build_hol_matrix(hol_tbl[k], m_v, c2_v, 0) for k in hol_tbl}
        Cinv = _e_dag(M["C"])
        Wp = _e_add(M["L"], _e_add(M["X"], M["Rinv"]))
        Wm = _e_add(M["R"], _e_add(M["Linv"], M["Xinv"]))
        KcC = _c_sym(M["C"], Cinv, M["Kc"])
        Y1 = _e_add(Wp, KcC)
        Y2 = _e_add(Wm, KcC)
        H1 = _e_mul(Y1, _e_dag(Y1))
        H2 = _e_mul(Y2, _e_dag(Y2))
        Ksk = _e_mul_2w1(_e_sub(_e_mul(H1, H2), _e_mul(H2, H1)))
        return M, Cinv, Wp, Wm, KcC, Y1, Y2, H1, H2, Ksk

    # Check fixed-point holonomies of C on O_27:
    c_fixed_hols = []
    for uc, (vr, ap, bp, dp) in enumerate(hol_72["C"]):
        if vr == uc:
            c_fixed_hols.append((pts3[uc], ap, bp, dp))
    c_fixed_in_kp_l12 = len(c_fixed_hols) == 3 and all(bp == dp for (_, _, bp, dp) in c_fixed_hols)

    for m_v in range(3):
        for c2_v in range(3):
            M, Cinv, Wp, Wm, KcC, Y1, Y2, H1, H2, Ksk = block_ops(hol_72, m_v, c2_v)
            # Group relations & exact unitarity:
            for k in ops_5:
                if _e_mul(M[k], _e_dag(M[k])) != I72:
                    relations_and_unitarity_ok = False
            if (
                _e_mul(M["L"], M["Linv"]) != I72
                or _e_mul(M["R"], M["Rinv"]) != I72
                or _e_mul(M["Rinv"], M["L"]) != M["C"]
                or _e_mul(M["C"], _e_mul(M["C"], M["C"])) != I72
                or _e_mul(M["C"], _e_mul(M["L"], Cinv)) != M["X"]
                or _e_mul(M["Rinv"], _e_mul(M["Linv"], _e_mul(M["R"], M["L"]))) != M["Kc"]
            ):
                relations_and_unitarity_ok = False

            # C-commutation of C_sym, Y_a, H_a, K_skew:
            for Op in (Wp, Wm, KcC, Y1, Y2, H1, H2, Ksk):
                if _e_sub(_e_mul(Op, M["C"]), _e_mul(M["C"], Op)) != Z72:
                    relations_and_unitarity_ok = False

            # C-sector dimensions via 3 * Pi_q = I + omega^(-q) C + omega^(-2q) C^2:
            C2 = _e_mul(M["C"], M["C"])
            Pi3 = [_e_add(I72, _e_add(_e_scale_w(M["C"], (-q) % 3), _e_scale_w(C2, (-2 * q) % 3))) for q in (0, 1, 2)]
            sec_dims = []
            h1_trs = []
            h2_trs = []
            k1_trs = []
            k2_trs = []
            k3_trs = []
            Ksk2 = _e_mul(Ksk, Ksk)
            Ksk3 = _e_mul(Ksk2, Ksk)
            for q in (0, 1, 2):
                tr_d = _e_tr(Pi3[q])
                assert tr_d[1] == 0 and tr_d[0] % 3 == 0
                sec_dims.append(tr_d[0] // 3)
                for Op_t, lst in ((H1, h1_trs), (H2, h2_trs), (Ksk, k1_trs), (Ksk2, k2_trs), (Ksk3, k3_trs)):
                    tval = _e_tr(_e_mul(Pi3[q], Op_t))
                    assert tval[1] == 0 and tval[0] % 3 == 0
                    lst.append(tval[0] // 3)

            if sec_dims == [26, 23, 23]:
                active_blocks.append([m_v, c2_v])

            # Gauge invariance against shifted transversal hol_72_alt:
            Ma, Cinva, _, _, _, Y1a, Y2a, H1a, H2a, Kska = block_ops(hol_72_alt, m_v, c2_v)
            C2a = _e_mul(Ma["C"], Ma["C"])
            Pi3a = [_e_add(I72, _e_add(_e_scale_w(Ma["C"], (-q) % 3), _e_scale_w(C2a, (-2 * q) % 3))) for q in (0, 1, 2)]
            Kska3 = _e_mul(_e_mul(Kska, Kska), Kska)
            for q in (0, 1, 2):
                if _e_tr(Pi3a[q]) != (3 * sec_dims[q], 0) or _e_tr(_e_mul(Pi3a[q], Kska3)) != (3 * k3_trs[q], 0):
                    gauge_invariance_ok = False

            all_9_blocks[f"({m_v},{c2_v})"] = {
                "c_sector_dims": sec_dims,
                "tr_H1_sectors": h1_trs,
                "tr_H2_sectors": h2_trs,
                "tr_Kskew_sectors": k1_trs,
                "tr_Kskew2_sectors": k2_trs,
                "tr_Kskew3_sectors": k3_trs,
                "net_tr_Kskew3": sum(k3_trs),
                "kskew_identically_zero": bool(Ksk == Z72),
            }

    e2_holds = bool(
        relations_and_unitarity_ok
        and gauge_invariance_ok
        and c_fixed_in_kp_l12
        and active_blocks == [[0, 0], [1, 2], [2, 1]]
        and all(
            all_9_blocks[f"({m_v},{c2_v})"]["c_sector_dims"] == ([26, 23, 23] if (m_v + c2_v) % 3 == 0 else [24, 24, 24])
            for m_v in range(3)
            for c2_v in range(3)
        )
    )

    b01_act = all_9_blocks["(1,2)"]
    b02_act = all_9_blocks["(2,1)"]
    b00_flat = all_9_blocks["(0,0)"]
    e3_holds = bool(
        b00_flat["kskew_identically_zero"]
        and all_9_blocks["(0,1)"]["kskew_identically_zero"]
        and all_9_blocks["(0,2)"]["kskew_identically_zero"]
        and b01_act["c_sector_dims"] == [26, 23, 23]
        and b01_act["tr_Kskew_sectors"] == [0, 0, 0]
        and b01_act["tr_Kskew2_sectors"] == [0, 55404, 43740]
        and b01_act["tr_Kskew3_sectors"] == [0, -839808, 308367]
        and b01_act["net_tr_Kskew3"] == -531441
        and b02_act["tr_Kskew2_sectors"] == [0, 43740, 55404]
        and b02_act["tr_Kskew3_sectors"] == [0, -308367, 839808]
        and b02_act["net_tr_Kskew3"] == 531441
        and all_9_blocks["(1,0)"]["net_tr_Kskew3"] == 0
        and all_9_blocks["(1,1)"]["net_tr_Kskew3"] == 0
        and all_9_blocks["(2,0)"]["net_tr_Kskew3"] == 0
        and all_9_blocks["(2,2)"]["net_tr_Kskew3"] == 0
    )

    e1_data = {
        "orbit_sizes_k2_k3_k5": [len(pts2), len(pts3), len(pts5)],
        "G3_order": len(words3),
        "G5_order": g5_order,
        "A243_order": len(A243),
        "K27_order": len(K27),
        "Q216_size": q_count,
        "G5_mod_K27_order": g5_mod_k27_order,
        "Kp_on_336": list(pts5[Kp5[i1_5]]),
        "canonical_basis_words": ["K_p = K_cusp^(-3) o (L^4 o R^(-4))^9", "g_2 = L^12"],
        "canonical_mod_K27_coords": {
            "K_cusp^3": list(rel_kc3),
            "(LR)^3": list(rel_lr3),
            "R^12": list(rel_r12),
            "(L^4 R^(-4))^3": list(rel_l4r4_3),
        },
        "e1_holds": e1_holds,
    }
    e2_data = {
        "total_blocks": 9,
        "block_dim": 72,
        "active_26_23_23_coords": active_blocks,
        "c_fixed_holonomy_in_KpL12_ok": c_fixed_in_kp_l12,
        "relations_and_unitarity_ok": relations_and_unitarity_ok,
        "gauge_invariance_ok": gauge_invariance_ok,
        "blocks": all_9_blocks,
        "e2_holds": e2_holds,
    }
    e3_data = {
        "active_block_coord": [1, 2],
        "tr_H1_sectors": b01_act["tr_H1_sectors"],
        "tr_H2_sectors": b01_act["tr_H2_sectors"],
        "tr_Kskew2_sectors": b01_act["tr_Kskew2_sectors"],
        "tr_Kskew3_sectors": b01_act["tr_Kskew3_sectors"],
        "net_tr_Kskew3_m1_m2": [b01_act["net_tr_Kskew3"], b02_act["net_tr_Kskew3"]],
        "e3_holds": e3_holds,
    }
    internal = {
        "pts3": pts3, "idx3": idx3, "P3": P3,
        "pts5": pts5, "idx5": idx5, "P5": P5,
        "schreier_A_words": schreier_A_words,
        "A_pair_to_word": A_pair,
        "A243_perms": A243,
        "Kp5": Kp5,
    }
    return e1_data, e2_data, e3_data, internal


def run_e4_mod729_core(internal):
    pts3, idx3, P3 = internal["pts3"], internal["idx3"], internal["P3"]
    pts5, idx5, P5 = internal["pts5"], internal["idx5"], internal["P5"]
    pts6, idx6, P6 = _build_3adic_orbit(729)

    i0_3, i1_3 = idx3[(3, 3, 3)], idx3[(3, 3, 6)]
    i0_5, i1_5 = idx5[(3, 3, 3)], idx5[(3, 3, 6)]
    i0_6, i1_6 = idx6[(3, 3, 3)], idx6[(3, 3, 6)]
    step_keys = ("L", "R", "Linv", "Rinv")
    inv_map = {"L": "Linv", "Linv": "L", "R": "Rinv", "Rinv": "R"}

    schreier_A_words = internal["schreier_A_words"]
    A_pair_to_word = internal["A_pair_to_word"]
    A243_perms = internal["A243_perms"]
    Kp5 = internal["Kp5"]

    B6 = [i0_6, i1_6, idx6[(3, 6, 3)], idx6[(6, 3, 3)], idx6[(3, 6, 15)], idx6[(6, 15, 87)], 6, 7, 8, 9, 10, 11]
    L6_cand_words = []
    for sw in schreier_A_words:
        p2 = _eval_word_on_pts(P5, sw, (i0_5, i1_5))
        rel_w = sw + tuple(inv_map[x] for x in reversed(A_pair_to_word[p2]))
        if _eval_word_on_pts(P6, rel_w, B6) != tuple(B6):
            L6_cand_words.append(rel_w)

    id6 = tuple(range(len(pts6)))
    basis_L6, pivs_L6 = [], []
    scan_order = [i0_6] + [i for i in range(len(pts6)) if i != i0_6]

    def sift_L6(cand):
        cur = cand
        for b_perm, (c_idx, coord) in zip(basis_L6, pivs_L6):
            v_cur = ((pts6[cur[c_idx]][coord] - pts6[c_idx][coord]) // 243) % 3
            if v_cur != 0:
                inv_b = _invp(b_perm)
                for _ in range(v_cur):
                    cur = _comp(inv_b, cur)
        return cur

    def try_add_L6(cand):
        cur = sift_L6(cand)
        if cur == id6:
            return False
        for c_idx in scan_order:
            if cur[c_idx] != c_idx:
                for coord in range(3):
                    val = ((pts6[cur[c_idx]][coord] - pts6[c_idx][coord]) // 243) % 3
                    if val != 0:
                        if val == 2:
                            cur = _comp(cur, cur)
                        basis_L6.append(cur)
                        pivs_L6.append((c_idx, coord))
                        return True
        raise RuntimeError("Unexpected L_6 element")

    basis_B6_vecs, pivs_B6 = [], []

    def try_b6_filter(b6_img):
        cur_v = [((pts6[idx_n][c] - pts6[idx_o][c]) // 243) % 3 for idx_o, idx_n in zip(B6, b6_img) for c in range(3)]
        for bv, pc in zip(basis_B6_vecs, pivs_B6):
            if cur_v[pc] != 0:
                f = cur_v[pc]
                cur_v = [(cur_v[j] - f * bv[j]) % 3 for j in range(len(cur_v))]
        if any(cur_v):
            pc = next(j for j, val in enumerate(cur_v) if val != 0)
            inv_f = 1 if cur_v[pc] == 1 else 2
            basis_B6_vecs.append([(val * inv_f) % 3 for val in cur_v])
            pivs_B6.append(pc)
            return True
        return False

    for rw in L6_cand_words:
        if len(basis_L6) == 7:
            break
        if try_b6_filter(_eval_word_on_pts(P6, rw, B6)):
            assert try_add_L6(_eval_word(P6, rw))

    idx_scan = 0
    while idx_scan < len(basis_L6):
        b = basis_L6[idx_scan]
        idx_scan += 1
        for k in step_keys:
            pk, pki = P6[k], P6[inv_map[k]]
            b6_conj = tuple(pk[b[pki[pt]]] for pt in B6)
            if try_b6_filter(b6_conj):
                try_add_L6(_comp(pk, _comp(b, pki)))

    l6_abelian_exp3 = all(_comp(b, _comp(b, b)) == id6 for b in basis_L6) and all(
        _comp(basis_L6[i], basis_L6[j]) == _comp(basis_L6[j], basis_L6[i])
        for i in range(len(basis_L6))
        for j in range(i + 1, len(basis_L6))
    )
    l6_order = 3 ** len(basis_L6)
    g6_order = len(pts5) * 9 * l6_order

    piv_pts = tuple(sorted({i0_6, i1_6} | set(B6) | {p[0] for p in pivs_L6}))
    piv_pt_pos = {pt_i: pos for pos, pt_i in enumerate(piv_pts)}
    basis_shifts_on_pivs = [
        {pt_i: tuple(((pts6[b[pt_i]][c] - pts6[pt_i][c]) // 243) % 3 for c in range(3)) for pt_i in piv_pts}
        for b in basis_L6
    ]

    def fast_coords_L6(piv_imgs):
        cur_sh = {pt_i: [((pts6[img_i][c] - pts6[pt_i][c]) // 243) % 3 for c in range(3)] for pt_i, img_i in zip(piv_pts, piv_imgs)}
        coeffs = []
        for b_idx, (c_idx, coord) in enumerate(pivs_L6):
            v_cur = cur_sh[c_idx][coord] % 3
            coeffs.append(v_cur)
            if v_cur != 0:
                b_sh = basis_shifts_on_pivs[b_idx]
                for pt_i in piv_pts:
                    bs = b_sh[pt_i]
                    cs = cur_sh[pt_i]
                    for c in range(3):
                        cs[c] = (cs[c] - v_cur * bs[c]) % 3
        assert all(cs == [0, 0, 0] for cs in cur_sh.values())
        return tuple(coeffs)

    h6_idxs = [i for i, b in enumerate(basis_L6) if b[i0_6] == i0_6]
    non_h6_idxs = [i for i in range(len(basis_L6)) if i not in h6_idxs]
    assert len(h6_idxs) == 5 and len(non_h6_idxs) == 2
    h6_cap_l6_basis = [basis_L6[i] for i in h6_idxs]

    proj6to5 = tuple(idx5[(x % 243, y % 243, z % 243)] for (x, y, z) in pts6)
    proj6to3 = tuple(idx3[(x % 27, y % 27, z % 27)] for (x, y, z) in pts6)
    h6_order = 9 * (3 ** len(h6_cap_l6_basis))

    id5 = tuple(range(len(pts5)))
    ord9_elems = [g for g in A243_perms if _ppow(g, 3) != id5]
    e1_5 = ord9_elems[0]
    sub1 = {_comp(_ppow(e1_5, a), _ppow(Kp5, c)) for a in range(9) for c in range(3)}
    e2_5 = next(g for g in ord9_elems if g not in sub1 and len({_comp(_ppow(g, b), u) for b in range(9) for u in sub1}) == 243)

    e1_6 = _eval_word(P6, A_pair_to_word[(e1_5[i0_5], e1_5[i1_5])])
    e2_6 = _eval_word(P6, A_pair_to_word[(e2_5[i0_5], e2_5[i1_5])])
    Kp_raw6 = _eval_word(P6, A_pair_to_word[(Kp5[i0_5], Kp5[i1_5])])
    b_nh0, b_nh1 = basis_L6[non_h6_idxs[0]], basis_L6[non_h6_idxs[1]]
    Kp_6 = next(
        _comp(_ppow(b_nh0, a), _comp(_ppow(b_nh1, b), Kp_raw6))
        for a in range(3)
        for b in range(3)
        if _comp(_ppow(b_nh0, a), _comp(_ppow(b_nh1, b), Kp_raw6))[i0_6] == i0_6
    )

    a6_centralizes_l6 = all(_comp(g, b) == _comp(b, g) for g in (e1_6, e2_6, Kp_6) for b in basis_L6)
    z_gen = next(cm for x_g, y_g in ((e1_6, e2_6), (e1_6, Kp_6), (e2_6, Kp_6)) if (cm := _comm(x_g, y_g)) != id6)
    z_free = (_ppow(z_gen, 3) == id6 and z_gen[i0_6] != i0_6 and _ppow(z_gen, 2)[i0_6] != i0_6)
    C6, C6_inv = P6["C"], P6["Cinv"]
    e1_cube, e2_cube = _ppow(e1_6, 3), _ppow(e2_6, 3)
    cubes_central = all(_comp(z_c, g) == _comp(g, z_c) for z_c in (e1_cube, e2_cube) for g in (e1_6, e2_6, Kp_6))

    l_3Kp = fast_coords_L6(tuple(_ppow(Kp_6, 3)[pt] for pt in piv_pts))
    assert all(l_3Kp[i] == 0 for i in non_h6_idxs)

    h6_ab_rels = [
        [3, 0, 0, 0, 0, 0, 0],
        [0, 3] + [-l_3Kp[i] for i in h6_idxs],
    ] + [[0] * (2 + j) + [3] + [0] * (4 - j) for j in range(5)]
    c_kp_comm = _comm(C6, Kp_6)
    c2_kp = _comp(C6, _comp(c_kp_comm, C6_inv))
    for elem in [c_kp_comm, c2_kp] + [_comm(C6, h_b) for h_b in h6_cap_l6_basis]:
        h6_ab_rels.append([0, 0] + [fast_coords_L6(tuple(elem[pt] for pt in piv_pts))[i] for i in h6_idxs])

    snf_h6_ab = sorted(int(abs(d)) for d in smith_normal_form(sp.Matrix(h6_ab_rels)).diagonal() if abs(d) > 1)
    h6_ab_order = int(sp.prod(snf_h6_ab))
    h6_comm_order = h6_order // h6_ab_order

    pair_to_abc = {}
    for a1 in range(9):
        p1 = _ppow(e1_5, a1)
        for a2 in range(9):
            p12 = _comp(p1, _ppow(e2_5, a2))
            for a3 in range(3):
                tot5 = _comp(p12, _ppow(Kp5, a3))
                pair_to_abc[(tot5[i0_5], tot5[i1_5])] = (a1, a2, a3)
    e1_6_inv_pows = [_invp(_ppow(e1_6, a)) for a in range(9)]
    e2_6_inv_pows = [_invp(_ppow(e2_6, a)) for a in range(9)]
    Kp_6_inv_pows = [_invp(_ppow(Kp_6, a)) for a in range(3)]

    def fast_decomp_A6(piv_imgs):
        a1, a2, a3 = pair_to_abc[(proj6to5[piv_imgs[piv_pt_pos[i0_6]]], proj6to5[piv_imgs[piv_pt_pos[i1_6]]])]
        inv1, inv2, inv3 = e1_6_inv_pows[a1], e2_6_inv_pows[a2], Kp_6_inv_pows[a3]
        return (a1, a2, a3) + fast_coords_L6(tuple(inv3[inv2[inv1[x]]] for x in piv_imgs))

    ten_gens = [e1_6, e2_6, Kp_6] + basis_L6
    l_9e1 = fast_coords_L6(tuple(_ppow(e1_6, 9)[pt] for pt in piv_pts))
    l_9e2 = fast_coords_L6(tuple(_ppow(e2_6, 9)[pt] for pt in piv_pts))
    rel_rows_ab = [
        [9, 0, 0] + [-x for x in l_9e1],
        [0, 9, 0] + [-x for x in l_9e2],
        [0, 0, 3] + [-x for x in l_3Kp],
    ] + [[0] * (3 + j) + [3] + [0] * (6 - j) for j in range(7)]
    for x_g, y_g in ((e1_6, e2_6), (e1_6, Kp_6), (e2_6, Kp_6)):
        cm = _comm(x_g, y_g)
        rel_rows_ab.append([0, 0, 0] + list(fast_coords_L6(tuple(cm[pt] for pt in piv_pts))))

    snf_a6_ab = sorted(int(abs(d)) for d in smith_normal_form(sp.Matrix(rel_rows_ab)).diagonal() if abs(d) > 1)
    a6_ab_order = int(sp.prod(snf_a6_ab))
    a6_order = len(A243_perms) * l6_order
    a6_comm_order = a6_order // a6_ab_order

    center_sub_gens = [e1_cube, e2_cube, _ppow(Kp_6, 3)] + basis_L6
    c_center_10 = [list(fast_decomp_A6(tuple(_comm(C6, z_c)[pt] for pt in piv_pts))) for z_c in center_sub_gens]
    z_gen_10 = [0, 0, 0] + list(fast_coords_L6(tuple(z_gen[pt] for pt in piv_pts)))
    snf_cc_base = [int(abs(d)) for d in smith_normal_form(sp.Matrix(rel_rows_ab[:10] + c_center_10)).diagonal() if d != 0]
    snf_cc_with_z = [int(abs(d)) for d in smith_normal_form(sp.Matrix(rel_rows_ab[:10] + c_center_10 + [z_gen_10])).diagonal() if d != 0]
    a6_derived_in_c_center = bool(z_free and a6_centralizes_l6 and cubes_central and snf_cc_base == snf_cc_with_z)

    rel_rows_cfix = list(rel_rows_ab)
    for idx_g, g in enumerate(ten_gens):
        row = list(fast_decomp_A6(tuple(C6[g[C6_inv[pt]]] for pt in piv_pts)))
        row[idx_g] -= 1
        rel_rows_cfix.append(row)
    snf_a6_cfix = sorted(int(abs(d)) for d in smith_normal_form(sp.Matrix(rel_rows_cfix)).diagonal() if abs(d) > 1)
    a6_cfixed_count = int(sp.prod(snf_a6_cfix))

    cfix_chars_10 = []
    for b_tup in itertools.product((0, 9, 18), repeat=7):
        if any(sum(r[m] * b_tup[m - 3] for m in range(3, 10)) % 27 != 0 for r in rel_rows_ab[10:]):
            continue
        rhs_c2 = sum(l_3Kp[j] * b_tup[j] for j in range(7)) % 27
        rhs_c0 = sum(l_9e1[j] * b_tup[j] for j in range(7)) % 27
        rhs_c1 = sum(l_9e2[j] * b_tup[j] for j in range(7)) % 27
        if rhs_c2 % 3 or rhs_c0 % 9 or rhs_c1 % 9:
            continue
        for c0 in [(rhs_c0 // 9 + 3 * t) % 27 for t in range(9)]:
            for c1 in [(rhs_c1 // 9 + 3 * t) % 27 for t in range(9)]:
                for c2 in [(rhs_c2 // 3 + 9 * t) % 27 for t in range(3)]:
                    vec = (c0, c1, c2) + b_tup
                    if all(sum(r[m] * vec[m] for m in range(10)) % 27 == 0 for r in rel_rows_cfix):
                        cfix_chars_10.append(vec)

    h6_comm_10 = [fast_decomp_A6(tuple(_comm(C6, h)[pt] for pt in piv_pts)) for h in [Kp_6] + h6_cap_l6_basis]
    vanish_on_h6_comm = sum(
        1 for c in cfix_chars_10 if all(sum(c[m] * dec[m] for m in range(10)) % 27 == 0 for dec in h6_comm_10)
    )

    tree3_words = {i0_3: ()}
    dq = deque([i0_3])
    while dq:
        u3 = dq.popleft()
        w = tree3_words[u3]
        for k in step_keys:
            v3 = P3[k][u3]
            if v3 not in tree3_words:
                tree3_words[v3] = w + (k,)
                dq.append(v3)
    tree3_inv_words = {u: tuple(inv_map[x] for x in reversed(w)) for u, w in tree3_words.items()}
    C6_pows_inv_w = [(), ("R", "Linv"), ("L", "Rinv")]

    fixed_C_hols = []
    for u in range(len(pts3)):
        u_img0 = _eval_word_on_pts(P6, tree3_words[u], (i0_6,))[0]
        v = proj6to3[C6[u_img0]]
        if u == v:
            m_i1 = _eval_word_on_pts(P6, tree3_inv_words[v], (C6[_eval_word_on_pts(P6, tree3_words[u], (i1_6,))[0]],))[0]
            img1_3 = proj6to3[m_i1]
            r_c = 0 if img1_3 == i1_3 else (1 if img1_3 == P3["C"][i1_3] else 2)
            s1 = _eval_word_on_pts(P6, C6_pows_inv_w[r_c], piv_pts)
            s2 = _eval_word_on_pts(P6, tree3_words[u], s1)
            s3 = tuple(C6[x] for x in s2)
            s4 = _eval_word_on_pts(P6, tree3_inv_words[v], s3)
            fixed_C_hols.append((u, fast_decomp_A6(s4), r_c))

    by_rest = {}
    for c in cfix_chars_10:
        rest = (c[2],) + tuple(c[3 + i] for i in h6_idxs)
        by_rest.setdefault(rest, []).append(c)

    coset_base_dim = len(pts3)
    h6_cap_a6_order = h6_order // 3
    ext_1d = a6_ab_order // h6_cap_a6_order
    cfix_1d = len(next(iter(by_rest.values())))
    cfree_1d = ext_1d - cfix_1d
    split_3 = [len(pts6) - ext_1d * coset_base_dim, cfree_1d * coset_base_dim, cfix_1d * coset_base_dim]

    base_3cycles = (coset_base_dim - len(fixed_C_hols)) // 3
    j0_core_dims = None
    all_81_ok = True
    ord_le3_cnt = 0
    ord_9_cnt = 0
    for rest, c_list in sorted(by_rest.items()):
        ord_rest = next(k for k in (1, 3, 9) if all((k * x) % 27 == 0 for x in rest))
        for j_ch in (0, 1, 2):
            block_dims = []
            for c in c_list:
                phases = [((sum(c[m] * dec10[m] for m in range(10)) // 3 + 3 * j_ch * r_c) % 9) for (_, dec10, r_c) in fixed_C_hols]
                assert all(p % 3 == 0 for p in phases)
                om_pows = [p // 3 for p in phases]
                block_dims.append([base_3cycles + om_pows.count(q_s) for q_s in (0, 1, 2)])
            tot_216 = [sum(bd[q_s] for bd in block_dims) for q_s in (0, 1, 2)]
            if j_ch == 0:
                if j0_core_dims is None:
                    j0_core_dims = tot_216
                elif tot_216 != j0_core_dims:
                    all_81_ok = False
            else:
                if sorted(tot_216) != sorted(j0_core_dims) or tot_216[j_ch] != max(j0_core_dims):
                    all_81_ok = False
            if ord_rest in (1, 3) and sorted(sorted(bd) for bd in block_dims) == [[23, 23, 26], [24, 24, 24], [24, 24, 24]]:
                ord_le3_cnt += 1
            elif ord_rest == 9 and all(sorted(bd) == [23, 24, 25] for bd in block_dims):
                ord_9_cnt += 1

    e4_holds = bool(
        len(pts6) == 52488
        and g6_order == 114791256
        and l6_abelian_exp3
        and l6_order == 2187
        and h6_order == 2187
        and h6_comm_order == 27
        and snf_h6_ab == [3, 3, 9]
        and a6_order == 531441
        and a6_comm_order == 3
        and a6_derived_in_c_center
        and snf_a6_ab == [3, 3, 3, 3, 9, 9, 27]
        and snf_a6_cfix == [3, 3, 9]
        and a6_cfixed_count == 81
        and len(cfix_chars_10) == 81
        and vanish_on_h6_comm == 81
        and len(by_rest) == 27
        and all(len(v) == 3 for v in by_rest.values())
        and split_3 == [34992, 17280, 216]
        and j0_core_dims == [74, 71, 71]
        and all_81_ok
        and ord_le3_cnt == 27
        and ord_9_cnt == 54
    )
    return {
        "O729_size": len(pts6),
        "G6_order": g6_order,
        "H6_order_comm_ab": [h6_order, h6_comm_order, h6_ab_order],
        "H6_ab_snf": snf_h6_ab,
        "A6_ab_snf": snf_a6_ab,
        "A6_cfixed_snf": snf_a6_cfix,
        "A6_derived_in_C_center": a6_derived_in_c_center,
        "bundle_dim_split": split_3,
        "j0_216_core_dims": j0_core_dims,
        "ord_le3_vs_ord9_bundles": [ord_le3_cnt, ord_9_cnt],
        "e4_holds": e4_holds,
    }


def main():
    verify_ast_clean()
    e1, e2, e3, internal = run_e1_e2_e3_q216_construction()
    e4 = run_e4_mod729_core(internal)
    all_ok = bool(e1["e1_holds"] and e2["e2_holds"] and e3["e3_holds"] and e4["e4_holds"])
    if not all_ok:
        raise AssertionError("One or more construction assertions failed in AGY-C111")

    payload = {
        "card": "AGY-C111",
        "purpose": "Shared Q_216 Clifford-Mackey 72-dim blocks, B_{0,1}^act (Y_a, C_sym), and mod-729 216-core construction (M51)",
        "zero_of_nineteen": True,
        "e1_q216_and_canonical_basis": e1,
        "e2_nine_72dim_blocks_and_holonomies": e2,
        "e3_active_block_Ya_Csym_Kskew": e3,
        "e4_mod729_split_and_216_core": e4,
        "all_controls_passed": all_ok,
    }
    if len(sys.argv) > 1:
        pathlib.Path(sys.argv[1]).write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(
        f"DECISIVE: E1 Q_216_and_basis |O243|={e1['orbit_sizes_k2_k3_k5'][2]} |A243|={e1['A243_order']} "
        f"|K27|={e1['K27_order']} |Q216|={e1['Q216_size']} |G5/K27|={e1['G5_mod_K27_order']} "
        f"Kp_336={e1['Kp_on_336']} e1_ok={e1['e1_holds']}"
    )
    print(
        f"DECISIVE: E2 nine_72dim_blocks count={e2['total_blocks']} dim={e2['block_dim']} "
        f"active_26_23_23={e2['active_26_23_23_coords']} unit_rel_ok={e2['relations_and_unitarity_ok']} "
        f"gauge_ok={e2['gauge_invariance_ok']} e2_ok={e2['e2_holds']}"
    )
    print(
        f"DECISIVE: E3 B01_act_Ya_Csym coord={e3['active_block_coord']} tr_H1={e3['tr_H1_sectors']} "
        f"tr_Kskew2={e3['tr_Kskew2_sectors']} tr_Kskew3={e3['tr_Kskew3_sectors']} "
        f"net_m1_m2={e3['net_tr_Kskew3_m1_m2']} e3_ok={e3['e3_holds']}"
    )
    print(
        f"DECISIVE: E4 mod729_216core H6={e4['H6_order_comm_ab']} split={e4['bundle_dim_split']} "
        f"j0_core={e4['j0_216_core_dims']} bundles_le3_vs_9={e4['ord_le3_vs_ord9_bundles']} "
        f"e4_ok={e4['e4_holds']}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
