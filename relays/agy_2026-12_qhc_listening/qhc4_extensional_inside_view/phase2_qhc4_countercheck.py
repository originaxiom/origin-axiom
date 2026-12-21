#!/usr/bin/env python3
"""QHC-4 Phase-2 Disjoint Zero-Trust Countercheck (100% Leaf-for-Leaf Coverage, Zero Shared Imports).

Independently reconstructs and recursively verifies EVERY SINGLE KEY AND LEAF of
phase2_qhc4_out.json using strictly disjoint algorithms:
- Countercheck 1 (Theorem 1 — 100% of leaves): Independent YBE/magma/rack/quandle
  enumerators, dynamic S_4 4-subset counter, and 2x2 integer matrix D_3 representation
  of S_3 to independently construct Conj(S_3) at n=6.
- Countercheck 2 (Theorem 2 — 100% of leaves): Independent row-list GF(2) RREF cocycle
  solver, O(N^2) pair-distinguishability table Moore minimization (disjoint from producer's
  Paige-Tarjan block splitting) on BOTH left and right boundaries, full m=3, 4 branching
  and non-erasure, T_4_coc positive braid word invisibility, AND a completely disjoint
  edge-slot triangle-adjacency 2D Delta-complex engine (tris, ef, tri_verts; zero alpha/phi
  dart arrays!) verifying chi & Gauss-Bonnet at EVERY step 1..1500, all pentagons at steps
  0, 10, 30, 100, exact sum_balls_r1_to_8, v0_balls, both all-event and 1-3-subdivision v0
  causal cones, and outside-B_3 vertex-degree locality.
- Countercheck 3 (Theorem 3 — 100% of leaves): Independent iterative DFS Hurwitz WCC
  finder (disjoint from producer's union-find) + row-list GF(2) cohomology verifying all
  7 family viability funnels (48/48 YBE on both ld_n3_rR and ld_n3_rL) and distinct union.

Zero AST float/complex/BoolOp-bool/lambda/Div. Exits 0 iff 0 leaf diffs across 100% of JSON.
"""

import ast
import itertools
import json
import math
import pathlib
import sys
from collections import Counter, deque
from typing import Dict, List, Set, Tuple

SCRIPT_PATH = pathlib.Path(__file__).resolve()
PROD_OUT_PATH = SCRIPT_PATH.parent.joinpath("phase2_qhc4_out.json")


def check_ast_hygiene(path: pathlib.Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal forbidden")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("float", "complex"):
            raise AssertionError("Float/complex cast forbidden")
        if isinstance(node, ast.Lambda):
            raise AssertionError("Lambda forbidden")
        if isinstance(node, ast.Div):
            raise AssertionError("True division / forbidden")
        if isinstance(node, ast.BoolOp) and any(
            isinstance(v, ast.Constant) and isinstance(v.value, bool) for v in node.values
        ):
            raise AssertionError("BoolOp with literal bool forbidden")


def diff_json_trees(got, exp) -> Tuple[int, int]:
    """Recursively compare EVERY key and leaf; return (diff_count, leaves_checked)."""
    if isinstance(exp, dict):
        if not isinstance(got, dict) or set(got.keys()) != set(exp.keys()):
            return 1, 1
        d_tot = 0
        l_tot = 0
        for k in sorted(exp.keys()):
            d, l = diff_json_trees(got[k], exp[k])
            d_tot += d
            l_tot += l
        return d_tot, l_tot
    if isinstance(exp, list):
        if not isinstance(got, list) or len(got) != len(exp):
            return 1, 1
        d_tot = 0
        l_tot = 0
        for a, b in zip(got, exp):
            d, l = diff_json_trees(a, b)
            d_tot += d
            l_tot += l
        return d_tot, l_tot
    return (0 if got == exp else 1), 1


# ---------------- Disjoint Algebra Primitives ----------------

def inv_p(p: Tuple[int, ...]) -> Tuple[int, ...]:
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def mul_p(p: Tuple[int, ...], q: Tuple[int, ...]) -> Tuple[int, ...]:
    return tuple(p[q[i]] for i in range(len(p)))


def ybe_ok(lam: Tuple[Tuple[int, ...], ...], rho: Tuple[Tuple[int, ...], ...], n: int) -> bool:
    for x in range(n):
        for y in range(n):
            for z in range(n):
                u1, v1 = lam[x][y], rho[y][x]
                u2, w2 = lam[v1][z], rho[z][v1]
                lhs = (lam[u1][u2], rho[u2][u1], w2)
                p1, q1 = lam[y][z], rho[z][y]
                o2, p2 = lam[x][p1], rho[p1][x]
                rhs = (o2, lam[p2][q1], rho[q1][p2])
                if lhs != rhs:
                    return False
    return True


def undir_indec_dfs(gens: List[Tuple[int, ...]], n: int) -> int:
    """Disjoint iterative-DFS undirected connectivity check (100% S_n-invariant)."""
    adj: List[Set[int]] = [set() for _ in range(n)]
    for g in gens:
        for u in range(n):
            v = g[u]
            if u != v:
                adj[u].add(v)
                adj[v].add(u)
    vis = {0}
    stk = [0]
    while stk:
        u = stk.pop()
        for v in adj[u]:
            if v not in vis:
                vis.add(v)
                stk.append(v)
    return 1 if len(vis) == n else 0


def canon_pair(lam: Tuple[Tuple[int, ...], ...], rho: Tuple[Tuple[int, ...], ...], n: int, perms: List[Tuple[int, ...]], invs: Dict) -> Tuple:
    best = None
    for g in perms:
        gi = invs[g]
        nl = tuple(tuple(g[lam[gi[a]][gi[b]]] for b in range(n)) for a in range(n))
        nr = tuple(tuple(g[rho[gi[a]][gi[b]]] for b in range(n)) for a in range(n))
        if best is None or (nl, nr) < best:
            best = (nl, nr)
    return best


def enum_ybe_full(n: int) -> List[Tuple]:
    perms = list(itertools.permutations(range(n)))
    invs = {p: inv_p(p) for p in perms}
    stab0 = [g for g in perms if g[0] == 0]
    seen_r = set()
    reps = []
    for p in perms:
        if p in seen_r:
            continue
        reps.append(p)
        for g in stab0:
            gi = invs[g]
            seen_r.add(tuple(g[p[gi[i]]] for i in range(n)))
    iso = set()
    for l0 in reps:
        for rest in itertools.product(perms, repeat=n - 1):
            lam = (l0,) + rest
            for rho in itertools.product(perms, repeat=n):
                if len({(lam[x][y], rho[y][x]) for x in range(n) for y in range(n)}) == n * n:
                    if ybe_ok(lam, rho, n):
                        iso.add(canon_pair(lam, rho, n, perms, invs))
    return sorted(iso)


def enum_n4_inv_and_etrev() -> Tuple[List[Tuple], List[Tuple], int, int]:
    n = 4
    perms = list(itertools.permutations(range(n)))
    invs = {p: inv_p(p) for p in perms}
    stab0 = [g for g in perms if g[0] == 0]
    seen_r = set()
    reps = []
    for p in perms:
        if p in seen_r:
            continue
        reps.append(p)
        for g in stab0:
            gi = invs[g]
            seen_r.add(tuple(g[p[gi[i]]] for i in range(n)))

    inv_iso = set()
    et_iso = set()
    for l0 in reps:
        for l1 in perms:
            for l2 in perms:
                for l3 in perms:
                    lam = (l0, l1, l2, l3)
                    rho_inv = []
                    ok_i = True
                    for y in range(4):
                        col = tuple(invs[lam[lam[x][y]]][x] for x in range(4))
                        if len(set(col)) != 4:
                            ok_i = False
                            break
                        rho_inv.append(col)
                    if ok_i:
                        rt = tuple(rho_inv)
                        if all(lam[lam[x][y]][rt[y][x]] == x for x in range(4) for y in range(4)) and ybe_ok(lam, rt, 4):
                            inv_iso.add(canon_pair(lam, rt, 4, perms, invs))

                    cands: List[List[Set[int]]] = [[set() for _ in range(4)] for _ in range(4)]
                    ok_e = True
                    for x in range(4):
                        for y in range(4):
                            lxy = lam[x][y]
                            comp_xy = mul_p(lam[x], lam[y])
                            al = {u for u in range(4) if lam[u][lxy] == y and mul_p(lam[lxy], lam[u]) == comp_xy}
                            if not al:
                                ok_e = False
                                break
                            cands[y][x] = al
                        if not ok_e:
                            break
                    if not ok_e:
                        continue
                    ropts = []
                    for y in range(4):
                        oset = [p for p in perms if all(p[x] in cands[y][x] for x in range(4))]
                        if not oset:
                            ok_e = False
                            break
                        ropts.append(oset)
                    if not ok_e:
                        continue
                    for rho in itertools.product(*ropts):
                        if all(rho[lam[y][x]][rho[x][y]] == y for x in range(4) for y in range(4)) and ybe_ok(lam, rho, 4):
                            et_iso.add(canon_pair(lam, rho, 4, perms, invs))

    lab = set()
    for lam, rho in et_iso:
        for g in perms:
            gi = invs[g]
            nl = tuple(tuple(g[lam[gi[a]][gi[b]]] for b in range(4)) for a in range(4))
            nr = tuple(tuple(g[rho[gi[a]][gi[b]]] for b in range(4)) for a in range(4))
            lab.add((nl, nr))
    lab_irr = sum(1 for l, r in lab if len({(l[x], r[x]) for x in range(4)}) == 4)
    return sorted(inv_iso), sorted(et_iso), len(lab), lab_irr


# ---------------- Countercheck 1: Full Theorem 1 Leaf-for-Leaf Reconstruction ----------------

def reconstruct_t1(ybe2: List[Tuple], ybe3: List[Tuple], inv4: List[Tuple], et4: List[Tuple], lab_tot: int, lab_irr: int) -> Tuple[dict, List[Tuple]]:
    def ret_rec(sols: List[Tuple], n: int) -> dict:
        irr = irr_na = irr_inv = irr_indec = mpl = na_t = 0
        cong = 1
        for lam, rho in sols:
            cl, cr, cn = lam, rho, n
            dep = 0
            while True:
                mp = {}
                cid = []
                reps = []
                for x in range(cn):
                    k = (cl[x], cr[x])
                    if k not in mp:
                        mp[k] = len(reps)
                        reps.append(x)
                    cid.append(mp[k])
                nk = len(reps)
                if nk == cn:
                    break
                for x in range(cn):
                    for y in range(cn):
                        if cid[cl[x][y]] != cid[cl[reps[cid[x]]][reps[cid[y]]]] or cid[cr[y][x]] != cid[cr[reps[cid[y]]][reps[cid[x]]]]:
                            cong = 0
                cl = tuple(tuple(cid[cl[reps[i]][reps[j]]] for j in range(nk)) for i in range(nk))
                cr = tuple(tuple(cid[cr[reps[i]][reps[j]]] for j in range(nk)) for i in range(nk))
                cn = nk
                dep += 1
                if cn == 1:
                    break
            gens = list(set(lam) | set(rho))
            is_na = 1 if any(mul_p(a, b) != mul_p(b, a) for a in gens for b in gens) else 0
            is_inv = 1 if all(lam[lam[x][y]][rho[y][x]] == x and rho[rho[y][x]][lam[x][y]] == y for x in range(n) for y in range(n)) else 0
            is_indec = undir_indec_dfs(gens, n)
            if dep == 0:
                irr += 1
                irr_na += is_na
                irr_inv += is_inv
                irr_indec += is_indec
            if cn == 1:
                mpl += 1
            na_t += is_na
        return {
            "total": len(sols),
            "congruence_ok": cong,
            "irretractable": irr,
            "irretractable_non_ab": irr_na,
            "irretractable_involutive": irr_inv,
            "irretractable_and_indecomposable": irr_indec,
            "multipermutation": mpl,
            "non_abelian": na_t,
        }

    r_n2 = ret_rec(ybe2, 2)
    r_n3 = ret_rec(ybe3, 3)
    r_n4_inv = ret_rec(inv4, 4)
    r_v2 = ret_rec(et4, 4)

    def check_ld(tbl: Tuple[Tuple[int, ...], ...], n: int) -> bool:
        return all(tbl[x][tbl[y][z]] == tbl[tbl[x][y]][tbl[x][z]] for x in range(n) for y in range(n) for z in range(n))

    def sg_size(rows: Tuple[Tuple[int, ...], ...], n: int) -> int:
        rs = set(rows)
        seen = set(rs)
        stk = list(rs)
        while stk:
            cur = stk.pop()
            for r in rs:
                nxt = tuple(cur[r[i]] for i in range(n))
                if nxt not in seen:
                    seen.add(nxt)
                    stk.append(nxt)
        return len(seen)

    mag_res = {}
    ld3_out = []
    for n in (2, 3):
        perms = list(itertools.permutations(range(n)))
        invs = {p: inv_p(p) for p in perms}
        rows = list(itertools.product(range(n), repeat=n))
        iso = set()
        for tbl in itertools.product(rows, repeat=n):
            iso.add(min(tuple(tuple(g[tbl[invs[g][i]][invs[g][j]]] for j in range(n)) for i in range(n)) for g in perms))
        ld_c = le_ac_ld = le_ac_ld_bij = 0
        for tbl in sorted(iso):
            is_l = check_ld(tbl, n)
            if is_l:
                ld_c += 1
                if n == 3:
                    ld3_out.append(tbl)
            rs = set(tbl)
            if is_l and len(rs) == n and all(tuple(tbl[x][tbl[y][z]] for z in range(n)) in rs for x in range(n) for y in range(n)):
                le_ac_ld += 1
                if all(len(set(r)) == n for r in tbl):
                    le_ac_ld_bij += 1
        mag_res[str(n)] = {
            "total_iso": len(iso),
            "ld_total": ld_c,
            "left_ext_ac_ld": le_ac_ld,
            "left_ext_ac_ld_bijective": le_ac_ld_bij,
        }

    # S_4 4-subsets (counted dynamically!)
    p4 = list(itertools.permutations(range(4)))
    invs4 = {p: inv_p(p) for p in p4}
    sub_cnt = 0
    subs = []
    for s in itertools.combinations(p4, 4):
        sub_cnt += 1
        ss = set(s)
        if all(mul_p(a, b) in ss for a in s for b in s):
            subs.append(s)
    iso4 = set()
    for s in subs:
        for ps in itertools.permutations(s):
            iso4.add(min(tuple(tuple(g[ps[invs4[g][i]][invs4[g][j]]] for j in range(4)) for i in range(4)) for g in p4))
    n4_assoc = sum(1 for tb in iso4 if all(tb[tb[x][y]][z] == tb[x][tb[y][z]] for x in range(4) for y in range(4) for z in range(4)))
    n4_ld = sum(1 for tb in iso4 if check_ld(tb, 4))

    # Full racks n=2, 3, 4
    racks_res = {}
    for n in (2, 3, 4):
        perms = list(itertools.permutations(range(n)))
        invs = {p: inv_p(p) for p in perms}
        stab0 = [g for g in perms if g[0] == 0]
        seen_r = set()
        reps = []
        for p in perms:
            if p not in seen_r:
                reps.append(p)
                for g in stab0:
                    seen_r.add(tuple(g[p[invs[g][i]]] for i in range(n)))
        iso = set()
        for l0 in reps:
            for rest in itertools.product(perms, repeat=n - 1):
                tb = (l0,) + rest
                if check_ld(tb, n):
                    iso.add(min(tuple(tuple(g[tb[invs[g][i]][invs[g][j]]] for j in range(n)) for i in range(n)) for g in perms))
        q_c = fq_c = cq_c = fcq_c = fac_r = 0
        inns = []
        for tb in sorted(iso):
            rs = set(tb)
            fth = 1 if len(rs) == n else 0
            ac = 1 if all(tuple(tb[x][tb[y][z]] for z in range(n)) in rs for x in range(n) for y in range(n)) else 0
            idem = 1 if all(tb[x][x] == x for x in range(n)) else 0
            conn = undir_indec_dfs(list(tb), n)
            if idem == 1:
                q_c += 1
                fq_c += fth
                if conn == 1:
                    cq_c += 1
                    fcq_c += fth
                    inns.append(sg_size(tb, n))
            if fth == 1 and ac == 1:
                fac_r += 1
        racks_res[str(n)] = {
            "total_racks": len(iso),
            "quandles": q_c,
            "faithful_quandles": fq_c,
            "connected_quandles": cq_c,
            "faithful_connected_quandles": fcq_c,
            "faithful_action_closed_racks": fac_r,
            "connected_quandle_inn_orders": sorted(inns),
        }

    # Connected quandles n=5 via conjugacy-class generator check (disjoint cycle-type orbit scan)
    p5 = list(itertools.permutations(range(5)))
    i5 = {p: inv_p(p) for p in p5}
    by_ct: Dict[Tuple[int, ...], List[Tuple[int, ...]]] = {}
    for p in p5:
        if any(p[k] == k for k in range(5)):
            vis = [0] * 5
            ls = []
            for k in range(5):
                if vis[k] == 0:
                    c = 0
                    cur = k
                    while vis[cur] == 0:
                        vis[cur] = 1
                        cur = p[cur]
                        c += 1
                    ls.append(c)
            by_ct.setdefault(tuple(sorted(ls)), []).append(p)
    cq5_iso = set()
    for ct, cps in sorted(by_ct.items()):
        if ct == (1, 1, 1, 1, 1):
            continue
        l0 = [p for p in cps if p[0] == 0][0]
        opts = [[p for p in cps if p[x] == x] for x in range(1, 5)]
        for rest in itertools.product(*opts):
            tb = (l0,) + rest
            if check_ld(tb, 5) and undir_indec_dfs(list(tb), 5) == 1:
                cq5_iso.add(min(tuple(tuple(g[tb[i5[g][i]][i5[g][j]]] for j in range(5)) for i in range(5)) for g in p5))
    cq5_fc = 0
    cq5_fac = 0
    cq5_inns = []
    for tb in sorted(cq5_iso):
        rs = set(tb)
        cq5_inns.append(sg_size(tb, 5))
        if len(rs) == 5:
            cq5_fc += 1
            if all(tuple(tb[x][tb[y][z]] for z in range(5)) in rs for x in range(5) for y in range(5)):
                cq5_fac += 1

    # Disjoint 2x2 integer matrix D_3 construction of Conj(S_3)
    def mat_mul(A, B):
        return (
            (A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]),
            (A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]),
        )

    def mat_inv(A):
        det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
        return ((A[1][1] * det, -A[0][1] * det), (-A[1][0] * det, A[0][0] * det))

    I2 = ((1, 0), (0, 1))
    R = ((0, -1), (1, -1))
    S = ((0, 1), (1, 0))
    d3_set = {I2}
    qd = deque([I2])
    while qd:
        cur = qd.popleft()
        for g in (R, S):
            nxt = mat_mul(cur, g)
            if nxt not in d3_set:
                d3_set.add(nxt)
                qd.append(nxt)
    d3_list = sorted(d3_set)
    d3_idx = {m: i for i, m in enumerate(d3_list)}
    ctbl = tuple(tuple(d3_idx[mat_mul(mat_mul(g, h), mat_inv(g))] for h in d3_list) for g in d3_list)
    vis6 = [0] * 6
    orbs6 = []
    for s in range(6):
        if vis6[s] == 0:
            stk = [s]
            vis6[s] = 1
            cnt = 0
            while stk:
                u = stk.pop()
                cnt += 1
                for r in ctbl:
                    if vis6[r[u]] == 0:
                        vis6[r[u]] = 1
                        stk.append(r[u])
            orbs6.append(cnt)

    inv2_c = sum(1 for l, r in ybe2 if all(l[l[x][y]][r[y][x]] == x and r[r[y][x]][l[x][y]] == y for x in range(2) for y in range(2)))
    inv3_c = sum(1 for l, r in ybe3 if all(l[l[x][y]][r[y][x]] == x and r[r[y][x]][l[x][y]] == y for x in range(3) for y in range(3)))

    got_t1 = {
        "benchmarks": {
            "oeis_A290887": [inv2_c, inv3_c, len(inv4)],
            "amv2022_irretractable_inv_ybe": [
                r_n2["irretractable_involutive"],
                r_n3["irretractable_involutive"],
                r_n4_inv["irretractable_involutive"],
            ],
            "oeis_A226172_faithful_connected_quandles": [
                racks_res["2"]["faithful_connected_quandles"],
                racks_res["3"]["faithful_connected_quandles"],
                racks_res["4"]["faithful_connected_quandles"],
                cq5_fc,
            ],
            "oeis_A001329_magmas": [mag_res["2"]["total_iso"], mag_res["3"]["total_iso"]],
        },
        "retraction": {
            "ybe_n2": r_n2,
            "ybe_n3": r_n3,
            "ybe_n4_inv": r_n4_inv,
            "v2_exch_trev_iso": r_v2,
            "v2_exch_trev_labeled_total": lab_tot,
            "v2_exch_trev_labeled_irretractable": lab_irr,
        },
        "self_closure": {
            "magmas_23": mag_res,
            "n4_bijective_action_closed": {
                "s4_4subsets_checked": sub_cnt,
                "order4_subgroups_in_S4": len(subs),
                "total_iso": len(iso4),
                "associative": n4_assoc,
                "ld": n4_ld,
            },
            "racks_234": racks_res,
            "connected_quandles_n5": {
                "total": len(cq5_iso),
                "faithful": cq5_fc,
                "faithful_action_closed": cq5_fac,
                "inn_orders": sorted(cq5_inns),
            },
            "conj_s3_n6_witness": {
                "n": len(ctbl),
                "bijective": 1 if all(len(set(r)) == 6 for r in ctbl) else 0,
                "left_ext": 1 if len(set(ctbl)) == 6 else 0,
                "action_closed": 1 if all(tuple(ctbl[x][ctbl[y][z]] for z in range(6)) in set(ctbl) for x in range(6) for y in range(6)) else 0,
                "ld": 1 if check_ld(ctbl, 6) else 0,
                "idempotent": 1 if all(ctbl[x][x] == x for x in range(6)) else 0,
                "non_comm": 1 if any(ctbl[x][y] != ctbl[y][x] for x in range(6) for y in range(6)) else 0,
                "connected": 1 if len(orbs6) == 1 else 0,
                "orbit_sizes": sorted(orbs6),
            },
        },
    }
    return got_t1, ld3_out


# ---------------- Countercheck 2: Pair-Table Moore Minimization & Edge-Slot 2D Delta-Complex ----------------

def pair_table_moore_classes(n_st: int, gen_maps: List[List[int]], obs: List[Tuple]) -> int:
    """Disjoint O(N^2) table-filling Moore minimization (zero Paige-Tarjan block splitting)."""
    dist = [[0] * n_st for _ in range(n_st)]
    for u in range(n_st):
        for v in range(u + 1, n_st):
            if obs[u] != obs[v]:
                dist[u][v] = 1
                dist[v][u] = 1
    changed = True
    while changed:
        changed = False
        for u in range(n_st):
            for v in range(u + 1, n_st):
                if dist[u][v] == 1:
                    continue
                for gm in gen_maps:
                    if dist[gm[u]][gm[v]] == 1:
                        dist[u][v] = 1
                        dist[v][u] = 1
                        changed = True
                        break
    seen = [0] * n_st
    classes = 0
    for u in range(n_st):
        if seen[u] == 1:
            continue
        classes += 1
        for v in range(u, n_st):
            if dist[u][v] == 0:
                seen[v] = 1
    return classes


def gf2_rref_rows(mat_in: List[List[int]]) -> Tuple[List[List[int]], List[int]]:
    m = [list(r) for r in mat_in]
    if not m:
        return m, []
    nr, nc = len(m), len(m[0])
    pivs = []
    r = 0
    for c in range(nc):
        piv = -1
        for i in range(r, nr):
            if m[i][c] == 1:
                piv = i
                break
        if piv == -1:
            continue
        m[r], m[piv] = m[piv], m[r]
        for i in range(nr):
            if i != r and m[i][c] == 1:
                for j in range(c, nc):
                    m[i][j] ^= m[r][j]
        pivs.append(c)
        r += 1
        if r == nr:
            break
    return m, pivs


def reconstruct_t2() -> dict:
    m3 = [[0, 0, 0], [2, 1, 1], [1, 2, 2]]
    t4 = [[0, 2, 3, 1], [3, 1, 0, 2], [1, 3, 2, 0], [2, 0, 1, 3]]

    # Disjoint row-list GF(2) cocycle solve for T_4
    eqs = []
    for x in range(4):
        r = [0] * 16
        r[x * 4 + x] = 1
        eqs.append(r)
    for x in range(4):
        for y in range(4):
            for z in range(4):
                r = [0] * 16
                for idx in (x * 4 + y, t4[x][y] * 4 + z, x * 4 + z, t4[x][z] * 4 + t4[y][z]):
                    r[idx] ^= 1
                if any(r):
                    eqs.append(r)
    rz, pz = gf2_rref_rows(eqs)
    free_z = [c for c in range(16) if c not in pz]
    zb = []
    for fc in free_z:
        v = [0] * 16
        v[fc] = 1
        for ri, pc in enumerate(pz):
            if rz[ri][fc] == 1:
                v[pc] = 1
        zb.append(v)
    b2 = []
    for a in range(4):
        r = [0] * 16
        for x in range(4):
            for y in range(4):
                r[x * 4 + y] = (1 if x == a else 0) ^ (1 if t4[x][y] == a else 0)
        b2.append(r)
    _, pb = gf2_rref_rows(b2)
    theta = [[0] * 4 for _ in range(4)]
    for cand in zb:
        _, pt = gf2_rref_rows(b2 + [cand])
        if len(pt) > len(pb):
            theta = [[cand[x * 4 + y] for y in range(4)] for x in range(4)]
            break

    def f_r3(x: int, y: int) -> Tuple[int, int]:
        return y, (2 * x - y) % 3

    def f_m3r(x: int, y: int) -> Tuple[int, int]:
        return y, m3[x][y]

    def f_m3l(x: int, y: int) -> Tuple[int, int]:
        return m3[x][y], x

    def f_m3u(x: int, y: int) -> Tuple[int, int]:
        return x, m3[x][y]

    def f_triv(x: int, y: int) -> Tuple[int, int]:
        return y, x

    def f_cyc3(x: int, y: int) -> Tuple[int, int]:
        return (y + 1) % 3, (x - 1) % 3

    def f_t4(x: int, y: int) -> Tuple[int, int]:
        return y, t4[x][y]

    def f_z4inv(x: int, y: int) -> Tuple[int, int]:
        return (y + 1) % 4, (x - 1) % 4

    specs = [
        ("R_3", 3, f_r3, None, (3, 4), (3, 4)),
        ("M_3_star_R", 3, f_m3r, None, (3, 4), (3, 4)),
        ("M_3_star_L", 3, f_m3l, None, (3, 4), (3, 4)),
        ("M_3_star_U", 3, f_m3u, None, (3, 4), (3, 4)),
        ("Triv_3", 3, f_triv, None, (3, 4), (3, 4)),
        ("Cyc_3", 3, f_cyc3, None, (3, 4), (3, 4)),
        ("T_4", 4, f_t4, None, (3, 4), (3,)),
        ("T_4_coc", 4, f_t4, theta, (3, 4), (3,)),
        ("Triv_4", 4, f_triv, None, (3, 4), (3,)),
        ("Z4_inv", 4, f_z4inv, None, (3, 4), (3,)),
    ]

    alg_res = {}
    for name, n, fn, coc, m_proj, m_bisim in specs:
        r1 = {(x, y): fn(x, y) for x in range(n) for y in range(n)}
        r2 = {k: r1[v] for k, v in r1.items()}
        l0 = sum(1 for a in range(n) for b in range(n) for c1 in range(n) for c2 in range(n) if r1[(a, r2[(b, c1)][0])][0] != r1[(a, r2[(b, c2)][0])][0])
        l2 = sum(1 for a in range(n) for b in range(n) for c1 in range(n) for c2 in range(n) if r1[(a, r2[(b, c1)][0])] != r1[(a, r2[(b, c2)][0])])
        r2s = sum(1 for a in range(n) for b in range(n) for c1 in range(n) for c2 in range(n) if r1[(r2[(c1, b)][1], a)][1] != r1[(r2[(c2, b)][1], a)][1])
        r2p = sum(1 for a in range(n) for b in range(n) for c1 in range(n) for c2 in range(n) if r1[(r2[(c1, b)][1], a)] != r1[(r2[(c2, b)][1], a)])
        ord_r = sum(1 for a in range(n) for b in range(n) for c in range(n) if r1[(r1[(a, b)][1], c)][1] != r1[(r1[(a, c)][1], b)][1])
        ord_l = sum(1 for a in range(n) for b in range(n) for c in range(n) if r1[(b, r1[(c, a)][0])][0] != r1[(c, r1[(b, a)][0])][0])

        reach0: Dict[Tuple[int, int], Set[Tuple[int, int]]] = {}
        for x in range(n):
            for y in range(n):
                cur = (x, y)
                ss = {cur}
                while True:
                    nxt = r1[cur]
                    if nxt in ss:
                        break
                    ss.add(nxt)
                    cur = nxt
                reach0[(x, y)] = ss

        by_m = {}
        for m in m_proj:
            base = list(itertools.product(range(n), repeat=m))
            has_c = coc is not None
            states = [(t, c) for t in base for c in (0, 1)] if has_c else base
            n_st = len(states)
            idx = {s: i for i, s in enumerate(states)}
            gm = [[0] * n_st for _ in range(m - 1)]
            adj: List[Set[int]] = [set() for _ in range(n_st)]
            for u, st in enumerate(states):
                tup, c = st if has_c else (st, 0)
                for gi in range(m - 1):
                    a, b = tup[gi], tup[gi + 1]
                    na, nb = r1[(a, b)]
                    nt = tup[:gi] + (na, nb) + tup[gi + 2 :]
                    v = idx[(nt, c ^ coc[a][b])] if has_c else idx[nt]
                    gm[gi][u] = v
                    adj[u].add(v)
                    adj[v].add(u)
            # Disjoint DFS WCCs for max_branch_k1, max_branch_k2
            vis = [0] * n_st
            br1 = br2 = 0
            for s in range(n_st):
                if vis[s] == 1:
                    continue
                stk = [s]
                vis[s] = 1
                comp = []
                while stk:
                    u = stk.pop()
                    comp.append(u)
                    for v in adj[u]:
                        if vis[v] == 0:
                            vis[v] = 1
                            stk.append(v)
                d1: Dict[Tuple, Set[Tuple]] = {}
                d2: Dict[Tuple, Set[Tuple]] = {}
                for u in comp:
                    tu = states[u][0] if has_c else states[u]
                    tv0 = states[gm[0][u]][0] if has_c else states[gm[0][u]]
                    tv1 = states[gm[1][u]][0] if has_c else states[gm[1][u]]
                    d1.setdefault(tu[:1], set()).add(tv0[:1])
                    d2.setdefault(tu[:2], set()).add(tv1[:2])
                for outs in d1.values():
                    if len(outs) > br1:
                        br1 = len(outs)
                for outs in d2.values():
                    if len(outs) > br2:
                        br2 = len(outs)
            chg = unera = 0
            for u in range(n_st):
                tu = states[u][0] if has_c else states[u]
                tv = states[gm[1][u]][0] if has_c else states[gm[1][u]]
                if tv[:2] != tu[:2]:
                    chg += 1
                    if tu[:2] not in reach0[tv[:2]]:
                        unera += 1
            rec_m = {
                "n_nodes": n_st,
                "max_branch_k1": br1,
                "max_branch_k2": br2,
                "changed_A2": chg,
                "internally_unerasable_A2": unera,
            }
            if m in m_bisim:
                ol1 = [(states[u][0] if has_c else states[u])[:1] for u in range(n_st)]
                ol2 = [(states[u][0] if has_c else states[u])[:2] for u in range(n_st)]
                or1 = [(states[u][0] if has_c else states[u])[-1:] for u in range(n_st)]
                or2 = [(states[u][0] if has_c else states[u])[-2:] for u in range(n_st)]
                rec_m["left_bisim_k1"] = pair_table_moore_classes(n_st, gm, ol1)
                rec_m["left_bisim_k2"] = pair_table_moore_classes(n_st, gm, ol2)
                rec_m["right_bisim_k1"] = pair_table_moore_classes(n_st, gm, or1)
                rec_m["right_bisim_k2"] = pair_table_moore_classes(n_st, gm, or2)
            by_m[str(m)] = rec_m

        alg_res[name] = {
            "det_r2_rel_left_reg0": l0,
            "det_r2_rel_left_A2": l2,
            "det_r2_rel_right_reg2": r2s,
            "det_r2_rel_right_A2": r2p,
            "order_sep_right": ord_r,
            "order_sep_left": ord_l,
            "by_m": by_m,
        }

    t4_invis = {}
    for m in (2, 3, 4):
        base = list(itertools.product(range(4), repeat=m))
        words = [w for L in range(1, 5) for w in itertools.product(range(m - 1), repeat=L)]
        db_tot = op_tot = 0
        for tup in base:
            db = op = 0
            for w in words:
                t0, c0 = list(tup), 0
                t1, c1 = list(tup), 1
                for gi in w:
                    a0, b0 = t0[gi], t0[gi + 1]
                    t0[gi], t0[gi + 1] = b0, t4[a0][b0]
                    c0 ^= theta[a0][b0]
                    a1, b1 = t1[gi], t1[gi + 1]
                    t1[gi], t1[gi + 1] = b1, t4[a1][b1]
                    c1 ^= theta[a1][b1]
                if t0 != t1:
                    db = 1
                if c0 != c1:
                    op = 1
            db_tot += db
            op_tot += op
        t4_invis[str(m)] = {
            "base_total": len(base),
            "positive_words_tested": len(words),
            "distinguishable_by_base_registers": db_tot,
            "maintaining_opposite_phase": op_tot,
        }

    # Disjoint 2D Delta-complex engine: triangle-edge-slot tables (tris, ef, tri_verts; ZERO alpha/phi!)
    def build_slot_dc(init_faces: List[Tuple[int, int, int]]):
        ekeys = sorted({(min(u, v), max(u, v)) for a, b, c in init_faces for u, v in ((a, b), (b, c), (c, a))})
        edge_ids = {k: i for i, k in enumerate(ekeys)}
        ef = [[(-1, -1), (-1, -1)] for _ in range(len(ekeys))]
        tris: List[List[Tuple[int, int]]] = []
        tri_verts: List[List[int]] = []
        max_v = 0
        for fi, (a, b, c) in enumerate(init_faces):
            max_v = max(max_v, a, b, c)
            row = []
            for s, (u, v) in enumerate(((a, b), (b, c), (c, a))):
                eid = edge_ids[(min(u, v), max(u, v))]
                dr = 0 if u < v else 1
                ef[eid][dr] = (fi, s)
                row.append((eid, dr))
            tris.append(row)
            tri_verts.append([a, b, c])
        return tris, ef, tri_verts, max_v + 1

    def slot_can_flip(ef: List[List[Tuple[int, int]]], e: int) -> bool:
        return ef[e][0][0] != ef[e][1][0]

    def slot_flip(tris: List[List[Tuple[int, int]]], ef: List[List[Tuple[int, int]]], tri_verts: List[List[int]], e: int) -> None:
        t0, s0 = ef[e][0]
        t1, s1 = ef[e][1]
        a = tris[t0][(s0 + 1) % 3]
        b = tris[t0][(s0 + 2) % 3]
        c = tris[t1][(s1 + 1) % 3]
        f = tris[t1][(s1 + 2) % 3]
        v_u = tri_verts[t0][s0]
        v_v = tri_verts[t0][(s0 + 1) % 3]
        v_w = tri_verts[t0][(s0 + 2) % 3]
        v_z = tri_verts[t1][(s1 + 2) % 3]
        # New t0: [(e, 0), f, a] with vertices [w, z, v]; New t1: [(e, 1), b, c] with vertices [z, w, u]
        tris[t0] = [(e, 0), f, a]
        tris[t1] = [(e, 1), b, c]
        tri_verts[t0] = [v_w, v_z, v_v]
        tri_verts[t1] = [v_z, v_w, v_u]
        ef[e][0] = (t0, 0)
        ef[f[0]][f[1]] = (t0, 1)
        ef[a[0]][a[1]] = (t0, 2)
        ef[e][1] = (t1, 0)
        ef[b[0]][b[1]] = (t1, 1)
        ef[c[0]][c[1]] = (t1, 2)

    def slot_subdiv(tris: List[List[Tuple[int, int]]], ef: List[List[Tuple[int, int]]], tri_verts: List[List[int]], t_idx: int, nvid: int) -> int:
        e0, e1, e2 = tris[t_idx]
        v0, v1, v2 = tri_verts[t_idx]
        base_e = len(ef)
        ne0, ne1, ne2 = base_e, base_e + 1, base_e + 2
        t_b = len(tris)
        t_c = t_b + 1
        ef.extend([[(-1, -1), (-1, -1)], [(-1, -1), (-1, -1)], [(-1, -1), (-1, -1)]])
        tris[t_idx] = [e0, (ne1, 0), (ne0, 1)]
        tris.append([e1, (ne2, 0), (ne1, 1)])
        tris.append([e2, (ne0, 0), (ne2, 1)])
        tri_verts[t_idx] = [v0, v1, nvid]
        tri_verts.append([v1, v2, nvid])
        tri_verts.append([v2, v0, nvid])
        ef[e0[0]][e0[1]] = (t_idx, 0)
        ef[ne1][0] = (t_idx, 1)
        ef[ne0][1] = (t_idx, 2)
        ef[e1[0]][e1[1]] = (t_b, 0)
        ef[ne2][0] = (t_b, 1)
        ef[ne1][1] = (t_b, 2)
        ef[e2[0]][e2[1]] = (t_c, 0)
        ef[ne0][0] = (t_c, 1)
        ef[ne2][1] = (t_c, 2)
        return nvid + 1

    def slot_vert_cycles(tris: List[List[Tuple[int, int]]], ef: List[List[Tuple[int, int]]]) -> List[int]:
        F = len(tris)
        vis: Set[Tuple[int, int]] = set()
        degs = []
        for t in range(F):
            for s in range(3):
                if (t, s) in vis:
                    continue
                cur = (t, s)
                c = 0
                while cur not in vis:
                    vis.add(cur)
                    c += 1
                    e, dr = tris[cur[0]][cur[1]]
                    to, so = ef[e][1 - dr]
                    cur = (to, (so + 1) % 3)
                degs.append(c)
        return degs

    def slot_canon_sig(tris: List[List[Tuple[int, int]]], ex: int, ey: int) -> Tuple:
        best = None
        for mp in (
            {(ex, 0): (-1, 0), (ex, 1): (-1, 1), (ey, 0): (-2, 0), (ey, 1): (-2, 1)},
            {(ex, 0): (-2, 0), (ex, 1): (-2, 1), (ey, 0): (-1, 0), (ey, 1): (-1, 1)},
            {(ex, 0): (-2, 1), (ex, 1): (-2, 0), (ey, 0): (-1, 1), (ey, 1): (-1, 0)},
            {(ex, 0): (-1, 1), (ex, 1): (-1, 0), (ey, 0): (-2, 1), (ey, 1): (-2, 0)},
        ):
            ft = []
            for row in tris:
                mr = tuple(mp.get(x, x) for x in row)
                ft.append(min((mr, (mr[1], mr[2], mr[0]), (mr[2], mr[0], mr[1]))))
            sig = tuple(sorted(ft))
            if best is None or sig < best:
                best = sig
        return best

    def slot_check_pents(tris: List[List[Tuple[int, int]]], ef: List[List[Tuple[int, int]]], tri_verts: List[List[int]]) -> List[int]:
        tot = blk = cls = shat = 0
        seen = set()
        for t in range(len(tris)):
            for sx, sy in ((0, 2), (1, 0), (2, 1)):
                ex, dx = tris[t][sx]
                ey, dy = tris[t][sy]
                if ex == ey:
                    continue
                pk = (min(ex, ey), max(ex, ey))
                if pk in seen:
                    continue
                tx = ef[ex][1 - dx][0]
                ty = ef[ey][1 - dy][0]
                if len({t, tx, ty}) != 3:
                    continue
                seen.add(pk)
                tot += 1
                ta = [list(r) for r in tris]
                efa = [list(r) for r in ef]
                tva = [list(r) for r in tri_verts]
                ok_a = slot_can_flip(efa, ex)
                if ok_a:
                    slot_flip(ta, efa, tva, ex)
                    ok_a = slot_can_flip(efa, ey)
                    if ok_a:
                        slot_flip(ta, efa, tva, ey)
                tb = [list(r) for r in tris]
                efb = [list(r) for r in ef]
                tvb = [list(r) for r in tri_verts]
                ok_b = slot_can_flip(efb, ey)
                if ok_b:
                    slot_flip(tb, efb, tvb, ey)
                    ok_b = slot_can_flip(efb, ex)
                    if ok_b:
                        slot_flip(tb, efb, tvb, ex)
                        ok_b = slot_can_flip(efb, ey)
                        if ok_b:
                            slot_flip(tb, efb, tvb, ey)
                if not (ok_a and ok_b):
                    blk += 1
                    continue
                if slot_canon_sig(ta, ex, ey) == slot_canon_sig(tb, ex, ey):
                    cls += 1
                else:
                    shat += 1
        return [tot, blk, cls, shat]

    s2_f = [(0, 1, 2), (0, 2, 3), (0, 3, 1), (1, 3, 2)]
    t2_f = [(i, (i + 1) % 7, (i + 3) % 7) for i in range(7)] + [(i, (i + 3) % 7, (i + 2) % 7) for i in range(7)]
    dc_res = {}
    for name, init_f, exp_chi in (("S2", s2_f, 2), ("T2", t2_f, 0)):
        tris, ef, tri_verts, nvid = build_slot_dc(init_f)
        side_ev: Dict[Tuple[int, int], int] = {(e, dr): -1 for e in range(len(ef)) for dr in (0, 1)}
        v0_init_sides: Set[Tuple[int, int]] = set()
        for t in range(len(tris)):
            for s in range(3):
                if tri_verts[t][s] == 0:
                    v0_init_sides.add(tris[t][s])
        ev_cone: List[int] = []
        ev_sub: List[int] = []
        chi_gb_ok_all = 1

        p_by_step = {}
        p0 = slot_check_pents(tris, ef, tri_verts)
        p_by_step["0"] = p0
        p_tot, p_blk, p_cls, p_shat = p0

        for step in range(1, 1501):
            flips = [e for e in range(len(ef)) if slot_can_flip(ef, e)]
            if (step % 3 == 0) and flips:
                e = flips[(step * 2654435761) % len(flips)]
                t0, _ = ef[e][0]
                t1, _ = ef[e][1]
                touched = list(tris[t0]) + list(tris[t1])
                pars = {side_ev[x] for x in touched if side_ev[x] != -1}
                in_c = 1 if (any(x in v0_init_sides for x in touched) or any(ev_cone[p] == 1 for p in pars)) else 0
                slot_flip(tris, ef, tri_verts, e)
                ev_id = len(ev_cone)
                ev_cone.append(in_c)
                ev_sub.append(0)
                for x in touched:
                    side_ev[x] = ev_id
            else:
                ti = (step * 2654435761) % len(tris)
                touched = list(tris[ti])
                pars = {side_ev[x] for x in touched if side_ev[x] != -1}
                in_c = 1 if (any(x in v0_init_sides for x in touched) or any(ev_cone[p] == 1 for p in pars)) else 0
                base_e = len(ef)
                nvid = slot_subdiv(tris, ef, tri_verts, ti, nvid)
                ev_id = len(ev_cone)
                ev_cone.append(in_c)
                ev_sub.append(1)
                for x in touched:
                    side_ev[x] = ev_id
                for ne in range(base_e, base_e + 3):
                    side_ev[(ne, 0)] = ev_id
                    side_ev[(ne, 1)] = ev_id

            # Verify chi & Gauss-Bonnet at EVERY SINGLE STEP 1..1500
            degs_s = slot_vert_cycles(tris, ef)
            v_s, e_s, f_s = len(degs_s), len(ef), len(tris)
            gb_s = sum(6 - dg for dg in degs_s)
            if v_s != nvid or (v_s - e_s + f_s) != exp_chi or gb_s != 6 * exp_chi:
                chi_gb_ok_all = 0

            if step in (10, 30, 100):
                ps = slot_check_pents(tris, ef, tri_verts)
                p_by_step[str(step)] = ps
                p_tot += ps[0]
                p_blk += ps[1]
                p_cls += ps[2]
                p_shat += ps[3]

        V, E, F = nvid, len(ef), len(tris)
        degs_before = [0] * V
        adj: List[Set[int]] = [set() for _ in range(V)]
        for t in range(F):
            for s in range(3):
                u = tri_verts[t][s]
                w = tri_verts[t][(s + 1) % 3]
                degs_before[u] += 1
                if u != w:
                    adj[u].add(w)
                    adj[w].add(u)
        gb = sum(6 - dg for dg in degs_before)

        sum_balls = [0] * 9
        v0_balls = [0] * 9
        v0_dist = [-1] * V
        for s in range(V):
            dist = [-1] * V
            dist[s] = 0
            q = deque([s])
            cnt = [0] * 9
            cnt[0] = 1
            while q:
                u = q.popleft()
                du = dist[u]
                if du >= 8 and s != 0:
                    continue
                nd = du + 1
                for w in adj[u]:
                    if dist[w] == -1:
                        dist[w] = nd
                        if nd <= 8:
                            cnt[nd] += 1
                        q.append(w)
            if s == 0:
                v0_dist = dist
            cum = 0
            for r in range(9):
                cum += cnt[r]
                sum_balls[r] += cum
                if s == 0:
                    v0_balls[r] = cum

        b2_flips = []
        for e in range(E):
            if slot_can_flip(ef, e):
                t0, s0 = ef[e][0]
                t1, s1 = ef[e][1]
                if v0_dist[tri_verts[t0][s0]] <= 2 and v0_dist[tri_verts[t1][s1]] <= 2:
                    b2_flips.append(e)
        out_b3_checked = sum(1 for w in range(V) if v0_dist[w] > 3)
        out_b3_chg = 0
        if b2_flips:
            tt = [list(r) for r in tris]
            eft = [list(r) for r in ef]
            tvt = [list(r) for r in tri_verts]
            slot_flip(tt, eft, tvt, b2_flips[0])
            degs_after = [0] * V
            for t in range(F):
                for s in range(3):
                    degs_after[tvt[t][s]] += 1
            for w in range(V):
                if v0_dist[w] > 3 and degs_after[w] != degs_before[w]:
                    out_b3_chg += 1

        dc_res[name] = {
            "final_V_E_F": [V, E, F],
            "final_chi": V - E + F,
            "final_gauss_bonnet": gb,
            "chi_gb_ok_all_1500": chi_gb_ok_all,
            "pentagons_total": p_tot,
            "pentagons_chord_blocked": p_blk,
            "pentagons_closed_2vs3": p_cls,
            "pentagons_shattered": p_shat,
            "pentagons_by_step": p_by_step,
            "sum_balls_r1_to_8": sum_balls[1:],
            "v0_balls_r2_4_6_8": [v0_balls[2], v0_balls[4], v0_balls[6], v0_balls[8]],
            "r3_unsat_lt_half_V": 1 if sum_balls[3] * 2 < V * V else 0,
            "r3_mean_ball_gt_3pow4": 1 if sum_balls[3] > V * 81 else 0,
            "r4_mean_ball_gt_4pow4": 1 if sum_balls[4] > V * 256 else 0,
            "all_events_outside_v0_future_cone": sum(1 for fl in ev_cone if fl == 0),
            "subdiv_13_total": sum(ev_sub),
            "subdiv_13_outside_v0_future_cone": sum(1 for fl, sb in zip(ev_cone, ev_sub) if sb == 1 and fl == 0),
            "outside_B3_vertices_checked": out_b3_checked,
            "outside_B3_vertex_deg_changes": out_b3_chg,
        }

    return {
        "t4_cocycle_dims": [len(zb), len(zb) - len(pb)],
        "algebras": alg_res,
        "t4_coc_local_invisibility": t4_invis,
        "delta_complexes_2d": dc_res,
    }


# ---------------- Countercheck 3: Iterative DFS Hurwitz + Row-List GF(2) Viability Funnel ----------------

def dfs_hurwitz_ind(lam: Tuple[Tuple[int, ...], ...], rho: Tuple[Tuple[int, ...], ...], n: int, m: int) -> Tuple[int, int]:
    states = list(itertools.product(range(n), repeat=m))
    idx = {s: i for i, s in enumerate(states)}
    ns = len(states)
    adj: List[List[int]] = [[] for _ in range(ns)]
    for u, tup in enumerate(states):
        for gi in range(m - 1):
            a, b = tup[gi], tup[gi + 1]
            na, nb = lam[a][b], rho[b][a]
            nt = tup[:gi] + (na, nb) + tup[gi + 2 :]
            v = idx[nt]
            adj[u].append(v)
            adj[v].append(u)

    vis = [0] * ns
    m1 = Counter()
    m2 = Counter()
    for s in range(ns):
        if vis[s] == 1:
            continue
        stk = [s]
        vis[s] = 1
        c1 = Counter()
        c2 = Counter()
        while stk:
            u = stk.pop()
            tup = states[u]
            c1[tup[0]] += 1
            c2[(tup[0], tup[1])] += 1
            for v in adj[u]:
                if vis[v] == 0:
                    vis[v] = 1
                    stk.append(v)
        v1 = list(c1.values())
        g1 = v1[0]
        for x in v1[1:]:
            g1 = math.gcd(g1, x)
        m1[tuple(sorted((k, x // g1) for k, x in c1.items()))] += 1
        v2 = list(c2.values())
        g2 = v2[0]
        for x in v2[1:]:
            g2 = math.gcd(g2, x)
        m2[tuple(sorted((k, x // g2) for k, x in c2.items()))] += 1
    return (
        sum(v * (v - 1) // 2 for v in m1.values() if v > 1),
        sum(v * (v - 1) // 2 for v in m2.values() if v > 1),
    )


def rowlist_h2_dim(tbl: List[List[int]], is_right: bool) -> int:
    n = len(tbl)
    nv = n * n
    eqs = []
    for x in range(n):
        r = [0] * nv
        r[x * n + x] = 1
        eqs.append(r)
    b2 = []
    if is_right:
        for x in range(n):
            for y in range(n):
                for z in range(n):
                    r = [0] * nv
                    for idx in (x * n + y, tbl[x][y] * n + z, x * n + z, tbl[x][z] * n + tbl[y][z]):
                        r[idx] ^= 1
                    if any(r):
                        eqs.append(r)
        for a in range(n):
            r = [0] * nv
            for x in range(n):
                for y in range(n):
                    r[x * n + y] = (1 if x == a else 0) ^ (1 if tbl[x][y] == a else 0)
            if any(r):
                b2.append(r)
    else:
        for x in range(n):
            for y in range(n):
                for z in range(n):
                    r = [0] * nv
                    for idx in (y * n + z, x * n + tbl[y][z], x * n + z, tbl[x][y] * n + tbl[x][z]):
                        r[idx] ^= 1
                    if any(r):
                        eqs.append(r)
        for a in range(n):
            r = [0] * nv
            for x in range(n):
                for y in range(n):
                    r[x * n + y] = (1 if y == a else 0) ^ (1 if tbl[x][y] == a else 0)
            if any(r):
                b2.append(r)
    _, pz = gf2_rref_rows(eqs)
    _, pb = gf2_rref_rows(b2)
    return (nv - len(pz)) - len(pb)


def reconstruct_t3(ybe2: List[Tuple], ybe3: List[Tuple], inv4: List[Tuple], et4: List[Tuple], ld3: List[Tuple]) -> dict:
    t4_tbl = [[0, 2, 3, 1], [3, 1, 0, 2], [1, 3, 2, 0], [2, 0, 1, 3]]
    t4_law = (
        tuple(tuple(range(4)) for _ in range(4)),
        tuple(tuple(t4_tbl[x][y] for x in range(4)) for y in range(4)),
    )
    p2 = list(itertools.permutations(range(2)))
    p3 = list(itertools.permutations(range(3)))
    p4 = list(itertools.permutations(range(4)))
    i2 = {p: inv_p(p) for p in p2}
    i3 = {p: inv_p(p) for p in p3}
    i4 = {p: inv_p(p) for p in p4}

    ld3_rR = [canon_pair(tuple(tuple(range(3)) for _ in range(3)), tbl, 3, p3, i3) for tbl in ld3]
    ld3_rL = [canon_pair(tbl, tuple(tuple(range(3)) for _ in range(3)), 3, p3, i3) for tbl in ld3]

    distinct_union = set()
    for flist, nv, ps, ivs in (
        (ybe2, 2, p2, i2), (ybe3, 3, p3, i3), (inv4, 4, p4, i4), (et4, 4, p4, i4),
        ([t4_law], 4, p4, i4), (ld3_rR, 3, p3, i3), (ld3_rL, 3, p3, i3),
    ):
        for lam, rho in flist:
            distinct_union.add((nv, canon_pair(lam, rho, nv, ps, ivs)))

    fams_in = [
        ("ybe_n2", ybe2, 2),
        ("ybe_n3", ybe3, 3),
        ("ybe_n4_inv", inv4, 4),
        ("v2_n4_exch_trev", et4, 4),
        ("T_4_quandle", [t4_law], 4),
        ("ld_n3_rR", ld3_rR, 3),
        ("ld_n3_rL", ld3_rL, 3),
    ]

    fams_out = {}
    for fname, laws, n in fams_in:
        id_p = tuple(range(n))
        got = {
            "total": len(laws),
            "ybe_ok_count": 0,
            "C1_ext": 0,
            "C2_non_ab": 0,
            "C3_rel_r2": 0,
            "C4_ord_sep": 0,
            "C5_loc_ind": 0,
            "C6_H2": 0,
            "indecomposable": 0,
            "C1_and_C3": 0,
            "C2_and_C3": 0,
            "C1_and_indec": 0,
            "C1_to_C4": 0,
            "C1_to_C4_and_indec": 0,
            "C1_to_C5": 0,
            "C1_to_C5_and_indec": 0,
            "C1_to_C6": 0,
        }
        for lam, rho in laws:
            got["ybe_ok_count"] += 1 if ybe_ok(lam, rho, n) else 0
            f_ext = 1 if len({(lam[x], rho[x]) for x in range(n)}) == n else 0
            gens = list(set(lam) | set(rho))
            f_na = 1 if any(mul_p(a, b) != mul_p(b, a) for a in gens for b in gens) else 0
            f_indec = undir_indec_dfs(gens, n)

            r1 = {(x, y): (lam[x][y], rho[y][x]) for x in range(n) for y in range(n)}
            r2 = {k: r1[v] for k, v in r1.items()}
            pls = set()
            for st in r1:
                seen_s = {}
                cur = st
                step = 0
                while cur not in seen_s:
                    seen_s[cur] = step
                    cur = r1[cur]
                    step += 1
                pls.add(step - seen_s[cur])
            ord_r = 1
            for pl in pls:
                ord_r = (ord_r * pl) // math.gcd(ord_r, pl)

            f_r2 = 1 if any(
                len({r1[(a, r2[(b, c)][0])] for c in range(n)}) > 1
                or len({r1[(r2[(c, b)][1], a)] for c in range(n)}) > 1
                for a in range(n) for b in range(n)
            ) else 0
            osep = 1 if any(
                r1[(r1[(a, b)][1], c)][1] != r1[(r1[(a, c)][1], b)][1]
                or r1[(b, r1[(c, a)][0])][0] != r1[(c, r1[(b, a)][0])][0]
                for a in range(n) for b in range(n) for c in range(n)
            ) else 0
            f_ord = 1 if (ord_r > 2 and osep == 1) else 0

            f_ind = 0
            for m in (2, 3, 4):
                i1, i2 = dfs_hurwitz_ind(lam, rho, n, m)
                if i1 > 0 or i2 > 0:
                    f_ind = 1
                    break

            f_h2 = 0
            if all(lam[x] == id_p for x in range(n)) and all(len(set(rho[y])) == n for y in range(n)):
                tbl = [[rho[y][x] for y in range(n)] for x in range(n)]
                if all(tbl[x][x] == x for x in range(n)) and rowlist_h2_dim(tbl, True) > 0:
                    f_h2 = 1
            elif all(rho[y] == id_p for y in range(n)) and all(len(set(lam[x])) == n for x in range(n)):
                tbl = [[lam[x][y] for y in range(n)] for x in range(n)]
                if all(tbl[x][x] == x for x in range(n)) and rowlist_h2_dim(tbl, False) > 0:
                    f_h2 = 1

            got["C1_ext"] += f_ext
            got["C2_non_ab"] += f_na
            got["C3_rel_r2"] += f_r2
            got["C4_ord_sep"] += f_ord
            got["C5_loc_ind"] += f_ind
            got["C6_H2"] += f_h2
            got["indecomposable"] += f_indec
            if f_ext == 1 and f_r2 == 1:
                got["C1_and_C3"] += 1
            if f_na == 1 and f_r2 == 1:
                got["C2_and_C3"] += 1
            if f_ext == 1 and f_indec == 1:
                got["C1_and_indec"] += 1
            if f_ext == 1 and f_na == 1 and f_r2 == 1 and f_ord == 1:
                got["C1_to_C4"] += 1
                if f_indec == 1:
                    got["C1_to_C4_and_indec"] += 1
                if f_ind == 1:
                    got["C1_to_C5"] += 1
                    if f_indec == 1:
                        got["C1_to_C5_and_indec"] += 1
                    if f_h2 == 1:
                        got["C1_to_C6"] += 1

        fams_out[fname] = got

    return {
        "family_evaluations_sum": sum(v["total"] for v in fams_out.values()),
        "distinct_iso_classes_union_total": len(distinct_union),
        "families": fams_out,
    }


def main() -> None:
    check_ast_hygiene(SCRIPT_PATH)
    prod = json.loads(PROD_OUT_PATH.read_text(encoding="utf-8"))

    ybe2 = enum_ybe_full(2)
    ybe3 = enum_ybe_full(3)
    inv4, et4, lab_tot, lab_irr = enum_n4_inv_and_etrev()

    got_t1, ld3 = reconstruct_t1(ybe2, ybe3, inv4, et4, lab_tot, lab_irr)
    got_t2 = reconstruct_t2()
    got_t3 = reconstruct_t3(ybe2, ybe3, inv4, et4, ld3)

    d1, l1 = diff_json_trees(got_t1, prod["theorem_1_extensional_self_closure"])
    d2, l2 = diff_json_trees(got_t2, prod["theorem_2_inside_view_and_delta_complexes"])
    d3, l3 = diff_json_trees(got_t3, prod["theorem_3_viability_razor_funnel"])

    # Also assert top-level key sets match 100%
    top_diff = 0 if set(prod.keys()) == {
        "theorem_1_extensional_self_closure",
        "theorem_2_inside_view_and_delta_complexes",
        "theorem_3_viability_razor_funnel",
    } else 1

    sys.stdout.write(
        f"COUNTERCHECK_QHC4: P1_diffs={d1}({l1} leaves) P2_diffs={d2}({l2} leaves) P3_diffs={d3}({l3} leaves) top_diff={top_diff}\n"
    )
    if d1 == 0 and d2 == 0 and d3 == 0 and top_diff == 0:
        sys.stdout.write("COUNTERCHECK_VERDICT: PASS\n")
        sys.exit(0)
    sys.stdout.write("COUNTERCHECK_VERDICT: FAIL\n")
    sys.exit(1)


if __name__ == "__main__":
    main()
