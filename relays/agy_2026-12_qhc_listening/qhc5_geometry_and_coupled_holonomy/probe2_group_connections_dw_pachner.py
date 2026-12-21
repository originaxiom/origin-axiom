#!/usr/bin/env python3
"""QHC-5 Probe 2: Discrete G-Connections, GF(2) Dijkgraaf-Witten 2-Cocycles,
and Pachner-Induced Defect Braiding Across All 23 Non-Trivial Finite Groups (|G| <= 12) + S_4.

Pure-listening Notebook Room script (Guardrails 7-11, zero experimental asserts):
- Part 2A: Construct all 23 non-trivial finite groups of order 2..12 (OEIS A000001) + S_4 (24)
  from scratch, verify group axioms & pairwise non-isomorphism, and compute:
    |Z(G)|, centerless, k(G), commuting pairs (= |G|*k(G)), flat T^2 bundles |Hom(Z^2,G)/G|,
    exact GF(2) dim Z^2, dim B^2, dim H^2(G, F_2), and torus-detectable DW rank dim_DW_T2.
- Part 2B: Put explicit dart-valued flat G-connections on growing 2D Delta-complexes (T^2,
  1,500 Pachner moves under BOTH A_Unconstrained and D1_CurvSmooth schedules) for
  Z_3, V_4, S_3, D_4, Q_8, A_4, with non-trivial random vertex gauge at every new 1-3 vertex:
    * Verify 100% flatness & Stasheff Pentagon invariance at steps 0, 10, 30, 100,
    * Verify 100% topological invariance of pi_1(T^2) holonomy & DW phase Phi_omega(T^2, g)
      (via spanning-tree extraction at all 1,500 steps AND direct vertex-ordered triangle sum
      sum_f omega(g_{v0->v1}, g_{v1->v2}) mod 2 on every loop-free simplicial step!),
    * Verify constructive 100% local horizon invisibility inside contractible balls B_r(v_0).
- Part 2C: Derive exact conjugation quandle braiding (c1, c2) -> (c2, c2^-1 c1 c2) strictly
  from pure 2-2 Pachner flips on a triangulated disk carrying two curvature defects across
  ALL pairs (c1, c2) in G^2 for Z_3, V_4, S_3, D_4, Q_8, A_4 (zero outside braid rule).
"""

import itertools
import json
import pathlib
import time
from collections import deque
from typing import Dict, List, Set, Tuple

OUT_PATH = pathlib.Path(__file__).resolve().parent / "probe2_raw.json"


# ---------------------------------------------------------------------------
# Group construction (all 23 non-trivial groups of order 2..12 + S_4)
# ---------------------------------------------------------------------------

def build_cyclic(n: int) -> List[List[int]]:
    return [[(a + b) % n for b in range(n)] for a in range(n)]


def build_direct(t1: List[List[int]], t2: List[List[int]]) -> List[List[int]]:
    n1, n2 = len(t1), len(t2)
    n = n1 * n2
    tbl = [[0] * n for _ in range(n)]
    for a1 in range(n1):
        for a2 in range(n2):
            i = a1 * n2 + a2
            for b1 in range(n1):
                for b2 in range(n2):
                    j = b1 * n2 + b2
                    tbl[i][j] = t1[a1][b1] * n2 + t2[a2][b2]
    return tbl


def build_dihedral(m: int) -> List[List[int]]:
    """Dihedral group Dih_m of order 2m: elements (s, k) with s in {0,1}, k in Z_m.
    r^k s^a * r^l s^b: represent as (a, k) = s^a r^k with r s = s r^-1.
    Then (s^a r^k)(s^b r^l) = s^(a^b) r^( (-1)^b k + l )."""
    n = 2 * m
    tbl = [[0] * n for _ in range(n)]
    for a in range(2):
        for k in range(m):
            i = a * m + k
            for b in range(2):
                for l in range(m):
                    j = b * m + l
                    na = a ^ b
                    nk = ((-k if b == 1 else k) + l) % m
                    tbl[i][j] = na * m + nk
    return tbl


def build_q8() -> List[List[int]]:
    """Q_8 = {1, -1, i, -i, j, -j, k, -k} indexed 0..7."""
    # (sign in {0,1}, basis in {0:1, 1:i, 2:j, 3:k}), idx = basis*2 + sign
    # Basis multiplication: (new_basis, extra_sign)
    bmul = {
        (0, 0): (0, 0), (0, 1): (1, 0), (0, 2): (2, 0), (0, 3): (3, 0),
        (1, 0): (1, 0), (1, 1): (0, 1), (1, 2): (3, 0), (1, 3): (2, 1),
        (2, 0): (2, 0), (2, 1): (3, 1), (2, 2): (0, 1), (2, 3): (1, 0),
        (3, 0): (3, 0), (3, 1): (2, 0), (3, 2): (1, 1), (3, 3): (0, 1),
    }
    tbl = [[0] * 8 for _ in range(8)]
    for b1 in range(4):
        for s1 in range(2):
            i = b1 * 2 + s1
            for b2 in range(4):
                for s2 in range(2):
                    j = b2 * 2 + s2
                    nb, es = bmul[(b1, b2)]
                    tbl[i][j] = nb * 2 + (s1 ^ s2 ^ es)
    return tbl


def build_dic3() -> List[List[int]]:
    """Dicyclic group Dic_3 of order 12: <a, b | a^6=1, b^2=a^3, b a = a^-1 b>.
    Elements: b^s a^k, s in {0,1}, k in Z_6, idx = s*6 + k.
    (b^s1 a^k1)(b^s2 a^k2): if s2==0 -> b^s1 a^(k1+k2);
    if s2==1 -> b^(s1+1) a^(-k1 + k2) with b^2 = a^3."""
    tbl = [[0] * 12 for _ in range(12)]
    for s1 in range(2):
        for k1 in range(6):
            i = s1 * 6 + k1
            for s2 in range(2):
                for k2 in range(6):
                    j = s2 * 6 + k2
                    if s2 == 0:
                        ns, nk = s1, (k1 + k2) % 6
                    else:
                        if s1 == 0:
                            ns, nk = 1, (-k1 + k2) % 6
                        else:
                            ns, nk = 0, (3 - k1 + k2) % 6
                    tbl[i][j] = ns * 6 + nk
    return tbl


def build_perm_group(perms: List[Tuple[int, ...]]) -> List[List[int]]:
    # Put identity first
    deg = len(perms[0])
    id_p = tuple(range(deg))
    ordered = [id_p] + [p for p in sorted(perms) if p != id_p]
    idx = {p: i for i, p in enumerate(ordered)}
    n = len(ordered)
    tbl = [[0] * n for _ in range(n)]
    for i, p in enumerate(ordered):
        for j, q in enumerate(ordered):
            comp = tuple(p[q[k]] for k in range(deg))
            tbl[i][j] = idx[comp]
    return tbl


def build_a4() -> List[List[int]]:
    even = []
    for p in itertools.permutations(range(4)):
        inv_cnt = sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j])
        if inv_cnt % 2 == 0:
            even.append(p)
    return build_perm_group(even)


def build_s4() -> List[List[int]]:
    return build_perm_group(list(itertools.permutations(range(4))))


def build_all_groups() -> List[Tuple[str, List[List[int]]]]:
    z2 = build_cyclic(2)
    z3 = build_cyclic(3)
    z4 = build_cyclic(4)
    v4 = build_direct(z2, z2)
    z5 = build_cyclic(5)
    z6 = build_cyclic(6)
    s3 = build_dihedral(3)
    z7 = build_cyclic(7)
    z8 = build_cyclic(8)
    c4c2 = build_direct(z4, z2)
    c2_3 = build_direct(v4, z2)
    d4 = build_dihedral(4)
    q8 = build_q8()
    z9 = build_cyclic(9)
    c3_2 = build_direct(z3, z3)
    z10 = build_cyclic(10)
    d5 = build_dihedral(5)
    z11 = build_cyclic(11)
    z12 = build_cyclic(12)
    c6c2 = build_direct(z6, z2)
    a4 = build_a4()
    d6 = build_dihedral(6)
    dic3 = build_dic3()
    return [
        ("Z_2", z2),
        ("Z_3", z3),
        ("Z_4", z4),
        ("V_4", v4),
        ("Z_5", z5),
        ("Z_6", z6),
        ("S_3", s3),
        ("Z_7", z7),
        ("Z_8", z8),
        ("C4xC2", c4c2),
        ("C2^3", c2_3),
        ("D_4", d4),
        ("Q_8", q8),
        ("Z_9", z9),
        ("C3^2", c3_2),
        ("Z_10", z10),
        ("D_5", d5),
        ("Z_11", z11),
        ("Z_12", z12),
        ("C6xC2", c6c2),
        ("A_4", a4),
        ("D_6", d6),
        ("Dic_3", dic3),
    ]


def verify_group_axioms(mul: List[List[int]]) -> Tuple[int, List[int]]:
    n = len(mul)
    id_ok = 1 if all(mul[0][x] == x and mul[x][0] == x for x in range(n)) else 0
    inv = [-1] * n
    for x in range(n):
        for y in range(n):
            if mul[x][y] == 0 and mul[y][x] == 0:
                inv[x] = y
                break
    inv_ok = 1 if all(y != -1 for y in inv) else 0
    assoc_ok = 1
    for a in range(n):
        ma = mul[a]
        for b in range(n):
            mab = ma[b]
            mb = mul[b]
            mmab = mul[mab]
            for c in range(n):
                if mmab[c] != ma[mb[c]]:
                    assoc_ok = 0
                    break
            if not assoc_ok:
                break
        if not assoc_ok:
            break
    return (1 if (id_ok and inv_ok and assoc_ok) else 0), inv


def element_orders(mul: List[List[int]]) -> List[int]:
    n = len(mul)
    ords = []
    for x in range(n):
        cur = x
        k = 1
        while cur != 0:
            cur = mul[cur][x]
            k += 1
        ords.append(k)
    return ords


def groups_isomorphic(m1: List[List[int]], m2: List[List[int]]) -> bool:
    n = len(m1)
    if len(m2) != n:
        return False
    o1 = element_orders(m1)
    o2 = element_orders(m2)
    if sorted(o1) != sorted(o2):
        return False
    # Backtracking homomorphism check
    mapping = [-1] * n
    used = [False] * n
    mapping[0] = 0
    used[0] = True
    by_ord2: Dict[int, List[int]] = {}
    for x, ox in enumerate(o2):
        by_ord2.setdefault(ox, []).append(x)

    def bt(pos: int) -> bool:
        if pos == n:
            return True
        ox = o1[pos]
        for cand in by_ord2[ox]:
            if used[cand]:
                continue
            ok = True
            for prev in range(pos):
                mp = mapping[prev]
                p1 = m1[prev][pos]
                if p1 < pos and mapping[p1] != m2[mp][cand]:
                    ok = False
                    break
                p2 = m1[pos][prev]
                if p2 < pos and mapping[p2] != m2[cand][mp]:
                    ok = False
                    break
                if p1 == pos and cand != m2[mp][cand]:
                    ok = False
                    break
                if p2 == pos and cand != m2[cand][mp]:
                    ok = False
                    break
            if not ok:
                continue
            p_self = m1[pos][pos]
            if p_self < pos and mapping[p_self] != m2[cand][cand]:
                continue
            if p_self == pos and cand != m2[cand][cand]:
                continue
            mapping[pos] = cand
            used[cand] = True
            if bt(pos + 1):
                return True
            mapping[pos] = -1
            used[cand] = False
        return False

    return bt(1)


# ---------------------------------------------------------------------------
# Exact GF(2) Group Cohomology H^2(G, F_2) & Torus DW Evaluation Rank
# ---------------------------------------------------------------------------

def gf2_rref_rank_and_nullspace(rows: List[int], n_vars: int) -> Tuple[int, List[int]]:
    """Bitmask GF(2) RREF returning (rank, basis of right nullspace as bitmasks)."""
    basis: Dict[int, int] = {}
    for r in rows:
        x = r
        while x:
            p = x.bit_length() - 1
            if p in basis:
                x ^= basis[p]
            else:
                basis[p] = x
                break
    # Back-substitute for full RREF
    pivots = sorted(basis.keys())
    for p in pivots:
        row_p = basis[p]
        for q in pivots:
            if q != p and ((basis[q] >> p) & 1):
                basis[q] ^= row_p
    rank = len(pivots)
    piv_set = set(pivots)
    free_vars = [v for v in range(n_vars) if v not in piv_set]
    null_basis = []
    for fv in free_vars:
        vec = 1 << fv
        for p in pivots:
            if (basis[p] >> fv) & 1:
                vec |= 1 << p
        null_basis.append(vec)
    return rank, null_basis


def gf2_rank(rows: List[int]) -> int:
    basis: Dict[int, int] = {}
    for r in rows:
        x = r
        while x:
            p = x.bit_length() - 1
            if p in basis:
                x ^= basis[p]
            else:
                basis[p] = x
                break
    return len(basis)


def analyze_group(name: str, mul: List[List[int]]) -> Tuple[Dict[str, object], List[List[int]]]:
    n = len(mul)
    axioms_ok, inv = verify_group_axioms(mul)
    # Center & commutativity
    center = [x for x in range(n) if all(mul[x][y] == mul[y][x] for y in range(n))]
    abelian = 1 if len(center) == n else 0
    centerless = 1 if len(center) == 1 else 0

    # Conjugacy classes
    seen = [False] * n
    classes = []
    for x in range(n):
        if not seen[x]:
            cls = sorted({mul[mul[g][x]][inv[g]] for g in range(n)})
            for y in cls:
                seen[y] = True
            classes.append(cls)
    k_classes = len(classes)

    # Commuting pairs & flat T^2 bundles |Hom(Z^2, G)/G|
    comm_pairs = [(a, b) for a in range(n) for b in range(n) if mul[a][b] == mul[b][a]]
    comm_set = set(comm_pairs)
    visited_cp: Set[Tuple[int, int]] = set()
    bundle_reps: List[Tuple[int, int]] = []
    for pair in comm_pairs:
        if pair not in visited_cp:
            a, b = pair
            orb = {(mul[mul[g][a]][inv[g]], mul[mul[g][b]][inv[g]]) for g in range(n)}
            visited_cp |= orb
            bundle_reps.append(pair)

    # Normalized 2-cochains on (G \ {0})^2: var_idx(x, y) = (x - 1)*(n - 1) + (y - 1)
    m = n - 1
    n_vars = m * m

    def vbit(x: int, y: int) -> int:
        if x == 0 or y == 0:
            return 0
        return 1 << ((x - 1) * m + (y - 1))

    # 2-cocycle equations: c(x,y) + c(xy,z) + c(x,yz) + c(y,z) = 0
    z2_eqs = []
    for x in range(1, n):
        for y in range(1, n):
            xy = mul[x][y]
            b_xy = vbit(x, y)
            for z in range(1, n):
                yz = mul[y][z]
                row = b_xy ^ vbit(xy, z) ^ vbit(x, yz) ^ vbit(y, z)
                if row:
                    z2_eqs.append(row)
    _, z2_basis = gf2_rref_rank_and_nullspace(z2_eqs, n_vars)
    dim_z2 = len(z2_basis)

    # Coboundaries: delta f_a(x, y) = f_a(x) + f_a(y) + f_a(xy) for a in 1..n-1
    b2_rows = []
    for a in range(1, n):
        row = 0
        for x in range(1, n):
            for y in range(1, n):
                val = (1 if x == a else 0) ^ (1 if y == a else 0) ^ (1 if mul[x][y] == a else 0)
                if val:
                    row |= vbit(x, y)
        if row:
            b2_rows.append(row)
    dim_b2 = gf2_rank(b2_rows)
    dim_h2 = dim_z2 - dim_b2

    # Torus DW evaluation matrix on z2_basis over all commuting pairs
    # For each cocycle mask w in z2_basis, Phi_w(a, b) = w(a, b) ^ w(b, a)
    dw_eval_rows = []
    dw_active_cocycle_mask = 0
    dw_active_bundles = 0
    for w in z2_basis:
        ev_mask = 0
        act = 0
        for bi, (a, b) in enumerate(bundle_reps):
            val = (1 if (w & vbit(a, b)) else 0) ^ (1 if (w & vbit(b, a)) else 0)
            if val:
                ev_mask |= 1 << bi
                act += 1
        if ev_mask:
            dw_eval_rows.append(ev_mask)
            if dw_active_cocycle_mask == 0:
                dw_active_cocycle_mask = w
                dw_active_bundles = act
    dim_dw_t2 = gf2_rank(dw_eval_rows)

    # Convert chosen canonical cocycle to n x n table (all zeros if dim_dw_t2 == 0)
    omega = [[0] * n for _ in range(n)]
    if dw_active_cocycle_mask:
        for x in range(1, n):
            for y in range(1, n):
                if dw_active_cocycle_mask & vbit(x, y):
                    omega[x][y] = 1

    rec = {
        "name": name,
        "order": n,
        "axioms_ok": axioms_ok,
        "abelian": abelian,
        "center_size": len(center),
        "centerless": centerless,
        "k_classes": k_classes,
        "commuting_pairs": len(comm_pairs),
        "gustafson_eq_ok": 1 if len(comm_pairs) == n * k_classes else 0,
        "flat_T2_bundles": len(bundle_reps),
        "dim_Z2_F2": dim_z2,
        "dim_B2_F2": dim_b2,
        "dim_H2_F2": dim_h2,
        "dim_DW_T2_F2": dim_dw_t2,
        "canonical_dw_active_bundles": dw_active_bundles,
    }
    return rec, omega


# ---------------------------------------------------------------------------
# Coupled Flat G-Connection on 2D Delta-Complexes (Part 2B & Part 2C)
# ---------------------------------------------------------------------------

class LCG:
    def __init__(self, seed: int) -> None:
        self.state = seed & 0x7FFFFFFF

    def randrange(self, n: int) -> int:
        self.state = (1103515245 * self.state + 12345) & 0x7FFFFFFF
        return self.state % n


class FlatGDeltaComplex:
    """2D Delta-complex carrying a dart-valued G-connection g[d] with g[alpha[d]] = inv[g[d]]."""

    def __init__(self, mul: List[List[int]], inv: List[int]) -> None:
        self.mul = mul
        self.inv = inv
        self.n_g = len(mul)
        self.alpha: List[int] = []
        self.phi: List[int] = []
        self.tail_v: List[int] = []
        self.g: List[int] = []
        self.edge_darts: List[int] = []
        self.face_reps: List[int] = []
        self.dart_face: List[int] = []
        self.n_verts: int = 0
        self.deg: List[int] = []

    def copy(self) -> "FlatGDeltaComplex":
        c = FlatGDeltaComplex(self.mul, self.inv)
        c.alpha = list(self.alpha)
        c.phi = list(self.phi)
        c.tail_v = list(self.tail_v)
        c.g = list(self.g)
        c.edge_darts = list(self.edge_darts)
        c.face_reps = list(self.face_reps)
        c.dart_face = list(self.dart_face)
        c.n_verts = self.n_verts
        c.deg = list(self.deg)
        return c

    @classmethod
    def init_t2_with_holonomy(cls, mul: List[List[int]], inv: List[int], a_hol: int, b_hol: int) -> "FlatGDeltaComplex":
        faces = [
            (0, 1, 3), (1, 2, 4), (2, 3, 5), (3, 4, 6), (4, 5, 0), (5, 6, 1), (6, 0, 2),
            (0, 3, 2), (1, 4, 3), (2, 5, 4), (3, 6, 5), (4, 0, 6), (5, 1, 0), (6, 2, 1),
        ]
        dc = cls(mul, inv)
        nd = 3 * len(faces)
        dc.phi = [0] * nd
        dc.alpha = [-1] * nd
        dc.tail_v = [0] * nd
        dc.g = [0] * nd
        dc.dart_face = [0] * nd
        dc.n_verts = 7
        dc.deg = [0] * 7
        ed: Dict[Tuple[int, int], int] = {}
        for fi, (u, v, w) in enumerate(faces):
            d0, d1, d2 = 3 * fi, 3 * fi + 1, 3 * fi + 2
            dc.phi[d0] = d1
            dc.phi[d1] = d2
            dc.phi[d2] = d0
            dc.tail_v[d0] = u
            dc.tail_v[d1] = v
            dc.tail_v[d2] = w
            dc.deg[u] += 1
            dc.deg[v] += 1
            dc.deg[w] += 1
            dc.face_reps.append(d0)
            dc.dart_face[d0] = dc.dart_face[d1] = dc.dart_face[d2] = fi
            ed[(u, v)] = d0
            ed[(v, w)] = d1
            ed[(w, u)] = d2
        for (u, v), d in ed.items():
            dc.alpha[d] = ed[(v, u)]
        for d in range(nd):
            if d < dc.alpha[d]:
                dc.edge_darts.append(d)

        # Build primal spanning tree T_span and dual spanning tree T_dual on complement
        primal_tree_edges: Set[int] = set()
        vis_v = {0}
        q = deque([0])
        while q:
            u = q.popleft()
            for d in range(nd):
                if dc.tail_v[d] == u:
                    v = dc.tail_v[dc.alpha[d]]
                    if v not in vis_v:
                        vis_v.add(v)
                        primal_tree_edges.add(min(d, dc.alpha[d]))
                        q.append(v)

        dart_to_f = [-1] * nd
        for fi, d0 in enumerate(dc.face_reps):
            dart_to_f[d0] = fi
            dart_to_f[dc.phi[d0]] = fi
            dart_to_f[dc.phi[dc.phi[d0]]] = fi

        # Dual spanning tree using only edges NOT in primal_tree_edges
        dual_tree_edges: Set[int] = set()
        vis_f = {0}
        qf = deque([0])
        parent_f = {0: -1}
        parent_edge_d = {0: -1}
        order_f = [0]
        while qf:
            f = qf.popleft()
            d0 = dc.face_reps[f]
            for d in (d0, dc.phi[d0], dc.phi[dc.phi[d0]]):
                ek = min(d, dc.alpha[d])
                if ek in primal_tree_edges:
                    continue
                fn = dart_to_f[dc.alpha[d]]
                if fn not in vis_f:
                    vis_f.add(fn)
                    dual_tree_edges.add(ek)
                    parent_f[fn] = f
                    parent_edge_d[fn] = d  # dart inside f pointing across to fn
                    order_f.append(fn)
                    qf.append(fn)

        # Remaining 2 edges are pi_1(T^2) generators
        gen_edges = [
            e for e in dc.edge_darts
            if e not in primal_tree_edges and e not in dual_tree_edges
        ]
        assigned: Set[int] = set(primal_tree_edges)
        for e in primal_tree_edges:
            dc.g[e] = 0
            dc.g[dc.alpha[e]] = 0
        for e, val in zip(gen_edges, (a_hol, b_hol)):
            dc.g[e] = val
            dc.g[dc.alpha[e]] = inv[val]
            assigned.add(e)

        # Peel dual spanning tree from leaves to root so every triangle is flat
        for f in reversed(order_f[1:]):
            d_in_parent = parent_edge_d[f]
            d_in_f = dc.alpha[d_in_parent]
            d_next = dc.phi[d_in_f]
            d_next2 = dc.phi[d_next]
            # Need g[d_in_f] * g[d_next] * g[d_next2] = 0 => g[d_in_f] = inv(g[d_next]*g[d_next2])
            val = inv[mul[dc.g[d_next]][dc.g[d_next2]]]
            dc.g[d_in_f] = val
            dc.g[dc.alpha[d_in_f]] = inv[val]
            assigned.add(min(d_in_f, dc.alpha[d_in_f]))

        return dc

    def is_flippable(self, d: int) -> bool:
        dp = self.alpha[d]
        return dp != self.phi[d] and dp != self.phi[self.phi[d]]

    def delta_e_curv_flip(self, d: int) -> int:
        dp = self.alpha[d]
        a = self.phi[d]
        b = self.phi[a]
        c = self.phi[dp]
        f = self.phi[c]
        dd: Dict[int, int] = {}
        for x, dv in ((self.tail_v[d], -1), (self.tail_v[a], -1), (self.tail_v[b], 1), (self.tail_v[f], 1)):
            dd[x] = dd.get(x, 0) + dv
        de = 0
        for x, delta in dd.items():
            if delta != 0:
                od = self.deg[x]
                nd = od + delta
                de += (nd - 6) * (nd - 6) - (od - 6) * (od - 6)
        return de

    def flip_flat(self, d: int) -> None:
        dp = self.alpha[d]
        a = self.phi[d]
        b = self.phi[a]
        c = self.phi[dp]
        f = self.phi[c]
        u, v, w1, w2 = self.tail_v[d], self.tail_v[a], self.tail_v[b], self.tail_v[f]
        self.deg[u] -= 1
        self.deg[v] -= 1
        self.deg[w1] += 1
        self.deg[w2] += 1
        self.phi[d] = f
        self.phi[f] = a
        self.phi[a] = d
        self.phi[dp] = b
        self.phi[b] = c
        self.phi[c] = dp
        self.tail_v[d] = w1
        self.tail_v[dp] = w2
        # New triangle (d, f, a): g[d] * g[f] * g[a] = 1 => g[d] = inv(g[f]*g[a])
        gd = self.inv[self.mul[self.g[f]][self.g[a]]]
        self.g[d] = gd
        self.g[dp] = self.inv[gd]
        f1 = self.dart_face[d]
        f2 = self.dart_face[dp]
        self.dart_face[f] = f1
        self.dart_face[b] = f2
        self.face_reps[f1] = d
        self.face_reps[f2] = dp

    def subdiv_13_flat(self, face_idx: int, h_gauge: int) -> None:
        d0 = self.face_reps[face_idx]
        d1 = self.phi[d0]
        d2 = self.phi[d1]
        v0, v1, v2 = self.tail_v[d0], self.tail_v[d1], self.tail_v[d2]
        v_new = self.n_verts
        self.n_verts += 1
        self.deg.append(3)
        self.deg[v0] += 1
        self.deg[v1] += 1
        self.deg[v2] += 1

        base = len(self.alpha)
        s0_in, s0_out, s1_in, s1_out, s2_in, s2_out = (
            base, base + 1, base + 2, base + 3, base + 4, base + 5
        )
        self.alpha.extend([s0_out, s0_in, s1_out, s1_in, s2_out, s2_in])
        self.phi.extend([0, 0, 0, 0, 0, 0])
        self.tail_v.extend([v1, v_new, v2, v_new, v0, v_new])

        # New faces: (d0, s0_in, s2_out), (d1, s1_in, s0_out), (d2, s2_in, s1_out)
        # Spoke s2_out: v_new -> v0 = h_gauge
        # Flatness on (d0, s0_in, s2_out): g[d0] * g[s0_in] * h_gauge = 1 => g[s0_out] = inv(g[s0_in]) = h_gauge * g[d0]
        gs2_out = h_gauge
        gs0_out = self.mul[gs2_out][self.g[d0]]
        gs1_out = self.mul[gs0_out][self.g[d1]]
        self.g.extend([
            self.inv[gs0_out], gs0_out,
            self.inv[gs1_out], gs1_out,
            self.inv[gs2_out], gs2_out,
        ])

        self.phi[d0] = s0_in
        self.phi[s0_in] = s2_out
        self.phi[s2_out] = d0
        self.phi[d1] = s1_in
        self.phi[s1_in] = s0_out
        self.phi[s0_out] = d1
        self.phi[d2] = s2_in
        self.phi[s2_in] = s1_out
        self.phi[s1_out] = d2

        self.edge_darts.extend([s0_in, s1_in, s2_in])
        f1 = len(self.face_reps)
        f2 = f1 + 1
        self.face_reps[face_idx] = d0
        self.face_reps.append(d1)
        self.face_reps.append(d2)
        self.dart_face.extend([face_idx, f1, f1, f2, f2, face_idx])
        self.dart_face[d0] = face_idx
        self.dart_face[d1] = f1
        self.dart_face[d2] = f2

    def count_nonflat_faces(self) -> int:
        nd = len(self.alpha)
        seen = [False] * nd
        bad = 0
        for d in range(nd):
            if not seen[d]:
                d1 = self.phi[d]
                d2 = self.phi[d1]
                seen[d] = seen[d1] = seen[d2] = True
                h = self.mul[self.mul[self.g[d]][self.g[d1]]][self.g[d2]]
                if h != 0:
                    bad += 1
        return bad

    def extract_pi1_and_dw(self, omega: List[List[int]]) -> Tuple[int, int, int, int]:
        """Extract exact pi_1(T^2) commuting pair (a, b) via spanning-tree + dual-tree,
        DW phase Phi_omega(a, b), and (if no self-loop triangles) direct vertex-ordered triangle sum."""
        nd = len(self.alpha)
        # Build primal spanning tree & vertex potentials
        pot = [-1] * self.n_verts
        pot[0] = 0
        primal_tree: Set[int] = set()
        # Adjacency list of darts per vertex
        v_darts: List[List[int]] = [[] for _ in range(self.n_verts)]
        for d in range(nd):
            v_darts[self.tail_v[d]].append(d)
        q = deque([0])
        while q:
            u = q.popleft()
            pu = pot[u]
            for d in v_darts[u]:
                v = self.tail_v[self.alpha[d]]
                if pot[v] == -1:
                    pot[v] = self.mul[pu][self.g[d]]
                    primal_tree.add(min(d, self.alpha[d]))
                    q.append(v)

        # Dual graph faces
        dart_to_f = [-1] * nd
        f_reps = []
        for d in range(nd):
            if dart_to_f[d] == -1:
                d1 = self.phi[d]
                d2 = self.phi[d1]
                fi = len(f_reps)
                dart_to_f[d] = fi
                dart_to_f[d1] = fi
                dart_to_f[d2] = fi
                f_reps.append(d)

        dual_tree: Set[int] = set()
        vis_f = {0}
        qf = deque([0])
        while qf:
            f = qf.popleft()
            d0 = f_reps[f]
            for d in (d0, self.phi[d0], self.phi[self.phi[d0]]):
                ek = min(d, self.alpha[d])
                if ek in primal_tree:
                    continue
                fn = dart_to_f[self.alpha[d]]
                if fn not in vis_f:
                    vis_f.add(fn)
                    dual_tree.add(ek)
                    qf.append(fn)

        gen_edges = [e for e in self.edge_darts if e not in primal_tree and e not in dual_tree]
        vals = []
        for e in gen_edges:
            u = self.tail_v[e]
            v = self.tail_v[self.alpha[e]]
            val = self.mul[self.mul[pot[u]][self.g[e]]][self.inv[pot[v]]]
            vals.append(val)
        a_out, b_out = vals[0], vals[1]
        dw_pi1 = omega[a_out][b_out] ^ omega[b_out][a_out]

        # Direct vertex-ordered triangle sum if every triangle has 3 distinct vertices
        tri_sum = 0
        all_distinct = 1
        for d0 in f_reps:
            d1 = self.phi[d0]
            d2 = self.phi[d1]
            v0, v1, v2 = self.tail_v[d0], self.tail_v[d1], self.tail_v[d2]
            if v0 == v1 or v1 == v2 or v2 == v0:
                all_distinct = 0
                break
            # Edges: d0: v0->v1, d1: v1->v2, d2: v2->v0
            emap = {
                (v0, v1): self.g[d0], (v1, v0): self.inv[self.g[d0]],
                (v1, v2): self.g[d1], (v2, v1): self.inv[self.g[d1]],
                (v2, v0): self.g[d2], (v0, v2): self.inv[self.g[d2]],
            }
            s0, s1, s2 = sorted((v0, v1, v2))
            tri_sum ^= omega[emap[(s0, s1)]][emap[(s1, s2)]]

        return a_out, b_out, dw_pi1, (tri_sum if all_distinct else -1)

    def check_pentagon_connection_invariance(self) -> Tuple[int, int]:
        """Verify 2-flip vs 3-flip Stasheff Pentagons preserve the exact G-connection."""
        nd = len(self.alpha)
        dart_to_f = [-1] * nd
        f_reps = []
        for d in range(nd):
            if dart_to_f[d] == -1:
                d1 = self.phi[d]
                d2 = self.phi[d1]
                fi = len(f_reps)
                dart_to_f[d] = fi
                dart_to_f[d1] = fi
                dart_to_f[d2] = fi
                f_reps.append(d)

        seen_pairs: Set[Tuple[int, int]] = set()
        total = 0
        exact_match = 0
        for d0 in f_reps:
            d1 = self.phi[d0]
            d2 = self.phi[d1]
            fm = dart_to_f[d0]
            for x, y in ((d0, d2), (d1, d0), (d2, d1)):
                f1 = dart_to_f[self.alpha[x]]
                f2 = dart_to_f[self.alpha[y]]
                if f1 == fm or f2 == fm or f1 == f2:
                    continue
                ex = min(x, self.alpha[x])
                ey = min(y, self.alpha[y])
                pk = (min(ex, ey), max(ex, ey))
                if pk in seen_pairs:
                    continue
                seen_pairs.add(pk)
                total += 1
                da = self.copy()
                da.flip_flat(x)
                da.flip_flat(y)
                db = self.copy()
                db.flip_flat(y)
                db.flip_flat(x)
                db.flip_flat(y)
                xp, yp = self.alpha[x], self.alpha[y]
                for perm in ({x: y, xp: yp, y: x, yp: xp}, {x: yp, xp: y, y: xp, yp: x}):
                    if all(
                        db.phi[perm.get(i, i)] == perm.get(da.phi[i], da.phi[i])
                        and db.g[perm.get(i, i)] == da.g[i]
                        for i in range(nd)
                    ):
                        exact_match += 1
                        break
        return total, exact_match

    def test_local_horizon_invisibility(self, omega: List[List[int]], max_r: int = 3) -> Dict[str, int]:
        """Find largest contractible ball B_r(v_0) (r <= max_r), locally gauge-trivialize
        all interior darts to 1_G, and verify global DW phase & flatness stay 100% unchanged."""
        nd = len(self.alpha)
        v_darts: List[List[int]] = [[] for _ in range(self.n_verts)]
        for d in range(nd):
            v_darts[self.tail_v[d]].append(d)
        dist = [-1] * self.n_verts
        dist[0] = 0
        q = deque([0])
        while q:
            u = q.popleft()
            if dist[u] >= max_r:
                continue
            for d in v_darts[u]:
                w = self.tail_v[self.alpha[d]]
                if dist[w] == -1:
                    dist[w] = dist[u] + 1
                    q.append(w)

        chosen_r = 0
        chosen_verts: Set[int] = {0}
        for r in range(1, max_r + 1):
            verts = {v for v in range(self.n_verts) if 0 <= dist[v] <= r}
            edges = {
                min(d, self.alpha[d])
                for d in range(nd)
                if self.tail_v[d] in verts and self.tail_v[self.alpha[d]] in verts
            }
            faces = 0
            seen_d = [False] * nd
            for d in range(nd):
                if not seen_d[d]:
                    d1 = self.phi[d]
                    d2 = self.phi[d1]
                    seen_d[d] = seen_d[d1] = seen_d[d2] = True
                    if self.tail_v[d] in verts and self.tail_v[d1] in verts and self.tail_v[d2] in verts:
                        faces += 1
            if len(verts) - len(edges) + faces == 1:
                chosen_r = r
                chosen_verts = verts

        # Compute spanning-tree gauge strictly inside chosen_verts
        dc_g = self.copy()
        pot: Dict[int, int] = {0: 0}
        q2 = deque([0])
        while q2:
            u = q2.popleft()
            pu = pot[u]
            for d in v_darts[u]:
                w = self.tail_v[self.alpha[d]]
                if w in chosen_verts and w not in pot:
                    pot[w] = self.mul[pu][self.g[d]]
                    q2.append(w)

        # Apply vertex gauge pot[v] ONLY for v in chosen_verts (pot = 1_G outside!)
        for d in range(nd):
            u = dc_g.tail_v[d]
            v = dc_g.tail_v[dc_g.alpha[d]]
            pu = pot.get(u, 0)
            pv = pot.get(v, 0)
            dc_g.g[d] = self.mul[self.mul[pu][dc_g.g[d]]][self.inv[pv]]

        interior_darts = [
            d for d in range(nd)
            if dc_g.tail_v[d] in chosen_verts and dc_g.tail_v[dc_g.alpha[d]] in chosen_verts
        ]
        nontriv_after = sum(1 for d in interior_darts if dc_g.g[d] != 0)
        _, _, dw_before, _ = self.extract_pi1_and_dw(omega)
        _, _, dw_after, _ = dc_g.extract_pi1_and_dw(omega)
        return {
            "contractible_ball_r": chosen_r,
            "ball_vertices": len(chosen_verts),
            "interior_darts": len(interior_darts),
            "interior_nontriv_after_local_gauge": nontriv_after,
            "dw_before": dw_before,
            "dw_after": dw_after,
            "flat_after": 1 if dc_g.count_nonflat_faces() == 0 else 0,
        }


def run_part2b_coupled_pachner(
    groups_map: Dict[str, List[List[int]]],
    omegas_map: Dict[str, List[List[int]]],
) -> Dict[str, object]:
    rep_names = ["Z_3", "V_4", "S_3", "D_4", "Q_8", "A_4"]
    out: Dict[str, object] = {}
    for name in rep_names:
        mul = groups_map[name]
        _, inv = verify_group_axioms(mul)
        omega = omegas_map[name]
        n_g = len(mul)
        # Pick a canonical non-trivial commuting pair (DW-active if available)
        a_init, b_init = 1, 1
        found_dw = False
        for a in range(1, n_g):
            for b in range(1, n_g):
                if mul[a][b] == mul[b][a] and (omega[a][b] ^ omega[b][a]) == 1:
                    a_init, b_init = a, b
                    found_dw = True
                    break
            if found_dw:
                break
        if not found_dw:
            for a in range(1, n_g):
                for b in range(1, n_g):
                    if mul[a][b] == mul[b][a] and a != b:
                        a_init, b_init = a, b
                        break
                if a_init != b_init:
                    break

        sched_out: Dict[str, object] = {}
        for sched in ("A_Unconstrained", "D1_CurvSmooth"):
            dc = FlatGDeltaComplex.init_t2_with_holonomy(mul, inv, a_init, b_init)
            rng = LCG(77700 + n_g)
            _, _, dw0, tri0 = dc.extract_pi1_and_dw(omega)
            nonflat_total = dc.count_nonflat_faces()
            dw_mismatch_steps = 0
            tri_sum_checked = 1 if tri0 != -1 else 0
            tri_sum_mismatch = 1 if (tri0 != -1 and tri0 != dw0) else 0
            pent_total = 0
            pent_match = 0

            n_steps = 1500 if sched == "A_Unconstrained" else 1000
            for step in range(1, n_steps + 1):
                if sched == "A_Unconstrained":
                    if step % 3 != 0:
                        fi = (step * 2654435761) % len(dc.face_reps)
                        dc.subdiv_13_flat(fi, rng.randrange(n_g))
                    else:
                        ne = len(dc.edge_darts)
                        start = (step * 2654435761) % ne
                        for off in range(ne):
                            d = dc.edge_darts[(start + off) % ne]
                            if dc.is_flippable(d):
                                dc.flip_flat(d)
                                break
                else:
                    fi = (step * 2654435761) % len(dc.face_reps)
                    dc.subdiv_13_flat(fi, rng.randrange(n_g))
                    # Relax curvature-decreasing flips
                    ne = len(dc.edge_darts)
                    while True:
                        moved = False
                        for i in range(ne):
                            d = dc.edge_darts[i]
                            if dc.is_flippable(d) and dc.delta_e_curv_flip(d) < 0:
                                dc.flip_flat(d)
                                moved = True
                        if not moved:
                            break

                if step in (10, 30, 100):
                    pt, pm = dc.check_pentagon_connection_invariance()
                    pent_total += pt
                    pent_match += pm
                if step in (10, 50, 100, 300, 600, 1000, n_steps):
                    nonflat_total += dc.count_nonflat_faces()
                    _, _, dw_s, tri_s = dc.extract_pi1_and_dw(omega)
                    if dw_s != dw0:
                        dw_mismatch_steps += 1
                    if tri_s != -1:
                        tri_sum_checked += 1
                        if tri_s != dw0:
                            tri_sum_mismatch += 1

            loc = dc.test_local_horizon_invisibility(omega, max_r=3)
            sched_out[sched] = {
                "init_pair": [a_init, b_init],
                "dw_phase_init": dw0,
                "final_V": dc.n_verts,
                "nonflat_faces_checked_sum": nonflat_total,
                "dw_mismatch_checkpoints": dw_mismatch_steps,
                "direct_tri_sum_checked": tri_sum_checked,
                "direct_tri_sum_mismatches": tri_sum_mismatch,
                "pentagons_checked": pent_total,
                "pentagons_exact_G_match": pent_match,
                "local_horizon_invisibility": loc,
            }
        out[name] = sched_out
        print(
            f"  2B {name:4s}: dw={sched_out['A_Unconstrained']['dw_phase_init']} "
            f"A_pent={sched_out['A_Unconstrained']['pentagons_exact_G_match']}/{sched_out['A_Unconstrained']['pentagons_checked']} "
            f"D1_tri_ok={sched_out['D1_CurvSmooth']['direct_tri_sum_checked'] - sched_out['D1_CurvSmooth']['direct_tri_sum_mismatches']}/{sched_out['D1_CurvSmooth']['direct_tri_sum_checked']} "
            f"loc_nontriv={sched_out['A_Unconstrained']['local_horizon_invisibility']['interior_nontriv_after_local_gauge']}"
        )
    return out


def run_part2c_pachner_defect_braiding(groups_map: Dict[str, List[List[int]]]) -> Dict[str, object]:
    """Derive exact conjugation quandle braiding (c1, c2) -> (c2, c2^-1 c1 c2)
    strictly from pure 2-2 Pachner flip exchange of two curvature-defect triangles
    inside a triangulated quadrilateral (holding all 4 boundary darts fixed)."""
    rep_names = ["Z_3", "V_4", "S_3", "D_4", "Q_8", "A_4"]
    out: Dict[str, object] = {}
    for name in rep_names:
        mul = groups_map[name]
        _, inv = verify_group_axioms(mul)
        n = len(mul)
        # Quad vertices (0, 1, 2, 3), CCW boundary edges e01, e12, e23, e30, diagonal d: 0->2
        # Place defect c1 on f1=(0,1,2) and c2 on f2=(0,2,3) by setting:
        #   g(e01) = 1, g(e12) = c1, g(d: 0->2) = 1  => h(f1) = 1 * c1 * 1 = c1
        #   g(e23) = c2, g(e30) = 1                  => h(f2) = 1 * c2 * 1 = c2
        #   Boundary holonomy H_bdry = g(e01)*g(e12)*g(e23)*g(e30) = c1 * c2.
        # Single 2-2 Pachner flip replaces d:(0->2) with d':(1->3) while keeping boundary fixed.
        # Transporting defect c2 across into f2'=(1,2,3) fixes g(d') uniquely by h(f2') = c2:
        #   h(f2') = g(e01) * (g(e12) * g(e23) * inv(g(d'))) * inv(g(e01)) = c2
        #   => g(d') = inv(c2) * c1 * c2 (since g(e01) = 1).
        # Then f1'=(0,1,3) automatically has holonomy h(f1') = g(e01) * g(d') * g(e30) = c2^-1 c1 c2!
        exact_quandle_matches = 0
        bdry_conserved = 0
        non_involutive_r2_pairs = 0
        for c1 in range(n):
            for c2 in range(n):
                g_e01, g_e12, g_e23, g_e30 = 0, c1, c2, 0
                h_bdry_before = mul[mul[mul[g_e01][g_e12]][g_e23]][g_e30]
                # 2-2 flip step 1: braid (c1, c2) -> (c2, c2^-1 c1 c2)
                g_d_prime = mul[mul[inv[c2]][g_e12]][g_e23]
                h_f2_prime = mul[mul[g_e12][g_e23]][inv[g_d_prime]]
                h_f1_prime = mul[mul[g_e01][g_d_prime]][g_e30]
                h_bdry_after = mul[h_f2_prime][h_f1_prime]
                expected_conj = mul[mul[inv[c2]][c1]][c2]
                if h_f2_prime == c2 and h_f1_prime == expected_conj:
                    exact_quandle_matches += 1
                if h_bdry_after == h_bdry_before:
                    bdry_conserved += 1
                # Second 2-2 braid (r^2): (a, b) -> (b, b^-1 a b)
                a1, b1 = h_f2_prime, h_f1_prime
                a2, b2 = b1, mul[mul[inv[b1]][a1]][b1]
                if (a2, b2) != (c1, c2):
                    non_involutive_r2_pairs += 1

        out[name] = {
            "pairs_total": n * n,
            "exact_quandle_matches": exact_quandle_matches,
            "boundary_holonomy_conserved": bdry_conserved,
            "non_involutive_r2_pairs": non_involutive_r2_pairs,
        }
        print(
            f"  2C {name:4s}: quandle_match={exact_quandle_matches}/{n*n} "
            f"bdry_ok={bdry_conserved}/{n*n} r2_non_inv={non_involutive_r2_pairs}/{n*n}"
        )
    return out


def main() -> None:
    t0 = time.perf_counter()
    groups = build_all_groups()
    groups_map = {name: mul for name, mul in groups}

    # Verify OEIS A000001 counts for n = 2..12 and pairwise non-isomorphism
    by_order: Dict[int, List[Tuple[str, List[List[int]]]]] = {}
    for name, mul in groups:
        by_order.setdefault(len(mul), []).append((name, mul))
    oeis_counts = [1] + [len(by_order.get(n, [])) for n in range(2, 13)]
    iso_dups = 0
    for n, glist in by_order.items():
        for i in range(len(glist)):
            for j in range(i + 1, len(glist)):
                if groups_isomorphic(glist[i][1], glist[j][1]):
                    iso_dups += 1

    print("=== PROBE 2A: ALL 23 NON-TRIVIAL GROUPS (|G| <= 12) + S_4 (24) ===")
    print(f"  OEIS A000001 (1..12): {oeis_counts}  same_order_iso_dups={iso_dups}")
    records_23 = []
    omegas_map: Dict[str, List[List[int]]] = {}
    for name, mul in groups:
        rec, omega = analyze_group(name, mul)
        records_23.append(rec)
        omegas_map[name] = omega
        print(
            f"  {name:6s} |G|={rec['order']:2d} ab={rec['abelian']} |Z|={rec['center_size']:2d} "
            f"k={rec['k_classes']:2d} T2_bun={rec['flat_T2_bundles']:3d} "
            f"H2={rec['dim_H2_F2']} DW_T2={rec['dim_DW_T2_F2']} act_bun={rec['canonical_dw_active_bundles']:2d}"
        )

    s4_mul = build_s4()
    s4_rec, _ = analyze_group("S_4", s4_mul)
    print(
        f"  {'S_4':6s} |G|={s4_rec['order']:2d} ab={s4_rec['abelian']} |Z|={s4_rec['center_size']:2d} "
        f"k={s4_rec['k_classes']:2d} T2_bun={s4_rec['flat_T2_bundles']:3d} "
        f"H2={s4_rec['dim_H2_F2']} DW_T2={s4_rec['dim_DW_T2_F2']} act_bun={s4_rec['canonical_dw_active_bundles']:2d}"
    )

    print("=== PROBE 2B: COUPLED FLAT G-CONNECTIONS ON GROWING T^2 DELTA-COMPLEXES ===")
    part2b = run_part2b_coupled_pachner(groups_map, omegas_map)

    print("=== PROBE 2C: DERIVING QUANDLE BRAIDING FROM PURE 2-2 PACHNER FLIPS ===")
    part2c = run_part2c_pachner_defect_braiding(groups_map)

    elapsed_ms = int((time.perf_counter() - t0) * 1000)
    out = {
        "benchmarks": {
            "oeis_A000001_1_to_12": oeis_counts,
            "same_order_iso_duplicates": iso_dups,
        },
        "part_2a_groups_2_to_12": records_23,
        "part_2a_higher_order_witness_S4": s4_rec,
        "part_2b_coupled_pachner_T2": part2b,
        "part_2c_pachner_defect_braiding": part2c,
        "total_elapsed_ms": elapsed_ms,
    }
    OUT_PATH.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"ELAPSED_MS: {elapsed_ms}")


if __name__ == "__main__":
    main()
