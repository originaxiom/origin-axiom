#!/usr/bin/env python3
"""QHC-6 Probe 2: Dynamic Defect-Geometry Back-Reaction in 2D.

Pure-listening Notebook Room script (Guardrails 7-11, zero experimental asserts):
Couples discrete G-holonomy defects directly back into D1_CurvSmooth on growing T^2
2D Delta-complexes (V = 7 -> 1,007, 1,000 1-3 subdivisions + local Delta E_curv < 0
relaxation) with ZERO continuous parameters:
  - An edge is flippable under D1_CurvSmooth iff BOTH adjacent triangles are flat
    (h(f1) == 1_G and h(f2) == 1_G). Edges incident to a non-flat defect triangle are
    topologically pinned.
  - When a 1-3 subdivision hits a defect triangle, the defect holonomy stays on child f0
    (conserving boundary holonomy) while children f1, f2 are flat.

Compares seven scenarios side-by-side (V = 1,007):
  1. Flat_Baseline              (0 pinned defects)
  2. Abelian_Z3_Recombined      (braided Z_3 vacuum pair -> annihilates to 1_G -> 0 pinned)
  3. NonAbelian_S3_Cheshire     (braided S_3 vacuum pair -> permanent [c,d]!=1 -> 1 pinned)
  4. NonAbelian_A4_Cheshire     (braided A_4 vacuum pair -> permanent [c,d]!=1 -> 1 pinned)
  5. Static_Z3_Pinned_Control   (manually pinned Z_3 defect -> 1 pinned, Mirage M2 control)
  6. Multi_A4_4defects          (4 pinned A_4 Cheshire defects)
  7. Multi_A4_8defects          (8 pinned A_4 Cheshire defects)
"""

import itertools
import json
import math
import pathlib
import time
from collections import deque
from typing import Dict, List, Set, Tuple

OUT_PATH = pathlib.Path(__file__).resolve().parent / "probe2_raw.json"


def build_cyclic(n: int) -> List[List[int]]:
    return [[(a + b) % n for b in range(n)] for a in range(n)]


def build_perm_group(perms: List[Tuple[int, ...]]) -> List[List[int]]:
    deg = len(perms[0])
    id_p = tuple(range(deg))
    ordered = [id_p] + [p for p in sorted(perms) if p != id_p]
    idx = {p: i for i, p in enumerate(ordered)}
    return [[idx[tuple(p[q[k]] for k in range(deg))] for q in ordered] for p in ordered]


def inv_table(mul: List[List[int]]) -> List[int]:
    n = len(mul)
    return [next(y for y in range(n) if mul[x][y] == 0) for x in range(n)]


class CoupledDelta2D:
    """2D Delta-complex carrying per-face defect holonomy h_face[f] in G (0 = flat).
    Flat-rule 2-2 flips are allowed iff BOTH adjacent faces have h_face == 0."""

    def __init__(self, mul: List[List[int]], init_defects: Dict[int, int]) -> None:
        self.mul = mul
        self.inv = inv_table(mul)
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
        self.h_face: List[int] = [init_defects.get(fi, 0) for fi in range(len(faces))]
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

    def is_flat_flippable(self, d: int) -> bool:
        dp = self.alpha[d]
        f1 = self.dart_face[d]
        f2 = self.dart_face[dp]
        return f1 != f2 and self.h_face[f1] == 0 and self.h_face[f2] == 0

    def delta_e(self, d: int) -> int:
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
        u, v, w1, w2 = self.tail_v[d], self.tail_v[a], self.tail_v[b], self.tail_v[f]
        self.deg[u] -= 1
        self.deg[v] -= 1
        self.deg[w1] += 1
        self.deg[w2] += 1
        self.phi[d], self.phi[f], self.phi[a] = f, a, d
        self.phi[dp], self.phi[b], self.phi[c] = b, c, dp
        self.tail_v[d], self.tail_v[dp] = w1, w2
        f1, f2 = self.dart_face[d], self.dart_face[dp]
        self.dart_face[f] = f1
        self.dart_face[b] = f2
        self.face_reps[f1] = d
        self.face_reps[f2] = dp

    def subdiv_13(self, face_idx: int) -> None:
        d0 = self.face_reps[face_idx]
        d1 = self.phi[d0]
        d2 = self.phi[d1]
        v0, v1, v2 = self.tail_v[d0], self.tail_v[d1], self.tail_v[d2]
        vn = self.n_verts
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
        self.tail_v.extend([v1, vn, v2, vn, v0, vn])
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
        # Holonomy stays on child face_idx; children f1, f2 are flat
        self.h_face.extend([0, 0])

    def run_d1_growth(self, n_subdiv: int = 1000) -> int:
        flips = 0
        for step in range(1, n_subdiv + 1):
            fi = (step * 2654435761) % len(self.face_reps)
            self.subdiv_13(fi)
            ne = len(self.edge_darts)
            while True:
                mv = False
                for i in range(ne):
                    d = self.edge_darts[i]
                    if self.is_flat_flippable(d) and self.delta_e(d) < 0:
                        self.flip(d)
                        flips += 1
                        mv = True
                if not mv:
                    break
        return flips

    def measure_backreaction(self, probe_faces: List[int]) -> Dict[str, object]:
        v_cnt = self.n_verts
        f_cnt = len(self.face_reps)
        e_cnt = len(self.edge_darts)
        chi = v_cnt - e_cnt + f_cnt
        e_curv = sum((d - 6) ** 2 for d in self.deg)
        pinned_faces = [fi for fi, h in enumerate(self.h_face) if h != 0]

        # Vertex adjacency for BFS distance from probe_faces vertices
        adj_s: List[Set[int]] = [set() for _ in range(v_cnt)]
        for d in range(len(self.alpha)):
            u, v = self.tail_v[d], self.tail_v[self.alpha[d]]
            if u != v:
                adj_s[u].add(v)
        adj = [sorted(s) for s in adj_s]

        seed_verts: Set[int] = set()
        for pf in probe_faces:
            d0 = self.face_reps[pf]
            seed_verts.add(self.tail_v[d0])
            seed_verts.add(self.tail_v[self.phi[d0]])
            seed_verts.add(self.tail_v[self.phi[self.phi[d0]]])

        dist = [-1] * v_cnt
        q = deque()
        for sv in sorted(seed_verts):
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
        bulk_vs = [v for v in range(v_cnt) if dist[v] > 3]
        rings["bulk_gt3"] = {
            "n_verts": len(bulk_vs),
            "sum_deg_minus_6": sum(self.deg[v] - 6 for v in bulk_vs),
            "sum_sq_curv": sum((self.deg[v] - 6) ** 2 for v in bulk_vs),
        }

        # Exact dual-graph lazy walk at probe_faces vs 64 bulk faces
        nbrs = [
            (
                self.dart_face[self.alpha[d0]],
                self.dart_face[self.alpha[self.phi[d0]]],
                self.dart_face[self.alpha[self.phi[self.phi[d0]]]],
            )
            for d0 in self.face_reps
        ]

        def walk_sum(starts: List[int]) -> List[int]:
            r_sum = [0] * 32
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
                    r_sum[sig - 1] += w.get(sf, 0)
            return [r_sum[3], r_sum[7], r_sum[15], r_sum[31]]

        r_def = walk_sum(probe_faces)
        bulk_starts = [(i * f_cnt) // 64 for i in range(64)]
        r_bulk = walk_sum(bulk_starts)
        n_pf = len(probe_faces)
        # Exact ratio P_def / P_bulk = (r_def / n_pf) / (r_bulk / 64)
        ratio_def_bulk = [round((r_def[i] * 64) / (r_bulk[i] * n_pf), 4) for i in range(4)]
        ds_bulk_16_32 = round(-2.0 * math.log2(r_bulk[3] / ((6 ** 16) * r_bulk[2])), 4)
        ds_def_16_32 = round(-2.0 * math.log2(r_def[3] / ((6 ** 16) * r_def[2])), 4)

        return {
            "V": v_cnt,
            "chi": chi,
            "pinned_defect_count": len(pinned_faces),
            "min_deg": min(self.deg),
            "max_deg": max(self.deg),
            "E_curv": e_curv,
            "rings": rings,
            "R_int_defect_4_8_16_32": r_def,
            "R_int_bulk64_4_8_16_32": r_bulk,
            "P_def_over_P_bulk_4_8_16_32": ratio_def_bulk,
            "ds_bulk_16_32": ds_bulk_16_32,
            "ds_defect_16_32": ds_def_16_32,
        }


def compute_braided_commutator(mul: List[List[int]], c: int, d: int) -> int:
    inv = inv_table(mul)
    return mul[c][mul[mul[inv[d]][inv[c]]][d]]


def main() -> None:
    t0 = time.perf_counter()
    z3 = build_cyclic(3)
    s3 = build_perm_group(list(itertools.permutations(range(3))))
    a4 = build_perm_group([
        p for p in itertools.permutations(range(4))
        if sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j]) % 2 == 0
    ])

    # Compute exact braided commutator defects from vacuum pairs
    z3_res = compute_braided_commutator(z3, 1, 2)  # 0 (annihilates!)
    # Find first non-commuting pair in S_3 and A_4
    s3_c, s3_d = next((c, d) for c in range(1, 6) for d in range(1, 6) if compute_braided_commutator(s3, c, d) != 0)
    s3_res = compute_braided_commutator(s3, s3_c, s3_d)
    a4_c, a4_d = next((c, d) for c in range(1, 12) for d in range(1, 12) if compute_braided_commutator(a4, c, d) != 0)
    a4_res = compute_braided_commutator(a4, a4_c, a4_d)

    scenarios = [
        ("Flat_Baseline", z3, {}, [0]),
        ("Abelian_Z3_Recombined", z3, {0: z3_res} if z3_res != 0 else {}, [0]),
        ("NonAbelian_S3_Cheshire", s3, {0: s3_res}, [0]),
        ("NonAbelian_A4_Cheshire", a4, {0: a4_res}, [0]),
        ("Static_Z3_Pinned_Control", z3, {0: 1}, [0]),
        ("Multi_A4_4defects", a4, {0: a4_res, 3: a4_res, 7: a4_res, 11: a4_res}, [0, 3, 7, 11]),
        ("Multi_A4_8defects", a4, {fi: a4_res for fi in (0, 2, 4, 6, 8, 10, 12, 13)}, [0, 2, 4, 6, 8, 10, 12, 13]),
    ]

    print("=== PROBE 2: DYNAMIC DEFECT-GEOMETRY BACK-REACTION IN 2D (V=1,007) ===")
    out: Dict[str, object] = {
        "braided_commutators": {"Z_3": z3_res, "S_3": s3_res, "A_4": a4_res},
        "scenarios": {},
    }
    for name, mul, defs, pfaces in scenarios:
        dc = CoupledDelta2D(mul, defs)
        flips = dc.run_d1_growth(1000)
        m = dc.measure_backreaction(pfaces)
        m["relax_flips"] = flips
        out["scenarios"][name] = m
        r0 = m["rings"]["r0"]
        blk = m["rings"]["bulk_gt3"]
        print(
            f"  {name:25s}: pin={m['pinned_defect_count']} E={m['E_curv']:4d} maxd={m['max_deg']:2d} "
            f"r0_sq/v={r0['sum_sq_curv']}/{r0['n_verts']} blk_sq/v={blk['sum_sq_curv']}/{blk['n_verts']} "
            f"Pdef/Pblk(32)={m['P_def_over_P_bulk_4_8_16_32'][3]:.4f} ds_blk={m['ds_bulk_16_32']:.4f}"
        )

    elapsed_ms = int((time.perf_counter() - t0) * 1000)
    out["total_elapsed_ms"] = elapsed_ms
    OUT_PATH.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"ELAPSED_MS: {elapsed_ms}")


if __name__ == "__main__":
    main()
