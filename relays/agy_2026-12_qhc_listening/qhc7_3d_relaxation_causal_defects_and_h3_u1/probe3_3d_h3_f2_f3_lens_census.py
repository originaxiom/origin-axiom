#!/usr/bin/env python3
"""QHC-7 Probe 3: 3D H^3(G, F_2 & F_3) T^3 vs. Lens-Space (RP^3, L(3,1)) Census & Direct 3D Pachner Invariance.

Pure-listening Notebook Room script (Guardrails 7-11, zero experimental asserts, zero JSON floats):
Part 3A:
  - Exhaustive 14-group ensemble: all 13 non-trivial groups 2 <= |G| <= 8 (OEIS A000001) PLUS A_4 (|G|=12).
  - Exact normalized 3-cocycle cohomology over F_2 (p=2) and F_3 (p=3): dim H^3(G, F_p).
  - Exact signed alternating 3-torus DW3 rank: dim_DW_T3(G, F_p).
  - Exact cyclic lens-space DW3 ranks: dim_DW_RP3(G, F_2) and dim_DW_L31(G, F_3).
Part 3B:
  - Explicit closed orientable 3D simplicial triangulations of:
      RP^3 = sd^1(16-cell) / Z_2   (V=40, E=232, F=384, T=192, chi=0)
      L(3,1) = sd^1(C_6 * C_6) / Z_3 (V=56, E=344, F=576, T=288, chi=0)
  - Direct 1-4, 2-3, and 3-2 3D Pachner invariance (50 + 50 + 50 moves with random new-vertex gauges)
    of the signed vertex-ordered tetrahedron 3-cocycle sum across Z_2, V_4, S_3, D_4, Q_8, C2^3, A_4
    on RP^3 (F_2) and Z_3, Z_6, S_3, A_4 on L(3,1) (F_3).
"""

import itertools
import json
import pathlib
from typing import Dict, List, Set, Tuple

OUT_PATH = pathlib.Path(__file__).resolve().parent.joinpath("probe3_raw.json")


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


def make_cyclic(n: int, name: str) -> FiniteGroup:
    return FiniteGroup(name, [[(a + b) % n for b in range(n)] for a in range(n)])


def make_direct(g1: FiniteGroup, g2: FiniteGroup, name: str) -> FiniteGroup:
    n1, n2 = g1.n, g2.n
    n = n1 * n2
    mul = [[0] * n for _ in range(n)]
    for a1 in range(n1):
        for a2 in range(n2):
            i = a1 * n2 + a2
            for b1 in range(n1):
                for b2 in range(n2):
                    j = b1 * n2 + b2
                    mul[i][j] = g1.mul[a1][b1] * n2 + g2.mul[a2][b2]
    return FiniteGroup(name, mul)


def make_dihedral(m: int, name: str) -> FiniteGroup:
    n = 2 * m
    mul = [[0] * n for _ in range(n)]
    for i in range(n):
        s1, r1 = i // m, i % m
        for j in range(n):
            s2, r2 = j // m, j % m
            if s1 == 0:
                s, r = s2, (r1 + r2) % m
            else:
                s, r = 1 - s2, (r1 - r2) % m
            mul[i][j] = s * m + r
    return FiniteGroup(name, mul)


def make_q8() -> FiniteGroup:
    # 0:1, 1:-1, 2:i, 3:-i, 4:j, 5:-j, 6:k, 7:-k
    tbl = [
        [0, 1, 2, 3, 4, 5, 6, 7],
        [1, 0, 3, 2, 5, 4, 7, 6],
        [2, 3, 1, 0, 6, 7, 5, 4],
        [3, 2, 0, 1, 7, 6, 4, 5],
        [4, 5, 7, 6, 1, 0, 2, 3],
        [5, 4, 6, 7, 0, 1, 3, 2],
        [6, 7, 4, 5, 3, 2, 1, 0],
        [7, 6, 5, 4, 2, 3, 0, 1],
    ]
    return FiniteGroup("Q_8", tbl)


def make_a4() -> FiniteGroup:
    def is_even(p: Tuple[int, ...]) -> bool:
        inv = sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j])
        return (inv % 2) == 0

    elems = sorted(p for p in itertools.permutations(range(4)) if is_even(p))
    idx = {p: i for i, p in enumerate(elems)}
    n = len(elems)
    mul = [[0] * n for _ in range(n)]
    for i, p in enumerate(elems):
        for j, q in enumerate(elems):
            mul[i][j] = idx[tuple(p[q[k]] for k in range(4))]
    return FiniteGroup("A_4", mul)


def build_14_groups() -> List[FiniteGroup]:
    z2 = make_cyclic(2, "Z_2")
    z4 = make_cyclic(4, "Z_4")
    v4 = make_direct(z2, z2, "V_4")
    return [
        z2,
        make_cyclic(3, "Z_3"),
        z4,
        v4,
        make_cyclic(5, "Z_5"),
        make_cyclic(6, "Z_6"),
        make_dihedral(3, "S_3"),
        make_cyclic(7, "Z_7"),
        make_cyclic(8, "Z_8"),
        make_direct(z4, z2, "C4xC2"),
        make_direct(v4, z2, "C2^3"),
        make_dihedral(4, "D_4"),
        make_q8(),
        make_a4(),
    ]


def rref_sparse_mod_p(rows: List[Dict[int, int]], p: int) -> Tuple[int, Dict[int, Dict[int, int]]]:
    """Exact sparse Gaussian elimination over F_p (p in {2, 3}). Returns (rank, pivots[col] -> row_dict)."""
    pivots: Dict[int, Dict[int, int]] = {}
    for raw in rows:
        r = {c: v % p for c, v in raw.items() if v % p != 0}
        while r:
            lead = min(r.keys())
            if lead in pivots:
                piv = pivots[lead]
                factor = r[lead]  # piv[lead] == 1
                for c, pv in piv.items():
                    nv = (r.get(c, 0) - factor * pv) % p
                    if nv == 0:
                        r.pop(c, None)
                    else:
                        r[c] = nv
            else:
                inv_lead = 1 if r[lead] == 1 else (p - 1)  # for p=2,3: 1^-1=1, 2^-1=2 mod 3
                if inv_lead != 1:
                    r = {c: (v * inv_lead) % p for c, v in r.items()}
                pivots[lead] = r
                break
    return len(pivots), pivots


def nullspace_from_pivots_mod_p(pivots: Dict[int, Dict[int, int]], n_cols: int, p: int) -> List[List[int]]:
    """Back-substitute sparse RREF pivots to get exact nullspace basis vectors over F_p."""
    # First back-eliminate upward so pivots are in reduced row-echelon form
    piv_cols = sorted(pivots.keys(), reverse=True)
    for pc in piv_cols:
        prow = pivots[pc]
        for c in list(prow.keys()):
            if c > pc and c in pivots:
                factor = prow[c]
                for cc, pv in pivots[c].items():
                    nv = (prow.get(cc, 0) - factor * pv) % p
                    if nv == 0:
                        prow.pop(cc, None)
                    else:
                        prow[cc] = nv

    free_cols = [c for c in range(n_cols) if c not in pivots]
    basis: List[List[int]] = []
    for fc in free_cols:
        vec = [0] * n_cols
        vec[fc] = 1
        for pc, prow in pivots.items():
            if fc in prow:
                vec[pc] = (-prow[fc]) % p
        basis.append(vec)
    return basis


def rank_dense_mod_p(rows: List[List[int]], p: int) -> int:
    if not rows:
        return 0
    sparse = [{c: v % p for c, v in enumerate(r) if v % p != 0} for r in rows]
    rk, _ = rref_sparse_mod_p(sparse, p)
    return rk


def compute_h3_and_dw_mod_p(G: FiniteGroup, p: int) -> Dict:
    """Compute exact normalized H^3(G, F_p), dim_DW_T3(G, F_p), and dim_DW_Lp(G, F_p)."""
    n = G.n
    m = n - 1
    n_cols = m * m * m

    def idx3(a: int, b: int, c: int) -> int:
        return ((a - 1) * m + (b - 1)) * m + (c - 1)

    # 3-cocycle condition:
    #   w(b,c,d) - w(ab,c,d) + w(a,bc,d) - w(a,b,cd) + w(a,b,c) == 0 mod p
    mul = G.mul
    z3_rows: List[Dict[int, int]] = []
    for a in range(1, n):
        for b in range(1, n):
            ab = mul[a][b]
            for c in range(1, n):
                bc = mul[b][c]
                for d in range(1, n):
                    cd = mul[c][d]
                    row: Dict[int, int] = {}
                    # + w(b,c,d)
                    k = idx3(b, c, d)
                    row[k] = (row.get(k, 0) + 1) % p
                    # - w(ab,c,d)
                    if ab != 0:
                        k = idx3(ab, c, d)
                        row[k] = (row.get(k, 0) - 1) % p
                    # + w(a,bc,d)
                    if bc != 0:
                        k = idx3(a, bc, d)
                        row[k] = (row.get(k, 0) + 1) % p
                    # - w(a,b,cd)
                    if cd != 0:
                        k = idx3(a, b, cd)
                        row[k] = (row.get(k, 0) - 1) % p
                    # + w(a,b,c)
                    k = idx3(a, b, c)
                    row[k] = (row.get(k, 0) + 1) % p
                    row = {kk: vv for kk, vv in row.items() if vv != 0}
                    if row:
                        z3_rows.append(row)

    _, piv_z3 = rref_sparse_mod_p(z3_rows, p)
    z3_basis = nullspace_from_pivots_mod_p(piv_z3, n_cols, p)
    dim_z3 = len(z3_basis)

    # 3-coboundaries: delta(e_{x,y})(a,b,c) = e(b,c) - e(ab,c) + e(a,bc) - e(a,b)
    b3_rows: List[Dict[int, int]] = []
    for x in range(1, n):
        for y in range(1, n):
            row: Dict[int, int] = {}
            # (b,c)=(x,y): all a in 1..n-1 -> +1
            for a in range(1, n):
                k = idx3(a, x, y)
                row[k] = (row.get(k, 0) + 1) % p
            # (ab,c)=(x,y): c=y, a*b=x -> -1
            for a in range(1, n):
                b = mul[G.inv[a]][x]
                if b != 0:
                    k = idx3(a, b, y)
                    row[k] = (row.get(k, 0) - 1) % p
            # (a,bc)=(x,y): a=x, b*c=y -> +1
            for b in range(1, n):
                c = mul[G.inv[b]][y]
                if c != 0:
                    k = idx3(x, b, c)
                    row[k] = (row.get(k, 0) + 1) % p
            # (a,b)=(x,y): all c in 1..n-1 -> -1
            for c in range(1, n):
                k = idx3(x, y, c)
                row[k] = (row.get(k, 0) - 1) % p
            row = {kk: vv for kk, vv in row.items() if vv != 0}
            if row:
                b3_rows.append(row)

    dim_b3, _ = rref_sparse_mod_p(b3_rows, p)
    dim_h3 = dim_z3 - dim_b3

    # Commuting triples for signed alternating T^3 evaluation
    s3_perms = [
        ((0, 1, 2), 1),
        ((1, 2, 0), 1),
        ((2, 0, 1), 1),
        ((0, 2, 1), -1),
        ((2, 1, 0), -1),
        ((1, 0, 2), -1),
    ]
    comm_triples: List[Tuple[int, int, int]] = []
    for a in range(1, n):
        for b in range(1, n):
            if mul[a][b] != mul[b][a]:
                continue
            for c in range(1, n):
                if mul[a][c] == mul[c][a] and mul[b][c] == mul[c][b]:
                    comm_triples.append((a, b, c))

    t3_eval_rows: List[List[int]] = []
    for w in z3_basis:
        ev = []
        for tr in comm_triples:
            s = 0
            for perm, sgn in s3_perms:
                s = (s + sgn * w[idx3(tr[perm[0]], tr[perm[1]], tr[perm[2]])]) % p
            ev.append(s)
        t3_eval_rows.append(ev)
    dim_dw_t3 = rank_dense_mod_p(t3_eval_rows, p)

    # Cyclic lens-space L(p, 1) evaluation: order-p elements g (g^p = 1, g != 1)
    # Psi_w^(p)(g) = sum_{k=1}^{p-1} w(g, g^k, g) mod p
    order_p_elems: List[int] = []
    for g in range(1, n):
        cur = g
        for _ in range(p - 1):
            cur = mul[cur][g]
        if cur == 0:
            order_p_elems.append(g)

    lp_eval_rows: List[List[int]] = []
    active_cocycle: List[int] = []
    active_elem = 0
    for w in z3_basis:
        ev = []
        for g in order_p_elems:
            s = 0
            gk = g
            for _ in range(1, p):
                s = (s + w[idx3(g, gk, g)]) % p
                gk = mul[gk][g]
            ev.append(s)
            if s != 0 and not active_cocycle:
                active_cocycle = w
                active_elem = g
        lp_eval_rows.append(ev)
    dim_dw_lp = rank_dense_mod_p(lp_eval_rows, p)

    # Count distinct active order-p elements for the chosen witness (if any)
    active_elem_count = 0
    if active_cocycle:
        for g in order_p_elems:
            s = 0
            gk = g
            for _ in range(1, p):
                s = (s + active_cocycle[idx3(g, gk, g)]) % p
                gk = mul[gk][g]
            if s != 0:
                active_elem_count += 1

    return {
        "dim_Z3": dim_z3,
        "dim_B3": dim_b3,
        "dim_H3": dim_h3,
        "dim_DW_T3": dim_dw_t3,
        "order_p_elements": len(order_p_elems),
        "dim_DW_Lp": dim_dw_lp,
        "witness_active_order_p_elements": active_elem_count,
        "_witness_w": active_cocycle,
        "_witness_g": active_elem,
        "_order_p_list": order_p_elems,
        "_z3_basis": z3_basis,
    }


# ---------- Part 3B: Explicit Closed Orientable RP^3 and L(3, 1) + Direct 3D Pachner Invariance ----------

def tet_oriented_faces(t: Tuple[int, int, int, int]) -> Tuple[Tuple[int, int, int], ...]:
    a, b, c, d = t
    return ((b, c, d), (a, d, c), (a, b, d), (a, c, b))


def tet_edges(t: Tuple[int, int, int, int]) -> Tuple[Tuple[int, int], ...]:
    a, b, c, d = t
    return (
        (a, b) if a < b else (b, a),
        (a, c) if a < c else (c, a),
        (a, d) if a < d else (d, a),
        (b, c) if b < c else (c, b),
        (b, d) if b < d else (d, b),
        (c, d) if c < d else (d, c),
    )


def orient_tet_with_face(t: Tuple[int, int, int, int], face_key: Tuple[int, int, int]) -> Tuple[int, int, int, int]:
    a, b, c, d = t
    for apex, f in ((a, (b, c, d)), (b, (a, d, c)), (c, (a, b, d)), (d, (a, c, b))):
        if tuple(sorted(f)) == face_key:
            return (apex, f[0], f[1], f[2])
    raise ValueError("face_key not in tet")


def same_tet_orientation(t: Tuple[int, int, int, int], cand: Tuple[int, int, int, int]) -> bool:
    pos = [t.index(x) for x in cand]
    inv = sum(1 for i in range(4) for j in range(i + 1, 4) if pos[i] > pos[j])
    return (inv % 2) == 0


def build_rp3_with_z2_lifts() -> Tuple[List[Tuple[int, int, int, int]], Dict[Tuple[int, int], int], int]:
    """RP^3 = sd^1(16-cell) / Z_2: V=40, E=232, F=384, T=192, chi=0, with exact Z/2Z edge holonomy in {0, 1}."""
    tets_16: List[Tuple[int, int, int, int]] = []
    for signs in itertools.product((1, -1), repeat=4):
        vs = [signs[0] * 1, signs[1] * 2, signs[2] * 3, signs[3] * 4]
        if signs[0] * signs[1] * signs[2] * signs[3] == -1:
            vs[2], vs[3] = vs[3], vs[2]
        tets_16.append((vs[0], vs[1], vs[2], vs[3]))

    def lift_z2(fset: frozenset) -> Tuple[Tuple[int, ...], int]:
        a = tuple(sorted(fset))
        b = tuple(sorted(-x for x in fset))
        return (a, 0) if a < b else (b, 1)

    raw_tets: List[Tuple[Tuple[int, ...], ...]] = []
    seen: Set[frozenset] = set()
    raw_hol: Dict[Tuple[Tuple[int, ...], Tuple[int, ...]], int] = {}
    for t in tets_16:
        for perm in itertools.permutations(t):
            idx = [t.index(x) for x in perm]
            inv = sum(1 for i in range(4) for j in range(i + 1, 4) if idx[i] > idx[j])
            lifted = [lift_z2(frozenset(perm[:k])) for k in (1, 2, 3, 4)]
            q = tuple(x[0] for x in lifted)
            rs = tuple(x[1] for x in lifted)
            if inv % 2 == 1:
                q = (q[0], q[1], q[3], q[2])
                rs = (rs[0], rs[1], rs[3], rs[2])
            key = frozenset(q)
            if key not in seen:
                seen.add(key)
                raw_tets.append(q)
                for i in range(4):
                    for j in range(4):
                        if i != j:
                            raw_hol[(q[i], q[j])] = (rs[j] - rs[i]) % 2

    vlist = sorted({v for t in raw_tets for v in t})
    v2i = {v: i for i, v in enumerate(vlist)}
    tets = [(v2i[a], v2i[b], v2i[c], v2i[d]) for a, b, c, d in raw_tets]
    hol = {(v2i[u], v2i[v]): r for (u, v), r in raw_hol.items()}
    return tets, hol, len(vlist)


def build_l31_with_z3_lifts() -> Tuple[List[Tuple[int, int, int, int]], Dict[Tuple[int, int], int], int]:
    """L(3,1) = sd^1(C_6 * C_6) / Z_3: V=56, E=344, F=576, T=288, chi=0, with exact Z/3Z edge holonomy in {0, 1, 2}."""
    tets_s3 = [
        ((0, i), (0, (i + 1) % 6), (1, j), (1, (j + 1) % 6))
        for i in range(6)
        for j in range(6)
    ]

    def shift_fset(fset: frozenset, r: int) -> Tuple[Tuple[int, int], ...]:
        return tuple(sorted((t, (k + 2 * r) % 6) for (t, k) in fset))

    def lift_z3(fset: frozenset) -> Tuple[Tuple[Tuple[int, int], ...], int]:
        s = tuple(sorted(fset))
        c = min(shift_fset(fset, r) for r in range(3))
        for r in range(3):
            if shift_fset(c, r) == s:
                return c, r
        raise RuntimeError("no lift")

    raw_tets: List[Tuple[Tuple[Tuple[int, int], ...], ...]] = []
    seen: Set[frozenset] = set()
    raw_hol: Dict[Tuple[Tuple[Tuple[int, int], ...], Tuple[Tuple[int, int], ...]], int] = {}
    for t in tets_s3:
        for perm in itertools.permutations(t):
            idx = [t.index(x) for x in perm]
            inv = sum(1 for i in range(4) for j in range(i + 1, 4) if idx[i] > idx[j])
            lifted = [lift_z3(frozenset(perm[:k])) for k in (1, 2, 3, 4)]
            q = tuple(x[0] for x in lifted)
            rs = tuple(x[1] for x in lifted)
            if inv % 2 == 1:
                q = (q[0], q[1], q[3], q[2])
                rs = (rs[0], rs[1], rs[3], rs[2])
            key = frozenset(q)
            if key not in seen:
                seen.add(key)
                raw_tets.append(q)
                for i in range(4):
                    for j in range(4):
                        if i != j:
                            raw_hol[(q[i], q[j])] = (rs[j] - rs[i]) % 3

    vlist = sorted({v for t in raw_tets for v in t})
    v2i = {v: i for i, v in enumerate(vlist)}
    tets = [(v2i[a], v2i[b], v2i[c], v2i[d]) for a, b, c, d in raw_tets]
    hol = {(v2i[u], v2i[v]): r for (u, v), r in raw_hol.items()}
    return tets, hol, len(vlist)


class FlatConnection3D:
    """Closed orientable 3D simplicial complex carrying an exact flat G-connection under 1-4, 2-3, 3-2 Pachner moves."""

    def __init__(
        self,
        tets: List[Tuple[int, int, int, int]],
        n_verts: int,
        G: FiniteGroup,
        edge_g: Dict[Tuple[int, int], int],
    ) -> None:
        self.n_verts = n_verts
        self.G = G
        self.tets: Dict[int, Tuple[int, int, int, int]] = {}
        self.tet_order: List[int] = []
        self.next_tid = 0
        self.face_to_tets: Dict[Tuple[int, int, int], List[int]] = {}
        self.edge_to_tets: Dict[Tuple[int, int], Set[int]] = {}
        self.edge_g: Dict[Tuple[int, int], int] = dict(edge_g)
        for t in tets:
            self._add_tet(t)

    def _add_tet(self, t: Tuple[int, int, int, int]) -> int:
        tid = self.next_tid
        self.next_tid += 1
        self.tets[tid] = t
        self.tet_order.append(tid)
        for f in tet_oriented_faces(t):
            self.face_to_tets.setdefault(tuple(sorted(f)), []).append(tid)
        for e in tet_edges(t):
            self.edge_to_tets.setdefault(e, set()).add(tid)
        return tid

    def _remove_tet(self, tid: int) -> None:
        t = self.tets.pop(tid)
        for f in tet_oriented_faces(t):
            fk = tuple(sorted(f))
            lst = self.face_to_tets[fk]
            lst.remove(tid)
            if not lst:
                del self.face_to_tets[fk]
        for e in tet_edges(t):
            s = self.edge_to_tets[e]
            s.remove(tid)
            if not s:
                del self.edge_to_tets[e]

    def live_tids(self) -> List[int]:
        if len(self.tet_order) > 2 * len(self.tets):
            self.tet_order = [tid for tid in self.tet_order if tid in self.tets]
        return [tid for tid in self.tet_order if tid in self.tets]

    def set_edge(self, u: int, v: int, g: int) -> None:
        self.edge_g[(u, v)] = g
        self.edge_g[(v, u)] = self.G.inv[g]

    def subdiv_14(self, tid: int, gauge_h: int) -> int:
        a, b, c, d = self.tets[tid]
        w = self.n_verts
        self.n_verts += 1
        # Flat connection to new interior vertex w with gauge_h: g(a -> w) = gauge_h,
        # and for u in (b, c, d): g(u -> w) = g(u -> a) * gauge_h!
        self.set_edge(a, w, gauge_h)
        for u in (b, c, d):
            self.set_edge(u, w, self.G.mul[self.edge_g[(u, a)]][gauge_h])
        self._remove_tet(tid)
        self._add_tet((w, b, c, d))
        self._add_tet((a, w, c, d))
        self._add_tet((a, b, w, d))
        self._add_tet((a, b, c, w))
        return w

    def try_23(self, fk: Tuple[int, int, int]) -> bool:
        lst = self.face_to_tets.get(fk)
        if not lst or len(lst) != 2:
            return False
        t1 = self.tets[lst[0]]
        t2 = self.tets[lst[1]]
        p, x, y, z = orient_tet_with_face(t1, fk)
        q, _, _, _ = orient_tet_with_face(t2, fk)
        if p == q:
            return False
        ek = (p, q) if p < q else (q, p)
        if ek in self.edge_to_tets:
            return False
        # Flat new edge p -> q = g(p -> x) * g(x -> q)
        self.set_edge(p, q, self.G.mul[self.edge_g[(p, x)]][self.edge_g[(x, q)]])
        t1_id, t2_id = lst[0], lst[1]
        self._remove_tet(t1_id)
        self._remove_tet(t2_id)
        self._add_tet((p, q, x, y))
        self._add_tet((p, q, y, z))
        self._add_tet((p, q, z, x))
        return True

    def try_32(self, ek: Tuple[int, int]) -> bool:
        tset = self.edge_to_tets.get(ek)
        if not tset or len(tset) != 3:
            return False
        p, q = ek
        arcs: Dict[int, int] = {}
        for tid in tset:
            t = self.tets[tid]
            others = [v for v in t if v != p and v != q]
            if len(others) != 2:
                return False
            u, v = others[0], others[1]
            if not same_tet_orientation(t, (p, q, u, v)):
                u, v = v, u
            if u in arcs:
                return False
            arcs[u] = v
        if len(arcs) != 3:
            return False
        x = min(arcs.keys())
        y = arcs[x]
        z = arcs.get(y, -1)
        if z == -1 or arcs.get(z, -1) != x:
            return False
        fk = tuple(sorted((x, y, z)))
        if fk in self.face_to_tets:
            return False
        for tid in list(tset):
            self._remove_tet(tid)
        self._add_tet((p, x, y, z))
        self._add_tet((q, x, z, y))
        return True

    def count_nonflat_faces(self) -> int:
        bad = 0
        mul = self.G.mul
        for fk in self.face_to_tets:
            a, b, c = fk
            if mul[mul[self.edge_g[(a, b)]][self.edge_g[(b, c)]]][self.edge_g[(c, a)]] != 0:
                bad += 1
        return bad

    def eval_dw_sum(self, w3: List[int], p: int) -> int:
        if not w3:
            return 0
        m = self.G.n - 1
        tot = 0
        for t in self.tets.values():
            order = sorted(range(4), key=lambda k: t[k])
            inv = sum(1 for i in range(4) for j in range(i + 1, 4) if order[i] > order[j])
            sgn = 1 if inv % 2 == 0 else -1
            v0, v1, v2, v3 = t[order[0]], t[order[1]], t[order[2]], t[order[3]]
            g01 = self.edge_g[(v0, v1)]
            g12 = self.edge_g[(v1, v2)]
            g23 = self.edge_g[(v2, v3)]
            if g01 != 0 and g12 != 0 and g23 != 0:
                val = w3[((g01 - 1) * m + (g12 - 1)) * m + (g23 - 1)]
                tot = (tot + sgn * val) % p
        return tot


def run_pachner_lens_check(
    base_tets: List[Tuple[int, int, int, int]],
    base_hol: Dict[Tuple[int, int], int],
    n_verts: int,
    G: FiniteGroup,
    gen_g: int,
    w3: List[int],
    p: int,
) -> Dict:
    # Embed Z/pZ -> G via r -> gen_g^r
    powers = [0]
    cur = 0
    for _ in range(p - 1):
        cur = G.mul[cur][gen_g]
        powers.append(cur)
    edge_g = {e: powers[r] for e, r in base_hol.items()}
    fc = FlatConnection3D(base_tets, n_verts, G, edge_g)
    init_nonflat = fc.count_nonflat_faces()
    init_dw = fc.eval_dw_sum(w3, p)

    m14 = 0
    m23 = 0
    m32 = 0
    mismatches = 0
    nonflat_after = 0

    # 50 1-4 moves with deterministic non-trivial vertex gauges
    for step in range(1, 51):
        live = fc.live_tids()
        tid = live[(step * 2654435761) % len(live)]
        gauge_h = (step * 7 + 3) % G.n
        fc.subdiv_14(tid, gauge_h)
        m14 += 1
        if fc.eval_dw_sum(w3, p) != init_dw:
            mismatches += 1

    # 50 2-3 move attempts
    for step in range(1, 51):
        fks = sorted(fc.face_to_tets.keys())
        start = (step * 2654435761) % len(fks)
        for off in range(len(fks)):
            if fc.try_23(fks[(start + off) % len(fks)]):
                m23 += 1
                if fc.eval_dw_sum(w3, p) != init_dw:
                    mismatches += 1
                break

    # 50 3-2 move attempts
    for step in range(1, 51):
        eks = [ek for ek in sorted(fc.edge_to_tets.keys()) if len(fc.edge_to_tets[ek]) == 3]
        if not eks:
            break
        start = (step * 2654435761) % len(eks)
        for off in range(len(eks)):
            if fc.try_32(eks[(start + off) % len(eks)]):
                m32 += 1
                if fc.eval_dw_sum(w3, p) != init_dw:
                    mismatches += 1
                break

    nonflat_after = fc.count_nonflat_faces()
    return {
        "group": G.name,
        "p": p,
        "gen_g": gen_g,
        "init_nonflat": init_nonflat,
        "final_nonflat": nonflat_after,
        "init_dw_sum": init_dw,
        "final_dw_sum": fc.eval_dw_sum(w3, p),
        "m14": m14,
        "m23": m23,
        "m32": m32,
        "dw_mismatches": mismatches,
        "final_V": fc.n_verts,
        "final_T": len(fc.tets),
    }


def main() -> None:
    groups = build_14_groups()
    by_name = {g.name: g for g in groups}

    census = []
    f2_cache: Dict[str, Dict] = {}
    f3_cache: Dict[str, Dict] = {}

    for G in groups:
        r2 = compute_h3_and_dw_mod_p(G, 2)
        r3 = compute_h3_and_dw_mod_p(G, 3)
        f2_cache[G.name] = r2
        f3_cache[G.name] = r3
        census.append(
            {
                "group": G.name,
                "order": G.n,
                "dim_H3_F2": r2["dim_H3"],
                "dim_DW_T3_F2": r2["dim_DW_T3"],
                "order2_elems": r2["order_p_elements"],
                "dim_DW_RP3_F2": r2["dim_DW_Lp"],
                "dim_H3_F3": r3["dim_H3"],
                "dim_DW_T3_F3": r3["dim_DW_T3"],
                "order3_elems": r3["order_p_elements"],
                "dim_DW_L31_F3": r3["dim_DW_Lp"],
            }
        )

    rp3_tets, rp3_hol, rp3_V = build_rp3_with_z2_lifts()
    l31_tets, l31_hol, l31_V = build_l31_with_z3_lifts()

    rp3_checks = []
    for gname in ("Z_2", "V_4", "S_3", "D_4", "Q_8", "C2^3", "A_4"):
        G = by_name[gname]
        r2 = f2_cache[gname]
        gen_g = r2["_witness_g"] if r2["_witness_g"] != 0 else r2["_order_p_list"][0]
        w3 = r2["_witness_w"] if r2["_witness_w"] else (r2["_z3_basis"][0] if r2["_z3_basis"] else [])
        rp3_checks.append(run_pachner_lens_check(rp3_tets, rp3_hol, rp3_V, G, gen_g, w3, 2))

    l31_checks = []
    for gname in ("Z_3", "Z_6", "S_3", "A_4"):
        G = by_name[gname]
        r3 = f3_cache[gname]
        gen_g = r3["_witness_g"] if r3["_witness_g"] != 0 else r3["_order_p_list"][0]
        w3 = r3["_witness_w"] if r3["_witness_w"] else (r3["_z3_basis"][0] if r3["_z3_basis"] else [])
        l31_checks.append(run_pachner_lens_check(l31_tets, l31_hol, l31_V, G, gen_g, w3, 3))

    out = {
        "census_14_groups": census,
        "rp3_pachner_F2": rp3_checks,
        "l31_pachner_F3": l31_checks,
    }
    OUT_PATH.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")

    print("=== Part 3A: 14-Group H^3(G, F_2 & F_3) T^3 vs. RP^3 & L(3,1) Census ===")
    for r in census:
        print(
            f"  {r['group']:6s} |G|={r['order']:2d} | F2: H3={r['dim_H3_F2']:2d} T3={r['dim_DW_T3_F2']} RP3={r['dim_DW_RP3_F2']:2d} "
            f"| F3: H3={r['dim_H3_F3']:2d} T3={r['dim_DW_T3_F3']} L31={r['dim_DW_L31_F3']}"
        )
    print("=== Part 3B: Direct 3D Pachner Invariance on RP^3 (F_2) & L(3,1) (F_3) ===")
    for c in rp3_checks:
        print(
            f"  RP3(F2) {c['group']:5s} g={c['gen_g']} dw={c['init_dw_sum']}->{c['final_dw_sum']} "
            f"nf={c['init_nonflat']}->{c['final_nonflat']} mis={c['dw_mismatches']} m=({c['m14']},{c['m23']},{c['m32']})"
        )
    for c in l31_checks:
        print(
            f"  L31(F3) {c['group']:5s} g={c['gen_g']} dw={c['init_dw_sum']}->{c['final_dw_sum']} "
            f"nf={c['init_nonflat']}->{c['final_nonflat']} mis={c['dw_mismatches']} m=({c['m14']},{c['m23']},{c['m32']})"
        )


if __name__ == "__main__":
    main()
