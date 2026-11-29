#!/usr/bin/env python3
"""P-885 T7b-clean decisive runner for Card UL-0B (X-MIXED-TOWERS-AND-HASSE: MH-1..MH-5, 0 of 19).

Calls the pure-integer/symbolic theorem engines of sibling module verify_x_mixed_towers_and_hasse.py
without writing any files to the checkout directory, verifies all 8 planted controls and zero
AST/JSON float literals, and emits 5 deterministic DECISIVE lines.
"""

import ast
import json
import pathlib
import sys

import verify_x_mixed_towers_and_hasse as mh


def main(argv: list[str]) -> int:
    self_path = pathlib.Path(__file__).resolve()
    self_floats = mh.audit_zero_float_ast(self_path)
    prod_floats = mh.audit_zero_float_ast(pathlib.Path(mh.__file__).resolve())
    if self_floats != 0 or prod_floats != 0:
        raise AssertionError(f"AST float violation: self={self_floats}, prod={prod_floats}")

    mh1 = mh.prove_mh1_prime_tower_transitivity()
    mh2 = mh.prove_mh2_all_3k_2m_halving()
    mh3 = mh.prove_mh3_base6_mixed_reduction()
    mh4 = mh.prove_mh4_two_adic_frustration_bit()
    mh5 = mh.prove_mh5_adelic_hasse_and_exceptional_orbits()

    controls = [
        mh1["moved_by_l4_on_o27"] == 72 and mh1["l12_r12_trivial_on_o27"],
        mh1["sizes_2tower_m1_to_m6"]["2"] == 4 and mh1["sizes_2tower_m1_to_m6"]["3"] == 16,
        mh2["fix_counts_o8_when_delta_nonzero"] == [1] and mh2["fix_counts_o8_unfiltered_c3_nonzero"] == [0, 1, 2, 4],
        mh3["base6_table"]["1"]["unpaired_neutral_half_coeffs_desc"] == [1, 0, -9, 0]
        and mh3["wrong_stabilizer_m1_unpaired_neutral_coeffs"] != [1, 0, -9, 0],
        mh3["base6_table"]["5"]["unpaired_charged_deg"] == 10
        and mh3["base6_table"]["7"]["unpaired_charged_deg"] == 8
        and mh3["base6_table"]["11"]["unpaired_charged_deg"] == 26
        and mh3["base6_table"]["8"]["unpaired_charged_deg"] == 0
        and mh3["base6_table"]["16"]["unpaired_charged_deg"] == 0,
        (not mh4["tau_swaps_any"]) and (not mh4["v4_swaps_any"]) and mh4["all_rungs_exact"],
        len(mh5["hasse_violating_leaves_in_neg60_130"]) == 15 and len(mh5["k13_global_solutions_control"]) >= 1,
        mh5["torsion_d4_k4_congruence_witness_is_none"]
        and all(not v["congruence"] and not v["w6_full_halving_holds"] for v in mh5["exceptional_orbits"].values()),
    ]
    if not all(controls):
        raise AssertionError(f"Control failure: {controls}")

    payload = {"MH1": mh1, "MH2": mh2, "MH3": mh3, "MH4": mh4, "MH5": mh5}
    json_floats = mh.count_json_floats(payload)
    if json_floats != 0:
        raise AssertionError(f"JSON float violation: {json_floats}")

    if "--write-json" in argv:
        out_p = pathlib.Path(argv[argv.index("--write-json") + 1]).resolve()
        out_p.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    b6 = mh3["base6_table"]
    unpaired_degs = [b6[str(m)]["unpaired_charged_deg"] for m in (1, 2, 4, 8, 16, 5, 7, 11)]
    exc_keys = sorted(mh5["exceptional_orbits"])
    exc_levels = [mh5["exceptional_orbits"][k]["wohlfahrt_level"] for k in exc_keys]
    want_words = {
        "16_k2_2T": "rrlrrrllrlll",
        "36_k3_2O": "rrlrlrrllrlrll",
        "40_minus_2I": "rlrlrrlrrlrlrllrll",
        "40_plus_2I": "rlrlrrlrrlrlrllrll",
        "72_k3_2I": "rlrlrrlrrlrlrllrll",
    }
    for k in exc_keys:
        if mh5["exceptional_orbits"][k]["gamma_N_witness"]["word"] != want_words[k]:
            raise AssertionError(f"Unexpected Wohlfahrt witness word for {k}")
    exc_moved = [mh5["exceptional_orbits"][k]["gamma_N_witness"]["moved_points"] for k in exc_keys]
    if exc_moved != [12, 28, 32, 32, 72]:
        raise AssertionError(f"Unexpected Wohlfahrt moved counts: {exc_moved}")
    if not (mh1["sk_eq_o3k_k3_to_k5"] and mh1["two_tower_pivot_and_fib4_ok"]):
        raise AssertionError("MH1 S_k or 2-tower Hensel fibre check failed")

    print(
        f"DECISIVE: MH1 transitivity_3k_2m_ok={mh1['all_3tower_basis_ok'] and mh1['all_2tower_basis_ok'] and mh1['sk_eq_o3k_k3_to_k5'] and mh1['two_tower_pivot_and_fib4_ok']} "
        f"sizes_2tower_m1_m6={[mh1['sizes_2tower_m1_to_m6'][str(m)] for m in range(1, 7)]} "
        f"cusp_p2_whole_p5_p23={mh1['all_cusp_p2_lifts_whole']}"
    )
    print(
        f"DECISIVE: MH2 jet2_order={mh2['jet2_group_order']} "
        f"delta_active={mh2['delta_active_jet2_elements']} "
        f"hensel_unique_fix1={mh2['all_delta_active_hensel_unique_fix1']} "
        f"fix_o8_filtered={mh2['fix_counts_o8_when_delta_nonzero']}"
    )
    print(
        f"DECISIVE: MH3 base6_unpaired_chg_degs_1_2_4_8_16_5_7_11={unpaired_degs} "
        f"direct_zz_54_108_ok={all(v['exact_halving'] for v in mh3['direct_exact_zz_54_108'].values())} "
        f"orbits_1215_1701=[{mh3['orbit_size_1215_eq_5832x40']}, {mh3['orbit_size_1701_eq_5832x28']}]"
    )
    print(
        f"DECISIVE: MH4 two_adic_rungs_a3_a7_exact={mh4['all_rungs_exact']} "
        f"tau_swaps={mh4['tau_swaps_any']} v4_swaps={mh4['v4_swaps_any']} "
        f"profinite_single_branch={mh4['profinite_single_z2_branch_verified']}"
    )
    print(
        f"DECISIVE: MH5 hasse_neg60_130={mh5['hasse_violating_leaves_in_neg60_130']} "
        f"hasse_count_neg100_200={len(mh5['hasse_violating_leaves_in_neg100_200'])} "
        f"exc_wohlfahrt_levels={exc_levels} exc_wit_moved={exc_moved} controls=8/8 ast_floats=0 json_floats=0"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
