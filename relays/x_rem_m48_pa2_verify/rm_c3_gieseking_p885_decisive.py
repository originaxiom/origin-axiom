#!/usr/bin/env python3
"""T7b-clean P-885 decisive wrapper for Gieseking double cover, 10-fold vs 5-fold D_5 covers, & Mirror+CPT sign invariance (Card RM-C3; 0 of 19)."""

from __future__ import annotations

import pathlib
import sys

import mpmath as mp
import verify_x_rem_m48_pa2 as v


def main() -> int:
    m1 = v.run_rm_1()
    m5 = v.run_rm_5()
    if not (m1["passed"] and m1["pc_rm_1_planted_control_caught"] and m5["passed"]):
        print("RM_1/RM_5 check failed")
        return 1
    k10 = m1["regular_10fold_D5_kernel_K10"]
    h5 = m1["irregular_5fold_dihedral_8_3_4"]
    c5 = m1["cyclic_5fold_abelian_control"]
    yb_neg = mp.mpf(m5["yb_proxy_at_plus_tau8_negative"]) < 0
    print(f"DECISIVE: RM_C3 regular_K10_b1={k10['b1_rank']} K10_torsion={k10['torsion']} K10_cusps={k10['cusp_degrees']}")
    print(f"DECISIVE: RM_C3 irregular_8_3_4_b1={h5['b1_rank']} H5_torsion={h5['torsion']} H5_cusps={h5['cusp_degrees']}")
    print(f"DECISIVE: RM_C3 cyclic5_b1={c5['b1_rank']} cyclic5_torsion={c5['torsion']} plus_tau8_yb_negative={yb_neg}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
