#!/usr/bin/env python3
"""QHC-6 Phase-2 Disjoint-Algorithm Zero-Trust Countercheck (100% Leaf Coverage).

Zero shared imports with producer. Zero AST float/complex/lambda/Div/BoolOp-bool.
Zero hardcoded expected results: independently reconstructs 100% of every key and leaf
in phase2_qhc6_out.json using disjoint representations and algorithms:
  1. List-compacted 3D simplicial complex with frozenset face incidence (NO next_tid dict!).
  2. Triangle-edge-slot 2D complex (NO alpha/phi dart arrays!) with canonical slot-0 rotation.
  3. Generator-closure permutation / 4x4 integer matrix Q_8 group builders + sparse-set GF(2)
     elimination (NO integer bitmask elimination!).
  4. Recursive diff_json_trees verifying 100% of every key and leaf.
"""

import ast
import itertools
import json
import pathlib
import sys
from collections import deque
from typing import Dict, FrozenSet, List, Set, Tuple

SCRIPT_PATH = pathlib.Path(__file__).resolve()
PROD_JSON = SCRIPT_PATH.parent.joinpath("phase2_qhc6_out.json")


def check_ast_hygiene(path: pathlib.Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal forbidden")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("float", "complex"):
            raise AssertionError("Float/complex cast forbidden")
        if isinstance(node, ast.Lambda):
            raise AssertionError("Lambda forbidden")
        if isinstance(node, ast.Div):
            raise AssertionError("True division / forbidden")
        if isinstance(node, ast.BoolOp) and any(
            isinstance(v, ast.Constant) and isinstance(v.value, bool) for v in node.values
        ):
            raise AssertionError("BoolOp with literal bool forbidden")


# ---------------------------------------------------------------------------
# Disjoint 3D Simplicial Complex (List-Compacted + Frozenset Face Incidence)
# ---------------------------------------------------------------------------

def boundary_faces(t: Tuple[int, int, int, int]) -> Tuple[Tuple[int, int, int], ...]:
    a, b, c, d = t
    return ((b, c, d), (a, d, c), (a, b, d), (a, c, b))


class Disjoint3D:
    def __init__(self, tets: List[Tuple[int, int, int, int]], n_verts: int) -> None:
        self.n_verts = n_verts
        # Maintain exact insertion-order list of live tets (no tid dict)
        self.tets: List[Tuple[int, int, int, int]] = []
        self.f_inc: Dict[FrozenSet[int], List[Tuple[int, int, int, int]]] = {}
        self.e_deg: Dict[Tuple[int, int], int] = {}
        self.e_tets: Dict[Tuple[int, int], List[Tuple[int, int, int, int]]] = {}
        for t in tets:
            self.push_tet(t)

    def push_tet(self, t: Tuple[int, int, int, int]) -> None:
        self.tets.append(t)
        a, b, c, d = t
        for f in boundary_faces(t):
            self.f_inc.setdefault(frozenset(f), []).append(t)
        for u, v in ((a, b), (a, c), (a, d), (b, c), (b, d), (c, d)):
            ek = (u, v) if u < v else (v, u)
            self.e_deg[ek] = self.e_deg.get(ek, 0) + 1
            self.e_tets.setdefault(ek, []).append(t)

    def pop_tet(self, t: Tuple[int, int, int, int]) -> None:
        self.tets.remove(t)
        a, b, c, d = t
        for f in boundary_faces(t):
            fs = frozenset(f)
            lst = self.f_inc[fs]
            lst.remove(t)
            if not lst:
                del self.f_inc[fs]
        for u, v in ((a, b), (a, c), (a, d), (b, c), (b, d), (c, d)):
            ek = (u, v) if u < v else (v, u)
            self.e_deg[ek] -= 1
            self.e_tets[ek].remove(t)
            if self.e_deg[ek] == 0:
                del self.e_deg[ek]
                del self.e_tets[ek]

    def subdiv_14_idx(self, idx: int) -> int:
        t = self.tets[idx]
        a, b, c, d = t
        w = self.n_verts
        self.n_verts += 1
        self.pop_tet(t)
        self.push_tet((w, b, c, d))
        self.push_tet((a, w, c, d))
        self.push_tet((a, b, w, d))
        self.push_tet((a, b, c, w))
        return w

    def check_23_fk(self, fk: Tuple[int, int, int]) -> Tuple[int, Tuple[int, int, int, int, int]]:
        fs = frozenset(fk)
        lst = self.f_inc.get(fs)
        if not lst or len(lst) != 2:
            return 0, (0, 0, 0, 0, 0)
        t1, t2 = lst[0], lst[1]
        a1, b1, c1, d1 = t1
        p, x, y, z = 0, 0, 0, 0
        for ap, ff in ((a1, (b1, c1, d1)), (b1, (a1, d1, c1)), (c1, (a1, b1, d1)), (d1, (a1, c1, b1))):
            if frozenset(ff) == fs:
                p, x, y, z = ap, ff[0], ff[1], ff[2]
                break
        q = next(v for v in t2 if v not in fs)
        if p == q:
            return 0, (0, 0, 0, 0, 0)
        ek = (p, q) if p < q else (q, p)
        if ek in self.e_deg:
            return 0, (0, 0, 0, 0, 0)
        return 1, (p, q, x, y, z)

    def de_23(self, p: int, q: int, x: int, y: int, z: int, ds: int) -> int:
        de = (3 - ds) ** 2
        for u, v in ((x, y), (y, z), (z, x)):
            d = self.e_deg[(u, v) if u < v else (v, u)]
            de += (d - 1 - ds) ** 2 - (d - ds) ** 2
        for u, v in ((p, x), (p, y), (p, z), (q, x), (q, y), (q, z)):
            d = self.e_deg[(u, v) if u < v else (v, u)]
            de += (d + 1 - ds) ** 2 - (d - ds) ** 2
        return de

    def apply_23_fk(self, fk: Tuple[int, int, int], p: int, q: int, x: int, y: int, z: int) -> None:
        t1, t2 = list(self.f_inc[frozenset(fk)])
        self.pop_tet(t1)
        self.pop_tet(t2)
        self.push_tet((p, q, x, y))
        self.push_tet((p, q, y, z))
        self.push_tet((p, q, z, x))

    def check_32_ek(self, ek: Tuple[int, int]) -> Tuple[int, Tuple[int, int, int, int, int]]:
        if self.e_deg.get(ek, 0) != 3:
            return 0, (0, 0, 0, 0, 0)
        p, q = ek
        arcs: Dict[int, int] = {}
        for t in self.e_tets[ek]:
            oth = [v for v in t if v != p and v != q]
            if len(oth) != 2:
                return 0, (0, 0, 0, 0, 0)
            u, v = oth[0], oth[1]
            pos = {val: i for i, val in enumerate(t)}
            perm = [pos[val] for val in (p, q, u, v)]
            inv_c = sum(1 for i in range(4) for j in range(i + 1, 4) if perm[i] > perm[j])
            if inv_c % 2 == 1:
                u, v = v, u
            if u in arcs:
                return 0, (0, 0, 0, 0, 0)
            arcs[u] = v
        if len(arcs) != 3:
            return 0, (0, 0, 0, 0, 0)
        x = min(arcs.keys())
        y = arcs[x]
        z = arcs.get(y, -1)
        if z == -1 or arcs.get(z, -1) != x or len({x, y, z}) != 3:
            return 0, (0, 0, 0, 0, 0)
        if frozenset((x, y, z)) in self.f_inc:
            return 0, (0, 0, 0, 0, 0)
        return 1, (p, q, x, y, z)

    def de_32(self, p: int, q: int, x: int, y: int, z: int, ds: int) -> int:
        de = -((3 - ds) ** 2)
        for u, v in ((x, y), (y, z), (z, x)):
            d = self.e_deg[(u, v) if u < v else (v, u)]
            de += (d + 1 - ds) ** 2 - (d - ds) ** 2
        for u, v in ((p, x), (p, y), (p, z), (q, x), (q, y), (q, z)):
            d = self.e_deg[(u, v) if u < v else (v, u)]
            de += (d - 1 - ds) ** 2 - (d - ds) ** 2
        return de

    def apply_32_ek(self, ek: Tuple[int, int], p: int, q: int, x: int, y: int, z: int) -> None:
        for t in list(self.e_tets[ek]):
            self.pop_tet(t)
        self.push_tet((p, x, y, z))
        self.push_tet((q, x, z, y))

    def eval_t1(self) -> Dict[str, object]:
        vc = self.n_verts
        ec = len(self.e_deg)
        fc = len(self.f_inc)
        tc = len(self.tets)
        chi = vc - ec + fc - tc
        edegs = list(self.e_deg.values())
        e5 = sum((d - 5) ** 2 for d in edegs)
        e6 = sum((d - 6) ** 2 for d in edegs)

        adj_s: List[Set[int]] = [set() for _ in range(vc)]
        for u, v in self.e_deg.keys():
            adj_s[u].add(v)
            adj_s[v].add(u)
        adj = [sorted(s) for s in adj_s]
        sum_b = [0] * 8
        for src in range(vc):
            dist = [-1] * vc
            dist[src] = 0
            q = deque([src])
            cnts = [0] * 9
            cnts[0] = 1
            while q:
                u = q.popleft()
                du = dist[u]
                if du >= 8:
                    continue
                for w in adj[u]:
                    if dist[w] == -1:
                        dist[w] = du + 1
                        cnts[du + 1] += 1
                        q.append(w)
            acc = cnts[0]
            for r in range(1, 9):
                acc += cnts[r]
                sum_b[r - 1] += acc

        t2i = {t: i for i, t in enumerate(self.tets)}
        dnbrs = []
        for t in self.tets:
            nb = []
            for f in boundary_faces(t):
                pair = self.f_inc[frozenset(f)]
                nb.append(t2i[pair[1] if pair[0] == t else pair[0]])
            dnbrs.append((nb[0], nb[1], nb[2], nb[3]))

        samples = [(i * tc) // 64 for i in range(64)]
        r_sum = [0] * 32
        for st in samples:
            w = {st: 1}
            for sig in range(1, 33):
                nw: Dict[int, int] = {}
                for f, val in w.items():
                    nw[f] = nw.get(f, 0) + 4 * val
                    n0, n1, n2, n3 = dnbrs[f]
                    nw[n0] = nw.get(n0, 0) + val
                    nw[n1] = nw.get(n1, 0) + val
                    nw[n2] = nw.get(n2, 0) + val
                    nw[n3] = nw.get(n3, 0) + val
                w = nw
                r_sum[sig - 1] += w.get(st, 0)

        r4, r8, r16, r32 = r_sum[3], r_sum[7], r_sum[15], r_sum[31]
        lhs20 = ((8 ** 16) * r16) ** 20
        rhs20 = r32 ** 20
        return {
            "V": vc,
            "E": ec,
            "F": fc,
            "T": tc,
            "chi": chi,
            "min_edge_deg": min(edegs),
            "max_edge_deg": max(edegs),
            "E_curv_d5": e5,
            "E_curv_d6": e6,
            "sum_balls_r1_to_8": sum_b,
            "R_int_sum_4_8_16_32": [r4, r8, r16, r32],
            "ds_16_32_gt_2p8": 1 if lhs20 > (1 << 28) * rhs20 else 0,
            "ds_16_32_in_2p0_to_2p6": 1 if ((1 << 20) * rhs20 <= lhs20 <= (1 << 26) * rhs20) else 0,
            "ds_16_32_lt_1p8": 1 if lhs20 < (1 << 18) * rhs20 else 0,
        }


def init_s3_d() -> Disjoint3D:
    return Disjoint3D([(1, 2, 3, 4), (0, 3, 2, 4), (0, 1, 3, 4), (0, 2, 1, 4), (0, 1, 2, 3)], 5)


def init_t3_d(side: int) -> Disjoint3D:
    def vid(x: int, y: int, z: int) -> int:
        return ((x % side) * side + (y % side)) * side + (z % side)
    tets = []
    dirs = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    for x in range(side):
        for y in range(side):
            for z in range(side):
                for perm in itertools.permutations((0, 1, 2)):
                    inv_c = sum(1 for i in range(3) for j in range(i + 1, 3) if perm[i] > perm[j])
                    cx, cy, cz = x, y, z
                    pts = [vid(cx, cy, cz)]
                    for ax in perm:
                        dx, dy, dz = dirs[ax]
                        cx, cy, cz = cx + dx, cy + dy, cz + dz
                        pts.append(vid(cx, cy, cz))
                    if inv_c % 2 == 1:
                        pts[2], pts[3] = pts[3], pts[2]
                    tets.append((pts[0], pts[1], pts[2], pts[3]))
    return Disjoint3D(tets, side ** 3)


def reconstruct_t1() -> Dict[str, object]:
    out: Dict[str, object] = {}
    out["Flat_T3_Control"] = init_t3_d(6).eval_t1()

    sc_3a = init_s3_d()
    m23 = 0
    for step in range(1, 751):
        if step % 3 != 0:
            sc_3a.subdiv_14_idx((step * 2654435761) % len(sc_3a.tets))
        else:
            fks = sorted(tuple(sorted(fs)) for fs in sc_3a.f_inc.keys())
            nf = len(fks)
            st = (step * 2654435761) % nf
            for off in range(nf):
                fk = fks[(st + off) % nf]
                ok, tup = sc_3a.check_23_fk(fk)
                if ok:
                    sc_3a.apply_23_fk(fk, *tup)
                    m23 += 1
                    break
    r3a = sc_3a.eval_t1()
    r3a["moves_23_applied"] = m23
    out["3A_Unconstrained_S3"] = r3a

    sc_3b = init_s3_d()
    for step in range(1, 501):
        sc_3b.subdiv_14_idx((step * 2654435761) % len(sc_3b.tets))
    out["3B_Apollonian_14_S3"] = sc_3b.eval_t1()

    for ds in (5, 6):
        sc_c = init_s3_d()
        t23 = t32 = 0
        for step in range(1, 501):
            sc_c.subdiv_14_idx((step * 2654435761) % len(sc_c.tets))
            while True:
                mv = False
                for ek in sorted(k for k, d in sc_c.e_deg.items() if d == 3):
                    ok, tup = sc_c.check_32_ek(ek)
                    if ok and sc_c.de_32(*tup, ds) < 0:
                        sc_c.apply_32_ek(ek, *tup)
                        t32 += 1
                        mv = True
                for fk in sorted(tuple(sorted(fs)) for fs in sc_c.f_inc.keys()):
                    ok, tup = sc_c.check_23_fk(fk)
                    if ok and sc_c.de_23(*tup, ds) < 0:
                        sc_c.apply_23_fk(fk, *tup)
                        t23 += 1
                        mv = True
                if not mv:
                    break
        rc = sc_c.eval_t1()
        rc["moves_23_applied"] = t23
        rc["moves_32_applied"] = t32
        out[f"3C_CurvSmooth_d{ds}_S3"] = rc
    return out


# ---------------------------------------------------------------------------
# Disjoint 2D Triangle-Edge-Slot Engine (NO alpha/phi arrays!) for Theorem 2
# ---------------------------------------------------------------------------

class SlotCoupled2D:
    def __init__(self, init_defects: Dict[int, int]) -> None:
        faces = [
            (0, 1, 3), (1, 2, 4), (2, 3, 5), (3, 4, 6), (4, 5, 0), (5, 6, 1), (6, 0, 2),
            (0, 3, 2), (1, 4, 3), (2, 5, 4), (3, 6, 5), (4, 0, 6), (5, 1, 0), (6, 2, 1),
        ]
        self.n_verts = 7
        self.deg = [0] * 7
        self.verts = [[a, b, c] for (a, b, c) in faces]
        self.nbr = [[(-1, -1), (-1, -1), (-1, -1)] for _ in faces]
        self.h_face = [init_defects.get(fi, 0) for fi in range(len(faces))]
        ed: Dict[Tuple[int, int], Tuple[int, int]] = {}
        for fi, (a, b, c) in enumerate(faces):
            self.deg[a] += 1
            self.deg[b] += 1
            self.deg[c] += 1
            ed[(a, b)], ed[(b, c)], ed[(c, a)] = (fi, 0), (fi, 1), (fi, 2)
        for (u, v), (f1, s1) in ed.items():
            self.nbr[f1][s1] = ed[(v, u)]
        self.edge_slots: List[Tuple[int, int]] = []
        self.slot_to_e: Dict[Tuple[int, int], int] = {}
        for fi in range(len(faces)):
            for s in range(3):
                nf, ns = self.nbr[fi][s]
                if (fi, s) < (nf, ns):
                    ei = len(self.edge_slots)
                    self.edge_slots.append((fi, s))
                    self.slot_to_e[(fi, s)] = ei

    def flat_ok(self, ei: int) -> bool:
        f1, s1 = self.edge_slots[ei]
        f2 = self.nbr[f1][s1][0]
        return f1 != f2 and self.h_face[f1] == 0 and self.h_face[f2] == 0

    def de(self, ei: int) -> int:
        f1, s1 = self.edge_slots[ei]
        f2, s2 = self.nbr[f1][s1]
        u, v, w1 = self.verts[f1][s1], self.verts[f1][(s1 + 1) % 3], self.verts[f1][(s1 + 2) % 3]
        w2 = self.verts[f2][(s2 + 2) % 3]
        dd: Dict[int, int] = {}
        for x, dv in ((u, -1), (v, -1), (w1, 1), (w2, 1)):
            dd[x] = dd.get(x, 0) + dv
        return sum(((self.deg[x] + dv - 6) ** 2 - (self.deg[x] - 6) ** 2) for x, dv in dd.items() if dv != 0)

    def flip_slot(self, ei: int) -> None:
        f1, s1 = self.edge_slots[ei]
        f2, s2 = self.nbr[f1][s1]
        sa, sb = (s1 + 1) % 3, (s1 + 2) % 3
        sc_s, sf = (s2 + 1) % 3, (s2 + 2) % 3
        u, v, w1, w2 = self.verts[f1][s1], self.verts[f1][sa], self.verts[f1][sb], self.verts[f2][sf]
        na, nb, nc, nf_nb = self.nbr[f1][sa], self.nbr[f1][sb], self.nbr[f2][sc_s], self.nbr[f2][sf]
        self.deg[u] -= 1
        self.deg[v] -= 1
        self.deg[w1] += 1
        self.deg[w2] += 1
        moved = {
            (f1, s1): (f1, 0), (f2, s2): (f2, 0),
            (f1, sa): (f1, 2), (f1, sb): (f2, 1),
            (f2, sc_s): (f2, 2), (f2, sf): (f1, 1),
        }
        self.verts[f1] = [w1, w2, v]
        self.verts[f2] = [w2, w1, u]
        for dst, part in (((f1, 1), moved.get(nf_nb, nf_nb)), ((f1, 2), moved.get(na, na)), ((f2, 1), moved.get(nb, nb)), ((f2, 2), moved.get(nc, nc))):
            self.nbr[dst[0]][dst[1]] = part
            self.nbr[part[0]][part[1]] = dst
        self.nbr[f1][0] = (f2, 0)
        self.nbr[f2][0] = (f1, 0)
        hits = [(self.slot_to_e.pop(old_sl), new_sl) for old_sl, new_sl in moved.items() if old_sl in self.slot_to_e]
        for idx, new_sl in hits:
            self.edge_slots[idx] = new_sl
            self.slot_to_e[new_sl] = idx

    def subdiv_13(self, fi: int) -> None:
        v0, v1, v2 = self.verts[fi]
        n0, n1, n2 = self.nbr[fi]
        vn = self.n_verts
        self.n_verts += 1
        self.deg.append(3)
        self.deg[v0] += 1
        self.deg[v1] += 1
        self.deg[v2] += 1
        f0 = fi
        f1 = len(self.verts)
        f2 = f1 + 1
        self.verts.append([v1, v2, vn])
        self.verts.append([v2, v0, vn])
        self.verts[f0] = [v0, v1, vn]
        moved = {(f0, 1): (f1, 0), (f0, 2): (f2, 0)}
        self.nbr.extend([[(-1, -1), (-1, -1), (-1, -1)], [(-1, -1), (-1, -1), (-1, -1)]])
        for dst, p in (((f0, 0), moved.get(n0, n0)), ((f1, 0), moved.get(n1, n1)), ((f2, 0), moved.get(n2, n2))):
            self.nbr[dst[0]][dst[1]] = p
            self.nbr[p[0]][p[1]] = dst
        self.nbr[f0][1], self.nbr[f1][2] = (f1, 2), (f0, 1)
        self.nbr[f1][1], self.nbr[f2][2] = (f2, 2), (f1, 1)
        self.nbr[f2][1], self.nbr[f0][2] = (f0, 2), (f2, 1)
        hits = [(self.slot_to_e.pop(old_sl), new_sl) for old_sl, new_sl in moved.items() if old_sl in self.slot_to_e]
        for idx, new_sl in hits:
            self.edge_slots[idx] = new_sl
            self.slot_to_e[new_sl] = idx
        base = len(self.edge_slots)
        self.edge_slots.extend([(f0, 1), (f1, 1), (f2, 1)])
        self.slot_to_e[(f0, 1)], self.slot_to_e[(f1, 1)], self.slot_to_e[(f2, 1)] = base, base + 1, base + 2
        self.h_face.extend([0, 0])

    def run_and_measure(self, probe_faces: List[int]) -> Dict[str, object]:
        flips = 0
        for step in range(1, 1001):
            self.subdiv_13((step * 2654435761) % len(self.verts))
            ne = len(self.edge_slots)
            while True:
                mv = False
                for i in range(ne):
                    if self.flat_ok(i) and self.de(i) < 0:
                        self.flip_slot(i)
                        flips += 1
                        mv = True
                if not mv:
                    break
        vc, fc, ec = self.n_verts, len(self.verts), len(self.edge_slots)
        chi = vc - ec + fc
        e_curv = sum((d - 6) ** 2 for d in self.deg)
        pinned = sum(1 for h in self.h_face if h != 0)
        adj_s: List[Set[int]] = [set() for _ in range(vc)]
        for vs in self.verts:
            for s in range(3):
                u, v = vs[s], vs[(s + 1) % 3]
                if u != v:
                    adj_s[u].add(v)
                    adj_s[v].add(u)
        adj = [sorted(s) for s in adj_s]
        seeds: Set[int] = set()
        for pf in probe_faces:
            seeds.update(self.verts[pf])
        dist = [-1] * vc
        q = deque()
        for sv in sorted(seeds):
            dist[sv] = 0
            q.append(sv)
        while q:
            u = q.popleft()
            for w in adj[u]:
                if dist[w] == -1:
                    dist[w] = dist[u] + 1
                    q.append(w)
        rings: Dict[str, Dict[str, int]] = {}
        for r in (0, 1, 2, 3):
            vs = [v for v in range(vc) if dist[v] == r]
            rings[f"r{r}"] = {
                "n_verts": len(vs),
                "sum_deg_minus_6": sum(self.deg[v] - 6 for v in vs),
                "sum_sq_curv": sum((self.deg[v] - 6) ** 2 for v in vs),
            }
        bvs = [v for v in range(vc) if dist[v] > 3]
        rings["bulk_gt3"] = {
            "n_verts": len(bvs),
            "sum_deg_minus_6": sum(self.deg[v] - 6 for v in bvs),
            "sum_sq_curv": sum((self.deg[v] - 6) ** 2 for v in bvs),
        }
        nbrs = [(self.nbr[fi][0][0], self.nbr[fi][1][0], self.nbr[fi][2][0]) for fi in range(fc)]

        def wsum(starts: List[int]) -> List[int]:
            rs = [0] * 32
            for sf in starts:
                w = {sf: 1}
                for sig in range(1, 33):
                    nw: Dict[int, int] = {}
                    for f, val in w.items():
                        nw[f] = nw.get(f, 0) + 3 * val
                        n0, n1, n2 = nbrs[f]
                        nw[n0] = nw.get(n0, 0) + val
                        nw[n1] = nw.get(n1, 0) + val
                        nw[n2] = nw.get(n2, 0) + val
                    w = nw
                    rs[sig - 1] += w.get(sf, 0)
            return [rs[3], rs[7], rs[15], rs[31]]

        r_def = wsum(probe_faces)
        r_blk = wsum([(i * fc) // 64 for i in range(64)])
        r0, blk = rings["r0"], rings["bulk_gt3"]
        return {
            "V": vc,
            "chi": chi,
            "pinned_defect_count": pinned,
            "min_deg": min(self.deg),
            "max_deg": max(self.deg),
            "E_curv": e_curv,
            "relax_flips": flips,
            "rings": rings,
            "R_int_defect_4_8_16_32": r_def,
            "R_int_bulk64_4_8_16_32": r_blk,
            "r0_sq_per_v_gt_bulk": 1 if r0["sum_sq_curv"] * blk["n_verts"] > blk["sum_sq_curv"] * r0["n_verts"] else 0,
            "P_def_lt_P_bulk_at_32": 1 if r_def[3] * 64 < r_blk[3] * len(probe_faces) else 0,
        }


# ---------------------------------------------------------------------------
# Disjoint Group Constructors + Sparse-Set GF(2) RREF (NO Bitmasks!) for T2 & T3
# ---------------------------------------------------------------------------

def gen_perm_grp(gens: List[Tuple[int, ...]]) -> List[List[int]]:
    deg = len(gens[0])
    idp = tuple(range(deg))
    elems = {idp}
    q = deque([idp])
    while q:
        cur = q.popleft()
        for g in gens:
            nxt = tuple(cur[g[i]] for i in range(deg))
            if nxt not in elems:
                elems.add(nxt)
                q.append(nxt)
    ordered = [idp] + sorted(e for e in elems if e != idp)
    idx = {p: i for i, p in enumerate(ordered)}
    return [[idx[tuple(p[q[k]] for k in range(deg))] for q in ordered] for p in ordered]


def gen_mat_grp(gens: List[Tuple[Tuple[int, ...], ...]]) -> List[List[int]]:
    d = len(gens[0])
    idm = tuple(tuple(1 if i == j else 0 for j in range(d)) for i in range(d))
    def mm(a, b):
        return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(d)) for j in range(d)) for i in range(d))
    elems = {idm}
    q = deque([idm])
    while q:
        cur = q.popleft()
        for g in gens:
            nxt = mm(cur, g)
            if nxt not in elems:
                elems.add(nxt)
                q.append(nxt)
    ordered = [idm] + sorted(e for e in elems if e != idm)
    idx = {m: i for i, m in enumerate(ordered)}
    return [[idx[mm(a, b)] for b in ordered] for a in ordered]


def inv_t(mul: List[List[int]]) -> List[int]:
    n = len(mul)
    return [next(y for y in range(n) if mul[x][y] == 0) for x in range(n)]


def bcomm(mul: List[List[int]], c: int, d: int) -> int:
    inv = inv_t(mul)
    return mul[c][mul[mul[inv[d]][inv[c]]][d]]


def reconstruct_t2() -> Dict[str, object]:
    z3 = gen_perm_grp([(1, 2, 0)])
    s3 = gen_perm_grp([(1, 2, 0), (1, 0, 2)])
    a4 = gen_perm_grp([(1, 2, 0, 3), (1, 0, 3, 2)])
    z3_r = bcomm(z3, 1, 2)
    s3_c, s3_d = next((c, d) for c in range(1, 6) for d in range(1, 6) if bcomm(s3, c, d) != 0)
    s3_r = bcomm(s3, s3_c, s3_d)
    a4_c, a4_d = next((c, d) for c in range(1, 12) for d in range(1, 12) if bcomm(a4, c, d) != 0)
    a4_r = bcomm(a4, a4_c, a4_d)

    specs = [
        ("Flat_Baseline", {}, [0]),
        ("Abelian_Z3_Recombined", {0: z3_r} if z3_r != 0 else {}, [0]),
        ("NonAbelian_S3_Cheshire", {0: s3_r}, [0]),
        ("NonAbelian_A4_Cheshire", {0: a4_r}, [0]),
        ("Static_Z3_Pinned_Control", {0: 1}, [0]),
        ("Multi_A4_4defects", {0: a4_r, 3: a4_r, 7: a4_r, 11: a4_r}, [0, 3, 7, 11]),
        ("Multi_A4_8defects", {fi: a4_r for fi in (0, 2, 4, 6, 8, 10, 12, 13)}, [0, 2, 4, 6, 8, 10, 12, 13]),
    ]
    scens = {nm: SlotCoupled2D(defs).run_and_measure(pfs) for nm, defs, pfs in specs}
    return {"braided_commutators": {"Z_3": z3_r, "S_3": s3_r, "A_4": a4_r}, "scenarios": scens}


def sparse_gf2_rank(rows: List[Set[int]]) -> int:
    piv: Dict[int, Set[int]] = {}
    for r in rows:
        cur = set(r)
        while cur:
            c = min(cur)
            if c in piv:
                cur ^= piv[c]
            else:
                piv[c] = cur
                break
    return len(piv)


def reconstruct_t3() -> Dict[str, object]:
    def cyc(n: int) -> List[List[int]]:
        return gen_perm_grp([tuple((i + 1) % n for i in range(n))])

    def dih(m: int) -> List[List[int]]:
        return gen_perm_grp([tuple((i + 1) % m for i in range(m)), tuple((-i) % m for i in range(m))])

    def dprod(m1: List[List[int]], m2: List[List[int]]) -> List[List[int]]:
        n1, n2 = len(m1), len(m2)
        return [[m1[i // n2][j // n2] * n2 + m2[i % n2][j % n2] for j in range(n1 * n2)] for i in range(n1 * n2)]

    q8 = gen_mat_grp([
        ((0, -1, 0, 0), (1, 0, 0, 0), (0, 0, 0, -1), (0, 0, 1, 0)),
        ((0, 0, -1, 0), (0, 0, 0, 1), (1, 0, 0, 0), (0, -1, 0, 0)),
    ])
    z2, z3, z4 = cyc(2), cyc(3), cyc(4)
    v4 = dprod(z2, z2)
    groups = [
        ("Z_2", z2), ("Z_3", z3), ("Z_4", z4), ("V_4", v4),
        ("Z_5", cyc(5)), ("Z_6", cyc(6)), ("S_3", dih(3)),
        ("Z_7", cyc(7)), ("Z_8", cyc(8)),
        ("C4xC2", dprod(z4, z2)), ("C2^3", dprod(v4, z2)),
        ("D_4", dih(4)), ("Q_8", q8),
    ]
    by_o: Dict[int, int] = {}
    for _, mul in groups:
        by_o[len(mul)] = by_o.get(len(mul), 0) + 1
    oeis = [1] + [by_o.get(n, 0) for n in range(2, 9)]

    s3_p = list(itertools.permutations((0, 1, 2)))
    gtable: Dict[str, Dict[str, int]] = {}
    om3_map: Dict[str, List[List[List[int]]]] = {}
    gmap = {nm: mul for nm, mul in groups}
    h3_pos = 0
    dw3_pos: List[str] = []

    for nm, mul in groups:
        n = len(mul)
        inv = inv_t(mul)
        m = n - 1
        nv = m * m * m

        def vidx(x: int, y: int, z: int) -> int:
            return -1 if (x == 0 or y == 0 or z == 0) else ((x - 1) * m + (y - 1)) * m + (z - 1)

        # Sparse-set GF(2) RREF (ZERO bitmasks!)
        piv_m: Dict[int, Set[int]] = {}
        for x in range(1, n):
            for y in range(1, n):
                xy = mul[x][y]
                for z in range(1, n):
                    yz = mul[y][z]
                    i_xyz = vidx(x, y, z)
                    for w in range(1, n):
                        rs: Set[int] = {i_xyz}
                        for idx in (vidx(y, z, w), vidx(xy, z, w), vidx(x, yz, w), vidx(x, y, mul[z][w])):
                            if idx >= 0:
                                if idx in rs:
                                    rs.remove(idx)
                                else:
                                    rs.add(idx)
                        while rs:
                            c = min(rs)
                            if c in piv_m:
                                rs ^= piv_m[c]
                            else:
                                piv_m[c] = rs
                                break
        pivs = sorted(piv_m.keys())
        for p in reversed(pivs):
            pr = piv_m[p]
            for q in pivs:
                if q < p and p in piv_m[q]:
                    piv_m[q] ^= pr
        pset = set(pivs)
        z3_b: List[Set[int]] = []
        for fv in range(nv):
            if fv not in pset:
                vec: Set[int] = {fv}
                for pc in pivs:
                    if fv in piv_m[pc]:
                        vec.add(pc)
                z3_b.append(vec)

        b3_rows: List[Set[int]] = []
        for a in range(1, n):
            for b in range(1, n):
                rs = set()
                for x in range(1, n):
                    for y in range(1, n):
                        xy = mul[x][y]
                        fxy = 1 if (x == a and y == b) else 0
                        for z in range(1, n):
                            val = (
                                (1 if (y == a and z == b) else 0)
                                ^ (1 if (xy == a and z == b) else 0)
                                ^ (1 if (x == a and mul[y][z] == b) else 0)
                                ^ fxy
                            )
                            if val:
                                rs.add(vidx(x, y, z))
                if rs:
                    b3_rows.append(rs)
        dim_b3 = sparse_gf2_rank(b3_rows)
        dim_z3 = len(z3_b)
        dim_h3 = dim_z3 - dim_b3

        ct = [
            (a, b, c)
            for a in range(n) for b in range(n) for c in range(n)
            if mul[a][b] == mul[b][a] and mul[b][c] == mul[c][b] and mul[a][c] == mul[c][a]
        ]
        vt: Set[Tuple[int, int, int]] = set()
        reps: List[Tuple[int, int, int]] = []
        for tr in ct:
            if tr not in vt:
                a, b, c = tr
                vt |= {(mul[mul[g][a]][inv[g]], mul[mul[g][b]][inv[g]], mul[mul[g][c]][inv[g]]) for g in range(n)}
                reps.append(tr)

        dw_rows: List[Set[int]] = []
        chosen: Set[int] = set()
        act_b = 0
        for w in z3_b:
            ev: Set[int] = set()
            for bi, tr in enumerate(reps):
                val = 0
                for p in s3_p:
                    idx = vidx(tr[p[0]], tr[p[1]], tr[p[2]])
                    if idx >= 0 and idx in w:
                        val ^= 1
                if val:
                    ev.add(bi)
            if ev:
                dw_rows.append(ev)
                if not chosen:
                    chosen = w
                    act_b = len(ev)
        dim_dw3 = sparse_gf2_rank(dw_rows)
        if not chosen and dim_h3 > 0:
            for w in z3_b:
                if sparse_gf2_rank(b3_rows + [w]) > dim_b3:
                    chosen = w
                    break

        om3 = [[[0] * n for _ in range(n)] for _ in range(n)]
        for x in range(1, n):
            for y in range(1, n):
                for z in range(1, n):
                    if vidx(x, y, z) in chosen:
                        om3[x][y][z] = 1
        om3_map[nm] = om3
        if dim_h3 > 0:
            h3_pos += 1
        if dim_dw3 > 0:
            dw3_pos.append(nm)
        gtable[nm] = {
            "order": n,
            "dim_Z3_F2": dim_z3,
            "dim_B3_F2": dim_b3,
            "dim_H3_F2": dim_h3,
            "commuting_triples": len(ct),
            "flat_T3_bundles": len(reps),
            "dim_DW_T3_F2": dim_dw3,
            "canonical_dw3_active_bundles": act_b,
        }

    # Part 3B on Disjoint3D
    p3b: Dict[str, object] = {}
    for nm in ("Z_2", "V_4", "S_3", "D_4", "Q_8", "C2^3"):
        mul = gmap[nm]
        inv = inv_t(mul)
        om3 = om3_map[nm]
        n = len(mul)
        trip = (0, 0, 0)
        phi_exp = 0
        for a in range(1, n):
            for b in range(1, n):
                if mul[a][b] != mul[b][a]:
                    continue
                for c in range(1, n):
                    if mul[a][c] == mul[c][a] and mul[b][c] == mul[c][b]:
                        tc = (a, b, c)
                        val = 0
                        for p in s3_p:
                            val ^= om3[tc[p[0]]][tc[p[1]]][tc[p[2]]]
                        if val == 1:
                            trip = tc
                            phi_exp = 1
                            break
                        elif trip == (0, 0, 0):
                            trip = tc
                if phi_exp == 1:
                    break
            if phi_exp == 1:
                break

        tres: Dict[str, object] = {}
        for topo in ("T3", "S3"):
            if topo == "T3":
                sc = init_t3_d(3)
                eg: Dict[Tuple[int, int], int] = {}
                for u, v in sc.e_deg.keys():
                    x1, y1, z1 = u // 9, (u // 3) % 3, u % 3
                    x2, y2, z2 = v // 9, (v // 3) % 3, v % 3
                    wx = 1 if (x1 == 2 and x2 == 0) else (-1 if (x1 == 0 and x2 == 2) else 0)
                    wy = 1 if (y1 == 2 and y2 == 0) else (-1 if (y1 == 0 and y2 == 2) else 0)
                    wz = 1 if (z1 == 2 and z2 == 0) else (-1 if (z1 == 0 and z2 == 2) else 0)
                    val = 0
                    if wx == 1:
                        val = mul[val][trip[0]]
                    elif wx == -1:
                        val = mul[val][inv[trip[0]]]
                    if wy == 1:
                        val = mul[val][trip[1]]
                    elif wy == -1:
                        val = mul[val][inv[trip[1]]]
                    if wz == 1:
                        val = mul[val][trip[2]]
                    elif wz == -1:
                        val = mul[val][inv[trip[2]]]
                    eg[(u, v)] = val
                exp_v = phi_exp
            else:
                sc = init_s3_d()
                eg = {ek: 0 for ek in sc.e_deg.keys()}
                exp_v = 0

            def gg(u: int, v: int) -> int:
                return eg[(u, v)] if u < v else inv[eg[(v, u)]]

            def sg(u: int, v: int, val: int) -> None:
                if u < v:
                    eg[(u, v)] = val
                else:
                    eg[(v, u)] = inv[val]

            def eval_om() -> int:
                tot = 0
                for t in sc.tets:
                    v0, v1, v2, v3 = sorted(t)
                    tot ^= om3[gg(v0, v1)][gg(v1, v2)][gg(v2, v3)]
                return tot

            def cnt_nf() -> int:
                bad = 0
                for fs in sc.f_inc.keys():
                    v0, v1, v2 = sorted(fs)
                    if mul[gg(v0, v1)][gg(v1, v2)] != gg(v0, v2):
                        bad += 1
                return bad

            lcg = (88100 + n) & 0x7FFFFFFF
            nf_s = cnt_nf()
            init_s = eval_om()
            mis = 1 if init_s != exp_v else 0
            m14 = m23 = m32 = 0
            for step in range(1, 151):
                mod = step % 3
                if mod == 1:
                    idx = (step * 2654435761) % len(sc.tets)
                    a, b, c, d = sc.tets[idx]
                    lcg = (1103515245 * lcg + 12345) & 0x7FFFFFFF
                    hg = lcg % n
                    w = sc.subdiv_14_idx(idx)
                    sg(a, w, hg)
                    sg(b, w, mul[gg(b, a)][hg])
                    sg(c, w, mul[gg(c, a)][hg])
                    sg(d, w, mul[gg(d, a)][hg])
                    m14 += 1
                elif mod == 2:
                    fks = sorted(tuple(sorted(fs)) for fs in sc.f_inc.keys())
                    nf = len(fks)
                    st = (step * 2654435761) % nf
                    for off in range(nf):
                        fk = fks[(st + off) % nf]
                        ok, tup = sc.check_23_fk(fk)
                        if ok:
                            p, q, x, y, z = tup
                            gpq = mul[gg(p, x)][gg(x, q)]
                            sc.apply_23_fk(fk, p, q, x, y, z)
                            sg(p, q, gpq)
                            m23 += 1
                            break
                else:
                    d3 = sorted(k for k, d in sc.e_deg.items() if d == 3)
                    if d3:
                        st = (step * 2654435761) % len(d3)
                        for off in range(len(d3)):
                            ek = d3[(st + off) % len(d3)]
                            ok, tup = sc.check_32_ek(ek)
                            if ok:
                                sc.apply_32_ek(ek, *tup)
                                del eg[ek]
                                m32 += 1
                                break
                if step in (15, 50, 100, 150):
                    nf_s += cnt_nf()
                    if eval_om() != exp_v:
                        mis += 1
            tres[topo] = {
                "expected_dw3": exp_v,
                "init_sum": init_s,
                "moves_14_23_32": [m14, m23, m32],
                "final_T": len(sc.tets),
                "nonflat_checked_sum": nf_s,
                "dw3_mismatches": mis,
            }
        p3b[nm] = tres

    return {
        "oeis_A000001_1_to_8": oeis,
        "groups_13": gtable,
        "h3_positive_count": h3_pos,
        "dw3_positive_groups": dw3_pos,
        "pachner_3d_invariance": p3b,
    }


def diff_json_trees(a: object, b: object, path: str = "") -> Tuple[int, List[str]]:
    if isinstance(a, dict) and isinstance(b, dict):
        leaves = 0
        diffs: List[str] = []
        ka, kb = set(a.keys()), set(b.keys())
        for k in sorted(ka - kb):
            diffs.append(f"{path}.{k}: missing")
        for k in sorted(kb - ka):
            diffs.append(f"{path}.{k}: extra")
        for k in sorted(ka & kb):
            lf, df = diff_json_trees(a[k], b[k], f"{path}.{k}")
            leaves += lf
            diffs.extend(df)
        return leaves, diffs
    if isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            return 1, [f"{path}: len {len(a)} != {len(b)}"]
        leaves = 0
        diffs = []
        for i, (va, vb) in enumerate(zip(a, b)):
            lf, df = diff_json_trees(va, vb, f"{path}[{i}]")
            leaves += lf
            diffs.extend(df)
        return leaves, diffs
    if a != b or type(a) is not type(b):
        return 1, [f"{path}: {a!r} != {b!r}"]
    return 1, []


def main() -> None:
    check_ast_hygiene(SCRIPT_PATH)
    prod = json.loads(PROD_JSON.read_text(encoding="utf-8"))
    t1 = reconstruct_t1()
    t2 = reconstruct_t2()
    t3 = reconstruct_t3()
    cc = {
        "theorem_1_3d_geometry_wall": t1,
        "theorem_2_2d_defect_backreaction": t2,
        "theorem_3_3d_h3_dw3_and_pachner": t3,
    }
    top_diff = 0 if set(prod.keys()) == set(cc.keys()) else 1
    l1, d1 = diff_json_trees(prod["theorem_1_3d_geometry_wall"], t1, "T1")
    l2, d2 = diff_json_trees(prod["theorem_2_2d_defect_backreaction"], t2, "T2")
    l3, d3 = diff_json_trees(prod["theorem_3_3d_h3_dw3_and_pachner"], t3, "T3")
    for msg in (d1 + d2 + d3)[:20]:
        sys.stdout.write(f"DIFF: {msg}\n")
    sys.stdout.write(
        f"COUNTERCHECK_QHC6: T1_diffs={len(d1)}({l1} leaves) "
        f"T2_diffs={len(d2)}({l2} leaves) "
        f"T3_diffs={len(d3)}({l3} leaves) top_diff={top_diff}\n"
    )
    if top_diff == 0 and len(d1) == 0 and len(d2) == 0 and len(d3) == 0:
        sys.stdout.write("COUNTERCHECK_VERDICT: PASS\n")
        sys.exit(0)
    sys.stdout.write("COUNTERCHECK_VERDICT: FAIL\n")
    sys.exit(1)


if __name__ == "__main__":
    main()
