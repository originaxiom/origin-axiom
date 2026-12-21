#!/usr/bin/env python3
"""QHC-5 Probe 1: Six Zero-Parameter 2D Delta-Complex Regimes at V >= 1,000.

Pure-listening Notebook Room script (Guardrails 7-11, zero experimental asserts):
Compares six zero-parameter 2D orientable Delta-complex regimes side-by-side:
  1. Flat_T2         (32x32 regular triangular torus, deg === 6, E_curv === 0)
  2. A_Unconstrained (QHC-4 canonical 1,000 1-3 + 500 2-2 moves on S^2 & T^2)
  3. B_Apollonian_13 (1,000 pure 1-3 subdivisions, 0 flips on S^2 & T^2)
  4. C_Uniform_DT    (30,000 uniform LCG 2-2 sweeps on V=1,004 S^2 & V=1,007 T^2)
  5. D_CurvSmooth    (local strictly curvature-decreasing 2-2 flips Delta E_curv < 0:
                      D1 interleaved with 1-3 growth, D2 pure relaxation from C_Uniform_DT,
                      D3 asynchronous confluence & Stasheff pentagon monotonicity price)
  6. E_CDT_2D        (T=32 foliated strips on T^2, V=1,024, 20,000 causal moves)

Observables computed identically across all regimes:
  - Exact chi, Gauss-Bonnet, min/max degree, exact integer E_curv = sum (deg(v) - 6)^2,
  - Exact BFS ball volume sums sum_balls[r] (r=1..12), saturation, cumulative d_ball(r),
  - Exact zero-noise dual-graph lazy random walk return sums R_int(sigma) (sigma=1..32)
    over 64 evenly-spaced dual triangles and doubling spectral dimension d_s(sigma -> 2*sigma).
"""

import json
import math
import pathlib
import time
from collections import deque
from typing import Dict, List, Set, Tuple

OUT_PATH = pathlib.Path(__file__).resolve().parent / "probe1_raw.json"


class LCG:
    def __init__(self, seed: int) -> None:
        self.state = seed & 0x7FFFFFFF

    def next_int(self) -> int:
        self.state = (1103515245 * self.state + 12345) & 0x7FFFFFFF
        return self.state

    def randrange(self, n: int) -> int:
        return self.next_int() % n


class DeltaComplex2D:
    """Orientable closed 2D Delta-complex as half-edge dart map (alpha, phi, dart_tail_v)."""

    def __init__(self) -> None:
        self.alpha: List[int] = []
        self.phi: List[int] = []
        self.tail_v: List[int] = []
        self.edge_darts: List[int] = []
        self.face_reps: List[int] = []
        self.dart_face: List[int] = []
        self.n_verts: int = 0
        self.deg: List[int] = []

    def copy(self) -> "DeltaComplex2D":
        c = DeltaComplex2D()
        c.alpha = list(self.alpha)
        c.phi = list(self.phi)
        c.tail_v = list(self.tail_v)
        c.edge_darts = list(self.edge_darts)
        c.face_reps = list(self.face_reps)
        c.dart_face = list(self.dart_face)
        c.n_verts = self.n_verts
        c.deg = list(self.deg)
        return c

    @classmethod
    def from_simplicial_faces(cls, faces: List[Tuple[int, int, int]], n_verts: int) -> "DeltaComplex2D":
        dc = cls()
        nf = len(faces)
        nd = 3 * nf
        dc.phi = [0] * nd
        dc.alpha = [-1] * nd
        dc.tail_v = [0] * nd
        dc.dart_face = [0] * nd
        dc.n_verts = n_verts
        dc.deg = [0] * n_verts
        ed: Dict[Tuple[int, int], int] = {}
        for fi, (a, b, c) in enumerate(faces):
            d0, d1, d2 = 3 * fi, 3 * fi + 1, 3 * fi + 2
            dc.phi[d0] = d1
            dc.phi[d1] = d2
            dc.phi[d2] = d0
            dc.tail_v[d0] = a
            dc.tail_v[d1] = b
            dc.tail_v[d2] = c
            dc.deg[a] += 1
            dc.deg[b] += 1
            dc.deg[c] += 1
            dc.face_reps.append(d0)
            dc.dart_face[d0] = dc.dart_face[d1] = dc.dart_face[d2] = fi
            ed[(a, b)] = d0
            ed[(b, c)] = d1
            ed[(c, a)] = d2
        for (u, v), d in ed.items():
            dc.alpha[d] = ed[(v, u)]
        for d in range(nd):
            if d < dc.alpha[d]:
                dc.edge_darts.append(d)
        return dc

    @classmethod
    def from_foliated_strips(cls, strips: List[List[int]]) -> "DeltaComplex2D":
        """Build exact orientable T^2 Delta-complex from T cyclic strips of 0 ('U') and 1 ('D')."""
        t_cnt = len(strips)
        lengths = [sum(1 for x in s if x == 0) for s in strips]
        v_off = []
        acc = 0
        for L in lengths:
            v_off.append(acc)
            acc += L
        n_verts = acc

        # Each triangle i in strip t gets 3 darts:
        #   'U' (0): base_low (A->B), right_tl (B->C), left_tl (C->A)
        #   'D' (1): right_tl (A->D), base_up (D->C), left_tl (C->A)
        dc = cls()
        dc.n_verts = n_verts
        dc.deg = [0] * n_verts
        total_f = sum(len(s) for s in strips)
        nd = 3 * total_f
        dc.phi = [0] * nd
        dc.alpha = [-1] * nd
        dc.tail_v = [0] * nd
        dc.dart_face = [0] * nd

        strip_base = []
        f_idx = 0
        u_low_dart: List[List[int]] = [[] for _ in range(t_cnt)]
        d_up_dart: List[List[int]] = [[] for _ in range(t_cnt)]
        left_tl: List[List[int]] = [[] for _ in range(t_cnt)]
        right_tl: List[List[int]] = [[] for _ in range(t_cnt)]

        for t in range(t_cnt):
            s = strips[t]
            lt = lengths[t]
            tn = (t + 1) % t_cnt
            ltn = lengths[tn]
            strip_base.append(f_idx)
            j = 0
            k = 0
            for kind in s:
                d0, d1, d2 = 3 * f_idx, 3 * f_idx + 1, 3 * f_idx + 2
                dc.phi[d0] = d1
                dc.phi[d1] = d2
                dc.phi[d2] = d0
                dc.face_reps.append(d0)
                dc.dart_face[d0] = dc.dart_face[d1] = dc.dart_face[d2] = f_idx
                va = v_off[t] + j
                vc = v_off[tn] + k
                if kind == 0:
                    vb = v_off[t] + ((j + 1) % lt)
                    dc.tail_v[d0] = va
                    dc.tail_v[d1] = vb
                    dc.tail_v[d2] = vc
                    dc.deg[va] += 1
                    dc.deg[vb] += 1
                    dc.deg[vc] += 1
                    u_low_dart[t].append(d0)
                    right_tl[t].append(d1)
                    left_tl[t].append(d2)
                    j = (j + 1) % lt
                else:
                    vd = v_off[tn] + ((k + 1) % ltn)
                    dc.tail_v[d0] = va
                    dc.tail_v[d1] = vd
                    dc.tail_v[d2] = vc
                    dc.deg[va] += 1
                    dc.deg[vd] += 1
                    dc.deg[vc] += 1
                    right_tl[t].append(d0)
                    d_up_dart[t].append(d1)
                    left_tl[t].append(d2)
                    k = (k + 1) % ltn
                f_idx += 1

        # Glue timelike edges inside each strip and spacelike edges between adjacent strips
        for t in range(t_cnt):
            m = len(strips[t])
            for i in range(m):
                dr = right_tl[t][i]
                dl = left_tl[t][(i + 1) % m]
                dc.alpha[dr] = dl
                dc.alpha[dl] = dr
            tn = (t + 1) % t_cnt
            for k in range(lengths[tn]):
                du = d_up_dart[t][k]
                dl = u_low_dart[tn][k]
                dc.alpha[du] = dl
                dc.alpha[dl] = du

        for d in range(nd):
            if d < dc.alpha[d]:
                dc.edge_darts.append(d)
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
        u = self.tail_v[d]
        v = self.tail_v[a]
        w1 = self.tail_v[b]
        w2 = self.tail_v[f]
        dd: Dict[int, int] = {}
        dd[u] = dd.get(u, 0) - 1
        dd[v] = dd.get(v, 0) - 1
        dd[w1] = dd.get(w1, 0) + 1
        dd[w2] = dd.get(w2, 0) + 1
        de = 0
        for x, delta in dd.items():
            if delta != 0:
                old_d = self.deg[x]
                new_d = old_d + delta
                de += (new_d - 6) * (new_d - 6) - (old_d - 6) * (old_d - 6)
        return de

    def flip(self, d: int) -> None:
        dp = self.alpha[d]
        a = self.phi[d]
        b = self.phi[a]
        c = self.phi[dp]
        f = self.phi[c]
        u = self.tail_v[d]
        v = self.tail_v[a]
        w1 = self.tail_v[b]
        w2 = self.tail_v[f]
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
        f1 = self.dart_face[d]
        f2 = self.dart_face[dp]
        self.dart_face[f] = f1
        self.dart_face[b] = f2
        self.face_reps[f1] = d
        self.face_reps[f2] = dp

    def subdiv_13(self, face_idx: int) -> int:
        d0 = self.face_reps[face_idx]
        d1 = self.phi[d0]
        d2 = self.phi[d1]
        v0 = self.tail_v[d0]
        v1 = self.tail_v[d1]
        v2 = self.tail_v[d2]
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
        return v_new

    def topo_stats(self) -> Dict[str, int]:
        nd = len(self.alpha)
        e_cnt = nd // 2
        f_cnt = nd // 3
        v_cnt = self.n_verts
        chi = v_cnt - e_cnt + f_cnt
        gb = sum(6 - d for d in self.deg)
        e_curv = sum((d - 6) * (d - 6) for d in self.deg)
        # Independently check topological vertex cycles of sigma = phi o alpha
        seen = [False] * nd
        v_cyc = 0
        vid_match = 1
        for d in range(nd):
            if not seen[d]:
                v_cyc += 1
                cur = d
                tv = self.tail_v[d]
                while not seen[cur]:
                    seen[cur] = True
                    if self.tail_v[cur] != tv:
                        vid_match = 0
                    cur = self.phi[self.alpha[cur]]
        return {
            "V": v_cnt,
            "V_cycles": v_cyc,
            "vid_consistent": vid_match if v_cyc == v_cnt else 0,
            "E": e_cnt,
            "F": f_cnt,
            "chi": chi,
            "gauss_bonnet": gb,
            "min_deg": min(self.deg),
            "max_deg": max(self.deg),
            "E_curv": e_curv,
        }

    def vertex_adj(self) -> List[List[int]]:
        adj_sets: List[Set[int]] = [set() for _ in range(self.n_verts)]
        for d in range(len(self.alpha)):
            u = self.tail_v[d]
            v = self.tail_v[self.alpha[d]]
            if u != v:
                adj_sets[u].add(v)
        return [sorted(s) for s in adj_sets]

    def bfs_ball_metrics(self, max_r: int = 12) -> Dict[str, object]:
        adj = self.vertex_adj()
        v_cnt = self.n_verts
        sum_balls = [0] * max_r
        for src in range(v_cnt):
            dist = [-1] * v_cnt
            dist[src] = 0
            q = deque([src])
            counts = [0] * (max_r + 1)
            counts[0] = 1
            while q:
                u = q.popleft()
                du = dist[u]
                if du >= max_r:
                    continue
                for w in adj[u]:
                    if dist[w] == -1:
                        dist[w] = du + 1
                        counts[du + 1] += 1
                        q.append(w)
            acc = counts[0]
            for r in range(1, max_r + 1):
                acc += counts[r]
                sum_balls[r - 1] += acc
        mean_balls = [round(s / v_cnt, 4) for s in sum_balls]
        sat_frac = [round(s / (v_cnt * v_cnt), 4) for s in sum_balls]
        d_ball_cum = {}
        d_ball_step = {}
        for r in range(2, max_r + 1):
            d_ball_cum[str(r)] = round(math.log(sum_balls[r - 1] / v_cnt) / math.log(r), 4)
            d_ball_step[str(r)] = round(
                math.log(sum_balls[r - 1] / sum_balls[r - 2]) / math.log(r / (r - 1)), 4
            )
        unsat_radii = [r for r in range(2, max_r + 1) if sum_balls[r - 1] * 10 < 3 * v_cnt * v_cnt]
        max_unsat_r = max(unsat_radii) if unsat_radii else 1
        return {
            "sum_balls_r1_to_12": sum_balls,
            "mean_balls_r1_to_12": mean_balls,
            "sat_frac_r1_to_12": sat_frac,
            "d_ball_cum_r2_to_12": d_ball_cum,
            "d_ball_step_r2_to_12": d_ball_step,
            "max_unsat_r_lt_30pct": max_unsat_r,
            "d_ball_at_max_unsat_r": d_ball_cum.get(str(max_unsat_r), 0.0),
        }

    def dual_spectral_metrics(self, n_samples: int = 64, max_sigma: int = 32) -> Dict[str, object]:
        """Exact integer dual-graph lazy walk T_lazy = (3I + A_{T*}) / 6 on 3-regular dual triangles."""
        f_cnt = len(self.face_reps)
        f_darts = [(d0, self.phi[d0], self.phi[self.phi[d0]]) for d0 in self.face_reps]
        nbrs = [
            (self.dart_face[self.alpha[d0]], self.dart_face[self.alpha[d1]], self.dart_face[self.alpha[d2]])
            for (d0, d1, d2) in f_darts
        ]
        sample_faces = [(i * f_cnt) // n_samples for i in range(n_samples)]
        r_int_sum = [0] * max_sigma
        for sf in sample_faces:
            w = {sf: 1}
            for sig in range(1, max_sigma + 1):
                nw: Dict[int, int] = {}
                for f, val in w.items():
                    nw[f] = nw.get(f, 0) + 3 * val
                    n0, n1, n2 = nbrs[f]
                    nw[n0] = nw.get(n0, 0) + val
                    nw[n1] = nw.get(n1, 0) + val
                    nw[n2] = nw.get(n2, 0) + val
                w = nw
                r_int_sum[sig - 1] += w.get(sf, 0)

        p_ret = [r_int_sum[s - 1] / (n_samples * (6 ** s)) for s in range(1, max_sigma + 1)]
        ds_doubling = {}
        for s1, s2 in ((4, 8), (8, 16), (16, 32)):
            ratio = p_ret[s2 - 1] / p_ret[s1 - 1]
            ds_doubling[f"{s1}_to_{s2}"] = round(-2.0 * math.log2(ratio), 4)
        return {
            "n_dual_faces": f_cnt,
            "n_samples": n_samples,
            "R_int_sum_4_8_16_32": [r_int_sum[3], r_int_sum[7], r_int_sum[15], r_int_sum[31]],
            "P_ret_4_8_16_32": [round(p_ret[3], 8), round(p_ret[7], 8), round(p_ret[15], 8), round(p_ret[31], 8)],
            "d_s_doubling": ds_doubling,
        }


def init_s2() -> DeltaComplex2D:
    return DeltaComplex2D.from_simplicial_faces(
        [(0, 1, 2), (0, 2, 3), (0, 3, 1), (1, 3, 2)], 4
    )


def init_t2() -> DeltaComplex2D:
    # 7-vertex minimal triangulation of T^2
    faces = [
        (0, 1, 3), (1, 2, 4), (2, 3, 5), (3, 4, 6), (4, 5, 0), (5, 6, 1), (6, 0, 2),
        (0, 3, 2), (1, 4, 3), (2, 5, 4), (3, 6, 5), (4, 0, 6), (5, 1, 0), (6, 2, 1),
    ]
    return DeltaComplex2D.from_simplicial_faces(faces, 7)


def init_flat_t2(side: int = 32) -> DeltaComplex2D:
    strips = [[0, 1] * side for _ in range(side)]
    return DeltaComplex2D.from_foliated_strips(strips)


def run_regime_a(dc_init: DeltaComplex2D) -> DeltaComplex2D:
    dc = dc_init.copy()
    for step in range(1, 1501):
        if step % 3 != 0:
            fi = (step * 2654435761) % len(dc.face_reps)
            dc.subdiv_13(fi)
        else:
            ne = len(dc.edge_darts)
            start = (step * 2654435761) % ne
            for off in range(ne):
                d = dc.edge_darts[(start + off) % ne]
                if dc.is_flippable(d):
                    dc.flip(d)
                    break
    return dc


def run_regime_b(dc_init: DeltaComplex2D) -> DeltaComplex2D:
    dc = dc_init.copy()
    for step in range(1, 1001):
        fi = (step * 2654435761) % len(dc.face_reps)
        dc.subdiv_13(fi)
    return dc


def run_regime_c(dc_start: DeltaComplex2D, seed: int, sweeps: int = 30000) -> Tuple[DeltaComplex2D, int]:
    dc = dc_start.copy()
    rng = LCG(seed)
    ne = len(dc.edge_darts)
    accepted = 0
    for _ in range(sweeps):
        d = dc.edge_darts[rng.randrange(ne)]
        if dc.is_flippable(d):
            dc.flip(d)
            accepted += 1
    return dc, accepted


def relax_curv_quiescence(dc: DeltaComplex2D, mode: str = "ascending") -> int:
    """Apply strictly curvature-decreasing 2-2 flips until exact global quiescence."""
    flips = 0
    ne = len(dc.edge_darts)
    if mode == "ascending":
        while True:
            moved = False
            for i in range(ne):
                d = dc.edge_darts[i]
                if dc.is_flippable(d) and dc.delta_e_curv_flip(d) < 0:
                    dc.flip(d)
                    flips += 1
                    moved = True
            if not moved:
                break
    elif mode == "descending":
        while True:
            moved = False
            for i in range(ne - 1, -1, -1):
                d = dc.edge_darts[i]
                if dc.is_flippable(d) and dc.delta_e_curv_flip(d) < 0:
                    dc.flip(d)
                    flips += 1
                    moved = True
            if not moved:
                break
    elif mode == "steepest":
        while True:
            best_de = 0
            best_d = -1
            for i in range(ne):
                d = dc.edge_darts[i]
                if dc.is_flippable(d):
                    de = dc.delta_e_curv_flip(d)
                    if de < best_de:
                        best_de = de
                        best_d = d
            if best_d == -1:
                break
            dc.flip(best_d)
            flips += 1
    return flips


def check_pentagon_monotonicity(dc: DeltaComplex2D) -> Dict[str, int]:
    """Check all 3-distinct-face pentagons for topological closure AND strictly decreasing branches."""
    nd = len(dc.alpha)
    dart_to_f = [-1] * nd
    f_reps = []
    for d in range(nd):
        if dart_to_f[d] == -1:
            d1 = dc.phi[d]
            d2 = dc.phi[d1]
            fi = len(f_reps)
            dart_to_f[d] = fi
            dart_to_f[d1] = fi
            dart_to_f[d2] = fi
            f_reps.append(d)

    seen_pairs: Set[Tuple[int, int]] = set()
    total = 0
    topo_closed = 0
    both_branches_strictly_dec = 0
    branch2_strictly_dec = 0
    branch3_strictly_dec = 0

    for d0 in f_reps:
        d1 = dc.phi[d0]
        d2 = dc.phi[d1]
        fm = dart_to_f[d0]
        for x, y in ((d0, d2), (d1, d0), (d2, d1)):
            f1 = dart_to_f[dc.alpha[x]]
            f2 = dart_to_f[dc.alpha[y]]
            if f1 == fm or f2 == fm or f1 == f2:
                continue
            ex = min(x, dc.alpha[x])
            ey = min(y, dc.alpha[y])
            pk = (min(ex, ey), max(ex, ey))
            if pk in seen_pairs:
                continue
            seen_pairs.add(pk)
            total += 1

            # 2-flip branch: flip x, then y
            da = dc.copy()
            de_a1 = da.delta_e_curv_flip(x)
            da.flip(x)
            de_a2 = da.delta_e_curv_flip(y)
            da.flip(y)
            b2_ok = de_a1 < 0 and de_a2 < 0

            # 3-flip branch: flip y, then x, then y
            db = dc.copy()
            de_b1 = db.delta_e_curv_flip(y)
            db.flip(y)
            de_b2 = db.delta_e_curv_flip(x)
            db.flip(x)
            de_b3 = db.delta_e_curv_flip(y)
            db.flip(y)
            b3_ok = de_b1 < 0 and de_b2 < 0 and de_b3 < 0

            if b2_ok:
                branch2_strictly_dec += 1
            if b3_ok:
                branch3_strictly_dec += 1
            if b2_ok and b3_ok:
                both_branches_strictly_dec += 1

            xp, yp = dc.alpha[x], dc.alpha[y]
            for perm in ({x: y, xp: yp, y: x, yp: xp}, {x: yp, xp: y, y: xp, yp: x}):
                if all(db.phi[perm.get(i, i)] == perm.get(da.phi[i], da.phi[i]) for i in range(nd)):
                    topo_closed += 1
                    break

    return {
        "pentagons_total": total,
        "topo_closed": topo_closed,
        "branch2_strictly_dec": branch2_strictly_dec,
        "branch3_strictly_dec": branch3_strictly_dec,
        "both_branches_strictly_dec": both_branches_strictly_dec,
    }


def run_regime_d1(dc_init: DeltaComplex2D) -> Tuple[DeltaComplex2D, int, Dict[str, Dict[str, int]]]:
    dc = dc_init.copy()
    total_flips = 0
    pent_by_step: Dict[str, Dict[str, int]] = {}
    for step in range(1, 1001):
        fi = (step * 2654435761) % len(dc.face_reps)
        dc.subdiv_13(fi)
        total_flips += relax_curv_quiescence(dc, mode="ascending")
        if step in (10, 30, 100):
            pent_by_step[str(step)] = check_pentagon_monotonicity(dc)
    return dc, total_flips, pent_by_step


def run_regime_e_cdt(t_cnt: int = 32, init_l: int = 32, moves: int = 20000, seed: int = 515151) -> Tuple[DeltaComplex2D, Dict[str, int]]:
    strips = [[0, 1] * init_l for _ in range(t_cnt)]
    lengths = [init_l] * t_cnt
    rng = LCG(seed)
    swaps_done = 0
    transfers_done = 0

    for _ in range(moves):
        if rng.randrange(2) == 0:
            # Causal (2,1) <-> (1,2) strip swap
            t = rng.randrange(t_cnt)
            s = strips[t]
            m = len(s)
            i = rng.randrange(m)
            j = (i + 1) % m
            if s[i] != s[j]:
                s[i], s[j] = s[j], s[i]
                swaps_done += 1
        else:
            # Area-preserving vertex transfer from slice t1 (L > 4) to slice t2
            t1 = rng.randrange(t_cnt)
            t2 = rng.randrange(t_cnt)
            if t1 == t2 or lengths[t1] <= 4:
                continue
            # Remove one 0 from strips[t1] and one 1 from strips[(t1-1)%T]
            s_out = strips[t1]
            s_in = strips[(t1 - 1) % t_cnt]
            z_pos = [idx for idx, val in enumerate(s_out) if val == 0]
            o_pos = [idx for idx, val in enumerate(s_in) if val == 1]
            del s_out[z_pos[rng.randrange(len(z_pos))]]
            del s_in[o_pos[rng.randrange(len(o_pos))]]
            lengths[t1] -= 1
            # Insert one 0 into strips[t2] and one 1 into strips[(t2-1)%T]
            s_out2 = strips[t2]
            s_in2 = strips[(t2 - 1) % t_cnt]
            s_out2.insert(rng.randrange(len(s_out2) + 1), 0)
            s_in2.insert(rng.randrange(len(s_in2) + 1), 1)
            lengths[t2] += 1
            transfers_done += 1

    dc = DeltaComplex2D.from_foliated_strips(strips)
    return dc, {
        "T_slices": t_cnt,
        "min_L_t": min(lengths),
        "max_L_t": max(lengths),
        "swaps_done": swaps_done,
        "transfers_done": transfers_done,
    }


def evaluate_regime(label: str, dc: DeltaComplex2D) -> Dict[str, object]:
    ts = dc.topo_stats()
    bfs = dc.bfs_ball_metrics(max_r=12)
    spec = dc.dual_spectral_metrics(n_samples=64, max_sigma=32)
    print(
        f"  {label:20s}: V={ts['V']:4d} chi={ts['chi']} deg=[{ts['min_deg']:2d},{ts['max_deg']:3d}] "
        f"E_curv={ts['E_curv']:6d} r_u={bfs['max_unsat_r_lt_30pct']:2d} d_ball(r_u)={bfs['d_ball_at_max_unsat_r']:6.4f} "
        f"d_s(8->16,16->32)=({spec['d_s_doubling']['8_to_16']:.4f},{spec['d_s_doubling']['16_to_32']:.4f})"
    )
    return {"topo": ts, "bfs": bfs, "spectral": spec}


def main() -> None:
    t0 = time.perf_counter()
    results: Dict[str, object] = {}

    print("=== PROBE 1: SIX ZERO-PARAMETER 2D DELTA-COMPLEX REGIMES (V >= 1,000) ===")
    dc_flat = init_flat_t2(32)
    results["Flat_T2"] = evaluate_regime("Flat_T2", dc_flat)

    dc_a_s2 = run_regime_a(init_s2())
    dc_a_t2 = run_regime_a(init_t2())
    results["A_Unconstrained_S2"] = evaluate_regime("A_Unconstrained_S2", dc_a_s2)
    results["A_Unconstrained_T2"] = evaluate_regime("A_Unconstrained_T2", dc_a_t2)

    dc_b_s2 = run_regime_b(init_s2())
    dc_b_t2 = run_regime_b(init_t2())
    results["B_Apollonian_S2"] = evaluate_regime("B_Apollonian_S2", dc_b_s2)
    results["B_Apollonian_T2"] = evaluate_regime("B_Apollonian_T2", dc_b_t2)

    dc_c_s2, acc_s2 = run_regime_c(dc_b_s2, seed=424242, sweeps=30000)
    dc_c_t2, acc_t2 = run_regime_c(dc_b_t2, seed=424243, sweeps=30000)
    res_c_s2 = evaluate_regime("C_Uniform_DT_S2", dc_c_s2)
    res_c_s2["accepted_flips"] = acc_s2
    res_c_t2 = evaluate_regime("C_Uniform_DT_T2", dc_c_t2)
    res_c_t2["accepted_flips"] = acc_t2
    results["C_Uniform_DT_S2"] = res_c_s2
    results["C_Uniform_DT_T2"] = res_c_t2

    dc_d1_s2, flips_d1_s2, pent_d1_s2 = run_regime_d1(init_s2())
    dc_d1_t2, flips_d1_t2, pent_d1_t2 = run_regime_d1(init_t2())
    res_d1_s2 = evaluate_regime("D1_CurvSmooth_S2", dc_d1_s2)
    res_d1_s2["relax_flips"] = flips_d1_s2
    res_d1_s2["pentagon_monotonicity"] = pent_d1_s2
    res_d1_t2 = evaluate_regime("D1_CurvSmooth_T2", dc_d1_t2)
    res_d1_t2["relax_flips"] = flips_d1_t2
    res_d1_t2["pentagon_monotonicity"] = pent_d1_t2
    results["D1_CurvSmooth_S2"] = res_d1_s2
    results["D1_CurvSmooth_T2"] = res_d1_t2

    # D2 & D3: Pure relaxation from C_Uniform_DT under 3 asynchronous flip orders
    print("=== D2/D3: PURE RELAXATION & ASYNCHRONOUS CONFLUENCE PRICE ===")
    d2_d3: Dict[str, object] = {}
    for label, dc_src in (("S2", dc_c_s2), ("T2", dc_c_t2)):
        sched_res = {}
        for mode in ("ascending", "descending", "steepest"):
            dc_tmp = dc_src.copy()
            nflips = relax_curv_quiescence(dc_tmp, mode=mode)
            ts = dc_tmp.topo_stats()
            if mode == "ascending":
                ev = evaluate_regime(f"D2_Relax_{label}_asc", dc_tmp)
                ev["relax_flips"] = nflips
                sched_res[mode] = ev
            else:
                print(
                    f"  D2_Relax_{label}_{mode:10s}: flips={nflips:5d} deg=[{ts['min_deg']},{ts['max_deg']}] E_curv={ts['E_curv']}"
                )
                sched_res[mode] = {"relax_flips": nflips, "topo": ts}
        # Also test pentagon monotonicity directly on active C_Uniform_DT (where many flips are decreasing)
        pent_dt = check_pentagon_monotonicity(dc_src)
        print(f"  D3_Pentagon_on_DT_{label}: {pent_dt}")
        d2_d3[label] = {"schedules": sched_res, "pentagon_monotonicity_on_DT": pent_dt}
    results["D2_D3_Relaxation_Confluence"] = d2_d3

    dc_e_cdt, cdt_info = run_regime_e_cdt(t_cnt=32, init_l=32, moves=20000, seed=515151)
    res_e = evaluate_regime("E_CDT_2D_T2", dc_e_cdt)
    res_e["cdt_info"] = cdt_info
    results["E_CDT_2D_T2"] = res_e

    elapsed_ms = int((time.perf_counter() - t0) * 1000)
    results["total_elapsed_ms"] = elapsed_ms
    OUT_PATH.write_text(json.dumps(results, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"ELAPSED_MS: {elapsed_ms}")


if __name__ == "__main__":
    main()
