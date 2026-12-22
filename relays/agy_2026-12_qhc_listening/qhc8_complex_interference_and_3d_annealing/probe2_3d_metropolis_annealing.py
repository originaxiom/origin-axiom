#!/usr/bin/env python3
"""QHC-8 Probe 2: Explicitly Priced Finite-Temperature Metropolis 3D Pachner Annealing.

Pure-listening Notebook Room script (Guardrails 7-11, zero experimental asserts):
Starts from QHC-7's exact greedy frustrated 3D minima:
  - Init_S3: 3D_d5_plus44_S3 (V=505, T=2,616, chi=0, edeg=[3,8], E5=2,505, ds=2.4690)
  - Init_T3: 3D_Regge51_plus44_T3 (V=527, T=2,870, chi=0, edeg=[3,8], E5=3,043, ds=2.5234)
Explicitly imports 1 continuous control parameter: inverse temperature beta = beta_tenths / 10
swept across the frozen whole-family ladder beta in {0.0, 0.2, 0.5, 1.0, 2.0, inf} (20,000 proposals each),
both unconstrained volume (testing volume drift) and volume-banded (|T - T_0| <= 200),
plus a 5-stage simulated-annealing cooling quench (0.2 -> 0.5 -> 1.0 -> 2.0 -> inf) on S^3 and T^3.
"""

import itertools
import json
import math
import pathlib
import time
from collections import deque
from typing import Dict, List, Set, Tuple

OUT_PATH = pathlib.Path(__file__).resolve().parent.joinpath("probe2_raw.json")


def exact_exp_pos_rat(beta_tenths: int, abs_dE: int) -> Tuple[int, int]:
    """Exact rational (N, D) = exp((beta_tenths / 10) * abs_dE) via 60-term Horner integer series."""
    if abs_dE <= 0 or beta_tenths <= 0:
        return 1, 1
    x_num = beta_tenths * abs_dE
    num = 1
    den = 1
    for k in range(60, 0, -1):
        den_k = 10 * k * den
        num = den_k + x_num * num
        den = den_k
    return num, den


class SplitMix32:
    def __init__(self, seed: int) -> None:
        self.state = seed & 0xFFFFFFFFFFFFFFFF

    def next_u32(self) -> int:
        self.state = (self.state + 0x9E3779B97F4A7C15) & 0xFFFFFFFFFFFFFFFF
        z = self.state
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & 0xFFFFFFFFFFFFFFFF
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & 0xFFFFFFFFFFFFFFFF
        z = z ^ (z >> 31)
        return z & 0xFFFFFFFF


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


class IndexedSet:
    """O(1) insert, O(1) delete, O(1) indexed random access (swap-with-last)."""

    def __init__(self) -> None:
        self.items: List = []
        self.pos: Dict = {}

    def add(self, x) -> None:
        if x not in self.pos:
            self.pos[x] = len(self.items)
            self.items.append(x)

    def remove(self, x) -> None:
        idx = self.pos.pop(x, None)
        if idx is None:
            return
        last = self.items.pop()
        if idx < len(self.items):
            self.items[idx] = last
            self.pos[last] = idx

    def __len__(self) -> int:
        return len(self.items)


class Simplicial3DAnneal:
    """Fast O(1)-proposal closed orientable 3D simplicial complex supporting 1-4, 2-3, 3-2, and 4-4 moves."""

    def __init__(self, tets: List[Tuple[int, int, int, int]], n_verts: int) -> None:
        self.n_verts = n_verts
        self.tets: Dict[int, Tuple[int, int, int, int]] = {}
        self.tet_order: List[int] = []
        self.next_tid = 0
        self.face_to_tets: Dict[Tuple[int, int, int], List[int]] = {}
        self.edge_to_tets: Dict[Tuple[int, int], Set[int]] = {}
        self.faces_idx = IndexedSet()
        self.deg3_idx = IndexedSet()
        self.deg4_idx = IndexedSet()
        for t in tets:
            self._add_tet(t)

    def clone(self) -> "Simplicial3DAnneal":
        live = [self.tets[tid] for tid in self.live_tids()]
        return Simplicial3DAnneal(live, self.n_verts)

    def _update_edge_bucket(self, e: Tuple[int, int], old_d: int, new_d: int) -> None:
        if old_d == 3:
            self.deg3_idx.remove(e)
        elif old_d == 4:
            self.deg4_idx.remove(e)
        if new_d == 3:
            self.deg3_idx.add(e)
        elif new_d == 4:
            self.deg4_idx.add(e)

    def _add_tet(self, t: Tuple[int, int, int, int]) -> int:
        tid = self.next_tid
        self.next_tid += 1
        self.tets[tid] = t
        self.tet_order.append(tid)
        for f in tet_oriented_faces(t):
            fk = tuple(sorted(f))
            lst = self.face_to_tets.get(fk)
            if lst is None:
                self.face_to_tets[fk] = [tid]
                self.faces_idx.add(fk)
            else:
                lst.append(tid)
        for e in tet_edges(t):
            s = self.edge_to_tets.get(e)
            if s is None:
                self.edge_to_tets[e] = {tid}
                self._update_edge_bucket(e, 0, 1)
            else:
                old_d = len(s)
                s.add(tid)
                self._update_edge_bucket(e, old_d, old_d + 1)
        return tid

    def _remove_tet(self, tid: int) -> None:
        t = self.tets.pop(tid)
        for f in tet_oriented_faces(t):
            fk = tuple(sorted(f))
            lst = self.face_to_tets[fk]
            lst.remove(tid)
            if not lst:
                del self.face_to_tets[fk]
                self.faces_idx.remove(fk)
        for e in tet_edges(t):
            s = self.edge_to_tets[e]
            old_d = len(s)
            s.remove(tid)
            if not s:
                del self.edge_to_tets[e]
                self._update_edge_bucket(e, old_d, 0)
            else:
                self._update_edge_bucket(e, old_d, old_d - 1)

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

    def check_23(self, fk: Tuple[int, int, int]) -> Tuple[int, int, Tuple[int, int, int, int, int]]:
        lst = self.face_to_tets.get(fk)
        if not lst or len(lst) != 2:
            return 0, 0, (0, 0, 0, 0, 0)
        p, x, y, z = orient_tet_with_face(self.tets[lst[0]], fk)
        q, _, _, _ = orient_tet_with_face(self.tets[lst[1]], fk)
        if p == q:
            return 0, 0, (0, 0, 0, 0, 0)
        ek = (p, q) if p < q else (q, p)
        if ek in self.edge_to_tets:
            return 0, 0, (0, 0, 0, 0, 0)
        de = 4  # (3 - 5)^2
        for u, v in ((x, y), (y, z), (z, x)):
            d = len(self.edge_to_tets[(u, v) if u < v else (v, u)])
            de += (d - 6) ** 2 - (d - 5) ** 2
        for u, v in ((p, x), (p, y), (p, z), (q, x), (q, y), (q, z)):
            d = len(self.edge_to_tets[(u, v) if u < v else (v, u)])
            de += (d - 4) ** 2 - (d - 5) ** 2
        return 1, de, (p, q, x, y, z)

    def apply_23(self, fk: Tuple[int, int, int], p: int, q: int, x: int, y: int, z: int) -> None:
        t1_id, t2_id = list(self.face_to_tets[fk])
        self._remove_tet(t1_id)
        self._remove_tet(t2_id)
        self._add_tet((p, q, x, y))
        self._add_tet((p, q, y, z))
        self._add_tet((p, q, z, x))

    def _edge_ring(self, ek: Tuple[int, int], klen: int) -> Tuple[int, List[int]]:
        tset = self.edge_to_tets.get(ek)
        if not tset or len(tset) != klen:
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
        if len(arcs) != klen:
            return 0, []
        st = min(arcs.keys())
        ring = [st]
        cur = arcs[st]
        while cur != st and len(ring) <= klen:
            ring.append(cur)
            cur = arcs.get(cur, -1)
        if cur != st or len(ring) != klen or len(set(ring)) != klen:
            return 0, []
        return 1, ring

    def check_32(self, ek: Tuple[int, int]) -> Tuple[int, int, Tuple[int, int, int, int, int]]:
        ok, ring = self._edge_ring(ek, 3)
        if ok == 0:
            return 0, 0, (0, 0, 0, 0, 0)
        x, y, z = ring
        if tuple(sorted((x, y, z))) in self.face_to_tets:
            return 0, 0, (0, 0, 0, 0, 0)
        p, q = ek
        de = -4
        for u, v in ((x, y), (y, z), (z, x)):
            d = len(self.edge_to_tets[(u, v) if u < v else (v, u)])
            de += (d - 4) ** 2 - (d - 5) ** 2
        for u, v in ((p, x), (p, y), (p, z), (q, x), (q, y), (q, z)):
            d = len(self.edge_to_tets[(u, v) if u < v else (v, u)])
            de += (d - 6) ** 2 - (d - 5) ** 2
        return 1, de, (p, q, x, y, z)

    def apply_32(self, ek: Tuple[int, int], p: int, q: int, x: int, y: int, z: int) -> None:
        for tid in list(self.edge_to_tets[ek]):
            self._remove_tet(tid)
        self._add_tet((p, x, y, z))
        self._add_tet((q, x, z, y))

    def check_44_diag(
        self, ek: Tuple[int, int], shift: int
    ) -> Tuple[int, int, Tuple[int, int, int, int, int, int]]:
        ok, ring = self._edge_ring(ek, 4)
        if ok == 0:
            return 0, 0, (0, 0, 0, 0, 0, 0)
        p, q = ek
        x0, x1, x2, x3 = ring[shift], ring[(shift + 1) % 4], ring[(shift + 2) % 4], ring[(shift + 3) % 4]
        diag = (x0, x2) if x0 < x2 else (x2, x0)
        if diag in self.edge_to_tets:
            return 0, 0, (0, 0, 0, 0, 0, 0)
        de = 0
        for u, v in ((p, x1), (q, x1), (p, x3), (q, x3)):
            d = len(self.edge_to_tets[(u, v) if u < v else (v, u)])
            de += (d - 6) ** 2 - (d - 5) ** 2
        for u, v in ((x0, x1), (x1, x2), (x2, x3), (x3, x0)):
            d = len(self.edge_to_tets[(u, v) if u < v else (v, u)])
            de += (d - 4) ** 2 - (d - 5) ** 2
        return 1, de, (p, q, x0, x1, x2, x3)

    def apply_44(self, ek: Tuple[int, int], p: int, q: int, x0: int, x1: int, x2: int, x3: int) -> None:
        for tid in list(self.edge_to_tets[ek]):
            self._remove_tet(tid)
        self._add_tet((x0, x2, x1, p))
        self._add_tet((x0, x2, p, x3))
        self._add_tet((x0, x2, x3, q))
        self._add_tet((x0, x2, q, x1))

    def post_e3_after_23(self, p: int, q: int, x: int, y: int, z: int) -> int:
        delta_e3 = 1  # new edge (p, q) has degree 3
        for u, v in ((x, y), (y, z), (z, x)):
            d = len(self.edge_to_tets[(u, v) if u < v else (v, u)])
            if d == 4:
                delta_e3 += 1
            elif d == 3:
                delta_e3 -= 1
        for u, v in ((p, x), (p, y), (p, z), (q, x), (q, y), (q, z)):
            d = len(self.edge_to_tets[(u, v) if u < v else (v, u)])
            if d == 3:
                delta_e3 -= 1
        return len(self.deg3_idx) + delta_e3

    def post_e4_after_44(self, p: int, q: int, x0: int, x1: int, x2: int, x3: int) -> int:
        delta_e4 = 0  # (p, q) removed (-1), (x0, x2) added (+1)
        for u, v in ((p, x1), (q, x1), (p, x3), (q, x3)):
            d = len(self.edge_to_tets[(u, v) if u < v else (v, u)])
            if d == 5:
                delta_e4 += 1
            elif d == 4:
                delta_e4 -= 1
        for u, v in ((x0, x1), (x1, x2), (x2, x3), (x3, x0)):
            d = len(self.edge_to_tets[(u, v) if u < v else (v, u)])
            if d == 3:
                delta_e4 += 1
            elif d == 4:
                delta_e4 -= 1
        return len(self.deg4_idx) + delta_e4

    def relax_greedy_quench(
        self, seed_edges: Set[Tuple[int, int]] = None, t_min: int = 0, t_max: int = 0
    ) -> Tuple[int, int, int]:
        """Exact greedy relaxation (Delta E_curv(5) < 0) to quiescence under 2-3, 3-2, 4-4 (respecting optional volume band)."""
        df: deque = deque()
        in_df: Set[Tuple[int, int, int]] = set()
        de: deque = deque()
        in_de: Set[Tuple[int, int]] = set()

        def enq(es: Set[Tuple[int, int]]) -> None:
            tids: Set[int] = set()
            for e in es:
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

        if seed_edges is None:
            for fk in sorted(self.face_to_tets.keys()):
                in_df.add(fk)
                df.append(fk)
            for ek in sorted(self.edge_to_tets.keys()):
                in_de.add(ek)
                de.append(ek)
        else:
            enq(seed_edges)

        m23 = 0
        m32 = 0
        m44 = 0
        while df or de:
            if df:
                fk = df.popleft()
                in_df.discard(fk)
                if t_max > 0 and len(self.tets) >= t_max:
                    continue
                ok, delta, cfg = self.check_23(fk)
                if ok == 1 and delta < 0:
                    p, q, x, y, z = cfg
                    self.apply_23(fk, p, q, x, y, z)
                    m23 += 1
                    enq({
                        (min(u, v), max(u, v))
                        for u, v in (
                            (p, q), (x, y), (y, z), (z, x),
                            (p, x), (p, y), (p, z), (q, x), (q, y), (q, z),
                        )
                    })
                continue
            ek = de.popleft()
            in_de.discard(ek)
            s = self.edge_to_tets.get(ek)
            if not s:
                continue
            deg = len(s)
            if deg == 3:
                if t_min > 0 and len(self.tets) <= t_min:
                    continue
                ok, delta, cfg = self.check_32(ek)
                if ok == 1 and delta < 0:
                    p, q, x, y, z = cfg
                    self.apply_32(ek, p, q, x, y, z)
                    m32 += 1
                    enq({
                        (min(u, v), max(u, v))
                        for u, v in (
                            (x, y), (y, z), (z, x),
                            (p, x), (p, y), (p, z), (q, x), (q, y), (q, z),
                        )
                    })
            elif deg == 4:
                best_d = 0
                best_c = (0, 0, 0, 0, 0, 0)
                for sh in (0, 1):
                    ok, delta, cfg44 = self.check_44_diag(ek, sh)
                    if ok == 1 and delta < best_d:
                        best_d = delta
                        best_c = cfg44
                if best_d < 0:
                    p, q, x0, x1, x2, x3 = best_c
                    self.apply_44(ek, p, q, x0, x1, x2, x3)
                    m44 += 1
                    enq({
                        (min(u, v), max(u, v))
                        for u, v in (
                            (x0, x2),
                            (p, x0), (p, x1), (p, x2), (p, x3),
                            (q, x0), (q, x1), (q, x2), (q, x3),
                            (x0, x1), (x1, x2), (x2, x3), (x3, x0),
                        )
                    })
        return m23, m32, m44

    def metropolis_sweep(
        self, n_proposals: int, beta_tenths: int, seed: int, t_min: int, t_max: int
    ) -> Tuple[int, int, int, int]:
        """Exact detailed-balance Metropolis-Hastings 2-3/3-2/4-4 sweep at beta = beta_tenths/10."""
        rng = SplitMix32(seed)
        exp_cache: Dict[int, Tuple[int, int]] = {}

        def accept_mh(delta: int, h_num: int, h_den: int) -> int:
            if beta_tenths < 0:
                return 1 if delta < 0 else 0
            if delta == 0 or beta_tenths == 0:
                A, B = h_num, h_den
            else:
                ad = delta if delta > 0 else -delta
                nd = exp_cache.get(ad)
                if nd is None:
                    nd = exact_exp_pos_rat(beta_tenths, ad)
                    exp_cache[ad] = nd
                N, D = nd
                if delta > 0:
                    A, B = h_num * D, h_den * N
                else:
                    A, B = h_num * N, h_den * D
            if A >= B:
                return 1
            return 1 if (rng.next_u32() * B < (A << 32)) else 0

        m23 = 0
        m32 = 0
        m44 = 0
        uphill = 0
        for _ in range(n_proposals):
            mv = rng.next_u32() % 3
            if mv == 0:
                nf = len(self.faces_idx)
                if nf == 0 or (t_max > 0 and len(self.tets) >= t_max):
                    continue
                fk = self.faces_idx.items[rng.next_u32() % nf]
                ok, delta, cfg = self.check_23(fk)
                if ok == 1:
                    e3_post = self.post_e3_after_23(*cfg)
                    if accept_mh(delta, nf, e3_post) == 1:
                        self.apply_23(fk, *cfg)
                        m23 += 1
                        if delta > 0:
                            uphill += 1
            elif mv == 1:
                n3 = len(self.deg3_idx)
                nf = len(self.faces_idx)
                if n3 == 0 or (t_min > 0 and len(self.tets) <= t_min):
                    continue
                ek = self.deg3_idx.items[rng.next_u32() % n3]
                ok, delta, cfg = self.check_32(ek)
                if ok == 1 and accept_mh(delta, n3, nf - 2) == 1:
                    self.apply_32(ek, *cfg)
                    m32 += 1
                    if delta > 0:
                        uphill += 1
            else:
                n4 = len(self.deg4_idx)
                if n4 == 0:
                    continue
                ek = self.deg4_idx.items[rng.next_u32() % n4]
                sh = rng.next_u32() & 1
                ok, delta, cfg44 = self.check_44_diag(ek, sh)
                if ok == 1:
                    e4_post = self.post_e4_after_44(*cfg44)
                    if accept_mh(delta, n4, e4_post) == 1:
                        self.apply_44(ek, *cfg44)
                        m44 += 1
                        if delta > 0:
                            uphill += 1
        return m23, m32, m44, uphill

    def measure(self, name: str, beta_label: str, m23: int, m32: int, m44: int, uphill: int) -> Dict:
        bad = 0
        for fk, lst in self.face_to_tets.items():
            if len(lst) != 2:
                bad += 1
                continue
            _, x1, y1, z1 = orient_tet_with_face(self.tets[lst[0]], fk)
            _, x2, y2, z2 = orient_tet_with_face(self.tets[lst[1]], fk)
            if (x1, y1, z1) in ((x2, y2, z2), (y2, z2, x2), (z2, x2, y2)):
                bad += 1
        tids = self.live_tids()
        T = len(tids)
        verts = {v for tid in tids for v in self.tets[tid]}
        V = len(verts)
        E = len(self.edge_to_tets)
        F = len(self.face_to_tets)
        edegs = [len(s) for s in self.edge_to_tets.values()]
        e5 = sum((d - 5) ** 2 for d in edegs)

        tid2i = {tid: i for i, tid in enumerate(tids)}
        adj: List[List[int]] = [[] for _ in range(T)]
        for lst in self.face_to_tets.values():
            i0, i1 = tid2i[lst[0]], tid2i[lst[1]]
            adj[i0].append(i1)
            adj[i1].append(i0)

        r_sum = [0] * 33
        for k in range(64):
            s0 = (k * T) // 64
            vec: Dict[int, int] = {s0: 1}
            for step in range(1, 33):
                nxt: Dict[int, int] = {}
                for u, val in vec.items():
                    nxt[u] = nxt.get(u, 0) + 4 * val
                    for nb in adj[u]:
                        nxt[nb] = nxt.get(nb, 0) + val
                vec = nxt
                r_sum[step] += vec.get(s0, 0)

        def ds_w(s1: int, s2: int) -> float:
            ratio = (r_sum[s2] / r_sum[s1]) * (8.0 ** (s1 - s2))
            return -2.0 * math.log2(ratio)

        return {
            "name": name,
            "beta": beta_label,
            "V": V,
            "E": E,
            "F": F,
            "T": T,
            "chi": V - E + F - T,
            "bad_faces": bad,
            "min_edge_deg": min(edegs),
            "max_edge_deg": max(edegs),
            "E_curv_d5": e5,
            "E5_per_edge": round(e5 / E, 6),
            "m23": m23,
            "m32": m32,
            "m44": m44,
            "uphill_acc": uphill,
            "R_int_4_8_16_32": [r_sum[4], r_sum[8], r_sum[16], r_sum[32]],
            "ds_4_8": round(ds_w(4, 8), 6),
            "ds_8_16": round(ds_w(8, 16), 6),
            "ds_16_32": round(ds_w(16, 32), 6),
        }


def build_init_s3() -> Simplicial3DAnneal:
    cx = Simplicial3DAnneal(
        [(1, 2, 3, 4), (0, 3, 2, 4), (0, 1, 3, 4), (0, 2, 1, 4), (0, 1, 2, 3)], 5
    )
    for step in range(1, 501):
        live = cx.live_tids()
        tid = live[(step * 2654435761) % len(live)]
        a, b, c, d = cx.tets[tid]
        w = cx.subdiv_14(tid)
        seed = {
            (min(u, v), max(u, v))
            for u, v in (
                (a, b), (a, c), (a, d), (b, c), (b, d), (c, d),
                (w, a), (w, b), (w, c), (w, d),
            )
        }
        cx.relax_greedy_quench(seed)
    return cx


def build_init_t3() -> Simplicial3DAnneal:
    n = 3
    def vid(x: int, y: int, z: int) -> int:
        return ((x % n) * n + (y % n)) * n + (z % n)

    tets: List[Tuple[int, int, int, int]] = []
    for x in range(n):
        for y in range(n):
            for z in range(n):
                for p in itertools.permutations((0, 1, 2)):
                    pts = [(x, y, z)]
                    cx, cy, cz = x, y, z
                    for ax in p:
                        if ax == 0:
                            cx += 1
                        elif ax == 1:
                            cy += 1
                        else:
                            cz += 1
                        pts.append((cx, cy, cz))
                    inv = sum(1 for i in range(3) for j in range(i + 1, 3) if p[i] > p[j])
                    v = [vid(pt[0], pt[1], pt[2]) for pt in pts]
                    if inv % 2 == 1:
                        v[2], v[3] = v[3], v[2]
                    tets.append((v[0], v[1], v[2], v[3]))
    cx = Simplicial3DAnneal(tets, 27)
    for step in range(1, 501):
        live = cx.live_tids()
        tid = live[(step * 2654435761) % len(live)]
        a, b, c, d = cx.tets[tid]
        w = cx.subdiv_14(tid)
        seed = {
            (min(u, v), max(u, v))
            for u, v in (
                (a, b), (a, c), (a, d), (b, c), (b, d), (c, d),
                (w, a), (w, b), (w, c), (w, d),
            )
        }
        cx.relax_greedy_quench(seed)
    return cx


def main() -> None:
    t0 = time.time()
    init_s3 = build_init_s3()
    init_t3 = build_init_t3()
    T0_s3 = len(init_s3.tets)
    T0_t3 = len(init_t3.tets)

    results = []
    results.append(init_s3.measure("Init_S3_Greedy", "inf_init", 0, 0, 0, 0))
    results.append(init_t3.measure("Init_T3_Greedy", "inf_init", 0, 0, 0, 0))

    ladder = [("0.0", 0), ("0.2", 2), ("0.5", 5), ("1.0", 10), ("2.0", 20), ("inf", -1)]

    # 1. Unconstrained volume ladder on S^3 (tests volume drift at finite beta!)
    for idx, (blbl, bt) in enumerate(ladder):
        c = init_s3.clone()
        m23, m32, m44, up = c.metropolis_sweep(20000, bt, 0x1000 + idx, 0, 0)
        results.append(c.measure(f"S3_Unconst_b{blbl}", blbl, m23, m32, m44, up))

    # 2. Volume-banded ladder (|T - T_0| <= 200) on S^3
    for idx, (blbl, bt) in enumerate(ladder):
        c = init_s3.clone()
        m23, m32, m44, up = c.metropolis_sweep(20000, bt, 0x2000 + idx, T0_s3 - 200, T0_s3 + 200)
        results.append(c.measure(f"S3_Band200_b{blbl}", blbl, m23, m32, m44, up))

    # 3. 5-stage simulated annealing cooling quench (0.2 -> 0.5 -> 1.0 -> 2.0 -> inf) on S^3 and T^3 (volume-banded)
    for label, base_cx, T0, base_seed in (
        ("S3_SimAnneal_Quench", init_s3, T0_s3, 0x3000),
        ("T3_SimAnneal_Quench", init_t3, T0_t3, 0x4000),
    ):
        c = base_cx.clone()
        t23, t32, t44, tup = 0, 0, 0, 0
        for st_i, bt in enumerate((2, 5, 10, 20)):
            a23, a32, a44, aup = c.metropolis_sweep(5000, bt, base_seed + st_i, T0 - 200, T0 + 200)
            t23 += a23
            t32 += a32
            t44 += a44
            tup += aup
        q23, q32, q44 = c.relax_greedy_quench(None, T0 - 200, T0 + 200)
        results.append(c.measure(label, "anneal->inf", t23 + q23, t32 + q32, t44 + q44, tup))

    # Verify exact_exp_pos_rat matches math.exp to within 0 ULP at 2^32 scale across beta_tenths in {2,5,10,20}, dE=1..20
    max_thresh_err = 0
    for bt in (2, 5, 10, 20):
        for dE in range(1, 21):
            N, D = exact_exp_pos_rat(bt, dE)
            exact_t = ((1 << 32) * D) // N
            ref_t = int(math.floor((1 << 32) * math.exp(-(bt / 10.0) * dE)))
            max_thresh_err = max(max_thresh_err, abs(exact_t - ref_t))

    out = {
        "elapsed_sec": round(time.time() - t0, 3),
        "max_exact_exp_thresh_u32_err": max_thresh_err,
        "runs": results,
    }
    OUT_PATH.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")

    print(f"max_exact_exp_thresh_u32_err = {max_thresh_err}")
    for r in results:
        e5_ratio = r["E_curv_d5"] / r["E"]
        print(
            f"{r['name']:22s} V={r['V']:3d} T={r['T']:4d} chi={r['chi']} bad={r['bad_faces']} "
            f"edeg=[{r['min_edge_deg']},{r['max_edge_deg']:2d}] E5={r['E_curv_d5']:5d} ({e5_ratio:.3f}/e) "
            f"up={r['uphill_acc']:5d} ds=({r['ds_4_8']:.4f},{r['ds_8_16']:.4f},{r['ds_16_32']:.4f})"
        )


if __name__ == "__main__":
    main()
