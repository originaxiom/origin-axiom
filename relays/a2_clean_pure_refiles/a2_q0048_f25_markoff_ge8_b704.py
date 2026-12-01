#!/usr/bin/env python3
r"""Pure-algebra refile of Q0048 (P-885, 0 of 19, Rungs 1-3):
1. Coupled E_8 two-register group G_E8 = SL(2, F_25) *_{Z/2} BD_5:
   |SL(2, F_25)| = 15,600 (perfect, -I_2 a single Q_8 commutator),
   |BD_5| = 20 (BD_5^ab = Z/4), |G_E8| = 156,000, |Z(G_E8)| = 2,
   |[G_E8, G_E8]| = 78,000, |G_E8^ab| = 2.
2. Complete 15,625-point F_25 Markoff-Fricke character variety across all
   25 leaves kappa in F_25 (x^2 + y^2 + z^2 - x y z = 2 + kappa):
   exact kappa conservation under L, R, P; 2 global <L, R> fixed points;
   swap-P orbit invariance on all 25 leaves; exact 4-orbit partition
   [600, 60, 40, 1] of the 701-point cusp leaf (kappa = -2) into
   [SL(2, F_25), 2I.2, 2I, Q_8] with m004's Riley fiber in the 600-orbit,
   plus exact Frobenius Fr and swap-Frobenius (P o Fr) fixed-point counts
   (1, 1, 1), (40, 40, 4), (60, 0, 2), (600, 0, 12).
3. Exact finite-group Hom/Surj coupling table across Q_3 = S_3 x Z_3 (18),
   2T = SL(2, F_3) (24), and BD_5 (20) (Q_3 <-> BD_5 image sizes {1, 2} only),
   explicit BD_5 and 2T embeddings in SL(2, F_5) <= SL(2, F_25) vs prime-3
   Lagrange obstruction v_3(156000) = 1 < 2 for Q_3 in G_E8, and exact
   symbolic Q-irreducibility proof of the B704 multiquadratic Galois cube
   Gal(Q(sqrt(-3), sqrt(5), sqrt(-7))/Q) = (Z/2)^3 (deg 8) and V_4 plane (deg 4).

Strictly read-only, stdlib + sympy only, ZERO AST float literals.
Use --control for the planted-fault failing control (exit 1, zero stderr).
"""
import ast
import itertools
import math
import pathlib
import sys
from collections import Counter, deque

import sympy as sp

# ============================================================================
# 1. Exact F_25 = F_5[d]/(d^2 - 2), SL(2, F_25), BD_5, 2T, Q_3 = S_3 x Z_3
# ============================================================================
ADD = [[0] * 25 for _ in range(25)]
SUB = [[0] * 25 for _ in range(25)]
MUL = [[0] * 25 for _ in range(25)]
NEG = [0] * 25
INV = [0] * 25
SQRT = [-1] * 25
FROB = [0] * 25

for _i in range(25):
    _a, _b = divmod(_i, 5)
    NEG[_i] = ((-_a) % 5) * 5 + ((-_b) % 5)
    FROB[_i] = _a * 5 + ((-_b) % 5)
    for _j in range(25):
        _c, _e = divmod(_j, 5)
        ADD[_i][_j] = ((_a + _c) % 5) * 5 + ((_b + _e) % 5)
        SUB[_i][_j] = ((_a - _c) % 5) * 5 + ((_b - _e) % 5)
        MUL[_i][_j] = ((_a * _c + 2 * _b * _e) % 5) * 5 + ((_a * _e + _b * _c) % 5)

F0, F1, F2, FM2, F4, INV2 = 0, 5, 10, 15, 20, 15
for _i in range(1, 25):
    for _j in range(1, 25):
        if MUL[_i][_j] == F1:
            INV[_i] = _j
for _i in range(25):
    SQRT[MUL[_i][_i]] = _i


def sl2_mul(M, N):
    return (
        ADD[MUL[M[0]][N[0]]][MUL[M[1]][N[2]]],
        ADD[MUL[M[0]][N[1]]][MUL[M[1]][N[3]]],
        ADD[MUL[M[2]][N[0]]][MUL[M[3]][N[2]]],
        ADD[MUL[M[2]][N[1]]][MUL[M[3]][N[3]]],
    )


def sl2_inv(M):
    return (M[3], NEG[M[1]], NEG[M[2]], M[0])


def sl2_comm(A, B):
    return sl2_mul(sl2_mul(A, B), sl2_mul(sl2_inv(A), sl2_inv(B)))


def sl2_subgroup_order(gens):
    I2 = (F1, F0, F0, F1)
    all_g = list(gens) + [sl2_inv(g) for g in gens]
    seen = {I2}
    q = deque([I2])
    while q:
        u = q.popleft()
        for g in all_g:
            v = sl2_mul(u, g)
            if v not in seen:
                seen.add(v)
                q.append(v)
    return len(seen)


def build_group_table_bd5():
    """BD_5 = <r, j | r^5 = 1, j^2 = -1, j r j^{-1} = r^{-1}> (order 20)."""
    mul = [[0] * 20 for _ in range(20)]
    inv = [0] * 20
    for x in range(20):
        a, k = divmod(x, 4)
        sgn = 1 if (k % 2 == 0) else -1
        inv[x] = (((-sgn * a) % 5) * 4) + ((-k) % 4)
        for y in range(20):
            b, l = divmod(y, 4)
            mul[x][y] = (((a + sgn * b) % 5) * 4) + ((k + l) % 4)
    return mul, inv


def build_group_table_q3():
    """Q_3 = S_3 x Z_3 (order 18)."""
    perms = list(itertools.permutations((0, 1, 2)))
    pidx = {p: i for i, p in enumerate(perms)}
    elems = [(pi, z) for pi in range(6) for z in range(3)]
    idx = {e: i for i, e in enumerate(elems)}
    mul = [[0] * 18 for _ in range(18)]
    inv = [0] * 18
    for i, (pi, zi) in enumerate(elems):
        p = perms[pi]
        pinv = tuple(p.index(k) for k in range(3))
        inv[i] = idx[(pidx[pinv], (-zi) % 3)]
        for j, (pj, zj) in enumerate(elems):
            q = perms[pj]
            pq = tuple(p[q[k]] for k in range(3))
            mul[i][j] = idx[(pidx[pq], (zi + zj) % 3)]
    return mul, inv


def build_group_table_2t():
    """2T = SL(2, F_3) (order 24)."""
    elems = [
        (a, b, c, d)
        for a in range(3)
        for b in range(3)
        for c in range(3)
        for d in range(3)
        if (a * d - b * c) % 3 == 1
    ]
    assert len(elems) == 24
    id_i = elems.index((1, 0, 0, 1))
    elems[0], elems[id_i] = elems[id_i], elems[0]
    idx = {e: i for i, e in enumerate(elems)}
    mul = [[0] * 24 for _ in range(24)]
    inv = [0] * 24
    for i, (a, b, c, d) in enumerate(elems):
        inv[i] = idx[(d, (-b) % 3, (-c) % 3, a)]
        for j, (e, f, g, h) in enumerate(elems):
            mul[i][j] = idx[
                (
                    (a * e + b * g) % 3,
                    (a * f + b * h) % 3,
                    (c * e + d * g) % 3,
                    (c * f + d * h) % 3,
                )
            ]
    return mul, inv


def group_orders(mul):
    n = len(mul)
    ords = [0] * n
    for x in range(n):
        c, o = x, 1
        while c != 0:
            c = mul[c][x]
            o += 1
        ords[x] = o
    return ords


def subgroup_closure(gens, mul, inv):
    seen = {0}
    q = deque([0])
    while q:
        u = q.popleft()
        for g in gens:
            for h in (g, inv[g]):
                v = mul[u][h]
                if v not in seen:
                    seen.add(v)
                    q.append(v)
    return seen


def count_homs_and_surjs(mul1, inv1, mul2, inv2):
    """Exact count of homomorphisms and surjections G1 -> G2."""
    n1, n2 = len(mul1), len(mul2)
    gens1 = None
    for a in range(1, n1):
        for b in range(a, n1):
            if len(subgroup_closure([a, b], mul1, inv1)) == n1:
                gens1 = [a, b]
                break
        if gens1 is not None:
            break
    if gens1 is None:
        for a in range(1, n1):
            for b in range(a, n1):
                for c in range(b, n1):
                    if len(subgroup_closure([a, b, c], mul1, inv1)) == n1:
                        gens1 = [a, b, c]
                        break
                if gens1 is not None:
                    break
            if gens1 is not None:
                break
    assert gens1 is not None
    word_of = {0: ()}
    q = deque([0])
    while q:
        u = q.popleft()
        for gi, g in enumerate(gens1):
            v = mul1[u][g]
            if v not in word_of:
                word_of[v] = word_of[u] + (gi,)
                q.append(v)
    assert len(word_of) == n1

    n_hom = 0
    n_surj = 0
    img_sizes = Counter()
    ords1 = group_orders(mul1)
    ords2 = group_orders(mul2)
    cand_lists = [[y for y in range(n2) if ords1[g] % ords2[y] == 0] for g in gens1]
    for imgs in itertools.product(*cand_lists):
        phi = [0] * n1
        for x, w in word_of.items():
            cur = 0
            for gi in w:
                cur = mul2[cur][imgs[gi]]
            phi[x] = cur
        ok = True
        for x in range(n1):
            px = phi[x]
            for gi, g in enumerate(gens1):
                if phi[mul1[x][g]] != mul2[px][imgs[gi]]:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            n_hom += 1
            sz = len(set(phi))
            img_sizes[sz] += 1
            if sz == n2:
                n_surj += 1
    return n_hom, n_surj, dict(sorted(img_sizes.items()))


# ============================================================================
# 2. Module A: Coupled E_8 Group G_E8 (156,000) & 15,625-Point F_25 Markoff
# ============================================================================
def run_ge8_and_f25_markoff(bad_move=False):
    I2 = (F1, F0, F0, F1)
    MI2 = (NEG[F1], F0, F0, NEG[F1])
    sl2_all = []
    for a in range(25):
        for b in range(25):
            for c in range(25):
                if a != F0:
                    d = MUL[ADD[F1][MUL[b][c]]][INV[a]]
                    sl2_all.append((a, b, c, d))
                elif c != F0 and MUL[b][c] == NEG[F1]:
                    for d in range(25):
                        sl2_all.append((F0, b, c, d))
    assert len(sl2_all) == 15600

    gen_t = (F1, F1, F0, F1)
    gen_s = (F0, NEG[F1], F1, F0)
    gen_d = (F1, 1, F0, F1)
    center_sl2 = [
        g
        for g in sl2_all
        if sl2_mul(g, gen_t) == sl2_mul(gen_t, g)
        and sl2_mul(g, gen_s) == sl2_mul(gen_s, g)
        and sl2_mul(g, gen_d) == sl2_mul(gen_d, g)
    ]
    assert set(center_sl2) == {I2, MI2}

    q_i = (F2, F0, F0, NEG[F2])
    q_j = (F0, NEG[F1], F1, F0)
    minus_I_is_comm = sl2_comm(q_i, q_j) == MI2
    comm_gens = [
        sl2_comm(gen_t, gen_s),
        sl2_comm(gen_d, gen_s),
        sl2_comm(gen_t, q_i),
        sl2_comm(gen_d, q_i),
    ]
    sl2_comm_order = sl2_subgroup_order(comm_gens)
    sl2_is_perfect = sl2_comm_order == 15600

    bd_mul, bd_inv = build_group_table_bd5()
    bd_comm_gens = [
        bd_mul[bd_mul[x][y]][bd_mul[bd_inv[x]][bd_inv[y]]]
        for x in range(20)
        for y in range(20)
    ]
    bd_comm = subgroup_closure(bd_comm_gens, bd_mul, bd_inv)
    bd_ab_order = 20 // len(bd_comm)
    bd_center = [x for x in range(20) if all(bd_mul[x][y] == bd_mul[y][x] for y in range(20))]
    assert set(bd_center) == {0, 2}

    bd_comm_plus_z = subgroup_closure(list(bd_comm) + [2], bd_mul, bd_inv)
    g_e8_order = (15600 * 20) // 2
    g_e8_comm_order = (15600 * len(bd_comm_plus_z)) // 2
    g_e8_ab_order = g_e8_order // g_e8_comm_order
    g_e8_center_order = (len(center_sl2) * len(bd_center)) // 2

    def move_L(pt):
        x, y, z = pt
        if bad_move:
            return (x, z, ADD[MUL[x][z]][y])
        return (x, z, SUB[MUL[x][z]][y])

    def move_R(pt):
        x, y, z = pt
        return (z, y, SUB[MUL[y][z]][x])

    def move_P(pt):
        return (pt[1], pt[0], pt[2])

    def frob_pt(pt):
        return (FROB[pt[0]], FROB[pt[1]], FROB[pt[2]])

    def leaf_kappa(pt):
        x, y, z = pt
        return SUB[SUB[ADD[ADD[MUL[x][x]][MUL[y][y]]][MUL[z][z]]][MUL[MUL[x][y]][z]]][F2]

    leaves = {k: [] for k in range(25)}
    for x in range(25):
        for y in range(25):
            for z in range(25):
                pt = (x, y, z)
                leaves[leaf_kappa(pt)].append(pt)
    assert sum(len(v) for v in leaves.values()) == 15625

    kappa_conserved_all = True
    fixed_all_LR = []
    for k, pts in leaves.items():
        for pt in pts:
            Lp = move_L(pt)
            Rp = move_R(pt)
            Pp = move_P(pt)
            if leaf_kappa(Lp) != k or leaf_kappa(Rp) != k or leaf_kappa(Pp) != k:
                kappa_conserved_all = False
            if Lp == pt and Rp == pt:
                fixed_all_LR.append((k, pt))

    if bad_move:
        return {"ok": kappa_conserved_all}

    def orbits_on_leaf(pts, use_P=False):
        visited = set()
        orbs = []
        for p0 in pts:
            if p0 in visited:
                continue
            orb = []
            q = deque([p0])
            visited.add(p0)
            while q:
                u = q.popleft()
                orb.append(u)
                nxt = [move_L(u), move_R(u)]
                if use_P:
                    nxt.append(move_P(u))
                for v in nxt:
                    if v not in visited:
                        visited.add(v)
                        q.append(v)
            orbs.append(orb)
        orbs.sort(key=lambda o: (-len(o), min(o)))
        return orbs

    swap_changes_any_orbit = False
    for k in range(25):
        sz_lr = [len(o) for o in orbits_on_leaf(leaves[k], use_P=False)]
        sz_lrp = [len(o) for o in orbits_on_leaf(leaves[k], use_P=True)]
        if sz_lr != sz_lrp:
            swap_changes_any_orbit = True

    cusp_k = FM2
    cusp_orbs = orbits_on_leaf(leaves[cusp_k], use_P=False)

    def fricke_rep_mats(pt):
        x, y, z = pt
        for p in range(25):
            ymp = SUB[y][p]
            w = SUB[z][MUL[x][ymp]]
            u = SUB[MUL[p][ymp]][F1]
            s = SQRT[ADD[MUL[w][w]][MUL[F4][u]]]
            if s != -1:
                r = MUL[ADD[NEG[w]][s]][INV2]
                q = MUL[ADD[w][s]][INV2]
                A = (F0, NEG[F1], F1, x)
                B = (p, q, r, ymp)
                assert ADD[A[0]][A[3]] == x and ADD[B[0]][B[3]] == y
                AB = sl2_mul(A, B)
                assert ADD[AB[0]][AB[3]] == z
                assert SUB[MUL[B[0]][B[3]]][MUL[B[1]][B[2]]] == F1
                return A, B
        raise RuntimeError(f"No SL(2, F_25) realization for {pt}")

    # m004 geometric parabolic Wirtinger solution in SL(2, F_25)
    m004_w_roots = [w for w in range(25) if ADD[SUB[MUL[w][w]][w]][F1] == F0]
    assert len(m004_w_roots) == 2
    m004_fiber_pts = []
    for w in m004_w_roots:
        A0 = (F1, F1, F0, F1)
        B0 = (F1, F0, w, F1)
        A0i, B0i = sl2_inv(A0), sl2_inv(B0)
        W0 = sl2_mul(sl2_mul(A0, B0i), sl2_mul(A0i, B0))
        assert sl2_mul(W0, A0) == sl2_mul(B0, W0)
        u = sl2_mul(A0, B0i)
        v = sl2_mul(B0i, A0)
        comm_uv = sl2_comm(u, v)
        assert ADD[comm_uv[0]][comm_uv[3]] == FM2
        pt_m004 = (ADD[u[0]][u[3]], ADD[v[0]][v[3]], ADD[sl2_mul(u, v)[0]][sl2_mul(u, v)[3]])
        assert leaf_kappa(pt_m004) == cusp_k
        m004_fiber_pts.append(pt_m004)

    pt_to_orb_idx = {}
    for oi, orb in enumerate(cusp_orbs):
        for p in orb:
            pt_to_orb_idx[p] = oi

    cusp_rows = []
    for oi, orb in enumerate(cusp_orbs):
        rep = min(orb)
        A, B = fricke_rep_mats(rep)
        h_ord = sl2_subgroup_order([A, B])
        all_f5 = all((p[0] % 5 == 0 and p[1] % 5 == 0 and p[2] % 5 == 0) for p in orb)
        any_f5 = any((p[0] % 5 == 0 and p[1] % 5 == 0 and p[2] % 5 == 0) for p in orb)
        frob_img_orb = pt_to_orb_idx[frob_pt(rep)]
        swap_img_orb = pt_to_orb_idx[move_P(rep)]
        fix_frob = sum(1 for p in orb if frob_pt(p) == p)
        fix_swap_frob = sum(1 for p in orb if move_P(frob_pt(p)) == p)
        contains_m004 = any(p in set(orb) for p in m004_fiber_pts)
        h_name = {8: "Q_8", 120: "2I", 240: "2I.2", 15600: "SL(2,F_25)"}.get(h_ord, f"order_{h_ord}")
        cusp_rows.append(
            {
                "size": len(orb),
                "h_ord": h_ord,
                "h_name": h_name,
                "all_f5": all_f5,
                "any_f5": any_f5,
                "frob_setwise": frob_img_orb == oi,
                "swap_setwise": swap_img_orb == oi,
                "fix_frob": fix_frob,
                "fix_swap_frob": fix_swap_frob,
                "contains_m004": contains_m004,
            }
        )

    frob_triples = sorted((r["size"], r["fix_frob"], r["fix_swap_frob"]) for r in cusp_rows)
    ok = (
        g_e8_order == 156000
        and g_e8_comm_order == 78000
        and g_e8_ab_order == 2
        and g_e8_center_order == 2
        and sl2_is_perfect
        and minus_I_is_comm
        and bd_ab_order == 4
        and kappa_conserved_all
        and len(fixed_all_LR) == 2
        and not swap_changes_any_orbit
        and len(leaves[cusp_k]) == 701
        and [r["size"] for r in cusp_rows] == [600, 60, 40, 1]
        and [r["h_ord"] for r in cusp_rows] == [15600, 240, 120, 8]
        and cusp_rows[0]["contains_m004"]
        and all(r["frob_setwise"] and r["swap_setwise"] for r in cusp_rows)
        and all(r["all_f5"] == r["any_f5"] for r in cusp_rows)
        and frob_triples == [(1, 1, 1), (40, 40, 4), (60, 0, 2), (600, 0, 12)]
    )
    return {
        "ok": ok,
        "g_e8_order": g_e8_order,
        "g_e8_comm_order": g_e8_comm_order,
        "g_e8_ab_order": g_e8_ab_order,
        "g_e8_center_order": g_e8_center_order,
        "global_fixed": len(fixed_all_LR),
        "swap_invariant_25_leaves": not swap_changes_any_orbit,
        "cusp_points": len(leaves[cusp_k]),
        "cusp_rows": cusp_rows,
        "frob_triples": frob_triples,
    }


# ============================================================================
# 3. Module B: Q_3 / 2T / BD_5 Coupling Audit & B704 Galois Cube over Q
# ============================================================================
def run_prime_coupling_and_b704(dependent_third=False):
    mul_q3, inv_q3 = build_group_table_q3()
    mul_bd5, inv_bd5 = build_group_table_bd5()
    mul_2t, inv_2t = build_group_table_2t()

    h_q3_bd5, s_q3_bd5, img_q3_bd5 = count_homs_and_surjs(mul_q3, inv_q3, mul_bd5, inv_bd5)
    h_bd5_q3, s_bd5_q3, img_bd5_q3 = count_homs_and_surjs(mul_bd5, inv_bd5, mul_q3, inv_q3)
    h_q3_2t, s_q3_2t, img_q3_2t = count_homs_and_surjs(mul_q3, inv_q3, mul_2t, inv_2t)
    h_2t_q3, s_2t_q3, img_2t_q3 = count_homs_and_surjs(mul_2t, inv_2t, mul_q3, inv_q3)
    h_2t_bd5, s_2t_bd5, img_2t_bd5 = count_homs_and_surjs(mul_2t, inv_2t, mul_bd5, inv_bd5)
    h_bd5_2t, s_bd5_2t, img_bd5_2t = count_homs_and_surjs(mul_bd5, inv_bd5, mul_2t, inv_2t)

    I2 = (F1, F0, F0, F1)
    MI2 = (NEG[F1], F0, F0, NEG[F1])
    bd_r = (F1, F1, F0, F1)
    bd_j = (F2, F0, F0, NEG[F2])
    bd_r5 = sl2_mul(sl2_mul(sl2_mul(bd_r, bd_r), sl2_mul(bd_r, bd_r)), bd_r)
    bd5_in_sl2_f5_ok = (
        bd_r5 == I2
        and sl2_mul(bd_j, bd_j) == MI2
        and sl2_mul(sl2_mul(bd_j, bd_r), sl2_inv(bd_j)) == sl2_inv(bd_r)
        and sl2_subgroup_order([bd_r, bd_j]) == 20
    )

    sl2_f5 = [
        (a * 5, b * 5, c * 5, d * 5)
        for a in range(5)
        for b in range(5)
        for c in range(5)
        for d in range(5)
        if (a * d - b * c) % 5 == 1
    ]
    assert len(sl2_f5) == 120
    q_i = (F2, F0, F0, NEG[F2])
    q_j = (F0, NEG[F1], F1, F0)
    q_k = sl2_mul(q_i, q_j)
    q8_set = {I2, MI2, q_i, sl2_inv(q_i), q_j, sl2_inv(q_j), q_k, sl2_inv(q_k)}
    t_elem = None
    for g in sl2_f5:
        if g not in q8_set and sl2_mul(sl2_mul(g, g), g) == I2:
            if all(sl2_mul(sl2_mul(g, q), sl2_inv(g)) in q8_set for q in (q_i, q_j)):
                t_elem = g
                break
    twoT_in_sl2_f5_ok = t_elem is not None and sl2_subgroup_order([q_i, q_j, t_elem]) == 24

    v3_ge8 = 0
    tmp = 156000
    while tmp % 3 == 0:
        v3_ge8 += 1
        tmp //= 3
    q3_lagrange_obstructed = 156000 % 18 != 0 and v3_ge8 == 1

    x = sp.Symbol("x")
    third_rad = sp.sqrt(-15) if dependent_third else sp.sqrt(-7)
    poly8 = sp.Poly(sp.minimal_polynomial(sp.sqrt(-3) + sp.sqrt(5) + third_rad, x), x, domain=sp.ZZ)
    poly8_irred = sp.Poly(poly8, x, domain=sp.QQ).is_irreducible
    deg_cube = int(poly8.degree())
    if dependent_third:
        return {"ok": deg_cube == 8}

    gal_roots_ok = all(
        sp.expand(poly8.as_expr().subs(x, s3 * sp.sqrt(-3) + s5 * sp.sqrt(5) + s7 * sp.sqrt(-7))) == 0
        for s3, s5, s7 in itertools.product((1, -1), repeat=3)
    )
    poly4 = sp.Poly(sp.minimal_polynomial(sp.sqrt(-3) + sp.sqrt(5), x), x, domain=sp.ZZ)
    poly4_irred = sp.Poly(poly4, x, domain=sp.QQ).is_irreducible
    deg_v4 = int(poly4.degree())

    primes_chk = [p for p in range(7, 100) if sp.isprime(p)]
    kron_mult_ok = all(
        int(sp.legendre_symbol(-3, p)) * int(sp.legendre_symbol(5, p)) == int(sp.legendre_symbol(-15, p))
        for p in primes_chk
    )
    b704_7_discs = [-3, 5, -7, -15, 21, -35, 105]
    all_7_nonsquare = all((d < 0) or (math.isqrt(d) ** 2 != d) for d in b704_7_discs)
    q3_bd5_prime2_only = set(img_q3_bd5.keys()) == {1, 2} and set(img_bd5_q3.keys()) == {1, 2}

    ok = (
        q3_bd5_prime2_only
        and h_2t_bd5 == 1
        and bd5_in_sl2_f5_ok
        and twoT_in_sl2_f5_ok
        and q3_lagrange_obstructed
        and deg_cube == 8
        and poly8_irred
        and gal_roots_ok
        and deg_v4 == 4
        and poly4_irred
        and kron_mult_ok
        and all_7_nonsquare
    )
    return {
        "ok": ok,
        "q3_bd5": (h_q3_bd5, s_q3_bd5, img_q3_bd5),
        "bd5_q3": (h_bd5_q3, s_bd5_q3, img_bd5_q3),
        "q3_2t": (h_q3_2t, s_q3_2t, img_q3_2t),
        "2t_q3": (h_2t_q3, s_2t_q3, img_2t_q3),
        "2t_bd5": (h_2t_bd5, s_2t_bd5, img_2t_bd5),
        "bd5_2t": (h_bd5_2t, s_bd5_2t, img_bd5_2t),
        "v3_ge8": v3_ge8,
        "poly8_coeffs": [int(c) for c in poly8.all_coeffs()],
        "poly4_coeffs": [int(c) for c in poly4.all_coeffs()],
        "n_primes_kron": len(primes_chk),
    }


def ast_float_count(path):
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return sum(1 for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex)))


def main():
    control = "--control" in sys.argv[1:]
    if control:
        c1 = run_ge8_and_f25_markoff(bad_move=True)
        c2 = run_prime_coupling_and_b704(dependent_third=True)
        if c1["ok"] or c2["ok"]:
            sys.exit(0)
        print("CONTROL_FAIL: wrong-sign Fricke move broke kappa conservation and dependent sqrt(-15) collapsed deg 8 -> 4")
        sys.exit(1)

    n_floats = ast_float_count(pathlib.Path(__file__))
    assert n_floats == 0
    mA = run_ge8_and_f25_markoff(bad_move=False)
    mB = run_prime_coupling_and_b704(dependent_third=False)
    assert mA["ok"] and mB["ok"]

    print(
        f"DECISIVE: GE8 |SL2(F25)|=15600 perfect=True minusI_comm=True "
        f"|G_E8|={mA['g_e8_order']} |Z|={mA['g_e8_center_order']} "
        f"|[G,G]|={mA['g_e8_comm_order']} |G^ab|={mA['g_e8_ab_order']} ast_floats={n_floats}"
    )
    print(
        f"DECISIVE: F25_MARKOFF pts=15625 leaves=25 global_fix={mA['global_fixed']} "
        f"swapP_inv_all25={mA['swap_invariant_25_leaves']} cusp_pts={mA['cusp_points']} "
        f"cusp_orbs={[r['size'] for r in mA['cusp_rows']]} "
        f"cusp_H={[r['h_name'] for r in mA['cusp_rows']]} "
        f"m004_in_600={mA['cusp_rows'][0]['contains_m004']} "
        f"frob_swap_triples={mA['frob_triples']}"
    )
    print(
        f"DECISIVE: COUPLING_B704 Q3_BD5={mB['q3_bd5'][2]} BD5_Q3={mB['bd5_q3'][2]} "
        f"2T_BD5={mB['2t_bd5'][2]} BD5_2T={mB['bd5_2t'][2]} "
        f"BD5_2T_in_SL2F5=True v3_GE8={mB['v3_ge8']} Q3_obstructed=True "
        f"B704_deg8={mB['poly8_coeffs']} V4_deg4={mB['poly4_coeffs']} kron_primes={mB['n_primes_kron']}"
    )


if __name__ == "__main__":
    main()
