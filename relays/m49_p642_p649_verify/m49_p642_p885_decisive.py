#!/usr/bin/env python3
"""T7b-clean P-885 decisive wrapper for P-642 composite finite laundering group (Card M49-P642; 0 of 19)."""

from __future__ import annotations

import pathlib
import sys

import verify_m49_p642_p649 as v


def main() -> int:
    r1 = v.run_m49_1_p642_laundering_group()
    if not (r1["elementary_abelian_exponent_2_proved_on_parity_even"] and r1["gauss_sum_identities_zero"] and r1["b766_trace_blindness_k123"]):
        print("M49_1 check failed")
        return 1
    print(f"DECISIVE: M49_P642 level_N={r1['level_N']} phi15={r1['cyclotomic_degree_phi15']} hecke_commutant_order={r1['hecke_commutant_order_N15']}")
    print(f"DECISIVE: M49_P642 parity_even_exp2={r1['elementary_abelian_exponent_2_proved_on_parity_even']} matrix_f2_rank={r1['matrix_level_quotient_f2_rank']} matrix_order={r1['matrix_level_quotient_order']}")
    print(f"DECISIVE: M49_P642 b766_mod15_nonzero={r1['b766_chord_mod15_nonzero_entries']} orphan_pair_rank={r1['orphan_sqrt3_sqrt35_pair_f2_rank']} orphan_N105_rank={r1['orphan_N105_3prime_f2_rank']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
