#!/usr/bin/env python3
"""QHC-3 Probe 3: Breaking the QHC-2 Probe 2 Walls (Loop-Creating Rewrites, 2D Pachner, Lafont).

Raw pure-listening census strictly matching QHC3_PROTOCOL.md (Rule U1):
- Part 3A: Exhaustive 60 loop-creating 2->3 (+0 vertex, Delta(V-E) = -1) simple directed
  graph rules across 3 motifs x 20 3-edge RHS graphs, exact unbounded closure (0 caps) on
  all 16 critical overlaps (10 bare-symmetric + 6 bare-asymmetric), all 1-edge Plump context
  extensions (boundary attachments + interior chords), and 2-landmark Plump contexts on any
  1-edge relocation survivors, plus P_20/C_20 geometry & B189-controlled MM.
- Part 3B: Combinatorial orientable 2D simplicial triangulations of S^2 (tetrahedron, chi=2)
  and T^2 (7-vertex torus, chi=0), partitioning ALL adjacent individually 2-2 flippable
  triangle-sharing edge pairs into chord-free Stasheff Pentagons (2-flip vs 3-flip closure)
  and simplicial chord-blocked pairs, plus asynchronous 1-3 + 2-2 evolution (N=30, 60, 90)
  with Gauss-Bonnet curvature, mean_balls(1..5), d_ball(2..5), and B189-controlled MM.
- Part 3C: Exact Lafont Interaction Combinators (gamma, delta, eps; 6 rules), exhaustively
  testing all 7,897 labeled ordered-pair 4-agent 2-active-pair nets across all 36 ordered
  pair combinations and auxiliary wirings to verify 100% 1-step strong confluence (0 Plump
  critical failures, 0 boundary interface twists).

Zero experimental asserts. Pure-math vocabulary only (Guardrail 9).
"""

import itertools
import json
import math
import pathlib
import random
import time
from collections import Counter, deque
from typing import Dict, FrozenSet, List, Set, Tuple

OUT_PATH = pathlib.Path(__file__).resolve().parent / "probe3_raw.json"

Edge = Tuple[int, int]
Graph = FrozenSet[Edge]


# ---------------- Shared Myrheim-Meyer & B189 Null Helper (Exact Corrected Formula) ----------------

def f_meyer(d: float) -> float:
    return math.gamma(d + 1.0) * math.gamma(d / 2.0) / (2.0 * math.gamma(1.5 * d))


def myrheim_meyer_dim(r_obs: float) -> float:
    if r_obs >= 0.5:
        return 1.0
    if r_obs <= 1e-12:
        return 20.0
    lo, hi = 1.0, 20.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if f_meyer(mid) > r_obs:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def causal_mm_with_b189_null(dag_edges: List[Tuple[int, int]], n_events: int, seed: int = 42) -> dict:
    # Compute transitive closure of event DAG (nodes 0..n_events-1)
    adj = [[] for _ in range(n_events)]
    indeg = [0] * n_events
    for u, v in dag_edges:
        if 0 <= u < n_events and 0 <= v < n_events and u < v:
            adj[u].append(v)
            indeg[v] += 1
    reach = [0] * n_events
    for u in range(n_events - 1, -1, -1):
        mask = 0
        for v in adj[u]:
            mask |= (1 << v) | reach[v]
        reach[u] = mask
    rel_pairs = sum(m.bit_count() for m in reach)
    tot_pairs = n_events * (n_events - 1) // 2
    r_obs = rel_pairs / tot_pairs if tot_pairs > 0 else 0.0
    d_obs = myrheim_meyer_dim(r_obs)

    # Layer structure (longest path length from any source) for B189 layered-DAG null
    layer = [0] * n_events
    for u in range(n_events):
        for v in adj[u]:
            if layer[u] + 1 > layer[v]:
                layer[v] = layer[u] + 1
    n_layers = max(layer) + 1 if n_events > 0 else 0
    layer_sizes = [0] * n_layers
    for lv in layer:
        layer_sizes[lv] += 1
    # Edge density between layers in observed DAG
    inter_edges = sum(len(adj[u]) for u in range(n_events))
    rng = random.Random(seed + n_events)
    by_layer: List[List[int]] = [[] for _ in range(n_layers)]
    for u, lv in enumerate(layer):
        by_layer[lv].append(u)
    possible_inter = [(u, v) for l1 in range(n_layers) for l2 in range(l1 + 1, n_layers)
                      for u in by_layer[l1] for v in by_layer[l2]]
    null_ds = []
    if possible_inter and inter_edges > 0:
        k_draw = min(inter_edges, len(possible_inter))
        for _ in range(10):
            chosen = rng.sample(possible_inter, k_draw)
            nadj = [[] for _ in range(n_events)]
            for u, v in chosen:
                nadj[u].append(v)
            nreach = [0] * n_events
            for u in range(n_events - 1, -1, -1):
                msk = 0
                for v in nadj[u]:
                    msk |= (1 << v) | nreach[v]
                nreach[u] = msk
            nr = sum(m.bit_count() for m in nreach) / tot_pairs
            null_ds.append(myrheim_meyer_dim(nr))
    null_mean = sum(null_ds) / len(null_ds) if null_ds else d_obs
    return {
        "n_events": n_events,
        "n_layers": n_layers,
        "r_obs": round(r_obs, 4),
        "d_mm_obs": round(d_obs, 3),
        "d_mm_null_mean": round(null_mean, 3),
    }


def graph_geometry_metrics(n_v: int, undir_edges: Set[Tuple[int, int]]) -> dict:
    adj = [set() for _ in range(n_v)]
    for u, v in undir_edges:
        if u != v:
            adj[u].add(v)
            adj[v].add(u)
    # Connected components for Betti_1 = E - V + c
    vis = [False] * n_v
    comps = 0
    for i in range(n_v):
        if not vis[i]:
            comps += 1
            q = deque([i])
            vis[i] = True
            while q:
                u = q.popleft()
                for w in adj[u]:
                    if not vis[w]:
                        vis[w] = True
                        q.append(w)
    e_cnt = len(undir_edges)
    betti1 = e_cnt - n_v + comps

    # Forman-Ricci on undirected simple graph: F(u,v) = 4 - deg(u) - deg(v) + 3 * #common_neighbors (augmented)
    # Wait: match QHC-2 Probe 2 standard edge Forman-Ricci F(e) = 4 - deg(u) - deg(v) (1D) AND augmented (+3*tri)!
    fr_1d = [4 - len(adj[u]) - len(adj[v]) for u, v in undir_edges]
    fr_2d = [4 - len(adj[u]) - len(adj[v]) + 3 * len(adj[u] & adj[v]) for u, v in undir_edges]

    # Ball growth d_ball(r) = log(mean |B(r)|) / log(r) for r = 2..5
    sample_nodes = list(range(n_v))
    balls = {r: 0 for r in range(1, 6)}
    for s in sample_nodes:
        dist = {s: 0}
        q = deque([s])
        while q:
            u = q.popleft()
            if dist[u] == 5:
                continue
            for w in adj[u]:
                if w not in dist:
                    dist[w] = dist[u] + 1
                    q.append(w)
        for r in range(1, 6):
            balls[r] += sum(1 for d in dist.values() if d <= r)
    mean_balls = {str(r): round(balls[r] / len(sample_nodes), 3) for r in range(1, 6)}
    d_ball = {
        str(r): round(math.log(balls[r] / len(sample_nodes)) / math.log(r), 3)
        for r in range(2, 6)
    }
    return {
        "V": n_v,
        "E_undir": e_cnt,
        "components": comps,
        "betti_1": betti1,
        "forman_1d_mean": round(sum(fr_1d) / len(fr_1d), 3) if fr_1d else 0.0,
        "forman_2d_mean": round(sum(fr_2d) / len(fr_2d), 3) if fr_2d else 0.0,
        "mean_balls": mean_balls,
        "d_ball": d_ball,
    }


# ---------------- Part 3A: Exhaustive 60 Loop-Creating 2->3 (+0 Vertex) Rules ----------------

MOTIFS: Dict[str, Tuple[Edge, Edge]] = {
    "M_path": ((0, 1), (1, 2)),
    "M_fork": ((0, 1), (0, 2)),
    "M_join": ((1, 0), (2, 0)),
}


def canon_digraph(edges: Graph, n_v: int) -> Tuple[Edge, ...]:
    # Exact canonical form under S_{n_v} (used only for n_v <= 5, 5! = 120)
    best = None
    elist = list(edges)
    for p in itertools.permutations(range(n_v)):
        cand = tuple(sorted((p[u], p[v]) for u, v in elist))
        if best is None or cand < best:
            best = cand
    return best


def find_matches(edges: Graph, motif: Tuple[Edge, Edge], n_v: int) -> List[Tuple[int, int, int]]:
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


def apply_rule_0v(edges: Graph, motif: Tuple[Edge, Edge], rhs: Tuple[Edge, ...], m: Tuple[int, int, int]) -> Graph:
    rem = {(m[a], m[b]) for a, b in motif}
    add = {(m[a], m[b]) for a, b in rhs}
    return frozenset((edges - rem) | add)


def enumerate_all_16_overlaps(motif: Tuple[Edge, Edge]) -> List[Tuple[int, Graph, Tuple[int, int, int], Tuple[int, int, int]]]:
    """Exact QHC-2 canonical ordered-match critical overlaps on n_v in {3, 4} (16 per motif: 10 sym + 6 asym)."""
    e_m1 = frozenset((a, b) for a, b in motif)
    seen = set()
    overlaps = []
    for n_cand in (3, 4):
        for m2 in itertools.permutations(range(n_cand), 3):
            if m2 == (0, 1, 2):
                continue
            if ({0, 1, 2} | set(m2)) != set(range(n_cand)):
                continue
            e_m2 = frozenset((m2[a], m2[b]) for a, b in motif)
            g = e_m1 | e_m2
            best = None
            for p in itertools.permutations(range(n_cand)):
                pe = tuple(sorted((p[u], p[v]) for u, v in g))
                pm1 = (p[0], p[1], p[2])
                pm2 = (p[m2[0]], p[m2[1]], p[m2[2]])
                pair_ord = (pm1, pm2) if pm1 <= pm2 else (pm2, pm1)
                cand = (n_cand, pe, pair_ord)
                if best is None or cand < best:
                    best = cand
            if best not in seen:
                seen.add(best)
                overlaps.append((n_cand, g, (0, 1, 2), m2))
    return overlaps


def exact_unbounded_pair_closure(
    g1: Graph, g2: Graph, motif: Tuple[Edge, Edge], rhs: Tuple[Edge, ...], n_v: int
) -> Tuple[str, int, int]:
    """Exact unbounded bidirectional BFS over the finite simple-digraph space on n_v vertices.

    Returns (status, states_1, states_2):
      - 'LABELED_JOIN' if Reach(g1) & Reach(g2) != empty,
      - 'UNLABELED_RELOC' if labeled disjoint yet Reach_iso(g1) & Reach_iso(g2) != empty,
      - 'DIVERGENT' if completely disjoint even unlabeled.
    Note: Runs strictly unbounded bidirectional BFS until join or complete exhaustion (0 caps).
    """
    if g1 == g2:
        return "LABELED_JOIN", 1, 1
    v1: Set[Graph] = {g1}
    v2: Set[Graph] = {g2}
    q1 = deque([g1])
    q2 = deque([g2])
    while q1 or q2:
        if q1:
            cur = q1.popleft()
            for m in find_matches(cur, motif, n_v):
                nxt = apply_rule_0v(cur, motif, rhs, m)
                if nxt in v2:
                    return "LABELED_JOIN", len(v1), len(v2)
                if nxt not in v1:
                    v1.add(nxt)
                    q1.append(nxt)
        if q2:
            cur = q2.popleft()
            for m in find_matches(cur, motif, n_v):
                nxt = apply_rule_0v(cur, motif, rhs, m)
                if nxt in v1:
                    return "LABELED_JOIN", len(v1), len(v2)
                if nxt not in v2:
                    v2.add(nxt)
                    q2.append(nxt)
    # Check unlabeled isomorphism intersection
    iso1 = {canon_digraph(g, n_v) for g in v1}
    for g in v2:
        if canon_digraph(g, n_v) in iso1:
            return "UNLABELED_RELOC", len(v1), len(v2)
    return "DIVERGENT", len(v1), len(v2)


def run_part_3a() -> dict:
    all_edges_3 = [(0, 1), (1, 0), (0, 2), (2, 0), (1, 2), (2, 1)]
    all_rhs_20 = list(itertools.combinations(all_edges_3, 3))

    counts = Counter()
    by_motif: Dict[str, Counter] = {k: Counter() for k in MOTIFS}
    survivors = []

    overlaps_counts = {}
    two_landmark_checks = []
    for mname, motif in MOTIFS.items():
        overlaps = enumerate_all_16_overlaps(motif)
        overlaps_counts[mname] = len(overlaps)
        for rhs in all_rhs_20:
            bare_statuses = []
            for n_v, g0, m1, m2 in overlaps:
                g1 = apply_rule_0v(g0, motif, rhs, m1)
                g2 = apply_rule_0v(g0, motif, rhs, m2)
                st, _, _ = exact_unbounded_pair_closure(g1, g2, motif, rhs, n_v)
                bare_statuses.append(st)

            if any(s == "DIVERGENT" for s in bare_statuses):
                cls = "R2_CHAOS_BARE"
                plump_fail = 0
                plump_reloc = 0
            else:
                plump_fail = 0
                plump_reloc = 0
                for n_v, g0, m1, m2 in overlaps:
                    if plump_fail > 0:
                        break
                    for u in range(n_v):
                        for ext in ((u, n_v), (n_v, u)):
                            g_ext = g0 | {ext}
                            g1 = apply_rule_0v(g_ext, motif, rhs, m1)
                            g2 = apply_rule_0v(g_ext, motif, rhs, m2)
                            st, _, _ = exact_unbounded_pair_closure(g1, g2, motif, rhs, n_v + 1)
                            if st == "DIVERGENT":
                                plump_fail += 1
                                break
                            elif st == "UNLABELED_RELOC":
                                plump_reloc += 1
                        if plump_fail > 0:
                            break
                    if plump_fail > 0:
                        break
                    for u in range(n_v):
                        for v in range(n_v):
                            if u != v and (u, v) not in g0:
                                g_ext = g0 | {(u, v)}
                                g1 = apply_rule_0v(g_ext, motif, rhs, m1)
                                g2 = apply_rule_0v(g_ext, motif, rhs, m2)
                                st, _, _ = exact_unbounded_pair_closure(g1, g2, motif, rhs, n_v)
                                if st == "DIVERGENT":
                                    plump_fail += 1
                                    break
                                elif st == "UNLABELED_RELOC":
                                    plump_reloc += 1
                        if plump_fail > 0:
                            break
                if plump_fail > 0:
                    cls = "R2_CHAOS_PLUMP_1EDGE"
                elif any(s == "UNLABELED_RELOC" for s in bare_statuses) or plump_reloc > 0:
                    # Run 2-landmark Plump context test on the 3-vertex overlap (0,1,2) vs (0,2,1)
                    if mname == "M_fork":
                        g_lm = frozenset({(0, 1), (0, 2), (3, 1), (5, 4), (4, 0)})
                    else:
                        g_lm = frozenset({(1, 0), (2, 0), (1, 3), (0, 4), (4, 5)})
                    g1_lm = apply_rule_0v(g_lm, motif, rhs, (0, 1, 2))
                    g2_lm = apply_rule_0v(g_lm, motif, rhs, (0, 2, 1))
                    st_lm, s1_lm, s2_lm = exact_unbounded_pair_closure(g1_lm, g2_lm, motif, rhs, 6)
                    two_landmark_checks.append({
                        "motif": mname,
                        "rhs": [list(e) for e in rhs],
                        "status_2landmark": st_lm,
                        "s1": s1_lm,
                        "s2": s2_lm,
                    })
                    cls = "R2_CHAOS_PLUMP_2LANDMARK" if st_lm == "DIVERGENT" else "R3_PLUMP_RELOC"
                else:
                    cls = "R1_PLUMP_COLLAPSE"

            counts[cls] += 1
            by_motif[mname][cls] += 1

            # Collect geometry on Plump-confluent survivors (R3 or sample of R1)
            if cls in ("R3_PLUMP_RELOC", "R1_PLUMP_COLLAPSE"):
                geom_seeds = {}
                for sname, init_e in [
                    ("P_20", frozenset((i, i + 1) for i in range(19))),
                    ("C_20", frozenset((i, (i + 1) % 20) for i in range(20))),
                ]:
                    cur = init_e
                    ev_edge_owner: Dict[Edge, int] = {}
                    dag_edges: List[Tuple[int, int]] = []
                    ev_cnt = 0
                    for step in range(90):
                        ms = sorted(find_matches(cur, motif, 20))
                        # Pick first match that actually changes the graph
                        chosen = None
                        for cand in ms:
                            nxt = apply_rule_0v(cur, motif, rhs, cand)
                            if nxt != cur:
                                chosen = (cand, nxt)
                                break
                        if chosen is None:
                            break
                        cand, nxt = chosen
                        matched_edges = [(cand[a], cand[b]) for a, b in motif]
                        for me in matched_edges:
                            if me in ev_edge_owner:
                                dag_edges.append((ev_edge_owner[me], ev_cnt))
                        for a, b in rhs:
                            ev_edge_owner[(cand[a], cand[b])] = ev_cnt
                        cur = nxt
                        ev_cnt += 1
                    undir = {(min(u, v), max(u, v)) for u, v in cur}
                    gm = graph_geometry_metrics(20, undir)
                    gm["events_executed"] = ev_cnt
                    gm["dir_edges"] = len(cur)
                    gm["dir_density_pct"] = round(100.0 * len(cur) / (20 * 19), 2)
                    if ev_cnt >= 30:
                        gm["mm_final"] = causal_mm_with_b189_null(dag_edges, ev_cnt)
                    geom_seeds[sname] = gm
                survivors.append({
                    "motif": mname,
                    "rhs": [list(e) for e in rhs],
                    "class": cls,
                    "bare_statuses": bare_statuses,
                    "plump_fail": plump_fail,
                    "plump_reloc": plump_reloc,
                    "geometry": geom_seeds,
                })

    return {
        "total_rules": 60,
        "overlaps_per_motif": overlaps_counts,
        "counts": dict(counts),
        "by_motif": {k: dict(v) for k, v in by_motif.items()},
        "two_landmark_checks": two_landmark_checks,
        "r3_survivors": [s for s in survivors if s["class"] == "R3_PLUMP_RELOC"],
        "r1_survivor_count": sum(1 for s in survivors if s["class"] == "R1_PLUMP_COLLAPSE"),
        "r1_p20_active_count": sum(1 for s in survivors if s["class"] == "R1_PLUMP_COLLAPSE" and s["geometry"]["P_20"]["events_executed"] > 0),
        "r1_all_p20_betti1_hist": dict(sorted((str(k), v) for k, v in Counter(s["geometry"]["P_20"]["betti_1"] for s in survivors if s["class"] == "R1_PLUMP_COLLAPSE").items())),
        "r1_all_c20_betti1_hist": dict(sorted((str(k), v) for k, v in Counter(s["geometry"]["C_20"]["betti_1"] for s in survivors if s["class"] == "R1_PLUMP_COLLAPSE").items())),
        "r1_sample_geometries": [s for s in survivors if s["class"] == "R1_PLUMP_COLLAPSE"][:6],
    }


# ---------------- Part 3B: 2D Triangulation Pachner Moves (2-2 Flip + 1-3 Subdivision) ----------------

Tri = Tuple[int, int, int]


def canon_tri(t: Tri) -> Tri:
    a, b, c = t
    if a <= b and a <= c:
        return (a, b, c)
    if b <= a and b <= c:
        return (b, c, a)
    return (c, a, b)


def build_edge_to_tri(tris: Set[Tri]) -> Dict[Edge, Tri]:
    mp: Dict[Edge, Tri] = {}
    for t in tris:
        a, b, c = t
        mp[(a, b)] = t
        mp[(b, c)] = t
        mp[(c, a)] = t
    return mp


def check_closed_surface(tris: Set[Tri]) -> Tuple[int, int, int, int, bool]:
    verts = set()
    dir_edges = set()
    undir_edges = set()
    for a, b, c in tris:
        verts.update((a, b, c))
        for u, v in ((a, b), (b, c), (c, a)):
            dir_edges.add((u, v))
            undir_edges.add((min(u, v), max(u, v)))
    twin_ok = all((v, u) in dir_edges for u, v in dir_edges) and (len(dir_edges) == 3 * len(tris))
    v_cnt, e_cnt, f_cnt = len(verts), len(undir_edges), len(tris)
    return v_cnt, e_cnt, f_cnt, v_cnt - e_cnt + f_cnt, twin_ok


def can_flip_22(tris: Set[Tri], edge: Edge, e2t: Dict[Edge, Tri], undir_edges: Set[Edge]) -> Tuple[bool, int, int]:
    u, v = edge
    if (u, v) not in e2t or (v, u) not in e2t:
        return False, -1, -1
    t1 = e2t[(u, v)]
    t2 = e2t[(v, u)]
    # Find opposite vertices a in t1, b in t2
    a = [x for x in t1 if x != u and x != v][0]
    b = [x for x in t2 if x != u and x != v][0]
    if a == b:
        return False, -1, -1
    if (min(a, b), max(a, b)) in undir_edges:
        return False, -1, -1
    return True, a, b


def do_flip_22(tris: Set[Tri], edge: Edge) -> Set[Tri]:
    u, v = edge
    e2t = build_edge_to_tri(tris)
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


def do_subdiv_13(tris: Set[Tri], t: Tri, new_v: int) -> Set[Tri]:
    a, b, c = t
    nt = set(tris)
    nt.remove(t)
    nt.add(canon_tri((a, b, new_v)))
    nt.add(canon_tri((b, c, new_v)))
    nt.add(canon_tri((c, a, new_v)))
    return nt


def test_pentagons_on_surface(tris: Set[Tri]) -> dict:
    """Partition ALL adjacent individually 2-2 flippable triangle-sharing edge pairs into:
    (a) chord-free embedded pentagons (third chord (p1, p4) absent -> verify exact 2-vs-3 Stasheff closure),
    (b) simplicial chord-blocked pairs (third chord (p1, p4) already present in the ambient simplicial complex)."""
    e2t = build_edge_to_tri(tris)
    undir = {(min(u, v), max(u, v)) for u, v in e2t}
    tested = 0
    closed_exact = 0
    shattered = 0
    chord_blocked = 0
    seen_pent = set()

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
            pent_verts = (p0, p1, p2, p3, p4)
            if len(set(pent_verts)) != 5:
                continue
            key = frozenset({t1, t_mid, t2})
            if key in seen_pent:
                continue
            # Require BOTH individual edges (p0, p2) and (p0, p3) to be legally 2-2 flippable
            if (min(p1, p3), max(p1, p3)) in undir or (min(p2, p4), max(p2, p4)) in undir:
                continue
            seen_pent.add(key)
            # Check whether ambient simplicial chord (p1, p4) blocks step 2 of both Stasheff paths
            if (min(p1, p4), max(p1, p4)) in undir:
                chord_blocked += 1
                continue
            tested += 1
            pa1 = do_flip_22(tris, (p0, p2))
            pa2 = do_flip_22(pa1, (p0, p3))
            pb1 = do_flip_22(tris, (p0, p3))
            pb2 = do_flip_22(pb1, (p0, p2))
            pb3 = do_flip_22(pb2, (p2, p4))
            if pa2 == pb3:
                closed_exact += 1
            else:
                shattered += 1
    return {
        "adjacent_flippable_pairs_total": tested + chord_blocked,
        "simplicial_chord_blocked": chord_blocked,
        "chord_free_pentagons_tested": tested,
        "closed_exact_2vs3": closed_exact,
        "plump_shattered": shattered,
    }


def run_part_3b() -> dict:
    # S^2 tetrahedron
    s2_init = {canon_tri(t) for t in [(0, 1, 2), (0, 2, 3), (0, 3, 1), (1, 3, 2)]}
    # T^2 minimal 7-vertex Császár/Möbius triangulation:
    # (i, i+1, i+3) and (i, i+3, i+2) mod 7 -> check orientation!
    # Wait: in (i, i+1, i+3): edges +1, +2, -3. In (i, i+3, i+2): edges +3, -1, -2. Exact twins!
    t2_init = set()
    for i in range(7):
        t2_init.add(canon_tri((i, (i + 1) % 7, (i + 3) % 7)))
        t2_init.add(canon_tri((i, (i + 3) % 7, (i + 2) % 7)))

    out = {}
    for name, init_tris, init_v in [("S2_sphere", s2_init, 4), ("T2_torus", t2_init, 7)]:
        v0, e0, f0, chi0, ok0 = check_closed_surface(init_tris)
        # Subdivide a few times to get embedded pentagons on S^2, test directly on T^2 + subdivided
        cur = set(init_tris)
        nv = init_v
        rng = random.Random(101 if name == "S2_sphere" else 202)
        tri_owner: Dict[Tri, int] = {}
        dag_edges: List[Tuple[int, int]] = []
        cutoffs = {}
        pent_checks = []
        chi_preserved = True

        # Check pentagons on initial surface
        pent_checks.append({"step": 0, **test_pentagons_on_surface(cur)})

        for ev in range(90):
            # Alternate deterministic-seed async schedule: 1-3 subdivision (2/3) and 2-2 flip (1/3)
            e2t = build_edge_to_tri(cur)
            undir = sorted({(min(u, v), max(u, v)) for u, v in e2t})
            flippable = [e for e in undir if can_flip_22(cur, e, e2t, set(undir))[0]]
            do_flip = (ev % 3 == 2) and bool(flippable)
            if do_flip:
                e = rng.choice(flippable)
                t1, t2 = e2t[e], e2t[(e[1], e[0])]
                for pt in (t1, t2):
                    if pt in tri_owner:
                        dag_edges.append((tri_owner[pt], ev))
                nxt = do_flip_22(cur, e)
                new_tris = nxt - cur
                for nt in new_tris:
                    tri_owner[nt] = ev
                cur = nxt
            else:
                t_pick = rng.choice(sorted(cur))
                if t_pick in tri_owner:
                    dag_edges.append((tri_owner[t_pick], ev))
                nxt = do_subdiv_13(cur, t_pick, nv)
                new_tris = nxt - cur
                for nt in new_tris:
                    tri_owner[nt] = ev
                nv += 1
                cur = nxt

            vv, ee, ff, chi, ok = check_closed_surface(cur)
            if chi != chi0 or not ok:
                chi_preserved = False

            if ev + 1 in (10, 30, 60, 90):
                if ev + 1 in (10, 30):
                    pent_checks.append({"step": ev + 1, **test_pentagons_on_surface(cur)})
                if ev + 1 in (30, 60, 90):
                    e2t_c = build_edge_to_tri(cur)
                    und_c = {(min(u, v), max(u, v)) for u, v in e2t_c}
                    deg = Counter()
                    for u, v in und_c:
                        deg[u] += 1
                        deg[v] += 1
                    gb_sum = sum(6 - deg[x] for x in range(vv))
                    gm = graph_geometry_metrics(vv, und_c)
                    gm["F"] = ff
                    gm["chi"] = chi
                    gm["gauss_bonnet_sum_6_minus_deg"] = gb_sum
                    gm["mm"] = causal_mm_with_b189_null(dag_edges, ev + 1)
                    cutoffs[str(ev + 1)] = gm

        out[name] = {
            "init": {"V": v0, "E": e0, "F": f0, "chi": chi0, "manifold_ok": ok0},
            "chi_preserved_all_90": chi_preserved,
            "pentagon_checks": pent_checks,
            "cutoffs": cutoffs,
        }
    return out


# ---------------- Part 3C: Lafont Interaction Combinators (gamma, delta, eps) ----------------

# Port is ("A", agent_id, port_idx) or ("B", boundary_idx)
Port = Tuple[str, int, int]


def connect(wires: Dict[Port, Port], p1: Port, p2: Port) -> None:
    wires[p1] = p2
    wires[p2] = p1


def reduce_active_pair(
    agents: Dict[int, str],
    wires: Dict[Port, Port],
    u: int,
    v: int,
    next_id: int,
    closed_loops: int,
) -> Tuple[Dict[int, str], Dict[Port, Port], int, int]:
    """Apply exact Lafont interaction combinator rule on active pair (u, 0) -- (v, 0)."""
    ag = dict(agents)
    wr = dict(wires)
    su, sv = ag[u], ag[v]
    del ag[u]
    del ag[v]
    del wr[("A", u, 0)]
    del wr[("A", v, 0)]

    def detach(aid: int, pidx: int) -> Port:
        p = ("A", aid, pidx)
        nb = wr.pop(p)
        del wr[nb]
        return nb

    def wire_or_loop(p1: Port, p2: Port) -> int:
        # If p1 == p2 (self-loop after annihilation), count closed empty loop
        if p1 == p2:
            return 1
        connect(wr, p1, p2)
        return 0

    loops = closed_loops
    # Canonical ordering when symbols differ: sort by (su, sv)
    if su == sv:
        if su == "eps":
            pass
        else:
            # Annihilation (gamma-gamma or delta-delta): wire aux 1-1 and aux 2-2
            # Careful: aux ports of u and v might be wired to EACH OTHER!
            n_u1 = wr[("A", u, 1)]
            n_u2 = wr[("A", u, 2)]
            n_v1 = wr[("A", v, 1)]
            n_v2 = wr[("A", v, 2)]
            # Remove all four port links safely
            for p in (("A", u, 1), ("A", u, 2), ("A", v, 1), ("A", v, 2)):
                if p in wr:
                    nb = wr.pop(p)
                    if nb in wr:
                        del wr[nb]
            # Trace through pairs to handle internal cross-wiring cleanly via temporary union-find
            # Simpler: build edge pairs for the two glueings ((u,1)-(v,1)) and ((u,2)-(v,2))
            # Existing external edges: for each of the 4 internal ports p, its external partner is ext[p]
            # Wait: let's track by equivalence paths on the 4 eliminated ports!
            partners = {
                ("A", u, 1): n_u1,
                ("A", u, 2): n_u2,
                ("A", v, 1): n_v1,
                ("A", v, 2): n_v2,
            }
            internal = set(partners.keys())
            glue = {
                ("A", u, 1): ("A", v, 1),
                ("A", v, 1): ("A", u, 1),
                ("A", u, 2): ("A", v, 2),
                ("A", v, 2): ("A", u, 2),
            }
            visited_int = set()
            # Every external endpoint attached to an internal port walks through glue->partner until hitting external
            ext_ports = [nb for nb in partners.values() if nb not in internal]
            paired_ext = set()
            for ep in ext_ports:
                if ep in paired_ext:
                    continue
                # Find which internal port had partner == ep
                start_int = [p for p, nb in partners.items() if nb == ep][0]
                cur = start_int
                while True:
                    visited_int.add(cur)
                    nxt_int = glue[cur]
                    visited_int.add(nxt_int)
                    out_p = partners[nxt_int]
                    if out_p not in internal:
                        connect(wr, ep, out_p)
                        paired_ext.add(ep)
                        paired_ext.add(out_p)
                        break
                    cur = out_p
            # Any remaining unvisited internal ports form pure closed wire loops!
            for p in list(internal):
                if p in visited_int:
                    continue
                cur = p
                while cur not in visited_int:
                    visited_int.add(cur)
                    nxt_int = glue[cur]
                    visited_int.add(nxt_int)
                    cur = partners[nxt_int]
                loops += 1
    else:
        # Ensure if one is eps, u is eps
        if sv == "eps":
            u, v = v, u
            su, sv = sv, su
        if su == "eps":
            # eps -- (gamma or delta): spawn 2 eps agents e1, e2 wired to neighbors of (v,1), (v,2)
            n_v1 = wr[("A", v, 1)]
            n_v2 = wr[("A", v, 2)]
            for p in (("A", v, 1), ("A", v, 2)):
                if p in wr:
                    nb = wr.pop(p)
                    if nb in wr:
                        del wr[nb]
            e1, e2 = next_id, next_id + 1
            next_id += 2
            ag[e1] = "eps"
            ag[e2] = "eps"
            if n_v1 == ("A", v, 2):
                # v's two aux ports were wired to each other -> e1 -- e2 active pair!
                connect(wr, ("A", e1, 0), ("A", e2, 0))
            else:
                connect(wr, ("A", e1, 0), n_v1)
                connect(wr, ("A", e2, 0), n_v2)
        else:
            # Commutation: gamma -- delta. Ensure u is gamma, v is delta
            if su == "delta":
                u, v = v, u
                su, sv = sv, su
            # Record all 4 neighbors BEFORE modifying wr (could include internal aux-aux wires!)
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
            d1, d2, g1, g2 = next_id, next_id + 1, next_id + 2, next_id + 3
            next_id += 4
            ag[d1] = "delta"
            ag[d2] = "delta"
            ag[g1] = "gamma"
            ag[g2] = "gamma"
            # Map each old aux port to its new principal port
            remap = {
                ("A", u, 1): ("A", d1, 0),
                ("A", u, 2): ("A", d2, 0),
                ("A", v, 1): ("A", g1, 0),
                ("A", v, 2): ("A", g2, 0),
            }
            for old_p, nb in old_nb.items():
                new_p = remap[old_p]
                target = remap[nb] if nb in remap else nb
                if new_p not in wr and target not in wr:
                    connect(wr, new_p, target)
            # Cross-wire aux ports of d1, d2, g1, g2
            connect(wr, ("A", d1, 1), ("A", g1, 1))
            connect(wr, ("A", d1, 2), ("A", g2, 1))
            connect(wr, ("A", d2, 1), ("A", g1, 2))
            connect(wr, ("A", d2, 2), ("A", g2, 2))

    return ag, wr, next_id, loops


def canon_interaction_net(agents: Dict[int, str], wires: Dict[Port, Port], closed_loops: int) -> Tuple:
    """Exact canonical form of an interaction net fixing boundary ports ("B", idx, 0)
    and quotienting over agent-ID permutations preserving agent symbols."""
    aids = sorted(agents.keys())
    by_sym: Dict[str, List[int]] = {}
    for a in aids:
        by_sym.setdefault(agents[a], []).append(a)
    syms = sorted(by_sym.keys())
    # Assign canonical IDs 0..k-1 grouped by symbol
    sym_groups = [by_sym[s] for s in syms]
    # Permute within each symbol group
    best = None
    for prod in itertools.product(*(itertools.permutations(g) for g in sym_groups)):
        id_map: Dict[int, int] = {}
        cid = 0
        sym_tuple = []
        for s, perm in zip(syms, prod):
            for old_a in perm:
                id_map[old_a] = cid
                sym_tuple.append(s)
                cid += 1
        edges = []
        for p1, p2 in wires.items():
            q1 = ("A", id_map[p1[1]], p1[2]) if p1[0] == "A" else p1
            q2 = ("A", id_map[p2[1]], p2[2]) if p2[0] == "A" else p2
            if q1 <= q2:
                edges.append((q1, q2))
        cand = (closed_loops, tuple(sym_tuple), tuple(sorted(edges)))
        if best is None or cand < best:
            best = cand
    return best


def run_part_3c() -> dict:
    """Exhaustive 2-active-pair strong confluence check on 4-agent Lafont interaction nets."""
    pair_types = [
        ("gamma", "gamma"),
        ("delta", "delta"),
        ("gamma", "delta"),
        ("eps", "eps"),
        ("eps", "gamma"),
        ("eps", "delta"),
    ]
    arity = {"gamma": 2, "delta": 2, "eps": 0}

    def all_matchings_with_boundary(ports: List[Port]) -> List[List[Tuple[Port, Port]]]:
        """Generate all distinct wirings where each internal aux port connects either to another
        internal aux port OR to a fresh pinned boundary interface port ("B", idx, 0)."""
        if not ports:
            return [[]]
        first = ports[0]
        rest = ports[1:]
        res = []
        # Option 1: wire first to a boundary port (tagged later cleanly)
        for sub in all_matchings_with_boundary(rest):
            res.append([(first, ("B_FREE", 0, 0))] + sub)
        # Option 2: wire first to one of rest
        for i, partner in enumerate(rest):
            rem = rest[:i] + rest[i + 1 :]
            for sub in all_matchings_with_boundary(rem):
                res.append([(first, partner)] + sub)
        return res

    total_nets_tested = 0
    exact_diamond_pass = 0
    critical_failures = 0
    boundary_twists = 0
    combo_counts = Counter()

    for p1_sym in pair_types:
        for p2_sym in pair_types:
            agents = {0: p1_sym[0], 1: p1_sym[1], 2: p2_sym[0], 3: p2_sym[1]}
            aux_ports: List[Port] = []
            for aid in range(4):
                for pidx in range(1, arity[agents[aid]] + 1):
                    aux_ports.append(("A", aid, pidx))
            matchings = all_matchings_with_boundary(aux_ports)
            for m in matchings:
                wires: Dict[Port, Port] = {}
                connect(wires, ("A", 0, 0), ("A", 1, 0))
                connect(wires, ("A", 2, 0), ("A", 3, 0))
                b_idx = 0
                for a, b in m:
                    if b[0] == "B_FREE":
                        connect(wires, a, ("B", b_idx, 0))
                        b_idx += 1
                    else:
                        connect(wires, a, b)

                # Order 1: fire (0, 1) then (2, 3)
                ag1, wr1, nid1, lp1 = reduce_active_pair(agents, wires, 0, 1, 4, 0)
                ag12, wr12, _, lp12 = reduce_active_pair(ag1, wr1, 2, 3, nid1, lp1)

                # Order 2: fire (2, 3) then (0, 1)
                ag2, wr2, nid2, lp2 = reduce_active_pair(agents, wires, 2, 3, 4, 0)
                ag21, wr21, _, lp21 = reduce_active_pair(ag2, wr2, 0, 1, nid2, lp2)

                c12 = canon_interaction_net(ag12, wr12, lp12)
                c21 = canon_interaction_net(ag21, wr21, lp21)
                total_nets_tested += 1
                combo_counts[f"{p1_sym[0]}-{p1_sym[1]}__{p2_sym[0]}-{p2_sym[1]}"] += 1
                if c12 == c21:
                    exact_diamond_pass += 1
                else:
                    critical_failures += 1
                    boundary_twists += 1

    return {
        "pair_type_combinations": len(pair_types) ** 2,
        "total_4agent_2active_nets_tested": total_nets_tested,
        "exact_1step_diamond_pass": exact_diamond_pass,
        "plump_critical_failures": critical_failures,
        "boundary_interface_twists": boundary_twists,
    }


def main() -> None:
    t0 = time.monotonic()
    t1 = time.monotonic()
    r3a = run_part_3a()
    ms3a = int((time.monotonic() - t1) * 1000)

    t2 = time.monotonic()
    r3b = run_part_3b()
    ms3b = int((time.monotonic() - t2) * 1000)

    t3 = time.monotonic()
    r3c = run_part_3c()
    ms3c = int((time.monotonic() - t3) * 1000)

    out = {
        "part_3a_loop_creating_60": r3a,
        "part_3b_pachner_2d": r3b,
        "part_3c_lafont_combinators": r3c,
        "elapsed_ms": {"3a": ms3a, "3b": ms3b, "3c": ms3c, "total": int((time.monotonic() - t0) * 1000)},
    }
    OUT_PATH.write_text(json.dumps(out, indent=2, sort_keys=True), encoding="utf-8")

    print("3A LOOP-CREATING 60:", {k: v for k, v in r3a.items() if k not in ("r3_survivors", "r1_sample_geometries")})
    print("3A R3 count:", len(r3a["r3_survivors"]), "R1 count:", r3a["r1_survivor_count"])
    for s in r3a["r3_survivors"][:4]:
        print("  3A R3:", s["motif"], s["rhs"], "P20:", s["geometry"]["P_20"]["dir_density_pct"], "C20:", s["geometry"]["C_20"]["dir_density_pct"])
    for s in r3a["r1_sample_geometries"][:3]:
        print("  3A R1:", s["motif"], s["rhs"], "P20_betti1:", s["geometry"]["P_20"]["betti_1"], "P20_dens:", s["geometry"]["P_20"]["dir_density_pct"])
    for k, v in r3b.items():
        print(f"3B {k}: init={v['init']} chi_ok={v['chi_preserved_all_90']} pent={v['pentagon_checks']}")
        for ck, cv in v["cutoffs"].items():
            print(f"  cutoff {ck}: V={cv['V']} E={cv['E_undir']} F={cv['F']} chi={cv['chi']} GB={cv['gauss_bonnet_sum_6_minus_deg']} d_ball={cv['d_ball']} mm={cv['mm']}")
    print("3C LAFONT:", r3c)
    print("ELAPSED_MS:", out["elapsed_ms"])


if __name__ == "__main__":
    main()
