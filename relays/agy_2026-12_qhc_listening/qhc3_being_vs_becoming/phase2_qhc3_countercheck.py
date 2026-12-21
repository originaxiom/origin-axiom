#!/usr/bin/env python3
"""QHC-3 Phase-2 Disjoint Zero-Trust Countercheck (Guardrail 6).

Zero shared imports with phase2_qhc3_producer.py. Uses independent algorithms:
- Theorem 1: Dual rho_0-indexed YBE enumeration (fixing rho_0 in Stab(0) reps instead of lam_0),
  independent S_n canonicalization, independent R_erode/2L symmetry & frozen-twin check.
- Theorem 2: Forward/backward BFS mutual-reachability SCCs (instead of Tarjan), matrix-row
  GF(2) Gaussian elimination (list[list[int]], NOT bitmasks) for Carter-Saito H^2_Q(T_4, F_2).
- Theorem 3: Independent DFS exhaustive finite closure for all 60 loop-creating rules across
  all 16 overlaps + Plump contexts; independent half-edge dart-map (next/twin/orig) for 2D
  Pachner pentagons; independent union-find wire-contraction Lafont combinator evaluator.

Zero AST float/complex/BoolOp-bool/lambda/Div. Pure-math vocabulary only (Guardrail 9).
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


# ---------------- Countercheck 1: Dual rho-Indexed YBE + 2L Rewriting ----------------

def perm_inv(p: Tuple[int, ...]) -> Tuple[int, ...]:
    res = [0] * len(p)
    for i, v in enumerate(p):
        res[v] = i
    return tuple(res)


def perm_mul(a: Tuple[int, ...], b: Tuple[int, ...]) -> Tuple[int, ...]:
    return tuple(a[b[i]] for i in range(len(a)))


def stab0_reps_cc(n: int) -> List[Tuple[int, ...]]:
    ps = list(itertools.permutations(range(n)))
    s0 = [g for g in ps if g[0] == 0]
    seen = set()
    reps = []
    for p in ps:
        if p in seen:
            continue
        reps.append(p)
        for g in s0:
            seen.add(perm_mul(perm_mul(g, p), perm_inv(g)))
    return reps


def ybe_triple_ok(lam: Tuple[Tuple[int, ...], ...], rho: Tuple[Tuple[int, ...], ...], n: int) -> bool:
    for a in range(n):
        for b in range(n):
            for c in range(n):
                x1, y1 = lam[a][b], rho[b][a]
                y2, z2 = lam[y1][c], rho[c][y1]
                x3, y3 = lam[x1][y2], rho[y2][x1]
                u1, v1 = lam[b][c], rho[c][b]
                w2, u2 = lam[a][u1], rho[u1][a]
                u3, v3 = lam[u2][v1], rho[v1][u2]
                if (x3, y3, z2) != (w2, u3, v3):
                    return False
    return True


def canon_pair_cc(lam: Tuple[Tuple[int, ...], ...], rho: Tuple[Tuple[int, ...], ...], n: int, ps: List[Tuple[int, ...]]) -> Tuple:
    best = None
    for g in ps:
        gi = perm_inv(g)
        nl = tuple(tuple(g[lam[gi[i]][gi[j]]] for j in range(n)) for i in range(n))
        nr = tuple(tuple(g[rho[gi[j]][gi[i]]] for i in range(n)) for j in range(n))
        c = (nl, nr)
        if best is None or c < best:
            best = c
    return best


def dual_enum_ybe(n: int) -> List[Tuple]:
    """Enumerate all non-degenerate YBE by indexing on rho (3rd coordinate relation) instead of lam."""
    ps = list(itertools.permutations(range(n)))
    reps = stab0_reps_cc(n)
    mul = {(a, b): perm_mul(a, b) for a in ps for b in ps}
    sols = set()
    for r0 in reps:
        for rest in itertools.product(ps, repeat=n - 1):
            rho = (r0,) + rest
            # 3rd coordinate YBE relation: rho_z o rho_y == rho_{rho_z(y)} o rho_{lam_y(z)}
            cands_by_y: List[List[Set[int]]] = [[set() for _ in range(n)] for _ in range(n)]
            ok = True
            for y in range(n):
                for z in range(n):
                    lhs = mul[(rho[z], rho[y])]
                    rzy = rho[z][y]
                    al = {u for u in range(n) if mul[(rho[rzy], rho[u])] == lhs}
                    if not al:
                        ok = False
                        break
                    cands_by_y[y][z] = al
                if not ok:
                    break
            if not ok:
                continue
            lam_opts = []
            for y in range(n):
                opts = [p for p in ps if all(p[z] in cands_by_y[y][z] for z in range(n))]
                if not opts:
                    ok = False
                    break
                lam_opts.append(opts)
            if not ok:
                continue
            for lam in itertools.product(*lam_opts):
                if ybe_triple_ok(lam, rho, n):
                    sols.add(canon_pair_cc(lam, rho, n, ps))
    return sorted(sols)


def dual_enum_n4_inv_and_etrev() -> Tuple[List[Tuple], List[Tuple], int]:
    """Dual rho-indexed n=4 enumeration of involutive YBE and tau r tau = r^-1 YBE."""
    n = 4
    ps = list(itertools.permutations(range(n)))
    invs = {p: perm_inv(p) for p in ps}
    reps = stab0_reps_cc(n)
    mul = {(a, b): perm_mul(a, b) for a in ps for b in ps}

    inv_iso = set()
    et_iso = set()
    for r0 in reps:
        for r1 in ps:
            for r2 in ps:
                for r3 in ps:
                    rho = (r0, r1, r2, r3)
                    # Involutive: r^2 = id => rho_{rho_y(x)}(lam_x(y)) == y => lam_x(y) = rho_{rho_y(x)}^-1(y)
                    lam_inv = []
                    ok_i = True
                    for x in range(n):
                        row = tuple(invs[rho[rho[y][x]]][y] for y in range(n))
                        if len(set(row)) != n:
                            ok_i = False
                            break
                        lam_inv.append(row)
                    if ok_i:
                        lt = tuple(lam_inv)
                        if ybe_triple_ok(lt, rho, n):
                            inv_iso.add(canon_pair_cc(lt, rho, n, ps))

                    # Exchange-time-reversal: rho_{lam_y(x)}(rho_x(y)) == y AND rho_z o rho_y == rho_{rho_z(y)} o rho_{lam_y(z)}
                    cands_by_y: List[List[Set[int]]] = [[set() for _ in range(n)] for _ in range(n)]
                    ok_e = True
                    for y in range(n):
                        for z in range(n):
                            lhs = mul[(rho[z], rho[y])]
                            rzy = rho[z][y]
                            al = {
                                u for u in range(n)
                                if rho[u][rzy] == y and mul[(rho[rzy], rho[u])] == lhs
                            }
                            if not al:
                                ok_e = False
                                break
                            cands_by_y[y][z] = al
                        if not ok_e:
                            break
                    if not ok_e:
                        continue
                    lam_opts = []
                    for y in range(n):
                        opts = [p for p in ps if all(p[z] in cands_by_y[y][z] for z in range(n))]
                        if not opts:
                            ok_e = False
                            break
                        lam_opts.append(opts)
                    if not ok_e:
                        continue
                    for lam in itertools.product(*lam_opts):
                        sym1 = True
                        for x in range(n):
                            for y in range(n):
                                if lam[rho[x][y]][lam[y][x]] != x:
                                    sym1 = False
                                    break
                            if not sym1:
                                break
                        if sym1 and ybe_triple_ok(lam, rho, n):
                            et_iso.add(canon_pair_cc(lam, rho, n, ps))

    labeled = set()
    for lam, rho in et_iso:
        for g in ps:
            gi = invs[g]
            nl = tuple(tuple(g[lam[gi[i]][gi[j]]] for j in range(n)) for i in range(n))
            nr = tuple(tuple(g[rho[gi[j]][gi[i]]] for i in range(n)) for j in range(n))
            labeled.add((nl, nr))
    return sorted(inv_iso), sorted(et_iso), len(labeled)


def classify_ybe_cc(sols: List[Tuple], n: int) -> dict:
    mirror_nonab = 0
    etrev = 0
    etrev_nonab = 0
    nonab = 0
    inv_cnt = 0
    for lam, rho in sols:
        rmap = {(x, y): (lam[x][y], rho[y][x]) for x in range(n) for y in range(n)}
        bij = (len(set(rmap.values())) == n * n)
        is_inv = bij and all(rmap[rmap[k]] == k for k in rmap)
        is_mir = all((rho[x][y], lam[y][x]) == (lam[x][y], rho[y][x]) for x in range(n) for y in range(n))
        is_et = bij and all(rmap[(rho[x][y], lam[y][x])] == (x, y) for x in range(n) for y in range(n))
        gens = list(set(lam) | set(rho))
        is_na = any(perm_mul(a, b) != perm_mul(b, a) for a in gens for b in gens)
        if is_inv:
            inv_cnt += 1
        if is_na:
            nonab += 1
        if is_mir and is_na:
            mirror_nonab += 1
        if is_et:
            etrev += 1
            if is_na:
                etrev_nonab += 1
    return {
        "total": len(sols),
        "involutive": inv_cnt,
        "non_abelian": nonab,
        "mirror_sym_non_ab": mirror_nonab,
        "exch_trev": etrev,
        "exch_trev_non_ab": etrev_nonab,
    }


def countercheck_1(prod: dict) -> int:
    diffs = 0
    t1 = prod["theorem_1_symmetry_spontaneity_rivals"]

    y2 = dual_enum_ybe(2)
    y3 = dual_enum_ybe(3)
    i4, e4_iso, e4_lab = dual_enum_n4_inv_and_etrev()

    c2 = classify_ybe_cc(y2, 2)
    c3 = classify_ybe_cc(y3, 3)
    c4i = classify_ybe_cc(i4, 4)
    c4e = classify_ybe_cc(e4_iso, 4)

    for got, exp_d in ((c2, t1["ybe_n2"]), (c3, t1["ybe_n3"]), (c4i, t1["ybe_n4_involutive"]), (c4e, t1["v2_n4_exch_trev_rivals"]["iso_summary"])):
        for k, v in got.items():
            if exp_d[k] != v:
                diffs += 1
    if e4_lab != t1["v2_n4_exch_trev_rivals"]["labeled_count"]:
        diffs += 1
    if [c2["involutive"], c3["involutive"], c4i["involutive"]] != t1["oeis_A290887"]:
        diffs += 1

    # Check non-abelian 16/16 disagreement count independently
    na4 = [s for s in e4_iso if classify_ybe_cc([s], 4)["non_abelian"] == 1]
    d16 = 0
    for i in range(len(na4)):
        for j in range(i + 1, len(na4)):
            l1, r1 = na4[i]
            l2, r2 = na4[j]
            if all((l1[x][y], r1[y][x]) != (l2[x][y], r2[y][x]) for x in range(4) for y in range(4)):
                d16 += 1
    if d16 != t1["v2_n4_exch_trev_rivals"]["non_ab_pairs_disagree_16_of_16"]:
        diffs += 1

    # Check T_4 exclusion directly
    t4 = ((0, 2, 3, 1), (3, 1, 0, 2), (1, 3, 2, 0), (2, 0, 1, 3))
    kei_v = sum(1 for x in range(4) for y in range(4) if t4[t4[y][x]][x] != y)
    if kei_v != t1["t4_exch_trev_exclusion"]["t4_kei_violations"] or kei_v == 0:
        diffs += 1

    # Independent verification of R_erode (aaa->b, bbb->a) synchronous invariance & async frozen mirror twins
    def step_erode_sync(w: str) -> str:
        n = len(w)
        out = []
        for i in range(n):
            tri = w[(i - 1) % n] + w[i] + w[(i + 1) % n]
            if tri == "aaa":
                out.append("b")
            elif tri == "bbb":
                out.append("a")
            else:
                out.append(w[i])
        return "".join(out)

    def chi4_cc(w: str) -> int:
        s = w + w[:3]
        return sum(1 for i in range(len(w)) if s[i : i + 4] == "aaba") - sum(1 for i in range(len(w)) if s[i : i + 4] == "abaa")

    # Check synchronous palindrome preservation on all 4 frozen seeds
    for sd in ("aba", "abba", "aabbabbaa", "abbbba"):
        cur = sd
        for _ in range(20):
            cur = step_erode_sync(cur)
            if chi4_cc(cur) != 0:
                diffs += 1

    # Check asynchronous firing on aabbabbaa: firing index 0 vs index 8 gives frozen mirror twins
    def async_erode(w: str) -> List[str]:
        n = len(w)
        res = []
        for i in range(n):
            tri = w[(i - 1) % n] + w[i] + w[(i + 1) % n]
            if tri == "aaa":
                res.append(w[:i] + "b" + w[i + 1 :])
            elif tri == "bbb":
                res.append(w[:i] + "a" + w[i + 1 :])
        return res

    kids = async_erode("aabbabbaa")
    if len(kids) != 2:
        diffs += 1
    else:
        w1, w2 = kids[0], kids[1]
        if async_erode(w1) or async_erode(w2):
            diffs += 1
        if chi4_cc(w1) + chi4_cc(w2) != 0 or abs(chi4_cc(w1)) != 1:
            diffs += 1
        # Check mirror relation modulo cyclic rotation
        rots_rev = {w1[::-1][i:] + w1[::-1][:i] for i in range(len(w1))}
        if w2 not in rots_rev:
            diffs += 1

    # Verify exact 1/96 trapped count independently
    pal_outs = ["a", "b", "aa", "bb"]
    outs = ["a", "b", "aa", "ab", "ba", "bb"]
    sw = str.maketrans("ab", "ba")
    trap_96 = 0
    for o_ss in pal_outs:
        for o_dd in pal_outs:
            for o_sd in outs:
                ra = {("S", "S"): o_ss, ("D", "D"): o_dd, ("S", "D"): o_sd, ("D", "S"): o_sd[::-1]}
                rb = {k: v.translate(sw) for k, v in ra.items()}

                def mrot(w: str) -> str:
                    return min(w[i:] + w[:i] for i in range(len(w)))

                found_t = False
                for seed in ("abba", "aabbabbaa"):
                    r0 = mrot(seed)
                    vis = {r0}
                    adj: Dict[str, Set[str]] = {r0: set()}
                    chi_m: Dict[str, int] = {}
                    bnd: Set[str] = set()
                    q = deque([(seed, 0)])
                    while q:
                        cur, dep = q.popleft()
                        cr = mrot(cur)
                        if dep >= 5:
                            bnd.add(cr)
                            continue
                        n = len(cur)
                        for i in range(n):
                            c = cur[i]
                            ls = "S" if cur[(i - 1) % n] == c else "D"
                            rs = "S" if cur[(i + 1) % n] == c else "D"
                            im = ra[(ls, rs)] if c == "a" else rb[(ls, rs)]
                            if im == c:
                                continue
                            nxt = cur[:i] + im + cur[i + 1 :]
                            if len(nxt) > 16:
                                bnd.add(cr)
                                continue
                            nr = mrot(nxt)
                            adj[cr].add(nr)
                            if nr not in vis:
                                vis.add(nr)
                                adj[nr] = set()
                                c4 = chi4_cc(nxt)
                                if c4 != 0:
                                    chi_m[nr] = c4
                                q.append((nxt, dep + 1))
                    for cr, cv in chi_m.items():
                        fv = {cr}
                        fq = deque([cr])
                        ok_b = True
                        while fq:
                            u = fq.popleft()
                            if u in bnd or u not in chi_m or chi_m[u] * cv <= 0:
                                ok_b = False
                                break
                            for v in adj[u]:
                                if v not in fv:
                                    fv.add(v)
                                    fq.append(v)
                        if ok_b:
                            found_t = True
                            break
                    if found_t:
                        break
                if found_t:
                    trap_96 += 1
    if trap_96 != t1["strict_rev_2l_ab_sym_96"]["trapped_count"]:
        diffs += 1

    # Verify exact 2/64 trapped count and 0/64 sync count for strict_rev_2l_ca_64 independently
    trap_64 = 0
    sync_nz_64 = 0
    for aaa, bab, aba, bbb, aab, abb in itertools.product("ab", repeat=6):
        tbl = {"aaa": aaa, "bab": bab, "aba": aba, "bbb": bbb, "aab": aab, "baa": aab, "abb": abb, "bba": abb}

        def mrot64(w: str) -> str:
            return min(w[i:] + w[:i] for i in range(len(w)))

        has_sc = False
        for sd in ("aba", "abba", "aabbabbaa", "abbbba"):
            cur = sd
            for _ in range(20):
                n = len(cur)
                cur = "".join(tbl[cur[(i - 1) % n] + cur[i] + cur[(i + 1) % n]] for i in range(n))
                if chi4_cc(cur) != 0:
                    has_sc = True
                    break
            if has_sc:
                break
        if has_sc:
            sync_nz_64 += 1

        found_t64 = False
        for seed in ("abba", "aabbabbaa"):
            r0 = mrot64(seed)
            vis = {r0}
            adj: Dict[str, Set[str]] = {r0: set()}
            chi_m: Dict[str, int] = {}
            bnd: Set[str] = set()
            q = deque([(seed, 0)])
            while q:
                cur, dep = q.popleft()
                cr = mrot64(cur)
                if dep >= 5:
                    bnd.add(cr)
                    continue
                n = len(cur)
                for i in range(n):
                    im = tbl[cur[(i - 1) % n] + cur[i] + cur[(i + 1) % n]]
                    if im == cur[i]:
                        continue
                    nxt = cur[:i] + im + cur[i + 1 :]
                    nr = mrot64(nxt)
                    adj[cr].add(nr)
                    if nr not in vis:
                        vis.add(nr)
                        adj[nr] = set()
                        c4 = chi4_cc(nxt)
                        if c4 != 0:
                            chi_m[nr] = c4
                        q.append((nxt, dep + 1))
            for cr, cv in chi_m.items():
                fv = {cr}
                fq = deque([cr])
                ok_b = True
                while fq:
                    u = fq.popleft()
                    if u in bnd or u not in chi_m or chi_m[u] * cv <= 0:
                        ok_b = False
                        break
                    for v in adj[u]:
                        if v not in fv:
                            fv.add(v)
                            fq.append(v)
                if ok_b:
                    found_t64 = True
                    break
            if found_t64:
                break
        if found_t64:
            trap_64 += 1
    if trap_64 != t1["strict_rev_2l_ca_64"]["trapped_count"] or sync_nz_64 != t1["strict_rev_2l_ca_64"]["sync_nonzero_chi4"]:
        diffs += 1
    return diffs


# ---------------- Countercheck 2: Matrix-Row GF(2) Cocycle + BFS Mutual-Reachability SCC ----------------

def gf2_rref_matrix(mat: List[List[int]]) -> Tuple[List[List[int]], List[int]]:
    m = [list(r) for r in mat]
    if not m:
        return m, []
    nrows, ncols = len(m), len(m[0])
    piv_cols = []
    r = 0
    for c in range(ncols):
        piv = -1
        for i in range(r, nrows):
            if m[i][c] == 1:
                piv = i
                break
        if piv == -1:
            continue
        m[r], m[piv] = m[piv], m[r]
        for i in range(nrows):
            if i != r and m[i][c] == 1:
                for j in range(c, ncols):
                    m[i][j] ^= m[r][j]
        piv_cols.append(c)
        r += 1
        if r == nrows:
            break
    return m, piv_cols


def bfs_scc_and_dag_height(n_nodes: int, adj: List[List[int]]) -> Tuple[int, int, int, int, int, List[List[int]], List[int]]:
    """Disjoint O(V(V+E)) forward/backward BFS SCC computation (zero Tarjan recursion/stacks)."""
    rev_adj = [[] for _ in range(n_nodes)]
    und_adj = [set() for _ in range(n_nodes)]
    for u in range(n_nodes):
        for v in adj[u]:
            rev_adj[v].append(u)
            und_adj[u].add(v)
            und_adj[v].add(u)

    # WCC via BFS
    wcc_vis = [False] * n_nodes
    wccs = []
    for s in range(n_nodes):
        if wcc_vis[s]:
            continue
        comp = []
        q = deque([s])
        wcc_vis[s] = True
        while q:
            u = q.popleft()
            comp.append(u)
            for v in und_adj[u]:
                if not wcc_vis[v]:
                    wcc_vis[v] = True
                    q.append(v)
        wccs.append(comp)

    # SCC via mutual reachability
    scc_id = [-1] * n_nodes
    sccs = []
    for s in range(n_nodes):
        if scc_id[s] != -1:
            continue
        fwd = {s}
        q = deque([s])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if v not in fwd:
                    fwd.add(v)
                    q.append(v)
        bwd = {s}
        q = deque([s])
        while q:
            u = q.popleft()
            for v in rev_adj[u]:
                if v not in bwd:
                    bwd.add(v)
                    q.append(v)
        comp = sorted(fwd & bwd)
        cid = len(sccs)
        for u in comp:
            scc_id[u] = cid
        sccs.append(comp)

    # Condensation DAG height via Kahn topological relaxation
    ns = len(sccs)
    dag = [set() for _ in range(ns)]
    indeg = [0] * ns
    for u in range(n_nodes):
        su = scc_id[u]
        for v in adj[u]:
            sv = scc_id[v]
            if su != sv and sv not in dag[su]:
                dag[su].add(sv)
                indeg[sv] += 1
    q = deque([i for i in range(ns) if indeg[i] == 0])
    dist = [1] * ns
    while q:
        u = q.popleft()
        for v in dag[u]:
            if dist[u] + 1 > dist[v]:
                dist[v] = dist[u] + 1
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    sinks = sum(len(sccs[i]) for i in range(ns) if not dag[i])
    max_diam = 0
    for comp in sccs:
        if len(comp) <= 1:
            continue
        cs = set(comp)
        for s in comp:
            dmap = {s: 0}
            dq = deque([s])
            while dq:
                u = dq.popleft()
                du = dmap[u]
                for v in adj[u]:
                    if v in cs and v not in dmap:
                        dmap[v] = du + 1
                        if du + 1 > max_diam:
                            max_diam = du + 1
                        dq.append(v)
    return len(wccs), ns, max(dist), sinks, max_diam, wccs, scc_id


def countercheck_2(prod: dict) -> int:
    diffs = 0
    t2 = prod["theorem_2_multiway_braids_cocycle"]

    m3 = [[0, 0, 0], [2, 1, 1], [1, 2, 2]]
    t4 = [[0, 2, 3, 1], [3, 1, 0, 2], [1, 3, 2, 0], [2, 0, 1, 3]]

    # Disjoint matrix-row GF(2) solve for Z^2_Q(T_4, F_2) and B^2_Q(T_4, F_2)
    eqs = []
    for x in range(4):
        row = [0] * 16
        row[x * 4 + x] = 1
        eqs.append(row)
    for x in range(4):
        for y in range(4):
            for z in range(4):
                row = [0] * 16
                for idx in (x * 4 + y, t4[x][y] * 4 + z, x * 4 + z, t4[x][z] * 4 + t4[y][z]):
                    row[idx] ^= 1
                if any(row):
                    eqs.append(row)
    rref_z, piv_z = gf2_rref_matrix(eqs)
    free_z = [c for c in range(16) if c not in piv_z]
    z2_basis = []
    for fc in free_z:
        v = [0] * 16
        v[fc] = 1
        for r_idx, pc in enumerate(piv_z):
            if rref_z[r_idx][fc] == 1:
                v[pc] = 1
        z2_basis.append(v)

    b2_rows = []
    for a in range(4):
        row = [0] * 16
        for x in range(4):
            for y in range(4):
                row[x * 4 + y] = (1 if x == a else 0) ^ (1 if t4[x][y] == a else 0)
        b2_rows.append(row)
    _, piv_b = gf2_rref_matrix(b2_rows)
    dim_z2 = len(z2_basis)
    dim_h2 = dim_z2 - len(piv_b)
    if dim_z2 != t2["t4_cocycle"]["dim_Z2_Q_F2"] or dim_h2 != t2["t4_cocycle"]["dim_H2_Q_F2"]:
        diffs += 1

    # Pick any cocycle outside B^2_Q independently
    theta = [[0] * 4 for _ in range(4)]
    for cand in z2_basis:
        _, piv_test = gf2_rref_matrix(b2_rows + [cand])
        if len(piv_test) > len(piv_b):
            theta = [[cand[x * 4 + y] for y in range(4)] for x in range(4)]
            break

    def check_alg(key: str, n: int, m_list: Tuple[int, ...], pfn, coc=None) -> None:
        nonlocal diffs
        has_coc = coc is not None
        pair_bij = 1 if len({pfn(x, y) for x in range(n) for y in range(n)}) == n * n else 0
        # Independent YBE verification on triples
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
                        if (coc[x][y] ^ coc[b1][z] ^ coc[a1][b2]) != (coc[y][z] ^ coc[x][p1] ^ coc[p2][q1]):
                            ybe_ok = 0
        for m in m_list:
            states = [(t, c) for t in itertools.product(range(n), repeat=m) for c in (0, 1)] if has_coc else list(itertools.product(range(n), repeat=m))
            idx = {s: i for i, s in enumerate(states)}
            n_st = len(states)
            gen_maps = [[0] * n_st for _ in range(m - 1)]
            adj = [[] for _ in range(n_st)]
            for u, st in enumerate(states):
                tup, c = st if has_coc else (st, 0)
                for gi in range(m - 1):
                    a, b = tup[gi], tup[gi + 1]
                    na, nb = pfn(a, b)
                    nt = tup[:gi] + (na, nb) + tup[gi + 2 :]
                    v = idx[(nt, c ^ coc[a][b])] if has_coc else idx[nt]
                    gen_maps[gi][u] = v
                    adj[u].append(v)
            wcc, scc, dag_h, sinks, diam, wccs, scc_id = bfs_scc_and_dag_height(n_st, adj)
            glob_exc = -1
            if pair_bij == 1:
                inv_gm = []
                for gm in gen_maps:
                    ig = [0] * n_st
                    for u, v in enumerate(gm):
                        ig[v] = u
                    inv_gm.append(ig)
                exc = 0
                wlen = 3 if m <= 3 else 2
                for w in itertools.product(range(m - 1), repeat=wlen):
                    for u in range(n_st):
                        cur = u
                        for gi in w:
                            cur = gen_maps[gi][cur]
                        for gi in reversed(w):
                            cur = inv_gm[gi][cur]
                        if cur != u:
                            exc += 1
                glob_exc = exc
            exp = t2[key][str(m)]
            if (ybe_ok, pair_bij, wcc, scc, dag_h, sinks, diam, glob_exc) != (
                exp["ybe_ok"], exp["pair_bij"], exp["wcc"], exp["scc"], exp["dag_h"], exp["sinks"], exp["diam"], exp["glob_exc"]
            ):
                diffs += 1
            if has_coc:
                flips = sum(1 for t in itertools.product(range(n), repeat=m) if scc_id[idx[(t, 0)]] == scc_id[idx[(t, 1)]])
                if flips != exp["coc_flips"]:
                    diffs += 1
            # Check local indistinguishability ind1, ind2
            def nh(cnt: Counter) -> Tuple:
                vals = list(cnt.values())
                g = vals[0]
                for v in vals[1:]:
                    a, b = g, v
                    while b:
                        a, b = b, a % b
                    g = a
                return tuple(sorted((k, v // g) for k, v in cnt.items()))
            m1 = Counter()
            m2 = Counter()
            for comp in wccs:
                c1, c2 = Counter(), Counter()
                for u in comp:
                    tup = states[u][0] if has_coc else states[u]
                    c1[tup[0]] += 1
                    c2[(tup[0], tup[1])] += 1
                m1[nh(c1)] += 1
                m2[nh(c2)] += 1
            ind1 = sum(v * (v - 1) // 2 for v in m1.values() if v > 1)
            ind2 = sum(v * (v - 1) // 2 for v in m2.values() if v > 1)
            if ind1 != exp["ind1"] or ind2 != exp["ind2"]:
                diffs += 1

    def f_r3(x: int, y: int) -> Tuple[int, int]:
        return y, (2 * x - y) % 3

    def f_m3r(x: int, y: int) -> Tuple[int, int]:
        return y, m3[x][y]

    def f_m3l(x: int, y: int) -> Tuple[int, int]:
        return m3[x][y], x

    def f_t4(x: int, y: int) -> Tuple[int, int]:
        return y, t4[x][y]

    def f_sw(x: int, y: int) -> Tuple[int, int]:
        return y, x

    def f_cyc3(x: int, y: int) -> Tuple[int, int]:
        return (y + 1) % 3, (x - 1) % 3

    check_alg("R_3", 3, (2, 3, 4, 5), f_r3)
    check_alg("M_3_star_R", 3, (2, 3, 4, 5), f_m3r)
    check_alg("M_3_star_L", 3, (2, 3, 4, 5), f_m3l)
    check_alg("Triv_3", 3, (2, 3, 4, 5), f_sw)
    check_alg("Cyc_3", 3, (2, 3, 4, 5), f_cyc3)
    check_alg("T_4", 4, (2, 3, 4), f_t4)
    check_alg("T_4_coc", 4, (2, 3, 4), f_t4, theta)
    check_alg("Triv_4", 4, (2, 3, 4), f_sw)
    return diffs


# ---------------- Countercheck 3: DFS Closure + Half-Edge Dart Pachner + Union-Find Lafont ----------------

def countercheck_3(prod: dict) -> int:
    diffs = 0
    t3 = prod["theorem_3_loops_pachner_lafont"]

    # 3A: Independent stack-DFS closure across all 60 rules & all 16 overlaps + Plump + 2-landmark
    motifs = {"M_path": ((0, 1), (1, 2)), "M_fork": ((0, 1), (0, 2)), "M_join": ((1, 0), (2, 0))}
    all_e3 = [(0, 1), (1, 0), (0, 2), (2, 0), (1, 2), (2, 1)]
    all_rhs = list(itertools.combinations(all_e3, 3))

    def matches(edges: FrozenSet[Tuple[int, int]], mot: Tuple[Tuple[int, int], Tuple[int, int]]) -> List[Tuple[int, int, int]]:
        (a1, b1), (a2, b2) = mot
        res = []
        for e1 in edges:
            for e2 in edges:
                if e1 == e2:
                    continue
                mp = {}
                ok = True
                for k, v in ((a1, e1[0]), (b1, e1[1]), (a2, e2[0]), (b2, e2[1])):
                    if k in mp and mp[k] != v:
                        ok = False
                        break
                    mp[k] = v
                if ok and len(mp) == 3 and len(set(mp.values())) == 3:
                    res.append((mp[0], mp[1], mp[2]))
        return res

    def canon_g(edges: FrozenSet[Tuple[int, int]], nv: int) -> Tuple[Tuple[int, int], ...]:
        el = list(edges)
        return min(tuple(sorted((p[u], p[v]) for u, v in el)) for p in itertools.permutations(range(nv)))

    def pair_cls(g1, g2, mot, rhs, nv: int) -> str:
        """Unbounded interleaved dual-stack LIFO DFS (disjoint from producer's FIFO BFS)."""
        if g1 == g2:
            return "LAB"
        r1 = {g1}
        r2 = {g2}
        s1 = [g1]
        s2 = [g2]
        while s1 or s2:
            if s1:
                cur = s1.pop()
                for m in matches(cur, mot):
                    rem = {(m[a], m[b]) for a, b in mot}
                    add = {(m[a], m[b]) for a, b in rhs}
                    nxt = frozenset((cur - rem) | add)
                    if nxt in r2:
                        return "LAB"
                    if nxt not in r1:
                        r1.add(nxt)
                        s1.append(nxt)
            if s2:
                cur = s2.pop()
                for m in matches(cur, mot):
                    rem = {(m[a], m[b]) for a, b in mot}
                    add = {(m[a], m[b]) for a, b in rhs}
                    nxt = frozenset((cur - rem) | add)
                    if nxt in r1:
                        return "LAB"
                    if nxt not in r2:
                        r2.add(nxt)
                        s2.append(nxt)
        c1 = {canon_g(x, nv) for x in r1}
        for x in r2:
            if canon_g(x, nv) in c1:
                return "REL"
        return "DIV"

    cnt_cc = Counter()
    for mn, mot in motifs.items():
        e1 = frozenset(mot)
        seen = set()
        ovs = []
        for nv in (3, 4):
            for m2 in itertools.permutations(range(nv), 3):
                if m2 == (0, 1, 2) or ({0, 1, 2} | set(m2)) != set(range(nv)):
                    continue
                g = e1 | frozenset((m2[a], m2[b]) for a, b in mot)
                key = min(
                    (
                        nv,
                        tuple(sorted((p[u], p[v]) for u, v in g)),
                        min(
                            ((p[0], p[1], p[2]), (p[m2[0]], p[m2[1]], p[m2[2]])),
                            ((p[m2[0]], p[m2[1]], p[m2[2]]), (p[0], p[1], p[2])),
                        ),
                    )
                    for p in itertools.permutations(range(nv))
                )
                if key not in seen:
                    seen.add(key)
                    ovs.append((nv, g, (0, 1, 2), m2))
        for rhs in all_rhs:
            b_div = False
            b_rel = False
            for nv, g0, m1, m2 in ovs:
                g1 = frozenset((g0 - {(m1[a], m1[b]) for a, b in mot}) | {(m1[a], m1[b]) for a, b in rhs})
                g2 = frozenset((g0 - {(m2[a], m2[b]) for a, b in mot}) | {(m2[a], m2[b]) for a, b in rhs})
                st = pair_cls(g1, g2, mot, rhs, nv)
                if st == "DIV":
                    b_div = True
                    break
                if st == "REL":
                    b_rel = True
            if b_div:
                cnt_cc["R2_BARE"] += 1
                continue
            p_div = False
            p_rel = False
            for nv, g0, m1, m2 in ovs:
                if p_div:
                    break
                exts = [((u, nv), nv + 1) for u in range(nv)] + [((nv, u), nv + 1) for u in range(nv)]
                exts += [((u, v), nv) for u in range(nv) for v in range(nv) if u != v and (u, v) not in g0]
                for ext, nve in exts:
                    ge = g0 | {ext}
                    g1 = frozenset((ge - {(m1[a], m1[b]) for a, b in mot}) | {(m1[a], m1[b]) for a, b in rhs})
                    g2 = frozenset((ge - {(m2[a], m2[b]) for a, b in mot}) | {(m2[a], m2[b]) for a, b in rhs})
                    st = pair_cls(g1, g2, mot, rhs, nve)
                    if st == "DIV":
                        p_div = True
                        break
                    if st == "REL":
                        p_rel = True
            if p_div:
                cnt_cc["R2_PLUMP_1EDGE"] += 1
            elif b_rel or p_rel:
                glm = (
                    frozenset({(0, 1), (0, 2), (3, 1), (5, 4), (4, 0)})
                    if mn == "M_fork"
                    else frozenset({(1, 0), (2, 0), (1, 3), (0, 4), (4, 5)})
                )
                g1 = frozenset((glm - {(a, b) for a, b in mot}) | {(a, b) for a, b in rhs})
                m2 = (0, 2, 1)
                g2 = frozenset((glm - {(m2[a], m2[b]) for a, b in mot}) | {(m2[a], m2[b]) for a, b in rhs})
                st = pair_cls(g1, g2, mot, rhs, 6)
                cnt_cc["R2_PLUMP_2LANDMARK" if st == "DIV" else "R3_PLUMP_RELOC"] += 1
            else:
                cnt_cc["R1_PLUMP_COLLAPSE"] += 1
    if dict(sorted(cnt_cc.items())) != t3["loop_creating_60"]["counts"]:
        diffs += 1

    # 3B: Disjoint Half-Edge Dart-Map Verification of S^2 and T^2 Pachner Pentagons
    # Represent triangulation as dict: dart (u, v) -> next_dart (v, w) around face!
    def build_dart_map(faces: List[Tuple[int, int, int]]) -> Dict[Tuple[int, int], Tuple[int, int]]:
        dm = {}
        for a, b, c in faces:
            dm[(a, b)] = (b, c)
            dm[(b, c)] = (c, a)
            dm[(c, a)] = (a, b)
        return dm

    def dart_flip(dm: Dict[Tuple[int, int], Tuple[int, int]], u: int, v: int) -> Dict[Tuple[int, int], Tuple[int, int]]:
        nd = dict(dm)
        # face 1: (u,v) -> (v,a) -> (a,u); face 2: (v,u) -> (u,b) -> (b,v)
        a = nd[(u, v)][1]
        b = nd[(v, u)][1]
        del nd[(u, v)]
        del nd[(v, u)]
        # new face 1: (a,u) -> (u,b) -> (b,a); new face 2: (b,v) -> (v,a) -> (a,b)
        nd[(a, u)] = (u, b)
        nd[(u, b)] = (b, a)
        nd[(b, a)] = (a, u)
        nd[(b, v)] = (v, a)
        nd[(v, a)] = (a, b)
        nd[(a, b)] = (b, v)
        return nd

    def dart_subdiv(dm: Dict[Tuple[int, int], Tuple[int, int]], a: int, b: int, c: int, nv: int) -> Dict[Tuple[int, int], Tuple[int, int]]:
        nd = dict(dm)
        nd[(a, b)] = (b, nv)
        nd[(b, nv)] = (nv, a)
        nd[(nv, a)] = (a, b)
        nd[(b, c)] = (c, nv)
        nd[(c, nv)] = (nv, b)
        nd[(nv, b)] = (b, c)
        nd[(c, a)] = (a, nv)
        nd[(a, nv)] = (nv, c)
        nd[(nv, c)] = (c, a)
        return nd

    def dart_faces_sorted(dm: Dict[Tuple[int, int], Tuple[int, int]]) -> List[Tuple[int, int, int]]:
        vis = set()
        fs = []
        for d in dm:
            if d in vis:
                continue
            d2 = dm[d]
            d3 = dm[d2]
            vis.add(d)
            vis.add(d2)
            vis.add(d3)
            tri = (d[0], d2[0], d3[0])
            # rotate smallest first
            m_idx = tri.index(min(tri))
            fs.append((tri[m_idx], tri[(m_idx + 1) % 3], tri[(m_idx + 2) % 3]))
        return sorted(fs)

    def check_pents_dart(dm: Dict[Tuple[int, int], Tuple[int, int]]) -> Tuple[int, int, int, int]:
        tested = closed = shat = blocked = 0
        seen_p = set()
        for f in dart_faces_sorted(dm):
            for r in range(3):
                p0, p2, p3 = f[r], f[(r + 1) % 3], f[(r + 2) % 3]
                p1 = dm[(p2, p0)][1]
                p4 = dm[(p0, p3)][1]
                if len({p0, p1, p2, p3, p4}) != 5:
                    continue
                t1 = tuple(sorted((p0, p1, p2)))
                tm = tuple(sorted((p0, p2, p3)))
                t2 = tuple(sorted((p0, p3, p4)))
                key = frozenset({t1, tm, t2})
                if key in seen_p:
                    continue
                if (p1, p3) in dm or (p2, p4) in dm:
                    continue
                seen_p.add(key)
                if (p1, p4) in dm:
                    blocked += 1
                    continue
                tested += 1
                pa = dart_flip(dart_flip(dm, p0, p2), p0, p3)
                pb = dart_flip(dart_flip(dart_flip(dm, p0, p3), p0, p2), p2, p4)
                if pa == pb:
                    closed += 1
                else:
                    shat += 1
        return tested, closed, shat, blocked

    s2_f = [(0, 1, 2), (0, 2, 3), (0, 3, 1), (1, 3, 2)]
    t2_f = [(i, (i + 1) % 7, (i + 3) % 7) for i in range(7)] + [(i, (i + 3) % 7, (i + 2) % 7) for i in range(7)]
    for name, init_f, init_v in (("S2", s2_f, 4), ("T2", t2_f, 7)):
        dm = build_dart_map(init_f)
        nv = init_v
        pt = pc = ps = pb = 0
        for step in range(30):
            undir = sorted({(min(u, v), max(u, v)) for u, v in dm})
            flips = []
            for u, v in undir:
                a = dm[(u, v)][1]
                b = dm[(v, u)][1]
                if a != b and (a, b) not in dm:
                    flips.append((u, v))
            if (step % 3 == 2) and flips:
                u, v = flips[step % len(flips)]
                dm = dart_flip(dm, u, v)
            else:
                fs = dart_faces_sorted(dm)
                a, b, c = fs[step % len(fs)]
                dm = dart_subdiv(dm, a, b, c, nv)
                nv += 1
            if step + 1 in (10, 20, 30):
                t_, c_, s_, b_ = check_pents_dart(dm)
                pt += t_
                pc += c_
                ps += s_
                pb += b_
        # Verify final V, E, F, chi, and Gauss-Bonnet sum (6 - deg(v)) directly from dart map
        verts_f = {u for u, _ in dm}
        edges_f = {(min(u, v), max(u, v)) for u, v in dm}
        faces_f = dart_faces_sorted(dm)
        deg_f = Counter()
        for u, v in edges_f:
            deg_f[u] += 1
            deg_f[v] += 1
        chi_f = len(verts_f) - len(edges_f) + len(faces_f)
        gb_f = sum(6 - deg_f[v] for v in verts_f)
        exp = t3["pachner_2d"][name]
        if (pt, pc, ps, pb) != (
            exp["pentagons_tested"], exp["pentagons_closed_2vs3"], exp["pentagons_shattered"], exp["simplicial_chord_blocked_pairs"]
        ):
            diffs += 1
        if ([len(verts_f), len(edges_f), len(faces_f)], chi_f, gb_f) != (
            exp["final_V_E_F"], exp["final_chi"], exp["final_gauss_bonnet"]
        ):
            diffs += 1

    # 3C: Independent Union-Find Wire-Contraction Lafont Evaluator
    # Represent wires as undirected edge set + union-find contraction of eliminated ports!
    def lafont_step_uf(agents: Dict[int, str], edges: Set[Tuple], u: int, v: int, nid: int, loops: int):
        ag = dict(agents)
        su, sv = ag.pop(u), ag.pop(v)
        # Build neighbor map from undirected edges
        nbr: Dict[Tuple, Tuple] = {}
        for p1, p2 in edges:
            nbr[p1] = p2
            nbr[p2] = p1
        # Remove active wire
        del nbr[("A", u, 0)]
        del nbr[("A", v, 0)]

        if su == sv and su == "eps":
            pass
        elif su == sv:
            # Union-find contraction of internal ports {(u,1),(v,1)} and {(u,2),(v,2)}
            int_ports = {("A", u, 1), ("A", u, 2), ("A", v, 1), ("A", v, 2)}
            g_adj: Dict[Tuple, List[Tuple]] = {}
            snap = {p: nbr[p] for p in int_ports}
            for p, nb in snap.items():
                if p in nbr:
                    del nbr[p]
                if nb in nbr:
                    del nbr[nb]
            seen_e = set()
            eid = 0
            g_adj: Dict[Tuple, List[Tuple[Tuple, int]]] = {}
            for p, nb in snap.items():
                ek = (p, nb) if p <= nb else (nb, p)
                if ek not in seen_e:
                    seen_e.add(ek)
                    g_adj.setdefault(p, []).append((nb, eid))
                    g_adj.setdefault(nb, []).append((p, eid))
                    eid += 1
            for a, b in ((("A", u, 1), ("A", v, 1)), (("A", u, 2), ("A", v, 2))):
                g_adj.setdefault(a, []).append((b, eid))
                g_adj.setdefault(b, []).append((a, eid))
                eid += 1
            seen_nodes = set()
            for node in list(g_adj.keys()):
                if node not in int_ports and node not in seen_nodes:
                    cur = node
                    prev_eid = -1
                    while True:
                        seen_nodes.add(cur)
                        nxts = [(x, e) for x, e in g_adj[cur] if e != prev_eid]
                        if not nxts:
                            break
                        cur, prev_eid = nxts[0]
                    nbr[node] = cur
                    nbr[cur] = node
            for node in int_ports:
                if node not in seen_nodes:
                    cur = node
                    prev_eid = -1
                    while cur not in seen_nodes:
                        seen_nodes.add(cur)
                        nxts = [(x, e) for x, e in g_adj[cur] if e != prev_eid]
                        cur, prev_eid = nxts[0]
                    loops += 1
        else:
            if sv == "eps":
                u, v = v, u
                su, sv = sv, su
            if su == "eps":
                p1, p2 = ("A", v, 1), ("A", v, 2)
                n1, n2 = nbr[p1], nbr[p2]
                for pt in (p1, p2, n1, n2):
                    if pt in nbr:
                        del nbr[pt]
                e1, e2 = nid, nid + 1
                nid += 2
                ag[e1] = "eps"
                ag[e2] = "eps"
                if n1 == p2:
                    nbr[("A", e1, 0)] = ("A", e2, 0)
                    nbr[("A", e2, 0)] = ("A", e1, 0)
                else:
                    nbr[("A", e1, 0)] = n1
                    nbr[n1] = ("A", e1, 0)
                    nbr[("A", e2, 0)] = n2
                    nbr[n2] = ("A", e2, 0)
            else:
                if su == "delta":
                    u, v = v, u
                old_ports = [("A", u, 1), ("A", u, 2), ("A", v, 1), ("A", v, 2)]
                old = [nbr[op] for op in old_ports]
                for pt in old_ports + old:
                    if pt in nbr:
                        del nbr[pt]
                d1, d2, g1, g2 = nid, nid + 1, nid + 2, nid + 3
                nid += 4
                ag[d1] = ag[d2] = "delta"
                ag[g1] = ag[g2] = "gamma"
                new_ports = [("A", d1, 0), ("A", d2, 0), ("A", g1, 0), ("A", g2, 0)]
                rmap = dict(zip(old_ports, new_ports))
                for op, nb in zip(old_ports, old):
                    np = rmap[op]
                    tg = rmap.get(nb, nb)
                    nbr[np] = tg
                    nbr[tg] = np
                for x, y in (
                    (("A", d1, 1), ("A", g1, 1)),
                    (("A", d1, 2), ("A", g2, 1)),
                    (("A", d2, 1), ("A", g1, 2)),
                    (("A", d2, 2), ("A", g2, 2)),
                ):
                    nbr[x] = y
                    nbr[y] = x
        new_edges = {(p, q) if p <= q else (q, p) for p, q in nbr.items()}
        return ag, new_edges, nid, loops

    def canon_laf_cc(ag: Dict[int, str], edges: Set[Tuple], loops: int) -> Tuple:
        by_s: Dict[str, List[int]] = {}
        for k in sorted(ag):
            by_s.setdefault(ag[k], []).append(k)
        syms = sorted(by_s)
        best = None
        for prod_p in itertools.product(*(itertools.permutations(by_s[s]) for s in syms)):
            mp = {}
            c = 0
            st = []
            for s, perm in zip(syms, prod_p):
                for oa in perm:
                    mp[oa] = c
                    st.append(s)
                    c += 1
            el = []
            for p, q in edges:
                a = ("A", mp[p[1]], p[2]) if p[0] == "A" else p
                b = ("A", mp[q[1]], q[2]) if q[0] == "A" else q
                el.append((a, b) if a <= b else (b, a))
            cand = (loops, tuple(st), tuple(sorted(el)))
            if best is None or cand < best:
                best = cand
        return best

    pair_types = [("gamma", "gamma"), ("delta", "delta"), ("gamma", "delta"), ("eps", "eps"), ("eps", "gamma"), ("eps", "delta")]
    ar = {"gamma": 2, "delta": 2, "eps": 0}

    def all_m(ports: List[Tuple]) -> List[List[Tuple[Tuple, Tuple]]]:
        if not ports:
            return [[]]
        f, r = ports[0], ports[1:]
        out = [[(f, ("BF", 0, 0))] + s for s in all_m(r)]
        for i, p in enumerate(r):
            out.extend([(f, p)] + s for s in all_m(r[:i] + r[i + 1 :]))
        return out

    ltot = lpass = 0
    for p1 in pair_types:
        for p2 in pair_types:
            ag0 = {0: p1[0], 1: p1[1], 2: p2[0], 3: p2[1]}
            aux = [("A", a, k) for a in range(4) for k in range(1, ar[ag0[a]] + 1)]
            for m in all_m(aux):
                ed0 = {(("A", 0, 0), ("A", 1, 0)), (("A", 2, 0), ("A", 3, 0))}
                bi = 0
                for a, b in m:
                    if b[0] == "BF":
                        ed0.add((a, ("B", bi, 0)))
                        bi += 1
                    else:
                        ed0.add((a, b) if a <= b else (b, a))
                a1, e1, n1, lp1 = lafont_step_uf(ag0, ed0, 0, 1, 4, 0)
                a12, e12, _, lp12 = lafont_step_uf(a1, e1, 2, 3, n1, lp1)
                a2, e2, n2, lp2 = lafont_step_uf(ag0, ed0, 2, 3, 4, 0)
                a21, e21, _, lp21 = lafont_step_uf(a2, e2, 0, 1, n2, lp2)
                ltot += 1
                if canon_laf_cc(a12, e12, lp12) == canon_laf_cc(a21, e21, lp21):
                    lpass += 1
    if ltot != t3["lafont_4agent_2active"]["nets_tested"] or lpass != t3["lafont_4agent_2active"]["exact_1step_diamond_pass"]:
        diffs += 1
    return diffs


def main() -> int:
    check_ast_hygiene(SCRIPT_PATH)
    prod = json.loads(OUT_JSON.read_text(encoding="utf-8"))
    d1 = countercheck_1(prod)
    d2 = countercheck_2(prod)
    d3 = countercheck_3(prod)
    sys.stdout.write(f"COUNTERCHECK_QHC3: P1_diffs={d1} P2_diffs={d2} P3_diffs={d3}\n")
    verdict = "PASS" if (d1 == 0 and d2 == 0 and d3 == 0) else "FAIL"
    sys.stdout.write(f"COUNTERCHECK_VERDICT: {verdict}\n")
    return 0 if verdict == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
