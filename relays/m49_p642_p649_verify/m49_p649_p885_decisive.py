#!/usr/bin/env python3
"""T7b-clean P-885 decisive wrapper for P-649 m003 spinor control & m004 Dirac-Laplace check (Card M49-P649; 0 of 19)."""

from __future__ import annotations

import pathlib
import sys

import mpmath as mp
import verify_m49_p642_p649 as v


def main() -> int:
    r2 = v.run_m49_2_m003_algebra_and_gates()
    r3 = v.run_m49_3_m003_control_and_o4()
    s4_scan, s4_a, s4_b = r3.pop("_cached_m004_spin_solvers")
    r4 = v.run_m49_4_m004_dirac_laplace_check(s4_scan, s4_a, s4_b)
    if not (r3["p330_instrument_validated_no_cusp_artifact"] and r3["b933_O4_resolved_minus2_minus2_is_non_lie_discrete"] and r4["dirac_laplace_coincidence_refuted"]):
        print("M49_2..4 check failed")
        return 1
    eigs_m003 = [mp.nstr(mp.mpf(str(x["rho1_lambda_YA"])), 10) for x in r3["m003_certified_eigenvalues_abs_le_5"]]
    if len(eigs_m003) != 4:
        print(f"Expected 4 m003 eigenvalues in [-5, 5], got {len(eigs_m003)}")
        return 1
    gap_d4_r3 = mp.nstr(mp.mpf(str(r4["gap_lambda_D4_minus_r3"])), 6)
    print(f"DECISIVE: M49_P649 mu_ratio_m003_m004={mp.nstr(mp.mpf(str(r2['min_dual_mu_ratio_m003_over_m004'])), 8)} kernel_sep_gt_1e8={mp.mpf(str(r3['lam0_kernel_separation_ratio_m003_over_m004'])) > v.p10_mp(8)}")
    print(f"DECISIVE: M49_P649 m003_rho1_eigs_10sf={eigs_m003} b933_O4_non_lie={r3['b933_O4_resolved_minus2_minus2_is_non_lie_discrete']}")
    print(f"DECISIVE: M49_P649 m004_coincidence_refuted={r4['dirac_laplace_coincidence_refuted']} closest_gap_d4_r3={gap_d4_r3} pc_1dp_caught={r4['pc_m49_4_coarse_1dp_false_coincidence_caught']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
