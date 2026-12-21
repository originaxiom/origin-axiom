#!/usr/bin/env python3
"""QHC-7 Probe 2: Directed Foliated (1+1)D Triangulations, Defect-Collision Wakes, & Lightcone Back-Reaction.

Pure-listening Notebook Room script (Guardrails 7-11, zero experimental asserts):
Part 2A:
  - Foliated (1+1)D cylinder (L=32, T=16, V=544, F=1,024) with Z_3, S_3, A_4 connections.
  - Strict future-cone no-signaling check: local defect & gauge perturbation at (16, 4)
    produces strictly 0 holonomy changes on every triangle outside J^+(16, 4).
  - Exhaustive counter-moving defect collision census across all non-trivial pairs in
    Z_3 (4 pairs), S_3 (25 pairs), and A_4 (121 pairs): commutator wake [c_L, c_R] != 1.
Part 2B:
  - Dynamic growing foliated (1+1)D cylinder (T=24 layers, L_0=16 -> L_24=40) with
    speed-1 local causal chord-flip smoothing (1 local UD<->DU pass per layer, Delta E_curv < 0)
    and topological worldline pinning on surviving defects (t_coll=6, x_coll=8).
  - Five scenarios compared side-by-side:
      Flat_Foliated, Abelian_Z3_Collision, NonAbelian_S3_Collision,
      NonAbelian_A4_Collision, Static_Z3_Worldline_Control (Mirage Kill M2).
"""

import itertools
import json
import pathlib
import time
from collections import deque
from typing import Dict, List, Set, Tuple

OUT_PATH = pathlib.Path(__file__).resolve().parent.joinpath("probe2_raw.json")


class FiniteGroup:
    def __init__(self, name: str, mul: List[List[int]]) -> None:
        self.name = name
        self.n = len(mul)
        self.mul = mul
        self.inv = [0] * self.n
        for a in range(self.n):
            for b in range(self.n):
                if mul[a][b] == 0:
                    self.inv[a] = b
                    break

    def comm(self, a: int, b: int) -> int:
        # a^-1 b^-1 a b
        return self.mul[self.mul[self.inv[a]][self.inv[b]]][self.mul[a][b]]


def make_cyclic(n: int, name: str) -> FiniteGroup:
    return FiniteGroup(name, [[(a + b) % n for b in range(n)] for a in range(n)])


def make_perm_group(name: str, elems: List[Tuple[int, ...]]) -> FiniteGroup:
    idx = {p: i for i, p in enumerate(elems)}
    n = len(elems)
    mul = [[0] * n for _ in range(n)]
    for i, p in enumerate(elems):
        for j, q in enumerate(elems):
            comp = tuple(p[q[k]] for k in range(len(p)))
            mul[i][j] = idx[comp]
    return FiniteGroup(name, mul)


def make_groups_p2() -> Dict[str, FiniteGroup]:
    z3 = make_cyclic(3, "Z_3")
    s3_elems = sorted(itertools.permutations(range(3)))
    s3 = make_perm_group("S_3", s3_elems)

    def is_even(p: Tuple[int, ...]) -> bool:
        inv = sum(1 for i in range(len(p)) for j in range(i + 1, len(p)) if p[i] > p[j])
        return (inv % 2) == 0

    a4_elems = sorted(p for p in itertools.permutations(range(4)) if is_even(p))
    a4 = make_perm_group("A_4", a4_elems)
    return {"Z_3": z3, "S_3": s3, "A_4": a4}


def run_part2a(groups: Dict[str, FiniteGroup]) -> Dict:
    L = 32
    T = 16
    # Vertices: (x, t), 0 <= x < L, 0 <= t <= T
    # Triangles in layer t (0 <= t < T):
    #   U(x, t) = ((x, t), ((x+1)%L, t), (x, t+1))
    #   D(x, t) = ((x, t+1), ((x+1)%L, t+1), ((x+1)%L, t))
    # Forward edges from (x, t): (x, t+1) and ((x-1)%L, t+1)
    def future_cone(x0: int, t0: int) -> Set[Tuple[int, int]]:
        vis: Set[Tuple[int, int]] = {(x0, t0)}
        q = deque([(x0, t0)])
        while q:
            x, t = q.popleft()
            if t >= T:
                continue
            for nx in (x, (x - 1) % L):
                nv = (nx, t + 1)
                if nv not in vis:
                    vis.add(nv)
                    q.append(nv)
        return vis

    x0, t0 = 16, 4
    cone = future_cone(x0, t0)

    # All triangles
    tris: List[Tuple[Tuple[int, int], Tuple[int, int], Tuple[int, int]]] = []
    for t in range(T):
        for x in range(L):
            tris.append(((x, t), ((x + 1) % L, t), (x, t + 1)))
            tris.append(((x, t + 1), ((x + 1) % L, t + 1), ((x + 1) % L, t)))

    outside_tris = [tr for tr in tris if tr[0] not in cone and tr[1] not in cone and tr[2] not in cone]

    no_signaling = {}
    collision_census = {}

    for gname in ("Z_3", "S_3", "A_4"):
        G = groups[gname]
        # Trivial connection g(u -> v) = 0; inject defect on forward edge (16, 4) -> (16, 5)
        # and deterministic non-trivial gauge h(v) on all vertices strictly inside cone
        edges: Dict[Tuple[Tuple[int, int], Tuple[int, int]], int] = {}
        for a, b, c in tris:
            for u, v in ((a, b), (b, c), (c, a)):
                edges[(u, v)] = 0
                edges[(v, u)] = 0

        # Defect injection on edge ((16, 4), (16, 5)) inside cone
        defect_g = 1
        edges[((x0, t0), (x0, t0 + 1))] = defect_g
        edges[((x0, t0 + 1), (x0, t0))] = G.inv[defect_g]

        # Apply gauge transformation h(v) for v in cone (h = 0 outside cone)
        gauge: Dict[Tuple[int, int], int] = {}
        for x, t in cone:
            gauge[(x, t)] = ((x * 5 + t * 3 + 1) % (G.n - 1)) + 1

        def eff_edge(u: Tuple[int, int], v: Tuple[int, int]) -> int:
            hu = gauge.get(u, 0)
            hv = gauge.get(v, 0)
            return G.mul[G.mul[G.inv[hu]][edges[(u, v)]]][hv]

        outside_changed = 0
        inside_nonflat = 0
        for a, b, c in tris:
            hol = G.mul[G.mul[eff_edge(a, b)][eff_edge(b, c)]][eff_edge(c, a)]
            if a not in cone and b not in cone and c not in cone:
                if hol != 0:
                    outside_changed += 1
            else:
                if hol != 0:
                    inside_nonflat += 1

        no_signaling[gname] = {
            "V": L * (T + 1),
            "F": len(tris),
            "cone_vertices": len(cone),
            "outside_triangles": len(outside_tris),
            "outside_holonomy_changes": outside_changed,
            "inside_nonflat_triangles": inside_nonflat,
        }

        # Exhaustive counter-moving collision census over all non-trivial pairs (c_L, c_R)
        total_pairs = 0
        nonzero_wakes = 0
        distinct_wakes: Set[int] = set()
        for cL in range(1, G.n):
            for cR in range(1, G.n):
                total_pairs += 1
                w = G.comm(cL, cR)
                if w != 0:
                    nonzero_wakes += 1
                    distinct_wakes.add(w)
        collision_census[gname] = {
            "group_order": G.n,
            "nontrivial_pairs": total_pairs,
            "nonzero_commutator_wakes": nonzero_wakes,
            "distinct_nonzero_wake_charges": len(distinct_wakes),
        }

    return {"no_signaling": no_signaling, "collision_census": collision_census}


def run_foliated_growth_scenario(
    name: str, pinned_from_t: int, x_coll: int, T_layers: int = 24, L0: int = 16
) -> Dict:
    """Grow a (1+1)D foliated cylinder (T_layers=24, L_0=16 -> L_24=40) with speed-1
    local causal chord-flip smoothing (1 non-overlapping UD<->DU pass per layer) and
    topological worldline pinning starting at (x_coll, pinned_from_t) if pinned_from_t >= 0.

    Each layer t -> t+1 has a ring of L_t vertices on slice t and L_{t+1} = L_t + 1 on slice t+1.
    Represent layer t by the exact list of step types of length (L_t + L_{t+1}):
      'U' advances on slice t (bottom), 'D' advances on slice t+1 (top).
    Before growth-perturbation, base strip alternates 'U','D' with 1 extra 'D' placed at
    deterministic blind index pos_t = (t * 7 + 3) % L_t.
    Then 1 local speed-1 pass scans pairs (pos, pos+1) around the strip:
      a 'UD' <-> 'DU' swap moves 1 timelike edge between adjacent vertices (i, t) and (i+1, t)
      (preserving L_t, L_{t+1}, and foliation!), accepted iff it strictly decreases local
      vertex degree imbalance (deg_down(i,t) + deg_up(i,t) - 4)^2 + (deg_down(i+1,t) + deg_up(i+1,t) - 4)^2
      AND neither involved bottom vertex is pinned by a surviving defect worldline!
    """
    # Track vertex degrees on each slice t = 0..T_layers
    # Slice t has L_t = L0 + t vertices.
    # For each slice t, store deg_down[t][i] (incoming from t-1) and deg_up[t][i] (outgoing to t+1).
    deg_down: List[List[int]] = [[2] * L0]
    deg_up: List[List[int]] = []
    # Also track forward edges from each vertex (i, t) -> list of (j, t+1) for exact future cone!
    fwd_edges: Dict[Tuple[int, int], List[Tuple[int, int]]] = {}
    pin_worldline: Dict[int, int] = {}

    cur_pin = x_coll
    total_flips = 0

    for t in range(T_layers):
        Lt = L0 + t
        Lnext = Lt + 1
        # Build base step sequence: for each bottom vertex i in 0..Lt-1, emit 'D' then 'U',
        # PLUS one extra 'D' at blind deterministic index pos_t = (t * 7 + 3) % Lt
        # (and a second deterministic curvature bump at pos2 = (t * 5 + 2) % Lt: move 1 'D' from
        #  (pos2 + 1)%Lt to pos2 so the slice has genuine local curvature fluctuations to relax!).
        # Keep strictly zero-parameter and independent of defect position!
        d_counts = [1] * Lt
        pos_t = (t * 7 + 3) % Lt
        d_counts[pos_t] += 1
        # Deterministic bump: transfer 1 'D' from (pos2 + 1) to pos2 if d_counts[(pos2+1)%Lt] > 0
        pos2 = (t * 5 + 2) % Lt
        nxt2 = (pos2 + 1) % Lt
        if d_counts[nxt2] > 0:
            d_counts[pos2] += 1
            d_counts[nxt2] -= 1

        # Bottom vertex i has deg_up(i) = 1 + d_counts[i] (since 1 'U' step + d_counts[i] 'D' steps at i?
        # Let us derive exact degrees from the step word!)
        # In a cyclic strip word of U's and D's:
        #   - Each 'U' advances bottom index i -> i+1 (keeping top index j fixed), creating an upward triangle
        #     connecting (i, t), (i+1, t), (j, t+1) -> edges ((i,t),(j,t+1)) and ((i+1,t),(j,t+1)).
        #   - Each 'D' advances top index j -> j+1 (keeping bottom index i fixed), creating a downward triangle
        #     connecting (j, t+1), (j+1, t+1), (i, t) -> edges ((i,t),(j,t+1)) and ((i,t),(j+1,t+1)).
        # Therefore:
        #   deg_up(i, t) = 1 + (# of 'D' steps while bottom index == i) = 1 + d_counts[i]
        #   deg_down(j, t+1) = 1 + (# of 'U' steps while top index == j)
        # Check sum: sum_i (1 + d_counts[i]) = Lt + sum d_counts = Lt + Lnext (EXACT!).

        # Track pinned vertex on slice t if active
        pinned_v = -1
        if pinned_from_t >= 0 and t >= pinned_from_t:
            pinned_v = cur_pin
            pin_worldline[t] = pinned_v

        # Speed-1 local causal smoothing pass on slice t:
        # At each vertex i = 0..Lt-1 (non-overlapping greedy pass: each vertex moves at most 1 step!),
        # check moving 1 'D' step between i and (i+1)%Lt (a single local UD<->DU chord flip!).
        used = [False] * Lt
        dd = deg_down[t]
        for i in range(Lt):
            j = (i + 1) % Lt
            if used[i] or used[j]:
                continue
            if i == pinned_v or j == pinned_v:
                continue
            du_i = 1 + d_counts[i]
            du_j = 1 + d_counts[j]
            cur_e = (dd[i] + du_i - 4) ** 2 + (dd[j] + du_j - 4) ** 2
            best_dir = 0
            best_e = cur_e
            # Try transferring 1 'D' from i to j (requires d_counts[i] >= 1)
            if d_counts[i] >= 1:
                e1 = (dd[i] + (du_i - 1) - 4) ** 2 + (dd[j] + (du_j + 1) - 4) ** 2
                if e1 < best_e:
                    best_e = e1
                    best_dir = 1
            # Try transferring 1 'D' from j to i (requires d_counts[j] >= 1)
            if d_counts[j] >= 1:
                e2 = (dd[i] + (du_i + 1) - 4) ** 2 + (dd[j] + (du_j - 1) - 4) ** 2
                if e2 < best_e:
                    best_e = e2
                    best_dir = -1
            if best_dir == 1:
                d_counts[i] -= 1
                d_counts[j] += 1
                used[i] = True
                used[j] = True
                total_flips += 1
            elif best_dir == -1:
                d_counts[i] += 1
                d_counts[j] -= 1
                used[i] = True
                used[j] = True
                total_flips += 1

        # Reconstruct exact timelike edges & deg_down[t+1] from d_counts!
        du_slice = [1 + d_counts[i] for i in range(Lt)]
        deg_up.append(du_slice)
        dd_next = [0] * Lnext
        top_j = 0
        for i in range(Lt):
            f_list: List[Tuple[int, int]] = []
            # Initial diagonal (i, t) -> (top_j % Lnext, t+1)
            f_list.append((top_j % Lnext, t + 1))
            dd_next[top_j % Lnext] += 1
            for _ in range(d_counts[i]):
                top_j += 1
                f_list.append((top_j % Lnext, t + 1))
                dd_next[top_j % Lnext] += 1
            fwd_edges[(i, t)] = f_list
        deg_down.append(dd_next)

        # Advance pinned worldline along its leftmost forward edge inside J^+!
        if pinned_from_t >= 0 and t >= pinned_from_t:
            cur_pin = fwd_edges[(cur_pin, t)][0][0]

    # Exact future cone J^+(x_coll, t_coll=6) on this dynamic triangulation!
    t_coll = 6
    cone: Set[Tuple[int, int]] = {(x_coll, t_coll)}
    q = deque([(x_coll, t_coll)])
    while q:
        v = q.popleft()
        for nb in fwd_edges.get(v, ()):
            if nb not in cone:
                cone.add(nb)
                q.append(nb)

    # Measure interior vertex curvature (1 <= t <= T_layers - 1) inside vs outside J^+(x_coll, t_coll)
    e_total = 0
    in_sq = 0
    in_cnt = 0
    out_sq = 0
    out_cnt = 0
    wl_sq = 0
    wl_cnt = 0
    max_deg = 0
    deg_map: Dict[Tuple[int, int], int] = {}

    for t in range(1, T_layers):
        Lt = L0 + t
        for i in range(Lt):
            deg = 2 + deg_down[t][i] + deg_up[t][i]
            if deg > max_deg:
                max_deg = deg
            sq = (deg - 6) ** 2
            e_total += sq
            deg_map[(i, t)] = deg
            if (i, t) in cone:
                in_sq += sq
                in_cnt += 1
            else:
                out_sq += sq
                out_cnt += 1
            if pin_worldline.get(t, -1) == i:
                wl_sq += sq
                wl_cnt += 1

    return {
        "name": name,
        "pinned_from_t": pinned_from_t,
        "total_flips": total_flips,
        "E_curv_interior": e_total,
        "max_deg": max_deg,
        "cone_interior_verts": in_cnt,
        "cone_sq_sum": in_sq,
        "outside_interior_verts": out_cnt,
        "outside_sq_sum": out_sq,
        "worldline_verts": wl_cnt,
        "worldline_sq_sum": wl_sq,
        "deg_map": deg_map,
        "cone": cone,
    }


def main() -> None:
    t0 = time.time()
    groups = make_groups_p2()
    p2a = run_part2a(groups)

    # Determine dynamical survival from actual group commutators (Guardrail 2!)
    z3_comm = groups["Z_3"].comm(1, 2)
    s3_comm = groups["S_3"].comm(1, 2)
    a4_comm = groups["A_4"].comm(1, 3)

    t_coll = 6
    x_coll = 8
    raw_scenarios = [
        run_foliated_growth_scenario("Flat_Foliated", -1, x_coll),
        run_foliated_growth_scenario("Abelian_Z3_Collision", t_coll if z3_comm != 0 else -1, x_coll),
        run_foliated_growth_scenario("NonAbelian_S3_Collision", t_coll if s3_comm != 0 else -1, x_coll),
        run_foliated_growth_scenario("NonAbelian_A4_Collision", t_coll if a4_comm != 0 else -1, x_coll),
        run_foliated_growth_scenario("Static_Z3_Worldline_Control", t_coll, x_coll),
    ]

    flat_deg_map = raw_scenarios[0]["deg_map"]
    flat_cone = raw_scenarios[0]["cone"]

    scenarios_out = []
    for sc in raw_scenarios:
        # Verify exact 0 outside-cone degree difference vs Flat_Foliated!
        outside_deg_diffs = 0
        inside_deg_diffs = 0
        for v, d in sc["deg_map"].items():
            if d != flat_deg_map[v]:
                if v in flat_cone:
                    inside_deg_diffs += 1
                else:
                    outside_deg_diffs += 1
        rec = {k: v for k, v in sc.items() if k not in ("deg_map", "cone")}
        rec["outside_cone_deg_diffs_vs_flat"] = outside_deg_diffs
        rec["inside_cone_deg_diffs_vs_flat"] = inside_deg_diffs
        rec["cone_sq_per_v"] = round(sc["cone_sq_sum"] / sc["cone_interior_verts"], 6)
        rec["outside_sq_per_v"] = round(sc["outside_sq_sum"] / sc["outside_interior_verts"], 6)
        scenarios_out.append(rec)

    out = {
        "elapsed_sec": round(time.time() - t0, 3),
        "part2a": p2a,
        "part2b_commutators": {"Z_3_1_2": z3_comm, "S_3_1_2": s3_comm, "A_4_1_3": a4_comm},
        "part2b_scenarios": scenarios_out,
    }
    OUT_PATH.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")

    print("=== Part 2A: No-Signaling & Counter-Moving Collision Census ===")
    for gname in ("Z_3", "S_3", "A_4"):
        ns = p2a["no_signaling"][gname]
        cc = p2a["collision_census"][gname]
        print(
            f"  {gname:4s} | out_hol_chg={ns['outside_holonomy_changes']} in_nonflat={ns['inside_nonflat_triangles']} "
            f"| wakes={cc['nonzero_commutator_wakes']}/{cc['nontrivial_pairs']} (distinct={cc['distinct_nonzero_wake_charges']})"
        )
    print("=== Part 2B: Dynamic Foliated Back-Reaction Wake (T=24, t_coll=6, x_coll=8) ===")
    for s in scenarios_out:
        print(
            f"  {s['name']:27s} pin={s['pinned_from_t']:2d} E={s['E_curv_interior']:3d} maxd={s['max_deg']} "
            f"in_sq={s['cone_sq_sum']:3d}/{s['cone_interior_verts']} ({s['cone_sq_per_v']:.4f}) "
            f"out_sq={s['outside_sq_sum']:3d}/{s['outside_interior_verts']} ({s['outside_sq_per_v']:.4f}) "
            f"diffs(in/out)=({s['inside_cone_deg_diffs_vs_flat']}/{s['outside_cone_deg_diffs_vs_flat']})"
        )


if __name__ == "__main__":
    main()
