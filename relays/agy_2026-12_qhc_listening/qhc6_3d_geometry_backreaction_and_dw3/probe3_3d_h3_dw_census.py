#!/usr/bin/env python3
"""QHC-6 Probe 3: 3D GF(2) Dijkgraaf-Witten H^3(G, F_2) Census & Direct 3D Pachner Invariance.

Pure-listening Notebook Room script (Guardrails 7-11, zero experimental asserts):
- Part 3A: Exhaustively compute exact GF(2) 3-cochain cohomology dim Z^3, dim B^3,
  dim H^3(G, F_2), commuting triples |Hom(Z^3, G)|, flat T^3 bundles |Hom(Z^3, G)/G|,
  and exact 3-torus-detectable DW3 rank dim_DW_T3(G, F_2) via the alternating 6-term
  Kuhn 3-torus sum Phi_w3(a,b,c) = sum_{pi in S_3} w3(g_{pi(0)}, g_{pi(1)}, g_{pi(2)}) mod 2
  across ALL 13 non-trivial finite groups of order 2 <= |G| <= 8 (OEIS A000001).
- Part 3B: Place explicit flat G-connections on periodic 3x3x3 Kuhn T^3 (V=27, T=162)
  and S^3 (V=5, T=5) for Z_2, V_4, S_3, D_4, Q_8, C2^3, evolve by 150 deterministic
  1-4, 2-3, and 3-2 Pachner moves (with random vertex gauge at every new 1-4 vertex),
  and verify 0 non-flat triangles AND 0 mismatches of the direct vertex-ordered
  tetrahedron 3-cocycle sum sum_{Delta=(v0<v1<v2<v3)} w3(g_{v0->v1}, g_{v1->v2}, g_{v2->v3}).
"""

import itertools
import json
import pathlib
import time
from typing import Dict, List, Set, Tuple

from probe1_3d_geometry_wall import SimplicialComplex3D, init_flat_t3, init_s3

OUT_PATH = pathlib.Path(__file__).resolve().parent / "probe3_raw.json"


# ---------------------------------------------------------------------------
# All 13 Non-Trivial Groups of Order 2..8
# ---------------------------------------------------------------------------

def build_cyclic(n: int) -> List[List[int]]:
    return [[(a + b) % n for b in range(n)] for a in range(n)]


def build_direct(t1: List[List[int]], t2: List[List[int]]) -> List[List[int]]:
    n1, n2 = len(t1), len(t2)
    return [
        [t1[i // n2][j // n2] * n2 + t2[i % n2][j % n2] for j in range(n1 * n2)]
        for i in range(n1 * n2)
    ]


def build_dihedral(m: int) -> List[List[int]]:
    n = 2 * m
    tbl = [[0] * n for _ in range(n)]
    for a in range(2):
        for k in range(m):
            for b in range(2):
                for l in range(m):
                    nk = ((-k if b == 1 else k) + l) % m
                    tbl[a * m + k][b * m + l] = (a ^ b) * m + nk
    return tbl


def build_q8() -> List[List[int]]:
    bmul = {
        (0, 0): (0, 0), (0, 1): (1, 0), (0, 2): (2, 0), (0, 3): (3, 0),
        (1, 0): (1, 0), (1, 1): (0, 1), (1, 2): (3, 0), (1, 3): (2, 1),
        (2, 0): (2, 0), (2, 1): (3, 1), (2, 2): (0, 1), (2, 3): (1, 0),
        (3, 0): (3, 0), (3, 1): (2, 0), (3, 2): (1, 1), (3, 3): (0, 1),
    }
    tbl = [[0] * 8 for _ in range(8)]
    for b1 in range(4):
        for s1 in range(2):
            for b2 in range(4):
                for s2 in range(2):
                    nb, es = bmul[(b1, b2)]
                    tbl[b1 * 2 + s1][b2 * 2 + s2] = nb * 2 + (s1 ^ s2 ^ es)
    return tbl


def build_13_groups() -> List[Tuple[str, List[List[int]]]]:
    z2, z3, z4 = build_cyclic(2), build_cyclic(3), build_cyclic(4)
    v4 = build_direct(z2, z2)
    return [
        ("Z_2", z2), ("Z_3", z3), ("Z_4", z4), ("V_4", v4),
        ("Z_5", build_cyclic(5)), ("Z_6", build_cyclic(6)), ("S_3", build_dihedral(3)),
        ("Z_7", build_cyclic(7)), ("Z_8", build_cyclic(8)),
        ("C4xC2", build_direct(z4, z2)), ("C2^3", build_direct(v4, z2)),
        ("D_4", build_dihedral(4)), ("Q_8", build_q8()),
    ]


def inv_table(mul: List[List[int]]) -> List[int]:
    n = len(mul)
    return [next(y for y in range(n) if mul[x][y] == 0) for x in range(n)]


def gf2_nullspace(rows: List[int], n_vars: int) -> List[int]:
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
    pivs = sorted(basis.keys())
    for p in pivs:
        rp = basis[p]
        for q in pivs:
            if q != p and ((basis[q] >> p) & 1):
                basis[q] ^= rp
    pset = set(pivs)
    out = []
    for fv in range(n_vars):
        if fv not in pset:
            vec = 1 << fv
            for p in pivs:
                if (basis[p] >> fv) & 1:
                    vec |= 1 << p
            out.append(vec)
    return out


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


def analyze_h3_dw3(mul: List[List[int]]) -> Tuple[Dict[str, int], List[List[List[int]]]]:
    n = len(mul)
    inv = inv_table(mul)
    m = n - 1
    n_vars = m * m * m

    def vbit(x: int, y: int, z: int) -> int:
        if x == 0 or y == 0 or z == 0:
            return 0
        return 1 << (((x - 1) * m + (y - 1)) * m + (z - 1))

    # 3-cocycle eqs: c(y,z,w) + c(xy,z,w) + c(x,yz,w) + c(x,y,zw) + c(x,y,z) = 0
    z3_eqs = []
    for x in range(1, n):
        for y in range(1, n):
            xy = mul[x][y]
            for z in range(1, n):
                yz = mul[y][z]
                b_xyz = vbit(x, y, z)
                for w in range(1, n):
                    r = vbit(y, z, w) ^ vbit(xy, z, w) ^ vbit(x, yz, w) ^ vbit(x, y, mul[z][w]) ^ b_xyz
                    if r:
                        z3_eqs.append(r)
    z3_basis = gf2_nullspace(z3_eqs, n_vars)
    dim_z3 = len(z3_basis)

    # 3-coboundaries: delta f_{a,b}(x,y,z) = f(y,z) + f(xy,z) + f(x,yz) + f(x,y)
    b3_rows = []
    for a in range(1, n):
        for b in range(1, n):
            row = 0
            for x in range(1, n):
                for y in range(1, n):
                    xy = mul[x][y]
                    f_xy = 1 if (x == a and y == b) else 0
                    for z in range(1, n):
                        val = (
                            (1 if (y == a and z == b) else 0)
                            ^ (1 if (xy == a and z == b) else 0)
                            ^ (1 if (x == a and mul[y][z] == b) else 0)
                            ^ f_xy
                        )
                        if val:
                            row |= vbit(x, y, z)
            if row:
                b3_rows.append(row)
    dim_b3 = gf2_rank(b3_rows)
    dim_h3 = dim_z3 - dim_b3

    # Commuting triples & flat T^3 bundles |Hom(Z^3, G)/G|
    comm_triples = [
        (a, b, c)
        for a in range(n) for b in range(n) for c in range(n)
        if mul[a][b] == mul[b][a] and mul[b][c] == mul[c][b] and mul[a][c] == mul[c][a]
    ]
    vis_t: Set[Tuple[int, int, int]] = set()
    t3_reps: List[Tuple[int, int, int]] = []
    for trip in comm_triples:
        if trip not in vis_t:
            a, b, c = trip
            orb = {
                (mul[mul[g][a]][inv[g]], mul[mul[g][b]][inv[g]], mul[mul[g][c]][inv[g]])
                for g in range(n)
            }
            vis_t |= orb
            t3_reps.append(trip)

    # Alternating 6-term 3-torus DW3 evaluation
    s3_perms = list(itertools.permutations((0, 1, 2)))
    dw3_rows = []
    chosen_w = 0
    act_bun = 0
    for w in z3_basis:
        ev = 0
        act = 0
        for bi, trip in enumerate(t3_reps):
            val = 0
            for p in s3_perms:
                if w & vbit(trip[p[0]], trip[p[1]], trip[p[2]]):
                    val ^= 1
            if val:
                ev |= 1 << bi
                act += 1
        if ev:
            dw3_rows.append(ev)
            if chosen_w == 0:
                chosen_w = w
                act_bun = act
    dim_dw3 = gf2_rank(dw3_rows)

    # Also pick a non-coboundary cocycle even if dim_dw3 == 0 (for S^3 / T^3 Pachner invariance check!)
    if chosen_w == 0 and dim_h3 > 0:
        b3_basis_dict: Dict[int, int] = {}
        for r in b3_rows:
            x = r
            while x:
                p = x.bit_length() - 1
                if p in b3_basis_dict:
                    x ^= b3_basis_dict[p]
                else:
                    b3_basis_dict[p] = x
                    break
        for w in z3_basis:
            x = w
            while x:
                p = x.bit_length() - 1
                if p in b3_basis_dict:
                    x ^= b3_basis_dict[p]
                else:
                    chosen_w = w
                    break
            if chosen_w:
                break

    omega3 = [[[0] * n for _ in range(n)] for _ in range(n)]
    if chosen_w:
        for x in range(1, n):
            for y in range(1, n):
                for z in range(1, n):
                    if chosen_w & vbit(x, y, z):
                        omega3[x][y][z] = 1

    rec = {
        "order": n,
        "dim_Z3_F2": dim_z3,
        "dim_B3_F2": dim_b3,
        "dim_H3_F2": dim_h3,
        "commuting_triples": len(comm_triples),
        "flat_T3_bundles": len(t3_reps),
        "dim_DW_T3_F2": dim_dw3,
        "canonical_dw3_active_bundles": act_bun,
    }
    return rec, omega3


# ---------------------------------------------------------------------------
# Part 3B: Direct 1-4, 2-3, 3-2 Pachner Invariance of 3-Cocycle Sum on T^3 & S^3
# ---------------------------------------------------------------------------

def eval_3cocycle_sum(
    sc: SimplicialComplex3D,
    edge_g: Dict[Tuple[int, int], int],
    inv: List[int],
    omega3: List[List[List[int]]],
) -> int:
    """Exact vertex-ordered tetrahedron sum sum_{v0<v1<v2<v3} omega3(g_{v0->v1}, g_{v1->v2}, g_{v2->v3}) mod 2."""
    def get_g(u: int, v: int) -> int:
        return edge_g[(u, v)] if u < v else inv[edge_g[(v, u)]]

    tot = 0
    for t in sc.tets.values():
        v0, v1, v2, v3 = sorted(t)
        tot ^= omega3[get_g(v0, v1)][get_g(v1, v2)][get_g(v2, v3)]
    return tot


def count_nonflat_3d_faces(
    sc: SimplicialComplex3D,
    edge_g: Dict[Tuple[int, int], int],
    mul: List[List[int]],
    inv: List[int],
) -> int:
    def get_g(u: int, v: int) -> int:
        return edge_g[(u, v)] if u < v else inv[edge_g[(v, u)]]

    bad = 0
    for v0, v1, v2 in sc.face_to_tets.keys():
        if mul[get_g(v0, v1)][get_g(v1, v2)] != get_g(v0, v2):
            bad += 1
    return bad


def init_flat_t3_connection(
    side: int,
    mul: List[List[int]],
    a_hol: int,
    b_hol: int,
    c_hol: int,
) -> Tuple[SimplicialComplex3D, Dict[Tuple[int, int], int]]:
    """Build periodic side x side x side Kuhn T^3 with exact flat G-connection for commuting (a,b,c)."""
    sc = init_flat_t3(side)
    inv = inv_table(mul)

    def coords(v: int) -> Tuple[int, int, int]:
        return (v // (side * side), (v // side) % side, v % side)

    # Every Kuhn edge connects (x,y,z) to (x+dx, y+dy, z+dz) mod side with dx,dy,dz in {0,1}.
    # Assign g = a^{wrap_x} * b^{wrap_y} * c^{wrap_z} where wrap_i = 1 iff coordinate wraps side-1 -> 0!
    edge_g: Dict[Tuple[int, int], int] = {}
    for u, v in sc.edge_to_tets.keys():
        x1, y1, z1 = coords(u)
        x2, y2, z2 = coords(v)
        # Signed step in {-1, 0, +1} mod side
        dx = (x2 - x1) % side
        dy = (y2 - y1) % side
        dz = (z2 - z1) % side
        # If dx == side - 1, it's a backward step (-1)
        wx = 1 if (x1 == side - 1 and x2 == 0) else (-1 if (x1 == 0 and x2 == side - 1) else 0)
        wy = 1 if (y1 == side - 1 and y2 == 0) else (-1 if (y1 == 0 and y2 == side - 1) else 0)
        wz = 1 if (z1 == side - 1 and z2 == 0) else (-1 if (z1 == 0 and z2 == side - 1) else 0)
        val = 0
        if wx == 1:
            val = mul[val][a_hol]
        elif wx == -1:
            val = mul[val][inv[a_hol]]
        if wy == 1:
            val = mul[val][b_hol]
        elif wy == -1:
            val = mul[val][inv[b_hol]]
        if wz == 1:
            val = mul[val][c_hol]
        elif wz == -1:
            val = mul[val][inv[c_hol]]
        edge_g[(u, v)] = val
    return sc, edge_g


def run_part3b_pachner_3d(
    groups_map: Dict[str, List[List[int]]],
    omegas_map: Dict[str, List[List[List[int]]]],
) -> Dict[str, object]:
    rep_names = ["Z_2", "V_4", "S_3", "D_4", "Q_8", "C2^3"]
    s3_perms = list(itertools.permutations((0, 1, 2)))
    out: Dict[str, object] = {}

    for name in rep_names:
        mul = groups_map[name]
        inv = inv_table(mul)
        om3 = omegas_map[name]
        n = len(mul)

        # Pick a DW3-active commuting triple if available, else non-trivial commuting triple
        trip = (0, 0, 0)
        phi_expected = 0
        for a in range(1, n):
            for b in range(1, n):
                if mul[a][b] != mul[b][a]:
                    continue
                for c in range(1, n):
                    if mul[a][c] == mul[c][a] and mul[b][c] == mul[c][b]:
                        t_cand = (a, b, c)
                        val = 0
                        for p in s3_perms:
                            val ^= om3[t_cand[p[0]]][t_cand[p[1]]][t_cand[p[2]]]
                        if val == 1:
                            trip = t_cand
                            phi_expected = 1
                            break
                        elif trip == (0, 0, 0):
                            trip = t_cand
                if phi_expected == 1:
                    break
            if phi_expected == 1:
                break

        topo_res: Dict[str, object] = {}
        for topo in ("T3", "S3"):
            if topo == "T3":
                sc, edge_g = init_flat_t3_connection(3, mul, trip[0], trip[1], trip[2])
                exp_val = phi_expected
            else:
                sc = init_s3()
                edge_g = {ek: 0 for ek in sc.edge_to_tets.keys()}
                exp_val = 0

            def get_g(u: int, v: int) -> int:
                return edge_g[(u, v)] if u < v else inv[edge_g[(v, u)]]

            def set_g(u: int, v: int, val: int) -> None:
                if u < v:
                    edge_g[(u, v)] = val
                else:
                    edge_g[(v, u)] = inv[val]

            lcg = (88100 + n) & 0x7FFFFFFF
            nonflat_sum = count_nonflat_3d_faces(sc, edge_g, mul, inv)
            init_sum = eval_3cocycle_sum(sc, edge_g, inv, om3)
            mismatches = 1 if init_sum != exp_val else 0
            m14 = m23 = m32 = 0

            for step in range(1, 151):
                mod = step % 3
                if mod == 1:
                    # 1-4 subdivision with random gauge h on (a -> w)
                    live = sc.live_tids()
                    tid = live[(step * 2654435761) % len(live)]
                    a, b, c, d = sc.tets[tid]
                    lcg = (1103515245 * lcg + 12345) & 0x7FFFFFFF
                    h_g = lcg % n
                    w = sc.subdiv_14(tid)
                    # Flatness: g(a->w) = h_g, so g(b->w) = g(b->a)*h_g, etc.
                    set_g(a, w, h_g)
                    set_g(b, w, mul[get_g(b, a)][h_g])
                    set_g(c, w, mul[get_g(c, a)][h_g])
                    set_g(d, w, mul[get_g(d, a)][h_g])
                    m14 += 1
                elif mod == 2:
                    fkeys = sorted(sc.face_to_tets.keys())
                    nf = len(fkeys)
                    start = (step * 2654435761) % nf
                    for off in range(nf):
                        fk = fkeys[(start + off) % nf]
                        ok, tup = sc.check_23(fk)
                        if ok:
                            p, q, x, y, z = tup
                            gpq = mul[get_g(p, x)][get_g(x, q)]
                            sc.apply_23(fk, p, q, x, y, z)
                            set_g(p, q, gpq)
                            m23 += 1
                            break
                else:
                    deg3 = sorted(ek for ek, s in sc.edge_to_tets.items() if len(s) == 3)
                    if deg3:
                        start = (step * 2654435761) % len(deg3)
                        for off in range(len(deg3)):
                            ek = deg3[(start + off) % len(deg3)]
                            ok, tup = sc.check_32(ek)
                            if ok:
                                sc.apply_32(ek, *tup)
                                del edge_g[ek]
                                m32 += 1
                                break

                if step in (15, 50, 100, 150):
                    nonflat_sum += count_nonflat_3d_faces(sc, edge_g, mul, inv)
                    cur_sum = eval_3cocycle_sum(sc, edge_g, inv, om3)
                    if cur_sum != exp_val:
                        mismatches += 1

            topo_res[topo] = {
                "expected_dw3": exp_val,
                "init_sum": init_sum,
                "moves_14_23_32": [m14, m23, m32],
                "final_T": len(sc.tets),
                "nonflat_checked_sum": nonflat_sum,
                "dw3_mismatches": mismatches,
            }
        out[name] = topo_res
        print(
            f"  3B {name:5s}: T3(exp={topo_res['T3']['expected_dw3']}, mis={topo_res['T3']['dw3_mismatches']}, "
            f"nf={topo_res['T3']['nonflat_checked_sum']}, m={topo_res['T3']['moves_14_23_32']}) | "
            f"S3(mis={topo_res['S3']['dw3_mismatches']}, nf={topo_res['S3']['nonflat_checked_sum']})"
        )
    return out


def main() -> None:
    t0 = time.perf_counter()
    groups = build_13_groups()
    gmap = {nm: mul for nm, mul in groups}
    print("=== PROBE 3A: ALL 13 NON-TRIVIAL GROUPS (2 <= |G| <= 8) H^3(G, F_2) & DW_T3 ===")
    recs: Dict[str, Dict[str, int]] = {}
    om3_map: Dict[str, List[List[List[int]]]] = {}
    for nm, mul in groups:
        rec, om3 = analyze_h3_dw3(mul)
        recs[nm] = rec
        om3_map[nm] = om3
        print(
            f"  {nm:6s} |G|={rec['order']} H3={rec['dim_H3_F2']:2d} "
            f"T3_bun={rec['flat_T3_bundles']:4d} DW_T3={rec['dim_DW_T3_F2']:2d} act={rec['canonical_dw3_active_bundles']:3d}"
        )

    print("=== PROBE 3B: DIRECT 1-4, 2-3, 3-2 PACHNER 3-COCYCLE INVARIANCE ===")
    p3b = run_part3b_pachner_3d(gmap, om3_map)

    elapsed_ms = int((time.perf_counter() - t0) * 1000)
    out = {
        "part_3a_h3_dw3_13_groups": recs,
        "part_3b_3d_pachner_invariance": p3b,
        "total_elapsed_ms": elapsed_ms,
    }
    OUT_PATH.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"ELAPSED_MS: {elapsed_ms}")


if __name__ == "__main__":
    main()
