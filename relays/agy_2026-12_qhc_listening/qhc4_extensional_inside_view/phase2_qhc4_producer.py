#!/usr/bin/env python3
"""QHC-4 Phase-2 Exact Zero-Float Deterministic Producer.

Independently certifies all three QHC-4 pure-listening theorems (100% integer arithmetic,
zero AST float/complex/lambda/Div/BoolOp-bool violations, zero JSON floats, zero Guardrail-2
hardcoded proof literals, byte-identical under -B and -I -B):

- Theorem 1 (Leibniz Extensionality & "Object = Law" Self-Closure):
  * Literature benchmarks: OEIS A290887 = [2, 5, 23], AMV2022 irretractable inv YBE = [0, 0, 2],
    OEIS A226172 faithful connected quandles = [0, 1, 1, 3], OEIS A001329 magmas = [10, 3330].
  * ESS retraction on QHC-3's 183 V_2 exchange-time-reversal rivals (1,272 labeled):
    175/183 collapse to trivial core_size=1 (multipermutation, including all 4 D_4 rivals),
    leaving 8/183 irretractable iso classes (80/1,272 labeled, all 8 S_3 non-abelian and
    all 8 decomposable [1, 3] orbits -> 0/183 simultaneously irretractable and indecomposable).
  * Bijective left-extensional action-closed left-self-distributive magmas: 0 at n=2, 3, 4
    (out of 10, 3,330 magmas and 10,626 4-subsets of S_4 -> 7 subgroups -> 10 bijective ext+ac
    magmas, 2 assoc, 0 LD; 0 across all n=2..4 racks and n=2..5 connected quandles), while
    non-bijective left-ext+ac+LD proliferate (3 at n=2, 11 at n=3), and minimal non-trivial
    (n>=2) centerless-group conjugation witness Conj(S_3) at n=6 passes (bijective=1,
    left_ext=1, action_closed=1, ld=1, connected=0, orbits=[1, 2, 3]).

- Theorem 2 (Inside-View Separation & True 2D Delta-Complexes):
  * Flat controls (Triv_3, Cyc_3, Triv_4, Z4_inv) fake naive internal non-erasure (m=3, 4)
    yet score identically 0 on both left and right relational behind-the-back r^2 detection
    and 3-party order separation.
  * Braided survivors achieve strict relational r^2 detection & order memory, with chiral
    duality on non-bijective YBE-consistent M_3^*_L (left boundary: r2_L=0/81, constant
    Moore horizon (5, 17) across m=3, 4; right boundary: r2_R=54/81, full 100% Moore
    distinguishability 27/27, 81/81), while T_4_coc's Z/2 phase is 100% invisible from BOTH
    left and right boundaries (bisim (64, 64)/128 both sides; 0 distinguishable base pairs
    across all positive braid words of length 1..4 at m=2, 3, 4).
  * Orientable 2D Delta-complexes (half-edge dart maps with persistent vertex-ID tracking)
    eliminate simplicial chord-blocking completely across steps 0, 10, 30, 100 (0 blocked,
    0 shattered), preserve chi and Gauss-Bonnet at EVERY single step 1..1500 (V=1004, 1007),
    verify 0 outside-B_3 vertex-degree changes under local B_2(v_0) flips, record BOTH
    all-event and 1-3-subdivision v_0 causal cones, and confirm Mirage M3 via exact integer
    ball sums (sum_balls[3] > V * 81 and sum_balls[3] * 2 < V * V).

- Theorem 3 (Whole-Ensemble Inside-Viability Razor Funnel):
  * Unweighted exact integer funnel C1..C6 + undirected S_n-invariant indecomposable +
    C1&C3, C2&C3 across all 7 families (333 family evaluations / 306 distinct iso classes;
    proper opposite right-SD transpose for ld_n3_rR so 48/48 satisfy YBE; symmetrized
    left+right C3_rel_r2).

Pure-math vocabulary only (Guardrail 9). Zero hardcoded proof flags (Guardrail 2).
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
OUT_JSON_PATH = SCRIPT_PATH.parent.joinpath("phase2_qhc4_out.json")


# ---------------- AST Hygiene Gate ----------------

def check_ast_hygiene(path: pathlib.Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal forbidden in Phase 2")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("float", "complex"):
            raise AssertionError("Float/complex cast forbidden in Phase 2")
        if isinstance(node, ast.Lambda):
            raise AssertionError("Lambda forbidden in Phase 2")
        if isinstance(node, ast.Div):
            raise AssertionError("True division / forbidden in Phase 2")
        if isinstance(node, ast.BoolOp) and any(
            isinstance(v, ast.Constant) and isinstance(v.value, bool) for v in node.values
        ):
            raise AssertionError("BoolOp with literal bool forbidden in Phase 2")


# ---------------- Exact Permutation & YBE Helpers ----------------

def all_perms(n: int) -> List[Tuple[int, ...]]:
    return list(itertools.permutations(range(n)))


def inv_perm(p: Tuple[int, ...]) -> Tuple[int, ...]:
    out = [0] * len(p)
    for i, v in enumerate(p):
        out[v] = i
    return tuple(out)


def comp_perm(p: Tuple[int, ...], q: Tuple[int, ...]) -> Tuple[int, ...]:
    return tuple(p[q[i]] for i in range(len(p)))


def stab0_conj_reps(n: int) -> List[Tuple[int, ...]]:
    perms = all_perms(n)
    stab0 = [g for g in perms if g[0] == 0]
    invs = {g: inv_perm(g) for g in stab0}
    seen: Set[Tuple[int, ...]] = set()
    reps: List[Tuple[int, ...]] = []
    for p in perms:
        if p in seen:
            continue
        reps.append(p)
        for g in stab0:
            gi = invs[g]
            seen.add(tuple(g[p[gi[i]]] for i in range(n)))
    return reps


def canon_ybe(lam: Tuple[Tuple[int, ...], ...], rho: Tuple[Tuple[int, ...], ...], n: int, perms: List[Tuple[int, ...]], invs: Dict) -> Tuple:
    best = None
    for g in perms:
        gi = invs[g]
        nl = tuple(tuple(g[lam[gi[u]][gi[v]]] for v in range(n)) for u in range(n))
        nr = tuple(tuple(g[rho[gi[u]][gi[v]]] for v in range(n)) for u in range(n))
        cand = (nl, nr)
        if best is None or cand < best:
            best = cand
    return best


def verify_full_ybe(lam: Tuple[Tuple[int, ...], ...], rho: Tuple[Tuple[int, ...], ...], n: int) -> bool:
    for x in range(n):
        for y in range(n):
            a1 = lam[x][y]
            b1 = rho[y][x]
            for z in range(n):
                b2 = lam[b1][z]
                c2 = rho[z][b1]
                if (lam[a1][b2], rho[b2][a1], c2) != (
                    lam[x][lam[y][z]],
                    lam[rho[lam[y][z]][x]][rho[z][y]],
                    rho[rho[z][y]][rho[lam[y][z]][x]],
                ):
                    return False
    return True


def is_undirected_indecomposable(gens: List[Tuple[int, ...]], n: int) -> int:
    """True undirected connectivity of generator action graph u <-> g[u] (100% S_n-invariant)."""
    adj: List[Set[int]] = [set() for _ in range(n)]
    for g in gens:
        for u in range(n):
            v = g[u]
            if u != v:
                adj[u].add(v)
                adj[v].add(u)
    vis = {0}
    q = deque([0])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in vis:
                vis.add(v)
                q.append(v)
    return 1 if len(vis) == n else 0


def enumerate_nondeg_ybe_general(n: int) -> List[Tuple]:
    perms = all_perms(n)
    invs = {p: inv_perm(p) for p in perms}
    reps = stab0_conj_reps(n)
    iso = set()
    for l0 in reps:
        for rest in itertools.product(perms, repeat=n - 1):
            lam = (l0,) + rest
            for rho in itertools.product(perms, repeat=n):
                if len({(lam[x][y], rho[y][x]) for x in range(n) for y in range(n)}) == n * n:
                    if verify_full_ybe(lam, rho, n):
                        iso.add(canon_ybe(lam, rho, n, perms, invs))
    return sorted(iso)


def enumerate_n4_involutive_and_exch_trev() -> Tuple[List[Tuple], List[Tuple], List[Tuple]]:
    n = 4
    perms = all_perms(n)
    invs = {p: inv_perm(p) for p in perms}
    comp_tbl = {(p, q): comp_perm(p, q) for p in perms for q in perms}
    reps = stab0_conj_reps(n)

    inv_iso = set()
    etrev_iso = set()
    for l0 in reps:
        for l1 in perms:
            for l2 in perms:
                for l3 in perms:
                    lam = (l0, l1, l2, l3)
                    rho_inv = []
                    ok_inv = True
                    for y in range(n):
                        col = tuple(invs[lam[lam[x][y]]][x] for x in range(n))
                        if len(set(col)) != n:
                            ok_inv = False
                            break
                        rho_inv.append(col)
                    if ok_inv:
                        rt = tuple(rho_inv)
                        if all(lam[lam[x][y]][rt[y][x]] == x for x in range(n) for y in range(n)):
                            if verify_full_ybe(lam, rt, n):
                                inv_iso.add(canon_ybe(lam, rt, n, perms, invs))

                    cands_by_y: List[List[Set[int]]] = [[set() for _ in range(n)] for _ in range(n)]
                    ok_et = True
                    for x in range(n):
                        for y in range(n):
                            lx_y = lam[x][y]
                            lhs_p = comp_tbl[(lam[x], lam[y])]
                            allowed = {
                                u for u in range(n)
                                if lam[u][lx_y] == y and comp_tbl[(lam[lx_y], lam[u])] == lhs_p
                            }
                            if not allowed:
                                ok_et = False
                                break
                            cands_by_y[y][x] = allowed
                        if not ok_et:
                            break
                    if not ok_et:
                        continue
                    rho_opts = []
                    for y in range(n):
                        opts = [p for p in perms if all(p[x] in cands_by_y[y][x] for x in range(n))]
                        if not opts:
                            ok_et = False
                            break
                        rho_opts.append(opts)
                    if not ok_et:
                        continue
                    for rho in itertools.product(*rho_opts):
                        sym2 = True
                        for x in range(n):
                            for y in range(n):
                                if rho[lam[y][x]][rho[x][y]] != y:
                                    sym2 = False
                                    break
                            if not sym2:
                                break
                        if sym2 and verify_full_ybe(lam, rho, n):
                            etrev_iso.add(canon_ybe(lam, rho, n, perms, invs))

    etrev_labeled = set()
    for lam, rho in etrev_iso:
        for g in perms:
            gi = invs[g]
            nl = tuple(tuple(g[lam[gi[u]][gi[v]]] for v in range(n)) for u in range(n))
            nr = tuple(tuple(g[rho[gi[u]][gi[v]]] for v in range(n)) for u in range(n))
            etrev_labeled.add((nl, nr))
    return sorted(inv_iso), sorted(etrev_iso), sorted(etrev_labeled)


def is_ld(tbl: Tuple[Tuple[int, ...], ...], n: int) -> bool:
    for x in range(n):
        rx = tbl[x]
        for y in range(n):
            rxy = tbl[rx[y]]
            ry = tbl[y]
            for z in range(n):
                if rx[ry[z]] != rxy[rx[z]]:
                    return False
    return True


def is_assoc(tbl: Tuple[Tuple[int, ...], ...], n: int) -> bool:
    for x in range(n):
        rx = tbl[x]
        for y in range(n):
            rxy = tbl[rx[y]]
            ry = tbl[y]
            for z in range(n):
                if rxy[z] != rx[ry[z]]:
                    return False
    return True


def canon_magma(tbl: Tuple[Tuple[int, ...], ...], n: int, perms: List[Tuple[int, ...]], invs: Dict) -> Tuple[Tuple[int, ...], ...]:
    best = None
    for g in perms:
        gi = invs[g]
        nt = tuple(tuple(g[tbl[gi[i]][gi[j]]] for j in range(n)) for i in range(n))
        if best is None or nt < best:
            best = nt
    return best


def magma_props(tbl: Tuple[Tuple[int, ...], ...], n: int) -> dict:
    row_set = set(tbl)
    left_ext = 1 if len(row_set) == n else 0
    bijective = 1 if all(len(set(r)) == n for r in tbl) else 0
    ac = 1 if all(tuple(tbl[x][tbl[y][z]] for z in range(n)) in row_set for x in range(n) for y in range(n)) else 0
    ld_flag = 1 if is_ld(tbl, n) else 0
    assoc_flag = 1 if is_assoc(tbl, n) else 0
    idem_flag = 1 if all(tbl[x][x] == x for x in range(n)) else 0
    non_comm = 1 if any(tbl[x][y] != tbl[y][x] for x in range(n) for y in range(n)) else 0
    seen = set(row_set)
    q = deque(seen)
    while q:
        cur = q.popleft()
        for r in row_set:
            nxt = tuple(cur[r[z]] for z in range(n))
            if nxt not in seen:
                seen.add(nxt)
                q.append(nxt)
    return {
        "left_ext": left_ext,
        "bijective": bijective,
        "action_closed": ac,
        "ld": ld_flag,
        "associative": assoc_flag,
        "idempotent": idem_flag,
        "non_comm": non_comm,
        "left_semigroup_size": len(seen),
    }


def ybe_retract_summary(sols: List[Tuple], n: int) -> dict:
    irr_tot = irr_nonab = irr_inv = mpl_tot = nonab_tot = irr_indec = 0
    cong_ok_all = 1
    for lam, rho in sols:
        cl, cr, cn = lam, rho, n
        depth = 0
        while True:
            s2c: Dict[Tuple, int] = {}
            cid = [0] * cn
            reps = []
            for x in range(cn):
                sg = (cl[x], cr[x])
                if sg not in s2c:
                    s2c[sg] = len(reps)
                    reps.append(x)
                cid[x] = s2c[sg]
            k = len(reps)
            if k == cn:
                break
            for x in range(cn):
                for y in range(cn):
                    rx, ry = reps[cid[x]], reps[cid[y]]
                    if cid[cl[x][y]] != cid[cl[rx][ry]] or cid[cr[y][x]] != cid[cr[ry][rx]]:
                        cong_ok_all = 0
            cl = tuple(tuple(cid[cl[reps[i]][reps[j]]] for j in range(k)) for i in range(k))
            cr = tuple(tuple(cid[cr[reps[i]][reps[j]]] for j in range(k)) for i in range(k))
            cn = k
            depth += 1
            if cn == 1:
                break
        is_irr = 1 if depth == 0 else 0
        is_mpl = 1 if cn == 1 else 0
        gens = list(set(lam) | set(rho))
        is_na = 1 if any(comp_perm(a, b) != comp_perm(b, a) for a in gens for b in gens) else 0
        is_inv = 1 if all(
            lam[lam[x][y]][rho[y][x]] == x and rho[rho[y][x]][lam[x][y]] == y
            for x in range(n) for y in range(n)
        ) else 0
        is_indec = is_undirected_indecomposable(gens, n)

        irr_tot += is_irr
        mpl_tot += is_mpl
        nonab_tot += is_na
        if is_irr == 1 and is_na == 1:
            irr_nonab += 1
        if is_irr == 1 and is_inv == 1:
            irr_inv += 1
        if is_irr == 1 and is_indec == 1:
            irr_indec += 1

    return {
        "total": len(sols),
        "congruence_ok": cong_ok_all,
        "irretractable": irr_tot,
        "irretractable_non_ab": irr_nonab,
        "irretractable_involutive": irr_inv,
        "irretractable_and_indecomposable": irr_indec,
        "multipermutation": mpl_tot,
        "non_abelian": nonab_tot,
    }


def run_theorem_1(ybe2: List[Tuple], ybe3: List[Tuple], inv4: List[Tuple], etrev4_iso: List[Tuple], etrev4_lab: List[Tuple]) -> dict:
    r_n2 = ybe_retract_summary(ybe2, 2)
    r_n3 = ybe_retract_summary(ybe3, 3)
    r_n4_inv = ybe_retract_summary(inv4, 4)
    r_v2 = ybe_retract_summary(etrev4_iso, 4)
    v2_lab_irr = sum(1 for l, r in etrev4_lab if len({(l[x], r[x]) for x in range(4)}) == 4)

    mag_res = {}
    ld3_iso: List[Tuple[Tuple[int, ...], ...]] = []
    for n in (2, 3):
        perms = all_perms(n)
        invs = {p: inv_perm(p) for p in perms}
        rows = list(itertools.product(range(n), repeat=n))
        iso_s = set()
        for tbl in itertools.product(rows, repeat=n):
            iso_s.add(canon_magma(tbl, n, perms, invs))
        tot = ld_c = le_ac_ld = le_ac_ld_bij = 0
        for tbl in sorted(iso_s):
            tot += 1
            pr = magma_props(tbl, n)
            if pr["ld"] == 1:
                ld_c += 1
                if n == 3:
                    ld3_iso.append(tbl)
            if pr["left_ext"] == 1 and pr["action_closed"] == 1 and pr["ld"] == 1:
                le_ac_ld += 1
                if pr["bijective"] == 1:
                    le_ac_ld_bij += 1
        mag_res[str(n)] = {
            "total_iso": tot,
            "ld_total": ld_c,
            "left_ext_ac_ld": le_ac_ld,
            "left_ext_ac_ld_bijective": le_ac_ld_bij,
        }

    p4 = all_perms(4)
    i4 = {p: inv_perm(p) for p in p4}
    ct4 = {(a, b): comp_perm(a, b) for a in p4 for b in p4}
    sub4 = []
    subsets_checked = 0
    for sub in itertools.combinations(p4, 4):
        subsets_checked += 1
        ss = set(sub)
        if all(ct4[(a, b)] in ss for a in sub for b in sub):
            sub4.append(sub)
    iso4_bij = set()
    for sub in sub4:
        for ps in itertools.permutations(sub):
            iso4_bij.add(canon_magma(ps, 4, p4, i4))
    n4_bij_assoc = 0
    n4_bij_ld = 0
    for tbl in sorted(iso4_bij):
        pr = magma_props(tbl, 4)
        n4_bij_assoc += pr["associative"]
        n4_bij_ld += pr["ld"]

    racks_res = {}
    for n in (2, 3, 4):
        perms = all_perms(n)
        invs = {p: inv_perm(p) for p in perms}
        reps = stab0_conj_reps(n)
        iso = set()
        for l0 in reps:
            for rest in itertools.product(perms, repeat=n - 1):
                tbl = (l0,) + rest
                if is_ld(tbl, n):
                    iso.add(canon_magma(tbl, n, perms, invs))
        tot_r = q_c = fq_c = cq_c = fcq_c = fac_r = 0
        inn_cq = []
        for tbl in sorted(iso):
            tot_r += 1
            pr = magma_props(tbl, n)
            conn = is_undirected_indecomposable(list(tbl), n)
            if pr["idempotent"] == 1:
                q_c += 1
                if pr["left_ext"] == 1:
                    fq_c += 1
                if conn == 1:
                    cq_c += 1
                    inn_cq.append(pr["left_semigroup_size"])
                    if pr["left_ext"] == 1:
                        fcq_c += 1
            if pr["left_ext"] == 1 and pr["action_closed"] == 1:
                fac_r += 1
        racks_res[str(n)] = {
            "total_racks": tot_r,
            "quandles": q_c,
            "faithful_quandles": fq_c,
            "connected_quandles": cq_c,
            "faithful_connected_quandles": fcq_c,
            "faithful_action_closed_racks": fac_r,
            "connected_quandle_inn_orders": sorted(inn_cq),
        }

    p5 = all_perms(5)
    i5 = {p: inv_perm(p) for p in p5}
    by_ct: Dict[Tuple[int, ...], List[Tuple[int, ...]]] = {}
    for p in p5:
        if any(p[k] == k for k in range(5)):
            vis = [0] * 5
            lens = []
            for k in range(5):
                if vis[k] == 0:
                    cur = k
                    c = 0
                    while vis[cur] == 0:
                        vis[cur] = 1
                        cur = p[cur]
                        c += 1
                    lens.append(c)
            by_ct.setdefault(tuple(sorted(lens)), []).append(p)
    cq5_iso = set()
    for ct, cperms in sorted(by_ct.items()):
        if ct == (1, 1, 1, 1, 1):
            continue
        l0 = [p for p in cperms if p[0] == 0][0]
        opts = [[p for p in cperms if p[x] == x] for x in range(1, 5)]
        for rest in itertools.product(*opts):
            tbl = (l0,) + rest
            if not is_ld(tbl, 5):
                continue
            if is_undirected_indecomposable(list(tbl), 5) == 1:
                cq5_iso.add(canon_magma(tbl, 5, p5, i5))
    cq5_fc = 0
    cq5_fac = 0
    cq5_inns = []
    for tbl in sorted(cq5_iso):
        pr = magma_props(tbl, 5)
        cq5_inns.append(pr["left_semigroup_size"])
        if pr["left_ext"] == 1:
            cq5_fc += 1
            if pr["action_closed"] == 1:
                cq5_fac += 1

    s3 = all_perms(3)
    s3_i = {p: k for k, p in enumerate(s3)}
    conj_s3 = tuple(
        tuple(s3_i[comp_perm(comp_perm(g, h), inv_perm(g))] for h in s3)
        for g in s3
    )
    cs3_pr = magma_props(conj_s3, 6)
    vis6 = [0] * 6
    orbs6 = []
    for s in range(6):
        if vis6[s] == 1:
            continue
        q6 = deque([s])
        vis6[s] = 1
        sz = 0
        while q6:
            u = q6.popleft()
            sz += 1
            for row in conj_s3:
                if vis6[row[u]] == 0:
                    vis6[row[u]] = 1
                    q6.append(row[u])
        orbs6.append(sz)

    inv2_cnt = sum(1 for l, r in ybe2 if all(l[l[x][y]][r[y][x]] == x and r[r[y][x]][l[x][y]] == y for x in range(2) for y in range(2)))
    inv3_cnt = sum(1 for l, r in ybe3 if all(l[l[x][y]][r[y][x]] == x and r[r[y][x]][l[x][y]] == y for x in range(3) for y in range(3)))

    return {
        "benchmarks": {
            "oeis_A290887": [inv2_cnt, inv3_cnt, len(inv4)],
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
            "v2_exch_trev_labeled_total": len(etrev4_lab),
            "v2_exch_trev_labeled_irretractable": v2_lab_irr,
        },
        "self_closure": {
            "magmas_23": mag_res,
            "n4_bijective_action_closed": {
                "s4_4subsets_checked": subsets_checked,
                "order4_subgroups_in_S4": len(sub4),
                "total_iso": len(iso4_bij),
                "associative": n4_bij_assoc,
                "ld": n4_bij_ld,
            },
            "racks_234": racks_res,
            "connected_quandles_n5": {
                "total": len(cq5_iso),
                "faithful": cq5_fc,
                "faithful_action_closed": cq5_fac,
                "inn_orders": sorted(cq5_inns),
            },
            "conj_s3_n6_witness": {
                "n": len(conj_s3),
                "bijective": cs3_pr["bijective"],
                "left_ext": cs3_pr["left_ext"],
                "action_closed": cs3_pr["action_closed"],
                "ld": cs3_pr["ld"],
                "idempotent": cs3_pr["idempotent"],
                "non_comm": cs3_pr["non_comm"],
                "connected": 1 if len(orbs6) == 1 else 0,
                "orbit_sizes": sorted(orbs6),
            },
        },
        "_ld3_iso": ld3_iso,
    }


# ---------------- Theorem 2: Inside-View Projections & True 2D Delta-Complexes ----------------

def compute_nontrivial_t4_cocycle(t4: List[List[int]]) -> Tuple[List[List[int]], int, int]:
    n_vars = 16

    def gf2_rref(rows: List[int]) -> Tuple[List[int], List[int]]:
        mat = list(rows)
        pivs = []
        r = 0
        for c in range(n_vars):
            piv = -1
            for i in range(r, len(mat)):
                if (mat[i] >> c) & 1:
                    piv = i
                    break
            if piv == -1:
                continue
            mat[r], mat[piv] = mat[piv], mat[r]
            for i in range(len(mat)):
                if i != r and ((mat[i] >> c) & 1):
                    mat[i] ^= mat[r]
            pivs.append(c)
            r += 1
        return mat[:r], pivs

    eqs = [1 << (x * 4 + x) for x in range(4)]
    for x in range(4):
        for y in range(4):
            for z in range(4):
                row = 0
                for idx in (x * 4 + y, t4[x][y] * 4 + z, x * 4 + z, t4[x][z] * 4 + t4[y][z]):
                    row ^= (1 << idx)
                if row:
                    eqs.append(row)
    rref_z, piv_z = gf2_rref(eqs)
    free_z = [c for c in range(16) if c not in piv_z]
    z_basis = []
    for fc in free_z:
        v = 1 << fc
        for ri, pc in enumerate(piv_z):
            if (rref_z[ri] >> fc) & 1:
                v |= (1 << pc)
        z_basis.append(v)
    b2 = []
    for a in range(4):
        row = 0
        for x in range(4):
            for y in range(4):
                if ((1 if x == a else 0) ^ (1 if t4[x][y] == a else 0)):
                    row |= (1 << (x * 4 + y))
        if row:
            b2.append(row)
    _, piv_b = gf2_rref(b2)
    chosen = 0
    for v in z_basis:
        _, pt = gf2_rref(b2 + [v])
        if len(pt) > len(piv_b):
            chosen = v
            break
    theta = [[(chosen >> (x * 4 + y)) & 1 for y in range(4)] for x in range(4)]
    return theta, len(z_basis), len(z_basis) - len(piv_b)


def paige_tarjan_bisim(n_st: int, gen_maps: List[List[int]], obs: List[Tuple]) -> int:
    l2b: Dict[Tuple, int] = {}
    blk = [0] * n_st
    for u, lb in enumerate(obs):
        if lb not in l2b:
            l2b[lb] = len(l2b)
        blk[u] = l2b[lb]
    nb = len(l2b)
    ng = len(gen_maps)
    while True:
        s2n: Dict[Tuple, int] = {}
        nblk = [0] * n_st
        for u in range(n_st):
            sg = (blk[u],) + tuple(blk[gen_maps[g][u]] for g in range(ng))
            val = s2n.get(sg)
            if val is None:
                val = len(s2n)
                s2n[sg] = val
            nblk[u] = val
        if len(s2n) == nb:
            return nb
        blk = nblk
        nb = len(s2n)


def run_theorem_2() -> dict:
    m3_tbl = [[0, 0, 0], [2, 1, 1], [1, 2, 2]]
    t4_tbl = [[0, 2, 3, 1], [3, 1, 0, 2], [1, 3, 2, 0], [2, 0, 1, 3]]
    theta_t4, dim_z2, dim_h2 = compute_nontrivial_t4_cocycle(t4_tbl)

    def f_r3(x: int, y: int) -> Tuple[int, int]:
        return y, (2 * x - y) % 3

    def f_m3r(x: int, y: int) -> Tuple[int, int]:
        return y, m3_tbl[x][y]

    def f_m3l(x: int, y: int) -> Tuple[int, int]:
        return m3_tbl[x][y], x

    def f_m3u(x: int, y: int) -> Tuple[int, int]:
        return x, m3_tbl[x][y]

    def f_triv(x: int, y: int) -> Tuple[int, int]:
        return y, x

    def f_cyc3(x: int, y: int) -> Tuple[int, int]:
        return (y + 1) % 3, (x - 1) % 3

    def f_t4(x: int, y: int) -> Tuple[int, int]:
        return y, t4_tbl[x][y]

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
        ("T_4_coc", 4, f_t4, theta_t4, (3, 4), (3,)),
        ("Triv_4", 4, f_triv, None, (3, 4), (3,)),
        ("Z4_inv", 4, f_z4inv, None, (3, 4), (3,)),
    ]

    alg_res = {}
    for name, n, fn, coc, m_proj, m_bisim in specs:
        r1 = {(x, y): fn(x, y) for x in range(n) for y in range(n)}
        r2 = {k: r1[v] for k, v in r1.items()}
        r2_l0 = r2_l2 = r2_r2 = r2_rA2 = 0
        for a in range(n):
            for b in range(n):
                ol0 = [r1[(a, r2[(b, c)][0])][0] for c in range(n)]
                ol2 = [r1[(a, r2[(b, c)][0])] for c in range(n)]
                or2 = [r1[(r2[(c, b)][1], a)][1] for c in range(n)]
                orA = [r1[(r2[(c, b)][1], a)] for c in range(n)]
                for c1 in range(n):
                    for c2 in range(n):
                        if ol0[c1] != ol0[c2]:
                            r2_l0 += 1
                        if ol2[c1] != ol2[c2]:
                            r2_l2 += 1
                        if or2[c1] != or2[c2]:
                            r2_r2 += 1
                        if orA[c1] != orA[c2]:
                            r2_rA2 += 1
        ord_r = 0
        ord_l = 0
        for a in range(n):
            for b in range(n):
                _, ab1 = r1[(a, b)]
                for c in range(n):
                    _, r_bc = r1[(ab1, c)]
                    _, ac1 = r1[(a, c)]
                    _, r_cb = r1[(ac1, b)]
                    if r_bc != r_cb:
                        ord_r += 1
                    ca0, _ = r1[(c, a)]
                    l_bc, _ = r1[(b, ca0)]
                    ba0, _ = r1[(b, a)]
                    l_cb, _ = r1[(c, ba0)]
                    if l_bc != l_cb:
                        ord_l += 1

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
            und: List[Set[int]] = [set() for _ in range(n_st)]
            for u, st in enumerate(states):
                tup, c = st if has_c else (st, 0)
                for gi in range(m - 1):
                    a, b = tup[gi], tup[gi + 1]
                    na, nb = r1[(a, b)]
                    nt = tup[:gi] + (na, nb) + tup[gi + 2 :]
                    v = idx[(nt, c ^ coc[a][b])] if has_c else idx[nt]
                    gm[gi][u] = v
                    und[u].add(v)
                    und[v].add(u)
            vis = [0] * n_st
            max_br1 = 0
            max_br2 = 0
            for s in range(n_st):
                if vis[s] == 1:
                    continue
                comp = []
                q = deque([s])
                vis[s] = 1
                while q:
                    u = q.popleft()
                    comp.append(u)
                    for v in und[u]:
                        if vis[v] == 0:
                            vis[v] = 1
                            q.append(v)
                by_a1: Dict[Tuple, Set[Tuple]] = {}
                by_a2: Dict[Tuple, Set[Tuple]] = {}
                for u in comp:
                    t_u = states[u][0] if has_c else states[u]
                    t_v0 = states[gm[0][u]][0] if has_c else states[gm[0][u]]
                    t_v1 = states[gm[1][u]][0] if has_c else states[gm[1][u]]
                    by_a1.setdefault(t_u[:1], set()).add(t_v0[:1])
                    by_a2.setdefault(t_u[:2], set()).add(t_v1[:2])
                for outs in by_a1.values():
                    if len(outs) > max_br1:
                        max_br1 = len(outs)
                for outs in by_a2.values():
                    if len(outs) > max_br2:
                        max_br2 = len(outs)
            chg = unera = 0
            for u in range(n_st):
                t_u = states[u][0] if has_c else states[u]
                t_v = states[gm[1][u]][0] if has_c else states[gm[1][u]]
                if t_v[:2] != t_u[:2]:
                    chg += 1
                    if t_u[:2] not in reach0[t_v[:2]]:
                        unera += 1
            rec_m = {
                "n_nodes": n_st,
                "max_branch_k1": max_br1,
                "max_branch_k2": max_br2,
                "changed_A2": chg,
                "internally_unerasable_A2": unera,
            }
            if m in m_bisim:
                obs_l1 = [(states[u][0] if has_c else states[u])[:1] for u in range(n_st)]
                obs_l2 = [(states[u][0] if has_c else states[u])[:2] for u in range(n_st)]
                obs_r1 = [(states[u][0] if has_c else states[u])[-1:] for u in range(n_st)]
                obs_r2 = [(states[u][0] if has_c else states[u])[-2:] for u in range(n_st)]
                rec_m["left_bisim_k1"] = paige_tarjan_bisim(n_st, gm, obs_l1)
                rec_m["left_bisim_k2"] = paige_tarjan_bisim(n_st, gm, obs_l2)
                rec_m["right_bisim_k1"] = paige_tarjan_bisim(n_st, gm, obs_r1)
                rec_m["right_bisim_k2"] = paige_tarjan_bisim(n_st, gm, obs_r2)
            by_m[str(m)] = rec_m

        alg_res[name] = {
            "det_r2_rel_left_reg0": r2_l0,
            "det_r2_rel_left_A2": r2_l2,
            "det_r2_rel_right_reg2": r2_r2,
            "det_r2_rel_right_A2": r2_rA2,
            "order_sep_right": ord_r,
            "order_sep_left": ord_l,
            "by_m": by_m,
        }

    # T_4_coc exact local invisibility across positive braid words of length 1..4 (m = 2, 3, 4)
    t4_invis = {}
    for m in (2, 3, 4):
        base = list(itertools.product(range(4), repeat=m))
        words = [w for L in range(1, 5) for w in itertools.product(range(m - 1), repeat=L)]
        diff_base = 0
        opp_phase = 0
        for tup in base:
            db = 0
            op = 0
            for w in words:
                t0, c0 = tup, 0
                t1, c1 = tup, 1
                for gi in w:
                    a0, b0 = t0[gi], t0[gi + 1]
                    t0 = t0[:gi] + (b0, t4_tbl[a0][b0]) + t0[gi + 2 :]
                    c0 ^= theta_t4[a0][b0]
                    a1, b1 = t1[gi], t1[gi + 1]
                    t1 = t1[:gi] + (b1, t4_tbl[a1][b1]) + t1[gi + 2 :]
                    c1 ^= theta_t4[a1][b1]
                if t0 != t1:
                    db = 1
                if c0 != c1:
                    op = 1
            diff_base += db
            opp_phase += op
        t4_invis[str(m)] = {
            "base_total": len(base),
            "positive_words_tested": len(words),
            "distinguishable_by_base_registers": diff_base,
            "maintaining_opposite_phase": opp_phase,
        }

    # True 2D Delta-complexes with persistent vertex IDs & canonical edge/face creation lists
    def init_dc(faces: List[Tuple[int, int, int]]):
        nd = 3 * len(faces)
        phi = [0] * nd
        alpha = [-1] * nd
        dtv = [-1] * nd
        ed: Dict[Tuple[int, int], int] = {}
        face_reps = []
        max_v = 0
        for fi, (a, b, c) in enumerate(faces):
            max_v = max(max_v, a, b, c)
            d0, d1, d2 = 3 * fi, 3 * fi + 1, 3 * fi + 2
            face_reps.append(d0)
            phi[d0] = d1
            phi[d1] = d2
            phi[d2] = d0
            for d, uv in ((d0, (a, b)), (d1, (b, c)), (d2, (c, a))):
                ed[uv] = d
                dtv[d] = uv[0]
        ekeys = sorted({(min(u, v), max(u, v)) for u, v in ed})
        edge_darts = [ed[(u, v)] for u, v in ekeys]
        for (u, v), d in ed.items():
            alpha[d] = ed[(v, u)]
        return alpha, phi, dtv, max_v + 1, edge_darts, face_reps

    def dc_faces(phi: List[int]) -> Tuple[List[int], List[Tuple[int, int, int]]]:
        nd = len(phi)
        fid = [-1] * nd
        fs = []
        for d in range(nd):
            if fid[d] != -1:
                continue
            d1 = phi[d]
            d2 = phi[d1]
            idx = len(fs)
            fid[d] = fid[d1] = fid[d2] = idx
            fs.append((d, d1, d2))
        return fid, fs

    def dc_verts(alpha: List[int], phi: List[int]) -> Tuple[List[int], List[List[int]]]:
        nd = len(phi)
        vid = [-1] * nd
        vs = []
        for d in range(nd):
            if vid[d] != -1:
                continue
            cyc = []
            cur = d
            idx = len(vs)
            while vid[cur] == -1:
                vid[cur] = idx
                cyc.append(cur)
                cur = phi[alpha[cur]]
            vs.append(cyc)
        return vid, vs

    def dc_can_flip(alpha: List[int], phi: List[int], d: int) -> bool:
        dp = alpha[d]
        return dp != d and dp != phi[d] and dp != phi[phi[d]]

    def dc_flip(alpha: List[int], phi: List[int], dtv: List[int], face_reps: List[int], d: int) -> None:
        dp = alpha[d]
        a = phi[d]
        b = phi[a]
        c = phi[dp]
        f = phi[c]
        old0 = {d, a, b}
        old1 = {dp, c, f}
        w = dtv[b]
        z = dtv[f]
        phi[d] = f
        phi[f] = a
        phi[a] = d
        phi[dp] = b
        phi[b] = c
        phi[c] = dp
        dtv[d] = w
        dtv[dp] = z
        if face_reps:
            for fi, rep in enumerate(face_reps):
                if rep in old0:
                    face_reps[fi] = d
                elif rep in old1:
                    face_reps[fi] = dp

    def dc_subdiv(alpha: List[int], phi: List[int], dtv: List[int], edge_darts: List[int], face_reps: List[int], fi: int, nvid: int) -> int:
        d0 = face_reps[fi]
        d1 = phi[d0]
        d2 = phi[d1]
        v0, v1, v2 = dtv[d0], dtv[d1], dtv[d2]
        base = len(phi)
        tc0, fc0, tc1, fc1, tc2, fc2 = range(base, base + 6)
        alpha.extend([fc0, tc0, fc1, tc1, fc2, tc2])
        phi.extend([0, 0, 0, 0, 0, 0])
        dtv.extend([v0, nvid, v1, nvid, v2, nvid])
        edge_darts.extend([tc0, tc1, tc2])
        phi[d0] = tc1
        phi[tc1] = fc0
        phi[fc0] = d0
        phi[d1] = tc2
        phi[tc2] = fc1
        phi[fc1] = d1
        phi[d2] = tc0
        phi[tc0] = fc2
        phi[fc2] = d2
        face_reps[fi] = d0
        face_reps.extend([d1, d2])
        return nvid + 1

    def check_pents(alpha: List[int], phi: List[int]) -> Tuple[int, int, int, int]:
        fid, fs = dc_faces(phi)
        tot = blk = closed = shat = 0
        seen: Set[Tuple[int, int]] = set()
        empty_fr: List[int] = []
        dummy_dtv = [0] * len(phi)
        for d0, d1, d2 in fs:
            for x, y in ((d0, d2), (d1, d0), (d2, d1)):
                ex = x if x < alpha[x] else alpha[x]
                ey = y if y < alpha[y] else alpha[y]
                if ex == ey:
                    continue
                pk = (ex, ey) if ex < ey else (ey, ex)
                if pk in seen:
                    continue
                fm, fx, fy = fid[x], fid[alpha[x]], fid[alpha[y]]
                if len({fm, fx, fy}) != 3:
                    continue
                seen.add(pk)
                tot += 1
                pa = list(phi)
                ok_a = dc_can_flip(alpha, pa, x)
                if ok_a:
                    dc_flip(alpha, pa, list(dummy_dtv), empty_fr, x)
                    ok_a = dc_can_flip(alpha, pa, y)
                    if ok_a:
                        dc_flip(alpha, pa, list(dummy_dtv), empty_fr, y)
                pb = list(phi)
                ok_b = dc_can_flip(alpha, pb, y)
                if ok_b:
                    dc_flip(alpha, pb, list(dummy_dtv), empty_fr, y)
                    ok_b = dc_can_flip(alpha, pb, x)
                    if ok_b:
                        dc_flip(alpha, pb, list(dummy_dtv), empty_fr, x)
                        ok_b = dc_can_flip(alpha, pb, y)
                        if ok_b:
                            dc_flip(alpha, pb, list(dummy_dtv), empty_fr, y)
                if not (ok_a and ok_b):
                    blk += 1
                    continue
                xp, yp = alpha[x], alpha[y]
                matched = False
                if pa == pb:
                    matched = True
                else:
                    for perm in (
                        {x: y, xp: yp, y: x, yp: xp},
                        {x: yp, xp: y, y: xp, yp: x},
                        {x: xp, xp: x, y: yp, yp: y},
                    ):
                        ok_p = True
                        for di in range(len(pa)):
                            if pb[perm.get(di, di)] != perm.get(pa[di], pa[di]):
                                ok_p = False
                                break
                        if ok_p:
                            matched = True
                            break
                if matched:
                    closed += 1
                else:
                    shat += 1
        return tot, blk, closed, shat

    s2_f = [(0, 1, 2), (0, 2, 3), (0, 3, 1), (1, 3, 2)]
    t2_f = [(i, (i + 1) % 7, (i + 3) % 7) for i in range(7)] + [(i, (i + 3) % 7, (i + 2) % 7) for i in range(7)]
    dc_res = {}
    for name, init_f, exp_chi in (("S2", s2_f, 2), ("T2", t2_f, 0)):
        alpha, phi, dtv, nvid, edge_darts, face_reps = init_dc(init_f)
        dart_ev = [-1] * len(phi)
        v0_init = {d for d, v in enumerate(dtv) if v == 0}
        ev_cone: List[int] = []
        ev_sub: List[int] = []
        chi_gb_ok_all_1500 = 1
        pent_tot = pent_blk = pent_cls = pent_shat = 0
        pent_by_step = {}

        t_, b_, c_, s_ = check_pents(alpha, phi)
        pent_tot += t_
        pent_blk += b_
        pent_cls += c_
        pent_shat += s_
        pent_by_step["0"] = [t_, b_, c_, s_]

        for step in range(1, 1501):
            flips = [d for d in edge_darts if dc_can_flip(alpha, phi, d)]
            if (step % 3 == 0) and flips:
                d = flips[(step * 2654435761) % len(flips)]
                dp = alpha[d]
                touched = (d, phi[d], phi[phi[d]], dp, phi[dp], phi[phi[dp]])
                pars = {dart_ev[x] for x in touched if dart_ev[x] != -1}
                in_c = 1 if (any(x in v0_init for x in touched) or any(ev_cone[p] == 1 for p in pars)) else 0
                dc_flip(alpha, phi, dtv, face_reps, d)
                ev_id = len(ev_cone)
                ev_cone.append(in_c)
                ev_sub.append(0)
                for x in touched:
                    dart_ev[x] = ev_id
            else:
                fi = (step * 2654435761) % len(face_reps)
                d0 = face_reps[fi]
                d1 = phi[d0]
                d2 = phi[d1]
                pars = {dart_ev[x] for x in (d0, d1, d2) if dart_ev[x] != -1}
                in_c = 1 if (any(x in v0_init for x in (d0, d1, d2)) or any(ev_cone[p] == 1 for p in pars)) else 0
                nvid = dc_subdiv(alpha, phi, dtv, edge_darts, face_reps, fi, nvid)
                ev_id = len(ev_cone)
                ev_cone.append(in_c)
                ev_sub.append(1)
                for x in (d0, d1, d2):
                    dart_ev[x] = ev_id
                dart_ev.extend([ev_id] * 6)

            # Check chi and Gauss-Bonnet at EVERY SINGLE STEP 1..1500
            _, vs_step = dc_verts(alpha, phi)
            v_s = len(vs_step)
            e_s = len(phi) // 2
            f_s = len(phi) // 3
            gb_s = sum(6 - len(c) for c in vs_step)
            if v_s != nvid or (v_s - e_s + f_s) != exp_chi or gb_s != 6 * exp_chi:
                chi_gb_ok_all_1500 = 0

            if step in (10, 30, 100):
                t_, b_, c_, s_ = check_pents(alpha, phi)
                pent_tot += t_
                pent_blk += b_
                pent_cls += c_
                pent_shat += s_
                pent_by_step[str(step)] = [t_, b_, c_, s_]

        # Final N = 1500 exact integer ball sums, persistent degrees, & outside-B_3 locality test
        V = nvid
        E = len(phi) // 2
        F = len(phi) // 3
        degs_before = [0] * V
        adj: List[Set[int]] = [set() for _ in range(V)]
        for d in range(len(phi)):
            u = dtv[d]
            w = dtv[alpha[d]]
            degs_before[u] += 1
            if u != w:
                adj[u].add(w)
        gb = sum(6 - deg for deg in degs_before)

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

        b2_flips = [d for d in edge_darts if dc_can_flip(alpha, phi, d) and v0_dist[dtv[d]] <= 2 and v0_dist[dtv[alpha[d]]] <= 2]
        out_b3_checked = sum(1 for w in range(V) if v0_dist[w] > 3)
        out_b3_deg_chg = 0
        if b2_flips:
            phi_t = list(phi)
            dtv_t = list(dtv)
            dc_flip(alpha, phi_t, dtv_t, [], b2_flips[0])
            degs_after = [0] * V
            for d in range(len(phi_t)):
                degs_after[dtv_t[d]] += 1
            for w in range(V):
                if v0_dist[w] > 3 and degs_after[w] != degs_before[w]:
                    out_b3_deg_chg += 1

        all_out = sum(1 for fl in ev_cone if fl == 0)
        sub_tot = sum(ev_sub)
        sub_out = sum(1 for fl, sb in zip(ev_cone, ev_sub) if sb == 1 and fl == 0)

        dc_res[name] = {
            "final_V_E_F": [V, E, F],
            "final_chi": V - E + F,
            "final_gauss_bonnet": gb,
            "chi_gb_ok_all_1500": chi_gb_ok_all_1500,
            "pentagons_total": pent_tot,
            "pentagons_chord_blocked": pent_blk,
            "pentagons_closed_2vs3": pent_cls,
            "pentagons_shattered": pent_shat,
            "pentagons_by_step": pent_by_step,
            "sum_balls_r1_to_8": sum_balls[1:],
            "v0_balls_r2_4_6_8": [v0_balls[2], v0_balls[4], v0_balls[6], v0_balls[8]],
            "r3_unsat_lt_half_V": 1 if sum_balls[3] * 2 < V * V else 0,
            "r3_mean_ball_gt_3pow4": 1 if sum_balls[3] > V * 81 else 0,
            "r4_mean_ball_gt_4pow4": 1 if sum_balls[4] > V * 256 else 0,
            "all_events_outside_v0_future_cone": all_out,
            "subdiv_13_total": sub_tot,
            "subdiv_13_outside_v0_future_cone": sub_out,
            "outside_B3_vertices_checked": out_b3_checked,
            "outside_B3_vertex_deg_changes": out_b3_deg_chg,
        }

    return {
        "t4_cocycle_dims": [dim_z2, dim_h2],
        "algebras": alg_res,
        "t4_coc_local_invisibility": t4_invis,
        "delta_complexes_2d": dc_res,
    }


# ---------------- Theorem 3: Whole-Ensemble Inside-Viability Razor Funnel ----------------

def dim_h2_quandle_f2(tbl: List[List[int]], is_right: bool) -> int:
    n = len(tbl)
    n_vars = n * n

    def gf2_rank(rows: List[int]) -> int:
        mat = list(rows)
        r = 0
        for c in range(n_vars):
            piv = -1
            for i in range(r, len(mat)):
                if (mat[i] >> c) & 1:
                    piv = i
                    break
            if piv == -1:
                continue
            mat[r], mat[piv] = mat[piv], mat[r]
            for i in range(len(mat)):
                if i != r and ((mat[i] >> c) & 1):
                    mat[i] ^= mat[r]
            r += 1
        return r

    eqs = [1 << (x * n + x) for x in range(n)]
    b2 = []
    if is_right:
        for x in range(n):
            for y in range(n):
                for z in range(n):
                    row = 0
                    for idx in (x * n + y, tbl[x][y] * n + z, x * n + z, tbl[x][z] * n + tbl[y][z]):
                        row ^= (1 << idx)
                    if row:
                        eqs.append(row)
        for a in range(n):
            row = 0
            for x in range(n):
                for y in range(n):
                    if ((1 if x == a else 0) ^ (1 if tbl[x][y] == a else 0)):
                        row |= (1 << (x * n + y))
            if row:
                b2.append(row)
    else:
        for x in range(n):
            for y in range(n):
                for z in range(n):
                    row = 0
                    for idx in (y * n + z, x * n + tbl[y][z], x * n + z, tbl[x][y] * n + tbl[x][z]):
                        row ^= (1 << idx)
                    if row:
                        eqs.append(row)
        for a in range(n):
            row = 0
            for x in range(n):
                for y in range(n):
                    if ((1 if y == a else 0) ^ (1 if tbl[x][y] == a else 0)):
                        row |= (1 << (x * n + y))
            if row:
                b2.append(row)
    return (n_vars - gf2_rank(eqs)) - gf2_rank(b2)


def hurwitz_ind_m(lam: Tuple[Tuple[int, ...], ...], rho: Tuple[Tuple[int, ...], ...], n: int, m: int) -> Tuple[int, int]:
    n_st = n ** m
    pow_n = [n ** (m - 1 - i) for i in range(m)]
    parent = list(range(n_st))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for u in range(n_st):
        rem = u
        digs = [0] * m
        for i in range(m):
            digs[i], rem = divmod(rem, pow_n[i])
        ru = find(u)
        for gi in range(m - 1):
            a, b = digs[gi], digs[gi + 1]
            na, nb = lam[a][b], rho[b][a]
            if na != a or nb != b:
                v = u + (na - a) * pow_n[gi] + (nb - b) * pow_n[gi + 1]
                rv = find(v)
                if ru != rv:
                    parent[rv] = ru

    comps: Dict[int, List[int]] = {}
    for u in range(n_st):
        comps.setdefault(find(u), []).append(u)

    def nh(cnt: Counter) -> Tuple:
        vals = list(cnt.values())
        g = vals[0]
        for v in vals[1:]:
            g = math.gcd(g, v)
        return tuple(sorted((k, v // g) for k, v in cnt.items()))

    m1 = Counter()
    m2 = Counter()
    p0 = pow_n[0]
    p1 = pow_n[1]
    for comp in comps.values():
        c1 = Counter()
        c2 = Counter()
        for u in comp:
            d0 = u // p0
            d1 = (u // p1) % n
            c1[d0] += 1
            c2[(d0, d1)] += 1
        m1[nh(c1)] += 1
        m2[nh(c2)] += 1
    return (
        sum(v * (v - 1) // 2 for v in m1.values() if v > 1),
        sum(v * (v - 1) // 2 for v in m2.values() if v > 1),
    )


def score_funnel(laws: List[Tuple], n: int) -> dict:
    id_p = tuple(range(n))
    ybe_cnt = c_ext = c_na = c_r2 = c_ord = c_ind = c_h2 = c_indec = 0
    c13 = c23 = c14 = c15 = c15_indec = c16 = c1_indec = c14_indec = 0
    for lam, rho in laws:
        ybe_cnt += 1 if verify_full_ybe(lam, rho, n) else 0
        f_ext = 1 if len({(lam[x], rho[x]) for x in range(n)}) == n else 0
        gens = list(set(lam) | set(rho))
        f_na = 1 if any(comp_perm(a, b) != comp_perm(b, a) for a in gens for b in gens) else 0
        f_indec = is_undirected_indecomposable(gens, n)

        r1 = {(x, y): (lam[x][y], rho[y][x]) for x in range(n) for y in range(n)}
        r2 = {k: r1[v] for k, v in r1.items()}
        per_lens = set()
        for st in r1:
            vis = {}
            cur = st
            t = 0
            while cur not in vis:
                vis[cur] = t
                cur = r1[cur]
                t += 1
            per_lens.add(t - vis[cur])
        ord_r = 1
        for pl in per_lens:
            ord_r = (ord_r * pl) // math.gcd(ord_r, pl)

        # Symmetrized left OR right relational r^2 detection
        rel_hit = 0
        for a in range(n):
            for b in range(n):
                ol = [r1[(a, r2[(b, c)][0])] for c in range(n)]
                orr = [r1[(r2[(c, b)][1], a)] for c in range(n)]
                if len(set(ol)) > 1 or len(set(orr)) > 1:
                    rel_hit = 1
                    break
            if rel_hit == 1:
                break
        f_r2 = rel_hit

        osep = 0
        for a in range(n):
            for b in range(n):
                _, ab1 = r1[(a, b)]
                for c in range(n):
                    _, r_bc = r1[(ab1, c)]
                    _, ac1 = r1[(a, c)]
                    _, r_cb = r1[(ac1, b)]
                    ca0, _ = r1[(c, a)]
                    l_bc, _ = r1[(b, ca0)]
                    ba0, _ = r1[(b, a)]
                    l_cb, _ = r1[(c, ba0)]
                    if r_bc != r_cb or l_bc != l_cb:
                        osep = 1
                        break
                if osep == 1:
                    break
            if osep == 1:
                break
        f_ord = 1 if (ord_r > 2 and osep == 1) else 0

        f_ind = 0
        for m in (2, 3, 4):
            i1, i2 = hurwitz_ind_m(lam, rho, n, m)
            if i1 > 0 or i2 > 0:
                f_ind = 1
                break

        f_h2 = 0
        if all(lam[x] == id_p for x in range(n)) and all(len(set(rho[y])) == n for y in range(n)):
            tbl = [[rho[y][x] for y in range(n)] for x in range(n)]
            if all(tbl[x][x] == x for x in range(n)) and dim_h2_quandle_f2(tbl, True) > 0:
                f_h2 = 1
        elif all(rho[y] == id_p for y in range(n)) and all(len(set(lam[x])) == n for x in range(n)):
            tbl = [[lam[x][y] for y in range(n)] for x in range(n)]
            if all(tbl[x][x] == x for x in range(n)) and dim_h2_quandle_f2(tbl, False) > 0:
                f_h2 = 1

        c_ext += f_ext
        c_na += f_na
        c_r2 += f_r2
        c_ord += f_ord
        c_ind += f_ind
        c_h2 += f_h2
        c_indec += f_indec
        if f_ext == 1 and f_r2 == 1:
            c13 += 1
        if f_na == 1 and f_r2 == 1:
            c23 += 1
        if f_ext == 1 and f_indec == 1:
            c1_indec += 1
        if f_ext == 1 and f_na == 1 and f_r2 == 1 and f_ord == 1:
            c14 += 1
            if f_indec == 1:
                c14_indec += 1
            if f_ind == 1:
                c15 += 1
                if f_indec == 1:
                    c15_indec += 1
                if f_h2 == 1:
                    c16 += 1

    return {
        "total": len(laws),
        "ybe_ok_count": ybe_cnt,
        "C1_ext": c_ext,
        "C2_non_ab": c_na,
        "C3_rel_r2": c_r2,
        "C4_ord_sep": c_ord,
        "C5_loc_ind": c_ind,
        "C6_H2": c_h2,
        "indecomposable": c_indec,
        "C1_and_C3": c13,
        "C2_and_C3": c23,
        "C1_and_indec": c1_indec,
        "C1_to_C4": c14,
        "C1_to_C4_and_indec": c14_indec,
        "C1_to_C5": c15,
        "C1_to_C5_and_indec": c15_indec,
        "C1_to_C6": c16,
    }


def main() -> None:
    check_ast_hygiene(SCRIPT_PATH)

    ybe2 = enumerate_nondeg_ybe_general(2)
    ybe3 = enumerate_nondeg_ybe_general(3)
    inv4, etrev4_iso, etrev4_lab = enumerate_n4_involutive_and_exch_trev()

    t1 = run_theorem_1(ybe2, ybe3, inv4, etrev4_iso, etrev4_lab)
    ld3_iso = t1.pop("_ld3_iso")
    t2 = run_theorem_2()

    t4_tbl = [[0, 2, 3, 1], [3, 1, 0, 2], [1, 3, 2, 0], [2, 0, 1, 3]]
    t4_law = (
        tuple(tuple(range(4)) for _ in range(4)),
        tuple(tuple(t4_tbl[x][y] for x in range(4)) for y in range(4)),
    )
    p2, p3, p4 = all_perms(2), all_perms(3), all_perms(4)
    i2 = {p: inv_perm(p) for p in p2}
    i3 = {p: inv_perm(p) for p in p3}
    i4 = {p: inv_perm(p) for p in p4}
    # Proper opposite right-SD transpose: rho = tbl -> 48/48 satisfy YBE!
    ld3_rR = [canon_ybe(tuple(tuple(range(3)) for _ in range(3)), tbl, 3, p3, i3) for tbl in ld3_iso]
    ld3_rL = [canon_ybe(tbl, tuple(tuple(range(3)) for _ in range(3)), 3, p3, i3) for tbl in ld3_iso]

    distinct_union = set()
    for flist, nv, ps, ivs in (
        (ybe2, 2, p2, i2), (ybe3, 3, p3, i3), (inv4, 4, p4, i4), (etrev4_iso, 4, p4, i4),
        ([t4_law], 4, p4, i4), (ld3_rR, 3, p3, i3), (ld3_rL, 3, p3, i3),
    ):
        for lam, rho in flist:
            distinct_union.add((nv, canon_ybe(lam, rho, nv, ps, ivs)))

    fams = {
        "ybe_n2": score_funnel(ybe2, 2),
        "ybe_n3": score_funnel(ybe3, 3),
        "ybe_n4_inv": score_funnel(inv4, 4),
        "v2_n4_exch_trev": score_funnel(etrev4_iso, 4),
        "T_4_quandle": score_funnel([t4_law], 4),
        "ld_n3_rR": score_funnel(ld3_rR, 3),
        "ld_n3_rL": score_funnel(ld3_rL, 3),
    }
    t3 = {
        "family_evaluations_sum": sum(v["total"] for v in fams.values()),
        "distinct_iso_classes_union_total": len(distinct_union),
        "families": fams,
    }

    out = {
        "theorem_1_extensional_self_closure": t1,
        "theorem_2_inside_view_and_delta_complexes": t2,
        "theorem_3_viability_razor_funnel": t3,
    }
    OUT_JSON_PATH.write_text(json.dumps(out, indent=2, sort_keys=True), encoding="utf-8")

    b = t1["benchmarks"]
    rv2 = t1["retraction"]["v2_exch_trev_iso"]
    m23 = t1["self_closure"]["magmas_23"]
    cs3 = t1["self_closure"]["conj_s3_n6_witness"]
    dc_s2 = t2["delta_complexes_2d"]["S2"]
    dc_t2 = t2["delta_complexes_2d"]["T2"]
    a2 = t2["algebras"]

    sys.stdout.write(
        f"THEOREM_1: A290887={b['oeis_A290887']} AMV2022_irr={b['amv2022_irretractable_inv_ybe']} "
        f"A226172={b['oeis_A226172_faithful_connected_quandles']} A001329={b['oeis_A001329_magmas']} "
        f"v2_irr={rv2['irretractable']}/{rv2['total']}({t1['retraction']['v2_exch_trev_labeled_irretractable']}/{t1['retraction']['v2_exch_trev_labeled_total']}) "
        f"v2_irr_indec={rv2['irretractable_and_indecomposable']} "
        f"bij_ac_ld_n234=[{m23['2']['left_ext_ac_ld_bijective']},{m23['3']['left_ext_ac_ld_bijective']},{t1['self_closure']['n4_bijective_action_closed']['ld']}] "
        f"conjS3_n6=(bij={cs3['bijective']},ext={cs3['left_ext']},ac={cs3['action_closed']},ld={cs3['ld']},orbs={cs3['orbit_sizes']})\n"
    )
    sys.stdout.write(
        f"THEOREM_2: flat_r2_L=[{a2['Triv_3']['det_r2_rel_left_reg0']},{a2['Cyc_3']['det_r2_rel_left_reg0']},{a2['Triv_4']['det_r2_rel_left_reg0']},{a2['Z4_inv']['det_r2_rel_left_reg0']}] "
        f"braid_r2=[R3:{a2['R_3']['det_r2_rel_left_reg0']}/81,M3R:{a2['M_3_star_R']['det_r2_rel_left_reg0']}/81,M3L_L/R:{a2['M_3_star_L']['det_r2_rel_left_reg0']}/{a2['M_3_star_L']['det_r2_rel_right_reg2']},T4:{a2['T_4']['det_r2_rel_left_reg0']}/256] "
        f"M3L_bisim_L/R=[({a2['M_3_star_L']['by_m']['3']['left_bisim_k1']},{a2['M_3_star_L']['by_m']['3']['left_bisim_k2']})/({a2['M_3_star_L']['by_m']['3']['right_bisim_k1']},{a2['M_3_star_L']['by_m']['3']['right_bisim_k2']}),"
        f"({a2['M_3_star_L']['by_m']['4']['left_bisim_k1']},{a2['M_3_star_L']['by_m']['4']['left_bisim_k2']})/({a2['M_3_star_L']['by_m']['4']['right_bisim_k1']},{a2['M_3_star_L']['by_m']['4']['right_bisim_k2']})] "
        f"T4coc_bisim=({a2['T_4_coc']['by_m']['3']['left_bisim_k1']},{a2['T_4_coc']['by_m']['3']['right_bisim_k1']})/128 "
        f"delta_pent=[S2:{dc_s2['pentagons_closed_2vs3']}/{dc_s2['pentagons_total']}(blk={dc_s2['pentagons_chord_blocked']}),"
        f"T2:{dc_t2['pentagons_closed_2vs3']}/{dc_t2['pentagons_total']}(blk={dc_t2['pentagons_chord_blocked']})] "
        f"M3_r3gt4=[{dc_s2['r3_mean_ball_gt_3pow4']},{dc_t2['r3_mean_ball_gt_3pow4']}] "
        f"T2_out=(all:{dc_t2['all_events_outside_v0_future_cone']}/1500,sub13:{dc_t2['subdiv_13_outside_v0_future_cone']}/{dc_t2['subdiv_13_total']}) "
        f"outB3_chg=[{dc_s2['outside_B3_vertex_deg_changes']},{dc_t2['outside_B3_vertex_deg_changes']}]\n"
    )
    sys.stdout.write(
        f"THEOREM_3: distinct={t3['distinct_iso_classes_union_total']}/{t3['family_evaluations_sum']} "
        f"n2_C14={fams['ybe_n2']['C1_to_C4']}/4 n4inv_C14={fams['ybe_n4_inv']['C1_to_C4']}/23 "
        f"n3_C15={fams['ybe_n3']['C1_to_C5']}/26 v2_C15={fams['v2_n4_exch_trev']['C1_to_C5']}/183 "
        f"v2_C16={fams['v2_n4_exch_trev']['C1_to_C6']}/183 v2_C14_indec={fams['v2_n4_exch_trev']['C1_to_C4_and_indec']}/183 "
        f"T4_C14indec_H2_C5=({fams['T_4_quandle']['C1_to_C4_and_indec']},{fams['T_4_quandle']['C6_H2']},{fams['T_4_quandle']['C5_loc_ind']}) "
        f"ld3_C14=[R:{fams['ld_n3_rR']['C1_to_C4']}/48,L:{fams['ld_n3_rL']['C1_to_C4']}/48] "
        f"ld3_ybe=[{fams['ld_n3_rR']['ybe_ok_count']},{fams['ld_n3_rL']['ybe_ok_count']}]\n"
    )


if __name__ == "__main__":
    main()
