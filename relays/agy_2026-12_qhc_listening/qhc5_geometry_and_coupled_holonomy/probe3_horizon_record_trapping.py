#!/usr/bin/env python3
"""QHC-5 Probe 3: Flat-Swap-Immune Irreversible Local Record Trapping.

Pure-listening Notebook Room script (Guardrails 7-11, zero experimental asserts):
- Part 3A: Non-abelian flux metamorphosis (Cheshire charge) across ALL 23 non-trivial
  finite groups of order 2..12 + S_4 (24):
    1. Exact commutator defect counts #{(c,d): c d c^-1 d^-1 != 1} = |G|^2 - |G|*k(G),
       verifying Gustafson's exact gap (0 for all 16 abelian vs >= 3/8 for all 7 non-abelian),
    2. Complete 23-group structural razor (F_braid, F_obj_law, F_dw_T2, & all intersections)
       plus higher-order witness S_4 (24),
    3. Direct 2-2 Pachner boundary creation-braid-fusion loop across A | B on a triangulated
       surface for Z_3, V_4, S_3, D_4, Q_8, A_4, verifying local conjugacy class preservation,
       exact residual commutator defect, and 0/100 erasure under local interior gauge & 2-2 flips.
- Part 3B: Flat-swap-immune multiset-preserving internal twist across all 10 QHC-4 algebras
  (R_3, M_3^*_R, M_3^*_L, M_3^*_U, Triv_3, Cyc_3, T_4, T_4_coc, Triv_4, Z4_inv) at m = 3, 4
  (plus m = 5 for n = 3), filtering strictly to sorted(base(a')) == sorted(base(a)) under
  both sigma_1 and sigma_1^2 (0 identically on all 4 flat controls).
"""

import itertools
import json
import pathlib
import time
from collections import deque
from typing import Dict, List, Set, Tuple

from probe2_group_connections_dw_pachner import (
    LCG,
    analyze_group,
    build_all_groups,
    build_s4,
    verify_group_axioms,
)

OUT_PATH = pathlib.Path(__file__).resolve().parent / "probe3_raw.json"


# ---------------------------------------------------------------------------
# Part 3A: Flux Metamorphosis (Cheshire Charge) & 23-Group Structural Razor
# ---------------------------------------------------------------------------

def run_part3a_flux_metamorphosis() -> Dict[str, object]:
    groups = build_all_groups()
    s4_mul = build_s4()

    razor_rows = []
    counts = {
        "total_groups_2_to_12": len(groups),
        "F_braid_non_ab": 0,
        "F_obj_law_centerless": 0,
        "F_dw_T2": 0,
        "F_braid_AND_F_obj_law": 0,
        "F_braid_AND_F_dw_T2": 0,
        "F_obj_law_AND_F_dw_T2": 0,
        "F_ALL_THREE": 0,
    }
    survivors_all_three = []
    max_abelian_comm_defect = 0
    min_non_ab_frac_num = 1
    min_non_ab_frac_den = 1

    groups_map = {}
    for name, mul in groups:
        groups_map[name] = mul
        rec, _ = analyze_group(name, mul)
        _, inv = verify_group_axioms(mul)
        n = len(mul)
        nz_all = 0
        nz_nontriv = 0
        for c in range(n):
            for d in range(n):
                comm = mul[mul[mul[c][d]][inv[c]]][inv[d]]
                if comm != 0:
                    nz_all += 1
                    if c != 0 and d != 0:
                        nz_nontriv += 1
        f_braid = 1 if nz_all > 0 else 0
        f_obj = int(rec["centerless"])
        f_dw = 1 if int(rec["dim_DW_T2_F2"]) > 0 else 0

        if rec["abelian"] == 1 and nz_all > max_abelian_comm_defect:
            max_abelian_comm_defect = nz_all
        if rec["abelian"] == 0:
            # Compare nz_all / (n*n) < min_num / min_den
            if nz_all * min_non_ab_frac_den < min_non_ab_frac_num * (n * n):
                min_non_ab_frac_num = nz_all
                min_non_ab_frac_den = n * n

        counts["F_braid_non_ab"] += f_braid
        counts["F_obj_law_centerless"] += f_obj
        counts["F_dw_T2"] += f_dw
        if f_braid and f_obj:
            counts["F_braid_AND_F_obj_law"] += 1
        if f_braid and f_dw:
            counts["F_braid_AND_F_dw_T2"] += 1
        if f_obj and f_dw:
            counts["F_obj_law_AND_F_dw_T2"] += 1
        if f_braid and f_obj and f_dw:
            counts["F_ALL_THREE"] += 1
            survivors_all_three.append(name)

        razor_rows.append({
            "name": name,
            "order": n,
            "k_classes": rec["k_classes"],
            "comm_defect_all": nz_all,
            "comm_defect_total_pairs": n * n,
            "comm_defect_nontriv_pairs": nz_nontriv,
            "gustafson_match": 1 if nz_all == n * n - n * int(rec["k_classes"]) else 0,
            "F_braid": f_braid,
            "F_obj_law": f_obj,
            "F_dw_T2": f_dw,
            "F_all_three": 1 if (f_braid and f_obj and f_dw) else 0,
        })

    # Higher-order witness S_4 (24)
    s4_rec, _ = analyze_group("S_4", s4_mul)
    _, s4_inv = verify_group_axioms(s4_mul)
    s4_nz = sum(
        1 for c in range(24) for d in range(24)
        if s4_mul[s4_mul[s4_mul[c][d]][s4_inv[c]]][s4_inv[d]] != 0
    )
    s4_witness = {
        "name": "S_4",
        "order": 24,
        "k_classes": s4_rec["k_classes"],
        "comm_defect_all": s4_nz,
        "comm_defect_total_pairs": 576,
        "F_braid": 1 if s4_nz > 0 else 0,
        "F_obj_law": int(s4_rec["centerless"]),
        "F_dw_T2": 1 if int(s4_rec["dim_DW_T2_F2"]) > 0 else 0,
        "F_all_three": 1 if (s4_nz > 0 and int(s4_rec["centerless"]) == 1 and int(s4_rec["dim_DW_T2_F2"]) > 0) else 0,
    }

    # Direct 2-2 Pachner boundary loop simulation across A | B for 6 representative groups
    pachner_loop: Dict[str, object] = {}
    for name in ("Z_3", "V_4", "S_3", "D_4", "Q_8", "A_4"):
        mul = groups_map[name]
        _, inv = verify_group_axioms(mul)
        n = len(mul)
        # Precompute conjugacy class IDs
        cc_id = [-1] * n
        cid = 0
        for x in range(n):
            if cc_id[x] == -1:
                for g in range(n):
                    cc_id[mul[mul[g][x]][inv[g]]] = cid
                cid += 1

        rng = LCG(91000 + n)
        pairs_total = n * n
        vacuum_before_ok = 0
        local_cc_preserved = 0
        residual_nontriv_count = 0
        residual_exact_comm_match = 0
        local_erasure_attempts = 0
        local_erasures_succeeded = 0

        for c in range(n):
            for d in range(n):
                # 5-gon (v0, v1, v2, v3, v4) with 3 triangles:
                #   A = f1(0,1,2) U f2(0,2,3),  B = f3(0,3,4).
                #   Initialize vacuum-neutral pair (c, c^-1) inside A and hidden defect d in B:
                #     e01=1, e12=c, d02=1  => h(f1) = c
                #     e23=c^-1, d03=1      => h(f2) = c^-1
                #     e34=d, e40=1         => h(f3) = d
                g01, g12, gd02 = 0, c, 0
                g23, gd03 = inv[c], 0
                g34, g40 = d, 0
                h_A_before = mul[mul[mul[g01][g12]][g23]][inv[gd03]]
                if h_A_before == 0:
                    vacuum_before_ok += 1

                # 2-2 Pachner braid of f2 (c^-1) with f3 (d) across boundary d03:
                # Transport d across f2 -> f2' carries d, f3' carries d^-1 c^-1 d
                gd24 = mul[mul[inv[d]][g23]][g34]
                h_f3_after = mul[mul[g23][g34]][inv[gd24]]
                h_f2_after = mul[mul[gd02][gd24]][g40]
                if cc_id[h_f3_after] == cc_id[d] and cc_id[h_f2_after] == cc_id[inv[c]]:
                    local_cc_preserved += 1

                # Re-pair f1 (c) with the braided partner h_f2_after inside A:
                # Total boundary holonomy of A after recombination = c * (d^-1 c^-1 d)
                h_A_after = mul[c][h_f2_after]
                expected_comm = mul[mul[mul[c][inv[d]]][inv[c]]][d]
                if h_A_after == expected_comm:
                    residual_exact_comm_match += 1

                if h_A_after != 0:
                    residual_nontriv_count += 1
                    # Test 100 random local interior gauge transformations + interior 2-2 flips on A:
                    # Region A has boundary holonomy h_A_after = h(f1_cur) * h(f2_cur).
                    # Local vertex gauge at basepoint conjugates h_A_after -> g * h_A_after * g^-1;
                    # local interior 2-2 flip replaces (h1, h2) with (h2, h2^-1 h1 h2) keeping product = h_A_after.
                    cur_h1, cur_h2 = c, h_f2_after
                    for _ in range(100):
                        local_erasure_attempts += 1
                        # Random local 2-2 flip inside A
                        if rng.randrange(2) == 0:
                            cur_h1, cur_h2 = cur_h2, mul[mul[inv[cur_h2]][cur_h1]][cur_h2]
                        # Random local gauge g at basepoint of A
                        gg = rng.randrange(n)
                        h_tot = mul[cur_h1][cur_h2]
                        h_gauged = mul[mul[gg][h_tot]][inv[gg]]
                        if h_gauged == 0 or cc_id[h_gauged] != cc_id[h_A_after]:
                            local_erasures_succeeded += 1

        pachner_loop[name] = {
            "pairs_total": pairs_total,
            "vacuum_before_ok": vacuum_before_ok,
            "local_cc_preserved": local_cc_preserved,
            "residual_nontriv_count": residual_nontriv_count,
            "residual_exact_comm_match": residual_exact_comm_match,
            "local_erasure_attempts": local_erasure_attempts,
            "local_erasures_succeeded": local_erasures_succeeded,
        }
        print(
            f"  3A Pachner {name:4s}: vac_ok={vacuum_before_ok}/{pairs_total} "
            f"cc_ok={local_cc_preserved}/{pairs_total} nontriv={residual_nontriv_count}/{pairs_total} "
            f"erased={local_erasures_succeeded}/{local_erasure_attempts}"
        )

    return {
        "counts_23_groups": counts,
        "survivors_all_three_le_12": survivors_all_three,
        "max_abelian_comm_defect": max_abelian_comm_defect,
        "min_non_ab_comm_defect_frac": [min_non_ab_frac_num, min_non_ab_frac_den],
        "razor_23_groups": razor_rows,
        "higher_order_witness_S4": s4_witness,
        "pachner_boundary_loop_sim": pachner_loop,
    }


# ---------------------------------------------------------------------------
# Part 3B: Flat-Swap-Immune Multiset-Preserving Internal Twist (10 QHC-4 Algebras)
# ---------------------------------------------------------------------------

def build_t4_quandle_and_cocycle() -> Tuple[List[List[int]], List[List[int]]]:
    """Build T_4 conjugation quandle on the 4 3-cycles of A_4 and compute exact GF(2)
    non-trivial Carter-Saito 2-cocycle from scratch."""
    # T_4 table: 0=(123)? Standard tetrahedral quandle: a*b = 2b - a in GF(4) or explicit table:
    # row x: x * y
    t4 = [
        [0, 3, 1, 2],
        [2, 1, 3, 0],
        [3, 0, 2, 1],
        [1, 2, 0, 3],
    ]
    # Compute GF(2) 2-cocycle theta(x, y):
    #   theta(x, x) = 0,
    #   theta(x, y) + theta(x*y, z) + theta(x, z) + theta(x*z, y*z) = 0 (mod 2)
    # Use 12 off-diagonal variables (x != y)
    off = [(x, y) for x in range(4) for y in range(4) if x != y]
    idx = {p: i for i, p in enumerate(off)}

    def bit(x: int, y: int) -> int:
        return 0 if x == y else (1 << idx[(x, y)])

    eqs = []
    for x in range(4):
        for y in range(4):
            for z in range(4):
                r = bit(x, y) ^ bit(t4[x][y], z) ^ bit(x, z) ^ bit(t4[x][z], t4[y][z])
                if r:
                    eqs.append(r)
    # RREF
    basis: Dict[int, int] = {}
    for r in eqs:
        cur = r
        while cur:
            p = cur.bit_length() - 1
            if p in basis:
                cur ^= basis[p]
            else:
                basis[p] = cur
                break
    pivs = sorted(basis.keys())
    for p in pivs:
        for q in pivs:
            if q != p and ((basis[q] >> p) & 1):
                basis[q] ^= basis[p]
    piv_set = set(pivs)
    free_v = [v for v in range(12) if v not in piv_set]
    z2 = []
    for fv in free_v:
        vec = 1 << fv
        for p in pivs:
            if (basis[p] >> fv) & 1:
                vec |= 1 << p
        z2.append(vec)

    # Coboundaries: delta f_a(x, y) = f_a(x) ^ f_a(x*y)
    b2_basis: Dict[int, int] = {}
    for a in range(4):
        row = 0
        for x, y in off:
            val = (1 if x == a else 0) ^ (1 if t4[x][y] == a else 0)
            if val:
                row |= bit(x, y)
        cur = row
        while cur:
            p = cur.bit_length() - 1
            if p in b2_basis:
                cur ^= b2_basis[p]
            else:
                b2_basis[p] = cur
                break

    chosen = 0
    for vec in z2:
        cur = vec
        while cur:
            p = cur.bit_length() - 1
            if p in b2_basis:
                cur ^= b2_basis[p]
            else:
                chosen = vec
                break
        if chosen:
            break

    theta = [[0] * 4 for _ in range(4)]
    for x, y in off:
        if chosen & bit(x, y):
            theta[x][y] = 1
    return t4, theta


def build_10_qhc4_algebras() -> List[Tuple[str, int, object, int]]:
    """Return list of (name, base_n, step_fn(state, i), has_phase)."""
    t4, theta = build_t4_quandle_and_cocycle()
    r3_tbl = [[0, 2, 1], [2, 1, 0], [1, 0, 2]]
    m3_tbl = [[0, 0, 0], [2, 1, 1], [1, 2, 2]]

    def make_pair_fn(pair_map: Dict[Tuple[int, int], Tuple[int, int]]):
        def fn(st: Tuple[int, ...], i: int) -> Tuple[int, ...]:
            a, b = pair_map[(st[i], st[i + 1])]
            return st[:i] + (a, b) + st[i + 2:]
        return fn

    r3_map = {(x, y): (y, r3_tbl[x][y]) for x in range(3) for y in range(3)}
    m3r_map = {(x, y): (y, m3_tbl[x][y]) for x in range(3) for y in range(3)}
    m3l_map = {(x, y): (m3_tbl[x][y], x) for x in range(3) for y in range(3)}
    m3u_map = {(x, y): (m3_tbl[x][y], m3_tbl[x][y]) for x in range(3) for y in range(3)}
    triv3_map = {(x, y): (y, x) for x in range(3) for y in range(3)}
    cyc3_map = {(x, y): ((y + 1) % 3, (x + 2) % 3) for x in range(3) for y in range(3)}
    t4_map = {(x, y): (y, t4[x][y]) for x in range(4) for y in range(4)}
    triv4_map = {(x, y): (y, x) for x in range(4) for y in range(4)}
    z4_inv_map = {(x, y): ((y + 1) % 4, (x + 3) % 4) for x in range(4) for y in range(4)}

    def t4_coc_fn(st: Tuple[int, ...], i: int) -> Tuple[int, ...]:
        # State is (x_0, ..., x_{m-1}, phase)
        x, y = st[i], st[i + 1]
        ph = st[-1] ^ theta[x][y]
        return st[:i] + (y, t4[x][y]) + st[i + 2:-1] + (ph,)

    return [
        ("R_3", 3, make_pair_fn(r3_map), 0),
        ("M_3_star_R", 3, make_pair_fn(m3r_map), 0),
        ("M_3_star_L", 3, make_pair_fn(m3l_map), 0),
        ("M_3_star_U", 3, make_pair_fn(m3u_map), 0),
        ("Triv_3", 3, make_pair_fn(triv3_map), 0),
        ("Cyc_3", 3, make_pair_fn(cyc3_map), 0),
        ("T_4", 4, make_pair_fn(t4_map), 0),
        ("T_4_coc", 4, t4_coc_fn, 1),
        ("Triv_4", 4, make_pair_fn(triv4_map), 0),
        ("Z4_inv", 4, make_pair_fn(z4_inv_map), 0),
    ]


def run_part3b_multiset_twist() -> Dict[str, object]:
    algs = build_10_qhc4_algebras()
    out: Dict[str, object] = {}
    for name, n, fn, has_phase in algs:
        m_list = (3, 4, 5) if n == 3 else (3, 4)
        alg_res: Dict[str, object] = {}
        for m in m_list:
            # Precompute internal sigma_0 reachability on subsystem A (regs 0,1 [and phase if has_phase])
            if has_phase == 0:
                a_states = list(itertools.product(range(n), repeat=2))
                reach_a: Dict[Tuple[int, ...], Set[Tuple[int, ...]]] = {}
                for a0 in a_states:
                    vis = {a0}
                    cur = a0
                    while True:
                        nxt = fn(cur + (0,), 0)[:2]
                        if nxt in vis:
                            break
                        vis.add(nxt)
                        cur = nxt
                    reach_a[a0] = vis
                all_states = list(itertools.product(range(n), repeat=m))
            else:
                a_states = [
                    (x, y, c) for x in range(n) for y in range(n) for c in (0, 1)
                ]
                reach_a = {}
                for a0 in a_states:
                    vis = {a0}
                    cur = a0
                    while True:
                        st_nxt = fn((cur[0], cur[1], 0, cur[2]), 0)
                        nxt = (st_nxt[0], st_nxt[1], st_nxt[-1])
                        if nxt in vis:
                            break
                        vis.add(nxt)
                        cur = nxt
                    reach_a[a0] = vis
                all_states = [
                    tup + (c,) for tup in itertools.product(range(n), repeat=m) for c in (0, 1)
                ]

            def proj_a(st: Tuple[int, ...]) -> Tuple[int, ...]:
                return (st[0], st[1], st[-1]) if has_phase else st[:2]

            def base_a(st: Tuple[int, ...]) -> Tuple[int, int]:
                return (st[0], st[1])

            s1_same_ms = 0
            s1_changed = 0
            s1_unerasable = 0
            s1_base_unerasable = 0

            s12_same_ms = 0
            s12_changed = 0
            s12_unerasable = 0
            s12_base_unerasable = 0

            # Also precompute base-only sigma_0 reachability for T_4_coc comparison
            if has_phase:
                reach_base: Dict[Tuple[int, int], Set[Tuple[int, int]]] = {}
                for b0 in itertools.product(range(n), repeat=2):
                    vis_b = {b0}
                    cur_b = b0
                    while True:
                        st_nxt = fn((cur_b[0], cur_b[1], 0, 0), 0)
                        nb = (st_nxt[0], st_nxt[1])
                        if nb in vis_b:
                            break
                        vis_b.add(nb)
                        cur_b = nb
                    reach_base[b0] = vis_b

            for st in all_states:
                a0 = proj_a(st)
                b0 = base_a(st)
                ms0 = (b0[0], b0[1]) if b0[0] <= b0[1] else (b0[1], b0[0])

                st1 = fn(st, 1)
                a1 = proj_a(st1)
                b1 = base_a(st1)
                ms1 = (b1[0], b1[1]) if b1[0] <= b1[1] else (b1[1], b1[0])
                if ms1 == ms0:
                    s1_same_ms += 1
                    if a1 != a0:
                        s1_changed += 1
                        if a0 not in reach_a[a1]:
                            s1_unerasable += 1
                    if has_phase and b1 != b0 and b0 not in reach_base[b1]:
                        s1_base_unerasable += 1

                st2 = fn(st1, 1)
                a2 = proj_a(st2)
                b2 = base_a(st2)
                ms2 = (b2[0], b2[1]) if b2[0] <= b2[1] else (b2[1], b2[0])
                if ms2 == ms0:
                    s12_same_ms += 1
                    if a2 != a0:
                        s12_changed += 1
                        if a0 not in reach_a[a2]:
                            s12_unerasable += 1
                    if has_phase and b2 != b0 and b0 not in reach_base[b2]:
                        s12_base_unerasable += 1

            entry = {
                "total_states": len(all_states),
                "sigma1_same_ms": s1_same_ms,
                "sigma1_same_ms_changed": s1_changed,
                "sigma1_same_ms_unerasable": s1_unerasable,
                "sigma1_sq_same_ms": s12_same_ms,
                "sigma1_sq_same_ms_changed": s12_changed,
                "sigma1_sq_same_ms_unerasable": s12_unerasable,
            }
            if has_phase:
                entry["sigma1_base_unerasable"] = s1_base_unerasable
                entry["sigma1_sq_base_unerasable"] = s12_base_unerasable
            alg_res[str(m)] = entry

        out[name] = alg_res
        r3 = alg_res["3"]
        r4 = alg_res["4"]
        print(
            f"  3B {name:11s}: m=3 s1_uner={r3['sigma1_same_ms_unerasable']:3d} s1^2_uner={r3['sigma1_sq_same_ms_unerasable']:3d} | "
            f"m=4 s1_uner={r4['sigma1_same_ms_unerasable']:3d} s1^2_uner={r4['sigma1_sq_same_ms_unerasable']:3d}"
        )
    return out


def main() -> None:
    t0 = time.perf_counter()
    print("=== PROBE 3A: FLUX METAMORPHOSIS & 23-GROUP STRUCTURAL RAZOR ===")
    p3a = run_part3a_flux_metamorphosis()
    print(f"  23-Group Razor Counts: {p3a['counts_23_groups']}")
    print(f"  Survivors ALL THREE (|G|<=12): {p3a['survivors_all_three_le_12']} | Higher-order S_4: {p3a['higher_order_witness_S4']['F_all_three']}")

    print("=== PROBE 3B: FLAT-SWAP-IMMUNE MULTISET-PRESERVING INTERNAL TWIST ===")
    p3b = run_part3b_multiset_twist()

    elapsed_ms = int((time.perf_counter() - t0) * 1000)
    res = {
        "part_3a_flux_metamorphosis_and_razor": p3a,
        "part_3b_multiset_preserving_internal_twist": p3b,
        "total_elapsed_ms": elapsed_ms,
    }
    OUT_PATH.write_text(json.dumps(res, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"ELAPSED_MS: {elapsed_ms}")


if __name__ == "__main__":
    main()
