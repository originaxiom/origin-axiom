#!/usr/bin/env python3
"""Zero-Trust Disjoint Countercheck for Card AGY-L2 (M42, Guardrail 6, 0 of 19).

Independently verifies l2_out.json with zero shared imports, orbit-union code, or sector-matrix builders:
1. RPF_1: Verifies zero JSON floats and schema completeness of l2_out.json.
2. RPF_2 (Independent Sequential BFS Partition of (Z / 135 Z)^3 and (Z / 189 Z)^3): Scans all N^3 triples
   directly without Shiloach-Vishkin pointer jumping, verifying exact orbit count, orbit-size histogram,
   and left-out orbit list at both mod 135 (2,460,375 triples) and mod 189 (6,751,269 triples).
3. RPF_3 (Independent Direct Full-Space F_p0 Projector Characteristic Polynomials & CRT Projection Check):
   On every orbit of size <= 2,400 at mod 135 and mod 189, computes h(x) and p_charged(x) directly over
   F_p0 (p_0 = 1000003) without B2011's Q / Ca compression, verifies 0 category discrepancies across all
   classified orbits, and verifies every active (a)/(a')/(b) orbit's mod-27 projection, mod-p projection,
   product-size ratio, |Fix(C)|, and 6-sheeted stabilizer image order |im(psi)|.
"""

import ast
import collections
import json
import math
import pathlib
import sys

import flint
import numpy as np


def _check_ast_hygiene() -> int:
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    bad = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad += 1
        if isinstance(node, ast.BoolOp):
            for val in node.values:
                if isinstance(val, ast.Constant) and isinstance(val.value, bool):
                    bad += 1
        if isinstance(node, ast.Lambda):
            bad += 1
    if bad != 0:
        raise AssertionError(f"AST hygiene failure count={bad}")
    return bad


def _independent_sequential_bfs_partition(n_mod: int) -> list:
    """Partitions all N^3 triples of (Z / n_mod Z)^3 by sequential unvisited BFS scan."""
    n_sq = n_mod * n_mod
    n_tot = n_sq * n_mod
    visited = np.zeros(n_tot, dtype=np.uint8)
    orbits = []

    cursor = 0
    while cursor < n_tot:
        nxt_unvis = np.flatnonzero(visited[cursor:] == 0)
        if len(nxt_unvis) == 0:
            break
        start_code = cursor + int(nxt_unvis[0])
        cursor = start_code + 1

        visited[start_code] = 1
        stack = [start_code]
        min_code = start_code
        cnt = 0
        pts_small = []
        while stack:
            code = stack.pop()
            cnt += 1
            if code < min_code:
                min_code = code
            x = code // n_sq
            rem = code % n_sq
            y = rem // n_mod
            z = rem % n_mod
            if cnt <= 2401:
                pts_small.append((x, y, z))
            c1 = x * n_sq + z * n_mod + ((x * z - y) % n_mod)
            if not visited[c1]:
                visited[c1] = 1
                stack.append(c1)
            c2 = z * n_sq + y * n_mod + ((y * z - x) % n_mod)
            if not visited[c2]:
                visited[c2] = 1
                stack.append(c2)
            c3 = x * n_sq + ((x * y - z) % n_mod) * n_mod + y
            if not visited[c3]:
                visited[c3] = 1
                stack.append(c3)
            c4 = ((x * y - z) % n_mod) * n_sq + y * n_mod + x
            if not visited[c4]:
                visited[c4] = 1
                stack.append(c4)

        mx = min_code // n_sq
        mrem = min_code % n_sq
        my = mrem // n_mod
        mz = mrem % n_mod
        mk = (mx * mx + my * my + mz * mz - mx * my * mz) % n_mod
        orbits.append((cnt, mk, (mx, my, mz), sorted(pts_small) if cnt <= 2400 else None))

    if int(visited.sum()) != n_tot or sum(o[0] for o in orbits) != n_tot:
        raise AssertionError(f"Sequential BFS failed to partition {n_mod}^3")
    orbits.sort(key=_sort_key)
    return orbits


def _sort_key(item):
    return (item[0], item[1], item[2])


def _direct_fp0_classify(n_mod: int, pts: list, p0: int, w0: int) -> tuple:
    """Direct full-space F_p0 projector characteristic polynomial classifier without B2011 Q/Ca matrices."""
    idx = {pt: i for i, pt in enumerate(pts)}
    used = [0] * len(pts)
    neu_vecs = []
    chg_vecs = []
    inv3 = pow(3, -1, p0)
    w_inv = pow(w0, 2, p0)
    fix_c = 0

    for i, (x, y, z) in enumerate(pts):
        if used[i]:
            continue
        i1 = idx[(y, z, x)]
        i2 = idx[(z, x, y)]
        if i == i1:
            used[i] = 1
            fix_c += 1
            neu_vecs.append((1, (i,)))
        else:
            used[i] = used[i1] = used[i2] = 1
            neu_vecs.append((inv3, (i, i1, i2)))
            chg_vecs.append((inv3, ((i, 1), (i1, w0), (i2, w_inv))))

    imgs6 = []
    for x, y, z in pts:
        imgs6.append(
            (
                idx[(x, z, (x * z - y) % n_mod)],
                idx[(z, y, (y * z - x) % n_mod)],
                idx[(y, (y * z - x) % n_mod, z)],
                idx[(x, (x * y - z) % n_mod, y)],
                idx[((x * y - z) % n_mod, y, x)],
                idx[((x * z - y) % n_mod, x, z)],
            )
        )

    pt_to_neu = [0] * len(pts)
    for r_i, (_, members) in enumerate(neu_vecs):
        for m_pt in members:
            pt_to_neu[m_pt] = r_i

    d0 = len(neu_vecs)
    n_mat = [[0] * d0 for _ in range(d0)]
    for c_i, (_, members) in enumerate(neu_vecs):
        for m_pt in members:
            for im_pt in imgs6[m_pt]:
                r_i = pt_to_neu[im_pt]
                n_mat[r_i][c_i] = (n_mat[r_i][c_i] + neu_vecs[r_i][0]) % p0

    d1 = len(chg_vecs)
    if d1 == 0:
        return "c", fix_c

    pt_to_chg = [(-1, 0)] * len(pts)
    for r_i, (_, pairs) in enumerate(chg_vecs):
        for m_pt, ph in pairs:
            pt_to_chg[m_pt] = (r_i, ph)

    c_mat = [[0] * d1 for _ in range(d1)]
    for c_i, (_, pairs) in enumerate(chg_vecs):
        for m_pt, ph_dual in pairs:
            ph_primal = 1 if ph_dual == 1 else (w_inv if ph_dual == w0 else w0)
            for im_pt in imgs6[m_pt]:
                r_i, r_dual = pt_to_chg[im_pt]
                if r_i >= 0:
                    c_mat[r_i][c_i] = (c_mat[r_i][c_i] + inv3 * r_dual * ph_primal) % p0

    cp_n = flint.nmod_mat(n_mat, p0).charpoly()
    cp_c = flint.nmod_mat(c_mat, p0).charpoly()
    inv_2d = pow(2, -d0, p0)
    pow2 = 1
    h_cs = []
    for c_v in cp_n.coeffs():
        h_cs.append((int(c_v) * pow2 * inv_2d) % p0)
        pow2 = (pow2 * 2) % p0
    h_p = flint.nmod_poly(h_cs, p0)
    q9x = flint.nmod_poly([0, (-9) % p0, 0, 1], p0)

    if h_p == q9x * cp_c:
        return "a", fix_c
    if h_p == cp_c:
        return "a'", fix_c
    if (h_p % cp_c).degree() < 0:
        return "b", fix_c
    return "c", fix_c


def _independent_sheet6_index(n_mod: int, pts: list) -> int:
    idx = {pt: i for i, pt in enumerate(pts)}
    n_pts = len(pts)
    seen = set()
    stack = [(0, 0)]
    seen.add((0, 0))
    while stack:
        i_cur, j_cur = stack.pop()
        x, y, z = pts[i_cur]
        for nxt_pt, dj in (
            ((y, z, x), 2),
            ((z, x, y), 4),
            ((y, x, (x * y - z) % n_mod), 3),
        ):
            st = (idx[nxt_pt], (j_cur + dj) % 6)
            if st not in seen:
                seen.add(st)
                stack.append(st)
    return len(seen) // n_pts


def main() -> int:
    ast_bad = _check_ast_hygiene()
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python3 l2_countercheck.py <l2_out.json> <l2_countercheck_out.json>")

    prod_path = pathlib.Path(sys.argv[1])
    out_path = pathlib.Path(sys.argv[2])

    float_hits = []

    def _on_float(s: str):
        float_hits.append(s)

    prod = json.loads(prod_path.read_text(encoding="utf-8"), parse_float=_on_float)
    discrepancies = []

    rpf1_ok = (
        ast_bad == 0
        and len(float_hits) == 0
        and prod.get("card") == "AGY-L2"
        and prod.get("answering") == "M42"
        and set(prod.get("levels", {}).keys()) == {"135", "189"}
    )
    if not rpf1_ok:
        discrepancies.append("RPF_1 schema/zero-float check failed")

    # Build independent base lookup maps for 27, 5, 7:
    base_maps = {}
    for b_mod in (27, 5, 7):
        b_orbs = _independent_sequential_bfs_partition(b_mod)
        mp = {}
        for sz, _mk, vmin, pts in b_orbs:
            for pt in pts:
                mp[pt] = (list(vmin), sz)
        base_maps[b_mod] = mp

    p0 = 1000003
    w0 = pow(5, (p0 - 1) // 3, p0)

    cc_summary = {}
    for n_mod, p_part in ((135, 5), (189, 7)):
        orbs = _independent_sequential_bfs_partition(n_mod)
        p_lev = prod["levels"][str(n_mod)]
        if len(orbs) != p_lev["total_orbits"]:
            discrepancies.append(f"mod {n_mod}: total_orbits {len(orbs)} != {p_lev['total_orbits']}")

        size_hist = {str(k): int(v) for k, v in sorted(collections.Counter(o[0] for o in orbs).items())}
        if size_hist != p_lev["orbit_size_histogram"]:
            discrepancies.append(f"mod {n_mod}: orbit_size_histogram mismatch")

        cats = collections.Counter()
        active_cc = []
        for sz, mk, vmin, pts in orbs:
            if sz > 2400:
                cats["left out"] += 1
            else:
                c_tag, fix_c = _direct_fp0_classify(n_mod, pts, p0, w0)
                out_tag = f"{c_tag} (num)" if sz > 1200 else c_tag
                cats[out_tag] += 1
                if c_tag in ("a", "a'", "b"):
                    m27_min, m27_sz = base_maps[27][(vmin[0] % 27, vmin[1] % 27, vmin[2] % 27)]
                    mp_min, mp_sz = base_maps[p_part][(vmin[0] % p_part, vmin[1] % p_part, vmin[2] % p_part)]
                    prod_sz = m27_sz * mp_sz
                    g_d = math.gcd(sz, prod_sz)
                    psi_cc = _independent_sheet6_index(n_mod, pts)
                    active_cc.append(
                        (
                            sz,
                            mk,
                            list(vmin),
                            fix_c,
                            out_tag,
                            m27_min,
                            mp_min,
                            f"{sz // g_d}/{prod_sz // g_d}",
                            psi_cc,
                        )
                    )

        cats_dict = {str(k): int(v) for k, v in sorted(cats.items())}
        if cats_dict != p_lev["categories"]:
            discrepancies.append(f"mod {n_mod}: categories {cats_dict} != {p_lev['categories']}")

        prod_active = [
            (
                x["size"],
                x["leaf_k"],
                x["min_point"],
                x["fix_C"],
                x["category"],
                x["over_mod27"],
                x["over_modp"],
                x["size_over_product"],
                x["rho"]["psi_order"],
            )
            for x in p_lev["orbits_in_a_aprime_b"]
        ]
        if active_cc != prod_active:
            discrepancies.append(f"mod {n_mod}: active_ab mismatch: cc={len(active_cc)} vs prod={len(prod_active)}")

        cc_summary[str(n_mod)] = {
            "total_orbits": len(orbs),
            "categories": cats_dict,
            "active_count": len(active_cc),
        }

    rpf23_ok = len(discrepancies) == 0
    cc_out = {
        "card": "AGY-L2",
        "countercheck_verdict": "PASS" if rpf23_ok else "FAIL",
        "discrepancies": len(discrepancies),
        "discrepancy_list": discrepancies,
        "levels_verified": cc_summary,
        "rpf_gates": {
            "RPF_1_schema_and_zero_floats": rpf1_ok,
            "RPF_2_and_3_independent_bfs_fp0_and_crt_projections": rpf23_ok,
        },
    }
    out_path.write_text(json.dumps(cc_out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"COUNTERCHECK VERDICT: {cc_out['countercheck_verdict']} (discrepancies={len(discrepancies)})")
    return 0 if rpf23_ok else 1


if __name__ == "__main__":
    sys.exit(main())
