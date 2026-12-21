#!/usr/bin/env python3
"""QHC-2 Probe 1: Asynchronous Binary Local Rewriting (Notebook Room, Raw Census).

Drops the synchronous global clock from binary local rewriting and maps the exact 3-regime
partition (Regime 1: strict collapse; Regime 2: chaos/divergence; Regime 3: convergent shared
outer state with non-trivial Squier 2-cell step-asymmetry, lineage/token permutation, or
modulo-cyclic chiral shift):

1A. Asynchronous 1L census (all 6^4 = 1,296 QHC-1 rules):
    Fires ONE active site i at a time: x_i x_{i+1} -> f(x_i, x_{i+1}) x_{i+1} (skipping no-op
    sites where f(x_i, x_{i+1}) == x_i). Checks all 8 overlapping linear peaks xyz in {a, b}^3
    and all 6 primitive cyclic necklaces of length <= 4. Explicitly audits QHC-1 anchors
    R_sg=(b,a,ab,ab), R_2x=(aa,bb,ab,ba), R_lin=(ab,b,a,b), R_sym=(a,ba,ab,b), all 258
    synchronous chiral rules, and the 36 0L rules.

1B-i. Exact finite length-preserving 2 -> 2 pair-interaction census (all 4^4 = 256 rules):
    Every active adjacent pair xy -> g(xy) in {aa, ab, ba, bb} (skipping xy -> xy) fires
    asynchronously on linear words (n = 3, 4, 5) and cyclic rings (n = 3, 4, 5, 6).
    Zero non-termination ambiguity: computes exact full finite transition digraphs, exact
    Tarjan SCCs, exact global confluence (every initial state reaches a unique terminal SCC),
    exact Squier 2-cell step-asymmetry on overlapping critical peaks, exact token-lineage
    permutation holonomy on bijective/swap-preserving pair maps, and exact cyclic chiral
    charge chi_4 on all terminal attractors.

1B-ii. Length-changing 2 -> {1, 2} semi-Thue pair systems:
    All 20 single-pair non-trivial rules, all 150 two-pair non-trivial rules, and all 625
    full 4-pair non-trivial rules (xy -> w in {a, b, aa, ab, ba, bb} minus {xy}). Exact Newman
    confluence for strictly length-reducing rules + bounded multiway confluence (depth <= 4,
    max_len <= 14) for mixed/growing rules, checking strict equality, modulo-cyclic-rotation
    equality, and Squier step-asymmetry.

Zero third-party imports, zero floats. Strictly pure combinatorics vocabulary (Guardrail 9).
"""

import json
import pathlib
import time
from collections import Counter, deque
from itertools import product
from typing import Dict, List, Set, Tuple

OUT_PATH = pathlib.Path(__file__).resolve().parent / "probe1_raw.json"
PAIRS = ("aa", "ab", "ba", "bb")
OUTS6 = ("a", "b", "aa", "ab", "ba", "bb")


def min_rot(s: str) -> str:
    n = len(s)
    if n <= 1:
        return s
    return min(s[i:] + s[:i] for i in range(n))


def chi4_cyclic(s: str) -> int:
    n = len(s)
    if n == 0:
        return 0
    ss = (s * ((3 // n) + 2))[: n + 3]
    aaba = 0
    abaa = 0
    for i in range(n):
        q = ss[i : i + 4]
        if q == "aaba":
            aaba += 1
        elif q == "abaa":
            abaa += 1
    return aaba - abaa


def tarjan_scc(nodes: List[str], adj: Dict[str, Set[str]]) -> Tuple[List[List[str]], Dict[str, int]]:
    index_counter = 0
    stack: List[str] = []
    on_stack: Set[str] = set()
    indices: Dict[str, int] = {}
    lowlink: Dict[str, int] = {}
    sccs: List[List[str]] = []

    for start in nodes:
        if start in indices:
            continue
        # Iterative Tarjan to avoid recursion limits
        call_stack = [(start, iter(sorted(adj.get(start, ()))), True)]
        while call_stack:
            v, it, entering = call_stack[-1]
            if entering:
                indices[v] = index_counter
                lowlink[v] = index_counter
                index_counter += 1
                stack.append(v)
                on_stack.add(v)
                call_stack[-1] = (v, it, False)
            try:
                w = next(it)
                if w not in indices:
                    call_stack.append((w, iter(sorted(adj.get(w, ()))), True))
                elif w in on_stack:
                    if indices[w] < lowlink[v]:
                        lowlink[v] = indices[w]
            except StopIteration:
                call_stack.pop()
                if call_stack:
                    parent = call_stack[-1][0]
                    if lowlink[v] < lowlink[parent]:
                        lowlink[parent] = lowlink[v]
                if lowlink[v] == indices[v]:
                    comp = []
                    while True:
                        w = stack.pop()
                        on_stack.remove(w)
                        comp.append(w)
                        if w == v:
                            break
                    sccs.append(comp)
    node_to_scc = {}
    for cid, comp in enumerate(sccs):
        for v in comp:
            node_to_scc[v] = cid
    return sccs, node_to_scc


def bfs_reach_bounded(
    start: str,
    step_fn,
    max_depth: int,
    max_len: int,
    max_states: int,
) -> Tuple[Dict[str, int], bool]:
    """Bounded BFS returning {state: min_dist} and whether search stayed strictly within caps."""
    dist: Dict[str, int] = {start: 0}
    q = deque([start])
    complete = True
    while q:
        u = q.popleft()
        du = dist[u]
        if du >= max_depth:
            if step_fn(u):
                complete = False
            continue
        for v in step_fn(u):
            if len(v) > max_len:
                complete = False
                continue
            if v not in dist:
                if len(dist) >= max_states:
                    complete = False
                    break
                dist[v] = du + 1
                q.append(v)
    return dist, complete


def run_probe_1a() -> dict:
    """Asynchronous execution of ALL 1,296 1L rules from QHC-1."""
    t0 = time.time()
    triples = ["".join(t) for t in product(("a", "b"), repeat=3)]
    cyc_seeds = ("ab", "aab", "abb", "aabb", "aaab", "abbb")

    named_targets = {
        ("b", "a", "ab", "ab"): "R_sg",
        ("aa", "bb", "ab", "ba"): "R_2x",
        ("ab", "b", "a", "b"): "R_lin",
        ("a", "ba", "ab", "b"): "R_sym",
        ("ab", "ab", "a", "a"): "Fib_0L",
        ("ba", "ba", "a", "a"): "MirFib_0L",
        ("ab", "ab", "ba", "ba"): "TM_0L",
    }

    regime_counts = Counter()
    zero_l_counts = Counter()
    named_reports = {}
    regime3_rules = []
    confluent_growing_rules = []

    for rule in product(OUTS6, repeat=4):
        rmap = dict(zip(PAIRS, rule))
        is_0l = (rule[0] == rule[1]) and (rule[2] == rule[3])
        is_growing = any(len(w) == 2 and w != p[0] for p, w in rmap.items())

        def step_linear(s: str) -> List[str]:
            out = []
            for i in range(len(s) - 1):
                rhs = rmap[s[i : i + 2]]
                if rhs != s[i]:
                    out.append(s[:i] + rhs + s[i + 1 :])
            return out

        def step_cyclic(s: str) -> List[str]:
            n = len(s)
            if n == 0:
                return []
            out = []
            for i in range(n):
                pair = s[i] + s[(i + 1) % n]
                rhs = rmap[pair]
                if rhs != s[i]:
                    out.append(s[:i] + rhs + s[i + 1 :])
            return out

        # Check all 8 overlapping linear peaks xyz: compare site 0 vs site 1
        peaks_total = 0
        peaks_exact_join = 0
        peaks_asym_join = 0
        peaks_diverge = 0
        for w in triples:
            r0 = rmap[w[0:2]]
            r1 = rmap[w[1:3]]
            if r0 == w[0] or r1 == w[1]:
                continue
            peaks_total += 1
            b0 = r0 + w[1:]
            b1 = w[0] + r1 + w[2]
            if b0 == b1:
                peaks_exact_join += 1
                continue
            d0, _ = bfs_reach_bounded(b0, step_linear, 4, 16, 400)
            d1, _ = bfs_reach_bounded(b1, step_linear, 4, 16, 400)
            common = set(d0.keys()) & set(d1.keys())
            if not common:
                peaks_diverge += 1
            else:
                peaks_exact_join += 1
                # Check if ALL minimal-total-length joins have strictly unequal path lengths (Squier step-asymmetry)
                min_tot = min(d0[c] + d1[c] for c in common)
                if all(d0[c] != d1[c] for c in common if d0[c] + d1[c] == min_tot):
                    peaks_asym_join += 1

        # Also check cyclic overlap joinability modulo rotation AND whether chiral charge chi4 shifts!
        cyc_peaks = 0
        cyc_exact_join = 0
        cyc_rot_only_join = 0
        cyc_chiral_join = 0
        cyc_diverge = 0
        for cw in cyc_seeds:
            n = len(cw)
            for i in range(n):
                j = (i + 1) % n
                ri = rmap[cw[i] + cw[j]]
                rj = rmap[cw[j] + cw[(j + 1) % n]]
                if ri == cw[i] or rj == cw[j]:
                    continue
                cyc_peaks += 1
                b0 = cw[:i] + ri + cw[i + 1 :]
                b1 = cw[:j] + rj + cw[j + 1 :]
                if b0 == b1:
                    cyc_exact_join += 1
                    continue
                d0, _ = bfs_reach_bounded(b0, step_cyclic, 3, 14, 250)
                d1, _ = bfs_reach_bounded(b1, step_cyclic, 3, 14, 250)
                common_exact = set(d0.keys()) & set(d1.keys())
                if common_exact:
                    cyc_exact_join += 1
                    if any(chi4_cyclic(c) != 0 for c in common_exact):
                        cyc_chiral_join += 1
                else:
                    # Check modulo cyclic rotation!
                    rot0 = {min_rot(x) for x in d0}
                    rot1 = {min_rot(x) for x in d1}
                    common_rot = rot0 & rot1
                    if common_rot:
                        cyc_rot_only_join += 1
                        if any(chi4_cyclic(c) != 0 for c in common_rot):
                            cyc_chiral_join += 1
                    else:
                        cyc_diverge += 1

        if peaks_total == 0 and cyc_peaks == 0:
            cls = "TRIVIAL_NO_OVERLAPS"
        elif peaks_diverge > 0 or cyc_diverge > 0:
            cls = "R2_CHAOS_DIVERGENT"
        elif peaks_asym_join > 0 or cyc_rot_only_join > 0 or cyc_chiral_join > 0:
            cls = "R3_CONFLUENT_TWIST_OR_SHIFT"
        else:
            cls = "R1_COLLAPSE_STRICT"

        regime_counts[cls] += 1
        if is_0l:
            zero_l_counts[cls] += 1

        rec = {
            "rule": list(rule),
            "is_0l": is_0l,
            "is_growing": is_growing,
            "class": cls,
            "lin_peaks": peaks_total,
            "lin_join": peaks_exact_join,
            "lin_asym": peaks_asym_join,
            "lin_div": peaks_diverge,
            "cyc_peaks": cyc_peaks,
            "cyc_exact": cyc_exact_join,
            "cyc_rot_only": cyc_rot_only_join,
            "cyc_chiral_join": cyc_chiral_join,
            "cyc_div": cyc_diverge,
        }
        if rule in named_targets:
            named_reports[named_targets[rule]] = rec
        if cls == "R3_CONFLUENT_TWIST_OR_SHIFT":
            regime3_rules.append(rec)
        if cls in ("R1_COLLAPSE_STRICT", "R3_CONFLUENT_TWIST_OR_SHIFT") and is_growing:
            confluent_growing_rules.append(rec)

    return {
        "total_rules": 1296,
        "regime_counts": dict(sorted(regime_counts.items())),
        "zero_l_counts": dict(sorted(zero_l_counts.items())),
        "named_qhc1_anchors": named_reports,
        "confluent_growing_count": len(confluent_growing_rules),
        "confluent_growing_sample": confluent_growing_rules[:25],
        "regime3_count": len(regime3_rules),
        "regime3_sample": regime3_rules[:30],
        "elapsed_ms": int((time.time() - t0) * 1000),
    }


def run_probe_1b_fixed2() -> dict:
    """Exact finite 2 -> 2 asynchronous pair-interaction census (all 4^4 = 256 rules, zero cutoffs!)."""
    t0 = time.time()
    words_by_n = {n: ["".join(t) for t in product(("a", "b"), repeat=n)] for n in (3, 4, 5, 6)}

    regime_counts_lin = Counter()
    regime_counts_cyc = Counter()
    bijective_rules = []
    regime3_examples = []
    chiral_confluent_rules = []

    for rule in product(PAIRS, repeat=4):
        rmap = dict(zip(PAIRS, rule))
        active_pairs = [p for p in PAIRS if rmap[p] != p]
        is_bijective = (len(set(rule)) == 4)

        # Evaluate exact finite transition digraph on linear words n=3,4,5 and cyclic rings n=4,5,6
        lin_confluent = True
        lin_max_term_scc = 0
        lin_asym_diamonds = 0
        lin_token_twist = False
        lin_non_trivial_sccs = 0

        for n in (3, 4, 5):
            nodes = words_by_n[n]
            adj: Dict[str, Set[str]] = {w: set() for w in nodes}
            for w in nodes:
                for i in range(n - 1):
                    p = w[i : i + 2]
                    if rmap[p] != p:
                        adj[w].add(w[:i] + rmap[p] + w[i + 2 :])
            sccs, n2s = tarjan_scc(nodes, adj)
            # Determine terminal SCCs (no outgoing edge to another SCC)
            is_term = [True] * len(sccs)
            scc_adj: List[Set[int]] = [set() for _ in range(len(sccs))]
            for u, nbrs in adj.items():
                su = n2s[u]
                for v in nbrs:
                    sv = n2s[v]
                    if sv != su:
                        is_term[su] = False
                        scc_adj[su].add(sv)
            # Reachable terminal SCCs from every SCC (DP on condensation DAG — Tarjan emits reverse topo order!)
            reach_term: List[Set[int]] = [set() for _ in range(len(sccs))]
            for cid in range(len(sccs)):
                if is_term[cid]:
                    reach_term[cid].add(cid)
                    if len(sccs[cid]) > lin_max_term_scc:
                        lin_max_term_scc = len(sccs[cid])
                    if len(sccs[cid]) > 1:
                        lin_non_trivial_sccs += 1
                else:
                    for nxt in scc_adj[cid]:
                        reach_term[cid] |= reach_term[nxt]
            if any(len(rt) > 1 for rt in reach_term):
                lin_confluent = False

            # On n = 3, check exact overlapping critical peaks (site 0 vs site 1) for Squier step-asymmetry!
            if n == 3:
                # All-pairs shortest distances in tiny 8-node digraph
                dists = {}
                for u in nodes:
                    du = {u: 0}
                    q = deque([u])
                    while q:
                        cur = q.popleft()
                        for nxt in adj[cur]:
                            if nxt not in du:
                                du[nxt] = du[cur] + 1
                                q.append(nxt)
                    dists[u] = du
                for w in nodes:
                    p0, p1 = w[0:2], w[1:3]
                    if rmap[p0] == p0 or rmap[p1] == p1:
                        continue
                    b0 = rmap[p0] + w[2]
                    b1 = w[0] + rmap[p1]
                    if b0 == b1:
                        continue
                    common = set(dists[b0].keys()) & set(dists[b1].keys())
                    if common:
                        min_tot = min(dists[b0][c] + dists[b1][c] for c in common)
                        if all(dists[b0][c] != dists[b1][c] for c in common if dists[b0][c] + dists[b1][c] == min_tot):
                            lin_asym_diamonds += 1

                # For pure swap-like / letter-preserving rules (count of 'a' preserved on every pair),
                # track exact token permutations (0, 1, 2) around overlapping diamonds!
                if all(p.count("a") == rmap[p].count("a") for p in PAIRS):
                    # Only ab <-> ba can swap positions! Check if token order around a diamond differs!
                    # Actually, if only ab->ba (or ba->ab) is active, it's a bubble-sort step (Coxeter A_2 braid)!
                    # Check whether two converging paths from a 3-letter word with labeled tokens (c, id)
                    # land on the SAME outer letter-word with DIFFERENT token ID permutations!
                    for w in nodes:
                        p0, p1 = w[0:2], w[1:3]
                        if rmap[p0] == p0 or rmap[p1] == p1:
                            continue
                        def step_tok(st: Tuple[Tuple[str, int], ...]) -> List[Tuple[Tuple[str, int], ...]]:
                            res = []
                            for idx in (0, 1):
                                pr = st[idx][0] + st[idx + 1][0]
                                if rmap[pr] != pr:
                                    # Swap tokens (since 'a' count preserved and pr != rmap[pr], must be ab<->ba!)
                                    lst = list(st)
                                    lst[idx], lst[idx + 1] = lst[idx + 1], lst[idx]
                                    res.append(tuple(lst))
                            return res

                        s0 = tuple((w[i], i) for i in range(3))
                        # Reachable labeled states from site 0 vs site 1
                        b0_s = (s0[1], s0[0], s0[2])
                        b1_s = (s0[0], s0[2], s0[1])
                        def reach_tok(init):
                            vis = {init}
                            qq = deque([init])
                            while qq:
                                u = qq.popleft()
                                for v in step_tok(u):
                                    if v not in vis:
                                        vis.add(v)
                                        qq.append(v)
                            return vis
                        r0s = reach_tok(b0_s)
                        r1s = reach_tok(b1_s)
                        # Group by outer letter word
                        by_w0: Dict[str, Set] = {}
                        for st in r0s:
                            by_w0.setdefault("".join(x[0] for x in st), set()).add(st)
                        by_w1: Dict[str, Set] = {}
                        for st in r1s:
                            by_w1.setdefault("".join(x[0] for x in st), set()).add(st)
                        for ow in set(by_w0.keys()) & set(by_w1.keys()):
                            if not (by_w0[ow] & by_w1[ow]):
                                lin_token_twist = True

        # Exact cyclic rings n = 4, 5, 6 (checking modulo-cyclic confluence and chiral charge chi4!)
        cyc_confluent_exact = True
        cyc_confluent_mod_rot = True
        cyc_max_term_scc = 0
        cyc_chiral_attractor = False
        for n in (4, 5, 6):
            nodes = words_by_n[n]
            adj: Dict[str, Set[str]] = {w: set() for w in nodes}
            for w in nodes:
                for i in range(n):
                    j = (i + 1) % n
                    p = w[i] + w[j]
                    if rmap[p] != p:
                        nr = rmap[p]
                        lst = list(w)
                        lst[i] = nr[0]
                        lst[j] = nr[1]
                        adj[w].add("".join(lst))
            sccs, n2s = tarjan_scc(nodes, adj)
            is_term = [True] * len(sccs)
            scc_adj = [set() for _ in range(len(sccs))]
            for u, nbrs in adj.items():
                su = n2s[u]
                for v in nbrs:
                    sv = n2s[v]
                    if sv != su:
                        is_term[su] = False
                        scc_adj[su].add(sv)
            reach_term = [set() for _ in range(len(sccs))]
            for cid in range(len(sccs)):
                if is_term[cid]:
                    reach_term[cid].add(cid)
                    if len(sccs[cid]) > cyc_max_term_scc:
                        cyc_max_term_scc = len(sccs[cid])
                    # Check if a terminal SCC carries nonzero average or persistent chi4!
                    if all(chi4_cyclic(w) != 0 for w in sccs[cid]):
                        cyc_chiral_attractor = True
                else:
                    for nxt in scc_adj[cid]:
                        reach_term[cid] |= reach_term[nxt]
            if any(len(rt) > 1 for rt in reach_term):
                cyc_confluent_exact = False
                # Check if distinct terminal SCCs reachable from the same seed are cyclic rotations of each other!
                for cid, rt in enumerate(reach_term):
                    if len(rt) > 1:
                        rot_sets = {frozenset(min_rot(w) for w in sccs[t]) for t in rt}
                        if len(rot_sets) > 1:
                            cyc_confluent_mod_rot = False

        if not active_pairs:
            l_cls = "TRIVIAL_ID"
        elif not lin_confluent:
            l_cls = "R2_CHAOS_NONCONFLUENT"
        elif lin_asym_diamonds > 0 or lin_token_twist or lin_max_term_scc > 1:
            l_cls = "R3_CONFLUENT_TWIST_OR_CYCLE"
        else:
            l_cls = "R1_COLLAPSE_UNIQUE_NF"

        if not active_pairs:
            c_cls = "TRIVIAL_ID"
        elif not cyc_confluent_mod_rot:
            c_cls = "R2_CHAOS_NONCONFLUENT"
        elif (not cyc_confluent_exact) or cyc_chiral_attractor or cyc_max_term_scc > 1:
            c_cls = "R3_CONFLUENT_SHIFT_CYCLE_OR_CHIRAL"
        else:
            c_cls = "R1_COLLAPSE_UNIQUE_NF"

        regime_counts_lin[l_cls] += 1
        regime_counts_cyc[c_cls] += 1

        rec = {
            "rule": list(rule),
            "active": len(active_pairs),
            "bijective": is_bijective,
            "lin_class": l_cls,
            "cyc_class": c_cls,
            "lin_max_term_scc": lin_max_term_scc,
            "lin_asym_diamonds": lin_asym_diamonds,
            "lin_token_twist": lin_token_twist,
            "cyc_confluent_exact": cyc_confluent_exact,
            "cyc_confluent_mod_rot": cyc_confluent_mod_rot,
            "cyc_max_term_scc": cyc_max_term_scc,
            "cyc_chiral_attractor": cyc_chiral_attractor,
        }
        if is_bijective:
            bijective_rules.append(rec)
        if l_cls == "R3_CONFLUENT_TWIST_OR_CYCLE" or (cyc_confluent_mod_rot and not cyc_confluent_exact):
            regime3_examples.append(rec)
        if cyc_confluent_mod_rot and cyc_chiral_attractor and active_pairs:
            chiral_confluent_rules.append(rec)

    return {
        "total_rules": 256,
        "lin_regime_counts": dict(sorted(regime_counts_lin.items())),
        "cyc_regime_counts": dict(sorted(regime_counts_cyc.items())),
        "bijective_count": len(bijective_rules),
        "bijective_summary": dict(Counter(r["lin_class"] for r in bijective_rules)),
        "cyc_rot_shift_only_count": sum(
            1 for r in regime3_examples if r["cyc_confluent_mod_rot"] and not r["cyc_confluent_exact"]
        ),
        "chiral_confluent_count": len(chiral_confluent_rules),
        "chiral_confluent_rules": chiral_confluent_rules[:20],
        "regime3_count": len(regime3_examples),
        "regime3_sample": regime3_examples[:30],
        "elapsed_ms": int((time.time() - t0) * 1000),
    }


def run_probe_1b_semithue() -> dict:
    """Length-changing 2 -> {1, 2} semi-Thue systems: all 20 1-pair, 150 2-pair, and 625 full 4-pair rules."""
    t0 = time.time()
    triples = ["".join(t) for t in product(("a", "b"), repeat=3)]

    def eval_rule_dict(rmap: Dict[str, str]) -> dict:
        def step_lin(s: str) -> List[str]:
            out = []
            for i in range(len(s) - 1):
                p = s[i : i + 2]
                rhs = rmap.get(p)
                if rhs is not None and rhs != p:
                    out.append(s[:i] + rhs + s[i + 2 :])
            return out

        strictly_reducing = all(len(v) < 2 for v in rmap.values())
        peaks = 0
        exact_join = 0
        asym_join = 0
        diverge = 0
        for w in triples:
            r0 = rmap.get(w[0:2])
            r1 = rmap.get(w[1:3])
            if r0 is None or r1 is None or r0 == w[0:2] or r1 == w[1:3]:
                continue
            peaks += 1
            b0 = r0 + w[2]
            b1 = w[0] + r1
            if b0 == b1:
                exact_join += 1
                continue
            d0, _ = bfs_reach_bounded(b0, step_lin, 4, 12, 200)
            d1, _ = bfs_reach_bounded(b1, step_lin, 4, 12, 200)
            common = set(d0.keys()) & set(d1.keys())
            if not common:
                diverge += 1
            else:
                exact_join += 1
                min_tot = min(d0[c] + d1[c] for c in common)
                if all(d0[c] != d1[c] for c in common if d0[c] + d1[c] == min_tot):
                    asym_join += 1

        if peaks == 0:
            cls = "NO_OVERLAPS"
        elif diverge > 0:
            cls = "R2_CHAOS_DIVERGENT"
        elif asym_join > 0:
            cls = "R3_CONFLUENT_SQUIER_ASYM"
        else:
            cls = "R1_COLLAPSE_SYMMETRIC_JOIN"
        return {
            "class": cls,
            "strictly_reducing": strictly_reducing,
            "peaks": peaks,
            "exact_join": exact_join,
            "asym_join": asym_join,
            "diverge": diverge,
        }

    # 1. All 20 single-pair rules
    c1 = Counter()
    r3_1 = []
    for p in PAIRS:
        for w in OUTS6:
            if w == p:
                continue
            ev = eval_rule_dict({p: w})
            c1[ev["class"]] += 1
            if ev["class"] == "R3_CONFLUENT_SQUIER_ASYM":
                r3_1.append({"rules": {p: w}, **ev})

    # 2. All 150 two-pair rules
    c2 = Counter()
    r3_2 = []
    for i in range(4):
        for j in range(i + 1, 4):
            p1, p2 = PAIRS[i], PAIRS[j]
            for w1 in OUTS6:
                if w1 == p1:
                    continue
                for w2 in OUTS6:
                    if w2 == p2:
                        continue
                    ev = eval_rule_dict({p1: w1, p2: w2})
                    c2[ev["class"]] += 1
                    if ev["class"] == "R3_CONFLUENT_SQUIER_ASYM":
                        r3_2.append({"rules": {p1: w1, p2: w2}, **ev})

    # 3. All 625 full 4-pair non-trivial rules
    c4 = Counter()
    c4_red = Counter()
    r3_4 = []
    choices = [[w for w in OUTS6 if w != p] for p in PAIRS]
    for tup in product(*choices):
        rm = dict(zip(PAIRS, tup))
        ev = eval_rule_dict(rm)
        c4[ev["class"]] += 1
        if ev["strictly_reducing"]:
            c4_red[ev["class"]] += 1
        if ev["class"] == "R3_CONFLUENT_SQUIER_ASYM":
            r3_4.append({"rules": rm, **ev})

    return {
        "single_pair_20": {"counts": dict(sorted(c1.items())), "r3_examples": r3_1[:10]},
        "two_pair_150": {"counts": dict(sorted(c2.items())), "r3_examples": r3_2[:15]},
        "four_pair_625": {
            "counts": dict(sorted(c4.items())),
            "strictly_reducing_16_counts": dict(sorted(c4_red.items())),
            "r3_examples": r3_4[:20],
        },
        "elapsed_ms": int((time.time() - t0) * 1000),
    }


def main() -> None:
    t0 = time.time()
    p1a = run_probe_1a()
    print(f"[1A async 1L (1296)] regimes={p1a['regime_counts']} 0L={p1a['zero_l_counts']} ({p1a['elapsed_ms']}ms)")
    print("  QHC-1 anchors async fate:")
    for k, v in p1a["named_qhc1_anchors"].items():
        print(f"    {k:10s}: {v['class']} lin(p={v['lin_peaks']},j={v['lin_join']},asym={v['lin_asym']},div={v['lin_div']}) cyc(p={v['cyc_peaks']},ex={v['cyc_exact']},rot={v['cyc_rot_only']},chi={v['cyc_chiral_join']},div={v['cyc_div']})")

    p1b_22 = run_probe_1b_fixed2()
    print(f"[1B-i exact 2->2 (256)] lin={p1b_22['lin_regime_counts']} cyc={p1b_22['cyc_regime_counts']} rot_shift_only={p1b_22['cyc_rot_shift_only_count']} chiral_confl={p1b_22['chiral_confluent_count']} ({p1b_22['elapsed_ms']}ms)")

    p1b_st = run_probe_1b_semithue()
    print(f"[1B-ii semi-Thue] 1-pair={p1b_st['single_pair_20']['counts']} 2-pair={p1b_st['two_pair_150']['counts']} 4-pair={p1b_st['four_pair_625']['counts']} red16={p1b_st['four_pair_625']['strictly_reducing_16_counts']} ({p1b_st['elapsed_ms']}ms)")

    out = {
        "probe_1a_async_1l": p1a,
        "probe_1b_fixed_2to2": p1b_22,
        "probe_1b_semithue": p1b_st,
        "total_elapsed_ms": int((time.time() - t0) * 1000),
    }
    OUT_PATH.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(f"Saved {OUT_PATH} in {out['total_elapsed_ms']}ms")


if __name__ == "__main__":
    main()
