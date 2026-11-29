#!/usr/bin/env python3
"""T7b-clean P-885 decisive wrapper for Whole-Instrument M_12 P96 cohomology, SL(2,Z) cube covariance, & 3D churn (Card WI; 0 of 19)."""

from __future__ import annotations

import pathlib
import sys

import mpmath as mp
import verify_x_whole_instrument as v


def main() -> int:
    wi1, p96_orbits = v.run_wi_1()
    wi2, l2_i = v.run_wi_2(p96_orbits)
    wi3, wi4, pc_34 = v.run_wi_3_and_4(p96_orbits, l2_i)
    wi5 = v.run_wi_5()
    pc_ok = (
        pc_34["PC_WI_1_naive_product_caught_by_haar_gate"]
        and pc_34["PC_WI_2_single_cut_caught_by_orbit_shift_gate"]
        and (mp.mpf(wi2["pc_wi_3_unshifted_S_ratio_rel_err"]) > v.q_mp(1, 20))
        and pc_34["PC_WI_4_odd_level_p5_p15_zero_ckm_caught"]
    )
    if not pc_ok:
        print("WI check failed")
        return 1
    fl = wi3["orbit_0_cutfree_floquet"]
    print(f"DECISIVE: WI_1 min_cover_deg={wi1['minimal_nonzero_cover_degree']} p96_matches={wi1['matches_b1976_p96_count']} n_orbits={wi1['n_orbits']}")
    print(f"DECISIVE: WI_2 order_W_Oh={wi2['order_W_SL2Z_Oh']} order_Aut_Q8={wi2['order_projective_Aut_Q8_S4']} order_W_M={wi2['order_W_M']} sl2z_cov_lt_1e28={mp.mpf(wi2['max_matrix_sl2z_rel_err']) < v.p10_mp(-28)}")
    print(f"DECISIVE: WI_3 orb0_ckm_diag={mp.nstr(mp.mpf(fl['ckm_diag_min']), 5)} up_r={mp.nstr(mp.mpf(fl['up_ratios'][0]), 5)} haar72_lt_1e25={mp.mpf(wi3['max_72_haar_scrambling_err']) < v.p10_mp(-25)}")
    print(f"DECISIVE: WI_4_5 inv_pair_lt_1e25={mp.mpf(wi4['max_inversion_pair_spectral_diff']) < v.p10_mp(-25)} cusps_8_3_4={wi5['cusps_8_3_4']} hol_orders={[wi5['order_interior_holonomy_deg1_WM'], wi5['order_interior_holonomy_deg2_WM2']]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
