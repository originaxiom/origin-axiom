#!/usr/bin/env python3
"""QHC-7 Probe 1: Attacking the 3D Frustration Wall (+4-4 Flips, Exact Regge 5.1, & T^3 Growth).

Pure-listening Notebook Room script (Guardrails 7-11, zero experimental asserts):
Compares five zero-parameter 3D orientable simplicial regimes side-by-side (T >= 1,000):
  1. Flat_T3_Control       (6x6x6 periodic Kuhn T^3: V=216, E=1,512, F=2,592, T=1,296, chi=0)
  2. 3C_d5_no44_S3         (QHC-6 baseline: S^3, 500 1-4 + 2-3/3-2 E_curv(5) smoothing)
  3. 3D_d5_plus44_S3       (S^3, 500 1-4 + 2-3/3-2/4-4 E_curv(5) smoothing)
  4. 3D_Regge51_plus44_S3  (S^3, 500 1-4 + 2-3/3-2/4-4 E_Regge10=(10*d-51)^2 smoothing)
  5. 3D_Regge51_plus44_T3  (3x3x3 Kuhn T^3 + 500 1-4 + 2-3/3-2/4-4 E_Regge10 smoothing)
"""

import itertools
import json
import math
import pathlib
import time
from collections import deque
from typing import Dict, List, Set, Tuple

OUT_PATH = pathlib.Path(__file__).resolve().parent.joinpath("probe1_raw.json")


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
    """Closed orientable 3D simplicial complex supporting 1-4, 2-3, 3-2, and 4-4 bistellar moves."""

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
            fk = tuple(sorted(f))
            self.face_to_tets.setdefault(fk, []).append(tid)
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

    def check_23(self, fk: Tuple[int, int, int]) -> Tuple[bool, Tuple[int, int, int, int, int]]:
        lst = self.face_to_tets.get(fk)
        if not lst or len(lst) != 2:
            return False, (0, 0, 0, 0, 0)
        t1 = self.tets[lst[0]]
        t2 = self.tets[lst[1]]
        p, x, y, z = orient_tet_with_face(t1, fk)
        q, _, _, _ = orient_tet_with_face(t2, fk)
        if p == q:
            return False, (0, 0, 0, 0, 0)
        ek = (p, q) if p < q else (q, p)
        if ek in self.edge_to_tets:
            return False, (0, 0, 0, 0, 0)
        return True, (p, q, x, y, z)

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

    def _edge_ring(self, ek: Tuple[int, int], expected_len: int) -> Tuple[bool, List[int]]:
        tset = self.edge_to_tets.get(ek)
        if not tset or len(tset) != expected_len:
            return False, []
        p, q = ek
        arcs: Dict[int, int] = {}
        for tid in tset:
            t = self.tets[tid]
            others = [v for v in t if v != p and v != q]
            if len(others) != 2:
                return False, []
            u, v = others[0], others[1]
            if not same_tet_orientation(t, (p, q, u, v)):
                u, v = v, u
            if u in arcs:
                return False, []
            arcs[u] = v
        if len(arcs) != expected_len:
            return False, []
        start = min(arcs.keys())
        ring = [start]
        cur = arcs[start]
        while cur != start and len(ring) <= expected_len:
            ring.append(cur)
            cur = arcs.get(cur, -1)
        if cur != start or len(ring) != expected_len or len(set(ring)) != expected_len:
            return False, []
        return True, ring

    def check_32(self, ek: Tuple[int, int]) -> Tuple[bool, Tuple[int, int, int, int, int]]:
        ok, ring = self._edge_ring(ek, 3)
        if not ok:
            return False, (0, 0, 0, 0, 0)
        x, y, z = ring
        fk = tuple(sorted((x, y, z)))
        if fk in self.face_to_tets:
            return False, (0, 0, 0, 0, 0)
        return True, (ek[0], ek[1], x, y, z)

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
        tids = list(self.edge_to_tets[ek])
        for tid in tids:
            self._remove_tet(tid)
        self._add_tet((p, x, y, z))
        self._add_tet((q, x, z, y))

    def check_44_best(
        self, ek: Tuple[int, int], scale: int, target: int
    ) -> Tuple[bool, int, Tuple[int, int, int, int, int, int]]:
        """Check both diagonals of a degree-4 edge octahedron and return the best strictly decreasing 4-4 move."""
        ok, ring = self._edge_ring(ek, 4)
        if not ok:
            return False, 0, (0, 0, 0, 0, 0, 0)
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
        return (best_de < 0), best_de, best_cfg

    def apply_44(self, ek: Tuple[int, int], p: int, q: int, x0: int, x1: int, x2: int, x3: int) -> None:
        tids = list(self.edge_to_tets[ek])
        for tid in tids:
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
        self, scale: int, target: int, allow_44: bool, seed_edges: Set[Tuple[int, int]]
    ) -> Tuple[int, int, int]:
        """Exact local-queue relaxation to global quiescence under strictly energy-decreasing 2-3, 3-2, (and optional 4-4) moves."""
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
                if ok and self.delta_e_23(*cfg, scale, target) < 0:
                    p, q, x, y, z = cfg
                    self.apply_23(fk, p, q, x, y, z)
                    m23 += 1
                    ce = {
                        (min(u, v), max(u, v))
                        for u, v in (
                            (p, q),
                            (x, y), (y, z), (z, x),
                            (p, x), (p, y), (p, z),
                            (q, x), (q, y), (q, z),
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
                if ok and self.delta_e_32(*cfg, scale, target) < 0:
                    p, q, x, y, z = cfg
                    self.apply_32(ek, p, q, x, y, z)
                    m32 += 1
                    ce = {
                        (min(u, v), max(u, v))
                        for u, v in (
                            (x, y), (y, z), (z, x),
                            (p, x), (p, y), (p, z),
                            (q, x), (q, y), (q, z),
                        )
                    }
                    self._enqueue_from_edges(ce, df, in_df, de, in_de)
            elif allow_44 and deg == 4:
                ok, _, cfg44 = self.check_44_best(ek, scale, target)
                if ok:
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
            t1 = self.tets[lst[0]]
            t2 = self.tets[lst[1]]
            _, x1, y1, z1 = orient_tet_with_face(t1, fk)
            _, x2, y2, z2 = orient_tet_with_face(t2, fk)
            # Induced orientations must be opposite
            if (x1, y1, z1) in ((x2, y2, z2), (y2, z2, x2), (z2, x2, y2)):
                bad_faces += 1
        verts = {v for t in self.tets.values() for v in t}
        V = len(verts)
        E = len(self.edge_to_tets)
        F = len(self.face_to_tets)
        T = len(self.tets)
        return {"V": V, "E": E, "F": F, "T": T, "chi": V - E + F - T, "bad_faces": bad_faces}


def make_s3_boundary_simplex4() -> SimplicialComplex3D:
    tets = [
        (1, 2, 3, 4),
        (0, 3, 2, 4),
        (0, 1, 3, 4),
        (0, 2, 1, 4),
        (0, 1, 2, 3),
    ]
    return SimplicialComplex3D(tets, 5)


def make_kuhn_t3(n: int) -> SimplicialComplex3D:
    def vid(x: int, y: int, z: int) -> int:
        return ((x % n) * n + (y % n)) * n + (z % n)

    tets: List[Tuple[int, int, int, int]] = []
    perms = list(itertools.permutations((0, 1, 2)))
    for x in range(n):
        for y in range(n):
            for z in range(n):
                for p in perms:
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
                    v = [vid(*pt) for pt in pts]
                    if inv % 2 == 1:
                        v[2], v[3] = v[3], v[2]
                    tets.append((v[0], v[1], v[2], v[3]))
    return SimplicialComplex3D(tets, n * n * n)


def measure_3d_complex(cx: SimplicialComplex3D, name: str, m23: int, m32: int, m44: int) -> Dict:
    chk = cx.verify_closed_orientable()
    edegs = [len(s) for s in cx.edge_to_tets.values()]
    e5 = sum((d - 5) ** 2 for d in edegs)
    e_regge10 = sum((10 * d - 51) ** 2 for d in edegs)

    # Dual graph adjacency (exact 4-regular)
    tids = cx.live_tids()
    tid_to_idx = {tid: i for i, tid in enumerate(tids)}
    T = len(tids)
    dual_adj: List[List[int]] = [[] for _ in range(T)]
    for lst in cx.face_to_tets.values():
        i0 = tid_to_idx[lst[0]]
        i1 = tid_to_idx[lst[1]]
        dual_adj[i0].append(i1)
        dual_adj[i1].append(i0)

    # Exact integer lazy walk (T_lazy = (4I + A) / 8) over 64 evenly-spaced dual tetrahedra
    n_samples = 64
    sample_idxs = [(i * T) // n_samples for i in range(n_samples)]
    r_int_sum = [0] * 33
    for s_idx in sample_idxs:
        vec: Dict[int, int] = {s_idx: 1}
        for step in range(1, 33):
            nxt: Dict[int, int] = {}
            for u, val in vec.items():
                nxt[u] = nxt.get(u, 0) + 4 * val
                for nb in dual_adj[u]:
                    nxt[nb] = nxt.get(nb, 0) + val
            vec = nxt
            r_int_sum[step] += vec.get(s_idx, 0)

    def ds_window(s1: int, s2: int) -> float:
        # P(s) = r_int_sum[s] / (n_samples * 8^s)
        # P(s2) / P(s1) = (r_int_sum[s2] / r_int_sum[s1]) * 8^(s1 - s2)
        ratio = (r_int_sum[s2] / r_int_sum[s1]) * (8.0 ** (s1 - s2))
        return -2.0 * math.log2(ratio)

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
        "R_int_sum_4_8_16_32": [r_int_sum[4], r_int_sum[8], r_int_sum[16], r_int_sum[32]],
        "ds_4_8": round(ds_window(4, 8), 6),
        "ds_8_16": round(ds_window(8, 16), 6),
        "ds_16_32": round(ds_window(16, 32), 6),
    }


def grow_and_relax(cx: SimplicialComplex3D, steps: int, scale: int, target: int, allow_44: bool) -> Tuple[int, int, int]:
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


def main() -> None:
    t0 = time.time()
    results = []

    cx1 = make_kuhn_t3(6)
    results.append(measure_3d_complex(cx1, "Flat_T3_Control", 0, 0, 0))

    cx2 = make_s3_boundary_simplex4()
    m23, m32, m44 = grow_and_relax(cx2, 500, 1, 5, False)
    results.append(measure_3d_complex(cx2, "3C_d5_no44_S3", m23, m32, m44))

    cx3 = make_s3_boundary_simplex4()
    m23, m32, m44 = grow_and_relax(cx3, 500, 1, 5, True)
    results.append(measure_3d_complex(cx3, "3D_d5_plus44_S3", m23, m32, m44))

    cx4 = make_s3_boundary_simplex4()
    m23, m32, m44 = grow_and_relax(cx4, 500, 10, 51, True)
    results.append(measure_3d_complex(cx4, "3D_Regge51_plus44_S3", m23, m32, m44))

    cx5 = make_kuhn_t3(3)
    m23, m32, m44 = grow_and_relax(cx5, 500, 10, 51, True)
    results.append(measure_3d_complex(cx5, "3D_Regge51_plus44_T3", m23, m32, m44))

    out = {"elapsed_sec": round(time.time() - t0, 3), "regimes": results}
    OUT_PATH.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    for r in results:
        print(
            f"{r['name']:22s} V={r['V']:4d} T={r['T']:4d} chi={r['chi']} bad={r['bad_faces']} "
            f"edeg=[{r['min_edge_deg']},{r['max_edge_deg']}] E5={r['E_curv_d5']:5d} EReg={r['E_Regge10']:7d} "
            f"m=({r['m23']},{r['m32']},{r['m44']}) ds=({r['ds_4_8']:.4f},{r['ds_8_16']:.4f},{r['ds_16_32']:.4f})"
        )


if __name__ == "__main__":
    main()
