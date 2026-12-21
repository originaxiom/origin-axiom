#!/usr/bin/env python3
"""QHC-7 Phase-2 Active 3-Fault Negative Control (Standalone, Zero Floats, Exits 1 with 0 Stderr).

Verifies three genuine operator-computed obstructions (Mirage Kills M1-M3):
  - Fault 1 (T1 / Mirage M1): Tests whether 3D +4-4 smoothing reaches Flat_T3_Control's d_s > 2.8 threshold -> FAILS.
  - Fault 2 (T2 / Mirage M2): Tests whether Abelian Z_3 collisions produce non-zero commutator wakes -> FAILS.
  - Fault 3 (T3 / Mirage M3): Tests whether Q_8 activates DW_RP3(F_2) or A_4 activates DW_T3(F_3) -> FAILS.
"""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from phase2_qhc7_producer import (
    build_14_groups,
    compute_h3_and_dw_mod_p,
    ds_gt_tenths,
    grow_and_relax,
    make_s3_boundary,
    measure_t1_regime,
)


def main() -> None:
    faults_caught = 0

    # Fault 1 (Mirage M1): 3D +4-4 smoothing on S^3 (100 1-4 steps) cannot reach d_s > 2.8
    cx = make_s3_boundary()
    m23, m32, m44 = grow_and_relax(cx, 100, 1, 5, 1)
    rec = measure_t1_regime(cx, "ctrl_3D_plus44_100", m23, m32, m44)
    r16, r32 = rec["R_int_4_8_16_32"][2], rec["R_int_4_8_16_32"][3]
    reaches_2p8 = ds_gt_tenths(r16, r32, 28)
    if reaches_2p8 == 0:
        faults_caught += 1
    print(f"FAULT1_M1_FRUSTRATION: T={rec['T']} E5={rec['E_curv_d5']} m44={rec['m44']} ds_gt_2p8={reaches_2p8}")

    groups = build_14_groups()
    by = {g.name: g for g in groups}

    # Fault 2 (Mirage M2): Abelian Z_3 has 0 non-zero commutator wakes vs S_3's 18/25
    z3 = by["Z_3"]
    s3 = by["S_3"]
    z3_wakes = sum(1 for a in range(1, z3.n) for b in range(1, z3.n) if z3.comm(a, b) != 0)
    s3_wakes = sum(1 for a in range(1, s3.n) for b in range(1, s3.n) if s3.comm(a, b) != 0)
    if z3_wakes == 0 and s3_wakes == 18:
        faults_caught += 1
    print(f"FAULT2_M2_ABELIAN_SILENCE: z3_wakes={z3_wakes}/4 s3_wakes={s3_wakes}/25")

    # Fault 3 (Mirage M3): Q_8 has H^3(F_2)=1 yet DW_RP3=0, and A_4 has H^3(F_3)=1 yet DW_T3=0
    q8_f2 = compute_h3_and_dw_mod_p(by["Q_8"], 2)
    a4_f3 = compute_h3_and_dw_mod_p(by["A_4"], 3)
    if q8_f2["dim_H3"] == 1 and q8_f2["dim_DW_Lp"] == 0 and a4_f3["dim_H3"] == 1 and a4_f3["dim_DW_T3"] == 0:
        faults_caught += 1
    print(
        f"FAULT3_M3_COHOMOLOGY_OBSTRUCTION: Q8_F2(H3={q8_f2['dim_H3']},RP3={q8_f2['dim_DW_Lp']}) "
        f"A4_F3(H3={a4_f3['dim_H3']},T3={a4_f3['dim_DW_T3']},L31={a4_f3['dim_DW_Lp']})"
    )

    print(f"CONTROL_SUMMARY: faults_caught={faults_caught}/3")
    sys.exit(1 if faults_caught == 3 else 0)


if __name__ == "__main__":
    main()
