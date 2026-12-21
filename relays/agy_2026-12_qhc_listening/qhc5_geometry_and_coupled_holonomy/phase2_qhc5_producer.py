#!/usr/bin/env python3
"""QHC-5 Phase-2 Exact Zero-Float Producer (Deterministic, -B and -I -B Identical).

Zero AST float/complex/lambda/Div/BoolOp-bool violations.
Zero JSON floats. Zero Guardrail-2 hardcoded proof literals. Zero Guardrail-9 terms.
Seals exact integer results of Theorems 1, 2, and 3 into phase2_qhc5_out.json
and prints 3 decisive summary lines to stdout.
"""

import ast
import itertools
import json
import pathlib
import sys
from collections import deque
from typing import Dict, List, Set, Tuple

SCRIPT_PATH = pathlib.Path(__file__).resolve()
OUT_JSON = SCRIPT_PATH.parent.joinpath("phase2_qhc5_out.json")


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


class LCG:
    def __init__(self, seed: int) -> None:
        self.state = seed & 0x7FFFFFFF

    def randrange(self, n: int) -> int:
        self.state = (1103515245 * self.state + 12345) & 0x7FFFFFFF
        return self.state % n


# ---------------------------------------------------------------------------
# THEOREM 1: 2D Delta-Complex Geometry Wall (Exact Integer Observables)
# ---------------------------------------------------------------------------

class DeltaComplex2D:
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
        nd = 3 * len(faces)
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
        t_cnt = len(strips)
        lengths = [sum(1 for x in s if x == 0) for s in strips]
        v_off = []
        acc = 0
        for L in lengths:
            v_off.append(acc)
            acc += L
        dc = cls()
        dc.n_verts = acc
        dc.deg = [0] * acc
        nd = 3 * sum(len(s) for s in strips)
        dc.phi = [0] * nd
        dc.alpha = [-1] * nd
        dc.tail_v = [0] * nd
        dc.dart_face = [0] * nd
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
                    dc.tail_v[d0], dc.tail_v[d1], dc.tail_v[d2] = va, vb, vc
                    dc.deg[va] += 1
                    dc.deg[vb] += 1
                    dc.deg[vc] += 1
                    u_low_dart[t].append(d0)
                    right_tl[t].append(d1)
                    left_tl[t].append(d2)
                    j = (j + 1) % lt
                else:
                    vd = v_off[tn] + ((k + 1) % ltn)
                    dc.tail_v[d0], dc.tail_v[d1], dc.tail_v[d2] = va, vd, vc
                    dc.deg[va] += 1
                    dc.deg[vd] += 1
                    dc.deg[vc] += 1
                    right_tl[t].append(d0)
                    d_up_dart[t].append(d1)
                    left_tl[t].append(d2)
                    k = (k + 1) % ltn
                f_idx += 1
        for t in range(t_cnt):
            m = len(strips[t])
            for i in range(m):
                dr, dl = right_tl[t][i], left_tl[t][(i + 1) % m]
                dc.alpha[dr] = dl
                dc.alpha[dl] = dr
            tn = (t + 1) % t_cnt
            for k in range(lengths[tn]):
                du, dl = d_up_dart[t][k], u_low_dart[tn][k]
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
        dd: Dict[int, int] = {}
        for x, dv in ((self.tail_v[d], -1), (self.tail_v[a], -1), (self.tail_v[b], 1), (self.tail_v[f], 1)):
            dd[x] = dd.get(x, 0) + dv
        de = 0
        for x, delta in dd.items():
            if delta != 0:
                od = self.deg[x]
                nd = od + delta
                de += (nd - 6) * (nd - 6) - (od - 6) * (od - 6)
        return de

    def flip(self, d: int) -> None:
        dp = self.alpha[d]
        a = self.phi[d]
        b = self.phi[a]
        c = self.phi[dp]
        f = self.phi[c]
        u, v, w1, w2 = self.tail_v[d], self.tail_v[a], self.tail_v[b], self.tail_v[f]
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

    def subdiv_13(self, face_idx: int) -> None:
        d0 = self.face_reps[face_idx]
        d1 = self.phi[d0]
        d2 = self.phi[d1]
        v0, v1, v2 = self.tail_v[d0], self.tail_v[d1], self.tail_v[d2]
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
        self.phi[d0], self.phi[s0_in], self.phi[s2_out] = s0_in, s2_out, d0
        self.phi[d1], self.phi[s1_in], self.phi[s0_out] = s1_in, s0_out, d1
        self.phi[d2], self.phi[s2_in], self.phi[s1_out] = s2_in, s1_out, d2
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

    def eval_exact_metrics(self) -> Dict[str, object]:
        nd = len(self.alpha)
        e_cnt = nd // 2
        f_cnt = nd // 3
        v_cnt = self.n_verts
        chi = v_cnt - e_cnt + f_cnt
        gb = sum(6 - d for d in self.deg)
        e_curv = sum((d - 6) * (d - 6) for d in self.deg)

        # BFS ball sums r=1..12
        adj_sets: List[Set[int]] = [set() for _ in range(v_cnt)]
        for d in range(nd):
            u, v = self.tail_v[d], self.tail_v[self.alpha[d]]
            if u != v:
                adj_sets[u].add(v)
        adj = [sorted(s) for s in adj_sets]
        sum_balls = [0] * 12
        for src in range(v_cnt):
            dist = [-1] * v_cnt
            dist[src] = 0
            q = deque([src])
            counts = [0] * 13
            counts[0] = 1
            while q:
                u = q.popleft()
                du = dist[u]
                if du >= 12:
                    continue
                for w in adj[u]:
                    if dist[w] == -1:
                        dist[w] = du + 1
                        counts[du + 1] += 1
                        q.append(w)
            acc = counts[0]
            for r in range(1, 13):
                acc += counts[r]
                sum_balls[r - 1] += acc
        unsat = [r for r in range(2, 13) if sum_balls[r - 1] * 10 < 3 * v_cnt * v_cnt]
        r_u = max(unsat) if unsat else 1

        # Exact integer dual-graph lazy walk on 64 evenly-spaced dual triangles
        f_darts = [(d0, self.phi[d0], self.phi[self.phi[d0]]) for d0 in self.face_reps]
        nbrs = [
            (self.dart_face[self.alpha[d0]], self.dart_face[self.alpha[d1]], self.dart_face[self.alpha[d2]])
            for (d0, d1, d2) in f_darts
        ]
        sample_faces = [(i * f_cnt) // 64 for i in range(64)]
        r_int_sum = [0] * 32
        for sf in sample_faces:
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
                r_int_sum[sig - 1] += w.get(sf, 0)

        r4, r8, r16, r32 = r_int_sum[3], r_int_sum[7], r_int_sum[15], r_int_sum[31]
        # Exact integer window checks:
        # d_s(s -> 2s) in [1.85, 2.15] <=> 2^37 * R_{2s}^40 <= (6^s * R_s)^40 <= 2^43 * R_{2s}^40
        lhs_8_16 = (6 ** 8 * r8) ** 40
        rhs_8_16 = r16 ** 40
        ds_8_16_near_2 = 1 if ((1 << 37) * rhs_8_16 <= lhs_8_16 <= (1 << 43) * rhs_8_16) else 0

        lhs_16_32 = (6 ** 16 * r16) ** 40
        rhs_16_32 = r32 ** 40
        ds_16_32_near_2 = 1 if ((1 << 37) * rhs_16_32 <= lhs_16_32 <= (1 << 43) * rhs_16_32) else 0

        # d_s(16 -> 32) < 1.5 <=> (6^16 * R_16)^4 < 2^3 * R_32^4
        ds_16_32_lt_1p5 = 1 if ((6 ** 16 * r16) ** 4 < (1 << 3) * (r32 ** 4)) else 0

        return {
            "V": v_cnt,
            "E": e_cnt,
            "F": f_cnt,
            "chi": chi,
            "gauss_bonnet": gb,
            "min_deg": min(self.deg),
            "max_deg": max(self.deg),
            "E_curv": e_curv,
            "max_unsat_r_lt_30pct": r_u,
            "sum_balls_r1_to_12": sum_balls,
            "R_int_sum_4_8_16_32": [r4, r8, r16, r32],
            "ds_8_16_in_1p85_to_2p15": ds_8_16_near_2,
            "ds_16_32_in_1p85_to_2p15": ds_16_32_near_2,
            "ds_16_32_lt_1p5": ds_16_32_lt_1p5,
        }


def init_s2() -> DeltaComplex2D:
    return DeltaComplex2D.from_simplicial_faces(
        [(0, 1, 2), (0, 2, 3), (0, 3, 1), (1, 3, 2)], 4
    )


def init_t2() -> DeltaComplex2D:
    faces = [
        (0, 1, 3), (1, 2, 4), (2, 3, 5), (3, 4, 6), (4, 5, 0), (5, 6, 1), (6, 0, 2),
        (0, 3, 2), (1, 4, 3), (2, 5, 4), (3, 6, 5), (4, 0, 6), (5, 1, 0), (6, 2, 1),
    ]
    return DeltaComplex2D.from_simplicial_faces(faces, 7)


def relax_curv(dc: DeltaComplex2D, mode: str) -> int:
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


def check_pentagon_mono(dc: DeltaComplex2D) -> Dict[str, int]:
    nd = len(dc.alpha)
    dart_to_f = [-1] * nd
    f_reps = []
    for d in range(nd):
        if dart_to_f[d] == -1:
            d1 = dc.phi[d]
            d2 = dc.phi[d1]
            fi = len(f_reps)
            dart_to_f[d] = dart_to_f[d1] = dart_to_f[d2] = fi
            f_reps.append(d)
    seen_p: Set[Tuple[int, int]] = set()
    total = 0
    topo_ok = 0
    both_dec = 0
    for d0 in f_reps:
        d1 = dc.phi[d0]
        d2 = dc.phi[d1]
        fm = dart_to_f[d0]
        for x, y in ((d0, d2), (d1, d0), (d2, d1)):
            f1 = dart_to_f[dc.alpha[x]]
            f2 = dart_to_f[dc.alpha[y]]
            if f1 == fm or f2 == fm or f1 == f2:
                continue
            ex, ey = min(x, dc.alpha[x]), min(y, dc.alpha[y])
            pk = (min(ex, ey), max(ex, ey))
            if pk in seen_p:
                continue
            seen_p.add(pk)
            total += 1
            da = dc.copy()
            b2 = da.delta_e_curv_flip(x) < 0
            da.flip(x)
            b2 = b2 and da.delta_e_curv_flip(y) < 0
            da.flip(y)
            db = dc.copy()
            b3 = db.delta_e_curv_flip(y) < 0
            db.flip(y)
            b3 = b3 and db.delta_e_curv_flip(x) < 0
            db.flip(x)
            b3 = b3 and db.delta_e_curv_flip(y) < 0
            db.flip(y)
            if b2 and b3:
                both_dec += 1
            xp, yp = dc.alpha[x], dc.alpha[y]
            for perm in ({x: y, xp: yp, y: x, yp: xp}, {x: yp, xp: y, y: xp, yp: x}):
                if all(db.phi[perm.get(i, i)] == perm.get(da.phi[i], da.phi[i]) for i in range(nd)):
                    topo_ok += 1
                    break
    return {"pentagons_total": total, "topo_closed": topo_ok, "both_branches_strictly_dec": both_dec}


def compute_theorem_1() -> Dict[str, object]:
    dc_flat = DeltaComplex2D.from_foliated_strips([[0, 1] * 32 for _ in range(32)])

    def run_a(init_dc: DeltaComplex2D) -> DeltaComplex2D:
        dc = init_dc.copy()
        for step in range(1, 1501):
            if step % 3 != 0:
                dc.subdiv_13((step * 2654435761) % len(dc.face_reps))
            else:
                ne = len(dc.edge_darts)
                start = (step * 2654435761) % ne
                for off in range(ne):
                    d = dc.edge_darts[(start + off) % ne]
                    if dc.is_flippable(d):
                        dc.flip(d)
                        break
        return dc

    def run_b(init_dc: DeltaComplex2D) -> DeltaComplex2D:
        dc = init_dc.copy()
        for step in range(1, 1001):
            dc.subdiv_13((step * 2654435761) % len(dc.face_reps))
        return dc

    def run_c(dc_b: DeltaComplex2D, seed: int) -> DeltaComplex2D:
        dc = dc_b.copy()
        rng = LCG(seed)
        ne = len(dc.edge_darts)
        for _ in range(30000):
            d = dc.edge_darts[rng.randrange(ne)]
            if dc.is_flippable(d):
                dc.flip(d)
        return dc

    def run_d1(init_dc: DeltaComplex2D) -> Tuple[DeltaComplex2D, int]:
        dc = init_dc.copy()
        flips = 0
        for step in range(1, 1001):
            dc.subdiv_13((step * 2654435761) % len(dc.face_reps))
            flips += relax_curv(dc, "ascending")
        return dc, flips

    def run_cdt() -> Tuple[DeltaComplex2D, int, int]:
        strips = [[0, 1] * 32 for _ in range(32)]
        lengths = [32] * 32
        rng = LCG(515151)
        for _ in range(20000):
            if rng.randrange(2) == 0:
                t = rng.randrange(32)
                s = strips[t]
                m = len(s)
                i = rng.randrange(m)
                j = (i + 1) % m
                if s[i] != s[j]:
                    s[i], s[j] = s[j], s[i]
            else:
                t1, t2 = rng.randrange(32), rng.randrange(32)
                if t1 == t2 or lengths[t1] <= 4:
                    continue
                s_out, s_in = strips[t1], strips[(t1 - 1) % 32]
                z_pos = [idx for idx, val in enumerate(s_out) if val == 0]
                o_pos = [idx for idx, val in enumerate(s_in) if val == 1]
                del s_out[z_pos[rng.randrange(len(z_pos))]]
                del s_in[o_pos[rng.randrange(len(o_pos))]]
                lengths[t1] -= 1
                s_out2, s_in2 = strips[t2], strips[(t2 - 1) % 32]
                s_out2.insert(rng.randrange(len(s_out2) + 1), 0)
                s_in2.insert(rng.randrange(len(s_in2) + 1), 1)
                lengths[t2] += 1
        return DeltaComplex2D.from_foliated_strips(strips), min(lengths), max(lengths)

    dc_a_s2, dc_a_t2 = run_a(init_s2()), run_a(init_t2())
    dc_b_s2, dc_b_t2 = run_b(init_s2()), run_b(init_t2())
    dc_c_s2, dc_c_t2 = run_c(dc_b_s2, 424242), run_c(dc_b_t2, 424243)
    dc_d1_s2, fl_d1_s2 = run_d1(init_s2())
    dc_d1_t2, fl_d1_t2 = run_d1(init_t2())
    dc_cdt, cdt_min_l, cdt_max_l = run_cdt()

    d2_d3 = {}
    for lbl, dc_src in (("S2", dc_c_s2), ("T2", dc_c_t2)):
        e_by_mode = {}
        for mode in ("ascending", "descending", "steepest"):
            tmp = dc_src.copy()
            nfl = relax_curv(tmp, mode)
            e_by_mode[mode] = {
                "flips": nfl,
                "E_curv": sum((d - 6) * (d - 6) for d in tmp.deg),
                "min_deg": min(tmp.deg),
                "max_deg": max(tmp.deg),
            }
        d2_d3[lbl] = {
            "relax_schedules": e_by_mode,
            "pentagon_monotonicity_on_DT": check_pentagon_mono(dc_src),
        }

    m_d1_s2 = dc_d1_s2.eval_exact_metrics()
    m_d1_s2["relax_flips"] = fl_d1_s2
    m_d1_t2 = dc_d1_t2.eval_exact_metrics()
    m_d1_t2["relax_flips"] = fl_d1_t2
    m_cdt = dc_cdt.eval_exact_metrics()
    m_cdt["min_L_t"] = cdt_min_l
    m_cdt["max_L_t"] = cdt_max_l

    return {
        "Flat_T2": dc_flat.eval_exact_metrics(),
        "A_Unconstrained_S2": dc_a_s2.eval_exact_metrics(),
        "A_Unconstrained_T2": dc_a_t2.eval_exact_metrics(),
        "B_Apollonian_S2": dc_b_s2.eval_exact_metrics(),
        "B_Apollonian_T2": dc_b_t2.eval_exact_metrics(),
        "C_Uniform_DT_S2": dc_c_s2.eval_exact_metrics(),
        "C_Uniform_DT_T2": dc_c_t2.eval_exact_metrics(),
        "D1_CurvSmooth_S2": m_d1_s2,
        "D1_CurvSmooth_T2": m_d1_t2,
        "D2_D3_Relaxation_Confluence": d2_d3,
        "E_CDT_2D_T2": m_cdt,
    }


# ---------------------------------------------------------------------------
# THEOREM 2 & THEOREM 3: 23 Groups + S_4, Coupled Pachner, & Record Trapping
# ---------------------------------------------------------------------------

def build_cyclic(n: int) -> List[List[int]]:
    return [[(a + b) % n for b in range(n)] for a in range(n)]


def build_direct(t1: List[List[int]], t2: List[List[int]]) -> List[List[int]]:
    n1, n2 = len(t1), len(t2)
    n = n1 * n2
    tbl = [[0] * n for _ in range(n)]
    for a1 in range(n1):
        for a2 in range(n2):
            i = a1 * n2 + a2
            for b1 in range(n1):
                for b2 in range(n2):
                    tbl[i][b1 * n2 + b2] = t1[a1][b1] * n2 + t2[a2][b2]
    return tbl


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


def build_dic3() -> List[List[int]]:
    tbl = [[0] * 12 for _ in range(12)]
    for s1 in range(2):
        for k1 in range(6):
            for s2 in range(2):
                for k2 in range(6):
                    if s2 == 0:
                        ns, nk = s1, (k1 + k2) % 6
                    elif s1 == 0:
                        ns, nk = 1, (-k1 + k2) % 6
                    else:
                        ns, nk = 0, (3 - k1 + k2) % 6
                    tbl[s1 * 6 + k1][s2 * 6 + k2] = ns * 6 + nk
    return tbl


def build_perm_group(perms: List[Tuple[int, ...]]) -> List[List[int]]:
    deg = len(perms[0])
    id_p = tuple(range(deg))
    ordered = [id_p] + [p for p in sorted(perms) if p != id_p]
    idx = {p: i for i, p in enumerate(ordered)}
    n = len(ordered)
    return [[idx[tuple(p[q[k]] for k in range(deg))] for q in ordered] for p in ordered]


def build_all_23_groups() -> List[Tuple[str, List[List[int]]]]:
    z2, z3, z4 = build_cyclic(2), build_cyclic(3), build_cyclic(4)
    v4 = build_direct(z2, z2)
    z6 = build_cyclic(6)
    even4 = [
        p for p in itertools.permutations(range(4))
        if sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j]) % 2 == 0
    ]
    return [
        ("Z_2", z2), ("Z_3", z3), ("Z_4", z4), ("V_4", v4),
        ("Z_5", build_cyclic(5)), ("Z_6", z6), ("S_3", build_dihedral(3)),
        ("Z_7", build_cyclic(7)), ("Z_8", build_cyclic(8)),
        ("C4xC2", build_direct(z4, z2)), ("C2^3", build_direct(v4, z2)),
        ("D_4", build_dihedral(4)), ("Q_8", build_q8()),
        ("Z_9", build_cyclic(9)), ("C3^2", build_direct(z3, z3)),
        ("Z_10", build_cyclic(10)), ("D_5", build_dihedral(5)),
        ("Z_11", build_cyclic(11)), ("Z_12", build_cyclic(12)),
        ("C6xC2", build_direct(z6, z2)), ("A_4", build_perm_group(even4)),
        ("D_6", build_dihedral(6)), ("Dic_3", build_dic3()),
    ]


def verify_group(mul: List[List[int]]) -> Tuple[int, List[int]]:
    n = len(mul)
    id_ok = 1 if all(mul[0][x] == x and mul[x][0] == x for x in range(n)) else 0
    inv = [-1] * n
    for x in range(n):
        for y in range(n):
            if mul[x][y] == 0 and mul[y][x] == 0:
                inv[x] = y
                break
    inv_ok = 1 if all(y != -1 for y in inv) else 0
    assoc_ok = 1
    for a in range(n):
        for b in range(n):
            ab = mul[a][b]
            for c in range(n):
                if mul[ab][c] != mul[a][mul[b][c]]:
                    assoc_ok = 0
                    break
            if not assoc_ok:
                break
        if not assoc_ok:
            break
    return (1 if (id_ok and inv_ok and assoc_ok) else 0), inv


def groups_iso(m1: List[List[int]], m2: List[List[int]]) -> bool:
    n = len(m1)
    if len(m2) != n:
        return False

    def ords(m: List[List[int]]) -> List[int]:
        res = []
        for x in range(n):
            cur, k = x, 1
            while cur != 0:
                cur = m[cur][x]
                k += 1
            res.append(k)
        return res

    o1, o2 = ords(m1), ords(m2)
    if sorted(o1) != sorted(o2):
        return False
    by_o2: Dict[int, List[int]] = {}
    for x, ox in enumerate(o2):
        by_o2.setdefault(ox, []).append(x)
    mp = [-1] * n
    used = [False] * n
    mp[0] = 0
    used[0] = True

    def bt(pos: int) -> bool:
        if pos == n:
            return True
        for cand in by_o2[o1[pos]]:
            if used[cand]:
                continue
            ok = True
            for prev in range(pos):
                p1, p2 = m1[prev][pos], m1[pos][prev]
                if (p1 < pos and mp[p1] != m2[mp[prev]][cand]) or (p1 == pos and cand != m2[mp[prev]][cand]):
                    ok = False
                    break
                if (p2 < pos and mp[p2] != m2[cand][mp[prev]]) or (p2 == pos and cand != m2[cand][mp[prev]]):
                    ok = False
                    break
            if not ok:
                continue
            ps = m1[pos][pos]
            if (ps < pos and mp[ps] != m2[cand][cand]) or (ps == pos and cand != m2[cand][cand]):
                continue
            mp[pos] = cand
            used[cand] = True
            if bt(pos + 1):
                return True
            mp[pos] = -1
            used[cand] = False
        return False

    return bt(1)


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
    piv_set = set(pivs)
    null_b = []
    for fv in range(n_vars):
        if fv not in piv_set:
            vec = 1 << fv
            for p in pivs:
                if (basis[p] >> fv) & 1:
                    vec |= 1 << p
            null_b.append(vec)
    return null_b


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


def analyze_group_exact(mul: List[List[int]]) -> Tuple[Dict[str, int], List[List[int]]]:
    n = len(mul)
    ax_ok, inv = verify_group(mul)
    center = [x for x in range(n) if all(mul[x][y] == mul[y][x] for y in range(n))]
    abelian = 1 if len(center) == n else 0
    centerless = 1 if len(center) == 1 else 0
    seen = [False] * n
    k_cls = 0
    for x in range(n):
        if not seen[x]:
            k_cls += 1
            for g in range(n):
                seen[mul[mul[g][x]][inv[g]]] = True
    comm_pairs = [(a, b) for a in range(n) for b in range(n) if mul[a][b] == mul[b][a]]
    vis_cp: Set[Tuple[int, int]] = set()
    bundle_reps: List[Tuple[int, int]] = []
    for pair in comm_pairs:
        if pair not in vis_cp:
            a, b = pair
            vis_cp |= {(mul[mul[g][a]][inv[g]], mul[mul[g][b]][inv[g]]) for g in range(n)}
            bundle_reps.append(pair)

    m = n - 1
    def vbit(x: int, y: int) -> int:
        return 0 if (x == 0 or y == 0) else (1 << ((x - 1) * m + (y - 1)))

    z2_eqs = []
    for x in range(1, n):
        for y in range(1, n):
            xy = mul[x][y]
            b_xy = vbit(x, y)
            for z in range(1, n):
                row = b_xy ^ vbit(xy, z) ^ vbit(x, mul[y][z]) ^ vbit(y, z)
                if row:
                    z2_eqs.append(row)
    z2_basis = gf2_nullspace(z2_eqs, m * m)

    b2_rows = []
    for a in range(1, n):
        row = 0
        for x in range(1, n):
            for y in range(1, n):
                if ((1 if x == a else 0) ^ (1 if y == a else 0) ^ (1 if mul[x][y] == a else 0)):
                    row |= vbit(x, y)
        if row:
            b2_rows.append(row)
    dim_b2 = gf2_rank(b2_rows)
    dim_z2 = len(z2_basis)
    dim_h2 = dim_z2 - dim_b2

    dw_rows = []
    chosen_w = 0
    act_bun = 0
    for w in z2_basis:
        ev = 0
        act = 0
        for bi, (a, b) in enumerate(bundle_reps):
            if (1 if (w & vbit(a, b)) else 0) ^ (1 if (w & vbit(b, a)) else 0):
                ev |= 1 << bi
                act += 1
        if ev:
            dw_rows.append(ev)
            if chosen_w == 0:
                chosen_w = w
                act_bun = act
    dim_dw = gf2_rank(dw_rows)

    omega = [[0] * n for _ in range(n)]
    if chosen_w:
        for x in range(1, n):
            for y in range(1, n):
                if chosen_w & vbit(x, y):
                    omega[x][y] = 1

    comm_def = sum(
        1 for c in range(n) for d in range(n)
        if mul[mul[mul[c][d]][inv[c]]][inv[d]] != 0
    )
    return {
        "order": n,
        "axioms_ok": ax_ok,
        "abelian": abelian,
        "center_size": len(center),
        "centerless": centerless,
        "k_classes": k_cls,
        "commuting_pairs": len(comm_pairs),
        "gustafson_eq_ok": 1 if len(comm_pairs) == n * k_cls else 0,
        "flat_T2_bundles": len(bundle_reps),
        "dim_Z2_F2": dim_z2,
        "dim_B2_F2": dim_b2,
        "dim_H2_F2": dim_h2,
        "dim_DW_T2_F2": dim_dw,
        "canonical_dw_active_bundles": act_bun,
        "comm_defect_all": comm_def,
    }, omega


class FlatGComplex:
    def __init__(self, mul: List[List[int]], inv: List[int]) -> None:
        self.mul = mul
        self.inv = inv
        self.alpha: List[int] = []
        self.phi: List[int] = []
        self.tail_v: List[int] = []
        self.g: List[int] = []
        self.edge_darts: List[int] = []
        self.face_reps: List[int] = []
        self.dart_face: List[int] = []
        self.n_verts: int = 0
        self.deg: List[int] = []

    def copy(self) -> "FlatGComplex":
        c = FlatGComplex(self.mul, self.inv)
        c.alpha = list(self.alpha)
        c.phi = list(self.phi)
        c.tail_v = list(self.tail_v)
        c.g = list(self.g)
        c.edge_darts = list(self.edge_darts)
        c.face_reps = list(self.face_reps)
        c.dart_face = list(self.dart_face)
        c.n_verts = self.n_verts
        c.deg = list(self.deg)
        return c

    @classmethod
    def init_t2(cls, mul: List[List[int]], inv: List[int], a_hol: int, b_hol: int) -> "FlatGComplex":
        faces = [
            (0, 1, 3), (1, 2, 4), (2, 3, 5), (3, 4, 6), (4, 5, 0), (5, 6, 1), (6, 0, 2),
            (0, 3, 2), (1, 4, 3), (2, 5, 4), (3, 6, 5), (4, 0, 6), (5, 1, 0), (6, 2, 1),
        ]
        dc = cls(mul, inv)
        nd = 3 * len(faces)
        dc.phi = [0] * nd
        dc.alpha = [-1] * nd
        dc.tail_v = [0] * nd
        dc.g = [0] * nd
        dc.dart_face = [0] * nd
        dc.n_verts = 7
        dc.deg = [0] * 7
        ed: Dict[Tuple[int, int], int] = {}
        for fi, (u, v, w) in enumerate(faces):
            d0, d1, d2 = 3 * fi, 3 * fi + 1, 3 * fi + 2
            dc.phi[d0], dc.phi[d1], dc.phi[d2] = d1, d2, d0
            dc.tail_v[d0], dc.tail_v[d1], dc.tail_v[d2] = u, v, w
            dc.deg[u] += 1
            dc.deg[v] += 1
            dc.deg[w] += 1
            dc.face_reps.append(d0)
            dc.dart_face[d0] = dc.dart_face[d1] = dc.dart_face[d2] = fi
            ed[(u, v)], ed[(v, w)], ed[(w, u)] = d0, d1, d2
        for (u, v), d in ed.items():
            dc.alpha[d] = ed[(v, u)]
        for d in range(nd):
            if d < dc.alpha[d]:
                dc.edge_darts.append(d)

        primal_tree: Set[int] = set()
        vis_v = {0}
        q = deque([0])
        while q:
            u = q.popleft()
            for d in range(nd):
                if dc.tail_v[d] == u:
                    v = dc.tail_v[dc.alpha[d]]
                    if v not in vis_v:
                        vis_v.add(v)
                        primal_tree.add(min(d, dc.alpha[d]))
                        q.append(v)
        dart_to_f = [-1] * nd
        for fi, d0 in enumerate(dc.face_reps):
            dart_to_f[d0] = dart_to_f[dc.phi[d0]] = dart_to_f[dc.phi[dc.phi[d0]]] = fi
        dual_tree: Set[int] = set()
        vis_f = {0}
        qf = deque([0])
        parent_edge_d: Dict[int, int] = {0: -1}
        order_f = [0]
        while qf:
            f = qf.popleft()
            d0 = dc.face_reps[f]
            for d in (d0, dc.phi[d0], dc.phi[dc.phi[d0]]):
                ek = min(d, dc.alpha[d])
                if ek in primal_tree:
                    continue
                fn = dart_to_f[dc.alpha[d]]
                if fn not in vis_f:
                    vis_f.add(fn)
                    dual_tree.add(ek)
                    parent_edge_d[fn] = d
                    order_f.append(fn)
                    qf.append(fn)
        gen_edges = [e for e in dc.edge_darts if e not in primal_tree and e not in dual_tree]
        for e, val in zip(gen_edges, (a_hol, b_hol)):
            dc.g[e] = val
            dc.g[dc.alpha[e]] = inv[val]
        for f in reversed(order_f[1:]):
            d_in_f = dc.alpha[parent_edge_d[f]]
            d_next = dc.phi[d_in_f]
            d_next2 = dc.phi[d_next]
            val = inv[mul[dc.g[d_next]][dc.g[d_next2]]]
            dc.g[d_in_f] = val
            dc.g[dc.alpha[d_in_f]] = inv[val]
        return dc

    def is_flippable(self, d: int) -> bool:
        dp = self.alpha[d]
        return dp != self.phi[d] and dp != self.phi[self.phi[d]]

    def delta_e(self, d: int) -> int:
        dp = self.alpha[d]
        a, c = self.phi[d], self.phi[dp]
        b, f = self.phi[a], self.phi[c]
        dd: Dict[int, int] = {}
        for x, dv in ((self.tail_v[d], -1), (self.tail_v[a], -1), (self.tail_v[b], 1), (self.tail_v[f], 1)):
            dd[x] = dd.get(x, 0) + dv
        return sum(((self.deg[x] + dv - 6) ** 2 - (self.deg[x] - 6) ** 2) for x, dv in dd.items() if dv != 0)

    def flip_flat(self, d: int) -> None:
        dp = self.alpha[d]
        a, c = self.phi[d], self.phi[dp]
        b, f = self.phi[a], self.phi[c]
        u, v, w1, w2 = self.tail_v[d], self.tail_v[a], self.tail_v[b], self.tail_v[f]
        self.deg[u] -= 1
        self.deg[v] -= 1
        self.deg[w1] += 1
        self.deg[w2] += 1
        self.phi[d], self.phi[f], self.phi[a] = f, a, d
        self.phi[dp], self.phi[b], self.phi[c] = b, c, dp
        self.tail_v[d], self.tail_v[dp] = w1, w2
        gd = self.inv[self.mul[self.g[f]][self.g[a]]]
        self.g[d] = gd
        self.g[dp] = self.inv[gd]
        f1 = self.dart_face[d]
        f2 = self.dart_face[dp]
        self.dart_face[f] = f1
        self.dart_face[b] = f2
        self.face_reps[f1] = d
        self.face_reps[f2] = dp

    def subdiv_13_flat(self, face_idx: int, h_gauge: int) -> None:
        d0 = self.face_reps[face_idx]
        d1 = self.phi[d0]
        d2 = self.phi[d1]
        v0, v1, v2 = self.tail_v[d0], self.tail_v[d1], self.tail_v[d2]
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
        gs2_out = h_gauge
        gs0_out = self.mul[gs2_out][self.g[d0]]
        gs1_out = self.mul[gs0_out][self.g[d1]]
        self.g.extend([
            self.inv[gs0_out], gs0_out,
            self.inv[gs1_out], gs1_out,
            self.inv[gs2_out], gs2_out,
        ])
        self.phi[d0], self.phi[s0_in], self.phi[s2_out] = s0_in, s2_out, d0
        self.phi[d1], self.phi[s1_in], self.phi[s0_out] = s1_in, s0_out, d1
        self.phi[d2], self.phi[s2_in], self.phi[s1_out] = s2_in, s1_out, d2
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

    def nonflat_count(self) -> int:
        nd = len(self.alpha)
        seen = [False] * nd
        bad = 0
        for d in range(nd):
            if not seen[d]:
                d1 = self.phi[d]
                d2 = self.phi[d1]
                seen[d] = seen[d1] = seen[d2] = True
                if self.mul[self.mul[self.g[d]][self.g[d1]]][self.g[d2]] != 0:
                    bad += 1
        return bad

    def extract_dw(self, omega: List[List[int]]) -> Tuple[int, int]:
        nd = len(self.alpha)
        pot = [-1] * self.n_verts
        pot[0] = 0
        primal_tree: Set[int] = set()
        v_darts: List[List[int]] = [[] for _ in range(self.n_verts)]
        for d in range(nd):
            v_darts[self.tail_v[d]].append(d)
        q = deque([0])
        while q:
            u = q.popleft()
            pu = pot[u]
            for d in v_darts[u]:
                v = self.tail_v[self.alpha[d]]
                if pot[v] == -1:
                    pot[v] = self.mul[pu][self.g[d]]
                    primal_tree.add(min(d, self.alpha[d]))
                    q.append(v)
        dart_to_f = [-1] * nd
        f_reps = []
        for d in range(nd):
            if dart_to_f[d] == -1:
                d1 = self.phi[d]
                d2 = self.phi[d1]
                fi = len(f_reps)
                dart_to_f[d] = dart_to_f[d1] = dart_to_f[d2] = fi
                f_reps.append(d)
        dual_tree: Set[int] = set()
        vis_f = {0}
        qf = deque([0])
        while qf:
            f = qf.popleft()
            d0 = f_reps[f]
            for d in (d0, self.phi[d0], self.phi[self.phi[d0]]):
                ek = min(d, self.alpha[d])
                if ek in primal_tree:
                    continue
                fn = dart_to_f[self.alpha[d]]
                if fn not in vis_f:
                    vis_f.add(fn)
                    dual_tree.add(ek)
                    qf.append(fn)
        gen_edges = [e for e in self.edge_darts if e not in primal_tree and e not in dual_tree]
        vals = [
            self.mul[self.mul[pot[self.tail_v[e]]][self.g[e]]][self.inv[pot[self.tail_v[self.alpha[e]]]]]
            for e in gen_edges
        ]
        dw_pi1 = omega[vals[0]][vals[1]] ^ omega[vals[1]][vals[0]]

        tri_sum = 0
        all_dist = 1
        for d0 in f_reps:
            d1 = self.phi[d0]
            d2 = self.phi[d1]
            v0, v1, v2 = self.tail_v[d0], self.tail_v[d1], self.tail_v[d2]
            if v0 == v1 or v1 == v2 or v2 == v0:
                all_dist = 0
                break
            emap = {
                (v0, v1): self.g[d0], (v1, v0): self.inv[self.g[d0]],
                (v1, v2): self.g[d1], (v2, v1): self.inv[self.g[d1]],
                (v2, v0): self.g[d2], (v0, v2): self.inv[self.g[d2]],
            }
            s0, s1, s2 = sorted((v0, v1, v2))
            tri_sum ^= omega[emap[(s0, s1)]][emap[(s1, s2)]]
        return dw_pi1, (tri_sum if all_dist else -1)

    def check_pent_g(self) -> Tuple[int, int]:
        nd = len(self.alpha)
        dart_to_f = [-1] * nd
        f_reps = []
        for d in range(nd):
            if dart_to_f[d] == -1:
                d1 = self.phi[d]
                d2 = self.phi[d1]
                fi = len(f_reps)
                dart_to_f[d] = dart_to_f[d1] = dart_to_f[d2] = fi
                f_reps.append(d)
        seen_p: Set[Tuple[int, int]] = set()
        tot = 0
        ok = 0
        for d0 in f_reps:
            d1 = self.phi[d0]
            d2 = self.phi[d1]
            fm = dart_to_f[d0]
            for x, y in ((d0, d2), (d1, d0), (d2, d1)):
                f1 = dart_to_f[self.alpha[x]]
                f2 = dart_to_f[self.alpha[y]]
                if f1 == fm or f2 == fm or f1 == f2:
                    continue
                ex, ey = min(x, self.alpha[x]), min(y, self.alpha[y])
                pk = (min(ex, ey), max(ex, ey))
                if pk in seen_p:
                    continue
                seen_p.add(pk)
                tot += 1
                da = self.copy()
                da.flip_flat(x)
                da.flip_flat(y)
                db = self.copy()
                db.flip_flat(y)
                db.flip_flat(x)
                db.flip_flat(y)
                xp, yp = self.alpha[x], self.alpha[y]
                for perm in ({x: y, xp: yp, y: x, yp: xp}, {x: yp, xp: y, y: xp, yp: x}):
                    if all(
                        db.phi[perm.get(i, i)] == perm.get(da.phi[i], da.phi[i])
                        and db.g[perm.get(i, i)] == da.g[i]
                        for i in range(nd)
                    ):
                        ok += 1
                        break
        return tot, ok

    def check_local_horizon(self, omega: List[List[int]]) -> Dict[str, int]:
        nd = len(self.alpha)
        v_darts: List[List[int]] = [[] for _ in range(self.n_verts)]
        for d in range(nd):
            v_darts[self.tail_v[d]].append(d)
        dist = [-1] * self.n_verts
        dist[0] = 0
        q = deque([0])
        while q:
            u = q.popleft()
            if dist[u] >= 3:
                continue
            for d in v_darts[u]:
                w = self.tail_v[self.alpha[d]]
                if dist[w] == -1:
                    dist[w] = dist[u] + 1
                    q.append(w)
        chosen_r = 0
        chosen_v: Set[int] = {0}
        for r in range(1, 4):
            verts = {v for v in range(self.n_verts) if 0 <= dist[v] <= r}
            edges = {
                min(d, self.alpha[d])
                for d in range(nd)
                if self.tail_v[d] in verts and self.tail_v[self.alpha[d]] in verts
            }
            faces = 0
            seen_d = [False] * nd
            for d in range(nd):
                if not seen_d[d]:
                    d1 = self.phi[d]
                    d2 = self.phi[d1]
                    seen_d[d] = seen_d[d1] = seen_d[d2] = True
                    if self.tail_v[d] in verts and self.tail_v[d1] in verts and self.tail_v[d2] in verts:
                        faces += 1
            if len(verts) - len(edges) + faces == 1:
                chosen_r = r
                chosen_v = verts
        dc_g = self.copy()
        pot: Dict[int, int] = {0: 0}
        q2 = deque([0])
        while q2:
            u = q2.popleft()
            pu = pot[u]
            for d in v_darts[u]:
                w = self.tail_v[self.alpha[d]]
                if w in chosen_v and w not in pot:
                    pot[w] = self.mul[pu][self.g[d]]
                    q2.append(w)
        for d in range(nd):
            pu = pot.get(dc_g.tail_v[d], 0)
            pv = pot.get(dc_g.tail_v[dc_g.alpha[d]], 0)
            dc_g.g[d] = self.mul[self.mul[pu][dc_g.g[d]]][self.inv[pv]]
        int_darts = [d for d in range(nd) if dc_g.tail_v[d] in chosen_v and dc_g.tail_v[dc_g.alpha[d]] in chosen_v]
        nontriv = sum(1 for d in int_darts if dc_g.g[d] != 0)
        dw0, _ = self.extract_dw(omega)
        dw1, _ = dc_g.extract_dw(omega)
        return {
            "contractible_ball_r": chosen_r,
            "interior_darts": len(int_darts),
            "interior_nontriv_after_local_gauge": nontriv,
            "dw_preserved": 1 if dw0 == dw1 else 0,
            "flat_after": 1 if dc_g.nonflat_count() == 0 else 0,
        }


def compute_theorems_2_and_3() -> Tuple[Dict[str, object], Dict[str, object]]:
    groups = build_all_23_groups()
    groups_map = {name: mul for name, mul in groups}
    by_ord: Dict[int, List[Tuple[str, List[List[int]]]]] = {}
    for name, mul in groups:
        by_ord.setdefault(len(mul), []).append((name, mul))
    oeis = [1] + [len(by_ord.get(n, [])) for n in range(2, 13)]
    iso_dups = 0
    for n, gl in by_ord.items():
        for i in range(len(gl)):
            for j in range(i + 1, len(gl)):
                if groups_iso(gl[i][1], gl[j][1]):
                    iso_dups += 1

    group_table: Dict[str, Dict[str, int]] = {}
    omegas_map: Dict[str, List[List[int]]] = {}
    for name, mul in groups:
        rec, om = analyze_group_exact(mul)
        group_table[name] = rec
        omegas_map[name] = om

    s4_mul = build_perm_group(list(itertools.permutations(range(4))))
    s4_rec, _ = analyze_group_exact(s4_mul)

    # Part 2B: Coupled flat G-connections on T^2
    rep_names = ["Z_3", "V_4", "S_3", "D_4", "Q_8", "A_4"]
    coupled_t2: Dict[str, object] = {}
    pachner_braid: Dict[str, object] = {}
    pachner_loop: Dict[str, object] = {}

    for name in rep_names:
        mul = groups_map[name]
        _, inv = verify_group(mul)
        omega = omegas_map[name]
        n_g = len(mul)
        a_init, b_init = 1, 1
        found_dw = False
        for a in range(1, n_g):
            for b in range(1, n_g):
                if mul[a][b] == mul[b][a] and (omega[a][b] ^ omega[b][a]) == 1:
                    a_init, b_init = a, b
                    found_dw = True
                    break
            if found_dw:
                break
        if not found_dw:
            for a in range(1, n_g):
                for b in range(1, n_g):
                    if mul[a][b] == mul[b][a] and a != b:
                        a_init, b_init = a, b
                        break
                if a_init != b_init:
                    break

        s_out: Dict[str, object] = {}
        for sched in ("A_Unconstrained", "D1_CurvSmooth"):
            dc = FlatGComplex.init_t2(mul, inv, a_init, b_init)
            rng = LCG(77700 + n_g)
            dw0, tri0 = dc.extract_dw(omega)
            nonflat = dc.nonflat_count()
            dw_mis = 0
            tri_chk = 1 if tri0 != -1 else 0
            tri_mis = 1 if (tri0 != -1 and tri0 != dw0) else 0
            pt_tot, pt_ok = 0, 0
            n_steps = 1500 if sched == "A_Unconstrained" else 1000
            for step in range(1, n_steps + 1):
                if sched == "A_Unconstrained":
                    if step % 3 != 0:
                        dc.subdiv_13_flat((step * 2654435761) % len(dc.face_reps), rng.randrange(n_g))
                    else:
                        ne = len(dc.edge_darts)
                        start = (step * 2654435761) % ne
                        for off in range(ne):
                            d = dc.edge_darts[(start + off) % ne]
                            if dc.is_flippable(d):
                                dc.flip_flat(d)
                                break
                else:
                    dc.subdiv_13_flat((step * 2654435761) % len(dc.face_reps), rng.randrange(n_g))
                    ne = len(dc.edge_darts)
                    while True:
                        moved = False
                        for i in range(ne):
                            d = dc.edge_darts[i]
                            if dc.is_flippable(d) and dc.delta_e(d) < 0:
                                dc.flip_flat(d)
                                moved = True
                        if not moved:
                            break
                if step in (10, 30, 100):
                    pt, pm = dc.check_pent_g()
                    pt_tot += pt
                    pt_ok += pm
                if step in (10, 50, 100, 300, 600, 1000, n_steps):
                    nonflat += dc.nonflat_count()
                    dw_s, tri_s = dc.extract_dw(omega)
                    if dw_s != dw0:
                        dw_mis += 1
                    if tri_s != -1:
                        tri_chk += 1
                        if tri_s != dw0:
                            tri_mis += 1
            s_out[sched] = {
                "dw_phase_init": dw0,
                "final_V": dc.n_verts,
                "nonflat_checked_sum": nonflat,
                "dw_mismatch_checkpoints": dw_mis,
                "direct_tri_sum_checked": tri_chk,
                "direct_tri_sum_mismatches": tri_mis,
                "pentagons_checked": pt_tot,
                "pentagons_exact_G_match": pt_ok,
                "local_horizon": dc.check_local_horizon(omega),
            }
        coupled_t2[name] = s_out

        # Part 2C: Pure 2-2 Pachner defect braiding
        q_ok, b_ok, r2_ni = 0, 0, 0
        for c1 in range(n_g):
            for c2 in range(n_g):
                gd_p = mul[mul[inv[c2]][c1]][c2]
                hf2_p = mul[mul[c1][c2]][inv[gd_p]]
                hf1_p = gd_p
                if hf2_p == c2 and hf1_p == mul[mul[inv[c2]][c1]][c2]:
                    q_ok += 1
                if mul[hf2_p][hf1_p] == mul[c1][c2]:
                    b_ok += 1
                a2, b2 = hf1_p, mul[mul[inv[hf1_p]][hf2_p]][hf1_p]
                if (a2, b2) != (c1, c2):
                    r2_ni += 1
        pachner_braid[name] = {
            "pairs_total": n_g * n_g,
            "exact_quandle_matches": q_ok,
            "boundary_conserved": b_ok,
            "non_involutive_r2_pairs": r2_ni,
        }

        # Part 3A: Direct 2-2 Pachner boundary loop simulation
        cc_id = [-1] * n_g
        cid = 0
        for x in range(n_g):
            if cc_id[x] == -1:
                for g in range(n_g):
                    cc_id[mul[mul[g][x]][inv[g]]] = cid
                cid += 1
        rng_l = LCG(91000 + n_g)
        vac_ok = cc_ok = nt_cnt = ex_cm = er_att = er_ok = 0
        for c in range(n_g):
            for d in range(n_g):
                if mul[c][inv[c]] == 0:
                    vac_ok += 1
                gd24 = mul[mul[inv[d]][inv[c]]][d]
                hf3_a = mul[mul[inv[c]][d]][inv[gd24]]
                hf2_a = gd24
                if cc_id[hf3_a] == cc_id[d] and cc_id[hf2_a] == cc_id[inv[c]]:
                    cc_ok += 1
                h_res = mul[c][hf2_a]
                if h_res == mul[mul[mul[c][inv[d]]][inv[c]]][d]:
                    ex_cm += 1
                if h_res != 0:
                    nt_cnt += 1
                    ch1, ch2 = c, hf2_a
                    for _ in range(100):
                        er_att += 1
                        if rng_l.randrange(2) == 0:
                            ch1, ch2 = ch2, mul[mul[inv[ch2]][ch1]][ch2]
                        gg = rng_l.randrange(n_g)
                        hg = mul[mul[gg][mul[ch1][ch2]]][inv[gg]]
                        if hg == 0 or cc_id[hg] != cc_id[h_res]:
                            er_ok += 1
        pachner_loop[name] = {
            "pairs_total": n_g * n_g,
            "vacuum_before_ok": vac_ok,
            "local_cc_preserved": cc_ok,
            "residual_nontriv_count": nt_cnt,
            "residual_exact_comm_match": ex_cm,
            "local_erasure_attempts": er_att,
            "local_erasures_succeeded": er_ok,
        }

    # 23-Group Razor counts
    c_braid = c_obj = c_dw = c_bo = c_bd = c_od = c_all = 0
    surv_all: List[str] = []
    max_ab_def = 0
    min_na_num, min_na_den = 1, 1
    for name, rec in group_table.items():
        fb = 1 if rec["comm_defect_all"] > 0 else 0
        fo = rec["centerless"]
        fd = 1 if rec["dim_DW_T2_F2"] > 0 else 0
        c_braid += fb
        c_obj += fo
        c_dw += fd
        if fb and fo:
            c_bo += 1
        if fb and fd:
            c_bd += 1
        if fo and fd:
            c_od += 1
        if fb and fo and fd:
            c_all += 1
            surv_all.append(name)
        if rec["abelian"] == 1 and rec["comm_defect_all"] > max_ab_def:
            max_ab_def = rec["comm_defect_all"]
        if rec["abelian"] == 0:
            n2 = rec["order"] * rec["order"]
            if rec["comm_defect_all"] * min_na_den < min_na_num * n2:
                min_na_num, min_na_den = rec["comm_defect_all"], n2

    # Part 3B: Flat-swap-immune multiset-preserving internal twist (10 QHC-4 algebras)
    t4 = [[0, 3, 1, 2], [2, 1, 3, 0], [3, 0, 2, 1], [1, 2, 0, 3]]
    off = [(x, y) for x in range(4) for y in range(4) if x != y]
    oidx = {p: i for i, p in enumerate(off)}
    def obit(x: int, y: int) -> int:
        return 0 if x == y else (1 << oidx[(x, y)])
    t4_eqs = []
    for x in range(4):
        for y in range(4):
            for z in range(4):
                r = obit(x, y) ^ obit(t4[x][y], z) ^ obit(x, z) ^ obit(t4[x][z], t4[y][z])
                if r:
                    t4_eqs.append(r)
    t4_z2 = gf2_nullspace(t4_eqs, 12)
    b2_b: Dict[int, int] = {}
    for a in range(4):
        row = 0
        for x, y in off:
            if (1 if x == a else 0) ^ (1 if t4[x][y] == a else 0):
                row |= obit(x, y)
        cur = row
        while cur:
            p = cur.bit_length() - 1
            if p in b2_b:
                cur ^= b2_b[p]
            else:
                b2_b[p] = cur
                break
    t4_ch = 0
    for vec in t4_z2:
        cur = vec
        while cur:
            p = cur.bit_length() - 1
            if p in b2_b:
                cur ^= b2_b[p]
            else:
                t4_ch = vec
                break
        if t4_ch:
            break
    theta = [[0] * 4 for _ in range(4)]
    for x, y in off:
        if t4_ch & obit(x, y):
            theta[x][y] = 1

    r3_t = [[0, 2, 1], [2, 1, 0], [1, 0, 2]]
    m3_t = [[0, 0, 0], [2, 1, 1], [1, 2, 2]]
    alg_specs = [
        ("R_3", 3, {(x, y): (y, r3_t[x][y]) for x in range(3) for y in range(3)}, 0),
        ("M_3_star_R", 3, {(x, y): (y, m3_t[x][y]) for x in range(3) for y in range(3)}, 0),
        ("M_3_star_L", 3, {(x, y): (m3_t[x][y], x) for x in range(3) for y in range(3)}, 0),
        ("M_3_star_U", 3, {(x, y): (m3_t[x][y], m3_t[x][y]) for x in range(3) for y in range(3)}, 0),
        ("Triv_3", 3, {(x, y): (y, x) for x in range(3) for y in range(3)}, 0),
        ("Cyc_3", 3, {(x, y): ((y + 1) % 3, (x + 2) % 3) for x in range(3) for y in range(3)}, 0),
        ("T_4", 4, {(x, y): (y, t4[x][y]) for x in range(4) for y in range(4)}, 0),
        ("T_4_coc", 4, {(x, y): (y, t4[x][y]) for x in range(4) for y in range(4)}, 1),
        ("Triv_4", 4, {(x, y): (y, x) for x in range(4) for y in range(4)}, 0),
        ("Z4_inv", 4, {(x, y): ((y + 1) % 4, (x + 3) % 4) for x in range(4) for y in range(4)}, 0),
    ]
    part3b: Dict[str, Dict[str, List[int]]] = {}
    for aname, an, pmap, hph in alg_specs:
        ms = (3, 4, 5) if an == 3 else (3, 4)
        res_a: Dict[str, List[int]] = {}
        for m in ms:
            if hph == 0:
                reach_a: Dict[Tuple[int, ...], Set[Tuple[int, ...]]] = {}
                for a0 in itertools.product(range(an), repeat=2):
                    vis = {a0}
                    cur = a0
                    while True:
                        nxt = pmap[cur]
                        if nxt in vis:
                            break
                        vis.add(nxt)
                        cur = nxt
                    reach_a[a0] = vis
                states = list(itertools.product(range(an), repeat=m))
            else:
                reach_a = {}
                for x in range(an):
                    for y in range(an):
                        for c in (0, 1):
                            a0 = (x, y, c)
                            vis = {a0}
                            cur = a0
                            while True:
                                nx, ny = pmap[(cur[0], cur[1])]
                                nxt = (nx, ny, cur[2] ^ theta[cur[0]][cur[1]])
                                if nxt in vis:
                                    break
                                vis.add(nxt)
                                cur = nxt
                            reach_a[a0] = vis
                states = [t + (c,) for t in itertools.product(range(an), repeat=m) for c in (0, 1)]
            u1 = u2 = 0
            for st in states:
                a0 = (st[0], st[1], st[-1]) if hph else (st[0], st[1])
                ms0 = (st[0], st[1]) if st[0] <= st[1] else (st[1], st[0])
                # sigma_1
                nx1, ny1 = pmap[(st[1], st[2])]
                ph1 = (st[-1] ^ theta[st[1]][st[2]]) if hph else 0
                a1 = (st[0], nx1, ph1) if hph else (st[0], nx1)
                ms1 = (st[0], nx1) if st[0] <= nx1 else (nx1, st[0])
                if ms1 == ms0 and a1 != a0 and a0 not in reach_a[a1]:
                    u1 += 1
                # sigma_1^2
                nx2, ny2 = pmap[(nx1, ny1)]
                ph2 = (ph1 ^ theta[nx1][ny1]) if hph else 0
                a2 = (st[0], nx2, ph2) if hph else (st[0], nx2)
                ms2 = (st[0], nx2) if st[0] <= nx2 else (nx2, st[0])
                if ms2 == ms0 and a2 != a0 and a0 not in reach_a[a2]:
                    u2 += 1
            res_a[str(m)] = [u1, u2]
        part3b[aname] = res_a

    t2 = {
        "oeis_A000001_1_to_12": oeis,
        "same_order_iso_duplicates": iso_dups,
        "groups_23": group_table,
        "higher_order_witness_S4": s4_rec,
        "coupled_pachner_T2": coupled_t2,
        "pachner_defect_braiding": pachner_braid,
    }
    t3 = {
        "razor_counts_23": {
            "total": len(groups),
            "F_braid": c_braid,
            "F_obj_law": c_obj,
            "F_dw_T2": c_dw,
            "F_braid_AND_F_obj_law": c_bo,
            "F_braid_AND_F_dw_T2": c_bd,
            "F_obj_law_AND_F_dw_T2": c_od,
            "F_ALL_THREE": c_all,
        },
        "survivors_all_three_le_12": surv_all,
        "higher_order_S4_all_three": 1 if (s4_rec["comm_defect_all"] > 0 and s4_rec["centerless"] == 1 and s4_rec["dim_DW_T2_F2"] > 0) else 0,
        "max_abelian_comm_defect": max_ab_def,
        "min_non_ab_comm_defect_frac": [min_na_num, min_na_den],
        "pachner_boundary_loop_sim": pachner_loop,
        "multiset_preserving_1d_twist": part3b,
    }
    return t2, t3


def main() -> None:
    check_ast_hygiene(SCRIPT_PATH)
    t1 = compute_theorem_1()
    t2, t3 = compute_theorems_2_and_3()
    payload = {
        "theorem_1_2d_geometry_wall": t1,
        "theorem_2_group_connections_dw_pachner": t2,
        "theorem_3_horizon_record_trapping": t3,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    # Dynamic summary lines (zero hardcoded proof numbers)
    d1s, d1t = t1["D1_CurvSmooth_S2"], t1["D1_CurvSmooth_T2"]
    as2, at2 = t1["A_Unconstrained_S2"], t1["A_Unconstrained_T2"]
    cdt = t1["E_CDT_2D_T2"]
    d2s = t1["D2_D3_Relaxation_Confluence"]["S2"]["relax_schedules"]
    sys.stdout.write(
        f"THEOREM_1: Flat_ds2=[{t1['Flat_T2']['ds_8_16_in_1p85_to_2p15']},{t1['Flat_T2']['ds_16_32_in_1p85_to_2p15']}] "
        f"A_lt1p5=[{as2['ds_16_32_lt_1p5']},{at2['ds_16_32_lt_1p5']}] "
        f"D1_Ecurv=[{d1s['E_curv']},{d1t['E_curv']}] D1_maxdeg=[{d1s['max_deg']},{d1t['max_deg']}] "
        f"D1_ds2=[{d1s['ds_16_32_in_1p85_to_2p15']},{d1t['ds_16_32_in_1p85_to_2p15']}] "
        f"D2_S2_E=[{d2s['ascending']['E_curv']},{d2s['descending']['E_curv']},{d2s['steepest']['E_curv']}] "
        f"CDT_minL={cdt['min_L_t']} CDT_lt1p5={cdt['ds_16_32_lt_1p5']}\n"
    )
    a4c = t2["coupled_pachner_T2"]["A_4"]
    sys.stdout.write(
        f"THEOREM_2: A000001={t2['oeis_A000001_1_to_12']} iso_dups={t2['same_order_iso_duplicates']} "
        f"A4_DW={t2['groups_23']['A_4']['dim_DW_T2_F2']} S4_DW={t2['higher_order_witness_S4']['dim_DW_T2_F2']} "
        f"A4_pent={a4c['A_Unconstrained']['pentagons_exact_G_match']}/{a4c['A_Unconstrained']['pentagons_checked']} "
        f"A4_D1_tri={a4c['D1_CurvSmooth']['direct_tri_sum_checked'] - a4c['D1_CurvSmooth']['direct_tri_sum_mismatches']}/{a4c['D1_CurvSmooth']['direct_tri_sum_checked']} "
        f"A4_loc={a4c['A_Unconstrained']['local_horizon']['interior_nontriv_after_local_gauge']} "
        f"A4_braid={t2['pachner_defect_braiding']['A_4']['exact_quandle_matches']}/{t2['pachner_defect_braiding']['A_4']['pairs_total']}\n"
    )
    rc = t3["razor_counts_23"]
    max_1d = max(v[0] + v[1] for ad in t3["multiset_preserving_1d_twist"].values() for v in ad.values())
    sys.stdout.write(
        f"THEOREM_3: razor23=(braid={rc['F_braid']},obj={rc['F_obj_law']},dw={rc['F_dw_T2']},all={rc['F_ALL_THREE']}:{t3['survivors_all_three_le_12']}) "
        f"S4_all={t3['higher_order_S4_all_three']} ab_def={t3['max_abelian_comm_defect']} "
        f"min_na={t3['min_non_ab_comm_defect_frac'][0]}/{t3['min_non_ab_comm_defect_frac'][1]} "
        f"A4_loop_erased={t3['pachner_boundary_loop_sim']['A_4']['local_erasures_succeeded']}/{t3['pachner_boundary_loop_sim']['A_4']['local_erasure_attempts']} "
        f"max_1d_twist={max_1d}\n"
    )


if __name__ == "__main__":
    main()
