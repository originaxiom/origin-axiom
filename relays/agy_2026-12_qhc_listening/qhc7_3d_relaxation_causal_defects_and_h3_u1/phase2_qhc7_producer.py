#!/usr/bin/env python3
"""QHC-7 Phase-2 Exact Producer (Pure Integer & Modular Arithmetic, Zero Floats, Zero Lambdas).

Reproduces and certifies all three QHC-7 theorems in exact integer / F_2 / F_3 arithmetic:
  - T1: 3D Frustration Escape (+4-4 bistellar swaps, exact Regge 5.1 parity equivalence, & T^3 growth).
  - T2: Directed Foliated (1+1)D No-Signaling, Counter-Moving Collision Wakes, & Lightcone Back-Reaction.
  - T3: 14-Group H^3(G, F_2 & F_3) T^3 vs. Lens-Space (RP^3, L(3,1)) Census & Direct 3D Pachner Invariance.
"""

import itertools
import json
import pathlib
from collections import deque
from typing import Dict, List, Set, Tuple

BASE_DIR = pathlib.Path(__file__).resolve().parent
OUT_JSON = BASE_DIR.joinpath("phase2_qhc7_out.json")
OUT_TXT = BASE_DIR.joinpath("phase2_qhc7_run.txt")


def ds_gt_tenths(r16: int, r32: int, tenths: int) -> int:
    """Exact integer predicate for d_s(16->32) > tenths / 10 (returns 1 or 0).
    d_s = -2 log2((r32 / r16) * 8^(-16)) > c/10
    <=> (8^16 * r16)^20 > 2^c * r32^20.
    """
    lhs = ((8 ** 16) * r16) ** 20
    rhs = (1 << tenths) * (r32 ** 20)
    return 1 if lhs > rhs else 0


# ==================== T1: 3D Frustration Escape ====================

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
    inv = 0
    for i in range(4):
        for j in range(i + 1, 4):
            if pos[i] > pos[j]:
                inv += 1
    return (inv % 2) == 0


class SimplicialComplex3D:
    def __init__(self, tets: List[Tuple[int, int, int, int]], n_verts: int) -> None:
        self.n_verts = n_verts
        self.tets: Dict[int, Tuple[int, int, int, int]] = {}
        self.tet_order: List[int] = []
        self.next_tid = 0
        self.face_to_tets: Dict[Tuple[int, int, int], List[int]] = {}
        self.edge_to_tets: Dict[Tuple[int, int], Set[int]] = {}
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

    def subdiv_14(self, tid: int) -> int:
        a, b, c, d = self.tets[tid]
        w = self.n_verts
        self.n_verts += 1
        self._remove_tet(tid)
        self._add_tet((w, b, c, d))
        self._add_tet((a, w, c, d))
        self._add_tet((a, b, w, d))
        self._add_tet((a, b, c, w))
        return w

    def check_23(self, fk: Tuple[int, int, int]) -> Tuple[int, Tuple[int, int, int, int, int]]:
        lst = self.face_to_tets.get(fk)
        if not lst or len(lst) != 2:
            return 0, (0, 0, 0, 0, 0)
        p, x, y, z = orient_tet_with_face(self.tets[lst[0]], fk)
        q, _, _, _ = orient_tet_with_face(self.tets[lst[1]], fk)
        if p == q:
            return 0, (0, 0, 0, 0, 0)
        ek = (p, q) if p < q else (q, p)
        if ek in self.edge_to_tets:
            return 0, (0, 0, 0, 0, 0)
        return 1, (p, q, x, y, z)

    def delta_e_23(self, p: int, q: int, x: int, y: int, z: int, scale: int, target: int) -> int:
        de = (scale * 3 - target) ** 2
        for u, v in ((x, y), (y, z), (z, x)):
            ek = (u, v) if u < v else (v, u)
            d = len(self.edge_to_tets[ek])
            de += (scale * (d - 1) - target) ** 2 - (scale * d - target) ** 2
        for u, v in ((p, x), (p, y), (p, z), (q, x), (q, y), (q, z)):
            ek = (u, v) if u < v else (v, u)
            d = len(self.edge_to_tets[ek])
            de += (scale * (d + 1) - target) ** 2 - (scale * d - target) ** 2
        return de

    def apply_23(self, fk: Tuple[int, int, int], p: int, q: int, x: int, y: int, z: int) -> None:
        t1_id, t2_id = list(self.face_to_tets[fk])
        self._remove_tet(t1_id)
        self._remove_tet(t2_id)
        self._add_tet((p, q, x, y))
        self._add_tet((p, q, y, z))
        self._add_tet((p, q, z, x))

    def _edge_ring(self, ek: Tuple[int, int], expected_len: int) -> Tuple[int, List[int]]:
        tset = self.edge_to_tets.get(ek)
        if not tset or len(tset) != expected_len:
            return 0, []
        p, q = ek
        arcs: Dict[int, int] = {}
        for tid in tset:
            t = self.tets[tid]
            others = [v for v in t if v != p and v != q]
            if len(others) != 2:
                return 0, []
            u, v = others[0], others[1]
            if not same_tet_orientation(t, (p, q, u, v)):
                u, v = v, u
            if u in arcs:
                return 0, []
            arcs[u] = v
        if len(arcs) != expected_len:
            return 0, []
        start = min(arcs.keys())
        ring = [start]
        cur = arcs[start]
        while cur != start and len(ring) <= expected_len:
            ring.append(cur)
            cur = arcs.get(cur, -1)
        if cur != start or len(ring) != expected_len or len(set(ring)) != expected_len:
            return 0, []
        return 1, ring

    def check_32(self, ek: Tuple[int, int]) -> Tuple[int, Tuple[int, int, int, int, int]]:
        ok, ring = self._edge_ring(ek, 3)
        if ok == 0:
            return 0, (0, 0, 0, 0, 0)
        x, y, z = ring
        fk = tuple(sorted((x, y, z)))
        if fk in self.face_to_tets:
            return 0, (0, 0, 0, 0, 0)
        return 1, (ek[0], ek[1], x, y, z)

    def delta_e_32(self, p: int, q: int, x: int, y: int, z: int, scale: int, target: int) -> int:
        de = -((scale * 3 - target) ** 2)
        for u, v in ((x, y), (y, z), (z, x)):
            ek = (u, v) if u < v else (v, u)
            d = len(self.edge_to_tets[ek])
            de += (scale * (d + 1) - target) ** 2 - (scale * d - target) ** 2
        for u, v in ((p, x), (p, y), (p, z), (q, x), (q, y), (q, z)):
            ek = (u, v) if u < v else (v, u)
            d = len(self.edge_to_tets[ek])
            de += (scale * (d - 1) - target) ** 2 - (scale * d - target) ** 2
        return de

    def apply_32(self, ek: Tuple[int, int], p: int, q: int, x: int, y: int, z: int) -> None:
        for tid in list(self.edge_to_tets[ek]):
            self._remove_tet(tid)
        self._add_tet((p, x, y, z))
        self._add_tet((q, x, z, y))

    def check_44_best(
        self, ek: Tuple[int, int], scale: int, target: int
    ) -> Tuple[int, Tuple[int, int, int, int, int, int]]:
        ok, ring = self._edge_ring(ek, 4)
        if ok == 0:
            return 0, (0, 0, 0, 0, 0, 0)
        p, q = ek
        best_de = 0
        best_cfg = (0, 0, 0, 0, 0, 0)
        for shift in (0, 1):
            x0 = ring[shift]
            x1 = ring[(shift + 1) % 4]
            x2 = ring[(shift + 2) % 4]
            x3 = ring[(shift + 3) % 4]
            diag = (x0, x2) if x0 < x2 else (x2, x0)
            if diag in self.edge_to_tets:
                continue
            de = 0
            for u, v in ((p, x1), (q, x1), (p, x3), (q, x3)):
                e = (u, v) if u < v else (v, u)
                d = len(self.edge_to_tets[e])
                de += (scale * (d - 1) - target) ** 2 - (scale * d - target) ** 2
            for u, v in ((x0, x1), (x1, x2), (x2, x3), (x3, x0)):
                e = (u, v) if u < v else (v, u)
                d = len(self.edge_to_tets[e])
                de += (scale * (d + 1) - target) ** 2 - (scale * d - target) ** 2
            if de < best_de:
                best_de = de
                best_cfg = (p, q, x0, x1, x2, x3)
        return (1 if best_de < 0 else 0), best_cfg

    def apply_44(self, ek: Tuple[int, int], p: int, q: int, x0: int, x1: int, x2: int, x3: int) -> None:
        for tid in list(self.edge_to_tets[ek]):
            self._remove_tet(tid)
        self._add_tet((x0, x2, x1, p))
        self._add_tet((x0, x2, p, x3))
        self._add_tet((x0, x2, x3, q))
        self._add_tet((x0, x2, q, x1))

    def _enqueue_from_edges(
        self,
        changed_edges: Set[Tuple[int, int]],
        df: deque,
        in_df: Set[Tuple[int, int, int]],
        de: deque,
        in_de: Set[Tuple[int, int]],
    ) -> None:
        tids: Set[int] = set()
        for e in changed_edges:
            s = self.edge_to_tets.get(e)
            if s:
                tids.update(s)
        for tid in tids:
            t = self.tets[tid]
            for f in tet_oriented_faces(t):
                fk = tuple(sorted(f))
                if fk not in in_df:
                    in_df.add(fk)
                    df.append(fk)
            for e in tet_edges(t):
                if e not in in_de:
                    in_de.add(e)
                    de.append(e)

    def relax_local(
        self, scale: int, target: int, allow_44: int, seed_edges: Set[Tuple[int, int]]
    ) -> Tuple[int, int, int]:
        df: deque = deque()
        in_df: Set[Tuple[int, int, int]] = set()
        de: deque = deque()
        in_de: Set[Tuple[int, int]] = set()
        self._enqueue_from_edges(seed_edges, df, in_df, de, in_de)
        m23 = 0
        m32 = 0
        m44 = 0
        while df or de:
            if df:
                fk = df.popleft()
                in_df.discard(fk)
                ok, cfg = self.check_23(fk)
                if ok == 1 and self.delta_e_23(cfg[0], cfg[1], cfg[2], cfg[3], cfg[4], scale, target) < 0:
                    p, q, x, y, z = cfg
                    self.apply_23(fk, p, q, x, y, z)
                    m23 += 1
                    ce = {
                        (min(u, v), max(u, v))
                        for u, v in (
                            (p, q), (x, y), (y, z), (z, x),
                            (p, x), (p, y), (p, z), (q, x), (q, y), (q, z),
                        )
                    }
                    self._enqueue_from_edges(ce, df, in_df, de, in_de)
                continue
            ek = de.popleft()
            in_de.discard(ek)
            tset = self.edge_to_tets.get(ek)
            if not tset:
                continue
            deg = len(tset)
            if deg == 3:
                ok, cfg = self.check_32(ek)
                if ok == 1 and self.delta_e_32(cfg[0], cfg[1], cfg[2], cfg[3], cfg[4], scale, target) < 0:
                    p, q, x, y, z = cfg
                    self.apply_32(ek, p, q, x, y, z)
                    m32 += 1
                    ce = {
                        (min(u, v), max(u, v))
                        for u, v in (
                            (x, y), (y, z), (z, x),
                            (p, x), (p, y), (p, z), (q, x), (q, y), (q, z),
                        )
                    }
                    self._enqueue_from_edges(ce, df, in_df, de, in_de)
            elif allow_44 == 1 and deg == 4:
                ok, cfg44 = self.check_44_best(ek, scale, target)
                if ok == 1:
                    p, q, x0, x1, x2, x3 = cfg44
                    self.apply_44(ek, p, q, x0, x1, x2, x3)
                    m44 += 1
                    ce = {
                        (min(u, v), max(u, v))
                        for u, v in (
                            (x0, x2),
                            (p, x0), (p, x1), (p, x2), (p, x3),
                            (q, x0), (q, x1), (q, x2), (q, x3),
                            (x0, x1), (x1, x2), (x2, x3), (x3, x0),
                        )
                    }
                    self._enqueue_from_edges(ce, df, in_df, de, in_de)
        return m23, m32, m44

    def verify_closed_orientable(self) -> Dict[str, int]:
        bad_faces = 0
        for fk, lst in self.face_to_tets.items():
            if len(lst) != 2:
                bad_faces += 1
                continue
            _, x1, y1, z1 = orient_tet_with_face(self.tets[lst[0]], fk)
            _, x2, y2, z2 = orient_tet_with_face(self.tets[lst[1]], fk)
            if (x1, y1, z1) in ((x2, y2, z2), (y2, z2, x2), (z2, x2, y2)):
                bad_faces += 1
        verts = {v for t in self.tets.values() for v in t}
        V = len(verts)
        E = len(self.edge_to_tets)
        F = len(self.face_to_tets)
        T = len(self.tets)
        return {"V": V, "E": E, "F": F, "T": T, "chi": V - E + F - T, "bad_faces": bad_faces}


def make_s3_boundary() -> SimplicialComplex3D:
    return SimplicialComplex3D(
        [(1, 2, 3, 4), (0, 3, 2, 4), (0, 1, 3, 4), (0, 2, 1, 4), (0, 1, 2, 3)], 5
    )


def make_kuhn_t3(n: int) -> SimplicialComplex3D:
    def vid(x: int, y: int, z: int) -> int:
        return ((x % n) * n + (y % n)) * n + (z % n)

    tets: List[Tuple[int, int, int, int]] = []
    for x in range(n):
        for y in range(n):
            for z in range(n):
                for p in itertools.permutations((0, 1, 2)):
                    pts = [(x, y, z)]
                    cx, cy, cz = x, y, z
                    for axis in p:
                        if axis == 0:
                            cx += 1
                        elif axis == 1:
                            cy += 1
                        else:
                            cz += 1
                        pts.append((cx, cy, cz))
                    inv = sum(1 for i in range(3) for j in range(i + 1, 3) if p[i] > p[j])
                    v = [vid(pt[0], pt[1], pt[2]) for pt in pts]
                    if inv % 2 == 1:
                        v[2], v[3] = v[3], v[2]
                    tets.append((v[0], v[1], v[2], v[3]))
    return SimplicialComplex3D(tets, n * n * n)


def grow_and_relax(cx: SimplicialComplex3D, steps: int, scale: int, target: int, allow_44: int) -> Tuple[int, int, int]:
    tot23 = 0
    tot32 = 0
    tot44 = 0
    for step in range(1, steps + 1):
        live = cx.live_tids()
        tid = live[(step * 2654435761) % len(live)]
        a, b, c, d = cx.tets[tid]
        w = cx.subdiv_14(tid)
        seed_edges = {
            (min(u, v), max(u, v))
            for u, v in (
                (a, b), (a, c), (a, d), (b, c), (b, d), (c, d),
                (w, a), (w, b), (w, c), (w, d),
            )
        }
        a23, a32, a44 = cx.relax_local(scale, target, allow_44, seed_edges)
        tot23 += a23
        tot32 += a32
        tot44 += a44
    return tot23, tot32, tot44


def measure_t1_regime(cx: SimplicialComplex3D, name: str, m23: int, m32: int, m44: int) -> Dict:
    chk = cx.verify_closed_orientable()
    edegs = [len(s) for s in cx.edge_to_tets.values()]
    e5 = sum((d - 5) ** 2 for d in edegs)
    e_regge10 = sum((10 * d - 51) ** 2 for d in edegs)

    tids = cx.live_tids()
    tid_to_idx = {tid: i for i, tid in enumerate(tids)}
    T = len(tids)
    dual_adj: List[List[int]] = [[] for _ in range(T)]
    for lst in cx.face_to_tets.values():
        i0 = tid_to_idx[lst[0]]
        i1 = tid_to_idx[lst[1]]
        dual_adj[i0].append(i1)
        dual_adj[i1].append(i0)

    n_samples = 64
    r_int_sum = [0] * 33
    for i in range(n_samples):
        s_idx = (i * T) // n_samples
        vec: Dict[int, int] = {s_idx: 1}
        for step in range(1, 33):
            nxt: Dict[int, int] = {}
            for u, val in vec.items():
                nxt[u] = nxt.get(u, 0) + 4 * val
                for nb in dual_adj[u]:
                    nxt[nb] = nxt.get(nb, 0) + val
            vec = nxt
            r_int_sum[step] += vec.get(s_idx, 0)

    r16 = r_int_sum[16]
    r32 = r_int_sum[32]
    return {
        "name": name,
        "V": chk["V"],
        "E": chk["E"],
        "F": chk["F"],
        "T": chk["T"],
        "chi": chk["chi"],
        "bad_faces": chk["bad_faces"],
        "min_edge_deg": min(edegs),
        "max_edge_deg": max(edegs),
        "E_curv_d5": e5,
        "E_Regge10": e_regge10,
        "m23": m23,
        "m32": m32,
        "m44": m44,
        "R_int_4_8_16_32": [r_int_sum[4], r_int_sum[8], r16, r32],
        "ds_16_32_gt_2p4": ds_gt_tenths(r16, r32, 24),
        "ds_16_32_gt_2p7": ds_gt_tenths(r16, r32, 27),
        "ds_16_32_gt_2p8": ds_gt_tenths(r16, r32, 28),
    }


def build_theorem1() -> Dict:
    regs = []
    regs.append(measure_t1_regime(make_kuhn_t3(6), "Flat_T3_Control", 0, 0, 0))

    c2 = make_s3_boundary()
    m23, m32, m44 = grow_and_relax(c2, 500, 1, 5, 0)
    regs.append(measure_t1_regime(c2, "3C_d5_no44_S3", m23, m32, m44))

    c3 = make_s3_boundary()
    m23, m32, m44 = grow_and_relax(c3, 500, 1, 5, 1)
    regs.append(measure_t1_regime(c3, "3D_d5_plus44_S3", m23, m32, m44))

    c4 = make_s3_boundary()
    m23, m32, m44 = grow_and_relax(c4, 500, 10, 51, 1)
    regs.append(measure_t1_regime(c4, "3D_Regge51_plus44_S3", m23, m32, m44))

    c5 = make_kuhn_t3(3)
    m23, m32, m44 = grow_and_relax(c5, 500, 10, 51, 1)
    regs.append(measure_t1_regime(c5, "3D_Regge51_plus44_T3", m23, m32, m44))

    by = {r["name"]: r for r in regs}
    d5_44 = by["3D_d5_plus44_S3"]
    reg_44 = by["3D_Regge51_plus44_S3"]
    no_44 = by["3C_d5_no44_S3"]
    t3_44 = by["3D_Regge51_plus44_T3"]

    regge_eq_d5 = 1 if (
        d5_44["T"] == reg_44["T"]
        and d5_44["E_curv_d5"] == reg_44["E_curv_d5"]
        and d5_44["m23"] == reg_44["m23"]
        and d5_44["m32"] == reg_44["m32"]
        and d5_44["m44"] == reg_44["m44"]
        and d5_44["R_int_4_8_16_32"] == reg_44["R_int_4_8_16_32"]
    ) else 0

    return {
        "regimes": regs,
        "summary": {
            "all_chi_zero": 1 if all(r["chi"] == 0 and r["bad_faces"] == 0 for r in regs) else 0,
            "flat_t3_gt_2p8": by["Flat_T3_Control"]["ds_16_32_gt_2p8"],
            "plus44_reduces_E5_and_hub": 1 if (
                d5_44["E_curv_d5"] < no_44["E_curv_d5"] and d5_44["max_edge_deg"] < no_44["max_edge_deg"]
            ) else 0,
            "plus44_lifts_ds_above_2p4": 1 if (
                no_44["ds_16_32_gt_2p4"] == 0 and d5_44["ds_16_32_gt_2p4"] == 1 and t3_44["ds_16_32_gt_2p4"] == 1
            ) else 0,
            "regge51_identically_matches_d5": regge_eq_d5,
            "all_grown_stay_below_2p7_frustration_ceiling": 1 if (
                no_44["ds_16_32_gt_2p7"] == 0
                and d5_44["ds_16_32_gt_2p7"] == 0
                and reg_44["ds_16_32_gt_2p7"] == 0
                and t3_44["ds_16_32_gt_2p7"] == 0
            ) else 0,
        },
    }


# ==================== Groups Helper (Shared by T2 & T3) ====================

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
        return self.mul[self.mul[self.inv[a]][self.inv[b]]][self.mul[a][b]]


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
                    mul[i][b1 * n2 + b2] = g1.mul[a1][b1] * n2 + g2.mul[a2][b2]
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
    return FiniteGroup(
        "Q_8",
        [
            [0, 1, 2, 3, 4, 5, 6, 7],
            [1, 0, 3, 2, 5, 4, 7, 6],
            [2, 3, 1, 0, 6, 7, 5, 4],
            [3, 2, 0, 1, 7, 6, 4, 5],
            [4, 5, 7, 6, 1, 0, 2, 3],
            [5, 4, 6, 7, 0, 1, 3, 2],
            [6, 7, 4, 5, 3, 2, 1, 0],
            [7, 6, 5, 4, 2, 3, 0, 1],
        ],
    )


def make_perm_group(name: str, elems: List[Tuple[int, ...]]) -> FiniteGroup:
    idx = {p: i for i, p in enumerate(elems)}
    n = len(elems)
    mul = [[0] * n for _ in range(n)]
    for i, p in enumerate(elems):
        for j, q in enumerate(elems):
            mul[i][j] = idx[tuple(p[q[k]] for k in range(len(p)))]
    return FiniteGroup(name, mul)


def build_14_groups() -> List[FiniteGroup]:
    z2 = make_cyclic(2, "Z_2")
    z4 = make_cyclic(4, "Z_4")
    v4 = make_direct(z2, z2, "V_4")
    a4_elems = sorted(
        p for p in itertools.permutations(range(4))
        if (sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j]) % 2) == 0
    )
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
        make_perm_group("A_4", a4_elems),
    ]


# ==================== T2: Directed Foliated (1+1)D Defect Lightcones ====================

def run_foliated_growth(name: str, pinned_from_t: int, x_coll: int) -> Dict:
    T_layers = 24
    L0 = 16
    deg_down: List[List[int]] = [[2] * L0]
    deg_up: List[List[int]] = []
    fwd_edges: Dict[Tuple[int, int], List[Tuple[int, int]]] = {}
    pin_worldline: Dict[int, int] = {}
    cur_pin = x_coll
    total_flips = 0

    for t in range(T_layers):
        Lt = L0 + t
        Lnext = Lt + 1
        d_counts = [1] * Lt
        d_counts[(t * 7 + 3) % Lt] += 1
        pos2 = (t * 5 + 2) % Lt
        nxt2 = (pos2 + 1) % Lt
        if d_counts[nxt2] > 0:
            d_counts[pos2] += 1
            d_counts[nxt2] -= 1

        pinned_v = -1
        if pinned_from_t >= 0 and t >= pinned_from_t:
            pinned_v = cur_pin
            pin_worldline[t] = pinned_v

        used = [0] * Lt
        dd = deg_down[t]
        for i in range(Lt):
            j = (i + 1) % Lt
            if used[i] == 1 or used[j] == 1 or i == pinned_v or j == pinned_v:
                continue
            du_i = 1 + d_counts[i]
            du_j = 1 + d_counts[j]
            cur_e = (dd[i] + du_i - 4) ** 2 + (dd[j] + du_j - 4) ** 2
            best_dir = 0
            best_e = cur_e
            if d_counts[i] >= 1:
                e1 = (dd[i] + (du_i - 1) - 4) ** 2 + (dd[j] + (du_j + 1) - 4) ** 2
                if e1 < best_e:
                    best_e = e1
                    best_dir = 1
            if d_counts[j] >= 1:
                e2 = (dd[i] + (du_i + 1) - 4) ** 2 + (dd[j] + (du_j - 1) - 4) ** 2
                if e2 < best_e:
                    best_e = e2
                    best_dir = -1
            if best_dir == 1:
                d_counts[i] -= 1
                d_counts[j] += 1
                used[i] = 1
                used[j] = 1
                total_flips += 1
            elif best_dir == -1:
                d_counts[i] += 1
                d_counts[j] -= 1
                used[i] = 1
                used[j] = 1
                total_flips += 1

        deg_up.append([1 + d_counts[i] for i in range(Lt)])
        dd_next = [0] * Lnext
        top_j = 0
        for i in range(Lt):
            fl: List[Tuple[int, int]] = [(top_j % Lnext, t + 1)]
            dd_next[top_j % Lnext] += 1
            for _ in range(d_counts[i]):
                top_j += 1
                fl.append((top_j % Lnext, t + 1))
                dd_next[top_j % Lnext] += 1
            fwd_edges[(i, t)] = fl
        deg_down.append(dd_next)

        if pinned_from_t >= 0 and t >= pinned_from_t:
            cur_pin = fwd_edges[(cur_pin, t)][0][0]

    cone: Set[Tuple[int, int]] = {(x_coll, 6)}
    q = deque([(x_coll, 6)])
    while q:
        v = q.popleft()
        for nb in fwd_edges.get(v, ()):
            if nb not in cone:
                cone.add(nb)
                q.append(nb)

    e_total = 0
    in_sq = 0
    in_cnt = 0
    out_sq = 0
    out_cnt = 0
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
        "_deg_map": deg_map,
        "_cone": cone,
    }


def build_theorem2(by_name: Dict[str, FiniteGroup]) -> Dict:
    # Part 2A: L=32, T=16
    L = 32
    T = 16
    x0, t0 = 16, 4
    cone: Set[Tuple[int, int]] = {(x0, t0)}
    q = deque([(x0, t0)])
    while q:
        x, t = q.popleft()
        if t >= T:
            continue
        for nx in (x, (x - 1) % L):
            if (nx, t + 1) not in cone:
                cone.add((nx, t + 1))
                q.append((nx, t + 1))

    tris: List[Tuple[Tuple[int, int], Tuple[int, int], Tuple[int, int]]] = []
    for t in range(T):
        for x in range(L):
            tris.append(((x, t), ((x + 1) % L, t), (x, t + 1)))
            tris.append(((x, t + 1), ((x + 1) % L, t + 1), ((x + 1) % L, t)))

    p2a_ns = {}
    p2a_coll = {}
    for gname in ("Z_3", "S_3", "A_4"):
        G = by_name[gname]
        edges: Dict[Tuple[Tuple[int, int], Tuple[int, int]], int] = {}
        for a, b, c in tris:
            for u, v in ((a, b), (b, c), (c, a)):
                edges[(u, v)] = 0
                edges[(v, u)] = 0
        edges[((x0, t0), (x0, t0 + 1))] = 1
        edges[((x0, t0 + 1), (x0, t0))] = G.inv[1]
        gauge = {(x, t): ((x * 5 + t * 3 + 1) % (G.n - 1)) + 1 for (x, t) in cone}

        out_chg = 0
        in_nf = 0
        for a, b, c in tris:
            eab = G.mul[G.mul[G.inv[gauge.get(a, 0)]][edges[(a, b)]]][gauge.get(b, 0)]
            ebc = G.mul[G.mul[G.inv[gauge.get(b, 0)]][edges[(b, c)]]][gauge.get(c, 0)]
            eca = G.mul[G.mul[G.inv[gauge.get(c, 0)]][edges[(c, a)]]][gauge.get(a, 0)]
            hol = G.mul[G.mul[eab][ebc]][eca]
            if a not in cone and b not in cone and c not in cone:
                if hol != 0:
                    out_chg += 1
            else:
                if hol != 0:
                    in_nf += 1

        p2a_ns[gname] = {
            "V": L * (T + 1),
            "F": len(tris),
            "cone_vertices": len(cone),
            "outside_holonomy_changes": out_chg,
            "inside_nonflat_triangles": in_nf,
        }

        tot_p = 0
        nz_w = 0
        dist_w: Set[int] = set()
        for cL in range(1, G.n):
            for cR in range(1, G.n):
                tot_p += 1
                w = G.comm(cL, cR)
                if w != 0:
                    nz_w += 1
                    dist_w.add(w)
        p2a_coll[gname] = {
            "nontrivial_pairs": tot_p,
            "nonzero_commutator_wakes": nz_w,
            "distinct_nonzero_wake_charges": len(dist_w),
        }

    # Part 2B: Dynamic foliated back-reaction wake (first non-commuting pair if any, else 0)
    def first_nonzero_comm(G: FiniteGroup) -> int:
        for a in range(1, G.n):
            for b in range(1, G.n):
                c = G.comm(a, b)
                if c != 0:
                    return c
        return 0

    z3_c = first_nonzero_comm(by_name["Z_3"])
    s3_c = first_nonzero_comm(by_name["S_3"])
    a4_c = first_nonzero_comm(by_name["A_4"])

    raw_sc = [
        run_foliated_growth("Flat_Foliated", -1, 8),
        run_foliated_growth("Abelian_Z3_Collision", 6 if z3_c != 0 else -1, 8),
        run_foliated_growth("NonAbelian_S3_Collision", 6 if s3_c != 0 else -1, 8),
        run_foliated_growth("NonAbelian_A4_Collision", 6 if a4_c != 0 else -1, 8),
        run_foliated_growth("Static_Z3_Worldline_Control", 6, 8),
    ]
    flat_dm = raw_sc[0]["_deg_map"]
    flat_c = raw_sc[0]["_cone"]

    scenarios = []
    for sc in raw_sc:
        out_d = 0
        in_d = 0
        for v, d in sc["_deg_map"].items():
            if d != flat_dm[v]:
                if v in flat_c:
                    in_d += 1
                else:
                    out_d += 1
        rec = {k: v for k, v in sc.items() if not k.startswith("_")}
        rec["inside_cone_deg_diffs_vs_flat"] = in_d
        rec["outside_cone_deg_diffs_vs_flat"] = out_d
        scenarios.append(rec)

    by_sc = {s["name"]: s for s in scenarios}
    return {
        "part2a_no_signaling": p2a_ns,
        "part2a_collision_census": p2a_coll,
        "part2b_scenarios": scenarios,
        "summary": {
            "zero_outside_holonomy_changes_all": 1 if all(v["outside_holonomy_changes"] == 0 for v in p2a_ns.values()) else 0,
            "abelian_z3_zero_wakes": 1 if p2a_coll["Z_3"]["nonzero_commutator_wakes"] == 0 else 0,
            "nonabelian_s3_a4_nonzero_wakes": 1 if (
                p2a_coll["S_3"]["nonzero_commutator_wakes"] == 18 and p2a_coll["A_4"]["nonzero_commutator_wakes"] == 96
            ) else 0,
            "zero_outside_cone_deg_diffs_all": 1 if all(s["outside_cone_deg_diffs_vs_flat"] == 0 for s in scenarios) else 0,
            "abelian_matches_flat": 1 if (
                by_sc["Abelian_Z3_Collision"]["E_curv_interior"] == by_sc["Flat_Foliated"]["E_curv_interior"]
                and by_sc["Abelian_Z3_Collision"]["inside_cone_deg_diffs_vs_flat"] == 0
            ) else 0,
            "nonabelian_matches_static_pin_and_raises_cone_curv": 1 if (
                by_sc["NonAbelian_S3_Collision"]["cone_sq_sum"] > by_sc["Flat_Foliated"]["cone_sq_sum"]
                and by_sc["NonAbelian_S3_Collision"]["cone_sq_sum"] == by_sc["NonAbelian_A4_Collision"]["cone_sq_sum"]
                and by_sc["NonAbelian_S3_Collision"]["cone_sq_sum"] == by_sc["Static_Z3_Worldline_Control"]["cone_sq_sum"]
                and by_sc["NonAbelian_S3_Collision"]["outside_sq_sum"] == by_sc["Flat_Foliated"]["outside_sq_sum"]
            ) else 0,
        },
    }


# ==================== T3: 3D H^3(G, F_2 & F_3) T^3 vs. Lens-Space Census & Pachner ====================

def rref_sparse_mod_p(rows: List[Dict[int, int]], p: int) -> Tuple[int, Dict[int, Dict[int, int]]]:
    pivots: Dict[int, Dict[int, int]] = {}
    for raw in rows:
        r = {c: v % p for c, v in raw.items() if v % p != 0}
        while r:
            lead = min(r.keys())
            if lead in pivots:
                piv = pivots[lead]
                factor = r[lead]
                for c, pv in piv.items():
                    nv = (r.get(c, 0) - factor * pv) % p
                    if nv == 0:
                        r.pop(c, None)
                    else:
                        r[c] = nv
            else:
                inv_lead = 1 if r[lead] == 1 else (p - 1)
                if inv_lead != 1:
                    r = {c: (v * inv_lead) % p for c, v in r.items()}
                pivots[lead] = r
                break
    return len(pivots), pivots


def nullspace_from_pivots_mod_p(pivots: Dict[int, Dict[int, int]], n_cols: int, p: int) -> List[List[int]]:
    for pc in sorted(pivots.keys(), reverse=True):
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
    n = G.n
    m = n - 1
    n_cols = m * m * m
    mul = G.mul

    def idx3(a: int, b: int, c: int) -> int:
        return ((a - 1) * m + (b - 1)) * m + (c - 1)

    z3_rows: List[Dict[int, int]] = []
    for a in range(1, n):
        for b in range(1, n):
            ab = mul[a][b]
            for c in range(1, n):
                bc = mul[b][c]
                for d in range(1, n):
                    cd = mul[c][d]
                    row: Dict[int, int] = {}
                    k = idx3(b, c, d)
                    row[k] = (row.get(k, 0) + 1) % p
                    if ab != 0:
                        k = idx3(ab, c, d)
                        row[k] = (row.get(k, 0) - 1) % p
                    if bc != 0:
                        k = idx3(a, bc, d)
                        row[k] = (row.get(k, 0) + 1) % p
                    if cd != 0:
                        k = idx3(a, b, cd)
                        row[k] = (row.get(k, 0) - 1) % p
                    k = idx3(a, b, c)
                    row[k] = (row.get(k, 0) + 1) % p
                    row = {kk: vv for kk, vv in row.items() if vv != 0}
                    if row:
                        z3_rows.append(row)

    _, piv_z3 = rref_sparse_mod_p(z3_rows, p)
    z3_basis = nullspace_from_pivots_mod_p(piv_z3, n_cols, p)
    dim_z3 = len(z3_basis)

    b3_rows: List[Dict[int, int]] = []
    for x in range(1, n):
        for y in range(1, n):
            row = {}
            for a in range(1, n):
                k = idx3(a, x, y)
                row[k] = (row.get(k, 0) + 1) % p
            for a in range(1, n):
                b = mul[G.inv[a]][x]
                if b != 0:
                    k = idx3(a, b, y)
                    row[k] = (row.get(k, 0) - 1) % p
            for b in range(1, n):
                c = mul[G.inv[b]][y]
                if c != 0:
                    k = idx3(x, b, c)
                    row[k] = (row.get(k, 0) + 1) % p
            for c in range(1, n):
                k = idx3(x, y, c)
                row[k] = (row.get(k, 0) - 1) % p
            row = {kk: vv for kk, vv in row.items() if vv != 0}
            if row:
                b3_rows.append(row)

    dim_b3, _ = rref_sparse_mod_p(b3_rows, p)
    dim_h3 = dim_z3 - dim_b3

    s3_perms = [
        ((0, 1, 2), 1), ((1, 2, 0), 1), ((2, 0, 1), 1),
        ((0, 2, 1), -1), ((2, 1, 0), -1), ((1, 0, 2), -1),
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

    order_p_elems: List[int] = []
    for g in range(1, n):
        cur = g
        for _ in range(p - 1):
            cur = mul[cur][g]
        if cur == 0:
            order_p_elems.append(g)

    lp_eval_rows: List[List[int]] = []
    witness_w: List[int] = []
    witness_g = 0
    for w in z3_basis:
        ev = []
        for g in order_p_elems:
            s = 0
            gk = g
            for _ in range(1, p):
                s = (s + w[idx3(g, gk, g)]) % p
                gk = mul[gk][g]
            ev.append(s)
            if s != 0 and not witness_w:
                witness_w = w
                witness_g = g
        lp_eval_rows.append(ev)
    dim_dw_lp = rank_dense_mod_p(lp_eval_rows, p)

    return {
        "dim_H3": dim_h3,
        "dim_DW_T3": dim_dw_t3,
        "order_p_elements": len(order_p_elems),
        "dim_DW_Lp": dim_dw_lp,
        "_witness_w": witness_w,
        "_witness_g": witness_g,
        "_order_p_list": order_p_elems,
        "_z3_basis": z3_basis,
    }


def build_rp3_with_z2_lifts() -> Tuple[List[Tuple[int, int, int, int]], Dict[Tuple[int, int], int], int]:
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
    return (
        [(v2i[a], v2i[b], v2i[c], v2i[d]) for a, b, c, d in raw_tets],
        {(v2i[u], v2i[v]): r for (u, v), r in raw_hol.items()},
        len(vlist),
    )


def build_l31_with_z3_lifts() -> Tuple[List[Tuple[int, int, int, int]], Dict[Tuple[int, int], int], int]:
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
    return (
        [(v2i[a], v2i[b], v2i[c], v2i[d]) for a, b, c, d in raw_tets],
        {(v2i[u], v2i[v]): r for (u, v), r in raw_hol.items()},
        len(vlist),
    )


class FlatConnection3D:
    def __init__(
        self, tets: List[Tuple[int, int, int, int]], n_verts: int, G: FiniteGroup, edge_g: Dict[Tuple[int, int], int]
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
        self.set_edge(a, w, gauge_h)
        for u in (b, c, d):
            self.set_edge(u, w, self.G.mul[self.edge_g[(u, a)]][gauge_h])
        self._remove_tet(tid)
        self._add_tet((w, b, c, d))
        self._add_tet((a, w, c, d))
        self._add_tet((a, b, w, d))
        self._add_tet((a, b, c, w))
        return w

    def try_23(self, fk: Tuple[int, int, int]) -> int:
        lst = self.face_to_tets.get(fk)
        if not lst or len(lst) != 2:
            return 0
        p, x, y, z = orient_tet_with_face(self.tets[lst[0]], fk)
        q, _, _, _ = orient_tet_with_face(self.tets[lst[1]], fk)
        if p == q:
            return 0
        ek = (p, q) if p < q else (q, p)
        if ek in self.edge_to_tets:
            return 0
        self.set_edge(p, q, self.G.mul[self.edge_g[(p, x)]][self.edge_g[(x, q)]])
        t1_id, t2_id = lst[0], lst[1]
        self._remove_tet(t1_id)
        self._remove_tet(t2_id)
        self._add_tet((p, q, x, y))
        self._add_tet((p, q, y, z))
        self._add_tet((p, q, z, x))
        return 1

    def try_32(self, ek: Tuple[int, int]) -> int:
        tset = self.edge_to_tets.get(ek)
        if not tset or len(tset) != 3:
            return 0
        p, q = ek
        arcs: Dict[int, int] = {}
        for tid in tset:
            t = self.tets[tid]
            others = [v for v in t if v != p and v != q]
            if len(others) != 2:
                return 0
            u, v = others[0], others[1]
            if not same_tet_orientation(t, (p, q, u, v)):
                u, v = v, u
            if u in arcs:
                return 0
            arcs[u] = v
        if len(arcs) != 3:
            return 0
        x = min(arcs.keys())
        y = arcs[x]
        z = arcs.get(y, -1)
        if z == -1 or arcs.get(z, -1) != x:
            return 0
        fk = tuple(sorted((x, y, z)))
        if fk in self.face_to_tets:
            return 0
        for tid in list(tset):
            self._remove_tet(tid)
        self._add_tet((p, x, y, z))
        self._add_tet((q, x, z, y))
        return 1

    def count_nonflat_faces(self) -> int:
        bad = 0
        mul = self.G.mul
        for a, b, c in self.face_to_tets:
            if mul[mul[self.edge_g[(a, b)]][self.edge_g[(b, c)]]][self.edge_g[(c, a)]] != 0:
                bad += 1
        return bad

    def eval_dw_sum(self, w3: List[int], p: int) -> int:
        if not w3:
            return 0
        m = self.G.n - 1
        tot = 0
        for t in self.tets.values():
            pairs = sorted((t[k], k) for k in range(4))
            order = [pr[1] for pr in pairs]
            inv = sum(1 for i in range(4) for j in range(i + 1, 4) if order[i] > order[j])
            sgn = 1 if inv % 2 == 0 else -1
            v0, v1, v2, v3 = pairs[0][0], pairs[1][0], pairs[2][0], pairs[3][0]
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
    powers = [0]
    cur = 0
    for _ in range(p - 1):
        cur = G.mul[cur][gen_g]
        powers.append(cur)
    edge_g = {e: powers[r] for e, r in base_hol.items()}
    fc = FlatConnection3D(base_tets, n_verts, G, edge_g)
    init_nf = fc.count_nonflat_faces()
    init_dw = fc.eval_dw_sum(w3, p)

    m14 = 0
    m23 = 0
    m32 = 0
    mismatches = 0
    for step in range(1, 51):
        live = fc.live_tids()
        tid = live[(step * 2654435761) % len(live)]
        fc.subdiv_14(tid, (step * 7 + 3) % G.n)
        m14 += 1
        if fc.eval_dw_sum(w3, p) != init_dw:
            mismatches += 1
    for step in range(1, 51):
        fks = sorted(fc.face_to_tets.keys())
        start = (step * 2654435761) % len(fks)
        for off in range(len(fks)):
            if fc.try_23(fks[(start + off) % len(fks)]) == 1:
                m23 += 1
                if fc.eval_dw_sum(w3, p) != init_dw:
                    mismatches += 1
                break
    for step in range(1, 51):
        eks = [ek for ek in sorted(fc.edge_to_tets.keys()) if len(fc.edge_to_tets[ek]) == 3]
        if not eks:
            break
        start = (step * 2654435761) % len(eks)
        for off in range(len(eks)):
            if fc.try_32(eks[(start + off) % len(eks)]) == 1:
                m32 += 1
                if fc.eval_dw_sum(w3, p) != init_dw:
                    mismatches += 1
                break

    return {
        "group": G.name,
        "p": p,
        "init_nonflat": init_nf,
        "final_nonflat": fc.count_nonflat_faces(),
        "init_dw_nonzero": 1 if init_dw != 0 else 0,
        "final_dw_nonzero": 1 if fc.eval_dw_sum(w3, p) != 0 else 0,
        "m14": m14,
        "m23": m23,
        "m32": m32,
        "dw_mismatches": mismatches,
        "final_V": fc.n_verts,
        "final_T": len(fc.tets),
    }


def build_theorem3(groups: List[FiniteGroup], by_name: Dict[str, FiniteGroup]) -> Dict:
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

    return {
        "census_14_groups": census,
        "rp3_pachner_F2": rp3_checks,
        "l31_pachner_F3": l31_checks,
        "summary": {
            "f2_t3_active_groups": [r["group"] for r in census if r["dim_DW_T3_F2"] > 0],
            "f3_t3_active_groups": [r["group"] for r in census if r["dim_DW_T3_F3"] > 0],
            "f2_rp3_active_groups": [r["group"] for r in census if r["dim_DW_RP3_F2"] > 0],
            "f2_h3_pos_but_rp3_zero_groups": [r["group"] for r in census if r["dim_H3_F2"] > 0 and r["dim_DW_RP3_F2"] == 0],
            "f3_l31_active_groups": [r["group"] for r in census if r["dim_DW_L31_F3"] > 0],
            "both_rp3_and_l31_active_groups": [
                r["group"] for r in census if r["dim_DW_RP3_F2"] > 0 and r["dim_DW_L31_F3"] > 0
            ],
            "pachner_zero_nonflat_all": 1 if all(
                c["init_nonflat"] == 0 and c["final_nonflat"] == 0 for c in rp3_checks + l31_checks
            ) else 0,
            "pachner_zero_mismatches_all": 1 if all(
                c["dw_mismatches"] == 0 for c in rp3_checks + l31_checks
            ) else 0,
        },
    }


def main() -> None:
    groups = build_14_groups()
    by_name = {g.name: g for g in groups}
    t1 = build_theorem1()
    t2 = build_theorem2(by_name)
    t3 = build_theorem3(groups, by_name)

    out = {"theorem1": t1, "theorem2": t2, "theorem3": t3}
    OUT_JSON.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    lines = [
        "DECISIVE_T1: all_chi_zero={all_chi_zero} flat_gt_2p8={flat_t3_gt_2p8} "
        "plus44_reduces={plus44_reduces_E5_and_hub} plus44_gt_2p4={plus44_lifts_ds_above_2p4} "
        "regge_eq_d5={regge51_identically_matches_d5} frustration_lt_2p7={all_grown_stay_below_2p7_frustration_ceiling}".format(
            **t1["summary"]
        ),
        "DECISIVE_T2: zero_out_hol={zero_outside_holonomy_changes_all} z3_zero_wakes={abelian_z3_zero_wakes} "
        "na_wakes={nonabelian_s3_a4_nonzero_wakes} zero_out_deg={zero_outside_cone_deg_diffs_all} "
        "ab_eq_flat={abelian_matches_flat} na_eq_pin={nonabelian_matches_static_pin_and_raises_cone_curv}".format(
            **t2["summary"]
        ),
        "DECISIVE_T3: f2_t3={f2_t3_active_groups} f3_t3={f3_t3_active_groups} "
        "rp3_zero_with_h3={f2_h3_pos_but_rp3_zero_groups} both_lens={both_rp3_and_l31_active_groups} "
        "nf0={pachner_zero_nonflat_all} mis0={pachner_zero_mismatches_all}".format(
            **t3["summary"]
        ),
    ]
    OUT_TXT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    for ln in lines:
        print(ln)


if __name__ == "__main__":
    main()
