#!/usr/bin/env python3
"""QHC-6 Probe 1: Lifting the Geometry Wall to 3D Orientable Simplicial Complexes.

Pure-listening Notebook Room script (Guardrails 7-11, zero experimental asserts):
Compares five zero-parameter 3D orientable simplicial regimes side-by-side (T >= 1,000):
  1. Flat_T3_Control    (6x6x6 periodic Kuhn T^3: V=216, E=1,512, F=2,592, T=1,296, chi=0)
  2. 3A_Unconstrained   (S^3: 500 1-4 + up to 250 unconstrained 2-3 Pachner moves)
  3. 3B_Apollonian_14   (S^3: 500 pure 1-4 stacked subdivisions, 0 2-3/3-2 moves)
  4. 3C_CurvSmooth_d5   (S^3: 500 1-4 + strictly decreasing 2-3/3-2 for E_curv(d*=5))
  5. 3C_CurvSmooth_d6   (S^3: 500 1-4 + strictly decreasing 2-3/3-2 for E_curv(d*=6))

Observables computed identically across all five regimes:
  - Exact V, E, F, T, chi = V - E + F - T, min/max edge degree, E_curv(5), E_curv(6),
  - Exact vertex-graph BFS ball sums (r=1..8), saturation, cumulative & step d_ball,
  - Exact zero-noise 4-regular dual-graph lazy random walk (T_lazy = (4I + A_{T*}) / 8)
    scaled integer return sums R_int_sum(sigma) over 64 evenly-spaced dual tetrahedra
    and doubling spectral dimension d_s(sigma -> 2*sigma) at (4->8, 8->16, 16->32).
"""

import itertools
import json
import math
import pathlib
import time
from collections import deque
from typing import Dict, List, Set, Tuple

OUT_PATH = pathlib.Path(__file__).resolve().parent / "probe1_raw.json"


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
    """Return (apex, x, y, z) positively oriented so outward face opposite apex is (x, y, z)
    with sorted((x, y, z)) == face_key."""
    a, b, c, d = t
    for apex, f in ((a, (b, c, d)), (b, (a, d, c)), (c, (a, b, d)), (d, (a, c, b))):
        if tuple(sorted(f)) == face_key:
            return (apex, f[0], f[1], f[2])
    raise ValueError("face_key not in tet")


class SimplicialComplex3D:
    """Closed orientable 3D simplicial complex supporting exact 1-4, 2-3, and 3-2 Pachner moves."""

    def __init__(self, tets: List[Tuple[int, int, int, int]], n_verts: int) -> None:
        self.n_verts = n_verts
        self.tets: Dict[int, Tuple[int, int, int, int]] = {}
        self.tet_order: List[int] = []
        self.next_tid = 0
        # face_key (sorted 3-tuple) -> list of up to 2 tids
        self.face_to_tets: Dict[Tuple[int, int, int], List[int]] = {}
        # edge_key (sorted 2-tuple) -> set of incident tids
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

    def delta_e_23(self, p: int, q: int, x: int, y: int, z: int, d_star: int) -> int:
        de = (3 - d_star) * (3 - d_star)
        for u, v in ((x, y), (y, z), (z, x)):
            ek = (u, v) if u < v else (v, u)
            d = len(self.edge_to_tets[ek])
            de += (d - 1 - d_star) ** 2 - (d - d_star) ** 2
        for u, v in ((p, x), (p, y), (p, z), (q, x), (q, y), (q, z)):
            ek = (u, v) if u < v else (v, u)
            d = len(self.edge_to_tets[ek])
            de += (d + 1 - d_star) ** 2 - (d - d_star) ** 2
        return de

    def apply_23(self, fk: Tuple[int, int, int], p: int, q: int, x: int, y: int, z: int) -> None:
        t1_id, t2_id = list(self.face_to_tets[fk])
        self._remove_tet(t1_id)
        self._remove_tet(t2_id)
        self._add_tet((p, q, x, y))
        self._add_tet((p, q, y, z))
        self._add_tet((p, q, z, x))

    def check_32(self, ek: Tuple[int, int]) -> Tuple[bool, Tuple[int, int, int, int, int]]:
        tset = self.edge_to_tets.get(ek)
        if not tset or len(tset) != 3:
            return False, (0, 0, 0, 0, 0)
        p, q = ek
        # Extract the cyclic equator (x -> y -> z -> x) from the 3 positively oriented tets
        arcs: Dict[int, int] = {}
        for tid in tset:
            t = self.tets[tid]
            # Find the two other vertices (u, v) such that (p, q, u, v) is positively oriented
            others = [v for v in t if v != p and v != q]
            if len(others) != 2:
                return False, (0, 0, 0, 0, 0)
            u, v = others[0], others[1]
            # Check parity of permutation from t to (p, q, u, v)
            cand = (p, q, u, v)
            pos = {val: idx for idx, val in enumerate(t)}
            perm = [pos[val] for val in cand]
            inv_c = sum(1 for i in range(4) for j in range(i + 1, 4) if perm[i] > perm[j])
            if inv_c % 2 == 1:
                u, v = v, u
            if u in arcs:
                return False, (0, 0, 0, 0, 0)
            arcs[u] = v
        if len(arcs) != 3:
            return False, (0, 0, 0, 0, 0)
        x = min(arcs.keys())
        y = arcs[x]
        z = arcs.get(y, -1)
        if z == -1 or arcs.get(z, -1) != x or len({x, y, z}) != 3:
            return False, (0, 0, 0, 0, 0)
        fk = tuple(sorted((x, y, z)))
        if fk in self.face_to_tets:
            return False, (0, 0, 0, 0, 0)
        return True, (p, q, x, y, z)

    def delta_e_32(self, p: int, q: int, x: int, y: int, z: int, d_star: int) -> int:
        de = -((3 - d_star) * (3 - d_star))
        for u, v in ((x, y), (y, z), (z, x)):
            ek = (u, v) if u < v else (v, u)
            d = len(self.edge_to_tets[ek])
            de += (d + 1 - d_star) ** 2 - (d - d_star) ** 2
        for u, v in ((p, x), (p, y), (p, z), (q, x), (q, y), (q, z)):
            ek = (u, v) if u < v else (v, u)
            d = len(self.edge_to_tets[ek])
            de += (d - 1 - d_star) ** 2 - (d - d_star) ** 2
        return de

    def apply_32(self, ek: Tuple[int, int], p: int, q: int, x: int, y: int, z: int) -> None:
        tids = list(self.edge_to_tets[ek])
        for tid in tids:
            self._remove_tet(tid)
        self._add_tet((p, x, y, z))
        self._add_tet((q, x, z, y))

    def eval_metrics(self) -> Dict[str, object]:
        v_cnt = self.n_verts
        e_cnt = len(self.edge_to_tets)
        f_cnt = len(self.face_to_tets)
        t_cnt = len(self.tets)
        chi = v_cnt - e_cnt + f_cnt - t_cnt
        edegs = [len(s) for s in self.edge_to_tets.values()]
        e_curv_5 = sum((d - 5) ** 2 for d in edegs)
        e_curv_6 = sum((d - 6) ** 2 for d in edegs)

        # Vertex adjacency for BFS ball volumes r=1..8
        adj_s: List[Set[int]] = [set() for _ in range(v_cnt)]
        for u, v in self.edge_to_tets.keys():
            adj_s[u].add(v)
            adj_s[v].add(u)
        adj = [sorted(s) for s in adj_s]
        sum_balls = [0] * 8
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
                sum_balls[r - 1] += acc
        mean_b = [round(s / v_cnt, 4) for s in sum_balls]
        sat_f = [round(s / (v_cnt * v_cnt), 4) for s in sum_balls]
        d_cum = {str(r): round(math.log(sum_balls[r - 1] / v_cnt) / math.log(r), 4) for r in range(2, 9)}
        d_step = {
            str(r): round(math.log(sum_balls[r - 1] / sum_balls[r - 2]) / math.log(r / (r - 1)), 4)
            for r in range(2, 9)
        }
        unsat = [r for r in range(2, 9) if sum_balls[r - 1] * 10 < 3 * v_cnt * v_cnt]
        r_u = max(unsat) if unsat else 1

        # Exact 4-regular dual-graph lazy random walk T_lazy = (4I + A_{T*}) / 8
        live = self.live_tids()
        tid_to_idx = {tid: idx for idx, tid in enumerate(live)}
        dual_nbrs: List[Tuple[int, int, int, int]] = []
        for tid in live:
            t = self.tets[tid]
            nb = []
            for f in tet_oriented_faces(t):
                fk = tuple(sorted(f))
                pair = self.face_to_tets[fk]
                other = pair[1] if pair[0] == tid else pair[0]
                nb.append(tid_to_idx[other])
            dual_nbrs.append((nb[0], nb[1], nb[2], nb[3]))

        n_samples = 64
        sample_ts = [(i * t_cnt) // n_samples for i in range(n_samples)]
        r_int_sum = [0] * 32
        for st in sample_ts:
            w = {st: 1}
            for sig in range(1, 33):
                nw: Dict[int, int] = {}
                for f, val in w.items():
                    nw[f] = nw.get(f, 0) + 4 * val
                    n0, n1, n2, n3 = dual_nbrs[f]
                    nw[n0] = nw.get(n0, 0) + val
                    nw[n1] = nw.get(n1, 0) + val
                    nw[n2] = nw.get(n2, 0) + val
                    nw[n3] = nw.get(n3, 0) + val
                w = nw
                r_int_sum[sig - 1] += w.get(st, 0)

        p_ret = [r_int_sum[s - 1] / (n_samples * (8 ** s)) for s in range(1, 33)]
        ds_doub = {}
        for s1, s2 in ((4, 8), (8, 16), (16, 32)):
            ds_doub[f"{s1}_to_{s2}"] = round(-2.0 * math.log2(p_ret[s2 - 1] / p_ret[s1 - 1]), 4)

        return {
            "V": v_cnt,
            "E": e_cnt,
            "F": f_cnt,
            "T": t_cnt,
            "chi": chi,
            "min_edge_deg": min(edegs),
            "max_edge_deg": max(edegs),
            "E_curv_d5": e_curv_5,
            "E_curv_d6": e_curv_6,
            "sum_balls_r1_to_8": sum_balls,
            "mean_balls_r1_to_8": mean_b,
            "sat_frac_r1_to_8": sat_f,
            "d_ball_cum_r2_to_8": d_cum,
            "d_ball_step_r2_to_8": d_step,
            "max_unsat_r_lt_30pct": r_u,
            "R_int_sum_4_8_16_32": [r_int_sum[3], r_int_sum[7], r_int_sum[15], r_int_sum[31]],
            "d_s_doubling": ds_doub,
        }


def init_s3() -> SimplicialComplex3D:
    # Boundary of 4-simplex (0, 1, 2, 3, 4): 5 positively oriented tetrahedra
    tets = [
        (1, 2, 3, 4),
        (0, 3, 2, 4),
        (0, 1, 3, 4),
        (0, 2, 1, 4),
        (0, 1, 2, 3),
    ]
    return SimplicialComplex3D(tets, 5)


def init_flat_t3(side: int = 6) -> SimplicialComplex3D:
    """Periodic side x side x side Kuhn triangulation of T^3 (6 tets per cube)."""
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
                    for axis in perm:
                        dx, dy, dz = dirs[axis]
                        cx, cy, cz = cx + dx, cy + dy, cz + dz
                        pts.append(vid(cx, cy, cz))
                    if inv_c % 2 == 1:
                        pts[2], pts[3] = pts[3], pts[2]
                    tets.append((pts[0], pts[1], pts[2], pts[3]))
    return SimplicialComplex3D(tets, side ** 3)


def relax_3d_curv(sc: SimplicialComplex3D, d_star: int) -> Tuple[int, int]:
    """Relax strictly curvature-decreasing 3-2 and 2-3 moves until exact global quiescence."""
    m23 = 0
    m32 = 0
    while True:
        moved = False
        # Scan degree-3 edges for decreasing 3-2 moves first
        deg3_edges = sorted(ek for ek, s in sc.edge_to_tets.items() if len(s) == 3)
        for ek in deg3_edges:
            ok, tup = sc.check_32(ek)
            if ok and sc.delta_e_32(*tup, d_star) < 0:
                sc.apply_32(ek, *tup)
                m32 += 1
                moved = True
        # Scan faces for decreasing 2-3 moves
        for fk in sorted(sc.face_to_tets.keys()):
            ok, tup = sc.check_23(fk)
            if ok and sc.delta_e_23(*tup, d_star) < 0:
                sc.apply_23(fk, *tup)
                m23 += 1
                moved = True
        if not moved:
            break
    return m23, m32


def main() -> None:
    t0 = time.perf_counter()
    results: Dict[str, object] = {}
    print("=== PROBE 1: FIVE ZERO-PARAMETER 3D SIMPLICIAL REGIMES (T >= 1,000) ===")

    # 1. Flat_T3_Control
    sc_t3 = init_flat_t3(6)
    res_t3 = sc_t3.eval_metrics()
    results["Flat_T3_Control"] = res_t3
    print(
        f"  {'Flat_T3_Control':20s}: V={res_t3['V']:4d} T={res_t3['T']:4d} chi={res_t3['chi']} "
        f"edeg=[{res_t3['min_edge_deg']:2d},{res_t3['max_edge_deg']:3d}] E5={res_t3['E_curv_d5']:6d} "
        f"d_s={res_t3['d_s_doubling']}"
    )

    # 2. 3A_Unconstrained_S3
    sc_3a = init_s3()
    m23_3a = 0
    for step in range(1, 751):
        if step % 3 != 0:
            live = sc_3a.live_tids()
            sc_3a.subdiv_14(live[(step * 2654435761) % len(live)])
        else:
            fkeys = sorted(sc_3a.face_to_tets.keys())
            nf = len(fkeys)
            start = (step * 2654435761) % nf
            for off in range(nf):
                fk = fkeys[(start + off) % nf]
                ok, tup = sc_3a.check_23(fk)
                if ok:
                    sc_3a.apply_23(fk, *tup)
                    m23_3a += 1
                    break
    res_3a = sc_3a.eval_metrics()
    res_3a["moves_23_applied"] = m23_3a
    results["3A_Unconstrained_S3"] = res_3a
    print(
        f"  {'3A_Unconstrained_S3':20s}: V={res_3a['V']:4d} T={res_3a['T']:4d} chi={res_3a['chi']} "
        f"edeg=[{res_3a['min_edge_deg']:2d},{res_3a['max_edge_deg']:3d}] E5={res_3a['E_curv_d5']:6d} "
        f"d_s={res_3a['d_s_doubling']}"
    )

    # 3. 3B_Apollonian_14_S3
    sc_3b = init_s3()
    for step in range(1, 501):
        live = sc_3b.live_tids()
        sc_3b.subdiv_14(live[(step * 2654435761) % len(live)])
    res_3b = sc_3b.eval_metrics()
    results["3B_Apollonian_14_S3"] = res_3b
    print(
        f"  {'3B_Apollonian_14_S3':20s}: V={res_3b['V']:4d} T={res_3b['T']:4d} chi={res_3b['chi']} "
        f"edeg=[{res_3b['min_edge_deg']:2d},{res_3b['max_edge_deg']:3d}] E5={res_3b['E_curv_d5']:6d} "
        f"d_s={res_3b['d_s_doubling']}"
    )

    # 4 & 5. 3C_CurvSmooth_d5_S3 and 3C_CurvSmooth_d6_S3
    for d_star in (5, 6):
        sc_c = init_s3()
        tot23 = 0
        tot32 = 0
        for step in range(1, 501):
            live = sc_c.live_tids()
            sc_c.subdiv_14(live[(step * 2654435761) % len(live)])
            a23, a32 = relax_3d_curv(sc_c, d_star)
            tot23 += a23
            tot32 += a32
        res_c = sc_c.eval_metrics()
        res_c["moves_23_applied"] = tot23
        res_c["moves_32_applied"] = tot32
        lbl = f"3C_CurvSmooth_d{d_star}_S3"
        results[lbl] = res_c
        print(
            f"  {lbl:20s}: V={res_c['V']:4d} T={res_c['T']:4d} chi={res_c['chi']} "
            f"edeg=[{res_c['min_edge_deg']:2d},{res_c['max_edge_deg']:3d}] E{d_star}={res_c[f'E_curv_d{d_star}']:6d} "
            f"m23={tot23} m32={tot32} d_s={res_c['d_s_doubling']}"
        )

    elapsed_ms = int((time.perf_counter() - t0) * 1000)
    results["total_elapsed_ms"] = elapsed_ms
    OUT_PATH.write_text(json.dumps(results, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"ELAPSED_MS: {elapsed_ms}")


if __name__ == "__main__":
    main()
