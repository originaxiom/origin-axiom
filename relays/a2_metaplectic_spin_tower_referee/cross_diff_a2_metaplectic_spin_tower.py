#!/usr/bin/env python3
"""Field-by-field Cold-Room cross-diff between Producer JSON and blind Referee JSON.

Zero AST float/complex literals; zero JSON float literals.
Never imports or reads Producer source scripts.
"""

import ast
import hashlib
import json
import os
import sys
from fractions import Fraction


def verify_zero_ast_floats(filepath):
    with open(filepath, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=filepath)
    bad = [
        (getattr(n, "lineno", -1), repr(n.value))
        for n in ast.walk(tree)
        if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex))
    ]
    return len(bad) == 0, bad


def find_json_floats(obj, path="$"):
    bad = []
    if isinstance(obj, float):
        bad.append(path)
    elif isinstance(obj, dict):
        for k, v in obj.items():
            bad.extend(find_json_floats(v, f"{path}.{k}"))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            bad.extend(find_json_floats(v, f"{path}[{i}]"))
    return bad


def sha256_file(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def newton_girard_2_moments_deg4(poly_lo_hi):
    e4, ne3, e2, ne1, lead = poly_lo_hi
    if lead != 1:
        raise ValueError("Polynomial must be monic")
    e1 = -ne1
    e3 = -ne3
    p = [4, e1]
    p.append(e1 * p[1] - 2 * e2)
    p.append(e1 * p[2] - e2 * p[1] + 3 * e3)
    p.append(e1 * p[3] - e2 * p[2] + e3 * p[1] - 4 * e4)
    p.append(e1 * p[4] - e2 * p[3] + e3 * p[2] - e4 * p[1])
    return [2 * x for x in p]


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    repo_root = os.path.abspath(os.path.join(here, "..", ".."))
    prod_path = os.path.join(
        repo_root,
        "relays",
        "a2_metaplectic_spin_tower",
        "a2_metaplectic_spin_tower_results.json",
    )
    ref_path = os.path.join(here, "referee_blind_results.json")
    out_path = os.path.join(here, "referee_cross_diff.json")

    ast_ok, ast_bad = verify_zero_ast_floats(os.path.abspath(__file__))
    if not ast_ok:
        raise RuntimeError(f"AST float/complex literals found: {ast_bad}")

    with open(prod_path, "r", encoding="utf-8") as fh:
        prod = json.load(fh)
    with open(ref_path, "r", encoding="utf-8") as fh:
        ref = json.load(fh)

    prod_floats = find_json_floats(prod)
    ref_floats = find_json_floats(ref)

    s1_p = prod["S1_metaplectic_obstruction"]
    s1_r = ref["S1_metaplectic_pullback_and_obstruction"]
    pb_r = s1_r["pullback_tower"]
    gf_r = s1_r["GF1069_SL2Z_intertwiner_ranks"]
    ch_r = s1_r["direct_character_sum_2O_multiplicities"]["mod_27_sum_over_432_elements"]

    s23_p = prod["S2_S3_algebra_index_mirror"]
    s2_r = ref["S2_single_tick_walk_swap_and_lichnerowicz"]
    s3_r = ref["S3_chiral_grading_index_mirror_and_haar_scrambling"]

    s4_p = prod["S4_exact_trace_towers"]
    s4_r = ref["S4_exact_group_ring_trace_towers"]

    s5_p = prod["S5_mod243_curvature_multiplet"]
    s5_r = ref["S5_mod243_curvature_multiplet_and_gap_splitting"]

    rpf_r = ref["RPF_referee_planted_faults"]

    ref_moms_q1 = newton_girard_2_moments_deg4(s5_r["q1_poly_u_coeffs_low_to_high"])
    ref_moms_q2 = newton_girard_2_moments_deg4(s5_r["q2_poly_u_coeffs_low_to_high"])

    # Check spec_fit_err < 1e-9 using exact parsed scientific strings from Referee JSON
    tol_1e9 = float(Fraction(1, 10 ** 9))
    ref_spec_fit_ok = (
        float(s5_r["q1_unmatched_u_max_root_err_str"]) < tol_1e9
        and float(s5_r["q2_unmatched_u_max_root_err_str"]) < tol_1e9
        and float(s5_r["q1_unmatched_D_max_root_err_str"]) < tol_1e9
        and float(s5_r["q2_unmatched_D_max_root_err_str"]) < tol_1e9
    )

    ref_all_gamma_idx_ok = (
        s3_r["mckean_singer_index_all_levels"]["mod_27"]
        == {"B_0": [2, -1, -1], "B_1": [-1, 2, -1], "B_2": [-1, -1, 2]}
        and s3_r["mckean_singer_index_all_levels"]["mod_81"]
        == {"B_0": [2, -1, -1], "B_1": [-1, 2, -1], "B_2": [-1, -1, 2]}
        and all(
            s3_r["mckean_singer_index_all_levels"]["mod_243"][f"B_{j}_{m}"]
            == ([2, -1, -1] if j == 0 else ([-1, 2, -1] if j == 1 else [-1, -1, 2]))
            for j in range(3)
            for m in range(3)
        )
    )

    ref_mir_ok = all(
        s3_r["anti_unitary_mirror_tilde_T_mod_27"][f"B_{j}"]["all_below_1e_12"]
        for j in range(3)
    ) and s3_r["mod_243_mirror_Kp_inv"]

    comparisons = []

    def add_cmp(field_name, prod_val, ref_val):
        comparisons.append(
            {
                "field": field_name,
                "producer": prod_val,
                "referee": ref_val,
                "match": prod_val == ref_val,
            }
        )

    # Top-level metadata / gate fields
    add_cmp("card", prod["card"], ref["meta"]["card_id"])
    add_cmp("ast_floats_zero", prod["ast_floats"] == 0, ref["meta"]["zero_ast_float_complex_literals_verified"])
    add_cmp("producer_json_zero_floats", len(prod_floats) == 0, True)
    add_cmp("referee_json_zero_floats", len(ref_floats) == 0, True)
    add_cmp("pf_passed_count", prod["pf_passed"], rpf_r["caught_count"])
    add_cmp("all_ok", prod["all_ok"], ref["overall_referee_blind_pass"])

    # S1 comparisons
    add_cmp(
        "S1.orders",
        s1_p["orders"],
        [
            pb_r["mod_27"]["tilde_G_order"],
            pb_r["mod_81"]["tilde_G_order"],
            pb_r["mod_243"]["tilde_G_order"],
        ],
    )
    add_cmp(
        "S1.ker_2o",
        s1_p["ker_2o"],
        [
            pb_r["mod_27"]["kernel_3group_order"],
            pb_r["mod_81"]["kernel_3group_order"],
            pb_r["mod_243"]["kernel_3group_order"],
        ],
    )
    add_cmp(
        "S1.stab_orders",
        s1_p["stab_orders"],
        [
            pb_r["mod_27"]["stabilizer_order"],
            pb_r["mod_81"]["stabilizer_order"],
            pb_r["mod_243"]["stabilizer_order"],
        ],
    )
    add_cmp("S1.hom_L15_Hplus", s1_p["hom_L15_Hplus"], gf_r["dim_Hom_H3_plus_L15_rho32_ST"])
    add_cmp("S1.hom_Lp15_Hplus", s1_p["hom_Lp15_Hplus"], gf_r["dim_Hom_H3_plus_L15p_rho31_ST"])
    add_cmp("S1.hom_2s", s1_p["hom_2s"], ch_r["Hom_2s"])
    add_cmp("S1.hom_4s", s1_p["hom_4s"], ch_r["Hom_4s"])
    add_cmp("S1.s1_ok", s1_p["s1_ok"], s1_r["S1_verified"])

    # S2 & S3 comparisons
    add_cmp("S2_S3.alg_err_lt_1e12", s23_p["alg_err_lt_1e12"], s2_r["S2_verified"])
    add_cmp("S2_S3.all_gamma_idx_ok", s23_p["all_gamma_idx_ok"], ref_all_gamma_idx_ok)
    add_cmp(
        "S2_S3.haar10_lt_1e12",
        s23_p["haar10_lt_1e12"],
        s3_r["householder_haar_U72_scrambling"]["all_10_trials_below_1e_12"],
    )
    add_cmp("S2_S3.mir_T2_plus_I_lt_1e12", s23_p["mir_T2_plus_I_lt_1e12"], ref_mir_ok)
    for j in range(3):
        add_cmp(
            f"S2_S3.ker_mod27.tilde_B_{j}.ker_dim",
            s23_p["ker_mod27"][f"tilde_B_{j}"]["ker_dim"],
            s3_r["explicit_zero_modes_mod_27"][f"B_{j}"]["ker_dim"],
        )
        add_cmp(
            f"S2_S3.ker_mod27.tilde_B_{j}.ker_idx",
            s23_p["ker_mod27"][f"tilde_B_{j}"]["ker_idx"],
            s3_r["explicit_zero_modes_mod_27"][f"B_{j}"]["ker_index"],
        )

    # S4 comparisons
    add_cmp("S4.m_spin", s4_p["m_spin"], s4_r["mod_27_B1_Delta_r_D_sigma"])
    add_cmp("S4.m_spin_mod81_check", s4_p["m_spin"], s4_r["mod_81_B1_Delta_r_D_sigma"])
    add_cmp(
        "S4.c_spin_even_r0_10",
        s4_p["c_spin_even_r0_10"],
        [s4_r["C_spin_r0_to_r10"][r] for r in range(0, 11, 2)],
    )
    add_cmp("S4.conj_dual_ok", s4_p["conj_dual_ok"], s4_r["conjugation_duality_all_9_mod243"])
    add_cmp("S4.z3_flow_ok", s4_p["z3_flow_ok"], s4_r["Z3_spectral_flow_cyclicity_all_levels"])
    for j in range(3):
        for m in range(3):
            add_cmp(
                f"S4.mod243_d12.tilde_B_{j}_{m}",
                s4_p["mod243_d12"][f"tilde_B_{j}_{m}"],
                s4_r["mod_243_Delta_r_all_9_r0_to_r6"][f"B_{j}_{m}"],
            )

    # S5 comparisons
    add_cmp("S5.dim_q", s5_p["dim_q"], s5_r["block_dim"])
    add_cmp("S5.matched_count", s5_p["matched_count"], s5_r["matched_eigenvalues_count"])
    add_cmp(
        "S5.unmatched_count",
        s5_p["unmatched_count"],
        [s5_r["unmatched_count_q1"], s5_r["unmatched_count_q2"]],
    )
    add_cmp(
        "S5.zero_counts_q1_q2",
        s5_p["zero_counts_q1_q2"],
        [s5_r["q1_zero_modes_total"], s5_r["q2_zero_modes_total"]],
    )
    add_cmp("S5.zero_gap_diff", s5_p["zero_gap_diff"], s5_r["zero_gap_diff"])
    add_cmp(
        "S5.zero_idx_q1_q2",
        s5_p["zero_idx_q1_q2"],
        [s5_r["q1_zero_idx"], s5_r["q2_zero_idx"]],
    )
    add_cmp(
        "S5.poly_diff_eq_9_u_minus_2_sq",
        s5_p["poly_diff_eq_9_u_minus_2_sq"],
        s5_r["poly_diff_equals_9_u_minus_2_sq"],
    )
    add_cmp("S5.spec_fit_err_lt_1e9", s5_p["spec_fit_err_lt_1e9"], ref_spec_fit_ok)
    add_cmp(
        "S5.exact_diff_moms",
        s5_p["exact_diff_moms"],
        s5_r["newton_girard_2_delta_p_r0_to_r10_even"],
    )
    add_cmp("S5.exact_moms_q1", s5_p["exact_moms_q1"], ref_moms_q1)
    add_cmp("S5.exact_moms_q2", s5_p["exact_moms_q2"], ref_moms_q2)
    add_cmp("S5.kappa_spin", s5_p["kappa_spin"], s5_r["kappa_spin_str"])

    discrepancies = [c for c in comparisons if not c["match"]]
    verdict = "PASS" if len(discrepancies) == 0 else "FAIL"

    diff_payload = {
        "card_id": "A2-METAPLECTIC-SPIN-TOWER-SINGLE-TICK",
        "seat": "agy-002",
        "branch": "agy-002/verify",
        "producer_results_sha256": sha256_file(prod_path),
        "referee_blind_results_sha256": sha256_file(ref_path),
        "cross_diff_script_zero_ast_floats": ast_ok,
        "fields_compared": len(comparisons),
        "fields_matched": len(comparisons) - len(discrepancies),
        "discrepancies_count": len(discrepancies),
        "verdict": verdict,
        "discrepancies": discrepancies,
        "comparisons": comparisons,
    }

    bad_out = find_json_floats(diff_payload)
    if bad_out:
        raise RuntimeError(f"JSON float literals detected in cross-diff: {bad_out}")

    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump(diff_payload, fh, indent=2, sort_keys=False)
        fh.write("\n")

    print(
        f"CROSS_DIFF_COMPLETE verdict={verdict} "
        f"matched={diff_payload['fields_matched']}/{diff_payload['fields_compared']} "
        f"discrepancies_count={diff_payload['discrepancies_count']}"
    )
    if verdict != "PASS":
        sys.exit(1)


if __name__ == "__main__":
    main()
