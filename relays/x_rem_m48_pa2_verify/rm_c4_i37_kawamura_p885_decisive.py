#!/usr/bin/env python3
"""T7b-clean P-885 decisive wrapper for Kawamura +P_5=+1 Spin(10) 40->16 Yukawa filter & E_8 branching (Card RM-C4; 0 of 19)."""

from __future__ import annotations

import pathlib
import sys

import verify_x_rem_m48_pa2 as v


def main() -> int:
    m2 = v.run_rm_2()
    if not (m2["passed"] and m2["pc_rm_2_planted_control_caught"] and m2["jacobi_quartic_q_series_verified"]):
        print("RM_2 check failed")
        return 1
    yuk = m2["b1253_40_yukawa_triples_plusP5_sm16"]
    print(f"DECISIVE: RM_C4 kawamura_bits={m2['kawamura_parity_sign_bits']} kept_6Y_doublets={m2['plus_P5_kept_6Y_doublets']} minus_P5_triplets={m2['minus_P5_kept_count_triplets']}")
    print(f"DECISIVE: RM_C4 yukawa_40_to_16={yuk} both_5H_5barH_perp_dim={m2['both_5H_and_5barH_perp_dim']}")
    print(f"DECISIVE: RM_C4 e8_z5_dims={m2['e8_su5_x_su5perp_z5_dims']} m2_gamma2_s3_hom_dim={m2['m2_gamma2_s3_schur_hom_dim']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
