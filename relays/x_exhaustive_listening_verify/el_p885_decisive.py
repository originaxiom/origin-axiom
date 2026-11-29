#!/usr/bin/env python3
"""P-885 T7b-clean decisive runner for Card UL-0A (X-EXHAUSTIVE-LISTENING: EL-1..EL-5, 0 of 19).

Calls the pure-mathematical theorem engines of sibling module verify_x_exhaustive_listening.py
without writing any files to the checkout directory, verifies all 8 planted controls and zero
AST/JSON float literals, and emits 5 deterministic DECISIVE lines.
"""

from __future__ import annotations

import ast
import json
import pathlib
import sys

import mpmath as mp
import verify_x_exhaustive_listening as el


def r12(val_str: str) -> str:
    mp.mp.dps = 40
    return mp.nstr(mp.mpf(val_str), 12)


def main(argv: list[str]) -> int:
    self_path = pathlib.Path(__file__).resolve()
    tree = ast.parse(self_path.read_text(encoding="utf-8"))
    self_floats = sum(
        1 for n in ast.walk(tree)
        if (isinstance(n, ast.Constant) and isinstance(n.value, (float, complex)))
        or (isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in ("float", "complex"))
    )
    if self_floats != 0:
        raise AssertionError(f"Float literal or cast in wrapper: {self_floats}")

    ast_audit = el.assert_ast_clean(el.SCRIPT_PATH)
    el1, eng9, basis9, id_evals9, pc1, pc2 = el.run_el_1()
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
    g4_plus = [r12(v) for v in el4["X_omega_g4_plus_chiral_1plus1plus1"]]
    g4_minus = [r12(v) for v in el4["X_omega_g4_minus_antichiral"]]

    print(
        f"DECISIVE: EL1 step_ranks_k3_k9={el1['step_f3_ranks_k3_to_k9']} "
        f"cum_exponents={el1['cumulative_k_exponents']} "
        f"G9_order={el1['group_orders_by_modulus']['19683']} "
        f"quad_wake_k9={el1['quadratic_generators_waking_at_k9']} "
        f"abel_Z6={el1['abelianization_Z6_all_levels']}"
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
