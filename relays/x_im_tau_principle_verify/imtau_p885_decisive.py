#!/usr/bin/env python3
"""T7b-clean P-885 decisive wrapper for six-part interior Im(tau)/epsilon no-go & classification (Card IMTAU; 0 of 19)."""

from __future__ import annotations

import pathlib
import sys

import mpmath as mp
import verify_x_im_tau_principle as v


def main() -> int:
    _, _, p30 = v.build_p30()
    r1 = v.run_imtau_1(p30)
    r2 = v.run_imtau_2(p30)
    r3 = v.run_imtau_3()
    r4 = v.run_imtau_4()
    ok = (
        r1["planted_control_pc1_caught"]
        and r2["planted_control_pc2_retired_by_b1974_m0"]
        and r3["planted_control_pc3_rejected_by_lr_gate"]
        and r4["planted_control_pc4_schur_tachyon_caught"]
    )
    if not ok:
        print("IMTAU check failed")
        return 1
    print(f"DECISIVE: IMTAU_1 susy_2d_minima={r1['susy_ss_strict_2d_minima_out_of_96']} frozen_x0_saddles={r1['susy_ss_1d_x0_wells_found']} v2_over_v1={r1['twisted_two_loop_v2_over_v1_at_stationary']}")
    print(f"DECISIVE: IMTAU_2 b1974_pet_inc={r2['b1974_full_pet_strictly_increasing_y_ge_1p2']} min_cs_half={mp.nstr(mp.mpf(r2['frame_c_min_asymptotic_cs_at_half']), 7)}")
    print(f"DECISIVE: IMTAU_3 lr_max_y={mp.nstr(mp.mpf(r3['lr_axis_max_im_tau_F']), 8)} m004_cusp_y={mp.nstr(mp.mpf(r3['m004_cusp_im_tau_F']), 8)} lr_det_minus_i={r3['interior_lr_det_minus_i']}")
    print(f"DECISIVE: IMTAU_4 pure_sym_sv_roots={r4['pure_sym_sv_roots_nK1_y_ge_1p1']} schur_tachyon_caught={r4['planted_control_pc4_schur_tachyon_caught']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
