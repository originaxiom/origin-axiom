#!/usr/bin/env python3
"""T7b-clean P-885 decisive wrapper for curved Dirac Liouville Gramian, SU(2)_L PMNS, & 11-ODE Split-SUSY (Card RM-C2; 0 of 19)."""

from __future__ import annotations

import pathlib
import sys

import mpmath as mp
import verify_x_rem_m48_pa2 as v


def fmt_dec(s: str, digits: int = 6) -> str:
    return mp.nstr(mp.mpf(s), digits)


def main() -> int:
    m3 = v.run_rm_3()
    m5 = v.run_rm_5()
    m6 = v.run_rm_6()
    if not (m3["passed"] and m5["passed"] and m6["passed"]):
        print("RM_3/5/6 verification failed")
        return 1
    g_diag = [fmt_dec(str(x), 6) for x in m5["dirac_s12_gramian_tau8"]]
    gr11 = {k: fmt_dec(str(val["mh_over_v_gr11_2x_stop"]), 6) for k, val in sorted(m5["gr11_split_susy_2x_stop_ir_mh_over_v"].items())}
    haar_ok = mp.mpf(m5["true_su2L_10trial_haar_max_err"]) < v.p10_mp(-40)
    print(f"DECISIVE: RM_C2 sadov_n16_zero_Fk={m3['n16_zero_lives_on_F_k']} n16_on_F6={m3['n16_on_F6_negative_nonhiggsable']} single_base_vsum={m3['single_base_heterotic_vtilde_sum']}")
    print(f"DECISIVE: RM_C2 dirac_s12_gramian={g_diag} su2L_haar_lt_1e40={haar_ok}")
    print(f"DECISIVE: RM_C2 gr11_mh_over_v={gr11} pure_sym_s_root={fmt_dec(str(m6['pure_sym_4_5_w0_root_s_negative']), 6)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
