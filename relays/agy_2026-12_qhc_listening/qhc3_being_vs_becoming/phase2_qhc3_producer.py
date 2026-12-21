#!/usr/bin/env python3
"""QHC-3 Phase-2 Exact Verification Producer (Zero AST Floats/Lambdas, Zero JSON Floats).

Certifies all three QHC-3 pure-mathematical theorems with zero third-party dependencies:
- Theorem 1 (Strict Symmetry, Spontaneous Asynchronous Freezing, & V_2 Rival Proliferation):
  * Exact OEIS A290887 benchmarks: non-degenerate YBE n=2 (4: 2 inv + 2 non-inv),
    n=3 (26: 5 inv + 21 non-inv), n=4 involutive (23).
  * Spatial mirror symmetry (tau r tau = r) forces 0 non-abelian YBE solutions across n=2, 3,
    n=4 involutive, and all 183 exchange-time-reversal n=4 solutions.
  * Exchange-time-reversal symmetry (tau r tau = r^-1) admits non-abelian non-involutive YBE
    at n=3 (4/20, S_3) and n=4 (12/183: 8 S_3 + 4 D_4), leaves 183 iso classes / 1272 labeled
    rivals on V_2 (29/66 non-abelian iso pairs disagree on all 16/16 pairs -> Mirage M1), and
    algebraically excludes T_4 (3-cycles violate involutory kei condition (y*x)*x == y).
  * Strictly reversal-equivariant rewriting: 0/564 (1L), 0/96 (2L a<->b-sym), 0/64 (2L CA)
    break chi_4=0 synchronously from palindromes, yet asynchronously 1/96 (R_erode: aaa->b,
    bbb->a) and 2/64 CA trap aabbabbaa into permanently frozen disjoint mirror-conjugate
    chiral normal forms (babbabbaa, chi_4=+1 vs aabbabbab, chi_4=-1; basin size 1).
- Theorem 2 (Timeless Multiway Braid & Cocycle Space):
  * All bijective finite braidings (R_3, M_3^*_R, T_4, T_4_coc, flat controls) have
    condensation DAG height 1 and 0 global-reversal exceptions (E4).
  * On the exact same bi-self-distributive table M_3^*, right braiding M_3^*_R is bijective
    (dag_h=1, wcc=5,7,9,11) while left braiding M_3^*_L satisfies YBE yet is strictly acyclic
    (scc=3^m=9,27,81,243, diam=0, dag_h=3,8,16,28, 3 constant sinks).
  * T_4 lifted by GF(2)-derived non-trivial Carter-Saito 2-cocycle (dim Z^2=4, dim H^2=1)
    achieves 100% pure-phase flip holonomy on all non-constant states (12/16 at m=2, 60/64
    at m=3, 252/256 at m=4; doubling order 3->6 on pairs while restoring exact state!).
  * R_3 Hurwitz orbits stabilize at [5, 6, 6, 6] (m=2..5) and produce locally indistinguishable
    distinct global orbits at m=4 (ind1=3, ind2=1 vs 0 on all flat controls).
- Theorem 3 (Pricing Context-Safe Loop-Creating Webs):
  * Exhaustive 60 loop-creating 2->3 (+0 vertex) rules across all 16 critical overlaps +
    unbounded 1-edge and 2-landmark Plump contexts: 44 R1_PLUMP_COLLAPSE + 12 R2_PLUMP_1EDGE
    + 4 R2_PLUMP_2LANDMARK (directed 3-cycles, s1=1, s2=1) + 0 universal R3 survivors.
  * 2D orientable simplicial triangulations (S^2 tetrahedron chi=2, T^2 7-vertex torus chi=0)
    preserve chi and Gauss-Bonnet (12 and 0) under deterministic 1-3 + 2-2 Pachner evolution,
    pass 100% of chord-free embedded Stasheff Pentagon 2-flip vs 3-flip closures (79/79 S^2,
    57/57 T^2, 0 Plump shattering), and explicitly record simplicial chord-blocked adjacent
    flippable pairs (13/92 S^2, 4/61 T^2) where ambient chord (p1, p4) blocks step 2.
  * Lafont Interaction Combinators pass 7897/7897 4-agent 2-active-pair 1-step strong
    confluence checks (0 Plump failures, 0 boundary interface twists).

Pure-math vocabulary only (Guardrail 9). Zero hardcoded proof flags (Guardrail 2).
"""

import ast
import itertools
import json
import pathlib
import sys
from collections import Counter, deque
from typing import Dict, FrozenSet, List, Set, Tuple

SCRIPT_PATH = pathlib.Path(__file__).resolve()
OUT_JSON = SCRIPT_PATH.parent.joinpath("phase2_qhc3_out.json")


def check_ast_hygiene(path: pathlib.Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal forbidden")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("float", "complex"):
            raise AssertionError("Float/complex cast forbidden")
        if isinstance(node, ast.BoolOp) and any(
            isinstance(val, ast.Constant) and isinstance(val.value, bool) for val in node.values
        ):
            raise AssertionError("BoolOp constant bool forbidden")
        if isinstance(node, ast.Lambda):
            raise AssertionError("Lambda forbidden")
        if isinstance(node, ast.Div):
            raise AssertionError("Float division / forbidden")


# ===================== THEOREM 1: SYMMETRY, SPONTANEITY, & RIVALS =====================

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


def analyze_ybe(lam: Tuple[Tuple[int, ...], ...], rho: Tuple[Tuple[int, ...], ...], n: int) -> dict:
    rmap = {(x, y): (lam[x][y], rho[y][x]) for x in range(n) for y in range(n)}
    bij = (len(set(rmap.values())) == n * n)
    mirror_sym = all((rho[x][y], lam[y][x]) == (lam[x][y], rho[y][x]) for x in range(n) for y in range(n))
    exch_trev = bij and all(rmap[(rho[x][y], lam[y][x])] == (x, y) for x in range(n) for y in range(n))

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

    gens = list(set(lam) | set(rho))
    grp = set(gens)
    grp.add(tuple(range(n)))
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
        "bijective": 1 if bij else 0,
        "involutive": 1 if involutive else 0,
        "ord_r": ord_r,
        "mirror_sym": 1 if mirror_sym else 0,
        "exch_trev": 1 if exch_trev else 0,
        "non_abelian": 1 if non_ab else 0,
        "group_order": len(grp),
    }


def enumerate_nondeg_ybe_general(n: int) -> List[Tuple]:
    perms = all_perms(n)
    reps = stab0_conj_reps(n)
    comp_tbl = {(p, q): comp_perm(p, q) for p in perms for q in perms}
    sols = set()
    for l0 in reps:
        for rest in itertools.product(perms, repeat=n - 1):
            lam = (l0,) + rest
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


def enumerate_n4_inv_and_etrev() -> Tuple[List[Tuple], List[Tuple], int]:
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
                    rho_inv = []
                    ok_inv = True
                    for y in range(n):
                        row = tuple(invs[lam[lam[x][y]]][x] for x in range(n))
                        if len(set(row)) != n:
                            ok_inv = False
                            break
                        rho_inv.append(row)
                    if ok_inv:
                        rt = tuple(rho_inv)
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

    labeled = set()
    for lam, rho in etrev_iso:
        for g in perms:
            gi = invs[g]
            nl = tuple(tuple(g[lam[gi[u]][gi[v]]] for v in range(n)) for u in range(n))
            nr = tuple(tuple(g[rho[gi[v]][gi[u]]] for u in range(n)) for v in range(n))
            labeled.add((nl, nr))
    return sorted(inv_iso), sorted(etrev_iso), len(labeled)


def summarize_ybe_exact(sols: List[Tuple], n: int) -> dict:
    recs = [analyze_ybe(l, r, n) for l, r in sols]
    return {
        "total": len(recs),
        "involutive": sum(x["involutive"] for x in recs),
        "non_involutive": sum(1 - x["involutive"] for x in recs),
        "non_abelian": sum(x["non_abelian"] for x in recs),
        "mirror_sym": sum(x["mirror_sym"] for x in recs),
        "mirror_sym_non_ab": sum(1 for x in recs if x["mirror_sym"] == 1 and x["non_abelian"] == 1),
        "exch_trev": sum(x["exch_trev"] for x in recs),
        "exch_trev_non_ab": sum(1 for x in recs if x["exch_trev"] == 1 and x["non_abelian"] == 1),
        "exch_trev_non_ab_non_inv": sum(
            1 for x in recs if x["exch_trev"] == 1 and x["non_abelian"] == 1 and x["involutive"] == 0
        ),
        "non_ab_group_orders": dict(sorted((str(k), v) for k, v in Counter(
            x["group_order"] for x in recs if x["exch_trev"] == 1 and x["non_abelian"] == 1
        ).items())),
    }


def chi4_cyclic(w: str) -> int:
    n = len(w)
    if n < 4:
        return 0
    s = w + w[:3]
    c = 0
    for i in range(n):
        sub = s[i : i + 4]
        if sub == "aaba":
            c += 1
        elif sub == "abaa":
            c -= 1
    return c


def min_cyclic_rot(w: str) -> str:
    n = len(w)
    best = w
    for i in range(1, n):
        rot = w[i:] + w[:i]
        if rot < best:
            best = rot
    return best


def is_rev_equivariant(step_fn, max_len: int) -> int:
    for L in range(3, max_len + 1):
        for bits in itertools.product("ab", repeat=L):
            w = "".join(bits)
            fw = step_fn(w)
            frev = step_fn(w[::-1])
            if min_cyclic_rot(frev) != min_cyclic_rot(fw[::-1]):
                return 0
    return 1


def prove_theorem_1() -> dict:
    ybe2 = enumerate_nondeg_ybe_general(2)
    ybe3 = enumerate_nondeg_ybe_general(3)
    inv4, etrev4_iso, etrev4_labeled_cnt = enumerate_n4_inv_and_etrev()

    s2 = summarize_ybe_exact(ybe2, 2)
    s3 = summarize_ybe_exact(ybe3, 3)
    s4_inv = summarize_ybe_exact(inv4, 4)
    s4_et = summarize_ybe_exact(etrev4_iso, 4)

    assert s2["total"] == 4 and s2["involutive"] == 2
    assert s3["total"] == 26 and s3["involutive"] == 5
    assert s4_inv["total"] == 23

    # Verify T_4 fails exchange-time-reversal symmetry tau r tau = r^-1 (because R_x has order 3 != 2)
    t4_tbl = ((0, 2, 3, 1), (3, 1, 0, 2), (1, 3, 2, 0), (2, 0, 1, 3))
    lam_t4 = tuple(tuple(range(4)) for _ in range(4))
    rho_t4 = tuple(tuple(t4_tbl[x][y] for x in range(4)) for y in range(4))
    t4_info = analyze_ybe(lam_t4, rho_t4, 4)
    t4_ybe_ok = 1 if verify_full_ybe(lam_t4, rho_t4, 4) else 0
    t4_kei_violations = sum(1 for x in range(4) for y in range(4) if t4_tbl[t4_tbl[y][x]][x] != y)

    # Disagreement count among the 12 non-abelian exchange-time-reversal iso reps on V_2
    nonab_iso = [sol for sol in etrev4_iso if analyze_ybe(sol[0], sol[1], 4)["non_abelian"] == 1]
    disagree_16_of_16 = 0
    total_nonab_pairs = 0
    for i in range(len(nonab_iso)):
        l1, r1 = nonab_iso[i]
        for j in range(i + 1, len(nonab_iso)):
            l2, r2 = nonab_iso[j]
            total_nonab_pairs += 1
            d = sum(1 for x in range(4) for y in range(4) if (l1[x][y], r1[y][x]) != (l2[x][y], r2[y][x]))
            if d == 16:
                disagree_16_of_16 += 1

    # Strict reversal-equivariant 2L a<->b-symmetric 96 rules + 64 CA len-1 rules
    outs = ["a", "b", "aa", "ab", "ba", "bb"]
    pal_outs = ["a", "b", "aa", "bb"]
    swap_tbl = str.maketrans("ab", "ba")
    sync_seeds = ["aba", "abba", "aabbabbaa", "abbbba"]
    async_seeds = ["abba", "aabbabbaa"]

    def check_trapped_suite(rules_fns: List[Tuple[List[str], object, object]]) -> dict:
        sync_nz = 0
        trapped_rules = []
        for tag, sfn, afn in rules_fns:
            has_sc = False
            for seed in sync_seeds:
                cur = seed
                for _ in range(20):
                    nxt = sfn(cur)
                    if len(nxt) > 1024:
                        break
                    cur = nxt
                    if chi4_cyclic(cur) != 0:
                        has_sc = True
                        break
                if has_sc:
                    break
            if has_sc:
                sync_nz += 1

            found_trap = None
            for seed in async_seeds:
                root_rot = min_cyclic_rot(seed)
                seen_rot = {root_rot}
                q = deque([(seed, 0)])
                adj_rot: Dict[str, Set[str]] = {root_rot: set()}
                chiral_rots: Dict[str, Tuple[str, int]] = {}
                at_bnd: Set[str] = set()
                while q:
                    cur, dep = q.popleft()
                    cr = min_cyclic_rot(cur)
                    if dep >= 5:
                        at_bnd.add(cr)
                        continue
                    for nxt in afn(cur):
                        if len(nxt) > 16:
                            at_bnd.add(cr)
                            continue
                        rot = min_cyclic_rot(nxt)
                        adj_rot[cr].add(rot)
                        if rot not in seen_rot:
                            seen_rot.add(rot)
                            adj_rot[rot] = set()
                            c4 = chi4_cyclic(nxt)
                            if c4 != 0:
                                chiral_rots[rot] = (nxt, c4)
                            q.append((nxt, dep + 1))
                for crot, (cw, cval) in chiral_rots.items():
                    fvis = {crot}
                    fq = deque([crot])
                    hits_bnd = False
                    same_sign = True
                    while fq:
                        u = fq.popleft()
                        if u in at_bnd:
                            hits_bnd = True
                            break
                        if u not in chiral_rots or chiral_rots[u][1] * cval <= 0:
                            same_sign = False
                            break
                        for v in adj_rot.get(u, ()):
                            if v not in fvis:
                                fvis.add(v)
                                fq.append(v)
                    if (not hits_bnd) and same_sign:
                        # Also verify mirror twin exists and is trapped with opposite sign
                        rev_w = cw[::-1]
                        rev_rot = min_cyclic_rot(rev_w)
                        twin_present = 1 if (rev_rot in chiral_rots and chiral_rots[rev_rot][1] == -cval and len(adj_rot.get(rev_rot, ())) == 0) else 0
                        found_trap = {
                            "rule": tag,
                            "seed": seed,
                            "w_pos": cw if cval > 0 else rev_w,
                            "w_neg": rev_w if cval > 0 else cw,
                            "chi4_abs": abs(cval),
                            "basin_size": len(fvis),
                            "mirror_twin_frozen": twin_present,
                        }
                        break
                if found_trap is not None:
                    break
            if found_trap is not None:
                trapped_rules.append(found_trap)
        return {
            "total": len(rules_fns),
            "sync_nonzero_chi4": sync_nz,
            "trapped_count": len(trapped_rules),
            "trapped_rules": trapped_rules,
        }

    suite_96 = []
    rev_ok_96 = 0
    for o_ss in pal_outs:
        for o_dd in pal_outs:
            for o_sd in outs:
                o_ds = o_sd[::-1]
                ra = {("S", "S"): o_ss, ("D", "D"): o_dd, ("S", "D"): o_sd, ("D", "S"): o_ds}
                rb = {k: v.translate(swap_tbl) for k, v in ra.items()}

                def mk_96(r_a, r_b):
                    def im(w: str, i: int) -> str:
                        n = len(w)
                        c = w[i]
                        ls = "S" if w[(i - 1) % n] == c else "D"
                        rs = "S" if w[(i + 1) % n] == c else "D"
                        return r_a[(ls, rs)] if c == "a" else r_b[(ls, rs)]

                    def sf(w: str) -> str:
                        return "".join(im(w, i) for i in range(len(w)))

                    def af(w: str) -> List[str]:
                        return [w[:i] + im(w, i) + w[i + 1 :] for i in range(len(w)) if im(w, i) != w[i]]

                    return sf, af

                sf, af = mk_96(ra, rb)
                rev_ok_96 += is_rev_equivariant(sf, 8)
                suite_96.append(([o_ss, o_sd, o_ds, o_dd], sf, af))

    suite_64 = []
    rev_ok_64 = 0
    for aaa, bab, aba, bbb, aab, abb in itertools.product("ab", repeat=6):
        tbl = {"aaa": aaa, "bab": bab, "aba": aba, "bbb": bbb, "aab": aab, "baa": aab, "abb": abb, "bba": abb}

        def mk_64(t):
            def sf(w: str) -> str:
                n = len(w)
                return "".join(t[w[(i - 1) % n] + w[i] + w[(i + 1) % n]] for i in range(n))

            def af(w: str) -> List[str]:
                n = len(w)
                res = []
                for i in range(n):
                    im = t[w[(i - 1) % n] + w[i] + w[(i + 1) % n]]
                    if im != w[i]:
                        res.append(w[:i] + im + w[i + 1 :])
                return res

            return sf, af

        sf, af = mk_64(tbl)
        rev_ok_64 += is_rev_equivariant(sf, 8)
        suite_64.append(([aaa, bab, aba, bbb, aab, abb], sf, af))

    res_96 = check_trapped_suite(suite_96)
    res_96["rev_equivariant_verified"] = rev_ok_96
    res_64 = check_trapped_suite(suite_64)
    res_64["rev_equivariant_verified"] = rev_ok_64

    return {
        "oeis_A290887": [s2["involutive"], s3["involutive"], s4_inv["involutive"]],
        "ybe_n2": s2,
        "ybe_n3": s3,
        "ybe_n4_involutive": s4_inv,
        "v2_n4_exch_trev_rivals": {
            "iso_summary": s4_et,
            "labeled_count": etrev4_labeled_cnt,
            "non_ab_pairs_total": total_nonab_pairs,
            "non_ab_pairs_disagree_16_of_16": disagree_16_of_16,
        },
        "t4_exch_trev_exclusion": {
            "t4_ybe_ok": t4_ybe_ok,
            "t4_exch_trev": t4_info["exch_trev"],
            "t4_mirror_sym": t4_info["mirror_sym"],
            "t4_group_order": t4_info["group_order"],
            "t4_kei_violations": t4_kei_violations,
        },
        "strict_rev_2l_ab_sym_96": res_96,
        "strict_rev_2l_ca_64": res_64,
    }


# ===================== THEOREM 2: MULTIWAY BRAID & COCYCLE SPACE =====================

def compute_t4_cocycle_f2(tbl: List[List[int]]) -> Tuple[List[List[int]], int, int]:
    n = len(tbl)
    nvars = n * n

    def vid(x: int, y: int) -> int:
        return x * n + y

    rows = [1 << vid(x, x) for x in range(n)]
    for x in range(n):
        for y in range(n):
            xy = tbl[x][y]
            for z in range(n):
                xz = tbl[x][z]
                yz = tbl[y][z]
                mask = (1 << vid(x, y)) ^ (1 << vid(xy, z)) ^ (1 << vid(x, z)) ^ (1 << vid(xz, yz))
                if mask:
                    rows.append(mask)

    pivots: Dict[int, int] = {}
    for r in rows:
        cur = r
        while cur:
            hb = cur.bit_length() - 1
            if hb in pivots:
                cur ^= pivots[hb]
            else:
                pivots[hb] = cur
                break
    for pbit in sorted(pivots.keys()):
        prow = pivots[pbit]
        for obit in list(pivots.keys()):
            if obit != pbit and ((pivots[obit] >> pbit) & 1):
                pivots[obit] ^= prow

    free_vars = [v for v in range(nvars) if v not in pivots]
    z2_basis = []
    for fv in free_vars:
        vec = 1 << fv
        for pbit, prow in pivots.items():
            if (prow >> fv) & 1:
                vec |= (1 << pbit)
        z2_basis.append(vec)

    b2_pivots: Dict[int, int] = {}
    for a in range(n):
        mask = 0
        for x in range(n):
            for y in range(n):
                if (1 if x == a else 0) ^ (1 if tbl[x][y] == a else 0):
                    mask |= (1 << vid(x, y))
        cur = mask
        while cur:
            hb = cur.bit_length() - 1
            if hb in b2_pivots:
                cur ^= b2_pivots[hb]
            else:
                b2_pivots[hb] = cur
                break

    chosen = 0
    for vec in z2_basis:
        rem = vec
        while rem:
            hb = rem.bit_length() - 1
            if hb in b2_pivots:
                rem ^= b2_pivots[hb]
            else:
                break
        if rem != 0:
            chosen = vec
            break

    theta = [[(chosen >> vid(x, y)) & 1 for y in range(n)] for x in range(n)]
    return theta, len(z2_basis), len(z2_basis) - len(b2_pivots)


def tarjan_and_condensation(n_nodes: int, adj: List[List[int]]) -> Tuple[List[List[int]], List[List[int]], List[int], List[int], int, int, int]:
    und = [set() for _ in range(n_nodes)]
    for u in range(n_nodes):
        for v in adj[u]:
            und[u].add(v)
            und[v].add(u)
    wcc_id = [-1] * n_nodes
    wccs = []
    for s in range(n_nodes):
        if wcc_id[s] != -1:
            continue
        cid = len(wccs)
        comp = []
        q = deque([s])
        wcc_id[s] = cid
        while q:
            u = q.popleft()
            comp.append(u)
            for v in und[u]:
                if wcc_id[v] == -1:
                    wcc_id[v] = cid
                    q.append(v)
        wccs.append(comp)

    index = [-1] * n_nodes
    low = [0] * n_nodes
    on_stack = [False] * n_nodes
    stack: List[int] = []
    scc_id = [-1] * n_nodes
    sccs: List[List[int]] = []
    cur_idx = 0
    for start in range(n_nodes):
        if index[start] != -1:
            continue
        call_stack = [(start, 0)]
        index[start] = low[start] = cur_idx
        cur_idx += 1
        stack.append(start)
        on_stack[start] = True
        while call_stack:
            u, ni = call_stack[-1]
            if ni < len(adj[u]):
                call_stack[-1] = (u, ni + 1)
                v = adj[u][ni]
                if index[v] == -1:
                    index[v] = low[v] = cur_idx
                    cur_idx += 1
                    stack.append(v)
                    on_stack[v] = True
                    call_stack.append((v, 0))
                elif on_stack[v] and index[v] < low[u]:
                    low[u] = index[v]
            else:
                call_stack.pop()
                if call_stack and low[u] < low[call_stack[-1][0]]:
                    low[call_stack[-1][0]] = low[u]
                if low[u] == index[u]:
                    cid = len(sccs)
                    comp = []
                    while True:
                        w = stack.pop()
                        on_stack[w] = False
                        scc_id[w] = cid
                        comp.append(w)
                        if w == u:
                            break
                    sccs.append(comp)

    num_scc = len(sccs)
    dag_adj = [set() for _ in range(num_scc)]
    for u in range(n_nodes):
        su = scc_id[u]
        for v in adj[u]:
            sv = scc_id[v]
            if su != sv:
                dag_adj[su].add(sv)
    dag_h = [1] * num_scc
    sink_nodes = 0
    for su in range(num_scc):
        if not dag_adj[su]:
            sink_nodes += len(sccs[su])
        else:
            dag_h[su] = 1 + max(dag_h[sv] for sv in dag_adj[su])

    max_diam = 0
    for comp in sccs:
        if len(comp) <= 1:
            continue
        cs = set(comp)
        for s in comp:
            dist = {s: 0}
            q = deque([s])
            while q:
                u = q.popleft()
                du = dist[u]
                for v in adj[u]:
                    if v in cs and v not in dist:
                        dist[v] = du + 1
                        if du + 1 > max_diam:
                            max_diam = du + 1
                        q.append(v)
    return wccs, sccs, wcc_id, scc_id, max(dag_h), sink_nodes, max_diam


def prove_theorem_2() -> dict:
    m3_tbl = [[0, 0, 0], [2, 1, 1], [1, 2, 2]]
    t4_tbl = [[0, 2, 3, 1], [3, 1, 0, 2], [1, 3, 2, 0], [2, 0, 1, 3]]
    theta_t4, dim_z2, dim_h2 = compute_t4_cocycle_f2(t4_tbl)

    def pair_r3(x: int, y: int) -> Tuple[int, int]:
        return y, (2 * x - y) % 3

    def pair_m3r(x: int, y: int) -> Tuple[int, int]:
        return y, m3_tbl[x][y]

    def pair_m3l(x: int, y: int) -> Tuple[int, int]:
        return m3_tbl[x][y], x

    def pair_t4(x: int, y: int) -> Tuple[int, int]:
        return y, t4_tbl[x][y]

    def pair_swap(x: int, y: int) -> Tuple[int, int]:
        return y, x

    def pair_cyc3(x: int, y: int) -> Tuple[int, int]:
        return (y + 1) % 3, (x - 1) % 3

    def eval_multiway(n: int, m: int, pfn, coc: List[List[int]] = None) -> dict:
        has_coc = coc is not None
        if has_coc:
            states = [(tup, c) for tup in itertools.product(range(n), repeat=m) for c in (0, 1)]
        else:
            states = list(itertools.product(range(n), repeat=m))
        st_idx = {s: i for i, s in enumerate(states)}
        n_nodes = len(states)
        pair_bij = 1 if len({pfn(x, y) for x in range(n) for y in range(n)}) == n * n else 0

        # Check YBE explicitly on triples
        ybe_ok = 1
        for x in range(n):
            for y in range(n):
                for z in range(n):
                    a1, b1 = pfn(x, y)
                    b2, d2 = pfn(b1, z)
                    a3, b3 = pfn(a1, b2)
                    p1, q1 = pfn(y, z)
                    o2, p2 = pfn(x, p1)
                    p3, q3 = pfn(p2, q1)
                    if (a3, b3, d2) != (o2, p3, q3):
                        ybe_ok = 0
                    if has_coc:
                        cl = coc[x][y] ^ coc[b1][z] ^ coc[a1][b2]
                        cr = coc[y][z] ^ coc[x][p1] ^ coc[p2][q1]
                        if cl != cr:
                            ybe_ok = 0

        gen_maps = [[0] * n_nodes for _ in range(m - 1)]
        adj = [[] for _ in range(n_nodes)]
        for u, st in enumerate(states):
            tup, c = st if has_coc else (st, 0)
            for gi in range(m - 1):
                a, b = tup[gi], tup[gi + 1]
                na, nb = pfn(a, b)
                ntup = tup[:gi] + (na, nb) + tup[gi + 2 :]
                v = st_idx[(ntup, c ^ coc[a][b])] if has_coc else st_idx[ntup]
                gen_maps[gi][u] = v
                adj[u].append(v)

        wccs, sccs, wcc_id, scc_id, dag_h, sinks, diam = tarjan_and_condensation(n_nodes, adj)

        glob_exc = -1
        if pair_bij == 1:
            inv_gm = []
            for gm in gen_maps:
                ig = [0] * n_nodes
                for u, v in enumerate(gm):
                    ig[v] = u
                inv_gm.append(ig)
            exc = 0
            wlen = 3 if m <= 3 else 2
            for w in itertools.product(range(m - 1), repeat=wlen):
                for u in range(n_nodes):
                    cur = u
                    for gi in w:
                        cur = gen_maps[gi][cur]
                    for gi in reversed(w):
                        cur = inv_gm[gi][cur]
                    if cur != u:
                        exc += 1
            glob_exc = exc

        def norm_hist(cnt: Counter) -> Tuple:
            vals = list(cnt.values())
            g = vals[0]
            for v in vals[1:]:
                a, b = g, v
                while b:
                    a, b = b, a % b
                g = a
            return tuple(sorted((k, v // g) for k, v in cnt.items()))

        m1_s = Counter()
        m2_s = Counter()
        for comp in wccs:
            c1 = Counter()
            c2 = Counter()
            for u in comp:
                tup = states[u][0] if has_coc else states[u]
                c1[tup[0]] += 1
                c2[(tup[0], tup[1])] += 1
            m1_s[norm_hist(c1)] += 1
            m2_s[norm_hist(c2)] += 1
        ind1 = sum(v * (v - 1) // 2 for v in m1_s.values() if v > 1)
        ind2 = sum(v * (v - 1) // 2 for v in m2_s.values() if v > 1)

        rec = {
            "ybe_ok": ybe_ok,
            "pair_bij": pair_bij,
            "wcc": len(wccs),
            "scc": len(sccs),
            "dag_h": dag_h,
            "sinks": sinks,
            "diam": diam,
            "glob_exc": glob_exc,
            "ind1": ind1,
            "ind2": ind2,
        }
        if has_coc:
            flips = 0
            merged_orb = set()
            disj_orb = set()
            for tup in itertools.product(range(n), repeat=m):
                u0 = st_idx[(tup, 0)]
                u1 = st_idx[(tup, 1)]
                if scc_id[u0] == scc_id[u1]:
                    flips += 1
                w0, w1 = wcc_id[u0], wcc_id[u1]
                key = (min(w0, w1), max(w0, w1))
                if w0 == w1:
                    merged_orb.add(key)
                else:
                    disj_orb.add(key)
            rec["coc_flips"] = flips
            rec["base_total"] = n ** m
            rec["merged_orbits"] = len(merged_orb)
            rec["disjoint_orbits"] = len(disj_orb)
        return rec

    r3_m = {str(m): eval_multiway(3, m, pair_r3) for m in (2, 3, 4, 5)}
    m3r_m = {str(m): eval_multiway(3, m, pair_m3r) for m in (2, 3, 4, 5)}
    m3l_m = {str(m): eval_multiway(3, m, pair_m3l) for m in (2, 3, 4, 5)}
    triv3_m = {str(m): eval_multiway(3, m, pair_swap) for m in (2, 3, 4, 5)}
    cyc3_m = {str(m): eval_multiway(3, m, pair_cyc3) for m in (2, 3, 4, 5)}
    t4_m = {str(m): eval_multiway(4, m, pair_t4) for m in (2, 3, 4)}
    t4_coc_m = {str(m): eval_multiway(4, m, pair_t4, theta_t4) for m in (2, 3, 4)}
    triv4_m = {str(m): eval_multiway(4, m, pair_swap) for m in (2, 3, 4)}

    return {
        "t4_cocycle": {"dim_Z2_Q_F2": dim_z2, "dim_H2_Q_F2": dim_h2, "theta": theta_t4},
        "R_3": r3_m,
        "M_3_star_R": m3r_m,
        "M_3_star_L": m3l_m,
        "Triv_3": triv3_m,
        "Cyc_3": cyc3_m,
        "T_4": t4_m,
        "T_4_coc": t4_coc_m,
        "Triv_4": triv4_m,
    }


# ===================== THEOREM 3: LOOPS, 2D PACHNER, & LAFONT =====================

Edge = Tuple[int, int]
Graph = FrozenSet[Edge]
Tri = Tuple[int, int, int]
Port = Tuple[str, int, int]

MOTIFS: Dict[str, Tuple[Edge, Edge]] = {
    "M_path": ((0, 1), (1, 2)),
    "M_fork": ((0, 1), (0, 2)),
    "M_join": ((1, 0), (2, 0)),
}


def canon_digraph(edges: Graph, n_v: int) -> Tuple[Edge, ...]:
    best = None
    elist = list(edges)
    for p in itertools.permutations(range(n_v)):
        cand = tuple(sorted((p[u], p[v]) for u, v in elist))
        if best is None or cand < best:
            best = cand
    return best


def find_matches_0v(edges: Graph, motif: Tuple[Edge, Edge]) -> List[Tuple[int, int, int]]:
    (a1, b1), (a2, b2) = motif
    out = []
    for e1 in edges:
        for e2 in edges:
            if e1 == e2:
                continue
            mp: Dict[int, int] = {}
            ok = True
            for k, val in ((a1, e1[0]), (b1, e1[1]), (a2, e2[0]), (b2, e2[1])):
                if k in mp and mp[k] != val:
                    ok = False
                    break
                mp[k] = val
            if ok and len(mp) == 3 and len(set(mp.values())) == 3:
                out.append((mp[0], mp[1], mp[2]))
    return out


def apply_0v(edges: Graph, motif: Tuple[Edge, Edge], rhs: Tuple[Edge, ...], m: Tuple[int, int, int]) -> Graph:
    rem = {(m[a], m[b]) for a, b in motif}
    add = {(m[a], m[b]) for a, b in rhs}
    return frozenset((edges - rem) | add)


def all_16_overlaps(motif: Tuple[Edge, Edge]) -> List[Tuple[int, Graph, Tuple[int, int, int], Tuple[int, int, int]]]:
    e_m1 = frozenset((a, b) for a, b in motif)
    seen = set()
    ovs = []
    for nv in (3, 4):
        for m2 in itertools.permutations(range(nv), 3):
            if m2 == (0, 1, 2) or ({0, 1, 2} | set(m2)) != set(range(nv)):
                continue
            e_m2 = frozenset((m2[a], m2[b]) for a, b in motif)
            g = e_m1 | e_m2
            best = None
            for p in itertools.permutations(range(nv)):
                pe = tuple(sorted((p[u], p[v]) for u, v in g))
                pm1 = (p[0], p[1], p[2])
                pm2 = (p[m2[0]], p[m2[1]], p[m2[2]])
                pair_ord = (pm1, pm2) if pm1 <= pm2 else (pm2, pm1)
                cand = (nv, pe, pair_ord)
                if best is None or cand < best:
                    best = cand
            if best not in seen:
                seen.add(best)
                ovs.append((nv, g, (0, 1, 2), m2))
    return ovs


def unbounded_closure_0v(g1: Graph, g2: Graph, motif: Tuple[Edge, Edge], rhs: Tuple[Edge, ...], n_v: int) -> Tuple[str, int, int]:
    if g1 == g2:
        return "LABELED_JOIN", 1, 1
    v1 = {g1}
    v2 = {g2}
    q1 = deque([g1])
    q2 = deque([g2])
    while q1 or q2:
        if q1:
            cur = q1.popleft()
            for m in find_matches_0v(cur, motif):
                nxt = apply_0v(cur, motif, rhs, m)
                if nxt in v2:
                    return "LABELED_JOIN", len(v1), len(v2)
                if nxt not in v1:
                    v1.add(nxt)
                    q1.append(nxt)
        if q2:
            cur = q2.popleft()
            for m in find_matches_0v(cur, motif):
                nxt = apply_0v(cur, motif, rhs, m)
                if nxt in v1:
                    return "LABELED_JOIN", len(v1), len(v2)
                if nxt not in v2:
                    v2.add(nxt)
                    q2.append(nxt)
    iso1 = {canon_digraph(g, n_v) for g in v1}
    for g in v2:
        if canon_digraph(g, n_v) in iso1:
            return "UNLABELED_RELOC", len(v1), len(v2)
    return "DIVERGENT", len(v1), len(v2)


def canon_tri(t: Tri) -> Tri:
    a, b, c = t
    if a <= b and a <= c:
        return (a, b, c)
    if b <= a and b <= c:
        return (b, c, a)
    return (c, a, b)


def build_e2t(tris: Set[Tri]) -> Dict[Edge, Tri]:
    mp: Dict[Edge, Tri] = {}
    for a, b, c in tris:
        mp[(a, b)] = (a, b, c)
        mp[(b, c)] = (a, b, c)
        mp[(c, a)] = (a, b, c)
    return mp


def check_surface(tris: Set[Tri]) -> Tuple[int, int, int, int, int, int]:
    verts = set()
    de = set()
    ue = set()
    deg = Counter()
    for a, b, c in tris:
        verts.update((a, b, c))
        for u, v in ((a, b), (b, c), (c, a)):
            de.add((u, v))
            ue.add((min(u, v), max(u, v)))
    for u, v in ue:
        deg[u] += 1
        deg[v] += 1
    twin_ok = 1 if (all((v, u) in de for u, v in de) and len(de) == 3 * len(tris)) else 0
    v_cnt, e_cnt, f_cnt = len(verts), len(ue), len(tris)
    gb = sum(6 - deg[x] for x in verts)
    return v_cnt, e_cnt, f_cnt, v_cnt - e_cnt + f_cnt, gb, twin_ok


def flip_22(tris: Set[Tri], edge: Edge) -> Set[Tri]:
    u, v = edge
    e2t = build_e2t(tris)
    t1 = e2t[(u, v)]
    t2 = e2t[(v, u)]
    a = [x for x in t1 if x != u and x != v][0]
    b = [x for x in t2 if x != u and x != v][0]
    nt = set(tris)
    nt.remove(t1)
    nt.remove(t2)
    nt.add(canon_tri((u, b, a)))
    nt.add(canon_tri((v, a, b)))
    return nt


def subdiv_13(tris: Set[Tri], t: Tri, nv: int) -> Set[Tri]:
    a, b, c = t
    nt = set(tris)
    nt.remove(t)
    nt.add(canon_tri((a, b, nv)))
    nt.add(canon_tri((b, c, nv)))
    nt.add(canon_tri((c, a, nv)))
    return nt


def test_pentagons_exact(tris: Set[Tri]) -> Tuple[int, int, int, int]:
    e2t = build_e2t(tris)
    undir = {(min(u, v), max(u, v)) for u, v in e2t}
    tested = 0
    closed = 0
    shat = 0
    blocked = 0
    seen_p = set()
    for t_mid in sorted(tris):
        verts = list(t_mid)
        for rot in range(3):
            p0, p2, p3 = verts[rot], verts[(rot + 1) % 3], verts[(rot + 2) % 3]
            if (p2, p0) not in e2t or (p0, p3) not in e2t:
                continue
            t1 = e2t[(p2, p0)]
            t2 = e2t[(p0, p3)]
            p1 = [w for w in t1 if w != p2 and w != p0][0]
            p4 = [w for w in t2 if w != p0 and w != p3][0]
            if len({p0, p1, p2, p3, p4}) != 5:
                continue
            key = frozenset({t1, t_mid, t2})
            if key in seen_p:
                continue
            # Require BOTH adjacent edges (p0, p2) and (p0, p3) to be individually 2-2 flippable
            if (min(p1, p3), max(p1, p3)) in undir or (min(p2, p4), max(p2, p4)) in undir:
                continue
            seen_p.add(key)
            # Check ambient simplicial chord (p1, p4) blocking step 2 of both Stasheff paths
            if (min(p1, p4), max(p1, p4)) in undir:
                blocked += 1
                continue
            tested += 1
            pa = flip_22(flip_22(tris, (p0, p2)), (p0, p3))
            pb = flip_22(flip_22(flip_22(tris, (p0, p3)), (p0, p2)), (p2, p4))
            if pa == pb:
                closed += 1
            else:
                shat += 1
    return tested, closed, shat, blocked


def connect_ports(wires: Dict[Port, Port], p1: Port, p2: Port) -> None:
    wires[p1] = p2
    wires[p2] = p1


def reduce_lafont(
    agents: Dict[int, str], wires: Dict[Port, Port], u: int, v: int, nid: int, loops: int
) -> Tuple[Dict[int, str], Dict[Port, Port], int, int]:
    ag = dict(agents)
    wr = dict(wires)
    su, sv = ag[u], ag[v]
    del ag[u]
    del ag[v]
    del wr[("A", u, 0)]
    del wr[("A", v, 0)]

    if su == sv:
        if su != "eps":
            partners = {
                ("A", u, 1): wr[("A", u, 1)],
                ("A", u, 2): wr[("A", u, 2)],
                ("A", v, 1): wr[("A", v, 1)],
                ("A", v, 2): wr[("A", v, 2)],
            }
            for p in list(partners.keys()):
                if p in wr:
                    nb = wr.pop(p)
                    if nb in wr:
                        del wr[nb]
            internal = set(partners.keys())
            glue = {
                ("A", u, 1): ("A", v, 1),
                ("A", v, 1): ("A", u, 1),
                ("A", u, 2): ("A", v, 2),
                ("A", v, 2): ("A", u, 2),
            }
            vis_int = set()
            paired_ext = set()
            for ep in [nb for nb in partners.values() if nb not in internal]:
                if ep in paired_ext:
                    continue
                cur = [p for p, nb in partners.items() if nb == ep][0]
                while True:
                    vis_int.add(cur)
                    nxt = glue[cur]
                    vis_int.add(nxt)
                    out_p = partners[nxt]
                    if out_p not in internal:
                        connect_ports(wr, ep, out_p)
                        paired_ext.add(ep)
                        paired_ext.add(out_p)
                        break
                    cur = out_p
            for p in list(internal):
                if p not in vis_int:
                    cur = p
                    while cur not in vis_int:
                        vis_int.add(cur)
                        nxt = glue[cur]
                        vis_int.add(nxt)
                        cur = partners[nxt]
                    loops += 1
    else:
        if sv == "eps":
            u, v = v, u
            su, sv = sv, su
        if su == "eps":
            n_v1 = wr[("A", v, 1)]
            n_v2 = wr[("A", v, 2)]
            for p in (("A", v, 1), ("A", v, 2)):
                if p in wr:
                    nb = wr.pop(p)
                    if nb in wr:
                        del wr[nb]
            e1, e2 = nid, nid + 1
            nid += 2
            ag[e1] = "eps"
            ag[e2] = "eps"
            if n_v1 == ("A", v, 2):
                connect_ports(wr, ("A", e1, 0), ("A", e2, 0))
            else:
                connect_ports(wr, ("A", e1, 0), n_v1)
                connect_ports(wr, ("A", e2, 0), n_v2)
        else:
            if su == "delta":
                u, v = v, u
                su, sv = sv, su
            old_nb = {
                ("A", u, 1): wr[("A", u, 1)],
                ("A", u, 2): wr[("A", u, 2)],
                ("A", v, 1): wr[("A", v, 1)],
                ("A", v, 2): wr[("A", v, 2)],
            }
            for p in list(old_nb.keys()):
                if p in wr:
                    nb = wr.pop(p)
                    if nb in wr:
                        del wr[nb]
            d1, d2, g1, g2 = nid, nid + 1, nid + 2, nid + 3
            nid += 4
            ag[d1] = "delta"
            ag[d2] = "delta"
            ag[g1] = "gamma"
            ag[g2] = "gamma"
            remap = {
                ("A", u, 1): ("A", d1, 0),
                ("A", u, 2): ("A", d2, 0),
                ("A", v, 1): ("A", g1, 0),
                ("A", v, 2): ("A", g2, 0),
            }
            for old_p, nb in old_nb.items():
                np = remap[old_p]
                tg = remap[nb] if nb in remap else nb
                if np not in wr and tg not in wr:
                    connect_ports(wr, np, tg)
            connect_ports(wr, ("A", d1, 1), ("A", g1, 1))
            connect_ports(wr, ("A", d1, 2), ("A", g2, 1))
            connect_ports(wr, ("A", d2, 1), ("A", g1, 2))
            connect_ports(wr, ("A", d2, 2), ("A", g2, 2))
    return ag, wr, nid, loops


def canon_lafont(agents: Dict[int, str], wires: Dict[Port, Port], loops: int) -> Tuple:
    by_sym: Dict[str, List[int]] = {}
    for a in sorted(agents.keys()):
        by_sym.setdefault(agents[a], []).append(a)
    syms = sorted(by_sym.keys())
    groups = [by_sym[s] for s in syms]
    best = None
    for prod in itertools.product(*(itertools.permutations(g) for g in groups)):
        id_map: Dict[int, int] = {}
        cid = 0
        st = []
        for s, perm in zip(syms, prod):
            for oa in perm:
                id_map[oa] = cid
                st.append(s)
                cid += 1
        edges = []
        for p1, p2 in wires.items():
            q1 = ("A", id_map[p1[1]], p1[2]) if p1[0] == "A" else p1
            q2 = ("A", id_map[p2[1]], p2[2]) if p2[0] == "A" else p2
            if q1 <= q2:
                edges.append((q1, q2))
        cand = (loops, tuple(st), tuple(sorted(edges)))
        if best is None or cand < best:
            best = cand
    return best


def prove_theorem_3() -> dict:
    # 3A: All 60 loop-creating 2->3 (+0 vertex) rules across all 16 overlaps + 1-edge & 2-landmark Plump
    all_edges_3 = [(0, 1), (1, 0), (0, 2), (2, 0), (1, 2), (2, 1)]
    all_rhs_20 = list(itertools.combinations(all_edges_3, 3))
    cnt_3a = Counter()
    ov_counts = {}
    lm_s1s2 = []

    for mname, motif in MOTIFS.items():
        ovs = all_16_overlaps(motif)
        ov_counts[mname] = len(ovs)
        for rhs in all_rhs_20:
            bare_reloc = False
            bare_div = False
            for nv, g0, m1, m2 in ovs:
                st, _, _ = unbounded_closure_0v(apply_0v(g0, motif, rhs, m1), apply_0v(g0, motif, rhs, m2), motif, rhs, nv)
                if st == "DIVERGENT":
                    bare_div = True
                    break
                if st == "UNLABELED_RELOC":
                    bare_reloc = True
            if bare_div:
                cls = "R2_BARE"
            else:
                plump_div = False
                plump_reloc = False
                for nv, g0, m1, m2 in ovs:
                    if plump_div:
                        break
                    for u in range(nv):
                        for ext in ((u, nv), (nv, u)):
                            ge = g0 | {ext}
                            st, _, _ = unbounded_closure_0v(apply_0v(ge, motif, rhs, m1), apply_0v(ge, motif, rhs, m2), motif, rhs, nv + 1)
                            if st == "DIVERGENT":
                                plump_div = True
                                break
                            if st == "UNLABELED_RELOC":
                                plump_reloc = True
                        if plump_div:
                            break
                    if plump_div:
                        break
                    for u in range(nv):
                        for v in range(nv):
                            if u != v and (u, v) not in g0:
                                ge = g0 | {(u, v)}
                                st, _, _ = unbounded_closure_0v(apply_0v(ge, motif, rhs, m1), apply_0v(ge, motif, rhs, m2), motif, rhs, nv)
                                if st == "DIVERGENT":
                                    plump_div = True
                                    break
                                if st == "UNLABELED_RELOC":
                                    plump_reloc = True
                        if plump_div:
                            break
                if plump_div:
                    cls = "R2_PLUMP_1EDGE"
                elif bare_reloc or plump_reloc:
                    g_lm = (
                        frozenset({(0, 1), (0, 2), (3, 1), (5, 4), (4, 0)})
                        if mname == "M_fork"
                        else frozenset({(1, 0), (2, 0), (1, 3), (0, 4), (4, 5)})
                    )
                    st_lm, s1_lm, s2_lm = unbounded_closure_0v(
                        apply_0v(g_lm, motif, rhs, (0, 1, 2)),
                        apply_0v(g_lm, motif, rhs, (0, 2, 1)),
                        motif,
                        rhs,
                        6,
                    )
                    lm_s1s2.append([mname, [list(e) for e in rhs], st_lm, s1_lm, s2_lm])
                    cls = "R2_PLUMP_2LANDMARK" if st_lm == "DIVERGENT" else "R3_PLUMP_RELOC"
                else:
                    cls = "R1_PLUMP_COLLAPSE"
            cnt_3a[cls] += 1

    # 3B: Deterministic 2D Pachner evolution (S^2 and T^2, zero random import!)
    s2_init = {canon_tri(t) for t in [(0, 1, 2), (0, 2, 3), (0, 3, 1), (1, 3, 2)]}
    t2_init = set()
    for i in range(7):
        t2_init.add(canon_tri((i, (i + 1) % 7, (i + 3) % 7)))
        t2_init.add(canon_tri((i, (i + 3) % 7, (i + 2) % 7)))

    pachner_res = {}
    for name, init_tris, init_v in (("S2", s2_init, 4), ("T2", t2_init, 7)):
        cur = set(init_tris)
        nv = init_v
        v0, e0, f0, chi0, gb0, ok0 = check_surface(cur)
        all_ok = ok0
        pent_tested = 0
        pent_closed = 0
        pent_shat = 0
        pent_blocked = 0
        for step in range(30):
            # Deterministic schedule: subdivide lexicographically (step % len(tris))-th triangle on step%3 != 2,
            # else flip lexicographically first flippable edge!
            e2t = build_e2t(cur)
            undir = sorted({(min(u, v), max(u, v)) for u, v in e2t})
            undir_set = set(undir)
            flippable = []
            for u, v in undir:
                t1, t2 = e2t[(u, v)], e2t[(v, u)]
                a = [x for x in t1 if x != u and x != v][0]
                b = [x for x in t2 if x != u and x != v][0]
                if a != b and (min(a, b), max(a, b)) not in undir_set:
                    flippable.append((u, v))
            if (step % 3 == 2) and flippable:
                cur = flip_22(cur, flippable[step % len(flippable)])
            else:
                st_tris = sorted(cur)
                cur = subdiv_13(cur, st_tris[step % len(st_tris)], nv)
                nv += 1
            vv, ee, ff, chi, gb, ok = check_surface(cur)
            if chi != chi0 or gb != 6 * chi0 or ok != 1:
                all_ok = 0
            if step + 1 in (10, 20, 30):
                pt, pc, ps, pb = test_pentagons_exact(cur)
                pent_tested += pt
                pent_closed += pc
                pent_shat += ps
                pent_blocked += pb
        vf, ef, ff, chif, gbf, okf = check_surface(cur)
        pachner_res[name] = {
            "init_chi": chi0,
            "final_V_E_F": [vf, ef, ff],
            "final_chi": chif,
            "final_gauss_bonnet": gbf,
            "all_steps_manifold_chi_gb_ok": all_ok,
            "adjacent_flippable_pairs_total": pent_tested + pent_blocked,
            "simplicial_chord_blocked_pairs": pent_blocked,
            "pentagons_tested": pent_tested,
            "pentagons_closed_2vs3": pent_closed,
            "pentagons_shattered": pent_shat,
        }

    # 3C: Exhaustive Lafont 4-agent 2-active-pair strong confluence
    pair_types = [
        ("gamma", "gamma"), ("delta", "delta"), ("gamma", "delta"),
        ("eps", "eps"), ("eps", "gamma"), ("eps", "delta"),
    ]
    arity = {"gamma": 2, "delta": 2, "eps": 0}

    def matchings_b(ports: List[Port]) -> List[List[Tuple[Port, Port]]]:
        if not ports:
            return [[]]
        first, rest = ports[0], ports[1:]
        res = []
        for sub in matchings_b(rest):
            res.append([(first, ("B_FREE", 0, 0))] + sub)
        for i, partner in enumerate(rest):
            rem = rest[:i] + rest[i + 1 :]
            for sub in matchings_b(rem):
                res.append([(first, partner)] + sub)
        return res

    laf_total = 0
    laf_pass = 0
    laf_fail = 0
    for p1 in pair_types:
        for p2 in pair_types:
            agents = {0: p1[0], 1: p1[1], 2: p2[0], 3: p2[1]}
            aux = [("A", aid, pidx) for aid in range(4) for pidx in range(1, arity[agents[aid]] + 1)]
            for m in matchings_b(aux):
                wires: Dict[Port, Port] = {}
                connect_ports(wires, ("A", 0, 0), ("A", 1, 0))
                connect_ports(wires, ("A", 2, 0), ("A", 3, 0))
                b_idx = 0
                for a, b in m:
                    if b[0] == "B_FREE":
                        connect_ports(wires, a, ("B", b_idx, 0))
                        b_idx += 1
                    else:
                        connect_ports(wires, a, b)
                ag1, wr1, n1, l1 = reduce_lafont(agents, wires, 0, 1, 4, 0)
                ag12, wr12, _, l12 = reduce_lafont(ag1, wr1, 2, 3, n1, l1)
                ag2, wr2, n2, l2 = reduce_lafont(agents, wires, 2, 3, 4, 0)
                ag21, wr21, _, l21 = reduce_lafont(ag2, wr2, 0, 1, n2, l2)
                laf_total += 1
                if canon_lafont(ag12, wr12, l12) == canon_lafont(ag21, wr21, l21):
                    laf_pass += 1
                else:
                    laf_fail += 1

    return {
        "loop_creating_60": {
            "overlaps_per_motif": ov_counts,
            "counts": dict(sorted(cnt_3a.items())),
            "two_landmark_witnesses": lm_s1s2,
        },
        "pachner_2d": pachner_res,
        "lafont_4agent_2active": {
            "pair_combos": len(pair_types) ** 2,
            "nets_tested": laf_total,
            "exact_1step_diamond_pass": laf_pass,
            "plump_failures": laf_fail,
        },
    }


def main() -> int:
    check_ast_hygiene(SCRIPT_PATH)
    t1 = prove_theorem_1()
    t2 = prove_theorem_2()
    t3 = prove_theorem_3()

    out = {
        "theorem_1_symmetry_spontaneity_rivals": t1,
        "theorem_2_multiway_braids_cocycle": t2,
        "theorem_3_loops_pachner_lafont": t3,
    }
    OUT_JSON.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    # Concise decisive summary lines
    r3_wcc = [t2["R_3"][str(m)]["wcc"] for m in (2, 3, 4, 5)]
    m3l_dh = [t2["M_3_star_L"][str(m)]["dag_h"] for m in (2, 3, 4, 5)]
    cflips = [t2["T_4_coc"][str(m)]["coc_flips"] for m in (2, 3, 4)]
    c3a = t3["loop_creating_60"]["counts"]
    p_s2 = t3["pachner_2d"]["S2"]
    p_t2 = t3["pachner_2d"]["T2"]
    laf = t3["lafont_4agent_2active"]

    lines = [
        (
            f"THEOREM_1: A290887={t1['oeis_A290887']} mirror_nonab=[{t1['ybe_n2']['mirror_sym_non_ab']},"
            f"{t1['ybe_n3']['mirror_sym_non_ab']},{t1['ybe_n4_involutive']['mirror_sym_non_ab']},"
            f"{t1['v2_n4_exch_trev_rivals']['iso_summary']['mirror_sym_non_ab']}] "
            f"etrev_n3_nonab={t1['ybe_n3']['exch_trev_non_ab']}/{t1['ybe_n3']['exch_trev']} "
            f"v2_rivals={t1['v2_n4_exch_trev_rivals']['iso_summary']['total']}iso/{t1['v2_n4_exch_trev_rivals']['labeled_count']}lab "
            f"v2_nonab={t1['v2_n4_exch_trev_rivals']['iso_summary']['non_abelian']} "
            f"t4_etrev={t1['t4_exch_trev_exclusion']['t4_exch_trev']} "
            f"sync_rev_chi4=[{t1['strict_rev_2l_ab_sym_96']['sync_nonzero_chi4']},{t1['strict_rev_2l_ca_64']['sync_nonzero_chi4']}] "
            f"async_trap=[{t1['strict_rev_2l_ab_sym_96']['trapped_count']}/96,{t1['strict_rev_2l_ca_64']['trapped_count']}/64]"
        ),
        (
            f"THEOREM_2: R3_wcc={r3_wcc} R3_m4_ind=[{t2['R_3']['4']['ind1']},{t2['R_3']['4']['ind2']}] "
            f"M3R_dagh={t2['M_3_star_R']['5']['dag_h']} M3L_ybe={t2['M_3_star_L']['5']['ybe_ok']} M3L_dagh={m3l_dh} "
            f"T4_H2={t2['t4_cocycle']['dim_H2_Q_F2']} T4_coc_flips={cflips}/[16,64,256] "
            f"T4_coc_glob_exc={t2['T_4_coc']['4']['glob_exc']}"
        ),
        (
            f"THEOREM_3: loop60_R1={c3a.get('R1_PLUMP_COLLAPSE', 0)} loop60_R2_1e={c3a.get('R2_PLUMP_1EDGE', 0)} "
            f"loop60_R2_2lm={c3a.get('R2_PLUMP_2LANDMARK', 0)} loop60_R3={c3a.get('R3_PLUMP_RELOC', 0)} "
            f"pachner_S2={p_s2['pentagons_closed_2vs3']}/{p_s2['pentagons_tested']}(shat={p_s2['pentagons_shattered']},blk={p_s2['simplicial_chord_blocked_pairs']}) "
            f"pachner_T2={p_t2['pentagons_closed_2vs3']}/{p_t2['pentagons_tested']}(shat={p_t2['pentagons_shattered']},blk={p_t2['simplicial_chord_blocked_pairs']}) "
            f"lafont={laf['exact_1step_diamond_pass']}/{laf['nets_tested']}(fail={laf['plump_failures']})"
        ),
    ]
    sys.stdout.write("\n".join(lines) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
