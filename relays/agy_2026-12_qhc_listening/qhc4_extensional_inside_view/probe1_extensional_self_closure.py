#!/usr/bin/env python3
"""QHC-4 Probe 1: Leibniz Extensionality ("No Passive Tokens") & Self-Closure ("Object = Law").

Raw pure-listening census strictly matching QHC4_PROTOCOL.md (Rule U1):
- Literature Benchmark Gate (Guardrail 4):
  * Involutive non-degenerate YBE: OEIS A290887 = [2, 5, 23] (n=2, 3, 4)
  * Irretractable (Leibniz-extensional) involutive YBE: [0, 0, 2] (Akgun-Mereb-Vendramin 2022)
  * Faithful connected quandles: OEIS A226172 = [0, 1, 1, 3] (n=2, 3, 4, 5)
  * Total magmas up to isomorphism: OEIS A001329 = [10, 3330] (n=2, 3)
- Part 1A: Exact ESS retraction equivalence x ~ y <=> (lam_x == lam_y and rho_x == rho_y),
  iterated retraction depth & irretractable core histogram across:
    * n=2 (4) and n=3 (26) general non-degenerate YBE,
    * n=4 involutive YBE (23),
    * n=4 exchange-time-reversal (V_2) YBE rivals (183 iso / 1,272 labeled),
    * n=2 (6) and n=3 (48) LD-magmas, n=2..4 racks (2, 6, 19), n=2..5 connected quandles.
- Part 1B: Exhaustive finite self-closed extensional applicative magmas:
    * ALL 16 labeled magmas (n=2) and ALL 19,683 labeled magmas (n=3) partitioned by
      left-extensional, action-closed, associative, left-self-distributive (LD), bijective,
      non-commutative, idempotent, and their exact intersections.
    * ALL C(24, 4) = 10,626 4-subsets of S_4 tested for composition closure (bijective
      action-closed left-extensional magmas at n=4), plus action-closure & |Inn| on all
      n=2..4 racks and n=2..5 connected quandles.

Zero experimental asserts. Zero JSON floats. Pure-math vocabulary only (Guardrail 9).
"""

import itertools
import json
import pathlib
import time
from collections import Counter, deque
from typing import Dict, List, Set, Tuple

OUT_PATH = pathlib.Path(__file__).resolve().parent / "probe1_raw.json"


# ---------------- Permutation & YBE Helpers ----------------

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
                    # Branch 1: Involutive (rho_y(x) = lam_{lam_x(y)}^{-1}(x))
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

                    # Branch 2: Exchange-time-reversal (tau r tau = r^{-1})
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

    etrev_labeled = set()
    for lam, rho in etrev_iso:
        for g in perms:
            gi = invs[g]
            nl = tuple(tuple(g[lam[gi[u]][gi[v]]] for v in range(n)) for u in range(n))
            nr = tuple(tuple(g[rho[gi[u]][gi[v]]] for v in range(n)) for u in range(n))
            etrev_labeled.add((nl, nr))

    return sorted(inv_iso), sorted(etrev_iso), sorted(etrev_labeled)


# ---------------- Exact ESS Retraction & Multipermutation Analysis ----------------

def ybe_group_info(lam: Tuple[Tuple[int, ...], ...], rho: Tuple[Tuple[int, ...], ...]) -> Tuple[bool, int]:
    gens = list(set(lam) | set(rho))
    non_ab = False
    for a in gens:
        for b in gens:
            if comp_perm(a, b) != comp_perm(b, a):
                non_ab = True
                break
        if non_ab:
            break
    # Generate full transformation semigroup/group
    seen = set(gens)
    q = deque(gens)
    while q:
        cur = q.popleft()
        for g in gens:
            nxt = comp_perm(cur, g)
            if nxt not in seen:
                seen.add(nxt)
                q.append(nxt)
    return non_ab, len(seen)


def analyze_retraction(lam: Tuple[Tuple[int, ...], ...], rho: Tuple[Tuple[int, ...], ...], n: int) -> dict:
    """Compute exact ESS retraction x ~ y <=> (lam_x == lam_y and rho_x == rho_y) and iterated depth."""
    cur_l, cur_r, cur_n = lam, rho, n
    depth = 0
    sizes = [n]
    all_congruence_ok = True

    while True:
        # Equivalence classes by (lam[x], rho[x])
        sig_to_cid: Dict[Tuple, int] = {}
        cid = [0] * cur_n
        reps: List[int] = []
        for x in range(cur_n):
            sig = (cur_l[x], cur_r[x])
            if sig not in sig_to_cid:
                sig_to_cid[sig] = len(reps)
                reps.append(x)
            cid[x] = sig_to_cid[sig]
        k = len(reps)
        if k == cur_n:
            break
        # Verify directly that ~ is an exact congruence for both lam and rho
        cong_ok = True
        for x in range(cur_n):
            for y in range(cur_n):
                rx, ry = reps[cid[x]], reps[cid[y]]
                if cid[cur_l[x][y]] != cid[cur_l[rx][ry]] or cid[cur_r[y][x]] != cid[cur_r[ry][rx]]:
                    cong_ok = False
                    break
            if not cong_ok:
                break
        if not cong_ok:
            all_congruence_ok = False
            break
        # Build quotient (cur_l', cur_r') on k classes
        nxt_l = tuple(tuple(cid[cur_l[reps[i]][reps[j]]] for j in range(k)) for i in range(k))
        nxt_r = tuple(tuple(cid[cur_r[reps[i]][reps[j]]] for j in range(k)) for i in range(k))
        cur_l, cur_r, cur_n = nxt_l, nxt_r, k
        depth += 1
        sizes.append(k)
        if k == 1:
            break

    non_ab, g_ord = ybe_group_info(lam, rho)
    invol = all(lam[lam[x][y]][rho[y][x]] == x and rho[rho[y][x]][lam[x][y]] == y for x in range(n) for y in range(n))
    return {
        "n": n,
        "irretractable": (sizes[0] == n and len(sizes) == 1),
        "first_quotient_size": sizes[1] if len(sizes) > 1 else n,
        "retraction_depth": depth,
        "core_size": cur_n,
        "multipermutation": (cur_n == 1),
        "congruence_ok": all_congruence_ok,
        "non_abelian": non_ab,
        "group_order": g_ord,
        "involutive": invol,
        "sizes_chain": sizes,
    }


def summarize_ybe_retraction(sols: List[Tuple], n: int) -> dict:
    recs = [analyze_retraction(l, r, n) for l, r in sols]
    core_hist = Counter(str(x["core_size"]) for x in recs)
    depth_hist = Counter(f"d{x['retraction_depth']}_c{x['core_size']}" for x in recs)
    irr_list = [
        {"lam": [list(r) for r in l], "rho": [list(r) for r in rh], **rec}
        for (l, rh), rec in zip(sols, recs)
        if rec["irretractable"]
    ]
    # Also compute pairwise disagreement out of n^2 for irretractable canonical reps
    irr_disagree = Counter()
    irr_sols = [(l, rh) for (l, rh), rec in zip(sols, recs) if rec["irretractable"]]
    for i in range(len(irr_sols)):
        l1, r1 = irr_sols[i]
        for j in range(i + 1, len(irr_sols)):
            l2, r2 = irr_sols[j]
            d = sum(1 for x in range(n) for y in range(n) if (l1[x][y], r1[y][x]) != (l2[x][y], r2[y][x]))
            irr_disagree[str(d)] += 1

    return {
        "total": len(recs),
        "all_congruence_ok": all(x["congruence_ok"] for x in recs),
        "irretractable_total": sum(1 for x in recs if x["irretractable"]),
        "irretractable_non_ab": sum(1 for x in recs if x["irretractable"] and x["non_abelian"]),
        "irretractable_abelian": sum(1 for x in recs if x["irretractable"] and not x["non_abelian"]),
        "irretractable_involutive": sum(1 for x in recs if x["irretractable"] and x["involutive"]),
        "irretractable_non_involutive": sum(1 for x in recs if x["irretractable"] and not x["involutive"]),
        "multipermutation_total": sum(1 for x in recs if x["multipermutation"]),
        "non_abelian_total": sum(1 for x in recs if x["non_abelian"]),
        "non_abelian_retractable_to_core_gt1": sum(
            1 for x in recs if x["non_abelian"] and not x["irretractable"] and x["core_size"] > 1
        ),
        "non_abelian_multipermutation": sum(1 for x in recs if x["non_abelian"] and x["multipermutation"]),
        "core_size_hist": dict(sorted(core_hist.items())),
        "depth_core_hist": dict(sorted(depth_hist.items())),
        "irretractable_pair_disagree_hist": dict(sorted(irr_disagree.items())),
        "irretractable_records": irr_list,
    }


# ---------------- Magma, LD-Magma, Rack, & Connected Quandle Enumerators ----------------

def canon_magma(tbl: Tuple[Tuple[int, ...], ...], n: int, perms: List[Tuple[int, ...]], invs: Dict) -> Tuple[Tuple[int, ...], ...]:
    best = None
    for g in perms:
        gi = invs[g]
        nt = tuple(tuple(g[tbl[gi[i]][gi[j]]] for j in range(n)) for i in range(n))
        if best is None or nt < best:
            best = nt
    return best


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


def magma_action_closure_info(tbl: Tuple[Tuple[int, ...], ...], n: int) -> dict:
    rows = tbl
    cols = tuple(tuple(tbl[x][y] for x in range(n)) for y in range(n))
    left_ext = (len(set(rows)) == n)
    right_ext = (len(set(cols)) == n)
    two_sided_ext = (len({(rows[x], cols[x]) for x in range(n)}) == n)
    bijective = all(len(set(r)) == n for r in rows)
    row_set = set(rows)
    action_closed = all(
        tuple(rows[x][rows[y][z]] for z in range(n)) in row_set
        for x in range(n) for y in range(n)
    )
    assoc = is_assoc(tbl, n)
    ld = is_ld(tbl, n)
    non_comm = any(tbl[x][y] != tbl[y][x] for x in range(n) for y in range(n))
    idem = all(tbl[x][x] == x for x in range(n))
    # Compute size of transformation semigroup generated by L_x
    seen = set(rows)
    q = deque(seen)
    while q:
        cur = q.popleft()
        for r in rows:
            nxt = tuple(cur[r[z]] for z in range(n))
            if nxt not in seen:
                seen.add(nxt)
                q.append(nxt)
    return {
        "left_ext": left_ext,
        "right_ext": right_ext,
        "two_sided_ext": two_sided_ext,
        "bijective": bijective,
        "action_closed": action_closed,
        "associative": assoc,
        "ld": ld,
        "non_comm": non_comm,
        "idempotent": idem,
        "left_semigroup_size": len(seen),
    }


def enumerate_all_magmas_census(n: int) -> dict:
    """100% exhaustive isomorphism-class census of all magmas at n=2 (16) and n=3 (19,683)."""
    perms = all_perms(n)
    invs = {p: inv_perm(p) for p in perms}
    all_rows = list(itertools.product(range(n), repeat=n))
    iso_set: Set[Tuple[Tuple[int, ...], ...]] = set()
    for tbl in itertools.product(all_rows, repeat=n):
        iso_set.add(canon_magma(tbl, n, perms, invs))
    iso_list = sorted(iso_set)

    counts = Counter()
    ld_ext_ac_examples = []
    ld_summary = Counter()

    for tbl in iso_list:
        info = magma_action_closure_info(tbl, n)
        counts["total_iso"] += 1
        for k in ("left_ext", "right_ext", "two_sided_ext", "bijective", "action_closed", "associative", "ld", "non_comm", "idempotent"):
            if info[k]:
                counts[k] += 1
        if info["left_ext"] and info["action_closed"]:
            counts["left_ext_AND_action_closed"] += 1
            if info["non_comm"]:
                counts["left_ext_AND_action_closed_AND_non_comm"] += 1
            if info["associative"]:
                counts["left_ext_AND_associative"] += 1
            if info["bijective"]:
                counts["left_ext_AND_action_closed_AND_bijective"] += 1
        if info["left_ext"] and info["ld"]:
            counts["left_ext_AND_ld"] += 1
            if info["non_comm"]:
                counts["left_ext_AND_ld_AND_non_comm"] += 1
            if info["bijective"]:
                counts["left_ext_AND_ld_AND_bijective"] += 1
        if info["left_ext"] and info["action_closed"] and info["ld"]:
            counts["left_ext_AND_action_closed_AND_ld"] += 1
            ld_ext_ac_examples.append({"table": [list(r) for r in tbl], **info})
            if info["bijective"]:
                counts["left_ext_AND_action_closed_AND_ld_AND_bijective"] += 1
            if info["non_comm"]:
                counts["left_ext_AND_action_closed_AND_ld_AND_non_comm"] += 1
            if info["idempotent"]:
                counts["left_ext_AND_action_closed_AND_ld_AND_idem"] += 1
        if info["ld"]:
            ld_summary["ld_total"] += 1
            if info["left_ext"]:
                ld_summary["ld_left_ext"] += 1
            if info["right_ext"]:
                ld_summary["ld_right_ext"] += 1
            if info["two_sided_ext"]:
                ld_summary["ld_two_sided_ext"] += 1
            if info["action_closed"]:
                ld_summary["ld_action_closed"] += 1
            if info["left_ext"] and info["action_closed"]:
                ld_summary["ld_left_ext_AND_action_closed"] += 1

    return {
        "n": n,
        "counts": dict(sorted(counts.items())),
        "ld_extensional_summary": dict(sorted(ld_summary.items())),
        "left_ext_AND_action_closed_AND_ld_records": ld_ext_ac_examples,
    }


def enumerate_n4_bijective_action_closed_extensional() -> dict:
    """Exhaustively check ALL C(24, 4) = 10,626 4-subsets of S_4 for composition closure."""
    n = 4
    perms = all_perms(n)
    invs = {p: inv_perm(p) for p in perms}
    comp_tbl = {(p, q): comp_perm(p, q) for p in perms for q in perms}

    closed_subsets = []
    subsets_checked = 0
    for sub in itertools.combinations(perms, 4):
        subsets_checked += 1
        sset = set(sub)
        if all(comp_tbl[(a, b)] in sset for a in sub for b in sub):
            closed_subsets.append(sub)

    iso_magmas: Set[Tuple[Tuple[int, ...], ...]] = set()
    for sub in closed_subsets:
        for perm_sub in itertools.permutations(sub):
            iso_magmas.add(canon_magma(perm_sub, n, perms, invs))

    counts = Counter()
    assoc_records = []
    ld_records = []
    for tbl in sorted(iso_magmas):
        info = magma_action_closure_info(tbl, n)
        counts["total_bijective_left_ext_action_closed_iso"] += 1
        if info["associative"]:
            counts["associative"] += 1
            assoc_records.append({"table": [list(r) for r in tbl], "non_comm": info["non_comm"]})
        if info["ld"]:
            counts["ld"] += 1
            ld_records.append({"table": [list(r) for r in tbl], **info})
        if info["non_comm"]:
            counts["non_comm"] += 1
        if info["idempotent"]:
            counts["idempotent"] += 1

    return {
        "s4_4subsets_checked": subsets_checked,
        "composition_closed_4subgroups_in_S4": len(closed_subsets),
        "counts": dict(sorted(counts.items())),
        "associative_count_and_records": assoc_records,
        "ld_records": ld_records,
    }


def enumerate_racks_up_to_4() -> dict:
    """Exact enumeration of left-racks (L_x in S_n, LD) at n=2, 3, 4 with faithfulness & action-closure."""
    out = {}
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
        iso_l = sorted(iso)
        recs = []
        for tbl in iso_l:
            info = magma_action_closure_info(tbl, n)
            # Check inner automorphism group transitivity (connected)
            gens = list(set(tbl))
            orb0 = {0}
            q = deque([0])
            while q:
                u = q.popleft()
                for g in gens:
                    v = g[u]
                    if v not in orb0:
                        orb0.add(v)
                        q.append(v)
            connected = (len(orb0) == n)
            recs.append({
                "idempotent": info["idempotent"],
                "connected": connected,
                "faithful": info["left_ext"],
                "action_closed": info["action_closed"],
                "inn_order": info["left_semigroup_size"],
            })
        out[str(n)] = {
            "total_racks": len(recs),
            "quandles": sum(1 for r in recs if r["idempotent"]),
            "faithful_racks": sum(1 for r in recs if r["faithful"]),
            "faithful_quandles": sum(1 for r in recs if r["idempotent"] and r["faithful"]),
            "connected_quandles": sum(1 for r in recs if r["idempotent"] and r["connected"]),
            "faithful_connected_quandles": sum(1 for r in recs if r["idempotent"] and r["connected"] and r["faithful"]),
            "faithful_action_closed_racks": sum(1 for r in recs if r["faithful"] and r["action_closed"]),
            "connected_quandle_inn_orders": sorted([r["inn_order"] for r in recs if r["idempotent"] and r["connected"]]),
        }
    return out


def enumerate_connected_quandles_n5() -> dict:
    """100% exhaustive enumeration of all connected quandles of order n=5 via conjugacy classes of S_5."""
    n = 5
    perms = all_perms(n)
    invs = {p: inv_perm(p) for p in perms}

    # Partition S_5 into conjugacy classes by cycle-length multiset
    def cycle_type(p: Tuple[int, ...]) -> Tuple[int, ...]:
        vis = [False] * n
        lens = []
        for i in range(n):
            if not vis[i]:
                cur = i
                c = 0
                while not vis[cur]:
                    vis[cur] = True
                    cur = p[cur]
                    c += 1
                lens.append(c)
        return tuple(sorted(lens))

    by_ct: Dict[Tuple[int, ...], List[Tuple[int, ...]]] = {}
    for p in perms:
        if any(p[i] == i for i in range(n)):
            by_ct.setdefault(cycle_type(p), []).append(p)

    iso_set: Set[Tuple[Tuple[int, ...], ...]] = set()
    candidates_checked = 0
    for ct, cls_perms in sorted(by_ct.items()):
        if ct == (1, 1, 1, 1, 1):
            continue
        # Fix L_0 to one canonical representative in cls_perms fixing 0
        l0 = [p for p in cls_perms if p[0] == 0][0]
        opts_by_x = [[p for p in cls_perms if p[x] == x] for x in range(1, n)]
        for rest in itertools.product(*opts_by_x):
            candidates_checked += 1
            tbl = (l0,) + rest
            if not is_ld(tbl, n):
                continue
            # Check transitivity (connected)
            orb0 = {0}
            q = deque([0])
            while q:
                u = q.popleft()
                for g in tbl:
                    v = g[u]
                    if v not in orb0:
                        orb0.add(v)
                        q.append(v)
            if len(orb0) == n:
                iso_set.add(canon_magma(tbl, n, perms, invs))

    recs = []
    for tbl in sorted(iso_set):
        info = magma_action_closure_info(tbl, n)
        recs.append({
            "table": [list(r) for r in tbl],
            "faithful": info["left_ext"],
            "action_closed": info["action_closed"],
            "inn_order": info["left_semigroup_size"],
        })
    return {
        "n": 5,
        "candidates_checked": candidates_checked,
        "connected_quandles": len(recs),
        "faithful_connected_quandles": sum(1 for r in recs if r["faithful"]),
        "faithful_action_closed_connected_quandles": sum(1 for r in recs if r["faithful"] and r["action_closed"]),
        "inn_orders": sorted(r["inn_order"] for r in recs),
        "records": recs,
    }


def main() -> None:
    t0 = time.monotonic()

    ybe2 = enumerate_nondeg_ybe_general(2)
    ybe3 = enumerate_nondeg_ybe_general(3)
    inv4, etrev4_iso, etrev4_labeled = enumerate_n4_involutive_and_exch_trev()

    ret_n2 = summarize_ybe_retraction(ybe2, 2)
    ret_n3 = summarize_ybe_retraction(ybe3, 3)
    ret_n4_inv = summarize_ybe_retraction(inv4, 4)
    ret_v2_iso = summarize_ybe_retraction(etrev4_iso, 4)

    # Exact count of irretractable labeled laws on V_2
    v2_labeled_irr = sum(
        1 for l, r in etrev4_labeled
        if len({(l[x], r[x]) for x in range(4)}) == 4
    )
    v2_labeled_irr_nonab = sum(
        1 for l, r in etrev4_labeled
        if len({(l[x], r[x]) for x in range(4)}) == 4 and ybe_group_info(l, r)[0]
    )

    magma_n2 = enumerate_all_magmas_census(2)
    magma_n3 = enumerate_all_magmas_census(3)
    magma_n4_bij = enumerate_n4_bijective_action_closed_extensional()
    racks_234 = enumerate_racks_up_to_4()
    cq_n5 = enumerate_connected_quandles_n5()

    # Exact minimal bijective left-extensional action-closed LD witness: Conj(S_3) at n = 6
    s3_elems = list(itertools.permutations(range(3)))
    s3_idx = {p: i for i, p in enumerate(s3_elems)}
    conj_s3_tbl = tuple(
        tuple(s3_idx[comp_perm(comp_perm(g, h), inv_perm(g))] for h in s3_elems)
        for g in s3_elems
    )
    conj_s3_info = magma_action_closure_info(conj_s3_tbl, 6)
    # Compute orbit sizes under Inn(Conj(S_3))
    vis_s3 = [False] * 6
    s3_orb_sizes = []
    for s in range(6):
        if vis_s3[s]:
            continue
        q_s = deque([s])
        vis_s3[s] = True
        sz = 0
        while q_s:
            u = q_s.popleft()
            sz += 1
            for row in conj_s3_tbl:
                v = row[u]
                if not vis_s3[v]:
                    vis_s3[v] = True
                    q_s.append(v)
        s3_orb_sizes.append(sz)
    conj_s3_witness = {
        "n": 6,
        **conj_s3_info,
        "orbit_sizes": sorted(s3_orb_sizes),
        "connected": (len(s3_orb_sizes) == 1),
    }

    benchmarks = {
        "oeis_A290887_involutive_ybe_234": [
            sum(1 for l, r in ybe2 if analyze_retraction(l, r, 2)["involutive"]),
            sum(1 for l, r in ybe3 if analyze_retraction(l, r, 3)["involutive"]),
            len(inv4),
        ],
        "amv2022_irretractable_involutive_ybe_234": [
            ret_n2["irretractable_involutive"],
            ret_n3["irretractable_involutive"],
            ret_n4_inv["irretractable_involutive"],
        ],
        "oeis_A226172_faithful_connected_quandles_2345": [
            racks_234["2"]["faithful_connected_quandles"],
            racks_234["3"]["faithful_connected_quandles"],
            racks_234["4"]["faithful_connected_quandles"],
            cq_n5["faithful_connected_quandles"],
        ],
        "oeis_A001329_magmas_23": [
            magma_n2["counts"]["total_iso"],
            magma_n3["counts"]["total_iso"],
        ],
    }

    out = {
        "benchmarks": benchmarks,
        "part_1a_retraction_extensionality": {
            "ybe_n2": ret_n2,
            "ybe_n3": ret_n3,
            "ybe_n4_involutive": ret_n4_inv,
            "v2_n4_exch_trev_iso": ret_v2_iso,
            "v2_n4_exch_trev_labeled_total": len(etrev4_labeled),
            "v2_n4_exch_trev_labeled_irretractable": v2_labeled_irr,
            "v2_n4_exch_trev_labeled_irretractable_non_ab": v2_labeled_irr_nonab,
        },
        "part_1b_self_closed_extensional_magmas": {
            "magma_n2": magma_n2,
            "magma_n3": magma_n3,
            "magma_n4_bijective_action_closed_extensional": magma_n4_bij,
            "racks_n2_to_n4": racks_234,
            "connected_quandles_n5": cq_n5,
            "conj_s3_n6_witness": conj_s3_witness,
        },
        "total_elapsed_ms": int((time.monotonic() - t0) * 1000),
    }

    OUT_PATH.write_text(json.dumps(out, indent=2, sort_keys=True), encoding="utf-8")

    print("BENCHMARKS:", benchmarks)
    for tag, rec in [
        ("1A ybe_n2", ret_n2),
        ("1A ybe_n3", ret_n3),
        ("1A ybe_n4_inv", ret_n4_inv),
        ("1A v2_exch_trev", ret_v2_iso),
    ]:
        print(tag, {k: v for k, v in rec.items() if k != "irretractable_records"})
    print("1A v2 labeled irr:", v2_labeled_irr, "non_ab:", v2_labeled_irr_nonab, "of", len(etrev4_labeled))
    print("1B magma_n2:", magma_n2["counts"], "LD:", magma_n2["ld_extensional_summary"])
    print("1B magma_n3:", magma_n3["counts"], "LD:", magma_n3["ld_extensional_summary"])
    print("1B magma_n3 left_ext&ac&ld:", magma_n3["left_ext_AND_action_closed_AND_ld_records"])
    print("1B magma_n4_bij:", {k: v for k, v in magma_n4_bij.items() if not k.endswith("_records")})
    print("1B racks_234:", racks_234)
    print("1B cq_n5:", {k: v for k, v in cq_n5.items() if k != "records"})
    print("ELAPSED_MS:", out["total_elapsed_ms"])


if __name__ == "__main__":
    main()
