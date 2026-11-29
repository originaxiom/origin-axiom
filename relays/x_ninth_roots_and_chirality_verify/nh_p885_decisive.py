#!/usr/bin/env python3
"""T7b-clean P-885 decisive wrapper for (Z/18Z)^2 honeycomb ninth-root law, Euler collapse, & (P,T) chirality (Card NH; 0 of 19)."""

from __future__ import annotations

import pathlib
import sys

import mpmath as mp
import verify_x_ninth_roots_and_chirality as v


def main() -> int:
    nh1, pc1 = v.run_nh_1()
    nh2, pc2 = v.run_nh_2()
    nh3 = v.run_nh_3()
    nh4, pc3 = v.run_nh_4()
    nh5, pc4 = v.run_nh_5()
    if not (pc1 and pc2 and pc3 and pc4):
        print("NH controls failed")
        return 1
    print(f"DECISIVE: NH_1 G81_order={nh1['G_81_exact_order']} torus_order={nh1['abelian_L2_R2_torus_order']} odd_spin_lam_star={mp.nstr(mp.mpf(nh1['odd_spin_q1_lambda_star']), 10)}")
    print(f"DECISIVE: NH_2 bloch_err_lt_1e30={mp.mpf(nh2['max_bloch_factor_identity_err']) < v.p10_mp(-30)} w5_golden_err={nh2['w5_golden_identity_err']}")
    print(f"DECISIVE: NH_3 euler_V3_mod3_nonzero={nh3['euler_V3_mod3_nonzero_corners']} mod243_new_lam={mp.nstr(mp.mpf(nh3['mod243_new_fiber_ceiling_lambda']), 8)} quotients={nh3['honeycomb_quotients']}")
    print(f"DECISIVE: NH_4_5 markoff_limit={nh4['asymptotic_limit_ratio']} real_circ_split={nh5['max_real_circulant_modulus_split_20_trials']} H_chiral_333={nh5['H_chiral_at_3_3_3_diag']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
