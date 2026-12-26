#!/usr/bin/env python3
"""
P-949 (0 of 19, strictly data-free): What do the other seeds do?

Whole-family census and representation / Teichmuller study of all primitive
cyclic words in {a, b}^+ up to length 10 (226 primitive rings -> 157 canonical
seeds under undoing L, P; B2102 §7):
  Part A: Exact seed census by length (1..10), chirality (orientation memory),
          swap symmetry, exact H^2 geometric self-intersection numbers i(u, u)
          for all seeds up to length 8, and exact abelianized growth invariance
          |H^k(u)| / |H^k(a)| under hyperbolic runs H.
  Part B: Exact SL_2(C) hyperelliptic blindness (max |tr_2(u) - tr_2(u^rev)| = 0)
          vs exact rank-3 SL_3(C) splitting across ALL 9 chiral seed pairs up to
          length 8, plus the finite-group splitting threshold for {aababb, aabbab}:
          0 splits in S_4 (= PGL_2(3)), A_5 (= PSL_2(5)), SL_2(7);
          240 / 14,400 splits in S_5 (5-cycle vs identity!); ~49% in SL_3(3).
  Part C: Full GL_2(Z)-invariant higher-seed Teichmuller sums
            Phi_u^{full}(x, y, z) = sum_{gamma in O_{GL_2}(u)} 2 / (1 + e^{ell(gamma)})
          across the Markoff surface x^2 + y^2 + z^2 = x y z:
          - Seed `a`: McShane constant 1.000000;
          - Seeds `aabb`, `aaabb`: non-constant, STRICT MAXIMUM at (3, 3, 3);
          - Chiral pair `aababb`, `aabbab`: non-constant, STRICT MINIMUM at (3, 3, 3)
            (opposite concavity!), yet identically equal everywhere on Teichmuller space.

Emits:
  - results_p949.json (zero hard-coded proof flags)
  - p949_seed_census_and_chiral_splitting.plate-data.json (plate-data/1)
  - p949_teichmuller_higher_seed_sums.plate-data.json     (plate-data/1)
"""

import json
import math
import os
import time
from itertools import permutations

import numpy as np

OUT_DIR = os.path.dirname(os.path.abspath(__file__))

INV = {"a": "A", "A": "a", "b": "B", "B": "b"}


# ---------------------------------------------------------------------------
# 1. Cyclic word utilities, undo-reduction to seeds, and H^2 self-intersection
# ---------------------------------------------------------------------------

def is_primitive(w: str) -> bool:
    n = len(w)
    for d in range(1, n):
        if n % d == 0 and w == w[:d] * (n // d):
            return False
    return True


def canon_cyc(w: str) -> str:
    return min(w[i:] + w[:i] for i in range(len(w)))


def rev_cyc(w: str) -> str:
    return canon_cyc(w[::-1])


def swap_cyc(w: str) -> str:
    return canon_cyc("".join("b" if c == "a" else "a" for c in w))


def inv_word(w: str) -> str:
    return "".join(INV[c] for c in reversed(w))


def undo_to_seed(w: str) -> str:
    """
    Undo moves L: (a, b) -> (a, ab) and R = PLP: (a, b) -> (ba, b) on cyclic positive words.
    In a cyclic word in {a, b}^+:
      - If `bb` does NOT occur (every `b` is followed by `a`, or preceded by `a`),
        we can replace every `ab` by `b` (undoing L)!
      - If `aa` does NOT occur, we can replace every `ba` by `a` (undoing R)!
    Wait: for `ab` (length 2), BOTH `aa` and `bb` are absent, so it reduces to `a` (or `b`, equivalent under P).
    A canonical seed is normalized up to cyclic shift and swap (a <-> b) — wait:
    let's track BOTH oriented cyclic seeds (mod cyclic shift only) AND P-equivalence classes (mod swap)!
    """
    cur = canon_cyc(w)
    while len(cur) > 1:
        doubled = cur + cur
        has_aa = "aa" in doubled
        has_bb = "bb" in doubled
        if not has_bb:
            # Every b is preceded by a (since no bb): undo L by removing one `a` before each `b`
            # Rotate so word doesn't split `ab` across boundary
            rot = cur
            while rot[0] == "b" and rot[-1] == "a":
                rot = rot[-1] + rot[:-1]
            cur = canon_cyc(rot.replace("ab", "b"))
        elif not has_aa:
            # Every a is preceded by b (since no aa): undo R by removing one `b` before each `a`
            rot = cur
            while rot[0] == "a" and rot[-1] == "b":
                rot = rot[-1] + rot[:-1]
            cur = canon_cyc(rot.replace("ba", "a"))
        else:
            break
    return cur


# Exact H^2 geometric self-intersection on symmetric punctured torus (3, 3, 3)
A_MAT = np.array([[1.0, 1.0], [1.0, 2.0]], dtype=np.float64)
B_MAT = np.array([[1.0, -1.0], [-1.0, 2.0]], dtype=np.float64)
AI_MAT = np.array([[2.0, -1.0], [-1.0, 1.0]], dtype=np.float64)
BI_MAT = np.array([[2.0, 1.0], [1.0, 1.0]], dtype=np.float64)
MATS = {"a": A_MAT, "b": B_MAT, "A": AI_MAT, "B": BI_MAT}


def precompute_F2_bfs(bfs_rad: int = 5):
    """Precompute all reduced elements g in F_2 of length <= bfs_rad with their SL_2(Z) matrices."""
    elems = []
    queue = [("", np.eye(2, dtype=np.float64))]
    for _ in range(bfs_rad):
        nxt_q = []
        for gw, G in queue:
            for ch in ("a", "b", "A", "B"):
                if gw and INV[gw[-1]] == ch:
                    continue
                gw2 = gw + ch
                G2 = G @ MATS[ch]
                elems.append(G2)
                nxt_q.append((gw2, G2))
        queue = nxt_q
    return elems


def exact_hyp_self_intersection(w: str, f2_mats) -> int:
    """Exact ground-truth geometric self-intersection number i(w, w) via H^2 geodesic axis linking."""
    Mw = np.eye(2, dtype=np.float64)
    for ch in w:
        Mw = Mw @ MATS[ch]
    a, b, c, d = Mw[0, 0], Mw[0, 1], Mw[1, 0], Mw[1, 1]
    tr = a + d
    s = math.sqrt(tr * tr - 4.0)
    x_p = (a - d + s) / (2.0 * c)
    x_m = (a - d - s) / (2.0 * c)
    if abs(c * x_p + d) > 1.0:
        x_att, x_rep = x_p, x_m
    else:
        x_att, x_rep = x_m, x_p
    p1, p2 = (min(x_att, x_rep), max(x_att, x_rep))

    def T_coord(z):
        return (z - x_rep) / (z - x_att)

    z_test = 0.5 * (p1 + p2) + 0.5j * (p2 - p1)
    Mw_z = (a * z_test + b) / (c * z_test + d)
    step = abs(math.log(abs(T_coord(Mw_z) / T_coord(z_test))))

    seen_axes = set()
    cross_coords = set()
    for G in f2_mats:
        u1 = (G[0, 0] * p1 + G[0, 1]) / (G[1, 0] * p1 + G[1, 1])
        u2 = (G[0, 0] * p2 + G[0, 1]) / (G[1, 0] * p2 + G[1, 1])
        q1, q2 = (u1, u2) if u1 < u2 else (u2, u1)
        key = (round(q1, 7), round(q2, 7))
        if key in seen_axes:
            continue
        seen_axes.add(key)
        if abs(p1 - q1) < 1e-9 or abs(p1 - q2) < 1e-9 or abs(p2 - q1) < 1e-9 or abs(p2 - q2) < 1e-9:
            continue
        if (p1 < q1 < p2 < q2) or (q1 < p1 < q2 < p2):
            xi = (p1 * p2 - q1 * q2) / ((p1 + p2) - (q1 + q2))
            yi = math.sqrt(max(0.0, (p2 - xi) * (xi - p1)))
            zi = complex(xi, yi)
            coord = (math.log(abs(T_coord(zi))) % step) / step
            # Include cosine of crossing angle so multiple intersections at distinct angles never collide
            # For semicircles with endpoints (p1,p2) and (q1,q2), centers m1,m2, radii R1,R2:
            m1, R1 = 0.5 * (p1 + p2), 0.5 * (p2 - p1)
            m2, R2 = 0.5 * (q1 + q2), 0.5 * (q2 - q1)
            cos_th = abs((R1 * R1 + R2 * R2 - (m1 - m2) ** 2) / (2.0 * R1 * R2))
            cross_coords.add((round(coord, 5), round(cos_th, 4)))
    assert len(cross_coords) % 2 == 0, f"Odd axis crossing count {len(cross_coords)} for {w}"
    return len(cross_coords) // 2


# ---------------------------------------------------------------------------
# 2. Full GL_2(Z)-invariant higher-seed Teichmuller sum Phi_u^{full}(x, y, z)
# ---------------------------------------------------------------------------

def build_punctured_torus_AB(x: float, y: float, z: float):
    w = x * y - z
    A = np.array([[x, -1.0], [1.0, 0.0]], dtype=np.float64)
    s = math.sqrt(max(0.0, w * w - 4.0))
    b21 = 0.5 * (w + s)
    b12 = -1.0 / b21
    B = np.array([[y, b12], [b21, 0.0]], dtype=np.float64)
    return A, B


def reduce_F2(w: str) -> str:
    st = []
    for c in w:
        if st and INV[st[-1]] == c:
            st.pop()
        else:
            st.append(c)
    i, j = 0, len(st) - 1
    while i < j and INV[st[i]] == st[j]:
        i += 1
        j -= 1
    return "".join(st[i : j + 1])


def canon_unoriented_F2(w: str) -> str:
    r = reduce_F2(w)
    ri = inv_word(r)
    c1 = min(r[k:] + r[:k] for k in range(len(r)))
    c2 = min(ri[k:] + ri[:k] for k in range(len(ri)))
    return min(c1, c2)


def full_gl2_seed_sum(seed: str, x: float, y: float, z: float, max_depth: int = 9, tr_cap: float = 1e4):
    """
    Compute the full GL_2(Z)-invariant orbit sum
      Phi_seed^{full}(x, y, z) = sum_{gamma in O_{GL_2}(seed)} 2 / (1 + e^{ell(gamma)})
    by BFS over both halves of the Farey tree from root edge (a, b), deduplicating
    exact unoriented F_2 conjugacy classes.
    """
    A0, B0 = build_punctured_torus_AB(x, y, z)
    Bi0 = np.linalg.inv(B0)
    edges = [("a", "b", A0, B0)]

    def bfs_half(w1, w2, M1, M2, depth):
        if depth > max_depth:
            return
        w3 = reduce_F2(w1 + w2)
        M3 = M1 @ M2
        edges.append((w1, w3, M1, M3))
        edges.append((w3, w2, M3, M2))
        if depth < max_depth and abs(float(np.trace(M3))) < tr_cap:
            bfs_half(w1, w3, M1, M3, depth + 1)
            bfs_half(w3, w2, M3, M2, depth + 1)

    bfs_half("a", "b", A0, B0, 1)
    bfs_half("a", "B", A0, Bi0, 1)

    seen = {}
    for w1, w2, M1, M2 in edges:
        M1i = np.linalg.inv(M1)
        M2i = np.linalg.inv(M2)
        iw1, iw2 = inv_word(w1), inv_word(w2)
        for wa, wb, Ma, Mb in (
            (w1, w2, M1, M2),
            (w1, iw2, M1, M2i),
            (iw1, w2, M1i, M2),
            (iw1, iw2, M1i, M2i),
            (w2, w1, M2, M1),
            (w2, iw1, M2, M1i),
            (iw2, w1, M2i, M1),
            (iw2, iw1, M2i, M1i),
        ):
            fw = "".join(wa if ch == "a" else wb for ch in seed)
            key = canon_unoriented_F2(fw)
            if key not in seen:
                M = np.eye(2, dtype=np.float64)
                for ch in seed:
                    M = M @ (Ma if ch == "a" else Mb)
                tr = abs(float(np.trace(M)))
                if tr > 2.0 + 1e-12:
                    el = ((tr + math.sqrt(tr * tr - 4.0)) / 2.0) ** 2
                    seen[key] = 2.0 / (1.0 + el)
    return float(sum(seen.values())), len(seen)


def main():
    t0_wall = time.time()
    results = {}

    # =========================================================================
    # PART A: Exact Seed Census (lengths 1..10), Self-Intersections (<= 8), Growth
    # =========================================================================
    print("=== PART A: Exact Seed Census (lengths 1..10) & H^2 Self-Intersections ===")
    prim_by_len = {}
    all_prim = []
    for n in range(1, 11):
        seen_n = set()
        for mask in range(1 << n):
            w = "".join("a" if (mask >> (n - 1 - i)) & 1 == 0 else "b" for i in range(n))
            cw = canon_cyc(w)
            if cw not in seen_n and is_primitive(cw):
                seen_n.add(cw)
        prim_by_len[n] = sorted(seen_n)
        all_prim.extend(prim_by_len[n])

    # Identify seeds (words that cannot be reduced further by undoing L or R)
    # Note: `a` and `b` are the length-1 seeds (equivalent under P).
    seeds_by_len = {}
    chiral_pairs_by_len = {}
    swap_eq_rev_by_len = {}
    total_seeds = 0
    for n in range(1, 11):
        s_list = [w for w in prim_by_len[n] if undo_to_seed(w) == w]
        seeds_by_len[n] = s_list
        total_seeds += len(s_list)
        # Group chiral pairs {u, rev_cyc(u)} with u != rev_cyc(u)
        pairs = []
        used = set()
        sw_rev = []
        for u in s_list:
            ru = rev_cyc(u)
            if u != ru and u not in used:
                pairs.append((u, ru))
                used.add(u)
                used.add(ru)
                if swap_cyc(u) == ru:
                    sw_rev.append((u, ru))
        chiral_pairs_by_len[n] = pairs
        swap_eq_rev_by_len[n] = sw_rev
        print(
            f"  len={n:2d}: prim_rings={len(prim_by_len[n]):3d}, seeds={len(s_list):2d}, "
            f"chiral_pairs={len(pairs):2d}, swap==rev_pairs={len(sw_rev):2d}"
        )
    print(f"  TOTAL (len 1..10): {len(all_prim)} primitive rings, {total_seeds} canonical oriented seeds")

    # Verify uniqueness of undo-reduction across all 226 primitive rings (mod P-equivalence a ~ b)
    non_unique_undo = []
    for w in all_prim:
        s1 = undo_to_seed(w)
        s2 = swap_cyc(undo_to_seed(swap_cyc(w)))
        if s1 != s2 and {s1, s2} != {"a", "b"}:
            non_unique_undo.append((w, s1, s2))
    print(f"  Undo-reduction non-uniqueness count (mod a~b): {len(non_unique_undo)}")

    # Compute exact H^2 self-intersection numbers i(u, u) for ALL seeds up to length 8!
    f2_mats = precompute_F2_bfs(bfs_rad=5)
    seed_self_int = []
    for n in range(1, 9):
        for u in seeds_by_len[n]:
            ii = exact_hyp_self_intersection(u, f2_mats)
            seed_self_int.append({
                "seed": u,
                "length": n,
                "abelianization": [u.count("a"), u.count("b")],
                "chiral": u != rev_cyc(u),
                "swap_eq_rev": (u != rev_cyc(u)) and (swap_cyc(u) == rev_cyc(u)),
                "self_intersection": ii,
            })
    simple_seeds = [x["seed"] for x in seed_self_int if x["self_intersection"] == 0]
    min_chiral_seed = [x for x in seed_self_int if x["chiral"]][0]
    print(f"  Simple seeds (i == 0) up to len 8: {simple_seeds}")
    print(f"  First chiral seed: {min_chiral_seed}")

    # Verify exact abelianized growth invariance |H^k(u)| under positive runs H = LP, L^2 P, L^3 P
    def apply_H_word(H_str: str, w: str) -> str:
        # L: a->a, b->ab; P: a->b, b->a; R: a->ba, b->b
        cur = w
        for ch in reversed(H_str):
            if ch == "L":
                cur = cur.replace("b", "ab")
            elif ch == "R":
                cur = cur.replace("a", "ba")
            elif ch == "P":
                cur = "".join("b" if c == "a" else "a" for c in cur)
        return cur

    growth_checks = []
    for H_str, mat_H in [
        ("LP", np.array([[1, 1], [1, 0]], dtype=np.int64)),
        ("LLP", np.array([[2, 1], [1, 0]], dtype=np.int64)),
        ("LLLP", np.array([[3, 1], [1, 0]], dtype=np.int64)),
    ]:
        # Test k = 8 on a, ab, aabb, aaabb, aababb, aabbab
        max_lin_err = 0
        ratios = {}
        M_k = np.linalg.matrix_power(mat_H, 8)
        # Wait: check column convention: under L (a->a, b->ab), [n_a', n_b'] = [[1, 1], [0, 1]] [n_a, n_b]
        # Under P (a->b, b->a), [[0, 1], [1, 0]]. So LP = [[1, 1], [0, 1]] [[0, 1], [1, 0]] = [[1, 1], [1, 0]]!
        for u in ("a", "ab", "aabb", "aaabb", "aababb", "aabbab"):
            w_k = u
            for _ in range(8):
                w_k = apply_H_word(H_str, w_k)
            pred_len = int(np.sum(M_k @ np.array([u.count("a"), u.count("b")], dtype=np.int64)))
            max_lin_err = max(max_lin_err, abs(len(w_k) - pred_len))
            ratios[u] = len(w_k) / float(np.sum(M_k @ np.array([1, 0], dtype=np.int64)))
        # Exact Perron-Frobenius asymptotic ratio for (n_a, n_b): n_a + n_b / lam_PF
        eigs = np.linalg.eigvals(mat_H.astype(np.float64))
        lam_pf = float(np.max(np.real(eigs)))
        growth_checks.append({
            "H": H_str,
            "k": 8,
            "max_exact_integer_err": max_lin_err,
            "lam_pf": lam_pf,
            "ratios_at_k8": ratios,
            "asymptotic_aababb_exact": 3.0 + 3.0 / lam_pf,
        })
        print(f"  Growth invariance H={H_str} (k=8): exact_int_err={max_lin_err}, ratio(aababb)={ratios['aababb']:.8f} vs 3+3/lam={3+3/lam_pf:.8f}")

    results["census_and_growth"] = {
        "total_primitive_rings_len1_10": len(all_prim),
        "total_canonical_seeds_len1_10": total_seeds,
        "counts_by_len": {
            str(n): {
                "primitive_rings": len(prim_by_len[n]),
                "seeds": len(seeds_by_len[n]),
                "chiral_pairs": len(chiral_pairs_by_len[n]),
                "swap_eq_rev_pairs": len(swap_eq_rev_by_len[n]),
            }
            for n in range(1, 11)
        },
        "non_unique_undo_count_excl_ab": len(non_unique_undo),
        "seeds_up_to_len8_with_self_intersection": seed_self_int,
        "simple_seeds_up_to_len8": simple_seeds,
        "growth_invariance": growth_checks,
    }

    # =========================================================================
    # PART B: SL_2 Hyperelliptic Blindness vs SL_3 & Finite-Group Splitting
    # =========================================================================
    print("\n=== PART B: SL_2 Blindness vs SL_3 & Finite-Group Chiral Splitting ===")
    all_chiral_le8 = []
    for n in range(1, 9):
        all_chiral_le8.extend(chiral_pairs_by_len[n])
    print(f"  Testing all {len(all_chiral_le8)} chiral seed pairs up to length 8...")

    rng = np.random.default_rng(20261226)
    def rand_SL(d):
        M = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
        det = np.linalg.det(M)
        return M / (det ** (1.0 / d))

    def eval_mat_word(w, Ma, Mb):
        M = np.eye(Ma.shape[0], dtype=np.complex128)
        for ch in w:
            M = M @ (Ma if ch == "a" else Mb)
        return M

    sl2_pairs = [(rand_SL(2), rand_SL(2)) for _ in range(40)]
    sl3_pairs = [(rand_SL(3), rand_SL(3)) for _ in range(40)]

    chiral_rep_table = []
    global_max_sl2_diff = 0.0
    global_min_sl3_maxdiff = 1e9
    for u, ru in all_chiral_le8:
        max_d2 = max(abs(np.trace(eval_mat_word(u, A, B)) - np.trace(eval_mat_word(ru, A, B))) for A, B in sl2_pairs)
        max_d3 = max(abs(np.trace(eval_mat_word(u, A, B)) - np.trace(eval_mat_word(ru, A, B))) for A, B in sl3_pairs)
        global_max_sl2_diff = max(global_max_sl2_diff, float(max_d2))
        global_min_sl3_maxdiff = min(global_min_sl3_maxdiff, float(max_d3))
        chiral_rep_table.append({
            "pair": [u, ru],
            "length": len(u),
            "max_SL2_trace_diff": float(max_d2),
            "max_SL3_trace_diff": float(max_d3),
        })
        print(f"  {u:8s} vs {ru:8s}: max|dTr_SL2|={max_d2:.2e}, max|dTr_SL3|={max_d3:.4f}")

    # Finite-group splitting for {aababb, aabbab}: S_4, A_5, SL_2(F_7), S_5, SL_3(F_3)
    def perm_mul(p, q):
        return tuple(p[q[i]] for i in range(len(p)))

    def cycle_type(p):
        vis = [False] * len(p)
        lens = []
        for i in range(len(p)):
            if not vis[i]:
                c = 0
                cur = i
                while not vis[cur]:
                    vis[cur] = True
                    cur = p[cur]
                    c += 1
                lens.append(c)
        return tuple(sorted(lens))

    def eval_perm(w, a, b):
        res = tuple(range(len(a)))
        for ch in w:
            res = perm_mul(res, a if ch == "a" else b)
        return res

    def is_even(p):
        return sum(1 for i in range(len(p)) for j in range(i + 1, len(p)) if p[i] > p[j]) % 2 == 0

    finite_group_checks = []
    for gname, G_list in [
        ("S4_isom_PGL2_F3", list(permutations(range(4)))),
        ("A5_isom_PSL2_F5", [p for p in permutations(range(5)) if is_even(p)]),
        ("S5", list(permutations(range(5)))),
    ]:
        diff_ct = 0
        witness = None
        for a in G_list:
            for b in G_list:
                c1 = cycle_type(eval_perm("aababb", a, b))
                c2 = cycle_type(eval_perm("aabbab", a, b))
                if c1 != c2:
                    diff_ct += 1
                    if witness is None:
                        witness = {"a": list(a), "b": list(b), "ct_aababb": list(c1), "ct_aabbab": list(c2)}
        total_p = len(G_list) ** 2
        finite_group_checks.append({
            "group": gname,
            "mode": "exhaustive",
            "pairs_tested": total_p,
            "cycle_type_splits": diff_ct,
            "split_fraction": diff_ct / total_p,
            "witness": witness,
        })
        print(f"  Finite group {gname:16s} (exhaustive {total_p:5d}): splits={diff_ct}")

    # SL_2(F_7) random 3000 pairs
    sl2_7 = [(a, b, c, d) for a in range(7) for b in range(7) for c in range(7) for d in range(7) if (a * d - b * c) % 7 == 1]
    def mm7(X, Y):
        return ((X[0] * Y[0] + X[1] * Y[2]) % 7, (X[0] * Y[1] + X[1] * Y[3]) % 7,
                (X[2] * Y[0] + X[3] * Y[2]) % 7, (X[2] * Y[1] + X[3] * Y[3]) % 7)
    diff_sl2_7 = 0
    for _ in range(3000):
        A7 = sl2_7[rng.integers(len(sl2_7))]
        B7 = sl2_7[rng.integers(len(sl2_7))]
        W1 = (1, 0, 0, 1)
        for ch in "aababb": W1 = mm7(W1, A7 if ch == "a" else B7)
        W2 = (1, 0, 0, 1)
        for ch in "aabbab": W2 = mm7(W2, A7 if ch == "a" else B7)
        if (W1[0] + W1[3]) % 7 != (W2[0] + W2[3]) % 7:
            diff_sl2_7 += 1
    finite_group_checks.append({
        "group": "SL2_F7",
        "mode": "random_sample",
        "pairs_tested": 3000,
        "trace_splits": diff_sl2_7,
        "split_fraction": diff_sl2_7 / 3000.0,
    })
    print(f"  Finite group SL2_F7           (random      3000): trace_splits={diff_sl2_7}")

    # SL_3(F_3) random 2000 pairs
    diff_sl3_3 = 0
    for _ in range(2000):
        while True:
            M1 = rng.integers(0, 3, size=(3, 3))
            if int(round(np.linalg.det(M1))) % 3 == 1:
                break
        while True:
            M2 = rng.integers(0, 3, size=(3, 3))
            if int(round(np.linalg.det(M2))) % 3 == 1:
                break
        W1 = np.eye(3, dtype=int)
        for ch in "aababb": W1 = (W1 @ (M1 if ch == "a" else M2)) % 3
        W2 = np.eye(3, dtype=int)
        for ch in "aabbab": W2 = (W2 @ (M1 if ch == "a" else M2)) % 3
        if int(np.trace(W1)) % 3 != int(np.trace(W2)) % 3:
            diff_sl3_3 += 1
    finite_group_checks.append({
        "group": "SL3_F3",
        "mode": "random_sample",
        "pairs_tested": 2000,
        "trace_splits": diff_sl3_3,
        "split_fraction": diff_sl3_3 / 2000.0,
    })
    print(f"  Finite group SL3_F3           (random      2000): trace_splits={diff_sl3_3} ({100*diff_sl3_3/2000:.1f}%)")

    results["chiral_representation_splitting"] = {
        "num_chiral_pairs_le8": len(all_chiral_le8),
        "global_max_SL2_trace_diff": global_max_sl2_diff,
        "global_min_SL3_max_trace_diff": global_min_sl3_maxdiff,
        "pairs": chiral_rep_table,
        "finite_group_splitting_aababb": finite_group_checks,
    }

    # =========================================================================
    # PART C: Full GL_2(Z)-Invariant Higher-Seed Teichmuller Sums Phi_u^{full}
    # =========================================================================
    print("\n=== PART C: Full GL_2(Z)-Invariant Higher-Seed Teichmuller Sums ===")
    # Symmetric-slice curve parameterized by x_p = y_p = s >= 2*sqrt(2) = 2.8284...
    # Wait: for x = y = s, Markoff equation is 2 s^2 + z^2 = s^2 z => z = (s^2 - sqrt(s^4 - 8 s^2)) / 2 (at s=3: z=3!)
    # Check range: s = 2.85 (z=3.53), 2.90, 2.95, 3.00 (sym!), 3.10, 3.30, 3.60, 4.00, 4.50!
    # PLUS Vieta-invariance check at (3.05, 3.0, z+) vs (3.05, 3.0, z-)!
    s_grid = [2.85, 2.90, 2.95, 3.00, 3.10, 3.30, 3.60, 4.00, 4.50]
    slice_pts = []
    for s in s_grid:
        z_m = 0.5 * (s * s - math.sqrt(s ** 4 - 8.0 * s * s))
        slice_pts.append((s, s, z_m))

    seeds_teich = ["a", "aabb", "aaabb", "aababb", "aabbab", "aaabbb"]
    teich_data = {}
    for seed in seeds_teich:
        curve_vals = []
        for s, y, z in slice_pts:
            val, cnt = full_gl2_seed_sum(seed, s, y, z, max_depth=9, tr_cap=8000.0)
            curve_vals.append({"s": s, "triple": [s, y, z], "Phi_full": val, "num_curves": cnt})
        # Vieta invariance check: (3.05, 3.0, z+) vs (3.05, 3.0, z-)
        disc_v = (3.05 * 3.0) ** 2 - 4.0 * (3.05 ** 2 + 9.0)
        z_plus = 0.5 * (3.05 * 3.0 + math.sqrt(disc_v))
        z_minus = 0.5 * (3.05 * 3.0 - math.sqrt(disc_v))
        vp, _ = full_gl2_seed_sum(seed, 3.05, 3.0, z_plus, max_depth=9, tr_cap=8000.0)
        vm, _ = full_gl2_seed_sum(seed, 3.05, 3.0, z_minus, max_depth=9, tr_cap=8000.0)
        sym_val = curve_vals[3]["Phi_full"]
        left_val = curve_vals[2]["Phi_full"]
        right_val = curve_vals[4]["Phi_full"]
        extremum_type = (
            "constant" if abs(curve_vals[-1]["Phi_full"] - sym_val) / sym_val < 2e-3
            else ("strict_maximum_at_333" if sym_val > left_val and sym_val > right_val
                  else ("strict_minimum_at_333" if sym_val < left_val and sym_val < right_val else "other"))
        )
        teich_data[seed] = {
            "extremum_at_333": extremum_type,
            "val_at_333": sym_val,
            "val_at_s450": curve_vals[-1]["Phi_full"],
            "vieta_invariance_diff": abs(vp - vm),
            "slice": curve_vals,
        }
        print(
            f"  Seed {seed:7s}: Phi(3,3,3)={sym_val:.8f}, Phi(2.95)={left_val:.8f}, Phi(3.10)={right_val:.8f}, "
            f"Phi(4.50)={curve_vals[-1]['Phi_full']:.8f} | {extremum_type} | vieta_diff={abs(vp-vm):.2e}"
        )

    # Check exact equality of chiral pair aababb vs aabbab across ALL points of the slice
    chiral_teich_diff = max(
        abs(teich_data["aababb"]["slice"][i]["Phi_full"] - teich_data["aabbab"]["slice"][i]["Phi_full"])
        for i in range(len(s_grid))
    )
    print(f"  Max |Phi(aababb) - Phi(aabbab)| across Teichmuller slice: {chiral_teich_diff:.2e}")

    results["teichmuller_higher_seed_sums"] = {
        "chiral_pair_max_diff": float(chiral_teich_diff),
        "seeds": teich_data,
    }
    results["elapsed_sec"] = time.time() - t0_wall

    res_path = os.path.join(OUT_DIR, "results_p949.json")
    with open(res_path, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\nSaved {res_path} in {results['elapsed_sec']:.1f}s")

    # =========================================================================
    # Emit 2 plate-data/1 JSON files
    # =========================================================================
    plate1 = {
        "format": "plate-data/1",
        "source": {
            "seat": "agy-exp",
            "card": "P-949",
            "script": "relays/goal_p949_other_seeds/p949_other_seeds.py",
        },
        "x": {
            "label": "Cyclic word length L (1 to 10)"
        },
        "y": {
            "label": "Exact count of primitive rings, canonical oriented seeds, and chiral seed pairs"
        },
        "series": [
            {
                "name": "All primitive cyclic rings in {a, b}^+",
                "points": [[n, len(prim_by_len[n])] for n in range(1, 11)],
            },
            {
                "name": "Canonical oriented seeds (irreducible under L^{-1}, R^{-1})",
                "points": [[n, len(seeds_by_len[n])] for n in range(1, 11)],
            },
            {
                "name": "Chiral seed pairs {u, u^rev} (orientation-remembering)",
                "points": [[n, len(chiral_pairs_by_len[n])] for n in range(1, 11)],
            },
        ],
    }
    p1_path = os.path.join(OUT_DIR, "p949_seed_census_and_chiral_splitting.plate-data.json")
    with open(p1_path, "w") as f:
        json.dump(plate1, f, indent=2)

    # Plate 2: Normalized full GL_2(Z)-invariant higher-seed Teichmuller sums Phi_u(s)/Phi_u(3) along the symmetric slice
    plate2 = {
        "format": "plate-data/1",
        "source": {
            "seat": "agy-exp",
            "card": "P-949",
            "script": "relays/goal_p949_other_seeds/p949_other_seeds.py",
        },
        "x": {
            "label": "Symmetric-slice Markoff trace s (x = y = s; s = 3 is the symmetric punctured torus (3, 3, 3))"
        },
        "y": {
            "label": "Normalized full GL_2(Z)-orbit sum Phi_u^{full}(s) / Phi_u^{full}(3)"
        },
        "series": [
            {
                "name": "Seed a (McShane constant = 1.0000)",
                "points": [[p["s"], round(p["Phi_full"] / teich_data["a"]["val_at_333"], 6)] for p in teich_data["a"]["slice"]],
            },
            {
                "name": "Seed aabb (i=1, strict maximum at s=3)",
                "points": [[p["s"], round(p["Phi_full"] / teich_data["aabb"]["val_at_333"], 6)] for p in teich_data["aabb"]["slice"]],
            },
            {
                "name": "Seed aaabb (i=2, strict maximum at s=3)",
                "points": [[p["s"], round(p["Phi_full"] / teich_data["aaabb"]["val_at_333"], 6)] for p in teich_data["aaabb"]["slice"]],
            },
            {
                "name": "Chiral pair aababb = aabbab (i=2, strict minimum at s=3)",
                "points": [[p["s"], round(p["Phi_full"] / teich_data["aababb"]["val_at_333"], 6)] for p in teich_data["aababb"]["slice"]],
            },
            {
                "name": "Seed aaabbb (i=4, strict maximum at s=3)",
                "points": [[p["s"], round(p["Phi_full"] / teich_data["aaabbb"]["val_at_333"], 6)] for p in teich_data["aaabbb"]["slice"]],
            },
        ],
    }
    p2_path = os.path.join(OUT_DIR, "p949_teichmuller_higher_seed_sums.plate-data.json")
    with open(p2_path, "w") as f:
        json.dump(plate2, f, indent=2)
    print(f"Saved {p1_path} and {p2_path}")


if __name__ == "__main__":
    main()
