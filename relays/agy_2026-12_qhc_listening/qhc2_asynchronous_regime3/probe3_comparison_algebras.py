#!/usr/bin/env python3
"""QHC-2 Probe 3: Pure Timeless Binary Comparison Algebras (Notebook Room, Raw Census).

Enumerates and classifies without cherry-picking:
1. All left self-distributive (LD) magmas x*(y*z) = (x*y)*(x*z) for n = 2, 3, 4
   (Guardrail-4 benchmark gate: total 9, 224, 14067; iso classes 6, 48, 720).
2. All racks (bijective left translations) for n = 2, 3, 4, 5
   (Guardrail-4 benchmark gate: OEIS A181770 = 2, 6, 19, 74).
3. All quandles (idempotent racks) for n = 2, 3, 4, 5
   (Guardrail-4 benchmark gate: OEIS A181769 = 1, 3, 7, 22).
4. All non-degenerate bijective set-theoretic Yang-Baxter solutions r: X^2 -> X^2 for n = 2, 3
   (Guardrail-4 benchmark gate: involutive OEIS A290887 = 2, 5; plus exact non-involutive counts).
5. Full Regime-1 vs Regime-3 Way-A classification across every class (commutativity defect,
   inner action semigroup/group Inn(X), abelian vs non-abelian, transitivity/connectedness,
   double-crossing braiding map r(x,y)=(y,x*y) order, and exact H^2_R / H^2_Q over F_2, F_3, F_5).

Zero third-party imports, zero floats. Strictly pure algebra vocabulary (Guardrail 9).
"""

import json
import pathlib
import time
from collections import Counter, deque
from itertools import permutations, product
from typing import Dict, List, Set, Tuple

OUT_PATH = pathlib.Path(__file__).resolve().parent / "probe3_raw.json"


def canonical_magma(table: Tuple[Tuple[int, ...], ...], perms: List[Tuple[int, ...]]) -> Tuple[Tuple[int, ...], ...]:
    n = len(table)
    best = None
    for p in perms:
        inv = [0] * n
        for i, v in enumerate(p):
            inv[v] = i
        cand = tuple(tuple(p[table[inv[x]][inv[y]]] for y in range(n)) for x in range(n))
        if best is None or cand < best:
            best = cand
    return best


def enumerate_ld_magmas(n: int) -> Tuple[int, List[Tuple[Tuple[int, ...], ...]]]:
    """Exact backtracking with constraint propagation for ALL left self-distributive magmas of order n."""
    # Represent rows L_0..L_{n-1} as tuples of length n.
    # For n = 2, 3: direct fast backtracking; for n = 4: exact constraint-propagating backtracking!
    all_funcs = list(product(range(n), repeat=n))
    perms = list(permutations(range(n)))

    # Use S_{n-1} symmetry fixing 0 on row L_0 ONLY to speed up? No, even faster:
    # For n <= 3, simple row-by-row check is <0.05s.
    # For n == 4, assign cell-by-cell or row-by-row with eager constraints!
    # Let's assign row-by-row on S_n-conjugacy reps of L_0? Careful: to get exact total count AND all iso classes:
    # S_n acts on the set of ALL n^n functions f: X->X by conjugation, Wait: picking L_0 fixes element 0!
    # The subgroup S_{n-1} fixing 0 acts on L_0 by conjugating {1..n-1}; orbit size of L_0 under S_{n-1}
    # gives exact multiplicity for total count, and every iso class has a rep with canonical L_0 under S_{n-1}!
    sub_perms = [p for p in perms if p[0] == 0]
    l0_orbits: Dict[Tuple[int, ...], int] = {}
    for f in all_funcs:
        best_f = None
        for p in sub_perms:
            inv = [0] * n
            for i, v in enumerate(p):
                inv[v] = i
            cf = tuple(p[f[inv[y]]] for y in range(n))
            if best_f is None or cf < best_f:
                best_f = cf
        l0_orbits[best_f] = l0_orbits.get(best_f, 0) + 1

    # Pre-index functions by (pos, val) constraints for blazing fast lookup at n = 4!
    # Actually, maintain partial table `rows = [None]*n`, and `req[r]` = dict of forced {col: val} for unassigned row r!
    total_count = 0
    iso_set: Set[Tuple[Tuple[int, ...], ...]] = set()

    def search(rows: List, assigned_mask: int, mult: int) -> None:
        nonlocal total_count
        if assigned_mask == (1 << n) - 1:
            tbl = tuple(rows)
            total_count += mult
            iso_set.add(canonical_magma(tbl, perms))
            return

        # Compute forced constraints on EVERY unassigned row from all currently assigned pairs (x, y)
        forced: Dict[int, Dict[int, int]] = {r: {} for r in range(n) if not (assigned_mask & (1 << r))}
        assigned = [r for r in range(n) if assigned_mask & (1 << r)]
        for x in assigned:
            lx = rows[x]
            for y in assigned:
                ly = rows[y]
                t = lx[y]
                if assigned_mask & (1 << t):
                    lt = rows[t]
                    for z in range(n):
                        if lx[ly[z]] != lt[lx[z]]:
                            return
                else:
                    ft = forced[t]
                    for z in range(n):
                        col = lx[z]
                        val = lx[ly[z]]
                        prev = ft.get(col)
                        if prev is not None and prev != val:
                            return
                        ft[col] = val

        # Pick the unassigned row with the MOST forced columns (MRV heuristic -> massive pruning!)
        best_r = -1
        best_forced_cnt = -1
        for r, fr in forced.items():
            if len(fr) > best_forced_cnt:
                best_forced_cnt = len(fr)
                best_r = r

        fr = forced[best_r]
        free_cols = [c for c in range(n) if c not in fr]
        # Generate only functions matching `fr`
        for vals in product(range(n), repeat=len(free_cols)):
            cand_list = [0] * n
            for c, v in fr.items():
                cand_list[c] = v
            for c, v in zip(free_cols, vals):
                cand_list[c] = v
            cand = tuple(cand_list)
            # Immediate self-check for (best_r, best_r, z) if cand[best_r] == best_r (always holds)
            # or if cand[best_r] is already assigned!
            ok = True
            tb = cand[best_r]
            if tb != best_r and (assigned_mask & (1 << tb)):
                ltb = rows[tb]
                for z in range(n):
                    if cand[cand[z]] != ltb[cand[z]]:
                        ok = False
                        break
            if not ok:
                continue
            # Also check all (best_r, y, z) and (x, best_r, z) where target row is assigned (or == best_r)
            rows[best_r] = cand
            new_mask = assigned_mask | (1 << best_r)
            for y in assigned:
                ly = rows[y]
                t1 = cand[y]
                if new_mask & (1 << t1):
                    lt1 = rows[t1]
                    for z in range(n):
                        if cand[ly[z]] != lt1[cand[z]]:
                            ok = False
                            break
                    if not ok:
                        break
                lx = rows[y]
                t2 = lx[best_r]
                if new_mask & (1 << t2):
                    lt2 = rows[t2]
                    for z in range(n):
                        if lx[cand[z]] != lt2[lx[z]]:
                            ok = False
                            break
                    if not ok:
                        break
            if ok:
                search(rows, new_mask, mult)
            rows[best_r] = None

    for f0, mult in sorted(l0_orbits.items()):
        rows = [None] * n
        rows[0] = f0
        search(rows, 1, mult)

    return total_count, sorted(iso_set)


def enumerate_racks(n: int) -> Tuple[List[Tuple[Tuple[int, ...], ...]], List[Tuple[Tuple[int, ...], ...]]]:
    """Exact enumeration of ALL rack and quandle isomorphism classes of order n (works rapidly through n=5)."""
    perms = list(permutations(range(n)))
    # Precompute conjugation table: conj[p_idx][q_idx] = p o q o p^-1
    p_to_idx = {p: i for i, p in enumerate(perms)}
    n_p = len(perms)
    inv_p = []
    for p in perms:
        inv = [0] * n
        for i, v in enumerate(p):
            inv[v] = i
        inv_p.append(tuple(inv))

    conj = [[0] * n_p for _ in range(n_p)]
    for i, p in enumerate(perms):
        pi = inv_p[i]
        for j, q in enumerate(perms):
            c = tuple(p[q[pi[k]]] for k in range(n))
            conj[i][j] = p_to_idx[c]

    # S_{n-1} orbit reps for L_0
    sub_perms = [p for p in perms if p[0] == 0]
    l0_reps: Set[Tuple[int, ...]] = set()
    for p in perms:
        best = None
        for s in sub_perms:
            si = inv_p[p_to_idx[s]]
            c = tuple(s[p[si[k]]] for k in range(n))
            if best is None or c < best:
                best = c
        l0_reps.add(best)

    iso_racks: Set[Tuple[Tuple[int, ...], ...]] = set()

    def search_rack(row_idxs: List[int], assigned_mask: int) -> None:
        if assigned_mask == (1 << n) - 1:
            for x in range(n):
                ix = row_idxs[x]
                px = perms[ix]
                for y in range(n):
                    if conj[ix][row_idxs[y]] != row_idxs[px[y]]:
                        return
            tbl = tuple(perms[i] for i in row_idxs)
            iso_racks.add(canonical_magma(tbl, perms))
            return

        # Propagate EXACT rack equation: L_{L_x(y)} == L_x o L_y o L_x^-1!
        # Whenever x and y are assigned, t = L_x(y) is IMMEDIATELY forced to conj[row_idxs[x]][row_idxs[y]]!
        assigned = [r for r in range(n) if assigned_mask & (1 << r)]
        forced: Dict[int, int] = {}
        for x in assigned:
            ix = row_idxs[x]
            px = perms[ix]
            for y in assigned:
                iy = row_idxs[y]
                t = px[y]
                req = conj[ix][iy]
                if assigned_mask & (1 << t):
                    if row_idxs[t] != req:
                        return
                else:
                    prev = forced.get(t)
                    if prev is not None and prev != req:
                        return
                    forced[t] = req

        if forced:
            # Assign ALL forced rows simultaneously!
            new_rows = list(row_idxs)
            new_mask = assigned_mask
            for t, req in forced.items():
                new_rows[t] = req
                new_mask |= 1 << t
            search_rack(new_rows, new_mask)
            return

        # Pick first unassigned row
        r = next(i for i in range(n) if not (assigned_mask & (1 << i)))
        for cand_idx in range(n_p):
            cand = perms[cand_idx]
            # Check consistency against assigned rows
            ok = True
            tr = cand[r]
            if tr != r and (assigned_mask & (1 << tr)):
                if row_idxs[tr] != cand_idx:
                    continue
            for x in assigned:
                ix = row_idxs[x]
                px = perms[ix]
                # (x, r) -> t1 = px[r]
                t1 = px[r]
                if t1 == r:
                    if conj[ix][cand_idx] != cand_idx:
                        ok = False
                        break
                elif assigned_mask & (1 << t1):
                    if conj[ix][cand_idx] != row_idxs[t1]:
                        ok = False
                        break
                # (r, x) -> t2 = cand[x]
                t2 = cand[x]
                if t2 == r:
                    if conj[cand_idx][ix] != cand_idx:
                        ok = False
                        break
                elif assigned_mask & (1 << t2):
                    if conj[cand_idx][ix] != row_idxs[t2]:
                        ok = False
                        break
            if ok:
                row_idxs[r] = cand_idx
                search_rack(row_idxs, assigned_mask | (1 << r))
                row_idxs[r] = -1

    for f0 in sorted(l0_reps):
        row_idxs = [-1] * n
        row_idxs[0] = p_to_idx[f0]
        search_rack(row_idxs, 1)

    racks = sorted(iso_racks)
    quandles = [t for t in racks if all(t[x][x] == x for x in range(n))]
    return racks, quandles


def enumerate_ybe_nondegenerate(n: int) -> Tuple[List[dict], int, int]:
    """Exact enumeration of ALL non-degenerate bijective set-theoretic YBE solutions r(x,y)=(lam_x(y), rho_y(x))."""
    perms = list(permutations(range(n)))
    all_tuples = list(product(perms, repeat=n))

    # Break S_n symmetry on lam = (lam_0..lam_{n-1}) first to avoid redundant isomorphism checks
    lam_reps: Set[Tuple[Tuple[int, ...], ...]] = set()
    for lam in all_tuples:
        lam_reps.add(canonical_magma(lam, perms))

    def canonical_ybe(lam: Tuple[Tuple[int, ...], ...], rho: Tuple[Tuple[int, ...], ...]):
        best = None
        for p in perms:
            inv = [0] * n
            for i, v in enumerate(p):
                inv[v] = i
            clam = tuple(tuple(p[lam[inv[x]][inv[y]]] for y in range(n)) for x in range(n))
            crho = tuple(tuple(p[rho[inv[y]][inv[x]]] for x in range(n)) for y in range(n))
            cand = (clam, crho)
            if best is None or cand < best:
                best = cand
        return best

    iso_sols: Set = set()
    triples = list(product(range(n), repeat=3))
    pairs = [(x, y) for x in range(n) for y in range(n)]

    for lam in sorted(lam_reps):
        for rho in all_tuples:
            # 1. Check bijectivity of r(x, y) = (lam[x][y], rho[y][x])
            img = {(lam[x][y], rho[y][x]) for x, y in pairs}
            if len(img) != n * n:
                continue
            # 2. Check set-theoretic YBE: r1 r2 r1 == r2 r1 r2 on all n^3 triples
            ok = True
            for x, y, z in triples:
                # LHS: r1(x, y, z) -> (a, b, z) -> r2 -> (a, c, d) -> r1 -> (e, f, d)
                a1, b1 = lam[x][y], rho[y][x]
                c1, d1 = lam[b1][z], rho[z][b1]
                e1, f1 = lam[a1][c1], rho[c1][a1]
                # RHS: r2(x, y, z) -> (x, u, v) -> r1 -> (w, p, v) -> r2 -> (w, q, s)
                u2, v2 = lam[y][z], rho[z][y]
                w2, p2 = lam[x][u2], rho[u2][x]
                q2, s2 = lam[p2][v2], rho[v2][p2]
                if (e1, f1, d1) != (w2, q2, s2):
                    ok = False
                    break
            if ok:
                iso_sols.add(canonical_ybe(lam, rho))

    records = []
    inv_cnt = 0
    noninv_cnt = 0
    for lam, rho in sorted(iso_sols):
        # Compute exact order of r on X^2
        rmap = {(x, y): (lam[x][y], rho[y][x]) for x, y in pairs}
        cur = dict(rmap)
        ord_r = 1
        while any(cur[k] != k for k in pairs):
            cur = {k: rmap[cur[k]] for k in pairs}
            ord_r += 1
        is_inv = (ord_r <= 2)
        if is_inv:
            inv_cnt += 1
        else:
            noninv_cnt += 1
        # Check if r is a pure rack solution (lam_x = id or rho_y = id)
        is_left_rack = all(lam[x] == tuple(range(n)) for x in range(n))
        is_right_rack = all(rho[y] == tuple(range(n)) for y in range(n))
        # Compute permutation group generated by {lam_x, rho_y}
        gens = set(lam) | set(rho)
        grp = {tuple(range(n))}
        q = deque(grp)
        while q:
            g = q.popleft()
            for h in gens:
                gh = tuple(g[h[i]] for i in range(n))
                if gh not in grp:
                    grp.add(gh)
                    q.append(gh)
        abelian = all(
            tuple(g[h[i]] for i in range(n)) == tuple(h[g[i]] for i in range(n))
            for g in gens
            for h in gens
        )
        # Check if square-free: r(x, x) == (x, x)
        sq_free = all(rmap[(x, x)] == (x, x) for x in range(n))
        records.append({
            "lam": [list(row) for row in lam],
            "rho": [list(row) for row in rho],
            "ord_r": ord_r,
            "involutive": is_inv,
            "group_order": len(grp),
            "abelian_actions": abelian,
            "square_free": sq_free,
            "is_rack_side": is_left_rack or is_right_rack,
        })
    return records, inv_cnt, noninv_cnt


def rank_mod_p(rows: List[List[int]], ncols: int, p: int) -> int:
    mat = [[v % p for v in r] for r in rows]
    r_idx = 0
    for c in range(ncols):
        piv = -1
        for i in range(r_idx, len(mat)):
            if mat[i][c] % p != 0:
                piv = i
                break
        if piv == -1:
            continue
        mat[r_idx], mat[piv] = mat[piv], mat[r_idx]
        inv_v = pow(mat[r_idx][c], -1, p)
        mat[r_idx] = [(v * inv_v) % p for v in mat[r_idx]]
        for i in range(len(mat)):
            if i != r_idx and mat[i][c] != 0:
                fac = mat[i][c]
                mat[i] = [(mat[i][j] - fac * mat[r_idx][j]) % p for j in range(ncols)]
        r_idx += 1
    return r_idx


def cohomology_h2(table: Tuple[Tuple[int, ...], ...], p: int) -> Tuple[int, int]:
    """Exact (dim H^2_R(X, F_p), dim H^2_Q(X, F_p)) for left self-distributive magma/rack/quandle."""
    n = len(table)
    ncols = n * n

    def idx(x: int, y: int) -> int:
        return x * n + y

    # 2-cocycle equations: phi(y, z) + phi(x, y*z) - phi(x, z) - phi(x*y, x*z) == 0 mod p
    eq_r: List[List[int]] = []
    for x in range(n):
        for y in range(n):
            xy = table[x][y]
            for z in range(n):
                yz = table[y][z]
                xz = table[x][z]
                row = [0] * ncols
                row[idx(y, z)] = (row[idx(y, z)] + 1) % p
                row[idx(x, yz)] = (row[idx(x, yz)] + 1) % p
                row[idx(x, z)] = (row[idx(x, z)] - 1) % p
                row[idx(xy, xz)] = (row[idx(xy, xz)] - 1) % p
                if any(row):
                    eq_r.append(row)

    rk_r = rank_mod_p(eq_r, ncols, p)
    dim_z2_r = ncols - rk_r

    # Quandle 2-cocycles add phi(x, x) == 0
    eq_q = list(eq_r)
    for x in range(n):
        row = [0] * ncols
        row[idx(x, x)] = 1
        eq_q.append(row)
    rk_q = rank_mod_p(eq_q, ncols, p)
    dim_z2_q = ncols - rk_q

    # 1-coboundary basis: for each basis function e_a (a=0..n-1), (d e_a)(x, y) = e_a(y) - e_a(x*y)
    b_rows: List[List[int]] = []
    for a in range(n):
        row = [0] * ncols
        for x in range(n):
            for y in range(n):
                val = (1 if y == a else 0) - (1 if table[x][y] == a else 0)
                row[idx(x, y)] = val % p
        if any(row):
            b_rows.append(row)
    dim_b2 = rank_mod_p(b_rows, ncols, p)

    # Note: for non-quandles, B^2 may not lie inside Z^2_Q, so compute dim H^2_Q strictly when idempotent!
    is_idem = all(table[x][x] == x for x in range(n))
    h2_r = dim_z2_r - dim_b2
    h2_q = (dim_z2_q - dim_b2) if is_idem else -1
    return h2_r, h2_q


def classify_ld_family(tables: List[Tuple[Tuple[int, ...], ...]], compute_h2_connected: bool = False) -> dict:
    """Compute full Regime-1 / Regime-3 algebraic invariants for every isomorphism class in a family."""
    n = len(tables[0])
    pairs = [(x, y) for x in range(n) for y in range(n)]

    summary = Counter()
    inn_order_hist = Counter()
    r_cycle_hist = Counter()
    regime3_examples = []

    for tbl in tables:
        is_rack = all(len(set(tbl[x])) == n for x in range(n))
        is_quandle = is_rack and all(tbl[x][x] == x for x in range(n))
        is_idem = all(tbl[x][x] == x for x in range(n))
        comm_def = sum(1 for x in range(n) for y in range(n) if tbl[x][y] != tbl[y][x])

        # Inner action semigroup Inn(X) = <L_0..L_{n-1}> under function composition
        gens = list(set(tbl))
        semi = set(gens)
        q = deque(gens)
        while q:
            f = q.popleft()
            for g in gens:
                fg = tuple(f[g[i]] for i in range(n))
                if fg not in semi:
                    semi.add(fg)
                    q.append(fg)
        inn_abelian = all(
            tuple(f[g[i]] for i in range(n)) == tuple(g[f[i]] for i in range(n))
            for f in gens
            for g in gens
        )
        # Orbit partition of X under Inn(X) (undirected reachability)
        adj = {x: set() for x in range(n)}
        for x in range(n):
            for f in gens:
                y = f[x]
                adj[x].add(y)
                adj[y].add(x)
        seen = set()
        orbits = []
        for x in range(n):
            if x not in seen:
                comp = set()
                cq = deque([x])
                while cq:
                    u = cq.popleft()
                    if u not in comp:
                        comp.add(u)
                        seen.add(u)
                        for v in adj[u]:
                            if v not in comp:
                                cq.append(v)
                orbits.append(len(comp))
        connected = (len(orbits) == 1)

        # Double-crossing map r(x, y) = (y, x*y) on X^2: analyze cycle lengths & whether r^2 == id on periodic core
        rmap = {(x, y): (y, tbl[x][y]) for x, y in pairs}
        # Compute period of every periodic point under r
        per_lens = set()
        r_bijective = (len(set(rmap.values())) == n * n)
        for st in pairs:
            vis = {}
            cur = st
            step = 0
            while cur not in vis:
                vis[cur] = step
                cur = rmap[cur]
                step += 1
            per_lens.add(step - vis[cur])
        # LCM of periodic orbit lengths = order on periodic core
        ord_core = 1
        for pl in per_lens:
            a, b = ord_core, pl
            while b:
                a, b = b, a % b
            ord_core = (ord_core * pl) // a

        # Regime-3 criteria:
        # Strict Regime 3 (non-abelian inner action): not inn_abelian
        # Braided Regime 3 (non-involutive double-crossing on periodic core): ord_core > 2
        # Note: trivial projection x*y=y has r(x,y)=(y,y), ord_core=1; constant swap on 2 has r(x,y)=(y,1-x), ord_core=4!
        if is_rack:
            summary["racks"] += 1
        if is_quandle:
            summary["quandles"] += 1
        if not is_rack:
            summary["non_rack_ld"] += 1
        if comm_def == 0:
            summary["commutative"] += 1
        if not inn_abelian:
            summary["non_abelian_inn"] += 1
            if is_rack:
                summary["non_abelian_racks"] += 1
            if is_quandle:
                summary["non_abelian_quandles"] += 1
            if not is_rack:
                summary["non_abelian_non_rack_ld"] += 1
        if ord_core > 2:
            summary["braided_ord_gt_2"] += 1
            if is_quandle:
                summary["braided_quandles_ord_gt_2"] += 1
            if is_rack and not is_quandle:
                summary["braided_nonquandle_racks_ord_gt_2"] += 1
            if not is_rack:
                summary["braided_non_rack_ld_ord_gt_2"] += 1
        if is_quandle and connected and not inn_abelian:
            summary["connected_non_abelian_quandles"] += 1
        if is_rack and connected and not inn_abelian:
            summary["connected_non_abelian_racks"] += 1

        inn_order_hist[len(semi)] += 1
        r_cycle_hist[ord_core] += 1

        # Record detailed info for non-abelian classes (or all classes if n <= 3, or connected quandles)
        if (not inn_abelian) or (compute_h2_connected and is_quandle and connected and len(semi) > 1):
            rec = {
                "table": [list(r) for r in tbl],
                "is_rack": is_rack,
                "is_quandle": is_quandle,
                "is_idempotent": is_idem,
                "comm_defect": comm_def,
                "inn_order": len(semi),
                "inn_abelian": inn_abelian,
                "connected": connected,
                "orbit_sizes": sorted(orbits),
                "r_bijective": r_bijective,
                "r_core_order": ord_core,
            }
            if compute_h2_connected and is_rack:
                rec["h2_F2"] = list(cohomology_h2(tbl, 2))
                rec["h2_F3"] = list(cohomology_h2(tbl, 3))
                rec["h2_F5"] = list(cohomology_h2(tbl, 5))
            regime3_examples.append(rec)

    return {
        "n": n,
        "iso_count": len(tables),
        "summary": dict(sorted(summary.items())),
        "inn_order_hist": {str(k): v for k, v in sorted(inn_order_hist.items())},
        "r_core_order_hist": {str(k): v for k, v in sorted(r_cycle_hist.items())},
        "non_abelian_or_connected_records": regime3_examples,
    }


def main() -> None:
    t0 = time.time()
    out = {"benchmarks": {}, "ld_magmas": {}, "racks_quandles_n5": {}, "ybe": {}}

    # 1. Exact LD-magmas for n = 2, 3, 4
    for n in (2, 3, 4):
        ts = time.time()
        tot, iso = enumerate_ld_magmas(n)
        dt = time.time() - ts
        cls = classify_ld_family(iso, compute_h2_connected=(n <= 4))
        cls["total_labeled_tables"] = tot
        cls["elapsed_ms"] = int(dt * 1000)
        out["ld_magmas"][str(n)] = cls
        out["benchmarks"][f"ld_n{n}"] = {
            "total": tot,
            "iso": len(iso),
            "racks": cls["summary"].get("racks", 0),
            "quandles": cls["summary"].get("quandles", 0),
        }
        print(
            f"[LD n={n}] total={tot} iso={len(iso)} racks={cls['summary'].get('racks',0)} "
            f"quandles={cls['summary'].get('quandles',0)} non_ab_inn={cls['summary'].get('non_abelian_inn',0)} "
            f"(racks={cls['summary'].get('non_abelian_racks',0)}, quandles={cls['summary'].get('non_abelian_quandles',0)}, "
            f"non_rack_ld={cls['summary'].get('non_abelian_non_rack_ld',0)}) "
            f"braided_ord>2={cls['summary'].get('braided_ord_gt_2',0)} ({dt:.2f}s)"
        )

    # 2. Exact Racks & Quandles at n = 5 (OEIS A181770 = 74, A181769 = 22)
    ts = time.time()
    racks5, quandles5 = enumerate_racks(5)
    dt5 = time.time() - ts
    cls5 = classify_ld_family(racks5, compute_h2_connected=True)
    cls5["elapsed_ms"] = int(dt5 * 1000)
    out["racks_quandles_n5"] = cls5
    out["benchmarks"]["racks_quandles_n5"] = {"racks": len(racks5), "quandles": len(quandles5)}
    print(
        f"[Racks/Quandles n=5] racks={len(racks5)} quandles={len(quandles5)} "
        f"non_ab_racks={cls5['summary'].get('non_abelian_racks',0)} "
        f"non_ab_quandles={cls5['summary'].get('non_abelian_quandles',0)} "
        f"conn_non_ab_quandles={cls5['summary'].get('connected_non_abelian_quandles',0)} ({dt5:.2f}s)"
    )

    # 3. Exact Non-Degenerate Set-Theoretic Yang-Baxter Solutions at n = 2, 3
    for n in (2, 3):
        ts = time.time()
        recs, inv_c, noninv_c = enumerate_ybe_nondegenerate(n)
        dt = time.time() - ts
        ord_hist = Counter(r["ord_r"] for r in recs)
        nonab_c = sum(1 for r in recs if not r["abelian_actions"])
        nonab_noninv = sum(1 for r in recs if (not r["abelian_actions"]) and (not r["involutive"]))
        out["ybe"][str(n)] = {
            "total_iso": len(recs),
            "involutive_iso": inv_c,
            "non_involutive_iso": noninv_c,
            "non_abelian_actions": nonab_c,
            "non_abelian_and_non_involutive": nonab_noninv,
            "ord_r_hist": {str(k): v for k, v in sorted(ord_hist.items())},
            "records": recs,
            "elapsed_ms": int(dt * 1000),
        }
        out["benchmarks"][f"ybe_n{n}"] = {"involutive": inv_c, "non_involutive": noninv_c, "total": len(recs)}
        print(
            f"[YBE n={n}] total={len(recs)} involutive={inv_c} non_involutive={noninv_c} "
            f"non_ab={nonab_c} non_ab_non_inv={nonab_noninv} ord_r={dict(sorted(ord_hist.items()))} ({dt:.2f}s)"
        )

    out["total_elapsed_ms"] = int((time.time() - t0) * 1000)
    OUT_PATH.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(f"Saved {OUT_PATH} in {out['total_elapsed_ms']}ms")


if __name__ == "__main__":
    main()
