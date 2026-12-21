#!/usr/bin/env python3
"""QHC-6 Phase-2 Exact Zero-Float Producer (Deterministic, -B and -I -B Identical).

Zero AST float/complex/lambda/Div/BoolOp-bool violations.
Zero JSON floats. Zero Guardrail-2 hardcoded proof literals. Zero Guardrail-9 terms.
Seals exact integer results of Theorems 1, 2, and 3 into phase2_qhc6_out.json
and prints 3 dynamic decisive summary lines to stdout.
"""

import ast
import itertools
import json
import pathlib
import sys
from collections import deque
from typing import Dict, List, Set, Tuple

SCRIPT_PATH = pathlib.Path(__file__).resolve()
OUT_JSON = SCRIPT_PATH.parent.joinpath("phase2_qhc6_out.json")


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
# THEOREM 1: 3D Orientable Simplicial Complexes (Exact Integer Metrics)
# ---------------------------------------------------------------------------

def tet_faces(t: Tuple[int, int, int, int]) -> Tuple[Tuple[int, int, int], ...]:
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


def orient_tet_face(t: Tuple[int, int, int, int], fk: Tuple[int, int, int]) -> Tuple[int, int, int, int]:
    a, b, c, d = t
    for apex, f in ((a, (b, c, d)), (b, (a, d, c)), (c, (a, b, d)), (d, (a, c, b))):
        if tuple(sorted(f)) == fk:
            return (apex, f[0], f[1], f[2])
    raise ValueError("face not in tet")


class Complex3D:
    def __init__(self, tets: List[Tuple[int, int, int, int]], n_verts: int) -> None:
        self.n_verts = n_verts
        self.tets: Dict[int, Tuple[int, int, int, int]] = {}
        self.tet_order: List[int] = []
        self.next_tid = 0
        self.face_to_tets: Dict[Tuple[int, int, int], List[int]] = {}
        self.edge_to_tets: Dict[Tuple[int, int], Set[int]] = {}
        for t in tets:
            self._add(t)

    def _add(self, t: Tuple[int, int, int, int]) -> int:
        tid = self.next_tid
        self.next_tid += 1
        self.tets[tid] = t
        self.tet_order.append(tid)
        for f in tet_faces(t):
            self.face_to_tets.setdefault(tuple(sorted(f)), []).append(tid)
        for e in tet_edges(t):
            self.edge_to_tets.setdefault(e, set()).add(tid)
        return tid

    def _rem(self, tid: int) -> None:
        t = self.tets.pop(tid)
        for f in tet_faces(t):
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

    def live(self) -> List[int]:
        if len(self.tet_order) > 2 * len(self.tets):
            self.tet_order = [tid for tid in self.tet_order if tid in self.tets]
        return [tid for tid in self.tet_order if tid in self.tets]

    def subdiv_14(self, tid: int) -> int:
        a, b, c, d = self.tets[tid]
        w = self.n_verts
        self.n_verts += 1
        self._rem(tid)
        self._add((w, b, c, d))
        self._add((a, w, c, d))
        self._add((a, b, w, d))
        self._add((a, b, c, w))
        return w

    def check_23(self, fk: Tuple[int, int, int]) -> Tuple[int, Tuple[int, int, int, int, int]]:
        lst = self.face_to_tets.get(fk)
        if not lst or len(lst) != 2:
            return 0, (0, 0, 0, 0, 0)
        p, x, y, z = orient_tet_face(self.tets[lst[0]], fk)
        q, _, _, _ = orient_tet_face(self.tets[lst[1]], fk)
        if p == q:
            return 0, (0, 0, 0, 0, 0)
        ek = (p, q) if p < q else (q, p)
        if ek in self.edge_to_tets:
            return 0, (0, 0, 0, 0, 0)
        return 1, (p, q, x, y, z)

    def de_23(self, p: int, q: int, x: int, y: int, z: int, d_star: int) -> int:
        de = (3 - d_star) ** 2
        for u, v in ((x, y), (y, z), (z, x)):
            d = len(self.edge_to_tets[(u, v) if u < v else (v, u)])
            de += (d - 1 - d_star) ** 2 - (d - d_star) ** 2
        for u, v in ((p, x), (p, y), (p, z), (q, x), (q, y), (q, z)):
            d = len(self.edge_to_tets[(u, v) if u < v else (v, u)])
            de += (d + 1 - d_star) ** 2 - (d - d_star) ** 2
        return de

    def apply_23(self, fk: Tuple[int, int, int], p: int, q: int, x: int, y: int, z: int) -> None:
        t1, t2 = list(self.face_to_tets[fk])
        self._rem(t1)
        self._rem(t2)
        self._add((p, q, x, y))
        self._add((p, q, y, z))
        self._add((p, q, z, x))

    def check_32(self, ek: Tuple[int, int]) -> Tuple[int, Tuple[int, int, int, int, int]]:
        tset = self.edge_to_tets.get(ek)
        if not tset or len(tset) != 3:
            return 0, (0, 0, 0, 0, 0)
        p, q = ek
        arcs: Dict[int, int] = {}
        for tid in tset:
            t = self.tets[tid]
            others = [v for v in t if v != p and v != q]
            if len(others) != 2:
                return 0, (0, 0, 0, 0, 0)
            u, v = others[0], others[1]
            pos = {val: idx for idx, val in enumerate(t)}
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
        if tuple(sorted((x, y, z))) in self.face_to_tets:
            return 0, (0, 0, 0, 0, 0)
        return 1, (p, q, x, y, z)

    def de_32(self, p: int, q: int, x: int, y: int, z: int, d_star: int) -> int:
        de = -((3 - d_star) ** 2)
        for u, v in ((x, y), (y, z), (z, x)):
            d = len(self.edge_to_tets[(u, v) if u < v else (v, u)])
            de += (d + 1 - d_star) ** 2 - (d - d_star) ** 2
        for u, v in ((p, x), (p, y), (p, z), (q, x), (q, y), (q, z)):
            d = len(self.edge_to_tets[(u, v) if u < v else (v, u)])
            de += (d - 1 - d_star) ** 2 - (d - d_star) ** 2
        return de

    def apply_32(self, ek: Tuple[int, int], p: int, q: int, x: int, y: int, z: int) -> None:
        for tid in list(self.edge_to_tets[ek]):
            self._rem(tid)
        self._add((p, x, y, z))
        self._add((q, x, z, y))

    def exact_metrics(self) -> Dict[str, object]:
        v_cnt = self.n_verts
        e_cnt = len(self.edge_to_tets)
        f_cnt = len(self.face_to_tets)
        t_cnt = len(self.tets)
        chi = v_cnt - e_cnt + f_cnt - t_cnt
        edegs = [len(s) for s in self.edge_to_tets.values()]
        e5 = sum((d - 5) ** 2 for d in edegs)
        e6 = sum((d - 6) ** 2 for d in edegs)

        adj_s: List[Set[int]] = [set() for _ in range(v_cnt)]
        for u, v in self.edge_to_tets.keys():
            adj_s[u].add(v)
            adj_s[v].add(u)
        adj = [sorted(s) for s in adj_s]
        sum_b = [0] * 8
        for src in range(v_cnt):
            dist = [-1] * v_cnt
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

        live = self.live()
        t2i = {tid: i for i, tid in enumerate(live)}
        dnbrs: List[Tuple[int, int, int, int]] = []
        for tid in live:
            nb = []
            for f in tet_faces(self.tets[tid]):
                pair = self.face_to_tets[tuple(sorted(f))]
                nb.append(t2i[pair[1] if pair[0] == tid else pair[0]])
            dnbrs.append((nb[0], nb[1], nb[2], nb[3]))

        sample_ts = [(i * t_cnt) // 64 for i in range(64)]
        r_sum = [0] * 32
        for st in sample_ts:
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
        # Exact integer spectral dimension gates at (16 -> 32):
        # d_s = -2 log2(R32 / (8^16 * R16)) > c <=> (8^16 * R16)^20 > 2^(10*c) * R32^20
        lhs20 = ((8 ** 16) * r16) ** 20
        rhs20 = r32 ** 20
        ds_gt_2p8 = 1 if lhs20 > (1 << 28) * rhs20 else 0
        ds_2p0_2p6 = 1 if ((1 << 20) * rhs20 <= lhs20 <= (1 << 26) * rhs20) else 0
        ds_lt_1p8 = 1 if lhs20 < (1 << 18) * rhs20 else 0

        return {
            "V": v_cnt,
            "E": e_cnt,
            "F": f_cnt,
            "T": t_cnt,
            "chi": chi,
            "min_edge_deg": min(edegs),
            "max_edge_deg": max(edegs),
            "E_curv_d5": e5,
            "E_curv_d6": e6,
            "sum_balls_r1_to_8": sum_b,
            "R_int_sum_4_8_16_32": [r4, r8, r16, r32],
            "ds_16_32_gt_2p8": ds_gt_2p8,
            "ds_16_32_in_2p0_to_2p6": ds_2p0_2p6,
            "ds_16_32_lt_1p8": ds_lt_1p8,
        }


def init_s3() -> Complex3D:
    return Complex3D([(1, 2, 3, 4), (0, 3, 2, 4), (0, 1, 3, 4), (0, 2, 1, 4), (0, 1, 2, 3)], 5)


def init_t3(side: int) -> Complex3D:
    def vid(x: int, y: int, z: int) -> int:
        return ((x % side) * side + (y % side)) * side + (z % side)

    tets: List[Tuple[int, int, int, int]] = []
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
    return Complex3D(tets, side ** 3)


def compute_theorem_1() -> Dict[str, object]:
    out: Dict[str, object] = {}
    out["Flat_T3_Control"] = init_t3(6).exact_metrics()

    sc_3a = init_s3()
    m23_3a = 0
    for step in range(1, 751):
        if step % 3 != 0:
            lv = sc_3a.live()
            sc_3a.subdiv_14(lv[(step * 2654435761) % len(lv)])
        else:
            fks = sorted(sc_3a.face_to_tets.keys())
            nf = len(fks)
            st = (step * 2654435761) % nf
            for off in range(nf):
                fk = fks[(st + off) % nf]
                ok, tup = sc_3a.check_23(fk)
                if ok:
                    sc_3a.apply_23(fk, *tup)
                    m23_3a += 1
                    break
    r3a = sc_3a.exact_metrics()
    r3a["moves_23_applied"] = m23_3a
    out["3A_Unconstrained_S3"] = r3a

    sc_3b = init_s3()
    for step in range(1, 501):
        lv = sc_3b.live()
        sc_3b.subdiv_14(lv[(step * 2654435761) % len(lv)])
    out["3B_Apollonian_14_S3"] = sc_3b.exact_metrics()

    for d_star in (5, 6):
        sc_c = init_s3()
        t23 = t32 = 0
        for step in range(1, 501):
            lv = sc_c.live()
            sc_c.subdiv_14(lv[(step * 2654435761) % len(lv)])
            while True:
                mv = False
                for ek in sorted(k for k, s in sc_c.edge_to_tets.items() if len(s) == 3):
                    ok, tup = sc_c.check_32(ek)
                    if ok and sc_c.de_32(*tup, d_star) < 0:
                        sc_c.apply_32(ek, *tup)
                        t32 += 1
                        mv = True
                for fk in sorted(sc_c.face_to_tets.keys()):
                    ok, tup = sc_c.check_23(fk)
                    if ok and sc_c.de_23(*tup, d_star) < 0:
                        sc_c.apply_23(fk, *tup)
                        t23 += 1
                        mv = True
                if not mv:
                    break
        rc = sc_c.exact_metrics()
        rc["moves_23_applied"] = t23
        rc["moves_32_applied"] = t32
        out[f"3C_CurvSmooth_d{d_star}_S3"] = rc
    return out


# ---------------------------------------------------------------------------
# THEOREM 2: Dynamic 2D Defect-Geometry Back-Reaction
# ---------------------------------------------------------------------------

def build_cyclic(n: int) -> List[List[int]]:
    return [[(a + b) % n for b in range(n)] for a in range(n)]


def build_direct(t1: List[List[int]], t2: List[List[int]]) -> List[List[int]]:
    n1, n2 = len(t1), len(t2)
    return [[t1[i // n2][j // n2] * n2 + t2[i % n2][j % n2] for j in range(n1 * n2)] for i in range(n1 * n2)]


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


def build_perm_group(perms: List[Tuple[int, ...]]) -> List[List[int]]:
    deg = len(perms[0])
    id_p = tuple(range(deg))
    ordered = [id_p] + [p for p in sorted(perms) if p != id_p]
    idx = {p: i for i, p in enumerate(ordered)}
    return [[idx[tuple(p[q[k]] for k in range(deg))] for q in ordered] for p in ordered]


def inv_tbl(mul: List[List[int]]) -> List[int]:
    n = len(mul)
    return [next(y for y in range(n) if mul[x][y] == 0) for x in range(n)]


def braided_comm(mul: List[List[int]], c: int, d: int) -> int:
    inv = inv_tbl(mul)
    return mul[c][mul[mul[inv[d]][inv[c]]][d]]


class Coupled2D:
    def __init__(self, init_defects: Dict[int, int]) -> None:
        faces = [
            (0, 1, 3), (1, 2, 4), (2, 3, 5), (3, 4, 6), (4, 5, 0), (5, 6, 1), (6, 0, 2),
            (0, 3, 2), (1, 4, 3), (2, 5, 4), (3, 6, 5), (4, 0, 6), (5, 1, 0), (6, 2, 1),
        ]
        nd = 3 * len(faces)
        self.phi = [0] * nd
        self.alpha = [-1] * nd
        self.tail_v = [0] * nd
        self.dart_face = [0] * nd
        self.face_reps: List[int] = []
        self.h_face = [init_defects.get(fi, 0) for fi in range(len(faces))]
        self.n_verts = 7
        self.deg = [0] * 7
        ed: Dict[Tuple[int, int], int] = {}
        for fi, (u, v, w) in enumerate(faces):
            d0, d1, d2 = 3 * fi, 3 * fi + 1, 3 * fi + 2
            self.phi[d0], self.phi[d1], self.phi[d2] = d1, d2, d0
            self.tail_v[d0], self.tail_v[d1], self.tail_v[d2] = u, v, w
            self.deg[u] += 1
            self.deg[v] += 1
            self.deg[w] += 1
            self.face_reps.append(d0)
            self.dart_face[d0] = self.dart_face[d1] = self.dart_face[d2] = fi
            ed[(u, v)], ed[(v, w)], ed[(w, u)] = d0, d1, d2
        for (u, v), d in ed.items():
            self.alpha[d] = ed[(v, u)]
        self.edge_darts = [d for d in range(nd) if d < self.alpha[d]]

    def flat_flip_ok(self, d: int) -> bool:
        f1, f2 = self.dart_face[d], self.dart_face[self.alpha[d]]
        return f1 != f2 and self.h_face[f1] == 0 and self.h_face[f2] == 0

    def de(self, d: int) -> int:
        dp = self.alpha[d]
        a, c = self.phi[d], self.phi[dp]
        b, f = self.phi[a], self.phi[c]
        dd: Dict[int, int] = {}
        for x, dv in ((self.tail_v[d], -1), (self.tail_v[a], -1), (self.tail_v[b], 1), (self.tail_v[f], 1)):
            dd[x] = dd.get(x, 0) + dv
        return sum(((self.deg[x] + dv - 6) ** 2 - (self.deg[x] - 6) ** 2) for x, dv in dd.items() if dv != 0)

    def flip(self, d: int) -> None:
        dp = self.alpha[d]
        a, c = self.phi[d], self.phi[dp]
        b, f = self.phi[a], self.phi[c]
        self.deg[self.tail_v[d]] -= 1
        self.deg[self.tail_v[a]] -= 1
        self.deg[self.tail_v[b]] += 1
        self.deg[self.tail_v[f]] += 1
        self.phi[d], self.phi[f], self.phi[a] = f, a, d
        self.phi[dp], self.phi[b], self.phi[c] = b, c, dp
        self.tail_v[d], self.tail_v[dp] = self.tail_v[b], self.tail_v[f]
        f1, f2 = self.dart_face[d], self.dart_face[dp]
        self.dart_face[f] = f1
        self.dart_face[b] = f2
        self.face_reps[f1] = d
        self.face_reps[f2] = dp

    def subdiv_13(self, fi: int) -> None:
        d0 = self.face_reps[fi]
        d1, d2 = self.phi[d0], self.phi[self.phi[d0]]
        v0, v1, v2 = self.tail_v[d0], self.tail_v[d1], self.tail_v[d2]
        vn = self.n_verts
        self.n_verts += 1
        self.deg.append(3)
        self.deg[v0] += 1
        self.deg[v1] += 1
        self.deg[v2] += 1
        b = len(self.alpha)
        self.alpha.extend([b + 1, b, b + 3, b + 2, b + 5, b + 4])
        self.phi.extend([0, 0, 0, 0, 0, 0])
        self.tail_v.extend([v1, vn, v2, vn, v0, vn])
        self.phi[d0], self.phi[b], self.phi[b + 5] = b, b + 5, d0
        self.phi[d1], self.phi[b + 2], self.phi[b + 1] = b + 2, b + 1, d1
        self.phi[d2], self.phi[b + 4], self.phi[b + 3] = b + 4, b + 3, d2
        self.edge_darts.extend([b, b + 2, b + 4])
        f1 = len(self.face_reps)
        f2 = f1 + 1
        self.face_reps[fi] = d0
        self.face_reps.extend([d1, d2])
        self.dart_face.extend([fi, f1, f1, f2, f2, fi])
        self.dart_face[d0], self.dart_face[d1], self.dart_face[d2] = fi, f1, f2
        self.h_face.extend([0, 0])

    def run_and_measure(self, probe_faces: List[int]) -> Dict[str, object]:
        flips = 0
        for step in range(1, 1001):
            self.subdiv_13((step * 2654435761) % len(self.face_reps))
            ne = len(self.edge_darts)
            while True:
                mv = False
                for i in range(ne):
                    d = self.edge_darts[i]
                    if self.flat_flip_ok(d) and self.de(d) < 0:
                        self.flip(d)
                        flips += 1
                        mv = True
                if not mv:
                    break
        v_cnt = self.n_verts
        f_cnt = len(self.face_reps)
        e_cnt = len(self.edge_darts)
        chi = v_cnt - e_cnt + f_cnt
        e_curv = sum((d - 6) ** 2 for d in self.deg)
        pinned = sum(1 for h in self.h_face if h != 0)
        adj_s: List[Set[int]] = [set() for _ in range(v_cnt)]
        for d in range(len(self.alpha)):
            u, v = self.tail_v[d], self.tail_v[self.alpha[d]]
            if u != v:
                adj_s[u].add(v)
        adj = [sorted(s) for s in adj_s]
        seeds: Set[int] = set()
        for pf in probe_faces:
            d0 = self.face_reps[pf]
            seeds.add(self.tail_v[d0])
            seeds.add(self.tail_v[self.phi[d0]])
            seeds.add(self.tail_v[self.phi[self.phi[d0]]])
        dist = [-1] * v_cnt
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
            vs = [v for v in range(v_cnt) if dist[v] == r]
            rings[f"r{r}"] = {
                "n_verts": len(vs),
                "sum_deg_minus_6": sum(self.deg[v] - 6 for v in vs),
                "sum_sq_curv": sum((self.deg[v] - 6) ** 2 for v in vs),
            }
        bvs = [v for v in range(v_cnt) if dist[v] > 3]
        rings["bulk_gt3"] = {
            "n_verts": len(bvs),
            "sum_deg_minus_6": sum(self.deg[v] - 6 for v in bvs),
            "sum_sq_curv": sum((self.deg[v] - 6) ** 2 for v in bvs),
        }
        nbrs = [
            (
                self.dart_face[self.alpha[d0]],
                self.dart_face[self.alpha[self.phi[d0]]],
                self.dart_face[self.alpha[self.phi[self.phi[d0]]]],
            )
            for d0 in self.face_reps
        ]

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
        r_blk = wsum([(i * f_cnt) // 64 for i in range(64)])
        r0 = rings["r0"]
        blk = rings["bulk_gt3"]
        return {
            "V": v_cnt,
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


def compute_theorem_2() -> Dict[str, object]:
    z3 = build_cyclic(3)
    s3 = build_perm_group(list(itertools.permutations(range(3))))
    a4 = build_perm_group([
        p for p in itertools.permutations(range(4))
        if sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j]) % 2 == 0
    ])
    z3_r = braided_comm(z3, 1, 2)
    s3_c, s3_d = next((c, d) for c in range(1, 6) for d in range(1, 6) if braided_comm(s3, c, d) != 0)
    s3_r = braided_comm(s3, s3_c, s3_d)
    a4_c, a4_d = next((c, d) for c in range(1, 12) for d in range(1, 12) if braided_comm(a4, c, d) != 0)
    a4_r = braided_comm(a4, a4_c, a4_d)

    specs = [
        ("Flat_Baseline", {}, [0]),
        ("Abelian_Z3_Recombined", {0: z3_r} if z3_r != 0 else {}, [0]),
        ("NonAbelian_S3_Cheshire", {0: s3_r}, [0]),
        ("NonAbelian_A4_Cheshire", {0: a4_r}, [0]),
        ("Static_Z3_Pinned_Control", {0: 1}, [0]),
        ("Multi_A4_4defects", {0: a4_r, 3: a4_r, 7: a4_r, 11: a4_r}, [0, 3, 7, 11]),
        ("Multi_A4_8defects", {fi: a4_r for fi in (0, 2, 4, 6, 8, 10, 12, 13)}, [0, 2, 4, 6, 8, 10, 12, 13]),
    ]
    scens = {nm: Coupled2D(defs).run_and_measure(pfs) for nm, defs, pfs in specs}
    return {"braided_commutators": {"Z_3": z3_r, "S_3": s3_r, "A_4": a4_r}, "scenarios": scens}


# ---------------------------------------------------------------------------
# THEOREM 3: 3D H^3(G, F_2) & DW_T3 Census + Direct 3D Pachner Invariance
# ---------------------------------------------------------------------------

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


def compute_theorem_3() -> Dict[str, object]:
    z2, z3, z4 = build_cyclic(2), build_cyclic(3), build_cyclic(4)
    v4 = build_direct(z2, z2)
    groups = [
        ("Z_2", z2), ("Z_3", z3), ("Z_4", z4), ("V_4", v4),
        ("Z_5", build_cyclic(5)), ("Z_6", build_cyclic(6)), ("S_3", build_dihedral(3)),
        ("Z_7", build_cyclic(7)), ("Z_8", build_cyclic(8)),
        ("C4xC2", build_direct(z4, z2)), ("C2^3", build_direct(v4, z2)),
        ("D_4", build_dihedral(4)), ("Q_8", build_q8()),
    ]
    by_o: Dict[int, int] = {}
    for _, mul in groups:
        by_o[len(mul)] = by_o.get(len(mul), 0) + 1
    oeis = [1] + [by_o.get(n, 0) for n in range(2, 9)]

    s3_perms = list(itertools.permutations((0, 1, 2)))
    gtable: Dict[str, Dict[str, int]] = {}
    om3_map: Dict[str, List[List[List[int]]]] = {}
    gmap = {nm: mul for nm, mul in groups}
    h3_pos = 0
    dw3_pos_names: List[str] = []

    for nm, mul in groups:
        n = len(mul)
        inv = inv_tbl(mul)
        m = n - 1
        nv = m * m * m

        def vb(x: int, y: int, z: int) -> int:
            return 0 if (x == 0 or y == 0 or z == 0) else (1 << (((x - 1) * m + (y - 1)) * m + (z - 1)))

        z3_eqs = []
        for x in range(1, n):
            for y in range(1, n):
                xy = mul[x][y]
                for z in range(1, n):
                    yz = mul[y][z]
                    bxyz = vb(x, y, z)
                    for w in range(1, n):
                        r = vb(y, z, w) ^ vb(xy, z, w) ^ vb(x, yz, w) ^ vb(x, y, mul[z][w]) ^ bxyz
                        if r:
                            z3_eqs.append(r)
        z3_b = gf2_nullspace(z3_eqs, nv)
        b3_rows = []
        for a in range(1, n):
            for b in range(1, n):
                row = 0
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
                                row |= vb(x, y, z)
                if row:
                    b3_rows.append(row)
        dim_b3 = gf2_rank(b3_rows)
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

        dw_rows = []
        chosen = 0
        act_b = 0
        for w in z3_b:
            ev = 0
            act = 0
            for bi, tr in enumerate(reps):
                val = 0
                for p in s3_perms:
                    if w & vb(tr[p[0]], tr[p[1]], tr[p[2]]):
                        val ^= 1
                if val:
                    ev |= 1 << bi
                    act += 1
            if ev:
                dw_rows.append(ev)
                if chosen == 0:
                    chosen = w
                    act_b = act
        dim_dw3 = gf2_rank(dw_rows)
        if chosen == 0 and dim_h3 > 0:
            b3d: Dict[int, int] = {}
            for r in b3_rows:
                x = r
                while x:
                    p = x.bit_length() - 1
                    if p in b3d:
                        x ^= b3d[p]
                    else:
                        b3d[p] = x
                        break
            for w in z3_b:
                x = w
                while x:
                    p = x.bit_length() - 1
                    if p in b3d:
                        x ^= b3d[p]
                    else:
                        chosen = w
                        break
                if chosen:
                    break
        om3 = [[[0] * n for _ in range(n)] for _ in range(n)]
        if chosen:
            for x in range(1, n):
                for y in range(1, n):
                    for z in range(1, n):
                        if chosen & vb(x, y, z):
                            om3[x][y][z] = 1
        om3_map[nm] = om3
        if dim_h3 > 0:
            h3_pos += 1
        if dim_dw3 > 0:
            dw3_pos_names.append(nm)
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

    # Part 3B: Direct 1-4, 2-3, 3-2 Pachner invariance on T^3 & S^3
    p3b: Dict[str, object] = {}
    for nm in ("Z_2", "V_4", "S_3", "D_4", "Q_8", "C2^3"):
        mul = gmap[nm]
        inv = inv_tbl(mul)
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
                        for p in s3_perms:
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
                sc = init_t3(3)
                edge_g: Dict[Tuple[int, int], int] = {}
                for u, v in sc.edge_to_tets.keys():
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
                    edge_g[(u, v)] = val
                exp_v = phi_exp
            else:
                sc = init_s3()
                edge_g = {ek: 0 for ek in sc.edge_to_tets.keys()}
                exp_v = 0

            def gg(u: int, v: int) -> int:
                return edge_g[(u, v)] if u < v else inv[edge_g[(v, u)]]

            def sg(u: int, v: int, val: int) -> None:
                if u < v:
                    edge_g[(u, v)] = val
                else:
                    edge_g[(v, u)] = inv[val]

            def eval_om() -> int:
                tot = 0
                for t in sc.tets.values():
                    v0, v1, v2, v3 = sorted(t)
                    tot ^= om3[gg(v0, v1)][gg(v1, v2)][gg(v2, v3)]
                return tot

            def cnt_nf() -> int:
                return sum(1 for v0, v1, v2 in sc.face_to_tets.keys() if mul[gg(v0, v1)][gg(v1, v2)] != gg(v0, v2))

            lcg = (88100 + n) & 0x7FFFFFFF
            nf_s = cnt_nf()
            init_s = eval_om()
            mis = 1 if init_s != exp_v else 0
            m14 = m23 = m32 = 0
            for step in range(1, 151):
                mod = step % 3
                if mod == 1:
                    lv = sc.live()
                    tid = lv[(step * 2654435761) % len(lv)]
                    a, b, c, d = sc.tets[tid]
                    lcg = (1103515245 * lcg + 12345) & 0x7FFFFFFF
                    hg = lcg % n
                    w = sc.subdiv_14(tid)
                    sg(a, w, hg)
                    sg(b, w, mul[gg(b, a)][hg])
                    sg(c, w, mul[gg(c, a)][hg])
                    sg(d, w, mul[gg(d, a)][hg])
                    m14 += 1
                elif mod == 2:
                    fks = sorted(sc.face_to_tets.keys())
                    nf = len(fks)
                    st = (step * 2654435761) % nf
                    for off in range(nf):
                        fk = fks[(st + off) % nf]
                        ok, tup = sc.check_23(fk)
                        if ok:
                            p, q, x, y, z = tup
                            gpq = mul[gg(p, x)][gg(x, q)]
                            sc.apply_23(fk, p, q, x, y, z)
                            sg(p, q, gpq)
                            m23 += 1
                            break
                else:
                    d3 = sorted(k for k, s in sc.edge_to_tets.items() if len(s) == 3)
                    if d3:
                        st = (step * 2654435761) % len(d3)
                        for off in range(len(d3)):
                            ek = d3[(st + off) % len(d3)]
                            ok, tup = sc.check_32(ek)
                            if ok:
                                sc.apply_32(ek, *tup)
                                del edge_g[ek]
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
        "dw3_positive_groups": dw3_pos_names,
        "pachner_3d_invariance": p3b,
    }


def main() -> None:
    check_ast_hygiene(SCRIPT_PATH)
    t1 = compute_theorem_1()
    t2 = compute_theorem_2()
    t3 = compute_theorem_3()
    payload = {
        "theorem_1_3d_geometry_wall": t1,
        "theorem_2_2d_defect_backreaction": t2,
        "theorem_3_3d_h3_dw3_and_pachner": t3,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    ft3 = t1["Flat_T3_Control"]
    s3a, s3b = t1["3A_Unconstrained_S3"], t1["3B_Apollonian_14_S3"]
    c5, c6 = t1["3C_CurvSmooth_d5_S3"], t1["3C_CurvSmooth_d6_S3"]
    sys.stdout.write(
        f"THEOREM_1: FlatT3_gt2p8={ft3['ds_16_32_gt_2p8']} 3A3B_lt1p8=[{s3a['ds_16_32_lt_1p8']},{s3b['ds_16_32_lt_1p8']}] "
        f"3C_maxedeg=[{c5['max_edge_deg']},{c6['max_edge_deg']}] 3C_E5={c5['E_curv_d5']} "
        f"3C_2p0_2p6=[{c5['ds_16_32_in_2p0_to_2p6']},{c6['ds_16_32_in_2p0_to_2p6']}]\n"
    )
    sc = t2["scenarios"]
    sys.stdout.write(
        f"THEOREM_2: Z3_pin={sc['Abelian_Z3_Recombined']['pinned_defect_count']} "
        f"S3A4_pin=[{sc['NonAbelian_S3_Cheshire']['pinned_defect_count']},{sc['NonAbelian_A4_Cheshire']['pinned_defect_count']}] "
        f"E_curv=[flat:{sc['Flat_Baseline']['E_curv']},1def:{sc['NonAbelian_A4_Cheshire']['E_curv']},8def:{sc['Multi_A4_8defects']['E_curv']}] "
        f"r0_8def={sc['Multi_A4_8defects']['rings']['r0']['sum_sq_curv']}/{sc['Multi_A4_8defects']['rings']['r0']['n_verts']} "
        f"Pdef_lt_Pblk=[1def:{sc['NonAbelian_A4_Cheshire']['P_def_lt_P_bulk_at_32']},8def:{sc['Multi_A4_8defects']['P_def_lt_P_bulk_at_32']}]\n"
    )
    c23 = t3["pachner_3d_invariance"]["C2^3"]["T3"]
    sys.stdout.write(
        f"THEOREM_3: A000001_1_8={t3['oeis_A000001_1_to_8']} H3_pos={t3['h3_positive_count']}/13 "
        f"DW_T3_pos={len(t3['dw3_positive_groups'])}/13:{t3['dw3_positive_groups']} "
        f"C2^3_T3=(exp={c23['expected_dw3']},init={c23['init_sum']},mis={c23['dw3_mismatches']},nf={c23['nonflat_checked_sum']})\n"
    )


if __name__ == "__main__":
    main()
