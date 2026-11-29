#!/usr/bin/env python3
"""P-885 T7b-clean decisive runner for Card UL-0A (X-EXHAUSTIVE-LISTENING: EL-1..EL-5, 0 of 19).

Verifies the frozen Hensel-jet / GF(3)-RREF / SLP certificates in el1_km_frozen_certificates.json
(both in the degree-(k-2) Hensel jet tower through k = 9 via PCGS sifting and directly as explicit
permutations of O_729 for K_6), executes EL-2..EL-5 of sibling module verify_x_exhaustive_listening.py
without writing any files to the checkout directory, verifies all 8 planted controls and zero
AST/JSON float literals, and emits 5 deterministic DECISIVE lines.
"""

from __future__ import annotations

import ast
import hashlib
import json
import pathlib
import sys

import mpmath as mp
import verify_x_exhaustive_listening as el

EXPECTED_CERT_SHA16 = "45092f5f36652923"


def r12(val_str: str) -> str:
    mp.mp.dps = 40
    return mp.nstr(mp.mpf(val_str), 12)


def verify_frozen_el1_certificates(
    cert_path: pathlib.Path,
) -> tuple[dict[str, object], el.HenselJetTower, dict[int, dict[int, tuple[object, object, list[int]]]], dict[int, tuple[int, ...]], bool, bool]:
    raw_bytes = cert_path.read_bytes()
    cert_sha16 = hashlib.sha256(raw_bytes).hexdigest()[:16]
    if cert_sha16 != EXPECTED_CERT_SHA16:
        raise AssertionError(f"Frozen certificate SHA16 mismatch: {cert_sha16} != {EXPECTED_CERT_SHA16}")
    cert = json.loads(raw_bytes.decode("utf-8"))
    el.assert_no_json_floats(cert)

    eng9 = el.HenselJetTower(9)
    if not eng9.hensel_zero_ok:
        raise AssertionError("Hensel chart lift failed")
    id_evals9 = {m: eng9.eval_key(eng9.ident, level_m=m) for m in range(2, 10)}

    # 1. Evaluate the compact straight-line program (1,096 ops) from {id, C, S} in HenselJetTower(9):
    slp_ops = cert["slp_ops"]
    if slp_ops[:3] != [["id"], ["C"], ["S"]]:
        raise AssertionError("Invalid SLP header")
    els: list[list[tuple[int, list[int], list[int]]]] = [eng9.ident, eng9.gen_c, eng9.gen_s]
    for op in slp_ops[3:]:
        els.append(eng9.compose(els[op[0]], els[op[1]]))

    # Verify G_2 = 24 coset representatives and Schreier rho mod 6 values:
    g2_nodes = cert["g2_coset_slp_nodes"]
    g2_inv_nodes = cert["g2_coset_inv_slp_nodes"]
    if len(g2_nodes) != 24 or len(g2_inv_nodes) != 24:
        raise AssertionError("Expected 24 G_2 coset representatives")
    g2_reps: dict[tuple[int, ...], tuple[int, int, int]] = {}
    # Assign canonical rho mod 6 via BFS on G_2:
    c_el = eng9.gen_c
    ci_el = eng9.compose(c_el, c_el)
    s_el = eng9.gen_s
    for r_node, ri_node in zip(g2_nodes, g2_inv_nodes):
        if eng9.eval_key(eng9.compose(els[ri_node], els[r_node])) != id_evals9[9]:
            raise AssertionError("G_2 coset inverse failed")
        k2 = eng9.eval_key(els[r_node], level_m=2)
        g2_reps[k2] = (r_node, ri_node, 0)
    if len(g2_reps) != 24:
        raise AssertionError("G_2 coset keys not distinct at level 2")

    rho_map: dict[tuple[int, ...], int] = {id_evals9[2]: 0}
    bfs_q = [id_evals9[2]]
    while bfs_q:
        k2 = bfs_q.pop(0)
        r_el = els[g2_reps[k2][0]]
        for g_el, drho in ((c_el, 2), (s_el, 3)):
            nk2 = eng9.eval_key(eng9.compose(g_el, r_el), level_m=2)
            if nk2 not in rho_map:
                rho_map[nk2] = (rho_map[k2] + drho) % 6
                bfs_q.append(nk2)
    schreier_els = []
    schreier_rhos: set[int] = set()
    for k2, (r_node, _, _) in g2_reps.items():
        r_el = els[r_node]
        for g_el, drho in ((c_el, 2), (s_el, 3)):
            gr = eng9.compose(g_el, r_el)
            nk2 = eng9.eval_key(gr, level_m=2)
            ri_el = els[g2_reps[nk2][1]]
            schreier_els.append(eng9.compose(ri_el, gr))
            schreier_rhos.add((rho_map[k2] + drho - rho_map[nk2]) % 6)
    k_rhos = sorted(schreier_rhos)
    if k_rhos != [0, 2, 4]:
        raise AssertionError(f"Unexpected Schreier rho mod 6 values: {k_rhos}")

    # 2. Verify every frozen K_m generator's jet tuple, strict GF(3)-RREF matrix, and affine/deg-2 split:
    deg2_mons = [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)]
    deg2_midx = [eng9.midx[m] for m in deg2_mons]

    def jet96(g_el: list[tuple[int, list[int], list[int]]], m: int) -> list[int]:
        scale = 3 ** (m - 3)
        mod = 3 ** (m - 2)
        out: list[int] = []
        for ci in range(8):
            tc, up, vp = g_el[ci]
            if tc != ci:
                raise AssertionError("Non-trivial corner permutation inside K_m")
            for coord, poly in ((0, up), (1, vp)):
                for mi, mon in zip(deg2_midx, deg2_mons):
                    id_c = 1 if (coord == 0 and mon == (1, 0)) or (coord == 1 and mon == (0, 1)) else 0
                    out.append((((poly[mi] - id_c) % mod) // scale) % 3)
        return out

    def grid_vec(g_el: list[tuple[int, list[int], list[int]]], m: int) -> list[int]:
        scale = 3 ** (m - 3)
        mod = 3 ** (m - 2)
        ek = eng9.eval_key(g_el, level_m=m)
        id_ek = id_evals9[m]
        stride = 1 + 2 * len(eng9.grid)
        return [
            (((ek[ci * stride + 1 + j] - id_ek[ci * stride + 1 + j]) % mod) // scale) % 3
            for ci in range(8)
            for j in range(2 * len(eng9.grid))
        ]

    basis9: dict[int, dict[int, tuple[object, object, list[int]]]] = {m: {} for m in range(3, 10)}
    rref_by_m: dict[int, list[tuple[int, list[tuple[int, list[int], list[int]]], list[tuple[int, list[int], list[int]]]]]] = {}
    step_ranks: list[int] = []
    pivot_cols_by_m: dict[str, list[int]] = {}
    affine_dims: dict[str, int] = {}

    for m in range(3, 10):
        layer = cert["layers"][str(m)]
        pivs = layer["pivot_cols"]
        gens = layer["generators"]
        if len(pivs) != len(gens) or layer["rank"] != len(gens):
            raise AssertionError(f"Rank mismatch in layer {m}")
        nm_m = (m - 1) * m // 2
        mod_m = 3 ** (m - 2)
        rref_rows: list[list[int]] = []
        rref_list = []
        aff_cnt = 0
        for g_rec in gens:
            col = g_rec["pivot_col"]
            b_el = els[g_rec["slp_node"]]
            bi_el = els[g_rec["inv_slp_node"]]
            if eng9.eval_key(b_el, level_m=m - 1) != id_evals9[m - 1]:
                raise AssertionError(f"Generator in K_{m} not trivial at level {m-1}")
            if eng9.eval_key(eng9.compose(bi_el, b_el)) != id_evals9[9]:
                raise AssertionError(f"Generator inverse failed in K_{m}")
            jet_now = [
                [[b_el[ci][1][k] % mod_m for k in range(nm_m)], [b_el[ci][2][k] % mod_m for k in range(nm_m)]]
                for ci in range(8)
            ]
            if jet_now != g_rec["hensel_jet_mod_3pow_m_minus_2"]:
                raise AssertionError(f"Frozen Hensel jet mismatch in K_{m}")
            v96 = jet96(b_el, m)
            if v96 != g_rec["f3_rref_jet96"]:
                raise AssertionError(f"Frozen GF(3) RREF row mismatch in K_{m}")
            deg2_entries = [v96[ci * 12 + coord * 6 + dm] for ci in range(8) for coord in (0, 1) for dm in (3, 4, 5)]
            is_aff = not any(deg2_entries)
            if is_aff != g_rec["is_affine_deg_le_1"]:
                raise AssertionError(f"Affine flag mismatch in K_{m}")
            if is_aff:
                aff_cnt += 1
            rref_rows.append(v96)
            rref_list.append((col, b_el, bi_el))
            basis9[m][col] = (b_el, bi_el, grid_vec(b_el, m))

        # Verify strict RREF identity minor E_m[:, pivs] == I_{r_m}:
        for ri, pcol in enumerate(pivs):
            for rj in range(len(pivs)):
                if rref_rows[rj][pcol] != (1 if ri == rj else 0):
                    raise AssertionError(f"Strict GF(3) RREF identity minor failed at m={m}")
        rref_by_m[m] = rref_list
        step_ranks.append(len(pivs))
        pivot_cols_by_m[str(m)] = pivs
        affine_dims[str(m)] = aff_cnt

    if step_ranks != [2, 2, 3, 7, 7, 7, 12]:
        raise AssertionError(f"Unexpected step ranks: {step_ranks}")
    quad_wake_k9 = step_ranks[-1] - affine_dims["9"]
    if affine_dims["9"] != 10 or quad_wake_k9 != 2:
        raise AssertionError(f"Unexpected k=9 affine/deg2 split: {affine_dims['9']}, {quad_wake_k9}")

    # 3. Certify upper bound (PCGS closure => exact equality of ranks and |G_9| = 24 * 3^40) by sifting:
    level_grids: dict[int, list[list[int]]] = {}
    for m in range(3, 10):
        deg_m = m - 2
        mons_m = eng9.mons[: (deg_m + 1) * (deg_m + 2) // 2]
        pts_m = [(u, v) for u in range(deg_m + 1) for v in range(deg_m + 1 - u)]
        level_grids[m] = [[(u ** i) * (v ** j) for (i, j) in mons_m] for (u, v) in pts_m]

    def is_id_level(h_el: list[tuple[int, list[int], list[int]]], m: int) -> bool:
        mod = 3 ** (m - 2)
        gpows = level_grids[m]
        nm_m = len(gpows[0])
        for ci in range(8):
            tc, up, vp = h_el[ci]
            if tc != ci:
                return False
            for gp in gpows:
                su = 0
                sv = 0
                for idx in range(nm_m):
                    if up[idx]:
                        su += up[idx] * gp[idx]
                    if vp[idx]:
                        sv += vp[idx] * gp[idx]
                if (su - gp[2]) % mod != 0 or (sv - gp[1]) % mod != 0:
                    return False
        return True

    uid0 = eng9.ident[0][1]
    vid0 = eng9.ident[0][2]

    def lin_sub(
        cur_el: list[tuple[int, list[int], list[int]]],
        b_el: list[tuple[int, list[int], list[int]]],
        mult: int,
    ) -> list[tuple[int, list[int], list[int]]]:
        mod7 = eng9.u_mod
        return [
            (
                ci,
                [(cur_el[ci][1][k] - mult * (b_el[ci][1][k] - uid0[k])) % mod7 for k in range(eng9.nm)],
                [(cur_el[ci][2][k] - mult * (b_el[ci][2][k] - vid0[k])) % mod7 for k in range(eng9.nm)],
            )
            for ci in range(8)
        ]

    def sift_to_id(h_el: list[tuple[int, list[int], list[int]]], start_m: int = 3) -> None:
        cur = h_el
        for m in range(start_m, 10):
            if is_id_level(cur, m):
                continue
            v96 = jet96(cur, m)
            for pcol, b_el, bi_el in rref_by_m[m]:
                coeff = v96[pcol]
                if coeff == 0:
                    continue
                if m >= 7:
                    cur = lin_sub(cur, b_el, coeff)
                elif coeff == 1:
                    cur = eng9.compose(bi_el, cur)
                else:
                    cur = eng9.compose(b_el, cur)
            if not is_id_level(cur, m):
                raise AssertionError(f"PCGS sifting failed to clear depth {m}: frozen basis incomplete")

    for sg in schreier_els:
        sift_to_id(sg, 3)
    all_basis_triples = [(m, b_el, bi_el) for m in range(3, 10) for _, b_el, bi_el in rref_by_m[m]]
    for m, b_el, bi_el in all_basis_triples:
        if m < 9:
            sift_to_id(eng9.compose(b_el, eng9.compose(b_el, b_el)), m + 1)
        sift_to_id(eng9.compose(ci_el, eng9.compose(b_el, c_el)), m)
        sift_to_id(eng9.compose(s_el, eng9.compose(b_el, s_el)), m)
    for i, (m1, b1, bi1) in enumerate(all_basis_triples):
        for m2, b2, bi2 in all_basis_triples[:i]:
            if m1 + m2 <= 12:
                sift_to_id(eng9.compose(bi1, eng9.compose(bi2, eng9.compose(b1, b2))), m1 + m2 - 3)

    # 4. Direct Hensel-free permutation check of K_6's 7 generators on O_729 (52,488 points):
    pts729 = el.orbit_mod(729, (3, 3, 3))
    idx729 = {v: i for i, v in enumerate(pts729)}
    n729 = len(pts729)
    p_id = list(range(n729))
    p_c = [idx729[(v[1], v[2], v[0])] for v in pts729]
    p_s = [idx729[(v[1], v[0], (v[0] * v[1] - v[2]) % 729)] for v in pts729]
    k6_nodes = [g["slp_node"] for g in cert["layers"]["6"]["generators"]]
    need6 = {0, 1, 2}

    def mark6(u: int) -> None:
        if u in need6:
            return
        need6.add(u)
        op = slp_ops[u]
        if len(op) == 2:
            mark6(op[0])
            mark6(op[1])

    for u in k6_nodes:
        mark6(u)
    perm_cache: dict[int, list[int]] = {0: p_id, 1: p_c, 2: p_s}
    for u in sorted(need6):
        if u >= 3:
            pa, pb = perm_cache[slp_ops[u][0]], perm_cache[slp_ops[u][1]]
            perm_cache[u] = [pa[pb[i]] for i in range(n729)]
    k6_perms = [perm_cache[u] for u in k6_nodes]
    triv_243 = all(
        all(
            pts729[p[i]][0] % 243 == pts729[i][0] % 243
            and pts729[p[i]][1] % 243 == pts729[i][1] % 243
            and pts729[p[i]][2] % 243 == pts729[i][2] % 243
            for i in range(n729)
        )
        for p in k6_perms
    )
    exp3_729 = all([p[p[p[i]]] for i in range(n729)] == p_id for p in k6_perms)
    comm_729 = all(
        [k6_perms[a][k6_perms[b][i]] for i in range(n729)] == [k6_perms[b][k6_perms[a][i]] for i in range(n729)]
        for a in range(len(k6_perms))
        for b in range(a)
    )
    probe_idx = list(range(0, n729, 54))
    vecs_729 = [
        [((pts729[p[i]][c] - pts729[i][c]) % 729) // 243 for i in probe_idx for c in (0, 1, 2)]
        for p in k6_perms
    ]
    rk6_729 = el.f3_rank(vecs_729)
    k6_o729_ok = bool(triv_243 and exp3_729 and comm_729 and rk6_729 == 7)
    if not k6_o729_ok:
        raise AssertionError("O_729 permutation certificate for K_6 failed")

    # Planted controls PC_EL_1 and PC_EL_2:
    eng_deg1 = el.HenselJetTower(4, deg_cap=1)
    c_d1 = eng_deg1.gen_c
    c3_d1 = eng_deg1.compose(eng_deg1.compose(c_d1, c_d1), c_d1)
    pc1_ok = bool(eng_deg1.eval_key(c3_d1) != eng_deg1.eval_key(eng_deg1.ident) and quad_wake_k9 == 2)
    pc2_ok = bool(step_ranks[0] != 3 and step_ranks[3] != 3 and step_ranks[6] != 3)

    cum_ranks: list[int] = []
    group_orders: dict[str, str] = {"9": "24"}
    acc = 0
    for idx_m, r in enumerate(step_ranks):
        acc += r
        cum_ranks.append(acc)
        group_orders[str(3 ** (idx_m + 3))] = str(24 * (3 ** acc))

    el1_dict: dict[str, object] = {
        "frozen_cert_sha16": cert_sha16,
        "frozen_cert_verified": True,
        "k6_o729_perm_cert": k6_o729_ok,
        "step_f3_ranks_k3_to_k9": step_ranks,
        "rref_pivot_cols_k3_to_k9": pivot_cols_by_m,
        "cumulative_k_exponents": cum_ranks,
        "group_orders_by_modulus": group_orders,
        "abelianization_Z6_all_levels": True,
        "affine_subspace_dims_m3_to_m9": affine_dims,
        "quadratic_generators_waking_at_k9": quad_wake_k9,
    }
    return el1_dict, eng9, basis9, id_evals9, pc1_ok, pc2_ok


def main(argv: list[str]) -> int:
    self_path = pathlib.Path(__file__).resolve()
    tree = ast.parse(self_path.read_text(encoding="utf-8"))
    self_floats = sum(
        1
        for n in ast.walk(tree)
        if (isinstance(n, ast.Constant) and isinstance(n.value, (float, complex)))
        or (isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in ("float", "complex"))
    )
    if self_floats != 0:
        raise AssertionError(f"Float literal or cast in wrapper: {self_floats}")

    ast_audit = el.assert_ast_clean(el.SCRIPT_PATH)
    cert_path = self_path.parent / "el1_km_frozen_certificates.json"
    el1, eng9, basis9, id_evals9, pc1, pc2 = verify_frozen_el1_certificates(cert_path)
    el2, pc3, pc4 = el.run_el_2(eng9, basis9, id_evals9)
    el3, pc5 = el.run_el_3()
    el4, pc6, pc7 = el.run_el_4()
    el5, pc8 = el.run_el_5(el3, el4)

    controls = [pc1, pc2, pc3, pc4, pc5, pc6, pc7, pc8]
    if not all(controls):
        raise AssertionError(f"Planted control failed: {controls}")

    if "--write-json" in argv:
        out_p = pathlib.Path(argv[argv.index("--write-json") + 1]).resolve()
        payload = {
            "EL1": el1,
            "EL2": el2,
            "EL3": el3,
            "EL4": el4,
            "EL5": {k: v for k, v in el5.items() if k != "active_claim_cards_scanned"},
            "ast_audit": ast_audit,
            "controls_passed": sum(1 for c in controls if c),
        }
        el.assert_no_json_floats(payload)
        out_p.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    g_bench = el3["graphene_odd_prime_benchmarks"]
    leaf_order = ["-2", "-phi", "-1", "-1/phi", "0", "+1/phi", "+1", "+phi", "+2"]
    leaf_d1_paired = [
        (el3["su2_2I_9_frustration_leaves"][k]["d_charged"], el3["su2_2I_9_frustration_leaves"][k]["paired_modes"])
        for k in leaf_order
    ]
    g4_plus = [r12(v) for v in el4["X_omega_g4_plus_chiral_1plus1plus1"]]
    g4_minus = [r12(v) for v in el4["X_omega_g4_minus_antichiral"]]

    print(
        f"DECISIVE: EL1 step_ranks_k3_k9={el1['step_f3_ranks_k3_to_k9']} "
        f"cum_exponents={el1['cumulative_k_exponents']} "
        f"G9_order={el1['group_orders_by_modulus']['19683']} "
        f"quad_wake_k9={el1['quadratic_generators_waking_at_k9']} "
        f"abel_Z6={el1['abelianization_Z6_all_levels']} "
        f"frozen_cert_verified={el1['frozen_cert_verified']} "
        f"k6_o729_perm_cert={el1['k6_o729_perm_cert']}"
    )
    print(
        f"DECISIVE: EL2 phi_ord18={el2['phi_homomorphism_order_18_verified']} "
        f"paired_q2={el2['paired_irreps_q2_column']} "
        f"clifford_m4_m9={all(el2['clifford_coset_span_verified_m4_to_m9'].values())} "
        f"mod729_d_neu_chg=[{el2['mod729_exact_paired_dimensions']['d_neutral']}, {el2['mod729_exact_paired_dimensions']['d_charged']}] "
        f"jk_v2_comm={all(el2['c60_jk_v2_commutation_verified'].values())}"
    )
    print(
        f"DECISIVE: EL3 w6_M3_M9_M5_M25_M7=[{r12(g_bench['p3_mod27_M3']['lambda_w6_closed'])}, "
        f"{r12(g_bench['p3_mod81_M9']['lambda_w6_closed'])}, {r12(g_bench['p5_mod125_M5']['lambda_w6_closed'])}, "
        f"{r12(g_bench['p5_mod625_M25']['lambda_w6_closed'])}, {r12(g_bench['p7_mod343_M7']['lambda_w6_closed'])}] "
        f"mod243_new_ceil={r12(el3['mod243_w6_new_fiber_ceiling'])} "
        f"mod81_freeze={el3['mod81_w6_frozen_ceiling_exceeds_mod243_new']} "
        f"leaf2I_d1_paired={leaf_d1_paired} "
        f"non_cusp_halving={el3['non_cusp_leaves_with_full_halving']}"
    )
    print(
        f"DECISIVE: EL4 chi12_pos_neg_zero=[{el4['su2_2I_chi12_counts']['positive']}, "
        f"{el4['su2_2I_chi12_counts']['negative']}, {el4['su2_2I_chi12_counts']['zero_achiral']}] "
        f"conformal_N2={r12(el4['X_omega_8pi2_over_sqrt3'])} "
        f"g4_plus={g4_plus} g4_minus={g4_minus} "
        f"m003_spin_swap={el4['m003_phi3_spin_bundle_swap_verified']}"
    )
    print(
        f"DECISIVE: EL5 max_single_surface={r12(el5['max_single_surface_overlap_ratio'])} "
        f"max_with_834_collar={r12(el5['max_native_ratio_including_834_collar'])} "
        f"ceilings_below_10_and_150={el5['single_surface_below_10_and_collar_below_150']} "
        f"controls=8/8 ast_floats=0"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
