#!/usr/bin/env python3
"""QHC-3 Probe 1: Strict Symmetry, Spontaneous Branching, & Equally Economical Rivals.

Raw pure-listening census strictly matching QHC3_PROTOCOL.md (Rule U1):
- Literature Benchmark Gate: non-degenerate set-theoretic YBE at n=2 (4), n=3 (26),
  and involutive n=4 (23, OEIS A290887 = 2, 5, 23).
- Part 1A: Exact symmetry partition (tau r tau = r vs tau r tau = r^-1 vs both) of
  n=2,3 non-degenerate YBE, n=4 involutive YBE, and n=2,3 LD-magmas (r_R and r_L).
- Part 1B: Strictly reversal-equivariant (mirror-symmetric) 1L (subset of 1,296),
  a<->b-symmetric 2L (96), general 2L length-1 CA (64), and general 2L length-<=2 (9,216)
  under synchronous & asynchronous multiway updates on frozen palindromic seeds.
- Part 1C: Exhaustive enumeration of ALL non-degenerate YBE solutions on V_2 (n=4)
  satisfying exchange-time-reversal symmetry tau F tau = F^-1 (both involutive and
  non-involutive), measuring rival-law counts and pairwise disagreement out of 16 pairs.

Zero experimental asserts. Zero JSON floats. Pure-math vocabulary only (Guardrail 9).
"""

import itertools
import json
import pathlib
import time
from collections import deque
from typing import Dict, List, Set, Tuple

OUT_PATH = pathlib.Path(__file__).resolve().parent / "probe1_raw.json"


def all_perms(n: int) -> List[Tuple[int, ...]]:
    return list(itertools.permutations(range(n)))


def inv_perm(p: Tuple[int, ...]) -> Tuple[int, ...]:
    out = [0] * len(p)
    for i, v in enumerate(p):
        out[v] = i
    return tuple(out)


def comp_perm(p: Tuple[int, ...], q: Tuple[int, ...]) -> Tuple[int, ...]:
    # (p o q)(x) = p[q[x]]
    return tuple(p[q[i]] for i in range(len(p)))


def stab0_conj_reps(n: int) -> List[Tuple[int, ...]]:
    """Exact orbit representatives of lam_0 under Stab_{S_n}(0) = S_{n-1}.

    Relabeling by g in S_n maps lam_0 -> g o lam_{g^-1(0)} o g^-1. Restricting g to
    Stab(0) (g[0] == 0) preserves index 0 and acts by conjugation on lam_0 with zero loss.
    """
    perms = all_perms(n)
    stab0 = [g for g in perms if g[0] == 0]
    invs = {p: inv_perm(p) for p in stab0}
    seen = set()
    reps = []
    for p in perms:
        if p in seen:
            continue
        reps.append(p)
        for g in stab0:
            seen.add(comp_perm(comp_perm(g, p), invs[g]))
    return reps


def canon_ybe(lam: Tuple[Tuple[int, ...], ...], rho: Tuple[Tuple[int, ...], ...], n: int, perms: List[Tuple[int, ...]]) -> Tuple:
    # Relabeling g: r'(g(x), g(y)) = (g(lam_x(y)), g(rho_y(x)))
    # So lam'_{u}(v) = g(lam_{g^-1(u)}(g^-1(v))), rho'_{v}(u) = g(rho_{g^-1(v)}(g^-1(u)))
    best = None
    for g in perms:
        gi = inv_perm(g)
        nl = tuple(tuple(g[lam[gi[u]][gi[v]]] for v in range(n)) for u in range(n))
        nr = tuple(tuple(g[rho[gi[v]][gi[u]]] for u in range(n)) for v in range(n))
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
    seen = set()
    for x in range(n):
        for y in range(n):
            seen.add((lam[x][y], rho[y][x]))
    return len(seen) == n * n


def analyze_ybe_solution(lam: Tuple[Tuple[int, ...], ...], rho: Tuple[Tuple[int, ...], ...], n: int) -> dict:
    # r(x, y) = (lam[x][y], rho[y][x])
    # tau(x, y) = (y, x)
    # (tau o r o tau)(x, y) = (rho[x][y], lam[y][x])
    rmap = {(x, y): (lam[x][y], rho[y][x]) for x in range(n) for y in range(n)}
    bij = (len(set(rmap.values())) == n * n)

    mirror_sym = all((rho[x][y], lam[y][x]) == (lam[x][y], rho[y][x]) for x in range(n) for y in range(n))
    # tau o r o tau == r^-1  <=>  r(tau(r(tau(x, y)))) == (x, y)  <=>  r(rho[x][y], lam[y][x]) == (x, y)
    exch_trev = bij and all(rmap[(rho[x][y], lam[y][x])] == (x, y) for x in range(n) for y in range(n))

    # Order of r on periodic core (exact order when bijective)
    per_lens = set()
    for st in rmap:
        vis = {}
        cur = st
        t = 0
        while cur not in vis:
            vis[cur] = t
            cur = rmap[cur]
            t += 1
        per_lens.add(t - vis[cur])
    ord_r = 1
    for pl in per_lens:
        a, b = ord_r, pl
        while b:
            a, b = b, a % b
        ord_r = (ord_r * pl) // a
    involutive = bij and (ord_r <= 2)

    # Action group G = <lam_x, rho_y> inside S_n
    gens = list(set(lam) | set(rho))
    grp = set(gens)
    id_p = tuple(range(n))
    grp.add(id_p)
    q = deque(list(grp))
    while q:
        g = q.popleft()
        for h in gens:
            gh = comp_perm(g, h)
            if gh not in grp:
                grp.add(gh)
                q.append(gh)
    non_ab = any(comp_perm(g, h) != comp_perm(h, g) for g in gens for h in gens)

    return {
        "lam": [list(r) for r in lam],
        "rho": [list(r) for r in rho],
        "bijective": bij,
        "involutive": involutive,
        "ord_r": ord_r,
        "mirror_sym": mirror_sym,
        "exch_trev": exch_trev,
        "both_sym": mirror_sym and exch_trev,
        "non_abelian": non_ab,
        "group_order": len(grp),
    }


def enumerate_nondeg_ybe_general(n: int) -> List[Tuple]:
    """Exhaustive non-degenerate set-theoretic YBE solutions for n=2, 3."""
    perms = all_perms(n)
    reps = stab0_conj_reps(n)
    # Precompute permutation compositions
    comp_tbl = {(p, q): comp_perm(p, q) for p in perms for q in perms}
    sols = set()

    for l0 in reps:
        for rest in itertools.product(perms, repeat=n - 1):
            lam = (l0,) + rest
            # For each (x, y), find candidate u = rho_y(x) satisfying lam_x o lam_y == lam_{lam_x(y)} o lam_u
            cands_by_y: List[List[Set[int]]] = [[set() for _ in range(n)] for _ in range(n)]
            ok = True
            for x in range(n):
                for y in range(n):
                    lhs_p = comp_tbl[(lam[x], lam[y])]
                    lx_y = lam[x][y]
                    allowed = {u for u in range(n) if comp_tbl[(lam[lx_y], lam[u])] == lhs_p}
                    if not allowed:
                        ok = False
                        break
                    cands_by_y[y][x] = allowed
                if not ok:
                    break
            if not ok:
                continue
            # Filter rho_y in S_n matching cands_by_y[y]
            rho_opts = []
            for y in range(n):
                opts = [p for p in perms if all(p[x] in cands_by_y[y][x] for x in range(n))]
                if not opts:
                    ok = False
                    break
                rho_opts.append(opts)
            if not ok:
                continue
            for rho in itertools.product(*rho_opts):
                if verify_full_ybe(lam, rho, n):
                    sols.add(canon_ybe(lam, rho, n, perms))
    return sorted(sols)


def enumerate_n4_involutive_and_exch_trev() -> Tuple[List[Tuple], List[Tuple], List[Tuple]]:
    """Exhaustive n=4 enumeration of:
    1) ALL non-degenerate involutive YBE solutions (benchmark: 23, OEIS A290887),
    2) ALL non-degenerate YBE solutions satisfying tau F tau = F^-1 (both involutive & non-involutive),
       returned as canonical iso classes AND all labeled solutions on V_2 = {0,1,2,3}.
    """
    n = 4
    perms = all_perms(n)
    invs = {p: inv_perm(p) for p in perms}
    reps = stab0_conj_reps(n)
    comp_tbl = {(p, q): comp_perm(p, q) for p in perms for q in perms}

    inv_iso = set()
    etrev_iso = set()

    for l0 in reps:
        for l1 in perms:
            for l2 in perms:
                for l3 in perms:
                    lam = (l0, l1, l2, l3)
                    # Check 1: Involutive YBE -> rho_y(x) = lam_{lam_x(y)}^-1(x) uniquely forced!
                    rho_inv = []
                    ok_inv = True
                    for y in range(n):
                        row = tuple(invs[lam[lam[x][y]]][x] for x in range(n))
                        if len(set(row)) != n:
                            ok_inv = False
                            break
                        rho_inv.append(row)
                    if ok_inv:
                        rho_t = tuple(rho_inv)
                        if verify_full_ybe(lam, rho_t, n):
                            inv_iso.add(canon_ybe(lam, rho_t, n, perms))

                    # Check 2: Exchange-time-reversal symmetry (tau F tau = F^-1) + YBE!
                    # Must satisfy BOTH:
                    #   (a) lam_{rho_y(x)}(lam_x(y)) == y   (from tau F tau = F^-1)
                    #   (b) lam_x o lam_y == lam_{lam_x(y)} o lam_{rho_y(x)} (from YBE 1st coord)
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
                        # Fast check 2nd symmetry equation: rho_{lam_y(x)}(rho_x(y)) == y
                        sym2 = True
                        for x in range(n):
                            for y in range(n):
                                if rho[lam[y][x]][rho[x][y]] != y:
                                    sym2 = False
                                    break
                            if not sym2:
                                break
                        if not sym2:
                            continue
                        if verify_full_ybe(lam, rho, n):
                            etrev_iso.add(canon_ybe(lam, rho, n, perms))

    # Expand etrev_iso to ALL labeled solutions on V_2 = {0,1,2,3} via S_4 relabeling
    etrev_labeled = set()
    for lam, rho in etrev_iso:
        for g in perms:
            gi = invs[g]
            nl = tuple(tuple(g[lam[gi[u]][gi[v]]] for v in range(n)) for u in range(n))
            nr = tuple(tuple(g[rho[gi[v]][gi[u]]] for u in range(n)) for v in range(n))
            etrev_labeled.add((nl, nr))

    return sorted(inv_iso), sorted(etrev_iso), sorted(etrev_labeled)


def enumerate_ld_magmas(n: int) -> List[Tuple[Tuple[int, ...], ...]]:
    perms = all_perms(n)
    rows = list(itertools.product(range(n), repeat=n))
    iso = set()

    def is_ld(tbl: Tuple[Tuple[int, ...], ...]) -> bool:
        for x in range(n):
            rx = tbl[x]
            for y in range(n):
                rxy = tbl[rx[y]]
                ry = tbl[y]
                for z in range(n):
                    if rx[ry[z]] != rxy[rx[z]]:
                        return False
        return True

    def canon_tbl(tbl: Tuple[Tuple[int, ...], ...]) -> Tuple[Tuple[int, ...], ...]:
        best = None
        for g in perms:
            gi = inv_perm(g)
            nt = tuple(tuple(g[tbl[gi[i]][gi[j]]] for j in range(n)) for i in range(n))
            if best is None or nt < best:
                best = nt
        return best

    for tbl in itertools.product(rows, repeat=n):
        if is_ld(tbl):
            iso.add(canon_tbl(tbl))
    return sorted(iso)


def analyze_ld_symmetries(n: int) -> dict:
    iso = enumerate_ld_magmas(n)
    stats = {
        "iso_count": len(iso),
        "r_R_ybe": 0,
        "r_R_bij": 0,
        "r_R_mirror": 0,
        "r_R_exch_trev": 0,
        "r_R_both_sym": 0,
        "r_R_non_ab": 0,
        "r_R_ord_gt2": 0,
        "r_L_ybe": 0,
        "r_L_bij": 0,
        "r_L_mirror": 0,
        "r_L_exch_trev": 0,
        "r_L_both_sym": 0,
        "r_L_non_ab": 0,
        "r_L_ord_gt2": 0,
        "bi_sd_count": 0,
        "r_R_exch_trev_examples": [],
    }
    for tbl in iso:
        rsd = all(
            tbl[tbl[x][y]][z] == tbl[tbl[x][z]][tbl[y][z]]
            for x in range(n) for y in range(n) for z in range(n)
        )
        if rsd:
            stats["bi_sd_count"] += 1
        # Classify ALL LD-magmas under r_R(x, y) = (y, tbl[x][y]) (both YBE and non-YBE!)
        lam_r = tuple(tuple(range(n)) for _ in range(n))
        rho_r = tuple(tuple(tbl[x][y] for x in range(n)) for y in range(n))
        if verify_full_ybe(lam_r, rho_r, n):
            stats["r_R_ybe"] += 1
        info_r = analyze_ybe_solution(lam_r, rho_r, n)
        if info_r["bijective"]:
            stats["r_R_bij"] += 1
        if info_r["mirror_sym"]:
            stats["r_R_mirror"] += 1
        if info_r["exch_trev"]:
            stats["r_R_exch_trev"] += 1
            stats["r_R_exch_trev_examples"].append({
                "table": [list(r) for r in tbl],
                "ord_r": info_r["ord_r"],
                "non_abelian": info_r["non_abelian"],
            })
        if info_r["both_sym"]:
            stats["r_R_both_sym"] += 1
        if info_r["non_abelian"]:
            stats["r_R_non_ab"] += 1
        if info_r["ord_r"] > 2:
            stats["r_R_ord_gt2"] += 1

        # Classify ALL LD-magmas under r_L(x, y) = (tbl[x][y], x)
        lam_l = tbl
        rho_l = tuple(tuple(range(n)) for _ in range(n))
        if verify_full_ybe(lam_l, rho_l, n):
            stats["r_L_ybe"] += 1
        info_l = analyze_ybe_solution(lam_l, rho_l, n)
        if info_l["bijective"]:
            stats["r_L_bij"] += 1
        if info_l["mirror_sym"]:
            stats["r_L_mirror"] += 1
        if info_l["exch_trev"]:
            stats["r_L_exch_trev"] += 1
        if info_l["both_sym"]:
            stats["r_L_both_sym"] += 1
        if info_l["non_abelian"]:
            stats["r_L_non_ab"] += 1
        if info_l["ord_r"] > 2:
            stats["r_L_ord_gt2"] += 1
    return stats


# ---------------- Part 1B: Strictly Reversal-Equivariant 1L & 2L Rewriting ----------------

def chi4_cyclic(w: str) -> int:
    n = len(w)
    if n < 4:
        return 0
    s = w + w[:3]
    c_aaba = 0
    c_abaa = 0
    for i in range(n):
        sub = s[i : i + 4]
        if sub == "aaba":
            c_aaba += 1
        elif sub == "abaa":
            c_abaa += 1
    return c_aaba - c_abaa


def min_cyclic_rot(w: str) -> str:
    n = len(w)
    best = w
    for i in range(1, n):
        rot = w[i:] + w[:i]
        if rot < best:
            best = rot
    return best


def is_rev_equivariant_on_cyclic(step_fn, max_len: int = 8) -> bool:
    for L in range(3, max_len + 1):
        for bits in itertools.product("ab", repeat=L):
            w = "".join(bits)
            fw = step_fn(w)
            frev = step_fn(w[::-1])
            if not fw or not frev:
                return False
            if min_cyclic_rot(frev) != min_cyclic_rot(fw[::-1]):
                return False
    return True


def run_part_1b() -> dict:
    outs = ["a", "b", "aa", "ab", "ba", "bb"]
    pal_outs = ["a", "b", "aa", "bb"]
    swap_tbl = str.maketrans("ab", "ba")
    sync_seeds = ["aba", "abba", "aabbabbaa", "abbbba"]
    async_seeds = ["abba", "aabbabbaa"]

    # 1B-i: Strictly reversal-equivariant subset of all 1,296 1L rules
    # 1L maps w[i] using (w[i], w[(i+1)%n])
    pairs = ["aa", "ab", "ba", "bb"]
    rev_1l_rules = []
    for imgs in itertools.product(outs, repeat=4):
        rmap = dict(zip(pairs, imgs))

        def step_1l(w: str, rm=rmap) -> str:
            n = len(w)
            return "".join(rm[w[i] + w[(i + 1) % n]] for i in range(n))

        if is_rev_equivariant_on_cyclic(step_1l, max_len=8):
            rev_1l_rules.append(imgs)

    def eval_rule_suite(rules_with_fns, run_async_seeds, max_depth: int, len_cap: int) -> dict:
        sync_nonzero_chi4 = 0
        async_chiral_states_rules = 0
        async_mirror_pair_rules = 0
        async_trapped_chiral_scc_rules = 0
        async_mirror_examples = []
        async_trapped_examples = []
        for tag, sync_fn, async_step_fn in rules_with_fns:
            # Synchronous on all 4 frozen palindromic seeds, up to 20 steps or len > 1024
            has_sync_chi = False
            for seed in sync_seeds:
                cur = seed
                for _ in range(20):
                    nxt = sync_fn(cur)
                    if len(nxt) > 1024:
                        break
                    cur = nxt
                    if chi4_cyclic(cur) != 0:
                        has_sync_chi = True
                        break
                if has_sync_chi:
                    break
            if has_sync_chi:
                sync_nonzero_chi4 += 1

            # Asynchronous multiway BFS (one symbol fires at a time)
            found_chi = False
            found_mirror_pair = False
            found_trapped_chiral = False
            example_pair = None
            trapped_ex = None
            for seed in run_async_seeds:
                root_rot = min_cyclic_rot(seed)
                seen_rot = {root_rot}
                q = deque([(seed, 0)])
                adj_rot: Dict[str, Set[str]] = {root_rot: set()}
                chiral_rots: Dict[str, Tuple[str, int]] = {}
                at_boundary: Set[str] = set()
                while q:
                    cur, dep = q.popleft()
                    cur_rot = min_cyclic_rot(cur)
                    if dep >= max_depth:
                        at_boundary.add(cur_rot)
                        continue
                    for nxt in async_step_fn(cur):
                        if len(nxt) > len_cap:
                            at_boundary.add(cur_rot)
                            continue
                        rot = min_cyclic_rot(nxt)
                        adj_rot[cur_rot].add(rot)
                        if rot not in seen_rot:
                            seen_rot.add(rot)
                            adj_rot[rot] = set()
                            c4 = chi4_cyclic(nxt)
                            if c4 != 0:
                                found_chi = True
                                chiral_rots[rot] = (nxt, c4)
                                rev_rot = min_cyclic_rot(nxt[::-1])
                                if rev_rot in chiral_rots and chiral_rots[rev_rot][1] == -c4:
                                    found_mirror_pair = True
                                    if example_pair is None:
                                        example_pair = {
                                            "rule": tag,
                                            "seed": seed,
                                            "w_pos": nxt if c4 > 0 else chiral_rots[rev_rot][0],
                                            "w_neg": chiral_rots[rev_rot][0] if c4 > 0 else nxt,
                                            "chi4": abs(c4),
                                        }
                            q.append((nxt, dep + 1))
                # Check if any chiral state is TRAPPED (closed finite forward closure containing ONLY
                # same-sign chiral states and hitting ZERO depth/length boundary nodes!)
                if chiral_rots:
                    for crot, (cw, cval) in chiral_rots.items():
                        # Forward BFS inside discovered graph
                        fvis = {crot}
                        fq = deque([crot])
                        hits_bnd = False
                        stays_same_sign = True
                        while fq:
                            u = fq.popleft()
                            if u in at_boundary:
                                hits_bnd = True
                                break
                            if u not in chiral_rots or (chiral_rots[u][1] * cval <= 0):
                                stays_same_sign = False
                                break
                            for v in adj_rot.get(u, ()):
                                if v not in fvis:
                                    fvis.add(v)
                                    fq.append(v)
                        if (not hits_bnd) and stays_same_sign:
                            found_trapped_chiral = True
                            if trapped_ex is None:
                                trapped_ex = {
                                    "rule": tag,
                                    "seed": seed,
                                    "trapped_word": cw,
                                    "chi4": cval,
                                    "closed_basin_size": len(fvis),
                                }
                            break
                if found_trapped_chiral:
                    break
            if found_chi:
                async_chiral_states_rules += 1
            if found_mirror_pair:
                async_mirror_pair_rules += 1
                if len(async_mirror_examples) < 5:
                    async_mirror_examples.append(example_pair)
            if found_trapped_chiral:
                async_trapped_chiral_scc_rules += 1
                if len(async_trapped_examples) < 5:
                    async_trapped_examples.append(trapped_ex)

        return {
            "total_rules": len(rules_with_fns),
            "sync_nonzero_chi4_count": sync_nonzero_chi4,
            "async_chiral_state_rules": async_chiral_states_rules,
            "async_mirror_pair_rules": async_mirror_pair_rules,
            "async_trapped_chiral_basin_rules": async_trapped_chiral_scc_rules,
            "async_mirror_examples": async_mirror_examples,
            "async_trapped_examples": async_trapped_examples,
        }

    # Build callables for 1B-i
    suite_1l = []
    for imgs in rev_1l_rules:
        rmap = dict(zip(pairs, imgs))

        def mk_1l(rm):
            def sfn(w: str) -> str:
                n = len(w)
                return "".join(rm[w[i] + w[(i + 1) % n]] for i in range(n))

            def afn(w: str) -> List[str]:
                n = len(w)
                res = []
                for i in range(n):
                    img = rm[w[i] + w[(i + 1) % n]]
                    if img != w[i]:
                        res.append(w[:i] + img + w[i + 1 :])
                return res

            return sfn, afn

        sf, af = mk_1l(rmap)
        suite_1l.append((list(imgs), sf, af))

    res_1b_i = eval_rule_suite(suite_1l, async_seeds, max_depth=5, len_cap=16)

    # 1B-ii: Strictly reversal-equivariant a<->b-symmetric 2L (96 rules)
    suite_2l_sym = []
    verified_2l_sym = 0
    for o_ss in pal_outs:
        for o_dd in pal_outs:
            for o_sd in outs:
                o_ds = o_sd[::-1]
                rmap_a = {
                    ("S", "S"): o_ss,
                    ("D", "D"): o_dd,
                    ("S", "D"): o_sd,
                    ("D", "S"): o_ds,
                }
                rmap_b = {k: v.translate(swap_tbl) for k, v in rmap_a.items()}

                def mk_2l_sym(ra, rb):
                    def img_at(w: str, i: int) -> str:
                        n = len(w)
                        c = w[i]
                        ls = "S" if w[(i - 1) % n] == c else "D"
                        rs = "S" if w[(i + 1) % n] == c else "D"
                        return ra[(ls, rs)] if c == "a" else rb[(ls, rs)]

                    def sfn(w: str) -> str:
                        return "".join(img_at(w, i) for i in range(len(w)))

                    def afn(w: str) -> List[str]:
                        res = []
                        for i in range(len(w)):
                            im = img_at(w, i)
                            if im != w[i]:
                                res.append(w[:i] + im + w[i + 1 :])
                        return res

                    return sfn, afn

                sf, af = mk_2l_sym(rmap_a, rmap_b)
                if is_rev_equivariant_on_cyclic(sf, max_len=8):
                    verified_2l_sym += 1
                suite_2l_sym.append(([o_ss, o_sd, o_ds, o_dd], sf, af))

    res_1b_ii = eval_rule_suite(suite_2l_sym, async_seeds, max_depth=5, len_cap=16)
    res_1b_ii["verified_rev_equivariant_len3_to_8"] = verified_2l_sym

    # 1B-iii: Reversal-equivariant general 2L length-1 CA (64 rules)
    suite_2l_ca = []
    verified_2l_ca = 0
    for aaa, bab, aba, bbb, aab, abb in itertools.product("ab", repeat=6):
        tbl = {
            "aaa": aaa, "bab": bab, "aba": aba, "bbb": bbb,
            "aab": aab, "baa": aab, "abb": abb, "bba": abb,
        }

        def mk_2l_gen(t):
            def sfn(w: str) -> str:
                n = len(w)
                return "".join(t[w[(i - 1) % n] + w[i] + w[(i + 1) % n]] for i in range(n))

            def afn(w: str) -> List[str]:
                n = len(w)
                res = []
                for i in range(n):
                    im = t[w[(i - 1) % n] + w[i] + w[(i + 1) % n]]
                    if im != w[i]:
                        res.append(w[:i] + im + w[i + 1 :])
                return res

            return sfn, afn

        sf, af = mk_2l_gen(tbl)
        if is_rev_equivariant_on_cyclic(sf, max_len=8):
            verified_2l_ca += 1
        suite_2l_ca.append(([aaa, bab, aba, bbb, aab, abb], sf, af))

    res_1b_iii = eval_rule_suite(suite_2l_ca, async_seeds, max_depth=5, len_cap=16)
    res_1b_iii["verified_rev_equivariant_len3_to_8"] = verified_2l_ca

    # 1B-iv: Reversal-equivariant general 2L length-<=2 (9,216 rules)
    # Synchronous on all 4 seeds (20 steps / cap 1024), asynchronous depth 3 / cap 12 on "abba"
    sync_nz_iv = 0
    async_chi_iv = 0
    async_mir_iv = 0
    verified_iv = 0
    iv_examples = []
    # Precompute ALL cyclic binary words of length 3..6 (120 words, incl. non-palindromic aababb, aabbab)
    test_words_3_6 = ["".join(b) for L in range(3, 7) for b in itertools.product("ab", repeat=L)]
    # Deduplicate up to cyclic rotation to speed up exact verification over ALL lengths 3..6 (32 necklaces = 4+6+8+14, incl. both non-palindromic len-6 necklaces)
    test_necklaces_3_6 = sorted({min_cyclic_rot(w) for w in test_words_3_6})
    for aaa, bab, aba, bbb in itertools.product(pal_outs, repeat=4):
        for aab, abb in itertools.product(outs, repeat=2):
            tbl = {
                "aaa": aaa, "bab": bab, "aba": aba, "bbb": bbb,
                "aab": aab, "baa": aab[::-1],
                "abb": abb, "bba": abb[::-1],
            }
            # Verify reversal-equivariance exhaustively on ALL cyclic necklaces of length 3..6
            ok_v = True
            for tw in test_necklaces_3_6:
                n = len(tw)
                fw = "".join(tbl[tw[(i - 1) % n] + tw[i] + tw[(i + 1) % n]] for i in range(n))
                twr = tw[::-1]
                fwr = "".join(tbl[twr[(i - 1) % n] + twr[i] + twr[(i + 1) % n]] for i in range(n))
                if min_cyclic_rot(fwr) != min_cyclic_rot(fw[::-1]):
                    ok_v = False
                    break
            if ok_v:
                verified_iv += 1

            # Sync check
            has_sc = False
            for seed in sync_seeds:
                cur = seed
                for _ in range(20):
                    n = len(cur)
                    nxt = "".join(tbl[cur[(i - 1) % n] + cur[i] + cur[(i + 1) % n]] for i in range(n))
                    if len(nxt) > 1024:
                        break
                    cur = nxt
                    if chi4_cyclic(cur) != 0:
                        has_sc = True
                        break
                if has_sc:
                    break
            if has_sc:
                sync_nz_iv += 1

            # Async multiway BFS depth 3 / cap 12 on "abba"
            seed = "abba"
            seen_rot = {min_cyclic_rot(seed)}
            q = deque([(seed, 0)])
            chi_map: Dict[str, Tuple[str, int]] = {}
            f_chi = False
            f_mir = False
            ex = None
            while q:
                cur, dep = q.popleft()
                if dep >= 3:
                    continue
                n = len(cur)
                for i in range(n):
                    im = tbl[cur[(i - 1) % n] + cur[i] + cur[(i + 1) % n]]
                    if im == cur[i]:
                        continue
                    nxt = cur[:i] + im + cur[i + 1 :]
                    if len(nxt) > 12:
                        continue
                    rot = min_cyclic_rot(nxt)
                    if rot not in seen_rot:
                        seen_rot.add(rot)
                        c4 = chi4_cyclic(nxt)
                        if c4 != 0:
                            f_chi = True
                            chi_map[rot] = (nxt, c4)
                            rr = min_cyclic_rot(nxt[::-1])
                            if rr in chi_map and chi_map[rr][1] == -c4:
                                f_mir = True
                                if ex is None:
                                    ex = {
                                        "rule": [aaa, bab, aba, bbb, aab, abb],
                                        "w_pos": nxt if c4 > 0 else chi_map[rr][0],
                                        "w_neg": chi_map[rr][0] if c4 > 0 else nxt,
                                        "chi4": abs(c4),
                                    }
                        q.append((nxt, dep + 1))
            if f_chi:
                async_chi_iv += 1
            if f_mir:
                async_mir_iv += 1
                if len(iv_examples) < 5:
                    iv_examples.append(ex)

    res_1b_iv = {
        "total_rules": 9216,
        "verified_rev_equivariant_all_len3_to_6": verified_iv,
        "sync_nonzero_chi4_count": sync_nz_iv,
        "async_chiral_state_rules_depth3_abba": async_chi_iv,
        "async_mirror_pair_rules_depth3_abba": async_mir_iv,
        "async_mirror_examples": iv_examples,
    }

    # Exact distinct rule union count across 1B-i..iv (removing overlaps: 1B-ii, 1B-iii subset 1B-iv; 16 0L shared with 1B-i)
    distinct_2l_tables = set()
    # Represent every rule canonically by its 8-entry (left, self, right) -> image table
    triples_8 = ["aaa", "aab", "aba", "abb", "baa", "bab", "bba", "bbb"]
    for imgs in rev_1l_rules:
        rm = dict(zip(pairs, imgs))
        distinct_2l_tables.add(tuple(rm[t[1] + t[2]] for t in triples_8))
    for aaa, bab, aba, bbb in itertools.product(pal_outs, repeat=4):
        for aab, abb in itertools.product(outs, repeat=2):
            tmap = {"aaa": aaa, "bab": bab, "aba": aba, "bbb": bbb, "aab": aab, "baa": aab[::-1], "abb": abb, "bba": abb[::-1]}
            distinct_2l_tables.add(tuple(tmap[t] for t in triples_8))

    return {
        "distinct_rules_union_total": len(distinct_2l_tables),
        "1B_i_rev_1L": res_1b_i,
        "1B_ii_rev_2L_ab_sym": res_1b_ii,
        "1B_iii_rev_2L_CA_len1": res_1b_iii,
        "1B_iv_rev_2L_general_len2": res_1b_iv,
    }


def summarize_ybe_list(sols: List[Tuple], n: int) -> dict:
    recs = [analyze_ybe_solution(l, r, n) for l, r in sols]
    return {
        "total": len(recs),
        "involutive": sum(1 for x in recs if x["involutive"]),
        "non_involutive": sum(1 for x in recs if not x["involutive"]),
        "non_abelian": sum(1 for x in recs if x["non_abelian"]),
        "mirror_sym": sum(1 for x in recs if x["mirror_sym"]),
        "mirror_sym_non_ab": sum(1 for x in recs if x["mirror_sym"] and x["non_abelian"]),
        "exch_trev": sum(1 for x in recs if x["exch_trev"]),
        "exch_trev_involutive": sum(1 for x in recs if x["exch_trev"] and x["involutive"]),
        "exch_trev_non_involutive": sum(1 for x in recs if x["exch_trev"] and not x["involutive"]),
        "exch_trev_non_ab": sum(1 for x in recs if x["exch_trev"] and x["non_abelian"]),
        "exch_trev_non_ab_non_inv": sum(
            1 for x in recs if x["exch_trev"] and x["non_abelian"] and not x["involutive"]
        ),
        "both_sym": sum(1 for x in recs if x["both_sym"]),
        "both_sym_non_ab": sum(1 for x in recs if x["both_sym"] and x["non_abelian"]),
        "exch_trev_non_ab_records": [x for x in recs if x["exch_trev"] and x["non_abelian"]],
        "mirror_sym_non_ab_records": [x for x in recs if x["mirror_sym"] and x["non_abelian"]],
    }


def main() -> None:
    t0 = time.monotonic()

    t1 = time.monotonic()
    ybe2 = enumerate_nondeg_ybe_general(2)
    ybe3 = enumerate_nondeg_ybe_general(3)
    inv4, etrev4_iso, etrev4_labeled = enumerate_n4_involutive_and_exch_trev()
    ld2 = analyze_ld_symmetries(2)
    ld3 = analyze_ld_symmetries(3)
    t_1ac = int((time.monotonic() - t1) * 1000)

    # Part 1C pairwise disagreement analysis on V_2 (n=4) for canonical iso reps AND all labeled maps
    n4 = 4
    def pair_disagreement(s1: Tuple, s2: Tuple) -> int:
        l1, r1 = s1
        l2, r2 = s2
        diff = 0
        for x in range(n4):
            for y in range(n4):
                if (l1[x][y], r1[y][x]) != (l2[x][y], r2[y][x]):
                    diff += 1
        return diff

    etrev4_recs = [analyze_ybe_solution(l, r, 4) for l, r in etrev4_iso]
    iso_disagree_hist: Dict[str, int] = {}
    for i in range(len(etrev4_iso)):
        for j in range(i + 1, len(etrev4_iso)):
            d = str(pair_disagreement(etrev4_iso[i], etrev4_iso[j]))
            iso_disagree_hist[d] = iso_disagree_hist.get(d, 0) + 1

    # Also check disagreement specifically among non-abelian exchange-time-reversal rivals on V_2
    nonab_iso_list = [(l, r) for (l, r), rec in zip(etrev4_iso, etrev4_recs) if rec["non_abelian"]]
    nonab_disagree_hist: Dict[str, int] = {}
    for i in range(len(nonab_iso_list)):
        for j in range(i + 1, len(nonab_iso_list)):
            d = str(pair_disagreement(nonab_iso_list[i], nonab_iso_list[j]))
            nonab_disagree_hist[d] = nonab_disagree_hist.get(d, 0) + 1

    t2 = time.monotonic()
    part1b = run_part_1b()
    t_1b = int((time.monotonic() - t2) * 1000)

    out = {
        "benchmarks": {
            "ybe_n2_total": len(ybe2),
            "ybe_n3_total": len(ybe3),
            "ybe_n4_involutive": len(inv4),
            "oeis_A290887_checked": [
                sum(1 for l, r in ybe2 if analyze_ybe_solution(l, r, 2)["involutive"]),
                sum(1 for l, r in ybe3 if analyze_ybe_solution(l, r, 3)["involutive"]),
                len(inv4),
            ],
        },
        "part_1a_ybe_symmetries": {
            "n2": summarize_ybe_list(ybe2, 2),
            "n3": summarize_ybe_list(ybe3, 3),
            "n4_involutive": summarize_ybe_list(inv4, 4),
            "ld_n2": ld2,
            "ld_n3": ld3,
        },
        "part_1b_strict_reversal_rewriting": part1b,
        "part_1c_v2_exch_trev_ybe_rivals": {
            "iso_summary": summarize_ybe_list(etrev4_iso, 4),
            "labeled_total_on_V2": len(etrev4_labeled),
            "iso_pair_disagreement_hist_out_of_16": iso_disagree_hist,
            "non_ab_iso_count": len(nonab_iso_list),
            "non_ab_pair_disagreement_hist_out_of_16": nonab_disagree_hist,
            "all_etrev4_iso_records": etrev4_recs,
        },
        "elapsed_ms_1ac": t_1ac,
        "elapsed_ms_1b": t_1b,
        "total_elapsed_ms": int((time.monotonic() - t0) * 1000),
    }

    OUT_PATH.write_text(json.dumps(out, indent=2, sort_keys=True), encoding="utf-8")
    print("BENCHMARKS:", out["benchmarks"])
    print("1A n2:", {k: v for k, v in out["part_1a_ybe_symmetries"]["n2"].items() if not k.endswith("_records")})
    print("1A n3:", {k: v for k, v in out["part_1a_ybe_symmetries"]["n3"].items() if not k.endswith("_records")})
    print("1A n4_inv:", {k: v for k, v in out["part_1a_ybe_symmetries"]["n4_involutive"].items() if not k.endswith("_records")})
    print("1A ld_n2:", {k: v for k, v in ld2.items() if not k.endswith("_examples")})
    print("1A ld_n3:", {k: v for k, v in ld3.items() if not k.endswith("_examples")})
    print(
        "1B:",
        {
            k: ({sk: sv for sk, sv in v.items() if not sk.endswith("_examples")} if isinstance(v, dict) else v)
            for k, v in part1b.items()
        },
    )
    print("1C V2 rivals:", {k: v for k, v in out["part_1c_v2_exch_trev_ybe_rivals"].items() if k != "all_etrev4_iso_records"})
    print("1C iso_summary:", {k: v for k, v in out["part_1c_v2_exch_trev_ybe_rivals"]["iso_summary"].items() if not k.endswith("_records")})
    print("ELAPSED_MS:", out["total_elapsed_ms"])


if __name__ == "__main__":
    main()
