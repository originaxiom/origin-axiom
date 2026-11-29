#!/usr/bin/env python3
"""T7b-clean P-885 decisive wrapper for canonical E_tau[6]_prim lepton-down split (Card RM-C1; 0 of 19)."""

from __future__ import annotations

import pathlib
import sys

import mpmath as mp
import verify_x_rem_m48_pa2 as v


def fmt_dec(s: str, digits: int = 6) -> str:
    return mp.nstr(mp.mpf(s), digits)


def main() -> int:
    m4 = v.run_rm_4()
    if not (m4["passed"] and m4["pc_rm_4_planted_control_caught"] and m4["canonical_e6_prim_gl2Z_invariant_zero_bits"]):
        print("RM_4 verification failed")
        return 1
    ed = m4["canonical_e6_prim_rank3_and_ed_split"]
    print(f"DECISIVE: RM_C1 gl2z_canonical_zero_bits={m4['canonical_e6_prim_gl2Z_invariant_zero_bits']} cyclic_k6_bits={m4['cyclic_k6_priced_bits_after_swap_and_anchor']}")
    for key in sorted(ed.keys()):
        row = ed[key]
        dets_pos = all(mp.mpf(str(x)) > v.p10_mp(-10) for x in row["abs_det_Wd_We"])
        print(f"DECISIVE: RM_C1 pt={key} det_nonzero={dets_pos} rel_split={fmt_dec(str(row['ed_23_relative_split']), 6)}")
    print(f"DECISIVE: RM_C1 k5_only_tie_lt_1e40={mp.mpf(m4['pc_rm_4_k5_only_tie_err']) < v.p10_mp(-40)} pc_caught={m4['pc_rm_4_planted_control_caught']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
