#!/usr/bin/env python3
"""QHC-4 Probe 2: Inside-View Subsystem Projections & True 2D Delta-Complex Horizons.

Raw pure-listening census strictly matching QHC4_PROTOCOL.md (Rule U1):
- Part 2A: Exact inside-view subsystem projection across all 10 QHC-3 Probe-2 algebras
  (R_3, M_3^*_R, M_3^*_L, M_3^*_U, T_4, T_4_coc, Triv_3, Cyc_3, Triv_4, Z4_inv) at
  m = 3, 4 (plus m = 5 for n = 3):
    1. Perceived local branching (k=1, k=2) across hidden environment B within each WCC,
    2. Internal non-erasure despite global reversibility (k=2: sigma_1 vs sigma_0 alone),
    3. Relational behind-the-back r^2 detection on BOTH left boundary (sigma_0 o sigma_1^2)
       AND right boundary (sigma_1 o sigma_0^2), plus 3-party order separation (right & left),
    4. Exact local invisibility of T_4_coc Z/2 phase across all positive braid words len 1..4
       (m = 2, 3, 4),
    5. Exact Paige-Tarjan minimal Moore bisimulation quotient for BOTH left boundary
       (u[:1], u[:2]) AND right boundary (u[-1:], u[-2:]) at m=3 (and m=4 for n=3).
- Part 2B: Orientable closed 2D Delta-complexes (combinatorial maps / half-edge dart
  triangulations allowing multi-edges and self-loops) on S^2 (chi=2) and T^2 (chi=0) with
  persistent vertex-ID tracking (dart_tail_v[d]) so v_0 = 0 is tracked invariantly:
    1. Exhaustive 5-step Stasheff Pentagon check on ALL 3-distinct-face adjacent edge pairs
       at steps 0, 10, 30, 100 (0 blocked, 0 shattered),
    2. Large-scale deterministic 1-3 + 2-2 Pachner evolution to N = 300, 900, 1500 (V > 1,000),
       verifying exact chi & Gauss-Bonnet at EVERY step 1..1500, unsaturated mean_balls(r=1..8)
       & d_ball(r=2..8), B189-controlled Myrheim-Meyer at N = 100, 200, 300, BOTH all-event and
       1-3-subdivision v_0 future cones, and exact outside-B_3 vertex-degree locality check.

Zero experimental asserts. Pure-math vocabulary only (Guardrail 9).
"""

import itertools
import json
import math
import pathlib
import random
import time
from collections import Counter, deque
from typing import Callable, Dict, List, Set, Tuple

OUT_PATH = pathlib.Path(__file__).resolve().parent / "probe2_raw.json"


# ---------------- Exact GF(2) Quandle 2-Cocycle Solver ----------------

def compute_nontrivial_right_quandle_cocycle_f2(tbl: List[List[int]]) -> Tuple[List[List[int]], int, int]:
    n = len(tbl)
    n_vars = n * n

    def gf2_rref(rows: List[int]) -> Tuple[List[int], List[int]]:
        mat = list(rows)
        piv_cols = []
        r = 0
        for c in range(n_vars):
            piv = -1
            for i in range(r, len(mat)):
                if (mat[i] >> c) & 1:
                    piv = i
                    break
            if piv == -1:
                continue
            mat[r], mat[piv] = mat[piv], mat[r]
            for i in range(len(mat)):
                if i != r and ((mat[i] >> c) & 1):
                    mat[i] ^= mat[r]
            piv_cols.append(c)
            r += 1
        return mat[:r], piv_cols

    eqs = [1 << (x * n + x) for x in range(n)]
    for x in range(n):
        for y in range(n):
            for z in range(n):
                row = 0
                for idx in (x * n + y, tbl[x][y] * n + z, x * n + z, tbl[x][z] * n + tbl[y][z]):
                    row ^= (1 << idx)
                if row:
                    eqs.append(row)

    rref_z, piv_z = gf2_rref(eqs)
    free_z = [c for c in range(n_vars) if c not in piv_z]
    z2_basis = []
    for fc in free_z:
        v = 1 << fc
        for r_idx, pc in enumerate(piv_z):
            if (rref_z[r_idx] >> fc) & 1:
                v |= (1 << pc)
        z2_basis.append(v)

    b2_rows = []
    for a in range(n):
        row = 0
        for x in range(n):
            for y in range(n):
                bit = (1 if x == a else 0) ^ (1 if tbl[x][y] == a else 0)
                if bit:
                    row |= (1 << (x * n + y))
        if row:
            b2_rows.append(row)
    _, piv_b = gf2_rref(b2_rows)
    dim_z2 = len(z2_basis)
    dim_h2 = dim_z2 - len(piv_b)

    chosen = 0
    for v in z2_basis:
        _, piv_test = gf2_rref(b2_rows + [v])
        if len(piv_test) > len(piv_b):
            chosen = v
            break
    theta = [[(chosen >> (x * n + y)) & 1 for y in range(n)] for x in range(n)]
    return theta, dim_z2, dim_h2


# ---------------- Part 2A: Inside-View Subsystem Projection & Bisimulation ----------------

def pair_interaction_metrics(n: int, pair_fn: Callable[[int, int], Tuple[int, int]]) -> dict:
    """Compute exact left & right behind-the-back r^2 detection and 3-party order separation."""
    r1 = {(x, y): pair_fn(x, y) for x in range(n) for y in range(n)}
    r2 = {k: r1[v] for k, v in r1.items()}

    det_r2_raw_reg0 = 0
    det_r2_raw_A2 = 0
    order_sep_right = 0
    order_sep_left = 0

    for a in range(n):
        for b in range(n):
            ab0, ab1 = r1[(a, b)]
            for c in range(n):
                b2, _ = r2[(b, c)]
                ab2_0, ab2_1 = r1[(a, b2)]
                if ab2_0 != ab0:
                    det_r2_raw_reg0 += 1
                if (ab2_0, ab2_1) != (ab0, ab1):
                    det_r2_raw_A2 += 1

                _, r_bc = r1[(ab1, c)]
                _, ac1 = r1[(a, c)]
                _, r_cb = r1[(ac1, b)]
                if r_bc != r_cb:
                    order_sep_right += 1

                ca0, _ = r1[(c, a)]
                l_bc, _ = r1[(b, ca0)]
                ba0, _ = r1[(b, a)]
                l_cb, _ = r1[(c, ba0)]
                if l_bc != l_cb:
                    order_sep_left += 1

    # Left-boundary relational behind-the-back r^2 detection: (sigma_0 o sigma_1^2)(a, b, c)
    det_r2_rel_left_reg0 = 0
    det_r2_rel_left_A2 = 0
    # Right-boundary relational behind-the-back r^2 detection: (sigma_1 o sigma_0^2)(c, b, a)
    det_r2_rel_right_reg2 = 0
    det_r2_rel_right_A2 = 0
    for a in range(n):
        for b in range(n):
            ol0 = [r1[(a, r2[(b, c)][0])][0] for c in range(n)]
            ol2 = [r1[(a, r2[(b, c)][0])] for c in range(n)]
            or2_s = [r1[(r2[(c, b)][1], a)][1] for c in range(n)]
            or2_p = [r1[(r2[(c, b)][1], a)] for c in range(n)]
            for c1 in range(n):
                for c2 in range(n):
                    if ol0[c1] != ol0[c2]:
                        det_r2_rel_left_reg0 += 1
                    if ol2[c1] != ol2[c2]:
                        det_r2_rel_left_A2 += 1
                    if or2_s[c1] != or2_s[c2]:
                        det_r2_rel_right_reg2 += 1
                    if or2_p[c1] != or2_p[c2]:
                        det_r2_rel_right_A2 += 1

    return {
        "n3_total": n ** 3,
        "n4_total": n ** 4,
        "det_r2_raw_reg0": det_r2_raw_reg0,
        "det_r2_raw_A2": det_r2_raw_A2,
        "det_r2_rel_left_reg0": det_r2_rel_left_reg0,
        "det_r2_rel_left_A2": det_r2_rel_left_A2,
        "det_r2_rel_right_reg2": det_r2_rel_right_reg2,
        "det_r2_rel_right_A2": det_r2_rel_right_A2,
        "order_sep_3_right": order_sep_right,
        "order_sep_3_left": order_sep_left,
    }


def paige_tarjan_moore_bisim(n_states: int, gen_maps: List[List[int]], obs_labels: List[Tuple]) -> int:
    lbl_to_blk: Dict[Tuple, int] = {}
    blk = [0] * n_states
    for u, lb in enumerate(obs_labels):
        if lb not in lbl_to_blk:
            lbl_to_blk[lb] = len(lbl_to_blk)
        blk[u] = lbl_to_blk[lb]
    num_blk = len(lbl_to_blk)
    n_gens = len(gen_maps)

    while True:
        sig_to_new: Dict[Tuple, int] = {}
        new_blk = [0] * n_states
        for u in range(n_states):
            sig = (blk[u],) + tuple(blk[gen_maps[g][u]] for g in range(n_gens))
            nb = sig_to_new.get(sig)
            if nb is None:
                nb = len(sig_to_new)
                sig_to_new[sig] = nb
            new_blk[u] = nb
        if len(sig_to_new) == num_blk:
            return num_blk
        blk = new_blk
        num_blk = len(sig_to_new)


def analyze_subsystem_projection(
    n: int, m: int, pair_fn: Callable[[int, int], Tuple[int, int]], cocycle: List[List[int]] = None
) -> dict:
    has_coc = cocycle is not None
    base_states = list(itertools.product(range(n), repeat=m))
    states = [(tup, c) for tup in base_states for c in (0, 1)] if has_coc else base_states
    n_nodes = len(states)
    idx = {s: i for i, s in enumerate(states)}

    gen_maps: List[List[int]] = [[0] * n_nodes for _ in range(m - 1)]
    und_adj: List[Set[int]] = [set() for _ in range(n_nodes)]
    for u, st in enumerate(states):
        tup, c = st if has_coc else (st, 0)
        for gi in range(m - 1):
            a, b = tup[gi], tup[gi + 1]
            na, nb = pair_fn(a, b)
            nt = tup[:gi] + (na, nb) + tup[gi + 2 :]
            v = idx[(nt, c ^ cocycle[a][b])] if has_coc else idx[nt]
            gen_maps[gi][u] = v
            und_adj[u].add(v)
            und_adj[v].add(u)

    vis = [False] * n_nodes
    wccs: List[List[int]] = []
    for s in range(n_nodes):
        if vis[s]:
            continue
        comp = []
        q = deque([s])
        vis[s] = True
        while q:
            u = q.popleft()
            comp.append(u)
            for v in und_adj[u]:
                if not vis[v]:
                    vis[v] = True
                    q.append(v)
        wccs.append(comp)

    def get_tup(u: int) -> Tuple[int, ...]:
        return states[u][0] if has_coc else states[u]

    branch_stats = {}
    for k in (1, 2):
        gi = k - 1
        max_br = 0
        ambig = 0
        tot_pairs = 0
        for comp in wccs:
            by_a: Dict[Tuple, Set[Tuple]] = {}
            for u in comp:
                a_cur = get_tup(u)[:k]
                a_nxt = get_tup(gen_maps[gi][u])[:k]
                by_a.setdefault(a_cur, set()).add(a_nxt)
            for outs in by_a.values():
                tot_pairs += 1
                b_sz = len(outs)
                if b_sz > max_br:
                    max_br = b_sz
                if b_sz > 1:
                    ambig += 1
        branch_stats[f"k{k}"] = {
            "max_branch": max_br,
            "ambiguous_wcc_a_pairs": ambig,
            "total_wcc_a_pairs": tot_pairs,
        }

    reach_s0: Dict[Tuple[int, int], Set[Tuple[int, int]]] = {}
    for x in range(n):
        for y in range(n):
            cur = (x, y)
            s_set = {cur}
            while True:
                nxt = pair_fn(cur[0], cur[1])
                if nxt in s_set:
                    break
                s_set.add(nxt)
                cur = nxt
            reach_s0[(x, y)] = s_set

    changed_A2 = 0
    unerasable_A2 = 0
    for u in range(n_nodes):
        a_cur = get_tup(u)[:2]
        a_nxt = get_tup(gen_maps[1][u])[:2]
        if a_nxt != a_cur:
            changed_A2 += 1
            if a_cur not in reach_s0[a_nxt]:
                unerasable_A2 += 1

    bisim = None
    if m == 3 or (n == 3 and m == 4):
        obs_l1 = [get_tup(u)[:1] for u in range(n_nodes)]
        obs_l2 = [get_tup(u)[:2] for u in range(n_nodes)]
        obs_r1 = [get_tup(u)[-1:] for u in range(n_nodes)]
        obs_r2 = [get_tup(u)[-2:] for u in range(n_nodes)]
        bisim = {
            "n_nodes": n_nodes,
            "left_bisim_k1": paige_tarjan_moore_bisim(n_nodes, gen_maps, obs_l1),
            "left_bisim_k2": paige_tarjan_moore_bisim(n_nodes, gen_maps, obs_l2),
            "right_bisim_k1": paige_tarjan_moore_bisim(n_nodes, gen_maps, obs_r1),
            "right_bisim_k2": paige_tarjan_moore_bisim(n_nodes, gen_maps, obs_r2),
        }

    return {
        "n_nodes": n_nodes,
        "wcc_count": len(wccs),
        "branching": branch_stats,
        "internal_non_erasure_k2": {
            "total_states": n_nodes,
            "changed_A2_on_sigma1": changed_A2,
            "internally_unerasable_by_sigma0": unerasable_A2,
        },
        "bisimulation": bisim,
    }


def check_t4_coc_local_invisibility(t4: List[List[int]], theta: List[List[int]]) -> dict:
    """Verify exact local invisibility of Z/2 phase fiber under all positive braid words len 1..4 (m=2, 3, 4)."""
    res = {}
    for m in (2, 3, 4):
        base_states = list(itertools.product(range(4), repeat=m))
        words = [w for L in range(1, 5) for w in itertools.product(range(m - 1), repeat=L)]
        diff_k1 = 0
        diff_k2 = 0
        diff_full_base = 0
        phase_flip_seen = 0
        for tup in base_states:
            d1 = d2 = df = False
            p_diff = False
            for w in words:
                t0, c0 = tup, 0
                t1, c1 = tup, 1
                for gi in w:
                    a0, b0 = t0[gi], t0[gi + 1]
                    t0 = t0[:gi] + (b0, t4[a0][b0]) + t0[gi + 2 :]
                    c0 ^= theta[a0][b0]
                    a1, b1 = t1[gi], t1[gi + 1]
                    t1 = t1[:gi] + (b1, t4[a1][b1]) + t1[gi + 2 :]
                    c1 ^= theta[a1][b1]
                if t0[:1] != t1[:1]:
                    d1 = True
                if t0[:2] != t1[:2]:
                    d2 = True
                if t0 != t1:
                    df = True
                if c0 != c1:
                    p_diff = True
            if d1:
                diff_k1 += 1
            if d2:
                diff_k2 += 1
            if df:
                diff_full_base += 1
            if p_diff:
                phase_flip_seen += 1
        res[str(m)] = {
            "base_states_tested": len(base_states),
            "positive_words_len_1_to_4_count": len(words),
            "pairs_distinguishable_k1": diff_k1,
            "pairs_distinguishable_k2": diff_k2,
            "pairs_distinguishable_full_base": diff_full_base,
            "pairs_maintaining_opposite_phase": phase_flip_seen,
        }
    return res


# ---------------- Part 2B: True 2D Delta-Complexes with Persistent Vertex-ID Tracking ----------------

class DeltaComplex2D:
    """Orientable closed 2D Delta-complex stored as half-edge dart map (alpha, phi, dart_tail_v).

    - alpha[d]: edge-pairing involution (alpha[d] != d, alpha[alpha[d]] == d).
    - phi[d]: oriented face 3-cycle (phi[phi[phi[d]]] == d).
    - dart_tail_v[d]: persistent vertex ID at tail(d), updated invariantly on every flip_22
      and subdivide_13 so initial vertex v_0 = 0 is never lost even if dart 0 is flipped.
    """

    def __init__(self, alpha: List[int], phi: List[int], dart_tail_v: List[int], next_vid: int, edge_darts: List[int], face_reps: List[int]):
        self.alpha = list(alpha)
        self.phi = list(phi)
        self.dart_tail_v = list(dart_tail_v)
        self.next_vid = next_vid
        self.edge_darts = list(edge_darts)
        self.face_reps = list(face_reps)

    @classmethod
    def from_oriented_faces(cls, faces: List[Tuple[int, int, int]]) -> "DeltaComplex2D":
        n_darts = 3 * len(faces)
        phi = [0] * n_darts
        alpha = [-1] * n_darts
        dtv = [-1] * n_darts
        edge_dart: Dict[Tuple[int, int], int] = {}
        face_reps: List[int] = []
        max_v = 0
        for fi, (a, b, c) in enumerate(faces):
            max_v = max(max_v, a, b, c)
            d0, d1, d2 = 3 * fi, 3 * fi + 1, 3 * fi + 2
            face_reps.append(d0)
            phi[d0] = d1
            phi[d1] = d2
            phi[d2] = d0
            for d, (u, v) in ((d0, (a, b)), (d1, (b, c)), (d2, (c, a))):
                edge_dart[(u, v)] = d
                dtv[d] = u
        edge_keys = sorted({(min(u, v), max(u, v)) for u, v in edge_dart})
        edge_darts = [edge_dart[(u, v)] for u, v in edge_keys]
        for (u, v), d in edge_dart.items():
            alpha[d] = edge_dart[(v, u)]
        return cls(alpha, phi, dtv, max_v + 1, edge_darts, face_reps)

    def copy(self) -> "DeltaComplex2D":
        return DeltaComplex2D(self.alpha, self.phi, self.dart_tail_v, self.next_vid, self.edge_darts, self.face_reps)

    def face_id_map(self) -> Tuple[List[int], List[Tuple[int, int, int]]]:
        n = len(self.phi)
        fid = [-1] * n
        faces = []
        for d in range(n):
            if fid[d] != -1:
                continue
            d1 = self.phi[d]
            d2 = self.phi[d1]
            idx = len(faces)
            fid[d] = fid[d1] = fid[d2] = idx
            faces.append((d, d1, d2))
        return fid, faces

    def vertex_cycles(self) -> Tuple[List[int], List[List[int]]]:
        n = len(self.phi)
        vid = [-1] * n
        verts = []
        for d in range(n):
            if vid[d] != -1:
                continue
            cyc = []
            cur = d
            idx = len(verts)
            while vid[cur] == -1:
                vid[cur] = idx
                cyc.append(cur)
                cur = self.phi[self.alpha[cur]]
            verts.append(cyc)
        return vid, verts

    def invariants(self) -> dict:
        n = len(self.phi)
        _, faces = self.face_id_map()
        _, verts = self.vertex_cycles()
        V = len(verts)
        E = n // 2
        F = len(faces)
        degs = [len(c) for c in verts]
        gb = sum(6 - dg for dg in degs)
        return {
            "V": V,
            "E": E,
            "F": F,
            "chi": V - E + F,
            "gauss_bonnet_sum_6_minus_deg": gb,
            "min_deg": min(degs),
            "max_deg": max(degs),
        }

    def can_flip(self, d: int) -> bool:
        dp = self.alpha[d]
        return dp != d and dp != self.phi[d] and dp != self.phi[self.phi[d]]

    def flip_22(self, d: int) -> None:
        dp = self.alpha[d]
        a = self.phi[d]
        b = self.phi[a]
        c = self.phi[dp]
        f = self.phi[c]
        # Update face_reps in place so face indices stay aligned with triangle-slot order
        old0 = {d, a, b}
        old1 = {dp, c, f}
        w = self.dart_tail_v[b]
        z = self.dart_tail_v[f]
        self.phi[d] = f
        self.phi[f] = a
        self.phi[a] = d
        self.phi[dp] = b
        self.phi[b] = c
        self.phi[c] = dp
        self.dart_tail_v[d] = w
        self.dart_tail_v[dp] = z
        for fi, rep in enumerate(self.face_reps):
            if rep in old0:
                self.face_reps[fi] = d
            elif rep in old1:
                self.face_reps[fi] = dp

    def subdivide_13_by_face_idx(self, fi: int) -> int:
        d0 = self.face_reps[fi]
        d1 = self.phi[d0]
        d2 = self.phi[d1]
        v0 = self.dart_tail_v[d0]
        v1 = self.dart_tail_v[d1]
        v2 = self.dart_tail_v[d2]
        v_new = self.next_vid
        self.next_vid += 1
        base = len(self.phi)
        to_c0, fr_c0, to_c1, fr_c1, to_c2, fr_c2 = range(base, base + 6)
        self.alpha.extend([fr_c0, to_c0, fr_c1, to_c1, fr_c2, to_c2])
        self.phi.extend([0, 0, 0, 0, 0, 0])
        self.dart_tail_v.extend([v0, v_new, v1, v_new, v2, v_new])
        self.edge_darts.extend([to_c0, to_c1, to_c2])
        self.phi[d0] = to_c1
        self.phi[to_c1] = fr_c0
        self.phi[fr_c0] = d0
        self.phi[d1] = to_c2
        self.phi[to_c2] = fr_c1
        self.phi[fr_c1] = d1
        self.phi[d2] = to_c0
        self.phi[to_c0] = fr_c2
        self.phi[fr_c2] = d2
        self.face_reps[fi] = d0
        self.face_reps.extend([d1, d2])
        return v_new

    def check_all_pentagons(self) -> dict:
        fid, faces = self.face_id_map()
        total_pairs = 0
        chord_blocked = 0
        id_match = 0
        diag_swap_match = 0
        shattered = 0
        seen_pairs: Set[Tuple[int, int]] = set()

        for d0, d1, d2 in faces:
            for x, y in ((d0, d2), (d1, d0), (d2, d1)):
                ex = min(x, self.alpha[x])
                ey = min(y, self.alpha[y])
                if ex == ey:
                    continue
                pkey = (min(ex, ey), max(ex, ey))
                if pkey in seen_pairs:
                    continue
                fx = fid[self.alpha[x]]
                fy = fid[self.alpha[y]]
                fm = fid[x]
                if len({fm, fx, fy}) != 3:
                    continue
                seen_pairs.add(pkey)
                total_pairs += 1

                ma = self.copy()
                ok_a = ma.can_flip(x)
                if ok_a:
                    ma.flip_22(x)
                    ok_a = ma.can_flip(y)
                    if ok_a:
                        ma.flip_22(y)

                mb = self.copy()
                ok_b = mb.can_flip(y)
                if ok_b:
                    mb.flip_22(y)
                    ok_b = mb.can_flip(x)
                    if ok_b:
                        mb.flip_22(x)
                        ok_b = mb.can_flip(y)
                        if ok_b:
                            mb.flip_22(y)

                if not (ok_a and ok_b):
                    chord_blocked += 1
                    continue

                if ma.phi == mb.phi:
                    id_match += 1
                else:
                    xp, yp = self.alpha[x], self.alpha[y]
                    matched = False
                    for perm in (
                        {x: y, xp: yp, y: x, yp: xp},
                        {x: yp, xp: y, y: xp, yp: x},
                        {x: xp, xp: x, y: yp, yp: y},
                    ):
                        ok_p = True
                        for d_idx in range(len(ma.phi)):
                            if mb.phi[perm.get(d_idx, d_idx)] != perm.get(ma.phi[d_idx], ma.phi[d_idx]):
                                ok_p = False
                                break
                        if ok_p:
                            matched = True
                            break
                    if matched:
                        diag_swap_match += 1
                    else:
                        shattered += 1

        return {
            "three_face_adjacent_pairs_total": total_pairs,
            "chord_blocked_pairs": chord_blocked,
            "closed_exact_id_match": id_match,
            "closed_exact_diag_swap_match": diag_swap_match,
            "closed_total_2vs3": id_match + diag_swap_match,
            "shattered": shattered,
        }

    def persistent_degrees_and_adj(self) -> Tuple[int, List[int], List[Set[int]]]:
        V = self.next_vid
        degs = [0] * V
        adj: List[Set[int]] = [set() for _ in range(V)]
        for d in range(len(self.phi)):
            u = self.dart_tail_v[d]
            v = self.dart_tail_v[self.alpha[d]]
            degs[u] += 1
            if u != v:
                adj[u].add(v)
        return V, degs, adj

    def ball_growth_and_horizons(self, max_r: int = 8) -> Tuple[dict, List[int]]:
        """Exact all-vertex BFS ball volumes using persistent vertex IDs (v_0 = 0 guaranteed)."""
        V, _, adj = self.persistent_degrees_and_adj()
        sum_balls = [0] * (max_r + 1)
        v0_balls = [0] * (max_r + 1)
        v0_dist: List[int] = [-1] * V
        for s in range(V):
            dist = [-1] * V
            dist[s] = 0
            q = deque([s])
            cnt = [0] * (max_r + 1)
            cnt[0] = 1
            while q:
                u = q.popleft()
                du = dist[u]
                if du >= max_r and s != 0:
                    continue
                nd = du + 1
                for w in adj[u]:
                    if dist[w] == -1:
                        dist[w] = nd
                        if nd <= max_r:
                            cnt[nd] += 1
                        q.append(w)
            if s == 0:
                v0_dist = dist
            cum = 0
            for r in range(max_r + 1):
                cum += cnt[r]
                sum_balls[r] += cum
                if s == 0:
                    v0_balls[r] = cum

        mean_balls = {str(r): round(sum_balls[r] / V, 4) for r in range(1, max_r + 1)}
        sat_frac = {str(r): round((sum_balls[r] / V) / V, 4) for r in range(1, max_r + 1)}
        d_ball = {str(r): round(math.log(sum_balls[r] / V) / math.log(r), 4) for r in range(2, max_r + 1)}
        v0_outside_frac = {str(r): round((V - v0_balls[r]) / V, 4) for r in (2, 4, 6, 8)}
        return (
            {
                "V": V,
                "sum_balls": {str(r): sum_balls[r] for r in range(1, max_r + 1)},
                "mean_balls": mean_balls,
                "saturation_frac": sat_frac,
                "d_ball": d_ball,
                "v0_balls": {str(r): v0_balls[r] for r in (2, 4, 6, 8)},
                "v0_outside_horizon_frac": v0_outside_frac,
            },
            v0_dist,
        )


# ---------------- B189-Controlled Myrheim-Meyer Causal Dimension ----------------

def f_meyer(d: float) -> float:
    return math.gamma(d + 1.0) * math.gamma(d / 2.0) / (2.0 * math.gamma(1.5 * d))


def invert_meyer(r_val: float) -> float:
    if r_val >= 0.5:
        return 1.0
    if r_val <= 1e-12:
        return 20.0
    lo, hi = 1.0, 20.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if f_meyer(mid) > r_val:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def causal_mm_with_b189(parents_list: List[Set[int]], n_null: int = 8) -> dict:
    n = len(parents_list)
    anc = [0] * n
    layers = [0] * n
    for i in range(n):
        mask = 0
        max_l = 0
        for p in parents_list[i]:
            mask |= (1 << p) | anc[p]
            if layers[p] + 1 > max_l:
                max_l = layers[p] + 1
        anc[i] = mask
        layers[i] = max_l

    rel_pairs = sum(bin(m).count("1") for m in anc)
    r_obs = (2.0 * rel_pairs) / (n * (n - 1)) if n > 1 else 0.0
    d_obs = invert_meyer(r_obs)

    by_layer: Dict[int, List[int]] = {}
    for i, lv in enumerate(layers):
        by_layer.setdefault(lv, []).append(i)
    in_degs = [len(p) for p in parents_list]

    rng = random.Random(20261217)
    d_nulls = []
    for _ in range(n_null):
        anc_n = [0] * n
        for i in range(n):
            lv = layers[i]
            if lv == 0 or in_degs[i] == 0:
                continue
            pool = [j for l_prev in range(lv) for j in by_layer.get(l_prev, ())]
            k = min(in_degs[i], len(pool))
            chosen = rng.sample(pool, k)
            mask = 0
            for p in chosen:
                mask |= (1 << p) | anc_n[p]
            anc_n[i] = mask
        rp = sum(bin(m).count("1") for m in anc_n)
        rn = (2.0 * rp) / (n * (n - 1)) if n > 1 else 0.0
        d_nulls.append(invert_meyer(rn))

    return {
        "n_events": n,
        "n_layers": max(layers) + 1 if layers else 0,
        "r_obs": round(r_obs, 4),
        "d_mm_obs": round(d_obs, 4),
        "d_mm_null_mean": round(sum(d_nulls) / len(d_nulls), 4),
    }


def run_delta_complex_evolution(name: str, init_faces: List[Tuple[int, int, int]]) -> dict:
    dc = DeltaComplex2D.from_oriented_faces(init_faces)
    init_inv = dc.invariants()
    pent_checks = []
    cutoffs = {}
    mm_cutoffs = {}
    chi_ok = True
    gb_ok = True
    persistent_vid_ok = True

    dart_last_ev: List[int] = [-1] * len(dc.phi)
    parents_list: List[Set[int]] = []
    v0_init_darts = {d for d, v in enumerate(dc.dart_tail_v) if v == 0}
    ev_in_v0_cone: List[bool] = []
    ev_is_subdiv: List[bool] = []

    pc0 = dc.check_all_pentagons()
    pc0["step"] = 0
    pent_checks.append(pc0)

    for step in range(1, 1501):
        flippable = [d for d in dc.edge_darts if dc.can_flip(d)]
        if (step % 3 == 0) and flippable:
            d = flippable[(step * 2654435761) % len(flippable)]
            dp = dc.alpha[d]
            touched = [d, dc.phi[d], dc.phi[dc.phi[d]], dp, dc.phi[dp], dc.phi[dc.phi[dp]]]
            pars = {dart_last_ev[x] for x in touched if dart_last_ev[x] != -1}
            in_cone = any(x in v0_init_darts for x in touched) or any(ev_in_v0_cone[p] for p in pars)
            dc.flip_22(d)
            ev_id = len(parents_list)
            parents_list.append(pars)
            ev_in_v0_cone.append(in_cone)
            ev_is_subdiv.append(False)
            for x in touched:
                dart_last_ev[x] = ev_id
        else:
            fi = (step * 2654435761) % len(dc.face_reps)
            d0 = dc.face_reps[fi]
            d1 = dc.phi[d0]
            d2 = dc.phi[d1]
            pars = {dart_last_ev[x] for x in (d0, d1, d2) if dart_last_ev[x] != -1}
            in_cone = any(x in v0_init_darts for x in (d0, d1, d2)) or any(ev_in_v0_cone[p] for p in pars)
            dc.subdivide_13_by_face_idx(fi)
            ev_id = len(parents_list)
            parents_list.append(pars)
            ev_in_v0_cone.append(in_cone)
            ev_is_subdiv.append(True)
            for x in (d0, d1, d2):
                dart_last_ev[x] = ev_id
            dart_last_ev.extend([ev_id] * 6)

        # Verify exact chi and Gauss-Bonnet at EVERY single step 1..1500
        inv = dc.invariants()
        if inv["chi"] != init_inv["chi"]:
            chi_ok = False
        if inv["gauss_bonnet_sum_6_minus_deg"] != 6 * init_inv["chi"]:
            gb_ok = False
        if inv["V"] != dc.next_vid:
            persistent_vid_ok = False

        if step in (10, 30, 100):
            pc = dc.check_all_pentagons()
            pc["step"] = step
            pent_checks.append(pc)

        if step in (100, 200, 300):
            mm_cutoffs[str(step)] = causal_mm_with_b189(parents_list)

        if step in (300, 900, 1500):
            bh, v0_dist = dc.ball_growth_and_horizons(max_r=8)
            _, degs_before, _ = dc.persistent_degrees_and_adj()
            # Find a flippable edge inside B_2(v0) (both endpoints at distance <= 2 from persistent v_0 = 0)
            b2_flips = [
                d for d in range(len(dc.phi))
                if d < dc.alpha[d]
                and dc.can_flip(d)
                and v0_dist[dc.dart_tail_v[d]] <= 2
                and v0_dist[dc.dart_tail_v[dc.alpha[d]]] <= 2
            ]
            local_flip_preserves_V_chi = True
            outside_B3_deg_changes = 0
            outside_B3_vertices_checked = sum(1 for w in range(dc.next_vid) if v0_dist[w] > 3)
            if b2_flips:
                dc_test = dc.copy()
                dc_test.flip_22(b2_flips[0])
                inv_test = dc_test.invariants()
                if inv_test["V"] != inv["V"] or inv_test["chi"] != inv["chi"]:
                    local_flip_preserves_V_chi = False
                _, degs_after, _ = dc_test.persistent_degrees_and_adj()
                for w in range(dc.next_vid):
                    if v0_dist[w] > 3 and degs_after[w] != degs_before[w]:
                        outside_B3_deg_changes += 1

            all_out = sum(1 for fl in ev_in_v0_cone if not fl)
            sub_tot = sum(1 for s in ev_is_subdiv if s)
            sub_out = sum(1 for fl, s in zip(ev_in_v0_cone, ev_is_subdiv) if s and not fl)

            cutoffs[str(step)] = {
                **inv,
                **bh,
                "all_events_outside_v0_future_cone": all_out,
                "all_events_outside_v0_future_cone_frac": round(all_out / len(ev_in_v0_cone), 4),
                "subdiv_13_total": sub_tot,
                "subdiv_13_outside_v0_future_cone": sub_out,
                "subdiv_13_outside_v0_future_cone_frac": round(sub_out / sub_tot, 4) if sub_tot else 0.0,
                "local_B2_flip_preserves_V_chi": local_flip_preserves_V_chi,
                "outside_B3_vertices_checked": outside_B3_vertices_checked,
                "outside_B3_vertex_deg_changes": outside_B3_deg_changes,
            }

    return {
        "name": name,
        "init": init_inv,
        "chi_preserved_all_1500": chi_ok,
        "gauss_bonnet_preserved_all_1500": gb_ok,
        "persistent_vid_consistent_all_1500": persistent_vid_ok,
        "pentagon_checks": pent_checks,
        "mm_b189_cutoffs": mm_cutoffs,
        "large_scale_cutoffs": cutoffs,
    }


def main() -> None:
    t0 = time.monotonic()

    m3_tbl = [[0, 0, 0], [2, 1, 1], [1, 2, 2]]
    t4_tbl = [[0, 2, 3, 1], [3, 1, 0, 2], [1, 3, 2, 0], [2, 0, 1, 3]]
    theta_t4, dim_z2, dim_h2 = compute_nontrivial_right_quandle_cocycle_f2(t4_tbl)

    algebras_n3 = [
        ("R_3", 3, lambda x, y: (y, (2 * x - y) % 3), None),
        ("M_3_star_R", 3, lambda x, y: (y, m3_tbl[x][y]), None),
        ("M_3_star_L", 3, lambda x, y: (m3_tbl[x][y], x), None),
        ("M_3_star_U", 3, lambda x, y: (x, m3_tbl[x][y]), None),
        ("Triv_3", 3, lambda x, y: (y, x), None),
        ("Cyc_3", 3, lambda x, y: ((y + 1) % 3, (x - 1) % 3), None),
    ]
    algebras_n4 = [
        ("T_4", 4, lambda x, y: (y, t4_tbl[x][y]), None),
        ("T_4_coc", 4, lambda x, y: (y, t4_tbl[x][y]), theta_t4),
        ("Triv_4", 4, lambda x, y: (y, x), None),
        ("Z4_inv", 4, lambda x, y: ((y + 1) % 4, (x - 1) % 4), None),
    ]

    part2a_pair_metrics = {}
    part2a_projections = {}

    for name, n, fn, coc in algebras_n3:
        part2a_pair_metrics[name] = pair_interaction_metrics(n, fn)
        part2a_projections[name] = {
            str(m): analyze_subsystem_projection(n, m, fn, coc) for m in (3, 4, 5)
        }
    for name, n, fn, coc in algebras_n4:
        part2a_pair_metrics[name] = pair_interaction_metrics(n, fn)
        part2a_projections[name] = {
            str(m): analyze_subsystem_projection(n, m, fn, coc) for m in (3, 4)
        }

    t4_invis = check_t4_coc_local_invisibility(t4_tbl, theta_t4)

    s2_faces = [(0, 1, 2), (0, 2, 3), (0, 3, 1), (1, 3, 2)]
    t2_faces = (
        [(i, (i + 1) % 7, (i + 3) % 7) for i in range(7)]
        + [(i, (i + 3) % 7, (i + 2) % 7) for i in range(7)]
    )
    delta_s2 = run_delta_complex_evolution("S2_delta_complex", s2_faces)
    delta_t2 = run_delta_complex_evolution("T2_delta_complex", t2_faces)

    out = {
        "t4_cocycle": {"dim_Z2_Q_F2": dim_z2, "dim_H2_Q_F2": dim_h2, "theta": theta_t4},
        "part_2a_pair_interaction_metrics": part2a_pair_metrics,
        "part_2a_subsystem_projections": part2a_projections,
        "part_2a_t4_coc_local_invisibility": t4_invis,
        "part_2b_delta_complexes": {"S2": delta_s2, "T2": delta_t2},
        "total_elapsed_ms": int((time.monotonic() - t0) * 1000),
    }
    OUT_PATH.write_text(json.dumps(out, indent=2, sort_keys=True), encoding="utf-8")

    print("=== PART 2A: LEFT & RIGHT RELATIONAL r^2 + ORDER MEMORY ===")
    for name, rec in part2a_pair_metrics.items():
        print(
            f"  {name:11s}: r2_L=({rec['det_r2_rel_left_reg0']:3d},{rec['det_r2_rel_left_A2']:3d})/{rec['n4_total']} "
            f"r2_R=({rec['det_r2_rel_right_reg2']:3d},{rec['det_r2_rel_right_A2']:3d})/{rec['n4_total']} "
            f"ord=({rec['order_sep_3_right']:2d},{rec['order_sep_3_left']:2d})"
        )
    print("=== PART 2A: LEFT & RIGHT MOORE BISIMULATION AT m=3 (and m=4 for n=3) ===")
    for name, by_m in part2a_projections.items():
        b3 = by_m["3"]["bisimulation"]
        s4 = ""
        if by_m["4"]["bisimulation"]:
            b4 = by_m["4"]["bisimulation"]
            s4 = f" | m=4: L=({b4['left_bisim_k1']},{b4['left_bisim_k2']}) R=({b4['right_bisim_k1']},{b4['right_bisim_k2']})/{b4['n_nodes']}"
        print(
            f"  {name:11s} m=3: L=({b3['left_bisim_k1']},{b3['left_bisim_k2']}) "
            f"R=({b3['right_bisim_k1']},{b3['right_bisim_k2']})/{b3['n_nodes']}{s4}"
        )
    print("=== PART 2B: TRUE 2D DELTA-COMPLEXES ===")
    for k, v in (("S2", delta_s2), ("T2", delta_t2)):
        c = v["large_scale_cutoffs"]["1500"]
        print(
            f"  {k}: chi_ok={v['chi_preserved_all_1500']} gb_ok={v['gauss_bonnet_preserved_all_1500']} "
            f"vid_ok={v['persistent_vid_consistent_all_1500']} V={c['V']} d3={c['d_ball']['3']} "
            f"all_out={c['all_events_outside_v0_future_cone']}/1500 sub13_out={c['subdiv_13_outside_v0_future_cone']}/{c['subdiv_13_total']} "
            f"outB3_chg={c['outside_B3_vertex_deg_changes']}/{c['outside_B3_vertices_checked']}"
        )
    print("ELAPSED_MS:", out["total_elapsed_ms"])


if __name__ == "__main__":
    main()
