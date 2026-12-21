#!/usr/bin/env python3
"""QHC-4 Probe 3: Testing Fork 2 Across the Entire Ensemble — The Inside-Viability Razor.

Raw pure-listening census strictly matching QHC4_PROTOCOL.md (Rule U1):
- Whole-Family Index Set (333 family evaluations / exact distinct union computed directly):
    * All 4 non-degenerate YBE at n=2,
    * All 26 non-degenerate YBE at n=3,
    * All 23 involutive YBE at n=4,
    * All 183 exchange-time-reversal (V_2) YBE rivals at n=4,
    * T_4 (explicit comparison breaking tau r tau = r^-1),
    * All 48 right-self-distributive magmas at n=3 (ld_n3_rR via exact opposite transpose
      rho = tbl so 48/48 satisfy YBE!) and all 48 left-self-distributive magmas (ld_n3_rL, 48/48 YBE!).
- Exact Zero-Parameter Unweighted & Relabeling-Invariant Scorecard (Guardrails 3 & 11):
    * C1_ext: irretractable (|X / ~| = n)
    * C2_non_ab: non-commutative action semigroup <lam_x, rho_y>
    * C3_rel_r2: symmetrized relational behind-the-back r^2 detection (left OR right boundary!)
    * C4_ord_sep: ord(r) > 2 AND (order_sep_3_right > 0 or order_sep_3_left > 0)
    * C5_loc_ind: ind1 > 0 or ind2 > 0 at any m in {2, 3, 4} (100% exhaustive!)
    * C6_H2: dim H^2_Q(Q, F_2) > 0 on bijective idempotent right- or left-quandles
    * indecomposable: undirected connectivity of generator action graph u <-> g[u] (100% S_n-invariant!).

Zero experimental asserts. Zero JSON floats. Pure-math vocabulary only (Guardrail 9).
"""

import itertools
import json
import math
import pathlib
import time
from collections import Counter, deque
from typing import Dict, List, Set, Tuple

OUT_PATH = pathlib.Path(__file__).resolve().parent / "probe3_raw.json"


# ---------------- Permutation & YBE Enumeration Helpers ----------------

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


def canon_ybe(lam: Tuple[Tuple[int, ...], ...], rho: Tuple[Tuple[int, ...], ...], n: int, perms: List[Tuple[int, ...]]) -> Tuple:
    best = None
    for g in perms:
        gi = inv_perm(g)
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
                lhs = (lam[a1][b2], rho[b2][a1], c2)
                p1 = lam[y][z]
                q1 = rho[z][y]
                o2 = lam[x][p1]
                p2 = rho[p1][x]
                rhs = (o2, lam[p2][q1], rho[q1][p2])
                if lhs != rhs:
                    return False
    return True


def is_bijective_rmap(lam: Tuple[Tuple[int, ...], ...], rho: Tuple[Tuple[int, ...], ...], n: int) -> bool:
    return len({(lam[x][y], rho[y][x]) for x in range(n) for y in range(n)}) == n * n


def enumerate_nondeg_ybe_general(n: int) -> List[Tuple]:
    perms = all_perms(n)
    reps = stab0_conj_reps(n)
    iso = set()
    for l0 in reps:
        for rest in itertools.product(perms, repeat=n - 1):
            lam = (l0,) + rest
            for rho in itertools.product(perms, repeat=n):
                if is_bijective_rmap(lam, rho, n) and verify_full_ybe(lam, rho, n):
                    iso.add(canon_ybe(lam, rho, n, perms))
    return sorted(iso)


def enumerate_n4_involutive_and_exch_trev() -> Tuple[List[Tuple], List[Tuple]]:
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
                                inv_iso.add(canon_ybe(lam, rt, n, perms))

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
                            etrev_iso.add(canon_ybe(lam, rho, n, perms))
    return sorted(inv_iso), sorted(etrev_iso)


def enumerate_ld_magmas_n3() -> List[Tuple[Tuple[int, ...], ...]]:
    n = 3
    perms = all_perms(n)
    invs = {p: inv_perm(p) for p in perms}
    rows = list(itertools.product(range(n), repeat=n))
    iso = set()
    for tbl in itertools.product(rows, repeat=n):
        ok = True
        for x in range(n):
            rx = tbl[x]
            for y in range(n):
                rxy = tbl[rx[y]]
                ry = tbl[y]
                for z in range(n):
                    if rx[ry[z]] != rxy[rx[z]]:
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                break
        if ok:
            best = None
            for g in perms:
                gi = invs[g]
                nt = tuple(tuple(g[tbl[gi[i]][gi[j]]] for j in range(n)) for i in range(n))
                if best is None or nt < best:
                    best = nt
            iso.add(best)
    return sorted(iso)


# ---------------- Exact GF(2) Quandle Cohomology Helper ----------------

def dim_h2_quandle_f2(tbl: List[List[int]], is_right_table: bool = True) -> int:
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
    b2_rows = []
    if is_right_table:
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
                b2_rows.append(row)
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
                b2_rows.append(row)

    return (n_vars - gf2_rank(eqs)) - gf2_rank(b2_rows)


# ---------------- Zero-Parameter Inside-Viability Scorecard ----------------

def norm_hist(cnt: Counter) -> Tuple:
    vals = list(cnt.values())
    g = vals[0]
    for v in vals[1:]:
        g = math.gcd(g, v)
    return tuple(sorted((k, v // g) for k, v in cnt.items()))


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
        m1[norm_hist(c1)] += 1
        m2[norm_hist(c2)] += 1
    return (
        sum(v * (v - 1) // 2 for v in m1.values() if v > 1),
        sum(v * (v - 1) // 2 for v in m2.values() if v > 1),
    )


def score_law(lam: Tuple[Tuple[int, ...], ...], rho: Tuple[Tuple[int, ...], ...], n: int) -> dict:
    ybe_valid = 1 if verify_full_ybe(lam, rho, n) else 0
    c1_ext = 1 if len({(lam[x], rho[x]) for x in range(n)}) == n else 0

    gens = list(set(lam) | set(rho))
    non_ab = 0
    for a in gens:
        for b in gens:
            if comp_perm(a, b) != comp_perm(b, a):
                non_ab = 1
                break
        if non_ab:
            break

    # True UNDIRECTED connectivity of generator action graph u <-> g[u] (100% S_n-relabeling invariant!)
    und_adj: List[Set[int]] = [set() for _ in range(n)]
    for g in gens:
        for u in range(n):
            v = g[u]
            if u != v:
                und_adj[u].add(v)
                und_adj[v].add(u)
    orb0 = {0}
    q = deque([0])
    while q:
        u = q.popleft()
        for v in und_adj[u]:
            if v not in orb0:
                orb0.add(v)
                q.append(v)
    indec = 1 if len(orb0) == n else 0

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

    # Symmetrized relational behind-the-back r^2 detection (BOTH left boundary AND right boundary!)
    det_r2_rel_left_reg0 = 0
    det_r2_rel_left_A2 = 0
    det_r2_rel_right_reg2 = 0
    det_r2_rel_right_A2 = 0
    for a in range(n):
        for b in range(n):
            ol0 = [r1[(a, r2[(b, c)][0])][0] for c in range(n)]
            ol2 = [r1[(a, r2[(b, c)][0])] for c in range(n)]
            or2_s = [r1[(r2[(c, b)][1], a)][1] for c in range(n)]
            or2_p = [r1[(r2[(c, b)][1], a)] for c in range(n)]
            for c1 in range(n):
                for c2 in range(n):
                    if ol0[c1] != ol0[c2]:
                        det_r2_rel_left_reg0 += 1
                    if ol2[c1] != ol2[c2]:
                        det_r2_rel_left_A2 += 1
                    if or2_s[c1] != or2_s[c2]:
                        det_r2_rel_right_reg2 += 1
                    if or2_p[c1] != or2_p[c2]:
                        det_r2_rel_right_A2 += 1
    c3_rel_r2 = 1 if (
        det_r2_rel_left_reg0 > 0 or det_r2_rel_left_A2 > 0 or det_r2_rel_right_reg2 > 0 or det_r2_rel_right_A2 > 0
    ) else 0

    ord_r_sep = 0
    ord_l_sep = 0
    for a in range(n):
        for b in range(n):
            _, ab1 = r1[(a, b)]
            for c in range(n):
                _, r_bc = r1[(ab1, c)]
                _, ac1 = r1[(a, c)]
                _, r_cb = r1[(ac1, b)]
                if r_bc != r_cb:
                    ord_r_sep += 1
                ca0, _ = r1[(c, a)]
                l_bc, _ = r1[(b, ca0)]
                ba0, _ = r1[(b, a)]
                l_cb, _ = r1[(c, ba0)]
                if l_bc != l_cb:
                    ord_l_sep += 1
    c4_ord = 1 if (ord_r > 2 and (ord_r_sep > 0 or ord_l_sep > 0)) else 0

    ind_by_m = {}
    c5_ind = 0
    for m in (2, 3, 4):
        i1, i2 = hurwitz_ind_m(lam, rho, n, m)
        ind_by_m[str(m)] = [i1, i2]
        if i1 > 0 or i2 > 0:
            c5_ind = 1

    id_p = tuple(range(n))
    h2_dim = -1
    c6_h2 = 0
    if all(lam[x] == id_p for x in range(n)) and all(len(set(rho[y])) == n for y in range(n)):
        tbl = [[rho[y][x] for y in range(n)] for x in range(n)]
        if all(tbl[x][x] == x for x in range(n)):
            h2_dim = dim_h2_quandle_f2(tbl, is_right_table=True)
            c6_h2 = 1 if h2_dim > 0 else 0
    elif all(rho[y] == id_p for y in range(n)) and all(len(set(lam[x])) == n for x in range(n)):
        tbl = [[lam[x][y] for y in range(n)] for x in range(n)]
        if all(tbl[x][x] == x for x in range(n)):
            h2_dim = dim_h2_quandle_f2(tbl, is_right_table=False)
            c6_h2 = 1 if h2_dim > 0 else 0

    return {
        "ybe_ok": ybe_valid,
        "C1_ext": c1_ext,
        "C2_non_ab": non_ab,
        "C3_rel_r2": c3_rel_r2,
        "C4_ord_sep": c4_ord,
        "C5_loc_ind": c5_ind,
        "C6_H2": c6_h2,
        "indecomposable": indec,
        "ord_r": ord_r,
        "det_r2_rel_left_reg0": det_r2_rel_left_reg0,
        "det_r2_rel_left_A2": det_r2_rel_left_A2,
        "det_r2_rel_right_reg2": det_r2_rel_right_reg2,
        "det_r2_rel_right_A2": det_r2_rel_right_A2,
        "ord_r_sep": ord_r_sep,
        "ord_l_sep": ord_l_sep,
        "ind_by_m": ind_by_m,
        "h2_dim": h2_dim,
    }


def summarize_family(name: str, laws: List[Tuple], n: int) -> dict:
    recs = []
    for lam, rho in laws:
        sc = score_law(lam, rho, n)
        recs.append({"lam": [list(r) for r in lam], "rho": [list(r) for r in rho], **sc})

    def cnt(pred) -> int:
        return sum(1 for r in recs if pred(r))

    funnel = {
        "total": len(recs),
        "ybe_ok_count": cnt(lambda r: r["ybe_ok"] == 1),
        "C1_ext": cnt(lambda r: r["C1_ext"] == 1),
        "C2_non_ab": cnt(lambda r: r["C2_non_ab"] == 1),
        "C3_rel_r2": cnt(lambda r: r["C3_rel_r2"] == 1),
        "C4_ord_sep": cnt(lambda r: r["C4_ord_sep"] == 1),
        "C5_loc_ind": cnt(lambda r: r["C5_loc_ind"] == 1),
        "C6_H2": cnt(lambda r: r["C6_H2"] == 1),
        "indecomposable": cnt(lambda r: r["indecomposable"] == 1),
        "C1_and_C3": cnt(lambda r: r["C1_ext"] == 1 and r["C3_rel_r2"] == 1),
        "C2_and_C3": cnt(lambda r: r["C2_non_ab"] == 1 and r["C3_rel_r2"] == 1),
        "C1_and_indec": cnt(lambda r: r["C1_ext"] == 1 and r["indecomposable"] == 1),
        "C1_to_C4": cnt(lambda r: r["C1_ext"] == 1 and r["C2_non_ab"] == 1 and r["C3_rel_r2"] == 1 and r["C4_ord_sep"] == 1),
        "C1_to_C4_and_indec": cnt(
            lambda r: r["C1_ext"] == 1 and r["C2_non_ab"] == 1 and r["C3_rel_r2"] == 1 and r["C4_ord_sep"] == 1 and r["indecomposable"] == 1
        ),
        "C1_to_C5": cnt(
            lambda r: r["C1_ext"] == 1 and r["C2_non_ab"] == 1 and r["C3_rel_r2"] == 1 and r["C4_ord_sep"] == 1 and r["C5_loc_ind"] == 1
        ),
        "C1_to_C5_and_indec": cnt(
            lambda r: r["C1_ext"] == 1 and r["C2_non_ab"] == 1 and r["C3_rel_r2"] == 1 and r["C4_ord_sep"] == 1 and r["C5_loc_ind"] == 1 and r["indecomposable"] == 1
        ),
        "C1_to_C6": cnt(
            lambda r: r["C1_ext"] == 1 and r["C2_non_ab"] == 1 and r["C3_rel_r2"] == 1 and r["C4_ord_sep"] == 1 and r["C5_loc_ind"] == 1 and r["C6_H2"] == 1
        ),
    }

    surv_14 = [r for r in recs if r["C1_ext"] == 1 and r["C2_non_ab"] == 1 and r["C3_rel_r2"] == 1 and r["C4_ord_sep"] == 1]
    surv_15 = [r for r in surv_14 if r["C5_loc_ind"] == 1]
    dis_14 = Counter()
    for i in range(len(surv_14)):
        l1, r1 = surv_14[i]["lam"], surv_14[i]["rho"]
        for j in range(i + 1, len(surv_14)):
            l2, r2 = surv_14[j]["lam"], surv_14[j]["rho"]
            d = sum(1 for x in range(n) for y in range(n) if (l1[x][y], r1[y][x]) != (l2[x][y], r2[y][x]))
            dis_14[str(d)] += 1

    return {
        "family": name,
        "n": n,
        "funnel": funnel,
        "surv_C1_to_C4_pair_disagree_hist": dict(sorted(dis_14.items())),
        "surv_C1_to_C4_records": surv_14,
        "surv_C1_to_C5_count": len(surv_15),
    }


def main() -> None:
    t0 = time.monotonic()

    ybe2 = enumerate_nondeg_ybe_general(2)
    ybe3 = enumerate_nondeg_ybe_general(3)
    inv4, etrev4 = enumerate_n4_involutive_and_exch_trev()
    ld3 = enumerate_ld_magmas_n3()

    t4_tbl = [[0, 2, 3, 1], [3, 1, 0, 2], [1, 3, 2, 0], [2, 0, 1, 3]]
    t4_law = (
        tuple(tuple(range(4)) for _ in range(4)),
        tuple(tuple(t4_tbl[x][y] for x in range(4)) for y in range(4)),
    )

    # Proper opposite right-self-distributive transpose: x * y = tbl[y][x] <=> rho[y][x] = tbl[y][x], so 48/48 satisfy YBE!
    p3 = all_perms(3)
    p4 = all_perms(4)
    p2 = all_perms(2)
    ld3_rR = [
        canon_ybe(tuple(tuple(range(3)) for _ in range(3)), tbl, 3, p3)
        for tbl in ld3
    ]
    ld3_rL = [
        canon_ybe(tbl, tuple(tuple(range(3)) for _ in range(3)), 3, p3)
        for tbl in ld3
    ]

    # Exact distinct union across all 7 families (avoiding double/triple-counting overlaps!)
    distinct_union = set()
    for fam_list, n_val, ps in (
        (ybe2, 2, p2), (ybe3, 3, p3), (inv4, 4, p4), (etrev4, 4, p4),
        ([t4_law], 4, p4), (ld3_rR, 3, p3), (ld3_rL, 3, p3),
    ):
        for lam, rho in fam_list:
            distinct_union.add((n_val, canon_ybe(lam, rho, n_val, ps)))

    families = {
        "ybe_n2": summarize_family("ybe_n2", ybe2, 2),
        "ybe_n3": summarize_family("ybe_n3", ybe3, 3),
        "ybe_n4_involutive": summarize_family("ybe_n4_involutive", inv4, 4),
        "v2_n4_exch_trev": summarize_family("v2_n4_exch_trev", etrev4, 4),
        "T_4_quandle": summarize_family("T_4_quandle", [t4_law], 4),
        "ld_n3_rR": summarize_family("ld_n3_rR", ld3_rR, 3),
        "ld_n3_rL": summarize_family("ld_n3_rL", ld3_rL, 3),
    }

    out = {
        "family_evaluations_sum": sum(v["funnel"]["total"] for v in families.values()),
        "distinct_iso_classes_union_total": len(distinct_union),
        "families": families,
        "total_elapsed_ms": int((time.monotonic() - t0) * 1000),
    }
    OUT_PATH.write_text(json.dumps(out, indent=2, sort_keys=True), encoding="utf-8")

    print("TOTAL EVALUATIONS:", out["family_evaluations_sum"], "DISTINCT UNION:", out["distinct_iso_classes_union_total"])
    for k, v in families.items():
        print(f"=== {k} ===")
        print("  funnel:", v["funnel"])
    print("ELAPSED_MS:", out["total_elapsed_ms"])


if __name__ == "__main__":
    main()
