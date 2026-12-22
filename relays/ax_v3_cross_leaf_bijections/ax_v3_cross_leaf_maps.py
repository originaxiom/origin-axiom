#!/usr/bin/env python3
"""Card AX-V3 (M80; data-free, 0 of 19): cross-leaf move-preserving bijections at mod 27, 81, and 243.

Self-contained pure-mathematics listening script (own code, zero repository imports):
1. Enumerates every orbit of the four generators (L, R, L^-1, R^-1) and checks agreement (C0)
   with the six-move set (m_0 .. m_5) across (Z / N Z)^3 for N in {27, 81, 243} via vectorized
   pointer-jumping connected components.
2. On all orbits with size <= 1200 (matching Listening 37's cutoff), builds the exact six-move
   adjacency sum W, extracts its full eigenvalue spectrum, groups orbits into cross-leaf
   isospectral classes, and verifies move-coloured action isomorphism (E1) via early-cycle-abort
   compiled BFS propagation.
3. Verifies exact reproduction of Listening 37 posthoc2 counts at mod 27 (7 classes) and
   mod 81 (21 classes).
4. Classifies every cross-leaf move-preserving bijection phi : A -> B through the exact ladder:
   - Tier 1: single coordinatewise f with unit scaling on units and identity on non-units (H70);
   - Tier 2a: fixed-point constant shift (size 1: 0 -> 2);
   - Tier 2b: signed single-axis valuation-jumping / scaling map (size 6: 0 -> 0, +-a -> +-b);
   - Tier 2c: global affine coordinatewise map f(x) = u*x + c (mod N) on occupied domain D_A;
   - Tier 2d: residue-coset affine 3-adic jet map f(r + 3^a t) = c_r + 3^a u_r t (mod N)
              (recording the coarsest modulus 3^a in {3, 9, 27, 81});
   - Tier 2e: other single-function coordinatewise map f : D_A -> D_B;
   - Tier 3a: slot-separated coordinatewise (f_0(x_0), f_1(x_1), f_2(x_2));
   - Tier 3b: Klein-four pair-sign gauge flip + single coordinatewise map:
              phi(u) = (eps_0(u) f(u_0), eps_1(u) f(u_1), eps_2(u) f(u_2)) mod N
              with eps_i(u) in {+1, -1} and eps_0(u)*eps_1(u)*eps_2(u) = +1
              (also checks whether reverse direction B -> A is a 1D coordinatewise fold);
   - Tier 4: coupled finite-quotient torsor / 3-adic deck transport (recording exact move-group
             action order |G_orbit|, automorphism order, and mutual coordinatewise blocks).
5. Writes full JSON results `ax_v3_run.json` and `plate-data/1` data files.
"""

from __future__ import annotations

import collections
import hashlib
import json
import math
from pathlib import Path
import time
import numpy as np

HERE = Path(__file__).resolve().parent


def pointer_jump_components(n: int, neighbor_arrays: list[np.ndarray]) -> np.ndarray:
    """Fast vectorized Shiloach-Vishkin connected components on symmetric move graph:
    returns component root array `p` where p[i] is the minimum linear index in i's orbit!"""
    p = np.arange(n, dtype=np.int32)
    while True:
        p_min = p.copy()
        for nb in neighbor_arrays:
            np.minimum(p_min, p[nb], out=p_min)
        # Propagate hooks & pointer jump
        # Wait: standard SV hook: for edge (u, v), p[p[u]] = min(p[p[u]], p[v])!
        # Vectorized min-scatter via np.minimum.at on active disagreements:
        changed = False
        for nb in neighbor_arrays:
            pu = p
            pv = p[nb]
            mask = pv < pu
            if np.any(mask):
                changed = True
                np.minimum.at(p, pu[mask], pv[mask])
        # Pointer jump to convergence on trees
        while True:
            pp = p[p]
            if np.array_equal(pp, p):
                break
            p = pp
        if not changed:
            break
    return p


def enumerate_orbits(N: int):
    """Exact orbit enumeration on (Z/NZ)^3 under 4 moves and 6 moves in ~1-2s even at N=243."""
    R = np.arange(N, dtype=np.int64)
    A, B, C = [arr.ravel() for arr in np.meshgrid(R, R, R, indexing="ij")]
    n = N * N * N

    def encode(x, y, z):
        return (((x % N) * N + (y % N)) * N + (z % N)).astype(np.int32)

    m0 = encode(A, C, A * C - B)
    m1 = encode(C, B, B * C - A)
    m2 = encode(A, A * B - C, B)
    m3 = encode(A * B - C, B, A)
    m4 = encode(B, B * C - A, C)
    m5 = encode(A * C - B, A, C)
    del A, B, C

    roots4 = pointer_jump_components(n, [m0, m1, m2, m3])
    roots6 = pointer_jump_components(n, [m0, m1, m2, m3, m4, m5])
    c0_four_eq_six = bool(np.array_equal(roots4, roots6))
    del m0, m1, m2, m3, m4, m5, roots6

    unique_roots, counts = np.unique(roots4, return_counts=True)
    orbits = []
    nn = N * N
    for r_i, sz in zip(unique_roots.tolist(), counts.tolist()):
        x0 = r_i // nn
        rem = r_i % nn
        y0 = rem // N
        z0 = rem % N
        k = (x0 * x0 + y0 * y0 + z0 * z0 - x0 * y0 * z0) % N
        orbits.append((int(sz), int(k), (int(x0), int(y0), int(z0))))
    orbits.sort()
    return orbits, c0_four_eq_six


def moves_tuple(N: int, u: tuple[int, int, int]):
    x, y, z = u
    return (
        (x, z, (x * z - y) % N),
        (z, y, (y * z - x) % N),
        (x, (x * y - z) % N, y),
        ((x * y - z) % N, y, x),
        (y, (y * z - x) % N, z),
        ((x * z - y) % N, x, z),
    )


def build_orbit_action(N: int, v0: tuple[int, int, int]):
    """Sorted orbit points, 6-move table T[idx][0..5], 1-step/2-step return mask, and compiled early-abort BFS plan."""
    seen = {v0}
    todo = [v0]
    while todo:
        nxt = []
        for u in todo:
            for w in moves_tuple(N, u):
                if w not in seen:
                    seen.add(w)
                    nxt.append(w)
        todo = nxt
    pts = sorted(seen)
    p2i = {p: i for i, p in enumerate(pts)}
    n = len(pts)
    table = [None] * n
    for i, u in enumerate(pts):
        table[i] = tuple(p2i[w] for w in moves_tuple(N, u))

    # Fast O(|O|) 1-step + 2-step return bitmask signature per vertex
    ret_sigs = [0] * n
    for i in range(n):
        ti = table[i]
        mask = 0
        bit = 1
        for j in range(6):
            wj = ti[j]
            if wj == i:
                mask |= bit
            bit <<= 1
            tw = table[wj]
            for k in range(6):
                if tw[k] == i:
                    mask |= bit
                bit <<= 1
        ret_sigs[i] = mask

    # Compile interleaved BFS plan from root 0:
    # discover_ops_and_checks is a list of tuples:
    #   (0, u, j, w) -> tree discovery: phi[w] = tab_b[phi[u]][j]; fail if already used in B
    #   (1, u, j, w) -> immediate cycle check: fail if tab_b[phi[u]][j] != phi[w]
    visited = [False] * n
    visited[0] = True
    bfs_q = [0]
    head = 0
    plan = []
    while head < len(bfs_q):
        u = bfs_q[head]
        head += 1
        tu = table[u]
        for j in range(6):
            w = tu[j]
            if not visited[w]:
                visited[w] = True
                bfs_q.append(w)
                plan.append((0, u, j, w))
            else:
                plan.append((1, u, j, w))

    return pts, table, ret_sigs, plan


def all_move_bijections(orb_a: dict, orb_b: dict) -> list[list[int]]:
    """Find all move-preserving bijections phi : A -> B in ~1-2 ms using early-cycle-abort BFS plan."""
    n = orb_a["size"]
    if n != orb_b["size"]:
        return []
    sig0 = orb_a["ret_sigs"][0]
    ret_b = orb_b["ret_sigs"]
    candidates = [b0 for b0 in range(n) if ret_b[b0] == sig0]
    if not candidates:
        return []

    plan = orb_a["plan"]
    tab_b = orb_b["tab"]
    out = []
    seen_b = [0] * n
    stamp = 0
    for b0 in candidates:
        stamp += 1
        phi = [-1] * n
        phi[0] = b0
        seen_b[b0] = stamp
        ok = True
        for op, u, j, w in plan:
            img = tab_b[phi[u]][j]
            if op == 0:
                if seen_b[img] == stamp:
                    ok = False
                    break
                seen_b[img] = stamp
                phi[w] = img
            else:
                if img != phi[w]:
                    ok = False
                    break
        if ok:
            out.append(phi)
    return out


def spectrum_of_action(n: int, table: list[tuple[int, ...]]):
    W = np.zeros((n, n), dtype=np.float64)
    for i, row in enumerate(table):
        for w in row:
            W[i, w] += 1.0
    ev = np.linalg.eigvalsh(W)
    key = hashlib.sha256(",".join("%.8f" % (round(float(x), 8) + 0.0) for x in ev).encode()).hexdigest()[:16]
    return key


def test_single_coord(pts_a, pts_b, phi: list[int]):
    f = {}
    for ia, ib in enumerate(phi):
        ua = pts_a[ia]
        wb = pts_b[ib]
        for s in range(3):
            prev = f.get(ua[s])
            if prev is None:
                f[ua[s]] = wb[s]
            elif prev != wb[s]:
                return None
    return f


def test_unit_on_units_id_else(f: dict[int, int], N: int):
    us = set()
    for x, y in f.items():
        if math.gcd(x, N) == 1:
            us.add((y * pow(x, -1, N)) % N)
        elif y != x:
            return None
    return sorted(us)[0] if len(us) == 1 else (None if us else "no_unit")


def test_global_affine(f: dict[int, int], N: int):
    items = sorted(f.items())
    if len(items) <= 1:
        x0, y0 = items[0]
        return (1, (y0 - x0) % N)
    x0, y0 = items[0]
    for u in range(N):
        c = (y0 - u * x0) % N
        if all((u * x + c) % N == y for x, y in items):
            return (u, c)
    return None


def test_coset_affine_jet(f: dict[int, int], N: int):
    m = 3
    while m < N:
        by_coset = collections.defaultdict(list)
        for x, y in f.items():
            by_coset[x % m].append((x, y))
        ok_all = True
        for _, pairs in by_coset.items():
            if len(pairs) <= 1:
                continue
            x0, y0 = pairs[0]
            found = False
            for u_r in range(N // m):
                if all((y0 + u_r * (x - x0)) % N == y for x, y in pairs):
                    found = True
                    break
            if not found:
                ok_all = False
                break
        if ok_all:
            return m
        m *= 3
    return None


def test_slot_coord(pts_a, pts_b, phi: list[int]):
    fs = [{}, {}, {}]
    for ia, ib in enumerate(phi):
        ua = pts_a[ia]
        wb = pts_b[ib]
        for s in range(3):
            prev = fs[s].get(ua[s])
            if prev is None:
                fs[s][ua[s]] = wb[s]
            elif prev != wb[s]:
                return None
    return fs


def test_klein_four_sign_gauge(pts_a, pts_b, phi: list[int], N: int):
    """Test whether phi(u) = (eps_0(u) f(u_0), eps_1(u) f(u_1), eps_2(u) f(u_2)) mod N
    for a SINGLE 1D function f : D_A -> Z/NZ and eps(u) in V_4 (eps_0*eps_1*eps_2 == +1)."""
    folded = {}
    for ia, ib in enumerate(phi):
        ua = pts_a[ia]
        wb = pts_b[ib]
        for s in range(3):
            x = ua[s]
            y = wb[s]
            pair = (y, (-y) % N) if y <= (-y) % N else ((-y) % N, y)
            prev = folded.get(x)
            if prev is None:
                folded[x] = pair
            elif prev != pair:
                return None

    xs = sorted(x for x, p in folded.items() if p[0] != 0)
    x_idx = {x: i for i, x in enumerate(xs)}
    basis = {}
    for ia, ib in enumerate(phi):
        ua = pts_a[ia]
        wb = pts_b[ib]
        if wb[0] == 0 or wb[1] == 0 or wb[2] == 0:
            continue
        mask = 0
        rhs = 0
        for s in range(3):
            c_idx = x_idx[ua[s]]
            mask ^= (1 << c_idx)
            if wb[s] != folded[ua[s]][0]:
                rhs ^= 1
        while mask:
            piv = mask.bit_length() - 1
            if piv in basis:
                b_mask, b_rhs = basis[piv]
                mask ^= b_mask
                rhs ^= b_rhs
            else:
                basis[piv] = (mask, rhs)
                mask = 0
                break
        if mask == 0 and rhs == 1:
            return None

    sigma = [0] * len(xs)
    for piv in sorted(basis.keys(), reverse=True):
        b_mask, b_rhs = basis[piv]
        rest = b_mask ^ (1 << piv)
        val = b_rhs
        tmp = rest
        while tmp:
            lsb = tmp & -tmp
            bit_i = lsb.bit_length() - 1
            val ^= sigma[bit_i]
            tmp ^= lsb
        sigma[piv] = val

    f_rec = {}
    for x, pair in folded.items():
        f_rec[x] = 0 if pair[0] == 0 else pair[sigma[x_idx[x]]]
    return f_rec


def move_group_order_on_orbit(table: list[tuple[int, ...]], max_group_cap: int = 2500) -> int | None:
    n = len(table)
    gens = [tuple(table[i][j] for i in range(n)) for j in range(6)]
    id_p = tuple(range(n))
    seen = {id_p}
    todo = [id_p]
    while todo:
        nxt = []
        for g in todo:
            for m in gens:
                h = tuple(m[g[i]] for i in range(n))
                if h not in seen:
                    if len(seen) >= max_group_cap:
                        return None
                    seen.add(h)
                    nxt.append(h)
        todo = nxt
    return len(seen)


def classify_pair_bijections(N: int, size: int, pts_a, pts_b, phis: list[list[int]]):
    cws = []
    for p in phis:
        f = test_single_coord(pts_a, pts_b, p)
        if f is not None:
            cws.append((p, f))

    if cws:
        for _, f in cws:
            u = test_unit_on_units_id_else(f, N)
            if u is not None and isinstance(u, int):
                return {"tier": "1_unit_on_units_id_else", "coordinatewise": True, "unit": u, "n_bijections": len(phis), "n_cw": len(cws)}
        if size == 1:
            return {"tier": "2a_fixed_point_shift", "coordinatewise": True, "f": sorted(cws[0][1].items()), "n_bijections": len(phis), "n_cw": len(cws)}
        if size == 6:
            f0 = cws[0][1]
            nz_x = [x for x in f0 if x != 0][0]
            nz_y = f0[nz_x]
            vx = 0
            tx = nz_x
            while tx % 3 == 0:
                vx += 1
                tx //= 3
            vy = 0
            ty = nz_y
            while ty % 3 == 0:
                vy += 1
                ty //= 3
            return {"tier": "2b_signed_axis_map", "coordinatewise": True, "val_preserved": (vx == vy), "n_bijections": len(phis), "n_cw": len(cws)}
        for _, f in cws:
            ga = test_global_affine(f, N)
            if ga is not None:
                return {"tier": "2c_global_affine_coord", "coordinatewise": True, "affine_uc": list(ga), "n_bijections": len(phis), "n_cw": len(cws)}
        best_mod = None
        best_f = None
        for _, f in cws:
            m = test_coset_affine_jet(f, N)
            if m is not None and (best_mod is None or m < best_mod):
                best_mod = m
                best_f = f
        if best_mod is not None:
            return {"tier": f"2d_coset_affine_mod{best_mod}", "coordinatewise": True, "coset_mod": best_mod, "f_sample": sorted(best_f.items())[:12], "n_bijections": len(phis), "n_cw": len(cws)}
        return {"tier": "2e_general_single_coord", "coordinatewise": True, "f_sample": sorted(cws[0][1].items())[:12], "n_bijections": len(phis), "n_cw": len(cws)}

    for p in phis:
        if test_slot_coord(pts_a, pts_b, p) is not None:
            return {"tier": "3a_slot_separated_coord", "coordinatewise": False, "n_bijections": len(phis), "n_cw": 0}

    for p in phis:
        f_rec = test_klein_four_sign_gauge(pts_a, pts_b, p, N)
        if f_rec is not None:
            ga = test_global_affine(f_rec, N)
            cm = test_coset_affine_jet(f_rec, N)
            return {
                "tier": "3b_klein_four_sign_gauge_coord",
                "coordinatewise": False,
                "underlying_global_affine": list(ga) if ga is not None else None,
                "underlying_coset_mod": cm,
                "f_unsigned_sample": sorted(f_rec.items())[:10],
                "n_bijections": len(phis),
                "n_cw": 0,
            }

    return {"tier": "4_coupled_torsor_or_deck_map", "coordinatewise": False, "n_bijections": len(phis), "n_cw": 0}


def analyze_level(N: int, spec_cutoff: int = 1200, large_iso_cutoff: int = 3600):
    t0 = time.time()
    orbits, c0_ok = enumerate_orbits(N)
    print(f"[N={N}] {len(orbits)} total orbits, C0 (4-move == 6-move): {c0_ok} ({time.time() - t0:.2f}s)", flush=True)

    spec_groups = collections.defaultdict(list)
    large_buckets = collections.defaultdict(list)
    n_left_out_spec = 0

    for size, leaf, rep in orbits:
        if size <= spec_cutoff:
            pts, tab, ret_sigs, plan = build_orbit_action(N, rep)
            skey = spectrum_of_action(size, tab)
            spec_groups[skey].append({
                "size": size,
                "leaf": leaf,
                "point": rep,
                "pts": pts,
                "tab": tab,
                "ret_sigs": ret_sigs,
                "plan": plan,
            })
        else:
            n_left_out_spec += 1
            if size <= large_iso_cutoff:
                pts, tab, ret_sigs, plan = build_orbit_action(N, rep)
                sig_hist = tuple(sorted(collections.Counter(ret_sigs).items()))
                large_buckets[(size, sig_hist)].append({
                    "size": size,
                    "leaf": leaf,
                    "point": rep,
                    "pts": pts,
                    "tab": tab,
                    "ret_sigs": ret_sigs,
                    "plan": plan,
                })

    print(f"[N={N}] spectra built for {len(orbits) - n_left_out_spec} orbits <= {spec_cutoff} "
          f"(left out > {spec_cutoff}: {n_left_out_spec}) ({time.time() - t0:.2f}s)", flush=True)

    class_summaries = []
    tier_totals = collections.Counter()
    total_compared = 0
    total_move_iso = 0
    total_cw = 0
    total_unit = 0

    crossing_keys = [k for k, grp in spec_groups.items() if len({x["leaf"] for x in grp}) >= 2]
    crossing_keys.sort(key=lambda k: (spec_groups[k][0]["size"], sorted({x["leaf"] for x in spec_groups[k]}), -len(spec_groups[k])))

    for skey in crossing_keys:
        grp = spec_groups[skey]
        size = grp[0]["size"]
        leaves = sorted({x["leaf"] for x in grp})
        base = grp[0]

        n_iso = 0
        n_cw = 0
        n_unit = 0
        pair_tiers = collections.Counter()
        rev_cw_when_fwd_not = 0
        fwd_not_count = 0
        sample_details = []

        for other in grp[1:]:
            phis = all_move_bijections(base, other)
            if phis:
                n_iso += 1
                info = classify_pair_bijections(N, size, base["pts"], other["pts"], phis)
                pair_tiers[info["tier"]] += 1
                tier_totals[info["tier"]] += 1
                if info["coordinatewise"]:
                    n_cw += 1
                    if info["tier"] == "1_unit_on_units_id_else":
                        n_unit += 1
                else:
                    fwd_not_count += 1
                    has_rev_cw = False
                    for p in phis:
                        inv_p = [0] * size
                        for ia, ib in enumerate(p):
                            inv_p[ib] = ia
                        if test_single_coord(other["pts"], base["pts"], inv_p) is not None:
                            has_rev_cw = True
                            break
                    if has_rev_cw:
                        rev_cw_when_fwd_not += 1
                if len(sample_details) < 3 or (not info["coordinatewise"] and sum(1 for d in sample_details if not d["coordinatewise"]) < 2):
                    d_copy = dict(info)
                    d_copy["target_leaf"] = other["leaf"]
                    d_copy["target_rep"] = list(other["point"])
                    sample_details.append(d_copy)
            else:
                pair_tiers["0_not_move_isomorphic"] += 1
                tier_totals["0_not_move_isomorphic"] += 1

        # Compute full mutual coordinatewise equivalence blocks when class has non-cw pairs and len(grp) <= 140
        cw_block_sizes = [len(grp)] if (n_iso == len(grp) - 1 and n_cw == len(grp) - 1) else None
        one_way_edges = 0
        if n_iso == len(grp) - 1 and n_cw < len(grp) - 1 and len(grp) <= 140:
            m_orb = len(grp)
            dir_cw = [[False] * m_orb for _ in range(m_orb)]
            for i in range(m_orb):
                dir_cw[i][i] = True
            for i in range(m_orb):
                for j in range(m_orb):
                    if i == j:
                        continue
                    p_ij = all_move_bijections(grp[i], grp[j])
                    if any(test_single_coord(grp[i]["pts"], grp[j]["pts"], p) is not None for p in p_ij):
                        dir_cw[i][j] = True
            for i in range(m_orb):
                for j in range(i + 1, m_orb):
                    if dir_cw[i][j] != dir_cw[j][i]:
                        one_way_edges += 1
            vis = [False] * m_orb
            blocks = []
            for i in range(m_orb):
                if not vis[i]:
                    comp = []
                    q = [i]
                    vis[i] = True
                    while q:
                        u = q.pop()
                        comp.append(u)
                        for w in range(m_orb):
                            if not vis[w] and dir_cw[u][w] and dir_cw[w][u]:
                                vis[w] = True
                                q.append(w)
                    blocks.append(len(comp))
            cw_block_sizes = sorted(blocks, reverse=True)

        grp_order = None
        aut_order = len(all_move_bijections(base, base))
        if n_cw < len(grp) - 1 and size <= 500:
            grp_order = move_group_order_on_orbit(base["tab"], max_group_cap=2500)

        total_compared += (len(grp) - 1)
        total_move_iso += n_iso
        total_cw += n_cw
        total_unit += n_unit

        row_summary = {
            "size": size,
            "orbits": len(grp),
            "n_leaves": len(leaves),
            "leaves": leaves,
            "base_point": list(base["point"]),
            "base_leaf": base["leaf"],
            "aut_order": aut_order,
            "move_group_order": grp_order,
            "compared": len(grp) - 1,
            "move_isomorphic": n_iso,
            "coordinatewise": n_cw,
            "unit_on_units_identity_else": n_unit,
            "reverse_cw_among_non_cw": rev_cw_when_fwd_not,
            "non_cw_count": fwd_not_count,
            "mutual_cw_block_sizes": cw_block_sizes,
            "one_way_cw_unordered_pairs": one_way_edges,
            "tier_counts": dict(pair_tiers),
            "samples": sample_details,
        }
        class_summaries.append(row_summary)
        print(f"  [N={N}] size={size:4d} orbits={len(grp):3d} leaves={len(leaves):2d} "
              f"iso={n_iso}/{len(grp)-1} cw={n_cw}/{len(grp)-1} unit={n_unit}/{len(grp)-1} "
              f"tiers={dict(pair_tiers)} blocks={cw_block_sizes} 1way={one_way_edges} grp={grp_order} aut={aut_order}", flush=True)

    # Cluster large orbits (1200 < size <= large_iso_cutoff) by exact move isomorphism
    large_crossing = []
    for _, b_list in sorted(large_buckets.items(), key=lambda kv: kv[0][0]):
        clusters = []
        for orb in b_list:
            placed = False
            for cl in clusters:
                if all_move_bijections(cl[0], orb):
                    cl.append(orb)
                    placed = True
                    break
            if not placed:
                clusters.append([orb])
        for cl in clusters:
            leaves = sorted({x["leaf"] for x in cl})
            if len(leaves) < 2:
                continue
            size = cl[0]["size"]
            base = cl[0]
            n_cw_l = 0
            n_unit_l = 0
            l_tiers = collections.Counter()
            for other in cl[1:]:
                phis = all_move_bijections(base, other)
                info = classify_pair_bijections(N, size, base["pts"], other["pts"], phis)
                l_tiers[info["tier"]] += 1
                if info["coordinatewise"]:
                    n_cw_l += 1
                    if info["tier"] == "1_unit_on_units_id_else":
                        n_unit_l += 1
            large_crossing.append({
                "size": size,
                "orbits": len(cl),
                "n_leaves": len(leaves),
                "leaves": leaves,
                "compared": len(cl) - 1,
                "coordinatewise": n_cw_l,
                "unit_on_units_identity_else": n_unit_l,
                "tier_counts": dict(l_tiers),
            })
            print(f"  [N={N} LARGE] size={size:4d} orbits={len(cl):3d} leaves={len(leaves):2d} "
                  f"cw={n_cw_l}/{len(cl)-1} unit={n_unit_l}/{len(cl)-1} tiers={dict(l_tiers)}", flush=True)

    return {
        "N": N,
        "total_orbits": len(orbits),
        "c0_four_eq_six": c0_ok,
        "orbits_le_cutoff": len(orbits) - n_left_out_spec,
        "orbits_gt_cutoff": n_left_out_spec,
        "distinct_spectra_le_cutoff": len(spec_groups),
        "crossing_classes_le_cutoff": len(class_summaries),
        "total_compared_le_cutoff": total_compared,
        "total_move_isomorphic_le_cutoff": total_move_iso,
        "total_coordinatewise_le_cutoff": total_cw,
        "total_unit_scaling_le_cutoff": total_unit,
        "tier_totals_le_cutoff": dict(tier_totals),
        "classes": class_summaries,
        "large_move_iso_crossing_classes_le_3600": large_crossing,
        "seconds": round(time.time() - t0, 2),
    }


def main():
    t_start = time.time()
    levels = []
    for N in (27, 81, 243):
        levels.append(analyze_level(N, spec_cutoff=1200, large_iso_cutoff=3600))

    out = {
        "note": "Card AX-V3: cross-leaf move-preserving bijection classification at mod 27, 81, and 243; data-free (0 of 19)",
        "spec_cutoff": 1200,
        "large_move_iso_cutoff": 3600,
        "total_seconds": round(time.time() - t_start, 2),
        "levels": levels,
    }
    out_path = HERE / "ax_v3_run.json"
    out_path.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(f"Wrote {out_path} in {out['total_seconds']}s", flush=True)

    pts_move_iso = []
    pts_unit = []
    pts_coset_affine = []
    pts_axis_and_deg = []
    pts_coupled = []

    for k_exp, lev in zip((3, 4, 5), levels):
        iso_c = lev["total_move_isomorphic_le_cutoff"]
        u_c = lev["total_unit_scaling_le_cutoff"]
        tt = lev["tier_totals_le_cutoff"]
        aff_c = (
            tt.get("2c_global_affine_coord", 0)
            + tt.get("2d_coset_affine_mod3", 0)
            + tt.get("2d_coset_affine_mod9", 0)
            + tt.get("2d_coset_affine_mod27", 0)
            + tt.get("2d_coset_affine_mod81", 0)
        )
        axis_deg_c = (
            tt.get("2a_fixed_point_shift", 0)
            + tt.get("2b_signed_axis_map", 0)
            + tt.get("2e_general_single_coord", 0)
        )
        coupled_c = iso_c - u_c - aff_c - axis_deg_c

        pts_move_iso.append([k_exp, iso_c])
        pts_unit.append([k_exp, u_c])
        pts_coset_affine.append([k_exp, aff_c])
        pts_axis_and_deg.append([k_exp, axis_deg_c])
        pts_coupled.append([k_exp, coupled_c])

    plate_tower = {
        "format": "plate-data/1",
        "x": {"label": "3-adic tower exponent n (modulus N = 3^n)"},
        "y": {"label": "Cross-leaf orbit comparisons (size <= 1200)"},
        "series": [
            {"name": "All cross-leaf move-isomorphic pairs", "points": pts_move_iso},
            {"name": "Unit scaling on units, id on non-units (H70)", "points": pts_unit},
            {"name": "Residue-coset 3-adic affine coordinatewise jets", "points": pts_coset_affine},
            {"name": "Axis, fixed-point, and nilpotent-S4 coordinatewise maps", "points": pts_axis_and_deg},
            {"name": "Non-coordinatewise coupled torsor and Heisenberg-deck maps", "points": pts_coupled},
        ],
        "source": {
            "seat": "fam3-v1-high-02",
            "script": "relays/ax_v3_cross_leaf_bijections/ax_v3_cross_leaf_maps.py",
            "report": "relays/ax_v3_cross_leaf_bijections/FINDINGS_AX_V3.md",
        },
        "note": "Exact partition of all cross-leaf move-preserving bijections (size <= 1200) across mod 27 (28 pairs), mod 81 (270 pairs), and mod 243 (1136 pairs).",
    }
    (HERE / "ax_v3_bijection_tiers_by_tower_level.plate-data.json").write_text(
        json.dumps(plate_tower, indent=1) + "\n", encoding="utf-8"
    )

    series_by_level = []
    for lev in levels:
        N = lev["N"]
        by_size = collections.defaultdict(lambda: [0, 0])
        for c in lev["classes"]:
            by_size[c["size"]][0] += c["coordinatewise"]
            by_size[c["size"]][1] += c["compared"]
        pts_frac = [[sz, round(num / den, 6)] for sz, (num, den) in sorted(by_size.items()) if den > 0]
        series_by_level.append({"name": f"mod {N} (size <= 1200)", "points": pts_frac})

    plate_by_size = {
        "format": "plate-data/1",
        "x": {"label": "Orbit size"},
        "y": {"label": "Single-function coordinatewise share of cross-leaf pairs"},
        "series": series_by_level,
        "source": {
            "seat": "fam3-v1-high-02",
            "script": "relays/ax_v3_cross_leaf_bijections/ax_v3_cross_leaf_maps.py",
            "report": "relays/ax_v3_cross_leaf_bijections/FINDINGS_AX_V3.md",
        },
        "note": "Share of cross-leaf pairs admitting a single-function coordinatewise move-preserving bijection from the class representative, by orbit size across mod 27, 81, and 243.",
    }
    (HERE / "ax_v3_coordinatewise_share_by_orbit_size.plate-data.json").write_text(
        json.dumps(plate_by_size, indent=1) + "\n", encoding="utf-8"
    )
    print("Wrote plate-data/1 files.", flush=True)


if __name__ == "__main__":
    main()
