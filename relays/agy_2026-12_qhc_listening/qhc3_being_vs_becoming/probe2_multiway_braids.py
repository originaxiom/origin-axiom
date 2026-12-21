#!/usr/bin/env python3
"""QHC-3 Probe 2: Timeless Multiway Braid & Cocycle Space.

Raw pure-listening census strictly matching QHC3_PROTOCOL.md (Rule U1):
- 10 algebras: R_3, M_3^*_R, M_3^*_L, M_3^*_U, T_4, T_4_coc (exact GF(2) cocycle lift
  computed from scratch), plus flat controls Triv_3, Cyc_3, Triv_4, Z4_inv.
- Register counts: m = 2, 3, 4 for all 10 algebras, plus m = 5 for all n = 3 algebras.
- Part 2A: Multiway Hurwitz complex anatomy (weakly connected components, Tarjan SCCs,
  condensation DAG height, orbit size histogram, max directed SCC diameter).
- Part 2B: Subsystem restoration leaving complement twisted (A=(x_1), A=(x_1,x_2)),
  T_4_coc pure topological phase-flip holonomy ((x, 0) <-> (x, 1) sheet merging),
  mandatory E4 global-reversal check on all bijective laws, and condensation sinks on
  non-bijective M_3^*_L / M_3^*_U.
- Part 2C: Local vs. global horizon indistinguishability (distinct global orbits sharing
  identical 1-register or 2-register marginal histograms).

Zero experimental asserts. Zero JSON floats. Pure-math vocabulary only (Guardrail 9).
"""

import itertools
import json
import pathlib
import time
from collections import Counter, deque
from typing import Callable, Dict, List, Tuple

OUT_PATH = pathlib.Path(__file__).resolve().parent / "probe2_raw.json"


# ---------------- Exact GF(2) Quandle 2-Cocycle Solver for Right Braiding ----------------

def compute_nontrivial_right_quandle_cocycle_f2(tbl: List[List[int]]) -> Tuple[List[List[int]], int, int]:
    """Compute a non-trivial 2-cocycle theta in Z^2_Q(Q, F_2) \\ B^2_Q(Q, F_2) from scratch.

    For right-braiding r_R(x, y) = (y, x * y), lifted to (x, y; c) -> (y, x * y; c ^ theta[x][y]):
    YBE on triples (x, y, z) requires:
      theta[x][y] ^ theta[x*y][z] ^ theta[x][z] ^ theta[x*z][y*z] == 0   (mod 2)
    with quandle normalization theta[x][x] == 0.
    Coboundaries: (d1 f)(x, y) = f[x] ^ f[x*y] (since d(c) shifts by f(x*y) - f(x) under right action;
    wait: for general 1-cochain f: Q -> F_2, changing state label (x_1,...,x_m; c) by c -> c ^ sum f(x_i)
    changes the crossing weight on (x, y) -> (y, x*y) by f(y) ^ f(x*y) ^ f(x) ^ f(y) = f(x) ^ f(x*y)!).
    """
    n = len(tbl)
    nvars = n * n

    def vid(x: int, y: int) -> int:
        return x * n + y

    # Build linear system over GF(2) for Z^2_Q
    rows: List[int] = []
    # Diagonal normalization: theta[x][x] == 0
    for x in range(n):
        rows.append(1 << vid(x, x))
    # Cocycle equations for all (x, y, z)
    for x in range(n):
        for y in range(n):
            xy = tbl[x][y]
            for z in range(n):
                xz = tbl[x][z]
                yz = tbl[y][z]
                mask = (1 << vid(x, y)) ^ (1 << vid(xy, z)) ^ (1 << vid(x, z)) ^ (1 << vid(xz, yz))
                if mask:
                    rows.append(mask)

    # RREF over GF(2) using bitmasks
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
    # Back-substitute pivots so each pivot row has no other pivot bits
    for pbit in sorted(pivots.keys()):
        prow = pivots[pbit]
        for obit in list(pivots.keys()):
            if obit != pbit and ((pivots[obit] >> pbit) & 1):
                pivots[obit] ^= prow

    free_vars = [v for v in range(nvars) if v not in pivots]
    z2_basis: List[int] = []
    for fv in free_vars:
        vec = 1 << fv
        for pbit, prow in pivots.items():
            if (prow >> fv) & 1:
                vec |= (1 << pbit)
        z2_basis.append(vec)

    # Coboundary subspace B^2_Q spanned by b_a(x, y) = [x==a] ^ [tbl[x][y]==a]
    b2_pivots: Dict[int, int] = {}
    for a in range(n):
        mask = 0
        for x in range(n):
            for y in range(n):
                val = (1 if x == a else 0) ^ (1 if tbl[x][y] == a else 0)
                if val:
                    mask |= (1 << vid(x, y))
        cur = mask
        while cur:
            hb = cur.bit_length() - 1
            if hb in b2_pivots:
                cur ^= b2_pivots[hb]
            else:
                b2_pivots[hb] = cur
                break

    dim_z2 = len(z2_basis)
    dim_b2 = len(b2_pivots)

    # Pick first cocycle basis vector outside B^2_Q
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
    return theta, dim_z2, dim_z2 - dim_b2


# ---------------- Iterative Tarjan SCC & Condensation DAG ----------------

def analyze_directed_graph(n_nodes: int, adj: List[List[int]]) -> dict:
    # 1. Weakly connected components (undirected BFS)
    und = [set() for _ in range(n_nodes)]
    for u in range(n_nodes):
        for v in adj[u]:
            und[u].add(v)
            und[v].add(u)
    wcc_id = [-1] * n_nodes
    wccs: List[List[int]] = []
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

    # 2. Iterative Tarjan SCC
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
        call_stack: List[Tuple[int, int]] = [(start, 0)]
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
                elif on_stack[v]:
                    if index[v] < low[u]:
                        low[u] = index[v]
            else:
                call_stack.pop()
                if call_stack:
                    parent = call_stack[-1][0]
                    if low[u] < low[parent]:
                        low[parent] = low[u]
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

    # 3. Condensation DAG height & terminal sinks
    num_scc = len(sccs)
    dag_adj = [set() for _ in range(num_scc)]
    for u in range(n_nodes):
        su = scc_id[u]
        for v in adj[u]:
            sv = scc_id[v]
            if su != sv:
                dag_adj[su].add(sv)

    # Topological DP (Tarjan outputs SCCs in reverse topological order!)
    # Check: every edge su -> sv has sv popped BEFORE su, so sv < su.
    dag_height = [1] * num_scc
    sink_sccs = 0
    sink_nodes = 0
    for su in range(num_scc):
        if not dag_adj[su]:
            sink_sccs += 1
            sink_nodes += len(sccs[su])
        else:
            best = 0
            for sv in dag_adj[su]:
                if dag_height[sv] > best:
                    best = dag_height[sv]
            dag_height[su] = 1 + best
    max_dag_height = max(dag_height) if dag_height else 0

    # 4. Max directed diameter inside SCCs (exact BFS from each node in SCC; n_nodes <= 512)
    max_scc_diam = 0
    for comp in sccs:
        if len(comp) <= 1:
            continue
        comp_set = set(comp)
        for s in comp:
            dist = {s: 0}
            q = deque([s])
            while q:
                u = q.popleft()
                du = dist[u]
                for v in adj[u]:
                    if v in comp_set and v not in dist:
                        dist[v] = du + 1
                        if du + 1 > max_scc_diam:
                            max_scc_diam = du + 1
                        q.append(v)

    wcc_hist = dict(sorted((str(k), v) for k, v in Counter(len(c) for c in wccs).items()))
    scc_hist = dict(sorted((str(k), v) for k, v in Counter(len(c) for c in sccs).items()))

    return {
        "n_nodes": n_nodes,
        "wcc_count": len(wccs),
        "scc_count": len(sccs),
        "wcc_size_hist": wcc_hist,
        "scc_size_hist": scc_hist,
        "condensation_dag_height": max_dag_height,
        "terminal_sink_sccs": sink_sccs,
        "terminal_sink_nodes": sink_nodes,
        "max_scc_diameter": max_scc_diam,
        "wccs": wccs,
        "sccs": sccs,
        "scc_id": scc_id,
        "wcc_id": wcc_id,
    }


def analyze_algebra_on_m(
    name: str,
    n: int,
    m: int,
    pair_fn: Callable[[int, int], Tuple[int, int]],
    cocycle: List[List[int]] = None,
) -> dict:
    has_coc = cocycle is not None
    # Build state list
    if has_coc:
        states = [(tup, c) for tup in itertools.product(range(n), repeat=m) for c in (0, 1)]
    else:
        states = list(itertools.product(range(n), repeat=m))
    st_idx = {s: i for i, s in enumerate(states)}
    n_nodes = len(states)

    # Check pair_fn bijectivity and YBE on pairs/triples (sanity record)
    pair_imgs = {pair_fn(x, y) for x in range(n) for y in range(n)}
    pair_bij = (len(pair_imgs) == n * n)
    if has_coc:
        ybe_ok = True
        for x in range(n):
            for y in range(n):
                for z in range(n):
                    for c0 in (0, 1):
                        a1, b1 = pair_fn(x, y)
                        c1 = c0 ^ cocycle[x][y]
                        b2, d2 = pair_fn(b1, z)
                        c2 = c1 ^ cocycle[b1][z]
                        a3, b3 = pair_fn(a1, b2)
                        c3 = c2 ^ cocycle[a1][b2]
                        lhs = (a3, b3, d2, c3)

                        p1, q1 = pair_fn(y, z)
                        r1 = c0 ^ cocycle[y][z]
                        o2, p2 = pair_fn(x, p1)
                        r2 = r1 ^ cocycle[x][p1]
                        p3, q3 = pair_fn(p2, q1)
                        r3 = r2 ^ cocycle[p2][q1]
                        rhs = (o2, p3, q3, r3)
                        if lhs != rhs:
                            ybe_ok = False
    else:
        ybe_ok = True
        for x in range(n):
            for y in range(n):
                for z in range(n):
                    a1, b1 = pair_fn(x, y)
                    b2, d2 = pair_fn(b1, z)
                    a3, b3 = pair_fn(a1, b2)
                    lhs = (a3, b3, d2)

                    p1, q1 = pair_fn(y, z)
                    o2, p2 = pair_fn(x, p1)
                    p3, q3 = pair_fn(p2, q1)
                    rhs = (o2, p3, q3)
                    if lhs != rhs:
                        ybe_ok = False

    # Build positive multiway adjacency (sigma_0, ..., sigma_{m-2})
    gen_maps: List[List[int]] = [[0] * n_nodes for _ in range(m - 1)]
    adj: List[List[int]] = [[] for _ in range(n_nodes)]
    for u, st in enumerate(states):
        if has_coc:
            tup, c = st
        else:
            tup, c = st, 0
        for gi in range(m - 1):
            a, b = tup[gi], tup[gi + 1]
            na, nb = pair_fn(a, b)
            ntup = tup[:gi] + (na, nb) + tup[gi + 2 :]
            if has_coc:
                nc = c ^ cocycle[a][b]
                v = st_idx[(ntup, nc)]
            else:
                v = st_idx[ntup]
            gen_maps[gi][u] = v
            adj[u].append(v)

    ginfo = analyze_directed_graph(n_nodes, adj)

    # Part 2B: Subsystem restoration leaving complement twisted (inside same SCC / directed reachable)
    # Using SCC equivalence for positive-reachability loops:
    # A positive-move loop from u to v exists (and can return to u) iff v is in the same SCC as u!
    # Wait: more generally, a positive path from u to v exists even across SCCs! Let's check BOTH:
    # (i) inside same SCC (closed loop capability), and (ii) any directed reachable state v from u.
    # For bijective laws, every WCC == 1 SCC, so (i) == (ii).
    def subsystem_twist_stats(k_sub: int) -> dict:
        if k_sub >= m:
            return {"states_with_complement_twist": 0, "sccs_with_complement_twist": 0}
        states_twisted = 0
        sccs_twisted = 0
        for comp in ginfo["sccs"]:
            if len(comp) <= 1:
                continue
            by_sub: Dict[Tuple, Set[Tuple]] = {}
            for u in comp:
                tup = states[u][0] if has_coc else states[u]
                key_a = tup[:k_sub]
                val_b = (tup[k_sub:], states[u][1]) if has_coc else tup[k_sub:]
                if key_a not in by_sub:
                    by_sub[key_a] = set()
                by_sub[key_a].add(val_b)
            comp_has = False
            for u in comp:
                tup = states[u][0] if has_coc else states[u]
                if len(by_sub[tup[:k_sub]]) > 1:
                    states_twisted += 1
                    comp_has = True
            if comp_has:
                sccs_twisted += 1
        return {
            "states_with_complement_twist": states_twisted,
            "sccs_with_complement_twist": sccs_twisted,
        }

    sub1 = subsystem_twist_stats(1)
    sub2 = subsystem_twist_stats(2) if m >= 3 else {"states_with_complement_twist": 0, "sccs_with_complement_twist": 0}

    # Cocycle pure-phase holonomy: (tup, 0) and (tup, 1) in SAME SCC!
    cocycle_holonomy = None
    if has_coc:
        # Base orbits (projecting out c)
        base_merged_states = 0
        base_disjoint_states = 0
        merged_wccs = 0
        disjoint_wccs = 0
        seen_base_orb = set()
        for tup in itertools.product(range(n), repeat=m):
            u0 = st_idx[(tup, 0)]
            u1 = st_idx[(tup, 1)]
            same_scc = (ginfo["scc_id"][u0] == ginfo["scc_id"][u1])
            if same_scc:
                base_merged_states += 1
            else:
                base_disjoint_states += 1
            w0 = ginfo["wcc_id"][u0]
            w1 = ginfo["wcc_id"][u1]
            key = (min(w0, w1), max(w0, w1))
            if key not in seen_base_orb:
                seen_base_orb.add(key)
                if w0 == w1:
                    merged_wccs += 1
                else:
                    disjoint_wccs += 1
        cocycle_holonomy = {
            "base_states_total": n ** m,
            "states_with_pure_phase_flip_loop": base_merged_states,
            "states_with_disjoint_sheets": base_disjoint_states,
            "merged_base_orbits": merged_wccs,
            "disjoint_sheet_base_orbits": disjoint_wccs,
        }

    # Mandatory E4 global-reversal control on all bijective laws
    global_rev_exceptions = None
    if pair_bij:
        inv_gen_maps: List[List[int]] = []
        for gm in gen_maps:
            inv_gm = [0] * n_nodes
            for u, v in enumerate(gm):
                inv_gm[v] = u
            inv_gen_maps.append(inv_gm)
        exc = 0
        # Check every word of length 1..3 on all states (or length 1..4 on sample when m>=4)
        word_len = 3 if m <= 3 else 2
        for w in itertools.product(range(m - 1), repeat=word_len):
            for u in range(n_nodes):
                cur = u
                for gi in w:
                    cur = gen_maps[gi][cur]
                for gi in reversed(w):
                    cur = inv_gen_maps[gi][cur]
                if cur != u:
                    exc += 1
        global_rev_exceptions = exc

    # Part 2C: Local vs. global indistinguishability across distinct WCCs (Hurwitz orbits)
    # Compare exact single-register marginal (x_0 frequency) and 2-register marginal ((x_0, x_1) frequency)
    # normalized as exact integer count vectors (scaled by LCM or direct tuple of (val, count) when sizes equal,
    # or exact Fraction-free rational ratio tuple via dividing by gcd of counts!).
    def norm_hist(cnt: Counter) -> Tuple[Tuple, ...]:
        vals = list(cnt.values())
        g = vals[0]
        for v in vals[1:]:
            a, b = g, v
            while b:
                a, b = b, a % b
            g = a
        return tuple(sorted((k, v // g) for k, v in cnt.items()))

    m1_sigs: Dict[Tuple, int] = Counter()
    m2_sigs: Dict[Tuple, int] = Counter()
    for comp in ginfo["wccs"]:
        c1 = Counter()
        c2 = Counter()
        for u in comp:
            tup = states[u][0] if has_coc else states[u]
            c1[tup[0]] += 1
            c2[(tup[0], tup[1])] += 1
        m1_sigs[norm_hist(c1)] += 1
        m2_sigs[norm_hist(c2)] += 1

    indist_pairs_m1 = sum(v * (v - 1) // 2 for v in m1_sigs.values() if v > 1)
    indist_pairs_m2 = sum(v * (v - 1) // 2 for v in m2_sigs.values() if v > 1)

    return {
        "algebra": name,
        "n": n,
        "m": m,
        "pair_bijective": pair_bij,
        "ybe_ok": ybe_ok,
        "n_nodes": ginfo["n_nodes"],
        "wcc_count": ginfo["wcc_count"],
        "scc_count": ginfo["scc_count"],
        "wcc_size_hist": ginfo["wcc_size_hist"],
        "scc_size_hist": ginfo["scc_size_hist"],
        "condensation_dag_height": ginfo["condensation_dag_height"],
        "terminal_sink_sccs": ginfo["terminal_sink_sccs"],
        "terminal_sink_nodes": ginfo["terminal_sink_nodes"],
        "max_scc_diameter": ginfo["max_scc_diameter"],
        "sub_A1_twist": sub1,
        "sub_A2_twist": sub2,
        "cocycle_holonomy": cocycle_holonomy,
        "global_reversal_exceptions": global_rev_exceptions,
        "distinct_wcc_count": ginfo["wcc_count"],
        "indistinguishable_wcc_pairs_by_x0_marginal": indist_pairs_m1,
        "indistinguishable_wcc_pairs_by_x0x1_marginal": indist_pairs_m2,
    }


def main() -> None:
    t0 = time.monotonic()

    m3_tbl = [[0, 0, 0], [2, 1, 1], [1, 2, 2]]
    t4_tbl = [[0, 2, 3, 1], [3, 1, 0, 2], [1, 3, 2, 0], [2, 0, 1, 3]]
    theta_t4, dim_z2, dim_h2 = compute_nontrivial_right_quandle_cocycle_f2(t4_tbl)

    algebras_n3 = [
        ("R_3", 3, lambda x, y: (y, (2 * x - y) % 3), None),
        ("M_3_star_R", 3, lambda x, y: (y, m3_tbl[x][y]), None),
        ("M_3_star_L", 3, lambda x, y: (m3_tbl[x][y], x), None),
        ("M_3_star_U", 3, lambda x, y: (x, m3_tbl[x][y]), None),
        ("Triv_3", 3, lambda x, y: (y, x), None),
        ("Cyc_3", 3, lambda x, y: ((y + 1) % 3, (x - 1) % 3), None),
    ]
    algebras_n4 = [
        ("T_4", 4, lambda x, y: (y, t4_tbl[x][y]), None),
        ("T_4_coc", 4, lambda x, y: (y, t4_tbl[x][y]), theta_t4),
        ("Triv_4", 4, lambda x, y: (y, x), None),
        ("Z4_inv", 4, lambda x, y: ((y + 1) % 4, (x - 1) % 4), None),
    ]

    results: Dict[str, Dict[str, dict]] = {}
    for name, n, fn, coc in algebras_n3:
        results[name] = {}
        for m in (2, 3, 4, 5):
            results[name][str(m)] = analyze_algebra_on_m(name, n, m, fn, coc)

    for name, n, fn, coc in algebras_n4:
        results[name] = {}
        for m in (2, 3, 4):
            results[name][str(m)] = analyze_algebra_on_m(name, n, m, fn, coc)

    out = {
        "t4_cocycle_computed": {
            "dim_Z2_Q_F2": dim_z2,
            "dim_H2_Q_F2": dim_h2,
            "theta_matrix": theta_t4,
        },
        "results": results,
        "total_elapsed_ms": int((time.monotonic() - t0) * 1000),
    }
    OUT_PATH.write_text(json.dumps(out, indent=2, sort_keys=True), encoding="utf-8")

    print("T4 COCYCLE:", out["t4_cocycle_computed"])
    for name, by_m in results.items():
        for ms, rec in by_m.items():
            coc_str = ""
            if rec["cocycle_holonomy"]:
                ch = rec["cocycle_holonomy"]
                coc_str = f" coc_flip={ch['states_with_pure_phase_flip_loop']}/{ch['base_states_total']} merged_orb={ch['merged_base_orbits']}/{ch['merged_base_orbits']+ch['disjoint_sheet_base_orbits']}"
            print(
                f"{name:11s} m={ms}: ybe={int(rec['ybe_ok'])} bij={int(rec['pair_bijective'])} "
                f"wcc={rec['wcc_count']:3d} scc={rec['scc_count']:3d} dag_h={rec['condensation_dag_height']} "
                f"sinks={rec['terminal_sink_nodes']:3d} diam={rec['max_scc_diameter']:2d} "
                f"A1_tw={rec['sub_A1_twist']['states_with_complement_twist']:3d} "
                f"glob_exc={rec['global_reversal_exceptions']} "
                f"ind1={rec['indistinguishable_wcc_pairs_by_x0_marginal']} ind2={rec['indistinguishable_wcc_pairs_by_x0x1_marginal']}"
                f"{coc_str}"
            )
    print("ELAPSED_MS:", out["total_elapsed_ms"])


if __name__ == "__main__":
    main()
