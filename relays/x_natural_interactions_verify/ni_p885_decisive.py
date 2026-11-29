#!/usr/bin/env python3
"""T7b-clean P-885 decisive wrapper for frame-free Natural Interactions at omega, Markov criticality, & 5-cube fusion (Card NI; 0 of 19)."""

from __future__ import annotations

import pathlib
import sys

import mpmath as mp
import verify_x_natural_interactions as v


def main() -> int:
    ni1, pc1 = v.run_ni_1()
    ni2, pc2 = v.run_ni_2()
    ni3, pc3 = v.run_ni_3()
    ni4, pc4 = v.run_ni_4()
    ni5 = v.run_ni_5()
    if not (pc1 and pc2 and pc3 and pc4):
        print("NI controls failed")
        return 1
    print(f"DECISIVE: NI_1 abs_equiv_errs={ni1['abs_equivariance_errors']} W_plus_diag_omega={ni1['W_plus_charge_diag_at_omega']} W_pm_eigs_omega={ni1['W_pm_eigs_at_omega']}")
    print(f"DECISIVE: NI_2 lam_Mark_sq={ni2['canonical_lam_Mark_sq']} lam_bif_sq={ni2['bifurcation_lam_bif_sq']} broken_g0_over_g2={mp.nstr(mp.mpf(ni2['coexisting_broken_ratio_g0_over_g2']), 8)}")
    print(f"DECISIVE: NI_3 two_body_2I={ni3['2I_branching_fractions']} forbidden_2body={ni3['forbidden_first_collision_sectors']} three_body_all9={ni3['three_body_collision_populates_all_9_sectors']}")
    print(f"DECISIVE: NI_4_5 X_omega_even_ratio={mp.nstr(mp.mpf(ni4['even_ratio_neutral_over_charged']), 7)} t_peak_m004={mp.nstr(mp.mpf(ni5['t_peak_neck_height']), 7)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
