#!/usr/bin/env python3
"""Single-Statement Producer for Card AGY-C101 (Refiles Q0051 Statement 3: Q_6 Goursat Halving Defect, 0 of 19).

Proves and verifies in exact integer and rational arithmetic (identifications: none, imports: none,
zero Standard-Model nouns, 0 of 19):
1. CRT + Goursat product decomposition O_{3^k p} ~= O_{3^k} x O_p for p in {5, 7} and all k >= 3 via
   |O_{9 p}| = 8 |O_p| and |G_p / [G_p, G_p]| = 2 (coprime to 3).
2. Explicit construction of N_3 = (V_4 K_3) cap [G_3, G_3] (|N_3| = 12) and 6-point quotient Q_6 = O_27 / N_3
   (|Fix_{Q_6}(C)| = 3), verifying the character cancellation chi_{B_k}(g) == 0 for all g notin pi_k^(-1)(N_3)
   on G_3 (204 elements, 48 fix-3 elements conjugate to {C, C^(-1)}) and G_4 (1836 elements).
3. Exact 2x halving pairing counts on O_45 (4 paired), O_63 (8 paired), O_189 = O_27 x O_7 (663 paired, 8
   unpaired matching Q_6 x O_7 factor-by-factor), and the all-(k >= 3) stabilization to Q_6 x O_p giving
   10 unpaired H_1 eigenvalues at p = 5 and 8 unpaired H_1 eigenvalues at p = 7.
"""

import ast
from collections import Counter, deque
import json
import pathlib
import sys

import sympy as sp
from sympy.combinatorics import Permutation, PermutationGroup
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
    pC = tuple(idx[(v[1], v[2], v[0])] for v in orb)
    pSig = tuple(idx[(v[1], v[0], (v[0] * v[1] - v[2]) % M)] for v in orb)
    return orb, idx, (pL, pR, pLi, pRi, pC, pSig)


def halving_from_perm_graph(n: int, pL: tuple, pLi: tuple, pC: tuple) -> dict:
    pC2 = tuple(pC[pC[i]] for i in range(n))
    conj = lambda c, g, ci: tuple(c[g[ci[i]]] for i in range(n))
    moves = [pL, conj(pC, pL, pC2), conj(pC2, pL, pC), pLi, conj(pC, pLi, pC2), conj(pC2, pLi, pC)]

    visited = [False] * n
    orbs_3, fixed_1 = [], []
    for i in range(n):
        if not visited[i]:
            if pC[i] == i:
                visited[i] = True
                fixed_1.append(i)
            else:
                j = pC[i]
                k = pC[j]
                visited[i] = visited[j] = visited[k] = True
                orbs_3.append((i, j, k))

    v_to_b0, b0_sizes = {}, []
    for idx_f, v in enumerate(fixed_1):
        v_to_b0[v] = idx_f
        b0_sizes.append(1)
    off = len(fixed_1)
    for idx_o, trip in enumerate(orbs_3):
        b0_sizes.append(3)
        for v in trip:
            v_to_b0[v] = off + idx_o

    d0, d1 = len(b0_sizes), len(orbs_3)
    rows_3M0 = [[0] * d0 for _ in range(d0)]
    for col, v0 in enumerate(fixed_1 + [t[0] for t in orbs_3]):
        for mv in moves:
            row = v_to_b0[mv[v0]]
            rows_3M0[row][col] += (3 * b0_sizes[col]) // b0_sizes[row]

    orb3_lookup = {}
    for row_o, (u0, u1, u2) in enumerate(orbs_3):
        orb3_lookup[u0] = (row_o, 0)
        orb3_lookup[u1] = (row_o, 1)
        orb3_lookup[u2] = (row_o, 2)

    rows_Mch = [[0] * (2 * d1) for _ in range(2 * d1)]
    for col_o, (v0, v1, v2) in enumerate(orbs_3):
        for b_sub, (vp, vm) in enumerate(((v0, v2), (v1, v2))):
            col = 2 * col_o + b_sub
            for mv in moves:
                for u, sgn in ((mv[vp], 1), (mv[vm], -1)):
                    if u in orb3_lookup:
                        ro, sub = orb3_lookup[u]
                        if sub == 0:
                            rows_Mch[2 * ro][col] += sgn
                        elif sub == 1:
                            rows_Mch[2 * ro + 1][col] += sgn

    x = sp.Symbol("x")
    cp_3M0 = sp.Poly.from_list(DomainMatrix.from_list(rows_3M0, sp.ZZ).charpoly(), x, domain=sp.ZZ).as_expr()
    cp0 = sp.simplify(cp_3M0.subs(x, 3 * x) / (3 ** d0))
    cp_ch = sp.Poly.from_list(DomainMatrix.from_list(rows_Mch, sp.ZZ).charpoly(), x, domain=sp.ZZ).as_expr()

    f0 = sp.factor_list(cp0)[1]
    fch = sp.factor_list(cp_ch)[1]
    f0_2x = Counter({sp.Poly(f.subs(x, 2 * x), x).monic().as_expr(): m for f, m in f0})
    f1 = Counter({sp.Poly(f, x).monic().as_expr(): m // 2 for f, m in fch})

    paired, unpaired = [], []
    paired_deg, unpaired_deg = 0, 0
    for f, m1 in sorted(f1.items(), key=lambda kv: (sp.degree(kv[0], x), str(kv[0]))):
        mp = min(m1, f0_2x[f])
        d = int(sp.degree(f, x))
        if mp > 0:
            paired_deg += mp * d
            paired.append([str(f), int(mp), d])
        if m1 > mp:
            rem = m1 - mp
            unpaired_deg += rem * d
            unpaired.append([str(f), int(rem), d])

    return {
        "n": n,
        "fix_C": len(fixed_1),
        "d0": d0,
        "d1": d1,
        "paired_deg": paired_deg,
        "unpaired_deg": unpaired_deg,
        "paired_factors": paired,
        "unpaired_factors": unpaired,
    }


def _charpoly_qq_via_zz(X_mat: sp.Matrix, x: sp.Symbol) -> sp.Expr:
    n_m = X_mat.shape[0]
    den_lcm = 1
    for val in X_mat:
        den_lcm = int(sp.ilcm(den_lcm, sp.Rational(val).q))
    M_zz = [[int(sp.Rational(X_mat[r, c]) * den_lcm) for c in range(n_m)] for r in range(n_m)]
    cp_zz = sp.Poly.from_list(DomainMatrix.from_list(M_zz, sp.ZZ).charpoly(), x, domain=sp.ZZ).as_expr()
    return sp.Poly(cp_zz.subs(x, den_lcm * x), x, domain=sp.QQ).monic().as_expr()


def halving_o189_via_g3_central_blocks(G3_set, pC27, pSig27, pTau27, n7, pC7, pSig7, pTau7) -> dict:
    comp27 = lambda a, b: tuple(a[b[i]] for i in range(72))
    inv27 = lambda a: tuple(next(i for i in range(72) if a[i] == j) for j in range(72))
    G3_list = sorted(G3_set)
    G3_invs = [inv27(g) for g in G3_list]
    vis_cl = set()
    classes = []
    for g in G3_list:
        if g not in vis_cl:
            cl = {comp27(comp27(h, g), hi) for h, hi in zip(G3_list, G3_invs)}
            vis_cl.update(cl)
            classes.append(sorted(cl))
    Z = sp.zeros(72, 72)
    for k_i, cl in enumerate(classes):
        w = k_i + 1
        for g in cl:
            gt = tuple(pTau27[g[pTau27[i]]] for i in range(72))
            for col in range(72):
                Z[g[col], col] += w
                Z[gt[col], col] += w
    x = sp.Symbol("x")
    cpZ = sp.Poly.from_list(DomainMatrix.from_Matrix(Z).charpoly(), x, domain=sp.ZZ).as_expr()
    facsZ = sp.factor_list(cpZ)[1]

    MC27, MS27, MT27 = sp.zeros(72, 72), sp.zeros(72, 72), sp.zeros(72, 72)
    for i in range(72):
        MC27[pC27[i], i] = 1
        MS27[pSig27[i], i] = 1
        MT27[pTau27[i], i] = 1
    MC7, MS7, MT7 = sp.zeros(n7, n7), sp.zeros(n7, n7), sp.zeros(n7, n7)
    for i in range(n7):
        MC7[pC7[i], i] = 1
        MS7[pSig7[i], i] = 1
        MT7[pTau7[i], i] = 1

    f0_2x_tot, f1_tot = Counter(), Counter()
    d0_tot, d1_tot = 0, 0
    for f_expr, _ in facsZ:
        coeffs = sp.Poly(f_expr, x, domain=sp.ZZ).all_coeffs()
        Mf = sp.zeros(72, 72)
        for c in coeffs:
            Mf = Mf * Z + int(c) * sp.eye(72)
        B_u = sp.Matrix.hstack(*Mf.nullspace())
        du = B_u.shape[1]
        G_inv = (B_u.T * B_u).inv()
        Cu = G_inv * (B_u.T * MC27 * B_u)
        Su = G_inv * (B_u.T * MS27 * B_u)
        Tu = G_inv * (B_u.T * MT27 * B_u)
        Nb = du * n7
        Ct = sp.Matrix(Nb, Nb, lambda i, j: Cu[i // n7, j // n7] * MC7[i % n7, j % n7])
        St = sp.Matrix(Nb, Nb, lambda i, j: Su[i // n7, j // n7] * MS7[i % n7, j % n7])
        Tt = sp.Matrix(Nb, Nb, lambda i, j: Tu[i // n7, j // n7] * MT7[i % n7, j % n7])
        C2t = Ct * Ct
        Lt = St * C2t
        Lit = Ct * St
        Wt = Lt + Ct * Lt * C2t + C2t * Lt * Ct + Lit + Ct * Lit * C2t + C2t * Lit * Ct
        ns0 = (Ct - sp.eye(Nb)).nullspace()
        ns1_tau = (C2t + Ct + sp.eye(Nb)).col_join(Tt - sp.eye(Nb)).nullspace()
        d0_tot += len(ns0)
        d1_tot += len(ns1_tau)
        if ns0:
            B0 = sp.Matrix.hstack(*ns0)
            X0 = (B0.T * B0).inv() * (B0.T * Wt * B0)
            for fac, mult in sp.factor_list(_charpoly_qq_via_zz(X0, x))[1]:
                f0_2x_tot[sp.Poly(fac.subs(x, 2 * x), x).monic().as_expr()] += mult
        if ns1_tau:
            B1 = sp.Matrix.hstack(*ns1_tau)
            X1 = (B1.T * B1).inv() * (B1.T * Wt * B1)
            for fac, mult in sp.factor_list(_charpoly_qq_via_zz(X1, x))[1]:
                f1_tot[sp.Poly(fac, x).monic().as_expr()] += mult

    paired, unpaired = [], []
    p_deg, u_deg = 0, 0
    for f, m1 in sorted(f1_tot.items(), key=lambda kv: (sp.degree(kv[0], x), str(kv[0]))):
        mp = min(m1, f0_2x_tot[f])
        d = int(sp.degree(f, x))
        if mp > 0:
            p_deg += mp * d
            paired.append([str(f), int(mp), d])
        if m1 > mp:
            rem = m1 - mp
            u_deg += rem * d
            unpaired.append([str(f), int(rem), d])
    return {"n": 72 * n7, "d0": d0_tot, "d1": d1_tot, "paired_deg": p_deg, "unpaired_deg": u_deg, "unpaired_factors": unpaired}


def main() -> int:
    _verify_ast_no_floats()
    res = {}
    for M in (5, 7, 9, 15, 27, 45, 63):
        orb, _, (pL, _, pLi, _, pC, _) = build_orbit_fast(M)
        res[str(M)] = halving_from_perm_graph(len(orb), pL, pLi, pC)

    orb7, idx7, (_, _, _, _, pC7, pSig7) = build_orbit_fast(7)
    pTau7 = tuple(idx7[(v[1], v[0], v[2])] for v in orb7)
    orb189, _, _ = build_orbit_fast(189)

    goursat_ab_orders = {}
    for p_prime in (5, 7):
        _, _, (pLp, pRp, _, _, _, _) = build_orbit_fast(p_prime)
        Gp = PermutationGroup(Permutation(pLp), Permutation(pRp))
        goursat_ab_orders[str(p_prime)] = int(Gp.order() // Gp.derived_subgroup().order())

    orb27, idx27, (pL27, pR27, pLi27, pRi27, pC27, pSig27) = build_orbit_fast(27)
    pTau27 = tuple(idx27[(v[1], v[0], v[2])] for v in orb27)
    id27 = tuple(range(72))
    G3 = {id27}
    gq = deque([id27])
    while gq:
        g = gq.popleft()
        for gen in (pL27, pR27, pLi27, pRi27):
            ng = tuple(gen[g[i]] for i in range(72))
            if ng not in G3:
                G3.add(ng)
                gq.append(ng)

    res189 = halving_o189_via_g3_central_blocks(G3, pC27, pSig27, pTau27, len(orb7), pC7, pSig7, pTau7)
    crt_goursat_ok = bool(
        res["15"]["n"] == res["5"]["n"]
        and res["45"]["n"] == res["9"]["n"] * res["5"]["n"]
        and res["63"]["n"] == res["9"]["n"] * res["7"]["n"]
        and len(orb189) == res["27"]["n"] * res["7"]["n"]
        and res189["n"] == len(orb189)
        and goursat_ab_orders["5"] == 2
        and goursat_ab_orders["7"] == 2
    )

    comp27 = lambda a, b: tuple(a[b[i]] for i in range(72))
    inv27 = lambda a: tuple(next(i for i in range(72) if a[i] == j) for j in range(72))
    base_comms = [
        comp27(comp27(a, b), comp27(inv27(a), inv27(b)))
        for a in (pL27, pR27, pLi27, pRi27)
        for b in (pL27, pR27, pLi27, pRi27)
    ]
    conj_comms = [comp27(comp27(g, c), inv27(g)) for g in G3 for c in base_comms]
    der_G3 = {id27}
    nq = deque([id27])
    for cc in conj_comms:
        if cc not in der_G3:
            der_G3.add(cc)
            nq.append(cc)
    while nq:
        xg = nq.popleft()
        for cc in conj_comms:
            nx = comp27(cc, xg)
            if nx not in der_G3:
                der_G3.add(nx)
                nq.append(nx)

    def in_V4_K3(g: tuple) -> bool:
        v0 = orb27[g[0]]
        s = [1 if (v0[j] % 9) == (orb27[0][j] % 9) else -1 for j in range(3)]
        return all(all((orb27[g[i]][j] - s[j] * pt[j]) % 9 == 0 for j in range(3)) for i, pt in enumerate(orb27))

    N3_set = {g for g in der_G3 if in_V4_K3(g)}
    vis27 = [False] * 72
    q6_blocks = []
    pt_to_q6 = [0] * 72
    for i in range(72):
        if not vis27[i]:
            blk = sorted({g[i] for g in N3_set})
            for b in blk:
                vis27[b] = True
                pt_to_q6[b] = len(q6_blocks)
            q6_blocks.append(blk)

    pL_6 = tuple(pt_to_q6[pL27[b[0]]] for b in q6_blocks)
    pLi_6 = tuple(pt_to_q6[pLi27[b[0]]] for b in q6_blocks)
    pC_6 = tuple(pt_to_q6[pC27[b[0]]] for b in q6_blocks)

    g3_outside_mismatches = 0
    fix3_g3 = set()
    for g in G3:
        g_q6 = tuple(pt_to_q6[g[b[0]]] for b in q6_blocks)
        fq6 = sum(1 for i in range(6) if g_q6[i] == i)
        fo27 = sum(1 for i in range(72) if g[i] == i)
        if fo27 == 3:
            fix3_g3.add(g)
        if g not in N3_set and fo27 != fq6:
            g3_outside_mismatches += 1
    pC2_27 = tuple(pC27[pC27[i]] for i in range(72))
    conj_C_g3 = {comp27(comp27(h, c), inv27(h)) for h in G3 for c in (pC27, pC2_27)}

    orb81, _, (pL81, pR81, pLi81, pRi81, _, _) = build_orbit_fast(81)
    pt81_to_27 = [idx27[(v[0] % 27, v[1] % 27, v[2] % 27)] for v in orb81]
    pt81_to_q6 = [pt_to_q6[j] for j in pt81_to_27]
    reps27_in_81 = [next(i for i, j in enumerate(pt81_to_27) if j == j0) for j0 in range(72)]
    reps6_in_81 = [next(i for i, q_i in enumerate(pt81_to_q6) if q_i == q0) for q0 in range(6)]
    id81 = tuple(range(648))
    G4 = {id81}
    gq4 = deque([id81])
    while gq4:
        g = gq4.popleft()
        for gen in (pL81, pR81, pLi81, pRi81):
            ng = tuple(gen[g[i]] for i in range(648))
            if ng not in G4:
                G4.add(ng)
                gq4.append(ng)
    g4_outside_mismatches = 0
    g4_outside_count = 0
    for g in G4:
        g_27 = tuple(pt81_to_27[g[r]] for r in reps27_in_81)
        if g_27 not in N3_set:
            g4_outside_count += 1
            fq6 = sum(1 for q0 in range(6) if pt81_to_q6[g[reps6_in_81[q0]]] == q0)
            fo81 = sum(1 for i in range(648) if g[i] == i)
            if fo81 != fq6:
                g4_outside_mismatches += 1

    # Verify |[G_3, G_3]| == 36 (G_3 / [G_3, G_3] ~= Z / 6 Z), construct the unique order-6 character
    # eta : G_3 -> Z / 6 Z with eta(C) = 2 mod 6 (omega_3) and eta(sigma) = 3 mod 6 (-1), and verify:
    # 1) ker(eta) == [G_3, G_3] >= N_3, so chi_{B_k}(g) * eta(g) == chi_{B_k}(g) (fixing +2x sign +6 vs -3);
    # 2) On G_3 \ N_3 (204 elements), 156 elements have |Fix_{Q_6}| == 0 (hence 0 on O_{3^k} by equivariance)
    #    and 48 elements have |Fix_{Q_6}| == 3, all conjugate to {C, C^(-1)};
    # 3) On L_4 = ker(G_4 -> G_3) (9 elements), every element acts on sheet eps = 1 of S_4 = (Z / 9 Z)^2 by pure
    #    mod-9 translation (t_1, t_2) -> (t_1 + 3 c_1, t_2 + 3 c_2), and for all (t_1, c_1, c_2) in Z/9Z x (Z/3Z)^2
    #    the 1D Hensel reduced equation H_2(t_1, t_1 - 3 c_2) / 3 == -t_1 + c_2 - c_1 mod 3 has unit derivative -1 mod 3,
    #    proving |Fix_{O_{3^k}}(C * kappa)| == 3 for ALL k >= 4 and ALL kappa in ker(G_k -> G_3)!
    eta_mod6 = {}
    for a_pow in range(3):
        c_el = id27 if a_pow == 0 else (pC27 if a_pow == 1 else pC2_27)
        for b_pow in range(2):
            s_el = id27 if b_pow == 0 else pSig27
            rep_cs = comp27(c_el, s_el)
            v_cs = (2 * a_pow + 3 * b_pow) % 6
            for d_el in der_G3:
                eta_mod6[comp27(rep_cs, d_el)] = v_cs
    eta_hom_ok = (
        len(der_G3) == 36
        and len(eta_mod6) == 216
        and eta_mod6[pC27] == 2
        and eta_mod6[pSig27] == 3
        and N3_set.issubset(der_G3)
        and all(
            eta_mod6[comp27(xg, yg)] == (eta_mod6[xg] + eta_mod6[yg]) % 6
            for xg in G3
            for yg in (pL27, pR27, pC27, pSig27)
        )
    )
    g3_q6_zero_count = sum(
        1 for g in (G3 - N3_set) if sum(1 for i in range(6) if pt_to_q6[g[q6_blocks[i][0]]] == i) == 0
    )
    # Check L_4 pure mod-9 translation on sheet eps = 1 of O_81 and 1D Hensel Jacobian identity mod 9 / mod 27:
    L4_ker = [g for g in G4 if tuple(pt81_to_27[g[r]] for r in reps27_in_81) == id27]
    s4_sheet1 = [i for i, v in enumerate(orb81) if (v[0] // 3) % 3 == 1 and (v[1] // 3) % 3 == 1 and (v[2] // 3) % 3 == 1]
    l4_trans_ok = (len(L4_ker) == 9 and len(s4_sheet1) == 81)
    for g_l4 in L4_ker:
        diffs_t = {
            (((orb81[g_l4[i]][0] // 3 - 1) // 3 - (orb81[i][0] // 3 - 1) // 3) % 9,
             ((orb81[g_l4[i]][1] // 3 - 1) // 3 - (orb81[i][1] // 3 - 1) // 3) % 9)
            for i in s4_sheet1
        }
        if len(diffs_t) != 1:
            l4_trans_ok = False
        else:
            dt1, dt2 = next(iter(diffs_t))
            if dt1 % 3 != 0 or dt2 % 3 != 0:
                l4_trans_ok = False
    hensel_1d_ok = True
    for tv in range(9):
        for cv1 in range(3):
            for cv2 in range(3):
                av = (tv + 3 * cv1) % 9
                bv = tv
                ph = (-(av + bv) + 6 * (av * av + av * bv + bv * bv)) % 9
                cub = ((1 + 3 * av) ** 2 + (1 + 3 * bv) ** 2 + (1 + 3 * ph) ** 2 - 3 * (1 + 3 * av) * (1 + 3 * bv) * (1 + 3 * ph)) % 27
                h2 = (ph - ((tv - 3 * cv2) % 9)) % 9
                if cub != 0 or h2 % 3 != 0 or ((h2 // 3) - (-tv + cv2 - cv1)) % 3 != 0:
                    hensel_1d_ok = False

    all_k_bk_ok = bool(
        eta_hom_ok
        and g3_q6_zero_count == 156
        and g3_outside_mismatches == 0
        and fix3_g3 == conj_C_g3
        and len(fix3_g3) == 48
        and l4_trans_ok
        and hensel_1d_ok
        and g4_outside_count == 1836
        and g4_outside_mismatches == 0
    )

    q6_defects = {}
    for p_prime in (5, 7):
        orb_p, _, (pLp, _, pLip, _, pCp, _) = build_orbit_fast(p_prime)
        np_sz = len(orb_p)
        N_tot = 6 * np_sz
        pL_c = tuple(pL_6[i // np_sz] * np_sz + pLp[i % np_sz] for i in range(N_tot))
        pLi_c = tuple(pLi_6[i // np_sz] * np_sz + pLip[i % np_sz] for i in range(N_tot))
        pC_c = tuple(pC_6[i // np_sz] * np_sz + pCp[i % np_sz] for i in range(N_tot))
        q6_defects[str(p_prime)] = halving_from_perm_graph(N_tot, pL_c, pLi_c, pC_c)

    mod189_matches_q6 = bool(
        res189["paired_deg"] == 663
        and res189["unpaired_deg"] == q6_defects["7"]["unpaired_deg"] == 8
        and res189["unpaired_factors"] == q6_defects["7"]["unpaired_factors"]
        and q6_defects["5"]["unpaired_deg"] == 10
    )

    all_ok = bool(crt_goursat_ok and len(N3_set) == 12 and len(q6_blocks) == 6 and all_k_bk_ok and mod189_matches_q6)
    if not all_ok:
        raise AssertionError("AGY-C101 internal verification failed")

    payload = {
        "card": "AGY-C101",
        "refiles": "Q0051",
        "zero_of_nineteen": True,
        "crt_goursat_p5_p7_proved": crt_goursat_ok,
        "goursat_ab_orders_p5_p7": [goursat_ab_orders["5"], goursat_ab_orders["7"]],
        "der_G3_order": len(der_G3),
        "N3_order": len(N3_set),
        "eta_order6_hom_verified": eta_hom_ok,
        "hensel_1d_all_k_verified": bool(l4_trans_ok and hensel_1d_ok),
        "Q6_size": len(q6_blocks),
        "Q6_fix_C": sum(1 for i in range(len(q6_blocks)) if pC_6[i] == i),
        "all_k_bk_character_verified": all_k_bk_ok,
        "mod45_paired_deg": res["45"]["paired_deg"],
        "mod45_paired_factors": res["45"]["paired_factors"],
        "mod63_paired_deg": res["63"]["paired_deg"],
        "mod63_paired_factors": res["63"]["paired_factors"],
        "mod189_paired_deg": res189["paired_deg"],
        "mod189_unpaired_deg": res189["unpaired_deg"],
        "mod189_matches_q6_x_o7": mod189_matches_q6,
        "all_k_ge3_unpaired_deg_p5": q6_defects["5"]["unpaired_deg"],
        "all_k_ge3_unpaired_factors_p5": q6_defects["5"]["unpaired_factors"],
        "all_k_ge3_unpaired_deg_p7": q6_defects["7"]["unpaired_deg"],
        "all_k_ge3_unpaired_factors_p7": q6_defects["7"]["unpaired_factors"],
        "all_controls_passed": all_ok,
    }

    def _jclean(o):
        if isinstance(o, bool) or isinstance(o, sp.logic.boolalg.BooleanAtom):
            return bool(o)
        if isinstance(o, (int, sp.Integer)):
            return int(o)
        if isinstance(o, dict):
            return {str(k): _jclean(v) for k, v in o.items()}
        if isinstance(o, (list, tuple)):
            return [_jclean(v) for v in o]
        return o

    payload = _jclean(payload)
    if len(sys.argv) > 1:
        pathlib.Path(sys.argv[1]).write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(
        f"DECISIVE: E1 Goursat & Q_6 = O_27/N_3: "
        f"derG3={len(der_G3)} N3={len(N3_set)} Q6={len(q6_blocks)} fixC_Q6={payload['Q6_fix_C']} "
        f"ab_p5_p7={payload['goursat_ab_orders_p5_p7']} bk_char_ok={all_k_bk_ok}"
    )
    print(
        f"DECISIVE: E2 composite halving stabilization: "
        f"mod45_paired={res['45']['paired_deg']} mod63_paired={res['63']['paired_deg']} "
        f"mod189_paired={res189['paired_deg']} unp_p5={q6_defects['5']['unpaired_deg']} "
        f"unp_p7={q6_defects['7']['unpaired_deg']} mod189_eq_q6={mod189_matches_q6}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
