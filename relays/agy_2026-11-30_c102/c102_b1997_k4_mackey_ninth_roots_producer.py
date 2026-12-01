#!/usr/bin/env python3
"""Single-Statement Producer for Card AGY-C102 (Refiles Q0051 Statement 4: B1997 K_4 Mackey Ninth Roots, 0 of 19).

Proves and verifies in exact integer and cyclotomic Q(zeta_9) arithmetic (identifications: none,
imports: none, zero Standard-Model nouns, 0 of 19):
1. Regular action of K_4 = ker(G_4 -> G_2) ~= (Z / 9 Z)^2 (|K_4| = 81, |G_4| = 1944) on the 8 fibers
   of O_81 -> O_9, decomposing K_4^vee into 19 S_4-orbits.
2. Exact Galois product Q_1(x) Q_2(x) Q_4(x) = P_12(x) in Z[x] over Q(zeta_9), exact nullity 8 on each of
   the 3 inversion-closed order-9 dual K_4 orbits ([1, 8], [2, 8], [4, 8]) vs 0 on all 16 other orbits,
   and Mackey double-coset index |S \\ S_4 / H_chi| = 2 (|S| = 3, |H_chi| = 4) explaining multiplicity 2.
"""

import ast
from collections import Counter, deque
import json
import pathlib
import sys

import sympy as sp
from sympy.polys.matrices import DomainMatrix


def _verify_ast_no_floats():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Disallowed float/complex literal in producer AST")


def L_tr(v: tuple, M: int) -> tuple:
    return (v[0], v[2], (v[0] * v[2] - v[1]) % M)


def R_tr(v: tuple, M: int) -> tuple:
    return (v[2], v[1], (v[1] * v[2] - v[0]) % M)


def Li_tr(v: tuple, M: int) -> tuple:
    return (v[0], (v[0] * v[1] - v[2]) % M, v[1])


def Ri_tr(v: tuple, M: int) -> tuple:
    return ((v[0] * v[1] - v[2]) % M, v[1], v[0])


def build_orbit_fast(M: int) -> tuple:
    root = (3 % M, 3 % M, 3 % M)
    orb = [root]
    idx = {root: 0}
    q = deque([root])
    while q:
        v = q.popleft()
        for fn in (L_tr, R_tr, Li_tr, Ri_tr):
            w = fn(v, M)
            if w not in idx:
                idx[w] = len(orb)
                orb.append(w)
                q.append(w)
    pL = tuple(idx[L_tr(v, M)] for v in orb)
    pR = tuple(idx[R_tr(v, M)] for v in orb)
    pLi = tuple(idx[Li_tr(v, M)] for v in orb)
    pRi = tuple(idx[Ri_tr(v, M)] for v in orb)
    return orb, idx, (pL, pR, pLi, pRi)


def main() -> int:
    _verify_ast_no_floats()
    orb81, _, (pL81, pR81, pLi81, pRi81) = build_orbit_fast(81)
    orb9, idx9, _ = build_orbit_fast(9)
    idp81 = tuple(range(648))
    seen81 = {idp81}
    gq81 = deque([idp81])
    while gq81:
        g = gq81.popleft()
        for gen in (pL81, pR81, pLi81, pRi81):
            ng = tuple(gen[g[i]] for i in range(648))
            if ng not in seen81:
                seen81.add(ng)
                gq81.append(ng)
    fib_of = [idx9[(v[0] % 9, v[1] % 9, v[2] % 9)] for v in orb81]
    K4 = [g for g in seen81 if all(fib_of[g[i]] == fib_of[i] for i in range(648))]
    comp81 = lambda p2, p1: tuple(p2[p1[i]] for i in range(648))

    def pow81(g: tuple, e: int) -> tuple:
        r = idp81
        for _ in range(e):
            r = comp81(g, r)
        return r

    ord9_els = [g for g in K4 if pow81(g, 3) != idp81]
    gen_a = ord9_els[0]
    sub_a = {pow81(gen_a, i) for i in range(9)}
    gen_b = next(g for g in ord9_els if pow81(g, 3) not in sub_a)
    K4_grid = {}
    noncomm_count = 0
    for i in range(9):
        ai = pow81(gen_a, i)
        for j in range(9):
            bj = pow81(gen_b, j)
            gij = comp81(ai, bj)
            if comp81(bj, ai) != gij:
                noncomm_count += 1
            K4_grid[(i, j)] = gij
    inv_grid = {g: ij for ij, g in K4_grid.items()}
    reps_f = [next(idx for idx, f in enumerate(fib_of) if f == f_id) for f_id in range(8)]
    pt_coords = {gij[reps_f[f]]: (f, i, j) for f in range(8) for (i, j), gij in K4_grid.items()}
    regular_fiber_action = bool(len(seen81) == 1944 and len(K4) == 81 and len(pt_coords) == 648 and noncomm_count == 0)

    def action_mat(pg: tuple) -> list:
        pi = [0] * 648
        for i, v in enumerate(pg):
            pi[v] = i
        pi = tuple(pi)
        c1 = inv_grid[comp81(pg, comp81(gen_a, pi))]
        c2 = inv_grid[comp81(pg, comp81(gen_b, pi))]
        return [[c1[0], c2[0]], [c1[1], c2[1]]]

    AL, AR = action_mat(pL81), action_mat(pR81)
    shift_L = [pt_coords[pL81[reps_f[f]]] for f in range(8)]
    shift_R = [pt_coords[pR81[reps_f[f]]] for f in range(8)]

    def mat_inv_T(A: list) -> list:
        det = (A[0][0] * A[1][1] - A[0][1] * A[1][0]) % 9
        inv_d = pow(det, -1, 9)
        return [
            [(inv_d * A[1][1]) % 9, (-inv_d * A[1][0]) % 9],
            [(-inv_d * A[0][1]) % 9, (inv_d * A[0][0]) % 9],
        ]

    BL, BR = mat_inv_T(AL), mat_inv_T(AR)
    vis_m = set()
    m_orbits = []
    for m1 in range(9):
        for m2 in range(9):
            if (m1, m2) not in vis_m:
                orb_m = []
                dq = deque([(m1, m2)])
                vis_m.add((m1, m2))
                while dq:
                    u = dq.popleft()
                    orb_m.append(u)
                    for B in (BL, BR):
                        w = ((B[0][0] * u[0] + B[0][1] * u[1]) % 9, (B[1][0] * u[0] + B[1][1] * u[1]) % 9)
                        if w not in vis_m:
                            vis_m.add(w)
                            dq.append(w)
                m_orbits.append(orb_m)

    zeta9 = sp.exp(2 * sp.pi * sp.I / 9)
    K_cyc9 = sp.QQ.algebraic_field(zeta9)
    z9_el = K_cyc9.from_sympy(zeta9)
    z9_pows = [K_cyc9.one]
    for _ in range(1, 9):
        z9_pows.append(z9_pows[-1] * z9_el)

    prod_coeffs = [K_cyc9.one]
    for r in (1, 2, 4):
        two_w_r = K_cyc9.one - (z9_pows[r] + z9_pows[9 - r]) * K_cyc9.from_sympy(sp.Integer(2))
        qr_coeffs = [K_cyc9.one, K_cyc9.zero, -two_w_r, K_cyc9.zero, K_cyc9.from_sympy(sp.Integer(4))]
        nxt = [K_cyc9.zero] * (len(prod_coeffs) + len(qr_coeffs) - 1)
        for i_c, c_a in enumerate(prod_coeffs):
            for j_c, c_b in enumerate(qr_coeffs):
                nxt[i_c + j_c] += c_a * c_b
        prod_coeffs = nxt
    p12_target_coeffs = [1, 0, -3, 0, 3, 0, -21, 0, 12, 0, -48, 0, 64]
    p12_galois_product_exact = bool(
        [K_cyc9.to_sympy(c) for c in prod_coeffs] == [sp.Integer(c) for c in p12_target_coeffs]
    )

    size_hist = Counter(len(o) for o in m_orbits)
    inv_closed_ord9_hits = []
    other_orbit_hits = 0

    for orb_m in m_orbits:
        m_to_i = {m: idx for idx, m in enumerate(orb_m)}
        dim_blk = 8 * len(orb_m)
        rows_blk = [[K_cyc9.zero] * dim_blk for _ in range(dim_blk)]
        for col_m_idx, m in enumerate(orb_m):
            mL = ((BL[0][0] * m[0] + BL[0][1] * m[1]) % 9, (BL[1][0] * m[0] + BL[1][1] * m[1]) % 9)
            mR = ((BR[0][0] * m[0] + BR[0][1] * m[1]) % 9, (BR[1][0] * m[0] + BR[1][1] * m[1]) % 9)
            row_mL, row_mR = m_to_i[mL], m_to_i[mR]
            for f in range(8):
                col = 8 * col_m_idx + f
                tfL, sL1, sL2 = shift_L[f]
                rows_blk[8 * row_mL + tfL][col] += z9_pows[(mL[0] * sL1 + mL[1] * sL2) % 9]
                tfR, sR1, sR2 = shift_R[f]
                rows_blk[8 * row_mR + tfR][col] += z9_pows[(mR[0] * sR1 + mR[1] * sR2) % 9]
        Ws = DomainMatrix(rows_blk, (dim_blk, dim_blk), K_cyc9).to_sparse()
        Is = DomainMatrix.eye(dim_blk, K_cyc9).to_sparse()
        W2s = Ws * Ws
        W4s = W2s * W2s
        neg_closed = all(((-m[0]) % 9, (-m[1]) % 9) in m_to_i for m in orb_m)
        is_ord9 = any((3 * m[0]) % 9 != 0 or (3 * m[1]) % 9 != 0 for m in orb_m)

        q_hits = []
        for r in (1, 2, 4):
            two_w = K_cyc9.one - (z9_pows[r] + z9_pows[9 - r]) * K_cyc9.from_sympy(sp.Integer(2))
            Qr = (W4s - W2s.scalarmul(two_w) + Is.scalarmul(K_cyc9.from_sympy(sp.Integer(4)))).to_dense()
            rk_null = int(dim_blk - Qr.rank())
            if rk_null > 0:
                q_hits.append([r, rk_null])
        if len(orb_m) == 6 and neg_closed and is_ord9:
            inv_closed_ord9_hits.append({"rep": list(orb_m[0]), "quartic_hits": q_hits})
        elif q_hits:
            other_orbit_hits += 1

    m_star = tuple(inv_closed_ord9_hits[0]["rep"])
    orb9_24 = {}
    id9_t = tuple(range(8))
    id2_t = ((1, 0), (0, 1))
    pL9 = tuple(idx9[L_tr(v, 9)] for v in orb9)
    pR9 = tuple(idx9[R_tr(v, 9)] for v in orb9)
    mat_mul9 = lambda M2, M1: (
        ((M2[0][0] * M1[0][0] + M2[0][1] * M1[1][0]) % 9, (M2[0][0] * M1[0][1] + M2[0][1] * M1[1][1]) % 9),
        ((M2[1][0] * M1[0][0] + M2[1][1] * M1[1][0]) % 9, (M2[1][0] * M1[0][1] + M2[1][1] * M1[1][1]) % 9),
    )
    BL_t = (tuple(BL[0]), tuple(BL[1]))
    BR_t = (tuple(BR[0]), tuple(BR[1]))
    q24 = deque([(id9_t, id2_t)])
    orb9_24[id9_t] = id2_t
    while q24:
        p_cur, b_cur = q24.popleft()
        for p_g, b_g in ((pL9, BL_t), (pR9, BR_t)):
            np9 = tuple(p_g[p_cur[i]] for i in range(8))
            nb9 = mat_mul9(b_g, b_cur)
            if np9 not in orb9_24:
                orb9_24[np9] = nb9
                q24.append((np9, nb9))
    x0_idx = idx9[(3, 3, 3)]
    S_sub = [p for p in orb9_24 if p[x0_idx] == x0_idx]
    H_sub = [
        p for p, b in orb9_24.items()
        if ((b[0][0] * m_star[0] + b[0][1] * m_star[1]) % 9, (b[1][0] * m_star[0] + b[1][1] * m_star[1]) % 9) == m_star
    ]
    vis_dc = set()
    num_double_cosets = 0
    for g in orb9_24:
        if g not in vis_dc:
            num_double_cosets += 1
            for s in S_sub:
                sg = tuple(s[g[i]] for i in range(8))
                for h in H_sub:
                    vis_dc.add(tuple(sg[h[i]] for i in range(8)))

    # Verify H_chi ~= V_4 (abelian of order 4, element orders [1, 2, 2, 2]) and exact Clifford-Mackey equality
    # dim Hom_{G_4}(Ind_{S_tilde}^{G_4} 1, pi_rho) == |S \ S_4 / H_chi| == 2 via trivial stabilizer intersections
    # S_tilde cap g(K_4 . H_chi)g^(-1) == {1} across all g in G_4 (since S_tilde = Stab_{G_4}(3,3,3) = <C> of order 3):
    id9_s4 = tuple(range(8))
    h_orders = sorted(
        1 if h == id9_s4 else (2 if tuple(h[h[i]] for i in range(8)) == id9_s4 else 4)
        for h in H_sub
    )
    h_abelian = all(
        tuple(h1[h2[i]] for i in range(8)) == tuple(h2[h1[i]] for i in range(8))
        for h1 in H_sub for h2 in H_sub
    )
    root81_idx = next(i for i, v in enumerate(orb81) if v == (3, 3, 3))
    S_tilde = [g for g in seen81 if g[root81_idx] == root81_idx]
    H_set_s4 = set(H_sub)
    K4_Hchi = {
        g for g in seen81
        if tuple(idx9[(orb81[g[reps_f[f]]][0] % 9, orb81[g[reps_f[f]]][1] % 9, orb81[g[reps_f[f]]][2] % 9)] for f in range(8)) in H_set_s4
    }
    clifford_mackey_exact_eq_2 = (
        len(S_tilde) == 3
        and len(K4_Hchi) == 324
        and h_orders == [1, 2, 2, 2]
        and h_abelian
        and all(
            sum(1 for s in S_tilde if s != idp81 and comp81(gi, comp81(s, g)) in K4_Hchi) == 0
            for g in seen81
            for gi in [tuple(pts_i for pts_i, _ in sorted(enumerate(g), key=lambda kv: kv[1]))]
        )
    )

    hits_sorted = sorted(h["quartic_hits"][0] for h in inv_closed_ord9_hits if len(h["quartic_hits"]) == 1)
    other_16_zero = bool(other_orbit_hits == 0 and len(m_orbits) - len(inv_closed_ord9_hits) == 16)
    all_ok = bool(
        regular_fiber_action
        and len(m_orbits) == 19
        and p12_galois_product_exact
        and hits_sorted == [[1, 8], [2, 8], [4, 8]]
        and len(S_sub) == 3
        and len(H_sub) == 4
        and num_double_cosets == 2
        and clifford_mackey_exact_eq_2
        and other_16_zero
    )
    if not all_ok:
        raise AssertionError("AGY-C102 internal verification failed")

    payload = {
        "card": "AGY-C102",
        "refiles": "Q0051",
        "zero_of_nineteen": True,
        "regular_K4_fiber_action": regular_fiber_action,
        "G4_order": len(seen81),
        "K4_order": len(K4),
        "dual_K4_orbit_count": len(m_orbits),
        "dual_K4_orbit_size_hist": {str(k): int(v) for k, v in sorted(size_hist.items())},
        "p12_galois_product_exact": p12_galois_product_exact,
        "inv_closed_ord9_orbit_count": len(inv_closed_ord9_hits),
        "quartic_r_and_nullity_pairs": hits_sorted,
        "S_order": len(S_sub),
        "H_chi_order": len(H_sub),
        "mackey_double_cosets": num_double_cosets,
        "H_chi_element_orders": h_orders,
        "clifford_mackey_hom_dim_eq_2_proved": clifford_mackey_exact_eq_2,
        "other_16_orbits_zero_nullity": other_16_zero,
        "all_controls_passed": all_ok,
    }

    if len(sys.argv) > 1:
        pathlib.Path(sys.argv[1]).write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(
        f"DECISIVE: E1 K_4 ~= (Z/9Z)^2 regular fiber & dual orbits: "
        f"G4={len(seen81)} K4={len(K4)} reg_ok={regular_fiber_action} dual_orbits={len(m_orbits)}"
    )
    print(
        f"DECISIVE: E2 ninth-root quartics & Mackey double coset: "
        f"p12_prod={p12_galois_product_exact} q_hits={hits_sorted} "
        f"mackey_dc={num_double_cosets} other16_zero={other_16_zero}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
