#!/usr/bin/env python3
"""QHC-7 Disjoint Zero-Trust Countercheck (Guardrail 6, Zero Producer Imports, 100% Leaf Coverage).

Independently recomputes every single leaf of phase2_qhc7_out.json using disjoint algorithms:
  - Disjoint T1: List-compacted 3D complex with frozenset face incidence & dense-list integer lazy walk.
  - Disjoint T2: Independent matrix/generator groups + explicit triangle-list (1+1)D no-signaling & foliated strip simulator.
  - Disjoint T3: Generator-closure groups (4x4 matrix Q_8, permutation S_3/D_4/A_4) + dense-row F_2/F_3 Gaussian elimination
                 + independent list-compacted RP^3 & L(3,1) 3D Pachner verifier.
"""

import itertools
import json
import pathlib
import sys
from collections import deque
from typing import Dict, List, Set, Tuple

BASE_DIR = pathlib.Path(__file__).resolve().parent
PRODUCER_JSON = BASE_DIR.joinpath("phase2_qhc7_out.json")


def diff_json_trees(a, b, path: str = "") -> Tuple[int, int, List[str]]:
    """Return (diff_count, leaf_count, sample_diffs) recursively comparing two JSON trees."""
    if type(a) is not type(b):
        return 1, 1, [f"{path}: type {type(a).__name__} != {type(b).__name__}"]
    if isinstance(a, dict):
        diffs = 0
        leaves = 0
        msgs: List[str] = []
        ka = set(a.keys())
        kb = set(b.keys())
        for k in sorted(ka - kb):
            diffs += 1
            leaves += 1
            msgs.append(f"{path}.{k}: missing in recomputed")
        for k in sorted(kb - ka):
            diffs += 1
            leaves += 1
            msgs.append(f"{path}.{k}: extra in recomputed")
        for k in sorted(ka & kb):
            d, lf, m = diff_json_trees(a[k], b[k], f"{path}.{k}" if path else str(k))
            diffs += d
            leaves += lf
            if len(msgs) < 10:
                msgs.extend(m[: 10 - len(msgs)])
        return diffs, leaves, msgs
    if isinstance(a, list):
        if len(a) != len(b):
            return 1, max(len(a), len(b), 1), [f"{path}: len {len(a)} != {len(b)}"]
        diffs = 0
        leaves = 0
        msgs = []
        for i in range(len(a)):
            d, lf, m = diff_json_trees(a[i], b[i], f"{path}[{i}]")
            diffs += d
            leaves += lf
            if len(msgs) < 10:
                msgs.extend(m[: 10 - len(msgs)])
        return diffs, leaves, msgs
    if a != b:
        return 1, 1, [f"{path}: {a!r} != {b!r}"]
    return 0, 1, []


def ds_gt_exact(r16: int, r32: int, tenths: int) -> int:
    lhs = (r16 << 48) ** 20
    rhs = (1 << tenths) * (r32 ** 20)
    return 1 if lhs > rhs else 0


# ==================== Disjoint T1: List-Compacted 3D Complex + Dense Walk ====================

def _faces4(t: Tuple[int, int, int, int]) -> Tuple[Tuple[int, int, int], ...]:
    a, b, c, d = t
    return ((b, c, d), (a, d, c), (a, b, d), (a, c, b))


def _edges6(t: Tuple[int, int, int, int]) -> Tuple[Tuple[int, int], ...]:
    a, b, c, d = t
    return tuple((u, v) if u < v else (v, u) for u, v in ((a, b), (a, c), (a, d), (b, c), (b, d), (c, d)))


def _orient_with_fk(t: Tuple[int, int, int, int], fk: Tuple[int, int, int]) -> Tuple[int, int, int, int]:
    a, b, c, d = t
    for ap, f in ((a, (b, c, d)), (b, (a, d, c)), (c, (a, b, d)), (d, (a, c, b))):
        if tuple(sorted(f)) == fk:
            return (ap, f[0], f[1], f[2])
    raise RuntimeError("face missing")


def _even_perm4(t: Tuple[int, int, int, int], q: Tuple[int, int, int, int]) -> int:
    idx = [t.index(x) for x in q]
    inv = 0
    for i in range(4):
        for j in range(i + 1, 4):
            if idx[i] > idx[j]:
                inv += 1
    return 1 if (inv % 2) == 0 else 0


class Disjoint3D:
    """List-backed 3D simplicial complex with tombstone slots and frozenset face incidence."""

    def __init__(self, init_tets: List[Tuple[int, int, int, int]], n_verts: int) -> None:
        self.n_verts = n_verts
        self.slots: List[Tuple[int, int, int, int]] = []
        self.alive: List[int] = []
        self.n_alive = 0
        self.f_inc: Dict[frozenset, List[int]] = {}
        self.e_inc: Dict[Tuple[int, int], Set[int]] = {}
        for t in init_tets:
            self.add(t)

    def add(self, t: Tuple[int, int, int, int]) -> int:
        sid = len(self.slots)
        self.slots.append(t)
        self.alive.append(1)
        self.n_alive += 1
        for f in _faces4(t):
            self.f_inc.setdefault(frozenset(f), []).append(sid)
        for e in _edges6(t):
            self.e_inc.setdefault(e, set()).add(sid)
        return sid

    def remove(self, sid: int) -> None:
        t = self.slots[sid]
        self.alive[sid] = 0
        self.n_alive -= 1
        for f in _faces4(t):
            k = frozenset(f)
            lst = self.f_inc[k]
            lst.remove(sid)
            if not lst:
                del self.f_inc[k]
        for e in _edges6(t):
            s = self.e_inc[e]
            s.remove(sid)
            if not s:
                del self.e_inc[e]

    def live_ids(self) -> List[int]:
        return [i for i, al in enumerate(self.alive) if al == 1]

    def edeg(self, u: int, v: int) -> int:
        e = (u, v) if u < v else (v, u)
        return len(self.e_inc[e])

    def _ring(self, ek: Tuple[int, int], klen: int) -> List[int]:
        s = self.e_inc.get(ek)
        if not s or len(s) != klen:
            return []
        p, q = ek
        nxt: Dict[int, int] = {}
        for sid in s:
            t = self.slots[sid]
            rem = [v for v in t if v != p and v != q]
            if len(rem) != 2:
                return []
            u, v = rem[0], rem[1]
            if _even_perm4(t, (p, q, u, v)) == 0:
                u, v = v, u
            if u in nxt:
                return []
            nxt[u] = v
        if len(nxt) != klen:
            return []
        st = min(nxt.keys())
        out = [st]
        cur = nxt[st]
        while cur != st and len(out) <= klen:
            out.append(cur)
            cur = nxt.get(cur, -1)
        if cur != st or len(out) != klen or len(set(out)) != klen:
            return []
        return out

    def grow_relax(self, steps: int, scale: int, target: int, allow_44: int) -> Tuple[int, int, int]:
        m23 = 0
        m32 = 0
        m44 = 0
        for step in range(1, steps + 1):
            live = self.live_ids()
            sid = live[(step * 2654435761) % len(live)]
            a, b, c, d = self.slots[sid]
            w = self.n_verts
            self.n_verts += 1
            self.remove(sid)
            self.add((w, b, c, d))
            self.add((a, w, c, d))
            self.add((a, b, w, d))
            self.add((a, b, c, w))
            seed = {
                (min(u, v), max(u, v))
                for u, v in (
                    (a, b), (a, c), (a, d), (b, c), (b, d), (c, d),
                    (w, a), (w, b), (w, c), (w, d),
                )
            }
            df: deque = deque()
            in_df: Set[Tuple[int, int, int]] = set()
            de: deque = deque()
            in_de: Set[Tuple[int, int]] = set()

            def enq(edges_set: Set[Tuple[int, int]]) -> None:
                sids: Set[int] = set()
                for ee in edges_set:
                    st = self.e_inc.get(ee)
                    if st:
                        sids.update(st)
                for ss in sids:
                    tt = self.slots[ss]
                    for ff in _faces4(tt):
                        fk = tuple(sorted(ff))
                        if fk not in in_df:
                            in_df.add(fk)
                            df.append(fk)
                    for ee in _edges6(tt):
                        if ee not in in_de:
                            in_de.add(ee)
                            de.append(ee)

            enq(seed)
            while df or de:
                if df:
                    fk = df.popleft()
                    in_df.discard(fk)
                    lst = self.f_inc.get(frozenset(fk))
                    if not lst or len(lst) != 2:
                        continue
                    p, x, y, z = _orient_with_fk(self.slots[lst[0]], fk)
                    q, _, _, _ = _orient_with_fk(self.slots[lst[1]], fk)
                    if p == q or ((p, q) if p < q else (q, p)) in self.e_inc:
                        continue
                    delta = (scale * 3 - target) ** 2
                    for u, v in ((x, y), (y, z), (z, x)):
                        dv = self.edeg(u, v)
                        delta += (scale * (dv - 1) - target) ** 2 - (scale * dv - target) ** 2
                    for u, v in ((p, x), (p, y), (p, z), (q, x), (q, y), (q, z)):
                        dv = self.edeg(u, v)
                        delta += (scale * (dv + 1) - target) ** 2 - (scale * dv - target) ** 2
                    if delta < 0:
                        s1, s2 = lst[0], lst[1]
                        self.remove(s1)
                        self.remove(s2)
                        self.add((p, q, x, y))
                        self.add((p, q, y, z))
                        self.add((p, q, z, x))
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
                st = self.e_inc.get(ek)
                if not st:
                    continue
                deg = len(st)
                if deg == 3:
                    ring = self._ring(ek, 3)
                    if not ring:
                        continue
                    x, y, z = ring
                    if frozenset((x, y, z)) in self.f_inc:
                        continue
                    p, q = ek
                    delta = -((scale * 3 - target) ** 2)
                    for u, v in ((x, y), (y, z), (z, x)):
                        dv = self.edeg(u, v)
                        delta += (scale * (dv + 1) - target) ** 2 - (scale * dv - target) ** 2
                    for u, v in ((p, x), (p, y), (p, z), (q, x), (q, y), (q, z)):
                        dv = self.edeg(u, v)
                        delta += (scale * (dv - 1) - target) ** 2 - (scale * dv - target) ** 2
                    if delta < 0:
                        for ss in list(st):
                            self.remove(ss)
                        self.add((p, x, y, z))
                        self.add((q, x, z, y))
                        m32 += 1
                        enq({
                            (min(u, v), max(u, v))
                            for u, v in (
                                (x, y), (y, z), (z, x),
                                (p, x), (p, y), (p, z), (q, x), (q, y), (q, z),
                            )
                        })
                elif allow_44 == 1 and deg == 4:
                    ring = self._ring(ek, 4)
                    if not ring:
                        continue
                    p, q = ek
                    best_d = 0
                    best_r = (0, 0, 0, 0)
                    for sh in (0, 1):
                        x0, x1, x2, x3 = ring[sh], ring[(sh + 1) % 4], ring[(sh + 2) % 4], ring[(sh + 3) % 4]
                        if ((x0, x2) if x0 < x2 else (x2, x0)) in self.e_inc:
                            continue
                        delta = 0
                        for u, v in ((p, x1), (q, x1), (p, x3), (q, x3)):
                            dv = self.edeg(u, v)
                            delta += (scale * (dv - 1) - target) ** 2 - (scale * dv - target) ** 2
                        for u, v in ((x0, x1), (x1, x2), (x2, x3), (x3, x0)):
                            dv = self.edeg(u, v)
                            delta += (scale * (dv + 1) - target) ** 2 - (scale * dv - target) ** 2
                        if delta < best_d:
                            best_d = delta
                            best_r = (x0, x1, x2, x3)
                    if best_d < 0:
                        x0, x1, x2, x3 = best_r
                        for ss in list(st):
                            self.remove(ss)
                        self.add((x0, x2, x1, p))
                        self.add((x0, x2, p, x3))
                        self.add((x0, x2, x3, q))
                        self.add((x0, x2, q, x1))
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

    def measure(self, name: str, m23: int, m32: int, m44: int) -> Dict:
        bad = 0
        for fs, lst in self.f_inc.items():
            if len(lst) != 2:
                bad += 1
                continue
            fk = tuple(sorted(fs))
            _, x1, y1, z1 = _orient_with_fk(self.slots[lst[0]], fk)
            _, x2, y2, z2 = _orient_with_fk(self.slots[lst[1]], fk)
            if (x1, y1, z1) in ((x2, y2, z2), (y2, z2, x2), (z2, x2, y2)):
                bad += 1
        live = self.live_ids()
        T = len(live)
        verts = {v for sid in live for v in self.slots[sid]}
        V = len(verts)
        E = len(self.e_inc)
        F = len(self.f_inc)
        edegs = [len(s) for s in self.e_inc.values()]

        sid2i = {sid: i for i, sid in enumerate(live)}
        adj: List[List[int]] = [[] for _ in range(T)]
        for lst in self.f_inc.values():
            i0, i1 = sid2i[lst[0]], sid2i[lst[1]]
            adj[i0].append(i1)
            adj[i1].append(i0)

        # Dense-list exact integer lazy walk over 64 sampled dual tetrahedra
        r_sum = [0] * 33
        for k in range(64):
            s0 = (k * T) // 64
            vec = [0] * T
            vec[s0] = 1
            for step in range(1, 33):
                nxt = [0] * T
                for u in range(T):
                    vu = vec[u]
                    if vu != 0:
                        nxt[u] += 4 * vu
                        for nb in adj[u]:
                            nxt[nb] += vu
                vec = nxt
                r_sum[step] += vec[s0]

        r16, r32 = r_sum[16], r_sum[32]
        return {
            "name": name,
            "V": V,
            "E": E,
            "F": F,
            "T": T,
            "chi": V - E + F - T,
            "bad_faces": bad,
            "min_edge_deg": min(edegs),
            "max_edge_deg": max(edegs),
            "E_curv_d5": sum((d - 5) ** 2 for d in edegs),
            "E_Regge10": sum((10 * d - 51) ** 2 for d in edegs),
            "m23": m23,
            "m32": m32,
            "m44": m44,
            "R_int_4_8_16_32": [r_sum[4], r_sum[8], r16, r32],
            "ds_16_32_gt_2p4": ds_gt_exact(r16, r32, 24),
            "ds_16_32_gt_2p7": ds_gt_exact(r16, r32, 27),
            "ds_16_32_gt_2p8": ds_gt_exact(r16, r32, 28),
        }


def make_kuhn_list(n: int) -> Tuple[List[Tuple[int, int, int, int]], int]:
    tets = []
    for x in range(n):
        for y in range(n):
            for z in range(n):
                for p in itertools.permutations((0, 1, 2)):
                    c = [x, y, z]
                    pts = [((c[0] % n) * n + (c[1] % n)) * n + (c[2] % n)]
                    for ax in p:
                        c[ax] += 1
                        pts.append(((c[0] % n) * n + (c[1] % n)) * n + (c[2] % n))
                    inv = sum(1 for i in range(3) for j in range(i + 1, 3) if p[i] > p[j])
                    if inv % 2 == 1:
                        pts[2], pts[3] = pts[3], pts[2]
                    tets.append((pts[0], pts[1], pts[2], pts[3]))
    return tets, n * n * n


def recompute_t1() -> Dict:
    s3_base = [(1, 2, 3, 4), (0, 3, 2, 4), (0, 1, 3, 4), (0, 2, 1, 4), (0, 1, 2, 3)]
    regs = []
    k6_t, k6_v = make_kuhn_list(6)
    regs.append(Disjoint3D(k6_t, k6_v).measure("Flat_T3_Control", 0, 0, 0))

    d2 = Disjoint3D(s3_base, 5)
    m = d2.grow_relax(500, 1, 5, 0)
    regs.append(d2.measure("3C_d5_no44_S3", m[0], m[1], m[2]))

    d3 = Disjoint3D(s3_base, 5)
    m = d3.grow_relax(500, 1, 5, 1)
    regs.append(d3.measure("3D_d5_plus44_S3", m[0], m[1], m[2]))

    d4 = Disjoint3D(s3_base, 5)
    m = d4.grow_relax(500, 10, 51, 1)
    regs.append(d4.measure("3D_Regge51_plus44_S3", m[0], m[1], m[2]))

    k3_t, k3_v = make_kuhn_list(3)
    d5 = Disjoint3D(k3_t, k3_v)
    m = d5.grow_relax(500, 10, 51, 1)
    regs.append(d5.measure("3D_Regge51_plus44_T3", m[0], m[1], m[2]))

    by = {r["name"]: r for r in regs}
    r_no44 = by["3C_d5_no44_S3"]
    r_d5 = by["3D_d5_plus44_S3"]
    r_reg = by["3D_Regge51_plus44_S3"]
    r_t3 = by["3D_Regge51_plus44_T3"]

    return {
        "regimes": regs,
        "summary": {
            "all_chi_zero": 1 if all(r["chi"] == 0 and r["bad_faces"] == 0 for r in regs) else 0,
            "flat_t3_gt_2p8": by["Flat_T3_Control"]["ds_16_32_gt_2p8"],
            "plus44_reduces_E5_and_hub": 1 if (
                r_d5["E_curv_d5"] < r_no44["E_curv_d5"] and r_d5["max_edge_deg"] < r_no44["max_edge_deg"]
            ) else 0,
            "plus44_lifts_ds_above_2p4": 1 if (
                r_no44["ds_16_32_gt_2p4"] == 0 and r_d5["ds_16_32_gt_2p4"] == 1 and r_t3["ds_16_32_gt_2p4"] == 1
            ) else 0,
            "regge51_identically_matches_d5": 1 if (
                r_d5["T"] == r_reg["T"]
                and r_d5["E_curv_d5"] == r_reg["E_curv_d5"]
                and r_d5["m23"] == r_reg["m23"]
                and r_d5["m32"] == r_reg["m32"]
                and r_d5["m44"] == r_reg["m44"]
                and r_d5["R_int_4_8_16_32"] == r_reg["R_int_4_8_16_32"]
            ) else 0,
            "all_grown_stay_below_2p7_frustration_ceiling": 1 if (
                r_no44["ds_16_32_gt_2p7"] == 0
                and r_d5["ds_16_32_gt_2p7"] == 0
                and r_reg["ds_16_32_gt_2p7"] == 0
                and r_t3["ds_16_32_gt_2p7"] == 0
            ) else 0,
        },
    }


# ==================== Disjoint Groups (Generator Closure + 4x4 Matrix Q_8) ====================

def closure_perm_group(gens: List[Tuple[int, ...]]) -> Tuple[List[List[int]], List[int]]:
    n_pts = len(gens[0])
    ident = tuple(range(n_pts))
    seen: Set[Tuple[int, ...]] = {ident}
    q = deque([ident])
    while q:
        cur = q.popleft()
        for g in gens:
            nxt = tuple(cur[g[k]] for k in range(n_pts))
            if nxt not in seen:
                seen.add(nxt)
                q.append(nxt)
    elems = sorted(seen)
    e2i = {e: i for i, e in enumerate(elems)}
    m = len(elems)
    mul = [[e2i[tuple(elems[i][elems[j][k]] for k in range(n_pts))] for j in range(m)] for i in range(m)]
    inv = [0] * m
    for i in range(m):
        for j in range(m):
            if mul[i][j] == 0:
                inv[i] = j
    return mul, inv


def mat4_mul(a: Tuple[Tuple[int, ...], ...], b: Tuple[Tuple[int, ...], ...]) -> Tuple[Tuple[int, ...], ...]:
    return tuple(
        tuple(sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4))
        for i in range(4)
    )


def closure_q8_mat4() -> Tuple[List[List[int]], List[int]]:
    I4 = ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))
    mi = ((0, -1, 0, 0), (1, 0, 0, 0), (0, 0, 0, -1), (0, 0, 1, 0))
    mj = ((0, 0, -1, 0), (0, 0, 0, 1), (1, 0, 0, 0), (0, -1, 0, 0))
    seen = {I4}
    q = deque([I4])
    while q:
        cur = q.popleft()
        for g in (mi, mj):
            nxt = mat4_mul(cur, g)
            if nxt not in seen:
                seen.add(nxt)
                q.append(nxt)
    elems = [I4] + sorted(e for e in seen if e != I4)
    e2i = {e: i for i, e in enumerate(elems)}
    m = len(elems)
    mul = [[e2i[mat4_mul(elems[i], elems[j])] for j in range(m)] for i in range(m)]
    inv = [0] * m
    for i in range(m):
        for j in range(m):
            if mul[i][j] == 0:
                inv[i] = j
    return mul, inv


def build_disjoint_14_groups() -> List[Tuple[str, List[List[int]], List[int]]]:
    def cyc(k: int) -> Tuple[List[List[int]], List[int]]:
        g = tuple((i + 1) % k for i in range(k))
        return closure_perm_group([g])

    def prod_cyc(k1: int, k2: int) -> Tuple[List[List[int]], List[int]]:
        g1 = tuple((i + 1) % k1 for i in range(k1)) + tuple(k1 + j for j in range(k2))
        g2 = tuple(i for i in range(k1)) + tuple(k1 + (j + 1) % k2 for j in range(k2))
        return closure_perm_group([g1, g2])

    c2_3_g1 = (1, 0, 2, 3, 4, 5)
    c2_3_g2 = (0, 1, 3, 2, 4, 5)
    c2_3_g3 = (0, 1, 2, 3, 5, 4)

    # S_3 via (0 1 2) and (0 1); D_4 via (0 1 2 3) and (0 3)(1 2); A_4 via (0 1 2) and (0 1)(2 3)
    return [
        ("Z_2", *cyc(2)),
        ("Z_3", *cyc(3)),
        ("Z_4", *cyc(4)),
        ("V_4", *prod_cyc(2, 2)),
        ("Z_5", *cyc(5)),
        ("Z_6", *cyc(6)),
        ("S_3", *closure_perm_group([(1, 2, 0), (1, 0, 2)])),
        ("Z_7", *cyc(7)),
        ("Z_8", *cyc(8)),
        ("C4xC2", *prod_cyc(4, 2)),
        ("C2^3", *closure_perm_group([c2_3_g1, c2_3_g2, c2_3_g3])),
        ("D_4", *closure_perm_group([(1, 2, 3, 0), (3, 2, 1, 0)])),
        ("Q_8", *closure_q8_mat4()),
        ("A_4", *closure_perm_group([(1, 2, 0, 3), (1, 0, 3, 2)])),
    ]


# ==================== Disjoint T2 ====================

def recompute_t2(by_g: Dict[str, Tuple[List[List[int]], List[int]]]) -> Dict:
    L, T = 32, 16
    x0, t0 = 16, 4
    cone: Set[Tuple[int, int]] = {(x0, t0)}
    frontier = [(x0, t0)]
    while frontier:
        nf = []
        for x, t in frontier:
            if t < T:
                for nx in (x, (x - 1) % L):
                    if (nx, t + 1) not in cone:
                        cone.add((nx, t + 1))
                        nf.append((nx, t + 1))
        frontier = nf

    tris = []
    for t in range(T):
        for x in range(L):
            tris.append(((x, t), ((x + 1) % L, t), (x, t + 1)))
            tris.append(((x, t + 1), ((x + 1) % L, t + 1), ((x + 1) % L, t)))

    ns_out = {}
    coll_out = {}
    for gname in ("Z_3", "S_3", "A_4"):
        mul, inv = by_g[gname]
        n = len(mul)
        gauge = {(x, t): ((x * 5 + t * 3 + 1) % (n - 1)) + 1 for (x, t) in cone}
        out_chg = 0
        in_nf = 0
        for a, b, c in tris:
            hol = 0
            for u, v in ((a, b), (b, c), (c, a)):
                base = 0
                if u == (x0, t0) and v == (x0, t0 + 1):
                    base = 1
                elif u == (x0, t0 + 1) and v == (x0, t0):
                    base = inv[1]
                e = mul[mul[inv[gauge.get(u, 0)]][base]][gauge.get(v, 0)]
                hol = mul[hol][e]
            if a not in cone and b not in cone and c not in cone:
                if hol != 0:
                    out_chg += 1
            elif hol != 0:
                in_nf += 1
        ns_out[gname] = {
            "V": L * (T + 1),
            "F": len(tris),
            "cone_vertices": len(cone),
            "outside_holonomy_changes": out_chg,
            "inside_nonflat_triangles": in_nf,
        }
        nz = 0
        dist: Set[int] = set()
        for a in range(1, n):
            for b in range(1, n):
                w = mul[mul[inv[a]][inv[b]]][mul[a][b]]
                if w != 0:
                    nz += 1
                    dist.add(w)
        coll_out[gname] = {
            "nontrivial_pairs": (n - 1) * (n - 1),
            "nonzero_commutator_wakes": nz,
            "distinct_nonzero_wake_charges": len(dist),
        }

    # Disjoint Part 2B foliated simulator
    def sim(name: str, pin_t: int) -> Tuple[Dict, Dict[Tuple[int, int], int], Set[Tuple[int, int]]]:
        L0, T_lay = 16, 24
        dd = [[2] * L0]
        du: List[List[int]] = []
        fwd: Dict[Tuple[int, int], List[Tuple[int, int]]] = {}
        pin = 8
        flips = 0
        for t in range(T_lay):
            Lt = L0 + t
            Ln = Lt + 1
            dc = [1] * Lt
            dc[(t * 7 + 3) % Lt] += 1
            p2 = (t * 5 + 2) % Lt
            if dc[(p2 + 1) % Lt] > 0:
                dc[p2] += 1
                dc[(p2 + 1) % Lt] -= 1
            pv = pin if (pin_t >= 0 and t >= pin_t) else -1
            busy = [0] * Lt
            for i in range(Lt):
                j = (i + 1) % Lt
                if busy[i] == 1 or busy[j] == 1 or i == pv or j == pv:
                    continue
                ui, uj = 1 + dc[i], 1 + dc[j]
                e0 = (dd[t][i] + ui - 4) ** 2 + (dd[t][j] + uj - 4) ** 2
                bd = 0
                be = e0
                if dc[i] >= 1:
                    e1 = (dd[t][i] + ui - 5) ** 2 + (dd[t][j] + uj - 3) ** 2
                    if e1 < be:
                        be, bd = e1, 1
                if dc[j] >= 1:
                    e2 = (dd[t][i] + ui - 3) ** 2 + (dd[t][j] + uj - 5) ** 2
                    if e2 < be:
                        be, bd = e2, -1
                if bd != 0:
                    dc[i] -= bd
                    dc[j] += bd
                    busy[i] = 1
                    busy[j] = 1
                    flips += 1
            du.append([1 + x for x in dc])
            ddn = [0] * Ln
            tj = 0
            for i in range(Lt):
                fl = [(tj % Ln, t + 1)]
                ddn[tj % Ln] += 1
                for _ in range(dc[i]):
                    tj += 1
                    fl.append((tj % Ln, t + 1))
                    ddn[tj % Ln] += 1
                fwd[(i, t)] = fl
            dd.append(ddn)
            if pin_t >= 0 and t >= pin_t:
                pin = fwd[(pin, t)][0][0]
        cset: Set[Tuple[int, int]] = {(8, 6)}
        q = deque([(8, 6)])
        while q:
            u = q.popleft()
            for nb in fwd.get(u, ()):
                if nb not in cset:
                    cset.add(nb)
                    q.append(nb)
        dm: Dict[Tuple[int, int], int] = {}
        et, isq, ic, osq, oc, md = 0, 0, 0, 0, 0, 0
        for t in range(1, T_lay):
            for i in range(L0 + t):
                dg = 2 + dd[t][i] + du[t][i]
                if dg > md:
                    md = dg
                sq = (dg - 6) ** 2
                et += sq
                dm[(i, t)] = dg
                if (i, t) in cset:
                    isq += sq
                    ic += 1
                else:
                    osq += sq
                    oc += 1
        return (
            {
                "name": name,
                "pinned_from_t": pin_t,
                "total_flips": flips,
                "E_curv_interior": et,
                "max_deg": md,
                "cone_interior_verts": ic,
                "cone_sq_sum": isq,
                "outside_interior_verts": oc,
                "outside_sq_sum": osq,
            },
            dm,
            cset,
        )

    def has_comm(gname: str) -> int:
        mul, inv = by_g[gname]
        n = len(mul)
        for a in range(1, n):
            for b in range(1, n):
                if mul[mul[inv[a]][inv[b]]][mul[a][b]] != 0:
                    return 1
        return 0

    specs = [
        ("Flat_Foliated", -1),
        ("Abelian_Z3_Collision", 6 if has_comm("Z_3") == 1 else -1),
        ("NonAbelian_S3_Collision", 6 if has_comm("S_3") == 1 else -1),
        ("NonAbelian_A4_Collision", 6 if has_comm("A_4") == 1 else -1),
        ("Static_Z3_Worldline_Control", 6),
    ]
    res0, dm0, c0 = sim(specs[0][0], specs[0][1])
    res0["inside_cone_deg_diffs_vs_flat"] = 0
    res0["outside_cone_deg_diffs_vs_flat"] = 0
    scs = [res0]
    for nm, pt in specs[1:]:
        rec, dm, _ = sim(nm, pt)
        idiff = sum(1 for v, d in dm.items() if d != dm0[v] and v in c0)
        odiff = sum(1 for v, d in dm.items() if d != dm0[v] and v not in c0)
        rec["inside_cone_deg_diffs_vs_flat"] = idiff
        rec["outside_cone_deg_diffs_vs_flat"] = odiff
        scs.append(rec)

    by_sc = {s["name"]: s for s in scs}
    return {
        "part2a_no_signaling": ns_out,
        "part2a_collision_census": coll_out,
        "part2b_scenarios": scs,
        "summary": {
            "zero_outside_holonomy_changes_all": 1 if all(v["outside_holonomy_changes"] == 0 for v in ns_out.values()) else 0,
            "abelian_z3_zero_wakes": 1 if coll_out["Z_3"]["nonzero_commutator_wakes"] == 0 else 0,
            "nonabelian_s3_a4_nonzero_wakes": 1 if (
                coll_out["S_3"]["nonzero_commutator_wakes"] == 18 and coll_out["A_4"]["nonzero_commutator_wakes"] == 96
            ) else 0,
            "zero_outside_cone_deg_diffs_all": 1 if all(s["outside_cone_deg_diffs_vs_flat"] == 0 for s in scs) else 0,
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


# ==================== Disjoint T3: Dense-Row Mod-p Elimination + Disjoint Lens Pachner ====================

def dense_rref_nullspace_mod_p(sparse_rows: List[List[Tuple[int, int]]], n_cols: int, p: int) -> Tuple[int, List[List[int]]]:
    """Disjoint F_2 bitset-integer & F_3 sorted-pair-list RREF (independent of producer's dict-based RREF)."""
    if p == 2:
        piv_bits: Dict[int, int] = {}
        for srow in sparse_rows:
            mask = 0
            for c, v in srow:
                if (v & 1) == 1:
                    mask ^= 1 << c
            while mask != 0:
                # lowest set bit
                lsb = mask & (-mask)
                lead = lsb.bit_length() - 1
                if lead in piv_bits:
                    mask ^= piv_bits[lead]
                else:
                    piv_bits[lead] = mask
                    break
        # Back-substitute upward
        for pc in sorted(piv_bits.keys(), reverse=True):
            pm = piv_bits[pc]
            rem = pm ^ (1 << pc)
            while rem != 0:
                lsb = rem & (-rem)
                c = lsb.bit_length() - 1
                rem ^= lsb
                if c in piv_bits:
                    pm ^= piv_bits[c]
            piv_bits[pc] = pm
        free_cols = [c for c in range(n_cols) if c not in piv_bits]
        basis = []
        for fc in free_cols:
            vec = [0] * n_cols
            vec[fc] = 1
            bit = 1 << fc
            for pc, pm in piv_bits.items():
                if (pm & bit) != 0:
                    vec[pc] = 1
            basis.append(vec)
        return len(piv_bits), basis

    # p == 3: sorted tuple-list elimination [(col, val), ...]
    def combine_f3(a: List[Tuple[int, int]], b: List[Tuple[int, int]], scale: int) -> List[Tuple[int, int]]:
        out: List[Tuple[int, int]] = []
        ia, ib = 0, 0
        la, lb = len(a), len(b)
        while ia < la and ib < lb:
            ca, va = a[ia]
            cb, vb = b[ib]
            if ca < cb:
                out.append((ca, va))
                ia += 1
            elif cb < ca:
                nv = (-scale * vb) % 3
                if nv != 0:
                    out.append((cb, nv))
                ib += 1
            else:
                nv = (va - scale * vb) % 3
                if nv != 0:
                    out.append((ca, nv))
                ia += 1
                ib += 1
        while ia < la:
            out.append(a[ia])
            ia += 1
        while ib < lb:
            cb, vb = b[ib]
            nv = (-scale * vb) % 3
            if nv != 0:
                out.append((cb, nv))
            ib += 1
        return out

    piv_lst: Dict[int, List[Tuple[int, int]]] = {}
    for srow in sparse_rows:
        acc: Dict[int, int] = {}
        for c, v in srow:
            acc[c] = (acc.get(c, 0) + v) % 3
        row = sorted((c, v) for c, v in acc.items() if v != 0)
        while row:
            lead, lv = row[0]
            if lead in piv_lst:
                row = combine_f3(row, piv_lst[lead], lv)
            else:
                if lv == 2:
                    row = [(c, (v * 2) % 3) for c, v in row]
                piv_lst[lead] = row
                break
    for pc in sorted(piv_lst.keys(), reverse=True):
        row = piv_lst[pc]
        idx = 1
        while idx < len(row):
            c, v = row[idx]
            if c in piv_lst:
                row = combine_f3(row, piv_lst[c], v)
            else:
                idx += 1
        piv_lst[pc] = row
    free_cols = [c for c in range(n_cols) if c not in piv_lst]
    basis = []
    for fc in free_cols:
        vec = [0] * n_cols
        vec[fc] = 1
        for pc, row in piv_lst.items():
            for c, v in row:
                if c == fc:
                    vec[pc] = (-v) % 3
                    break
        basis.append(vec)
    return len(piv_lst), basis


def dense_rank_mod_p(mat: List[List[int]], p: int) -> int:
    if not mat:
        return 0
    nc = len(mat[0])
    pivs: Dict[int, List[int]] = {}
    for r0 in mat:
        row = [v % p for v in r0]
        for c in range(nc):
            val = row[c]
            if val == 0:
                continue
            if c in pivs:
                pr = pivs[c]
                for k in range(c, nc):
                    if pr[k] != 0:
                        row[k] = (row[k] - val * pr[k]) % p
            else:
                if val != 1:
                    inv_v = p - 1
                    for k in range(c, nc):
                        if row[k] != 0:
                            row[k] = (row[k] * inv_v) % p
                pivs[c] = row
                break
    return len(pivs)


def disjoint_h3_mod_p(mul: List[List[int]], inv: List[int], p: int) -> Dict:
    n = len(mul)
    m = n - 1
    nc = m * m * m

    def i3(a: int, b: int, c: int) -> int:
        return ((a - 1) * m + (b - 1)) * m + (c - 1)

    zrows: List[List[Tuple[int, int]]] = []
    for a in range(1, n):
        for b in range(1, n):
            ab = mul[a][b]
            for c in range(1, n):
                bc = mul[b][c]
                for d in range(1, n):
                    cd = mul[c][d]
                    sr = [(i3(b, c, d), 1), (i3(a, b, c), 1)]
                    if ab != 0:
                        sr.append((i3(ab, c, d), p - 1))
                    if bc != 0:
                        sr.append((i3(a, bc, d), 1))
                    if cd != 0:
                        sr.append((i3(a, b, cd), p - 1))
                    zrows.append(sr)
    _, zbasis = dense_rref_nullspace_mod_p(zrows, nc, p)

    brows: List[List[Tuple[int, int]]] = []
    for x in range(1, n):
        for y in range(1, n):
            sr: List[Tuple[int, int]] = []
            for a in range(1, n):
                sr.append((i3(a, x, y), 1))
                b = mul[inv[a]][x]
                if b != 0:
                    sr.append((i3(a, b, y), p - 1))
            for b in range(1, n):
                c = mul[inv[b]][y]
                if c != 0:
                    sr.append((i3(x, b, c), 1))
            for c in range(1, n):
                sr.append((i3(x, y, c), p - 1))
            brows.append(sr)
    dim_b3, _ = dense_rref_nullspace_mod_p(brows, nc, p)
    dim_h3 = len(zbasis) - dim_b3

    s3p = [((0, 1, 2), 1), ((1, 2, 0), 1), ((2, 0, 1), 1), ((0, 2, 1), p - 1), ((2, 1, 0), p - 1), ((1, 0, 2), p - 1)]
    ctriples = [
        (a, b, c)
        for a in range(1, n)
        for b in range(1, n)
        if mul[a][b] == mul[b][a]
        for c in range(1, n)
        if mul[a][c] == mul[c][a] and mul[b][c] == mul[c][b]
    ]
    t3_mat = [
        [sum(sg * w[i3(tr[pm[0]], tr[pm[1]], tr[pm[2]])] for pm, sg in s3p) % p for tr in ctriples]
        for w in zbasis
    ]
    dim_dw_t3 = dense_rank_mod_p(t3_mat, p)

    ord_p = []
    for g in range(1, n):
        cur = g
        for _ in range(p - 1):
            cur = mul[cur][g]
        if cur == 0:
            ord_p.append(g)

    lp_mat = []
    ww: List[int] = []
    wg = 0
    for w in zbasis:
        ev = []
        for g in ord_p:
            s = 0
            gk = g
            for _ in range(1, p):
                s = (s + w[i3(g, gk, g)]) % p
                gk = mul[gk][g]
            ev.append(s)
            if s != 0 and not ww:
                ww = w
                wg = g
        lp_mat.append(ev)
    dim_dw_lp = dense_rank_mod_p(lp_mat, p)

    return {
        "dim_H3": dim_h3,
        "dim_DW_T3": dim_dw_t3,
        "order_p_elements": len(ord_p),
        "dim_DW_Lp": dim_dw_lp,
        "_ww": ww,
        "_wg": wg,
        "_ord_p": ord_p,
        "_zb": zbasis,
    }


def disjoint_rp3_and_l31_pachner(
    base_tets: List[Tuple[int, int, int, int]],
    base_hol: Dict[Tuple[int, int], int],
    n_verts: int,
    gname: str,
    mul: List[List[int]],
    inv: List[int],
    gen_g: int,
    w3: List[int],
    p: int,
) -> Dict:
    pows = [0]
    cur = 0
    for _ in range(p - 1):
        cur = mul[cur][gen_g]
        pows.append(cur)
    eg = {e: pows[r] for e, r in base_hol.items()}
    cx = Disjoint3D(base_tets, n_verts)
    n = len(mul)
    m = n - 1

    def nf_count() -> int:
        bad = 0
        for fs in cx.f_inc:
            a, b, c = sorted(fs)
            if mul[mul[eg[(a, b)]][eg[(b, c)]]][eg[(c, a)]] != 0:
                bad += 1
        return bad

    def dw_sum() -> int:
        if not w3:
            return 0
        tot = 0
        for sid in cx.live_ids():
            t = cx.slots[sid]
            prs = sorted((t[k], k) for k in range(4))
            ordk = [pr[1] for pr in prs]
            iv = sum(1 for i in range(4) for j in range(i + 1, 4) if ordk[i] > ordk[j])
            sg = 1 if (iv % 2) == 0 else -1
            v0, v1, v2, v3 = prs[0][0], prs[1][0], prs[2][0], prs[3][0]
            g01, g12, g23 = eg[(v0, v1)], eg[(v1, v2)], eg[(v2, v3)]
            if g01 != 0 and g12 != 0 and g23 != 0:
                tot = (tot + sg * w3[((g01 - 1) * m + (g12 - 1)) * m + (g23 - 1)]) % p
        return tot

    init_nf = nf_count()
    init_dw = dw_sum()
    m14, m23, m32, mis = 0, 0, 0, 0

    for step in range(1, 51):
        live = cx.live_ids()
        sid = live[(step * 2654435761) % len(live)]
        a, b, c, d = cx.slots[sid]
        w = cx.n_verts
        cx.n_verts += 1
        h = (step * 7 + 3) % n
        eg[(a, w)] = h
        eg[(w, a)] = inv[h]
        for u in (b, c, d):
            guw = mul[eg[(u, a)]][h]
            eg[(u, w)] = guw
            eg[(w, u)] = inv[guw]
        cx.remove(sid)
        cx.add((w, b, c, d))
        cx.add((a, w, c, d))
        cx.add((a, b, w, d))
        cx.add((a, b, c, w))
        m14 += 1
        if dw_sum() != init_dw:
            mis += 1

    for step in range(1, 51):
        fks = sorted(tuple(sorted(fs)) for fs in cx.f_inc.keys())
        st = (step * 2654435761) % len(fks)
        for off in range(len(fks)):
            fk = fks[(st + off) % len(fks)]
            lst = cx.f_inc.get(frozenset(fk))
            if not lst or len(lst) != 2:
                continue
            pp, x, y, z = _orient_with_fk(cx.slots[lst[0]], fk)
            qq, _, _, _ = _orient_with_fk(cx.slots[lst[1]], fk)
            if pp == qq or ((pp, qq) if pp < qq else (qq, pp)) in cx.e_inc:
                continue
            gpq = mul[eg[(pp, x)]][eg[(x, qq)]]
            eg[(pp, qq)] = gpq
            eg[(qq, pp)] = inv[gpq]
            s1, s2 = lst[0], lst[1]
            cx.remove(s1)
            cx.remove(s2)
            cx.add((pp, qq, x, y))
            cx.add((pp, qq, y, z))
            cx.add((pp, qq, z, x))
            m23 += 1
            if dw_sum() != init_dw:
                mis += 1
            break

    for step in range(1, 51):
        eks = [ek for ek in sorted(cx.e_inc.keys()) if len(cx.e_inc[ek]) == 3]
        if not eks:
            break
        st = (step * 2654435761) % len(eks)
        for off in range(len(eks)):
            ek = eks[(st + off) % len(eks)]
            ring = cx._ring(ek, 3)
            if not ring:
                continue
            x, y, z = ring
            if frozenset((x, y, z)) in cx.f_inc:
                continue
            pp, qq = ek
            for ss in list(cx.e_inc[ek]):
                cx.remove(ss)
            cx.add((pp, x, y, z))
            cx.add((qq, x, z, y))
            m32 += 1
            if dw_sum() != init_dw:
                mis += 1
            break

    return {
        "group": gname,
        "p": p,
        "init_nonflat": init_nf,
        "final_nonflat": nf_count(),
        "init_dw_nonzero": 1 if init_dw != 0 else 0,
        "final_dw_nonzero": 1 if dw_sum() != 0 else 0,
        "m14": m14,
        "m23": m23,
        "m32": m32,
        "dw_mismatches": mis,
        "final_V": cx.n_verts,
        "final_T": cx.n_alive,
    }


def build_rp3_disjoint() -> Tuple[List[Tuple[int, int, int, int]], Dict[Tuple[int, int], int], int]:
    t16 = []
    for sg in itertools.product((1, -1), repeat=4):
        vs = [sg[0] * 1, sg[1] * 2, sg[2] * 3, sg[3] * 4]
        if sg[0] * sg[1] * sg[2] * sg[3] == -1:
            vs[2], vs[3] = vs[3], vs[2]
        t16.append((vs[0], vs[1], vs[2], vs[3]))
    raw = []
    seen: Set[frozenset] = set()
    rhol: Dict[Tuple[Tuple[int, ...], Tuple[int, ...]], int] = {}
    for t in t16:
        for pm in itertools.permutations(t):
            ix = [t.index(x) for x in pm]
            iv = sum(1 for i in range(4) for j in range(i + 1, 4) if ix[i] > ix[j])
            q_lst = []
            r_lst = []
            for k in (1, 2, 3, 4):
                a = tuple(sorted(pm[:k]))
                b = tuple(sorted(-x for x in pm[:k]))
                if a < b:
                    q_lst.append(a)
                    r_lst.append(0)
                else:
                    q_lst.append(b)
                    r_lst.append(1)
            q = tuple(q_lst)
            rs = tuple(r_lst)
            if iv % 2 == 1:
                q = (q[0], q[1], q[3], q[2])
                rs = (rs[0], rs[1], rs[3], rs[2])
            if frozenset(q) not in seen:
                seen.add(frozenset(q))
                raw.append(q)
                for i in range(4):
                    for j in range(4):
                        if i != j:
                            rhol[(q[i], q[j])] = (rs[j] - rs[i]) % 2
    vl = sorted({v for t in raw for v in t})
    v2i = {v: i for i, v in enumerate(vl)}
    return (
        [(v2i[a], v2i[b], v2i[c], v2i[d]) for a, b, c, d in raw],
        {(v2i[u], v2i[v]): r for (u, v), r in rhol.items()},
        len(vl),
    )


def build_l31_disjoint() -> Tuple[List[Tuple[int, int, int, int]], Dict[Tuple[int, int], int], int]:
    ts3 = [((0, i), (0, (i + 1) % 6), (1, j), (1, (j + 1) % 6)) for i in range(6) for j in range(6)]
    raw = []
    seen: Set[frozenset] = set()
    rhol: Dict[Tuple[Tuple[Tuple[int, int], ...], Tuple[Tuple[int, int], ...]], int] = {}
    for t in ts3:
        for pm in itertools.permutations(t):
            ix = [t.index(x) for x in pm]
            iv = sum(1 for i in range(4) for j in range(i + 1, 4) if ix[i] > ix[j])
            ql = []
            rl = []
            for k in (1, 2, 3, 4):
                s = tuple(sorted(pm[:k]))
                shs = [tuple(sorted((tp, (kk + 2 * r) % 6) for tp, kk in s)) for r in range(3)]
                c = min(shs)
                r_hit = 0
                for r in range(3):
                    if tuple(sorted((tp, (kk + 2 * r) % 6) for tp, kk in c)) == s:
                        r_hit = r
                        break
                ql.append(c)
                rl.append(r_hit)
            q = tuple(ql)
            rs = tuple(rl)
            if iv % 2 == 1:
                q = (q[0], q[1], q[3], q[2])
                rs = (rs[0], rs[1], rs[3], rs[2])
            if frozenset(q) not in seen:
                seen.add(frozenset(q))
                raw.append(q)
                for i in range(4):
                    for j in range(4):
                        if i != j:
                            rhol[(q[i], q[j])] = (rs[j] - rs[i]) % 3
    vl = sorted({v for t in raw for v in t})
    v2i = {v: i for i, v in enumerate(vl)}
    return (
        [(v2i[a], v2i[b], v2i[c], v2i[d]) for a, b, c, d in raw],
        {(v2i[u], v2i[v]): r for (u, v), r in rhol.items()},
        len(vl),
    )


def recompute_t3(
    groups: List[Tuple[str, List[List[int]], List[int]]],
) -> Dict:
    by = {nm: (mul, inv) for nm, mul, inv in groups}
    census = []
    c2: Dict[str, Dict] = {}
    c3: Dict[str, Dict] = {}
    for nm, mul, inv in groups:
        r2 = disjoint_h3_mod_p(mul, inv, 2)
        r3 = disjoint_h3_mod_p(mul, inv, 3)
        c2[nm] = r2
        c3[nm] = r3
        census.append(
            {
                "group": nm,
                "order": len(mul),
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

    rp3_t, rp3_h, rp3_v = build_rp3_disjoint()
    l31_t, l31_h, l31_v = build_l31_disjoint()

    rp3_checks = []
    for gname in ("Z_2", "V_4", "S_3", "D_4", "Q_8", "C2^3", "A_4"):
        mul, inv = by[gname]
        r2 = c2[gname]
        gen_g = r2["_wg"] if r2["_wg"] != 0 else r2["_ord_p"][0]
        w3 = r2["_ww"] if r2["_ww"] else (r2["_zb"][0] if r2["_zb"] else [])
        rp3_checks.append(disjoint_rp3_and_l31_pachner(rp3_t, rp3_h, rp3_v, gname, mul, inv, gen_g, w3, 2))

    l31_checks = []
    for gname in ("Z_3", "Z_6", "S_3", "A_4"):
        mul, inv = by[gname]
        r3 = c3[gname]
        gen_g = r3["_wg"] if r3["_wg"] != 0 else r3["_ord_p"][0]
        w3 = r3["_ww"] if r3["_ww"] else (r3["_zb"][0] if r3["_zb"] else [])
        l31_checks.append(disjoint_rp3_and_l31_pachner(l31_t, l31_h, l31_v, gname, mul, inv, gen_g, w3, 3))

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
    expected = json.loads(PRODUCER_JSON.read_text(encoding="utf-8"))
    groups = build_disjoint_14_groups()
    by_g = {nm: (mul, inv) for nm, mul, inv in groups}

    rec = {
        "theorem1": recompute_t1(),
        "theorem2": recompute_t2(by_g),
        "theorem3": recompute_t3(groups),
    }

    d1, l1, m1 = diff_json_trees(expected["theorem1"], rec["theorem1"], "theorem1")
    d2, l2, m2 = diff_json_trees(expected["theorem2"], rec["theorem2"], "theorem2")
    d3, l3, m3 = diff_json_trees(expected["theorem3"], rec["theorem3"], "theorem3")
    top_diff = 0 if set(expected.keys()) == set(rec.keys()) else 1

    verdict = "PASS" if (d1 == 0 and d2 == 0 and d3 == 0 and top_diff == 0) else "FAIL"
    print(f"T1_diffs={d1}({l1} leaves) T2_diffs={d2}({l2} leaves) T3_diffs={d3}({l3} leaves) top_diff={top_diff} -> {verdict}")
    for msg in m1 + m2 + m3:
        print("DIFF:", msg)
    sys.exit(0 if verdict == "PASS" else 1)


if __name__ == "__main__":
    main()
