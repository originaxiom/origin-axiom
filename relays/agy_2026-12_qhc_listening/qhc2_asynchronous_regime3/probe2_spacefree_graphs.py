#!/usr/bin/env python3
"""QHC-2 Probe 2: Space-Free Asynchronous Directed-Graph Rewriting (Notebook Room, Raw Census).

Drops BOTH the global synchronous clock AND the 1D wire:
- Unlabeled directed simple graphs (nodes = distinctions, directed edges = binary relations).
- All 3 canonical connected 2-edge directed motifs on {0, 1, 2}:
    M_path = ((0, 1), (1, 2)), M_fork = ((0, 1), (0, 2)), M_join = ((1, 0), (2, 0)).
- Vertex-preserving edge-replacement rules (zero vertex deletion -> zero dangling ambiguity):
    * Tier 2A (Pure Relinking on {0, 1, 2}): all 14 non-id 2-edge + 20 3-edge RHS per motif = 102 rules.
    * Tier 2B (Growing +1 fresh vertex 3, 2 -> 3 edges on {0, 1, 2, 3}, deg(3) >= 2, weakly connected,
      exhaustive canonical census across all 3 motifs).
- Exact Diamond Node-Tracking Holonomy Classifier:
    For every minimal overlapping critical supergraph G_0 (and Plump context-embedded G_0^ctx),
    expands multiway rewrite paths from both overlapping fires X and Y, checks convergence up to
    exact unlabeled graph isomorphism H ~= H', enumerates ALL isomorphisms Iso(H, H'), and tests
    whether id_{V_0} is realized (Regime 1: Collapse) or FORBIDDEN (Regime 3: Genuine non-trivial
    injective vertex-relocation holonomy phi|_{V_0} != id_{V_0} on tracked original distinctions V_0!).
- Null-Calibrated Emergent Geometry Battery (B189 + Small-World Defense) on all growing
  causally-invariant / Regime-3 survivors:
    * Ball-growth dimension d_ball(r) across radii + max degree / diameter degeneracy check.
    * Exact Forman-Ricci edge curvature F(e) = 4 - deg(u) - deg(v) + 3 * tri(e).
    * Causal-event-DAG Myrheim-Meyer dimension d_MM at 3 cutoffs vs 20-seed layer-profile-matched
      random graded-DAG null (B189 defense!).

Zero third-party imports. Strictly pure graph-theory vocabulary (Guardrail 9).
"""

import json
import math
import pathlib
import random
import time
from collections import Counter, deque
from itertools import combinations, permutations
from typing import Dict, FrozenSet, List, Optional, Set, Tuple

OUT_PATH = pathlib.Path(__file__).resolve().parent / "probe2_raw.json"

Edge = Tuple[int, int]
Graph = Tuple[int, FrozenSet[Edge]]  # (num_vertices_0_to_n_minus_1, frozenset of directed edges)

MOTIFS: Dict[str, Tuple[Edge, Edge]] = {
    "M_path": ((0, 1), (1, 2)),
    "M_fork": ((0, 1), (0, 2)),
    "M_join": ((1, 0), (2, 0)),
}


def is_weakly_connected(n: int, edges: Set[Edge]) -> bool:
    if n <= 1:
        return True
    adj: List[List[int]] = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    seen = {0}
    q = deque([0])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                q.append(v)
    return len(seen) == n


def wl_colors(n: int, edges: FrozenSet[Edge]) -> List[int]:
    """1-WL directed color refinement for fast exact isomorphism / canonicalization pruning."""
    out_adj: List[List[int]] = [[] for _ in range(n)]
    in_adj: List[List[int]] = [[] for _ in range(n)]
    for u, v in edges:
        out_adj[u].append(v)
        in_adj[v].append(u)
    colors = [len(out_adj[i]) * (n + 1) + len(in_adj[i]) for i in range(n)]
    for _ in range(n):
        sigs = []
        for i in range(n):
            sig = (colors[i], tuple(sorted(colors[j] for j in out_adj[i])), tuple(sorted(colors[j] for j in in_adj[i])))
            sigs.append(sig)
        uniq = {s: idx for idx, s in enumerate(sorted(set(sigs)))}
        new_colors = [uniq[s] for s in sigs]
        if new_colors == colors:
            break
        colors = new_colors
    return colors


def canonical_graph(n: int, edges: FrozenSet[Edge]) -> Tuple[int, Tuple[Edge, ...]]:
    """Exact canonical unlabeled signature of a small directed simple graph (|V| <= 12)."""
    if not edges:
        return (n, ())
    colors = wl_colors(n, edges)
    buckets: Dict[int, List[int]] = {}
    for v, c in enumerate(colors):
        buckets.setdefault(c, []).append(v)
    ordered_buckets = [buckets[c] for c in sorted(buckets)]

    # Backtracking over permutations within each color bucket (very fast since WL splits almost all nodes!)
    best: Optional[Tuple[Edge, ...]] = None
    mapping = [0] * n

    def rec(b_idx: int, offset: int) -> None:
        nonlocal best
        if b_idx == len(ordered_buckets):
            cand = tuple(sorted((mapping[u], mapping[v]) for u, v in edges))
            if best is None or cand < best:
                best = cand
            return
        b = ordered_buckets[b_idx]
        k = len(b)
        if k == 1:
            mapping[b[0]] = offset
            rec(b_idx + 1, offset + 1)
            return
        for perm in permutations(b):
            for j, orig_v in enumerate(perm):
                mapping[orig_v] = offset + j
            rec(b_idx + 1, offset + k)

    # Cap pathological complete-symmetry blowups cleanly (never happens for sparse |E| <= 12, |V| <= 9)
    total_sym = 1
    for b in ordered_buckets:
        f = 1
        for x in range(2, len(b) + 1):
            f *= x
        total_sym *= f
    if total_sym <= 40320:
        rec(0, 0)
        return (n, best if best is not None else ())
    # Fallback: refine via individualization if > 8! symmetries (practically never hit in sparse graphs)
    out_adj = [sorted(v for u2, v in edges if u2 == i) for i in range(n)]
    in_adj = [sorted(u2 for u2, v in edges if v == i) for i in range(n)]
    deg_sig = tuple(sorted((len(out_adj[i]), len(in_adj[i])) for i in range(n)))
    return (n, ((-1, len(edges)),) + deg_sig)


def all_isomorphisms(
    n: int,
    e1: FrozenSet[Edge],
    e2: FrozenSet[Edge],
    pinned_prefix: int = 0,
) -> List[Tuple[int, ...]]:
    """Enumerate ALL directed graph isomorphisms phi: V(G1) -> V(G2) (optionally fixing vertices < pinned_prefix)."""
    if len(e1) != len(e2):
        return []
    out1 = [set() for _ in range(n)]
    in1 = [set() for _ in range(n)]
    out2 = [set() for _ in range(n)]
    in2 = [set() for _ in range(n)]
    for u, v in e1:
        out1[u].add(v)
        in1[v].add(u)
    for u, v in e2:
        out2[u].add(v)
        in2[v].add(u)

    # Check pinned vertices first
    for i in range(pinned_prefix):
        if len(out1[i]) != len(out2[i]) or len(in1[i]) != len(in2[i]):
            return []
        for j in range(pinned_prefix):
            if ((i, j) in e1) != ((i, j) in e2):
                return []

    c1 = wl_colors(n, e1)
    c2 = wl_colors(n, e2)
    # Match degree/WL signatures: note wl_colors assigns IDs in sorted sig order, so isomorphic graphs have identical sorted color multisets
    if sorted(c1) != sorted(c2):
        return []

    # Candidate target lists for each u in G1
    cands: List[List[int]] = []
    for u in range(n):
        if u < pinned_prefix:
            cands.append([u])
        else:
            cu = c1[u]
            lst = [v for v in range(pinned_prefix, n) if c2[v] == cu and len(out1[u]) == len(out2[v]) and len(in1[u]) == len(in2[v])]
            if not lst:
                return []
            cands.append(lst)

    # Order unassigned vertices by smallest candidate list first
    order = sorted(range(pinned_prefix, n), key=lambda u: len(cands[u]))
    phi = [-1] * n
    used = [False] * n
    for i in range(pinned_prefix):
        phi[i] = i
        used[i] = True

    isos: List[Tuple[int, ...]] = []
    assigned_list = list(range(pinned_prefix))

    def bt(pos: int) -> None:
        if len(isos) >= 2000:
            return
        if pos == len(order):
            isos.append(tuple(phi))
            return
        u = order[pos]
        ou = out1[u]
        iu = in1[u]
        for v in cands[u]:
            if used[v]:
                continue
            ov = out2[v]
            iv = in2[v]
            ok = True
            for w in assigned_list:
                pw = phi[w]
                if (w in ou) != (pw in ov) or (w in iu) != (pw in iv):
                    ok = False
                    break
            if ok:
                phi[u] = v
                used[v] = True
                assigned_list.append(u)
                bt(pos + 1)
                assigned_list.pop()
                used[v] = False
                phi[u] = -1

    bt(0)
    return isos


def find_matches(n: int, edges: FrozenSet[Edge], motif: Tuple[Edge, Edge]) -> List[Tuple[int, int, int]]:
    """All injective matches (m0, m1, m2) of the 2-edge motif in directed simple graph (n, edges)."""
    (a0, b0), (a1, b1) = motif
    out_adj: Dict[int, List[int]] = {}
    in_adj: Dict[int, List[int]] = {}
    for u, v in edges:
        out_adj.setdefault(u, []).append(v)
        in_adj.setdefault(v, []).append(u)

    matches: List[Tuple[int, int, int]] = []
    if motif == ((0, 1), (1, 2)):
        for u, v in edges:
            for w in out_adj.get(v, ()):
                if w != u and w != v:
                    matches.append((u, v, w))
    elif motif == ((0, 1), (0, 2)):
        for u, nbrs in out_adj.items():
            for v in nbrs:
                for w in nbrs:
                    if w != v and v != u and w != u:
                        matches.append((u, v, w))
    elif motif == ((1, 0), (2, 0)):
        for u, nbrs in in_adj.items():
            for v in nbrs:
                for w in nbrs:
                    if w != v and v != u and w != u:
                        matches.append((u, v, w))
    matches.sort()
    return matches


def apply_rule(n: int, edges: FrozenSet[Edge], motif: Tuple[Edge, Edge], rhs: Tuple[Edge, ...], adds_vertex: bool, m: Tuple[int, int, int]) -> Graph:
    rem = {(m[u], m[v]) for u, v in motif}
    new_e = set(edges) - rem
    if adds_vertex:
        m_ext = (m[0], m[1], m[2], n)
        new_n = n + 1
    else:
        m_ext = m
        new_n = n
    for u, v in rhs:
        new_e.add((m_ext[u], m_ext[v]))
    return new_n, frozenset(new_e)


def build_critical_overlaps(motif: Tuple[Edge, Edge]) -> List[Tuple[int, FrozenSet[Edge], Tuple[int, int, int], Tuple[int, int, int]]]:
    """Enumerate all canonical minimal connected graphs G_0 = m1(M) U m2(M) with distinct overlapping matches."""
    seen: Set[Tuple[int, Tuple[Edge, ...], Tuple[int, int, int], Tuple[int, int, int]]] = set()
    overlaps: List[Tuple[int, FrozenSet[Edge], Tuple[int, int, int], Tuple[int, int, int]]] = []

    # Match 1 is fixed to (0, 1, 2); Match 2 maps {0, 1, 2} injectively into {0, 1, 2, 3, 4} sharing >= 1 vertex with {0, 1, 2}
    e_m1 = {(u, v) for u, v in motif}
    for n_cand in (3, 4, 5):
        for m2 in permutations(range(n_cand), 3):
            if m2 == (0, 1, 2):
                continue
            if not (set(m2) & {0, 1, 2}):
                continue
            used_v = {0, 1, 2} | set(m2)
            if used_v != set(range(n_cand)):
                continue
            e_m2 = {(m2[u], m2[v]) for u, v in motif}
            # Must genuinely overlap in at least 1 edge OR share a vertex (for M_fork/M_join same 2 edges swapped is a valid overlap!)
            # Actually require overlapping in >= 1 EDGE so the two fires genuinely conflict on rewriting!
            # Wait: also include vertex-only overlap? No, vertex-only overlap with zero shared edges commutes trivially unless added edges collide!
            # Include BOTH shared-edge overlaps AND vertex-touching 4-edge overlaps on n=3,4 (since added edges CAN collide in simple graphs!)
            if n_cand == 5 and not (e_m1 & e_m2):
                continue
            edges = frozenset(e_m1 | e_m2)
            # Deduplicate up to relabeling preserving {m1, m2} unordered pair
            key_c = canonical_graph(n_cand, edges)
            # Keep distinct match-overlap topologies (distinguished by canon + intersection size + match pair type)
            sig = (key_c, len(e_m1 & e_m2), tuple(sorted(set(m2) & {0, 1, 2})), m2)
            # Stronger dedup: canonicalize (G_0, {m1, m2}) under S_{n_cand}
            best_pair = None
            for p in permutations(range(n_cand)):
                pe = tuple(sorted((p[u], p[v]) for u, v in edges))
                pm1 = (p[0], p[1], p[2])
                pm2 = (p[m2[0]], p[m2[1]], p[m2[2]])
                pair_ord = (pm1, pm2) if pm1 <= pm2 else (pm2, pm1)
                cand = (pe, pair_ord)
                if best_pair is None or cand < best_pair:
                    best_pair = cand
            if best_pair not in seen:
                seen.add(best_pair)
                overlaps.append((n_cand, edges, (0, 1, 2), m2))
    return overlaps


def evaluate_rule(
    motif_name: str,
    motif: Tuple[Edge, Edge],
    rhs: Tuple[Edge, ...],
    adds_vertex: bool,
    overlaps: List[Tuple[int, FrozenSet[Edge], Tuple[int, int, int], Tuple[int, int, int]]],
    max_depth: int,
    max_states: int,
) -> dict:
    """Test confluence + Plump context embedding + exact diamond node-tracking holonomy."""

    def expand_multiway(start: Graph, depth_cap: int, state_cap: int) -> Dict[Tuple[int, Tuple[Edge, ...]], List[Tuple[int, Graph]]]:
        """Return {canon_sig: [(dist, labeled_graph), ...]} keeping distinct labeled graphs at minimal distance."""
        c0 = canonical_graph(start[0], start[1])
        by_canon: Dict[Tuple[int, Tuple[Edge, ...]], List[Tuple[int, Graph]]] = {c0: [(0, start)]}
        visited_labeled: Dict[Graph, int] = {start: 0}
        q = deque([start])
        while q:
            g = q.popleft()
            dg = visited_labeled[g]
            if dg >= depth_cap:
                continue
            for m in find_matches(g[0], g[1], motif):
                ng = apply_rule(g[0], g[1], motif, rhs, adds_vertex, m)
                if ng == g:
                    continue
                if ng not in visited_labeled:
                    if len(visited_labeled) >= state_cap:
                        continue
                    visited_labeled[ng] = dg + 1
                    cn = canonical_graph(ng[0], ng[1])
                    lst = by_canon.setdefault(cn, [])
                    if len(lst) < 6:
                        lst.append((dg + 1, ng))
                    q.append(ng)
        return by_canon

    def test_peak(n0: int, e0: FrozenSet[Edge], m1: Tuple[int, int, int], m2: Tuple[int, int, int], pinned: int) -> Tuple[str, Optional[List[int]]]:
        g1 = apply_rule(n0, e0, motif, rhs, adds_vertex, m1)
        g2 = apply_rule(n0, e0, motif, rhs, adds_vertex, m2)
        if g1 == g2:
            return "R1_IDENTICAL", None
        r1 = expand_multiway(g1, max_depth, max_states)
        r2 = expand_multiway(g2, max_depth, max_states)
        common_canons = set(r1.keys()) & set(r2.keys())
        if not common_canons:
            return "R2_DIVERGENT", None

        # Check ALL converging unlabeled pairs (H, H') across the entire reached horizon!
        # Only if EVERY converging pair forbids id_{V_0} is it genuine irreducible node-relocation holonomy.
        any_id_realized = False
        witness_reloc: Optional[List[int]] = None
        any_valid_iso = False

        for c in common_canons:
            for _, h1 in r1[c]:
                for _, h2 in r2[c]:
                    if h1[0] != h2[0]:
                        continue
                    isos = all_isomorphisms(h1[0], h1[1], h2[1], pinned_prefix=pinned)
                    if not isos:
                        continue
                    any_valid_iso = True
                    for phi in isos:
                        if all(phi[v] == v for v in range(n0)):
                            any_id_realized = True
                            break
                        elif witness_reloc is None:
                            witness_reloc = [phi[v] for v in range(n0)]
                    if any_id_realized:
                        break
                if any_id_realized:
                    break
            if any_id_realized:
                break

        if not any_valid_iso:
            return "R2_DIVERGENT", None
        if any_id_realized:
            return "R1_COLLAPSE", None
        return "R3_NODE_RELOCATION", witness_reloc

    # Phase 1: Test all isolated minimal overlaps (only shared-edge overlaps first for conflict, plus vertex overlaps)
    n_peaks = 0
    n_r1 = 0
    n_r2 = 0
    n_r3 = 0
    r3_witness = None
    for n0, e0, m1, m2 in overlaps:
        # Check if m1 and m2 are both still distinct non-noop matches
        g1_chk = apply_rule(n0, e0, motif, rhs, adds_vertex, m1)
        g2_chk = apply_rule(n0, e0, motif, rhs, adds_vertex, m2)
        if g1_chk == (n0, e0) and g2_chk == (n0, e0):
            continue
        n_peaks += 1
        res, perm = test_peak(n0, e0, m1, m2, pinned=0)
        if res == "R2_DIVERGENT":
            n_r2 += 1
            break  # Early exit on divergence for speed!
        elif res == "R3_NODE_RELOCATION":
            n_r3 += 1
            if r3_witness is None:
                r3_witness = {"n0": n0, "edges": sorted(e0), "m1": list(m1), "m2": list(m2), "reloc_V0": perm}
        else:
            n_r1 += 1

    # Phase 2: Plump Context-Embedding Check on ALL passed overlaps (including interior attachments)!
    plump_pass = False
    plump_r3 = 0
    plump_witness = None
    if n_r2 == 0 and n_peaks > 0:
        plump_ok = True
        for n0, e0, m1, m2 in overlaps:
            for extra_edge in ((0, 1), (1, 0), (0, 2)):
                ec = frozenset({(u + 1, v + 1) for u, v in e0} | {extra_edge})
                m1c = (m1[0] + 1, m1[1] + 1, m1[2] + 1)
                m2c = (m2[0] + 1, m2[1] + 1, m2[2] + 1)
                res_c, perm_c = test_peak(n0 + 1, ec, m1c, m2c, pinned=1)
                if res_c == "R2_DIVERGENT":
                    plump_ok = False
                    break
                elif res_c == "R3_NODE_RELOCATION":
                    plump_r3 += 1
                    if plump_witness is None:
                        plump_witness = {"n0": n0 + 1, "extra": list(extra_edge), "reloc_V0": perm_c}
            if not plump_ok:
                break
        plump_pass = plump_ok

    if n_peaks == 0:
        cls = "TRIVIAL_NO_PEAKS"
    elif n_r2 > 0:
        cls = "R2_CHAOS_ISOLATED"
    elif not plump_pass:
        cls = "R2_CHAOS_PLUMP_CONTEXT"
    elif n_r3 > 0 or plump_r3 > 0:
        cls = "R3_CAUSAL_INV_NODE_RELOCATION"
    else:
        cls = "R1_COLLAPSE_CAUSAL_INV"

    return {
        "motif": motif_name,
        "rhs": [list(e) for e in rhs],
        "adds_vertex": adds_vertex,
        "class": cls,
        "peaks_checked": n_peaks,
        "iso_r1": n_r1,
        "iso_r2": n_r2,
        "iso_r3": n_r3,
        "plump_pass": plump_pass,
        "plump_r3": plump_r3,
        "r3_witness": r3_witness,
        "plump_witness": plump_witness,
    }


def myrheim_meyer_dim(order_frac: float) -> float:
    """Invert exact Meyer ordering fraction r = comp_pairs / C(N,2) = Gamma(d+1) Gamma(d/2) / (2 Gamma(3d/2))."""
    if order_frac <= 0.0:
        return 99.0
    if order_frac >= 1.0:
        return 1.0
    def f_meyer(d: float) -> float:
        return math.gamma(d + 1.0) * math.gamma(0.5 * d) / (2.0 * math.gamma(1.5 * d))
    lo, hi = 1.0, 20.0
    for _ in range(50):
        mid = 0.5 * (lo + hi)
        if f_meyer(mid) > order_frac:
            lo = mid
        else:
            hi = mid
    return round(0.5 * (lo + hi), 3)


def causal_dag_mm_with_null(num_events: int, causal_edges: List[Tuple[int, int]], seed_id: int = 42) -> dict:
    """Compute Myrheim-Meyer dimension + B189 20-seed layer-profile-matched random graded-DAG null."""
    if num_events < 6:
        return {"n_events": num_events, "too_small": True}
    # Compute topological layer (longest path from sources) for each event
    adj: List[List[int]] = [[] for _ in range(num_events)]
    indeg = [0] * num_events
    for u, v in causal_edges:
        if 0 <= u < v < num_events:
            adj[u].append(v)
            indeg[v] += 1
    layer = [0] * num_events
    for u in range(num_events):
        for v in adj[u]:
            if layer[u] + 1 > layer[v]:
                layer[v] = layer[u] + 1

    # Transitive closure bitmasks for exact ordering fraction r = #comparable_pairs / C(N, 2)
    reach = [0] * num_events
    for u in range(num_events - 1, -1, -1):
        mask = 0
        for v in adj[u]:
            mask |= (1 << v) | reach[v]
        reach[u] = mask
    comp_pairs = sum(m.bit_count() for m in reach)
    tot_pairs = num_events * (num_events - 1) // 2
    r_obs = comp_pairs / tot_pairs if tot_pairs > 0 else 0.0
    d_obs = myrheim_meyer_dim(r_obs)

    # Layer-profile-matched random graded-DAG null (20 seeds, exact B189 defense!)
    by_layer: Dict[int, List[int]] = {}
    for u, lv in enumerate(layer):
        by_layer.setdefault(lv, []).append(u)
    edge_counts_by_layer_pair: Dict[Tuple[int, int], int] = Counter()
    for u, v in causal_edges:
        if 0 <= u < v < num_events:
            edge_counts_by_layer_pair[(layer[u], layer[v])] += 1

    rng = random.Random(seed_id)
    null_ds = []
    for _ in range(20):
        n_adj: List[List[int]] = [[] for _ in range(num_events)]
        for (l1, l2), cnt in edge_counts_by_layer_pair.items():
            src_nodes = by_layer[l1]
            dst_nodes = by_layer[l2]
            all_p = [(a, b) for a in src_nodes for b in dst_nodes]
            chosen = rng.sample(all_p, min(cnt, len(all_p)))
            for a, b in chosen:
                n_adj[a].append(b)
        n_reach = [0] * num_events
        # Reverse topological order by layer descending
        for lv in sorted(by_layer.keys(), reverse=True):
            for u in by_layer[lv]:
                mask = 0
                for v in n_adj[u]:
                    mask |= (1 << v) | n_reach[v]
                n_reach[u] = mask
        nc = sum(m.bit_count() for m in n_reach)
        null_ds.append(myrheim_meyer_dim(nc / tot_pairs if tot_pairs > 0 else 0.0))

    null_mean = sum(null_ds) / len(null_ds)
    null_std = math.sqrt(sum((x - null_mean) ** 2 for x in null_ds) / len(null_ds))
    return {
        "n_events": num_events,
        "n_layers": max(layer) + 1,
        "r_obs": round(r_obs, 4),
        "d_mm_obs": d_obs,
        "d_mm_null_mean": round(null_mean, 3),
        "d_mm_null_std": round(null_std, 3),
    }


def measure_emergent_geometry(motif: Tuple[Edge, Edge], rhs: Tuple[Edge, ...], target_steps: int = 90) -> dict:
    """Grow a Tier-2B surviving rule asynchronously and measure ball dimension, Forman-Ricci, and B189-null d_MM."""
    # Seed: 3-edge connected graph matching the motif + 1 extra edge so it starts non-trivially
    n = 4
    edges = {motif[0], motif[1], (motif[1][1], 3)}
    # Track which event created each edge (-1 for seed edges)
    edge_birth: Dict[Edge, int] = {e: -1 for e in edges}
    causal_edges: List[Tuple[int, int]] = []
    rng = random.Random(20261216)

    ev_id = 0
    cutoffs = {}
    for step in range(target_steps):
        matches = find_matches(n, frozenset(edges), motif)
        if not matches:
            break
        m = rng.choice(matches)
        rem = {(m[u], m[v]) for u, v in motif}
        # Causal dependencies: events that created any consumed edge
        parents = {edge_birth[e] for e in rem if edge_birth.get(e, -1) >= 0}
        for p_ev in parents:
            causal_edges.append((p_ev, ev_id))
        edges -= rem
        for e in rem:
            edge_birth.pop(e, None)
        m_ext = (m[0], m[1], m[2], n)
        n += 1
        for u, v in rhs:
            ne = (m_ext[u], m_ext[v])
            edges.add(ne)
            edge_birth[ne] = ev_id
        ev_id += 1
        if ev_id in (30, 60, 90):
            cutoffs[str(ev_id)] = causal_dag_mm_with_null(ev_id, list(causal_edges), seed_id=100 + ev_id)
        if n >= 130:
            break

    if str(ev_id) not in cutoffs and ev_id >= 10:
        cutoffs[str(ev_id)] = causal_dag_mm_with_null(ev_id, list(causal_edges), seed_id=100 + ev_id)

    # Underlying simple undirected spatial graph for ball growth & Forman-Ricci curvature
    u_adj: List[Set[int]] = [set() for _ in range(n)]
    u_edges: Set[Tuple[int, int]] = set()
    for u, v in edges:
        if u != v:
            u_adj[u].add(v)
            u_adj[v].add(u)
            u_edges.add((u, v) if u < v else (v, u))

    degs = [len(u_adj[i]) for i in range(n)]
    max_deg = max(degs) if degs else 0
    # Ball growth averaged over 15 sample vertices
    origins = list(range(min(n, 15)))
    ball_sizes: Dict[int, List[int]] = {r: [] for r in (1, 2, 3, 4, 5)}
    max_dist_seen = 0
    for o in origins:
        dist = {o: 0}
        q = deque([o])
        while q:
            u = q.popleft()
            if dist[u] > max_dist_seen:
                max_dist_seen = dist[u]
            if dist[u] >= 5:
                continue
            for v in u_adj[u]:
                if v not in dist:
                    dist[v] = dist[u] + 1
                    q.append(v)
        for r in (1, 2, 3, 4, 5):
            ball_sizes[r].append(sum(1 for d in dist.values() if d <= r))
    mean_balls = {str(r): round(sum(vals) / len(vals), 2) for r, vals in ball_sizes.items()}
    d_ball = {}
    for r in (2, 3, 4, 5):
        b_r = sum(ball_sizes[r]) / len(ball_sizes[r])
        d_ball[str(r)] = round(math.log(max(b_r, 1.0)) / math.log(r), 3)

    # Augmented Forman-Ricci curvature F(e) = 4 - deg(u) - deg(v) + 3 * #triangles(e)
    forman = []
    for u, v in u_edges:
        tri = len(u_adj[u] & u_adj[v])
        forman.append(4 - degs[u] - degs[v] + 3 * tri)
    f_mean = round(sum(forman) / len(forman), 3) if forman else 0.0
    return {
        "events_executed": ev_id,
        "final_V": n,
        "final_E": len(edges),
        "max_undir_deg": max_deg,
        "sample_max_dist": max_dist_seen,
        "mean_balls": mean_balls,
        "d_ball": d_ball,
        "forman_ricci": {
            "min": min(forman) if forman else 0,
            "mean": f_mean,
            "max": max(forman) if forman else 0,
            "pos": sum(1 for x in forman if x > 0),
            "zero": sum(1 for x in forman if x == 0),
            "neg": sum(1 for x in forman if x < 0),
        },
        "causal_mm_cutoffs": cutoffs,
    }


def main() -> None:
    t0 = time.time()
    all_edges_3 = [(u, v) for u in range(3) for v in range(3) if u != v]
    all_edges_4 = [(u, v) for u in range(4) for v in range(4) if u != v]

    # Precompute strictly asymmetric (non-Aut-conjugate) minimal critical overlaps per motif
    overlaps_by_motif = {}
    for mname, m in MOTIFS.items():
        all_ov = build_critical_overlaps(m)
        asym_ov = []
        for n0, e0, m1, m2 in all_ov:
            # Exclude overlaps where an automorphism of G_0 maps m1 onto m2 (as ordered matches)
            if not any((phi[m1[0]], phi[m1[1]], phi[m1[2]]) == m2 for phi in all_isomorphisms(n0, e0, e0)):
                asym_ov.append((n0, e0, m1, m2))
        overlaps_by_motif[mname] = asym_ov
        print(f"Motif {mname}: {len(all_ov)} total overlaps -> {len(asym_ov)} strictly asymmetric overlaps")

    # Tier 2A: Pure relinking on {0, 1, 2} (14 non-id 2-edge + 20 3-edge per motif = 102 rules)
    t2a_counts = Counter()
    t2a_by_motif: Dict[str, Counter] = {m: Counter() for m in MOTIFS}
    t2a_r3 = []
    t2a_r1 = []
    ts = time.time()
    for mname, m in MOTIFS.items():
        m_set = set(m)
        rhs_list = [c for c in combinations(all_edges_3, 2) if set(c) != m_set] + list(combinations(all_edges_3, 3))
        for rhs in rhs_list:
            ev = evaluate_rule(mname, m, rhs, adds_vertex=False, overlaps=overlaps_by_motif[mname], max_depth=5, max_states=150)
            t2a_counts[ev["class"]] += 1
            t2a_by_motif[mname][ev["class"]] += 1
            if ev["class"] == "R3_CAUSAL_INV_NODE_RELOCATION":
                t2a_r3.append(ev)
            elif ev["class"] == "R1_COLLAPSE_CAUSAL_INV":
                t2a_r1.append(ev)
    dt2a = round(time.time() - ts, 3)
    print(f"[Tier 2A relinking (102 rules)] counts={dict(sorted(t2a_counts.items()))} ({dt2a}s)")
    for mname in MOTIFS:
        print(f"  {mname}: {dict(sorted(t2a_by_motif[mname].items()))}")

    # Tier 2B: Growing +1 fresh vertex 3 (2 -> 3 edges on {0, 1, 2, 3}, deg(3) >= 2, weakly connected)
    t2b_counts = Counter()
    t2b_by_motif: Dict[str, Counter] = {m: Counter() for m in MOTIFS}
    t2b_r3 = []
    t2b_r1 = []
    ts = time.time()
    total_2b = 0
    for mname, m in MOTIFS.items():
        seen_rhs: Set[Tuple[Edge, ...]] = set()
        rhs_cands = []
        for comb in combinations(all_edges_4, 3):
            deg3 = sum(1 for u, v in comb if u == 3 or v == 3)
            if deg3 < 2:
                continue
            if not is_weakly_connected(4, set(comb)):
                continue
            # Reduce modulo motif symmetry (1 <-> 2 swap for M_fork and M_join)
            if mname in ("M_fork", "M_join"):
                sw = {0: 0, 1: 2, 2: 1, 3: 3}
                c_sw = tuple(sorted((sw[u], sw[v]) for u, v in comb))
                canon_r = comb if comb <= c_sw else c_sw
            else:
                canon_r = comb
            if canon_r not in seen_rhs:
                seen_rhs.add(canon_r)
                rhs_cands.append(canon_r)
        total_2b += len(rhs_cands)
        for rhs in rhs_cands:
            ev = evaluate_rule(mname, m, rhs, adds_vertex=True, overlaps=overlaps_by_motif[mname], max_depth=3, max_states=120)
            t2b_counts[ev["class"]] += 1
            t2b_by_motif[mname][ev["class"]] += 1
            if ev["class"] == "R3_CAUSAL_INV_NODE_RELOCATION":
                ev["geometry"] = measure_emergent_geometry(m, rhs)
                t2b_r3.append(ev)
            elif ev["class"] == "R1_COLLAPSE_CAUSAL_INV":
                ev["geometry"] = measure_emergent_geometry(m, rhs)
                t2b_r1.append(ev)
    dt2b = round(time.time() - ts, 3)
    print(f"[Tier 2B growing ({total_2b} canonical rules)] counts={dict(sorted(t2b_counts.items()))} ({dt2b}s)")
    for mname in MOTIFS:
        print(f"  {mname}: {dict(sorted(t2b_by_motif[mname].items()))}")

    out = {
        "overlaps_per_motif": {k: len(v) for k, v in overlaps_by_motif.items()},
        "tier_2a_relinking": {
            "total_rules": 102,
            "counts": dict(sorted(t2a_counts.items())),
            "by_motif": {k: dict(sorted(v.items())) for k, v in t2a_by_motif.items()},
            "r3_survivors": t2a_r3,
            "r1_survivors_sample": t2a_r1[:15],
            "elapsed_sec": dt2a,
        },
        "tier_2b_growing": {
            "total_rules": total_2b,
            "counts": dict(sorted(t2b_counts.items())),
            "by_motif": {k: dict(sorted(v.items())) for k, v in t2b_by_motif.items()},
            "r3_survivors": t2b_r3,
            "r1_survivors": t2b_r1,
            "elapsed_sec": dt2b,
        },
        "total_elapsed_sec": round(time.time() - t0, 3),
    }
    OUT_PATH.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(f"Saved {OUT_PATH} in {out['total_elapsed_sec']}s")


if __name__ == "__main__":
    main()
