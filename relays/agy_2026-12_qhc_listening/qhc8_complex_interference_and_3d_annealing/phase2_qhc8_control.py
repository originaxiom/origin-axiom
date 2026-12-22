#!/usr/bin/env python3
"""QHC-8 Phase-2 Active 3-Fault Negative Control (Standalone, Zero Floats, Exits 1 with 0 Stderr).

Verifies three genuine operator-computed obstructions (Mirage Kills M1-M2 + positive-sum refutation):
  - Fault 1 (T1 / Classical Positivity Refuted): Untwisted RP^3 state sums are strictly positive,
    yet twisted S_3 RP^3 gives -2 < 0 and twisted Z_3 L(3,1) gives non-real |b| = 2 != 0.
  - Fault 2 (T1 / Modular S,T Perturbation): Flipping a single phase sign in D^{w}(Z_2) Double Semion
    breaks exact SL(2,Z) relation (ST)^3 = S^2 (non-zero modular errors!).
  - Fault 3 (T2 / Mirage M2 3D Annealing Wall): Finite-temperature beta=2.0 annealing lowers E5 below greedy
    yet STILL fails to reach d_s > 2.6 (let alone Flat_T3_Control's 3.04!).
"""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from phase2_qhc8_producer import (
    build_14_groups,
    build_init_s3,
    compute_h3_state_sums,
    ds_gt_tenths,
    verify_modular_exact,
    zi_add,
    zi_conj,
    zi_mul,
    zi_pow,
    zi_scale,
)


def main() -> None:
    faults_caught = 0
    by = {g.name: g for g in build_14_groups()}

    # Fault 1: Classical positivity / reality hypothesis FAILS on twisted S_3 RP^3 (-2 < 0) & Z_3 L(3,1) (|b|=2)
    s3_r, _, _ = compute_h3_state_sums(by["S_3"])
    z3_r, _, _ = compute_h3_state_sums(by["Z_3"])
    if s3_r["min_twisted_G_Z_RP3"] < 0 and z3_r["min_twisted_G_Z_L31_abs_imag_coeff"] > 0:
        faults_caught += 1
    print(
        f"FAULT1_CLASSICAL_REAL_POS_FAILS: S3_RP3={s3_r['min_twisted_G_Z_RP3']} "
        f"Z3_L31_abs_imag={z3_r['min_twisted_G_Z_L31_abs_imag_coeff']}"
    )

    # Fault 2: Corrupting 1 diagonal phase of Double Semion D^w(Z_2) T breaks SL(2,Z) (ST)^3 = S^2
    zi_ops = (zi_add, zi_mul, zi_conj, (0, 0), (1, 0), zi_scale)
    objs = [(a, al) for a in range(2) for al in range(2)]
    Td_bad = [zi_pow(2 * a * al + a * a) for a, al in objs]
    Td_bad[2] = (-Td_bad[2][0], -Td_bad[2][1])  # flip +i -> -i
    Sn = [[zi_pow(-(2 * (a * bt + b * al) + 2 * a * b)) for b, bt in objs] for a, al in objs]
    bad_mod = verify_modular_exact("D_Z2_corrupted_T", 4, 2, Sn, Td_bad, zi_ops)
    if bad_mod["SL2Z_ST3_eq_S2_errors"] > 0:
        faults_caught += 1
    print(f"FAULT2_CORRUPTED_MODULAR_T: ST3_eq_S2_errors={bad_mod['SL2Z_ST3_eq_S2_errors']}")

    # Fault 3 (Mirage M2): Cold beta=2.0 detailed-balance MH lowers E5 below greedy yet STILL fails d_s > 2.6
    init_s3 = build_init_s3()
    e5_init = sum((len(s) - 5) ** 2 for s in init_s3.edge_to_tets.values())
    c_b2 = init_s3.clone()
    m23, m32, m44, up = c_b2.metropolis_sweep(20000, 20, 0x1004, 0, 0)
    rec = c_b2.measure_exact("ctrl_S3_b2p0", "2.0", m23, m32, m44, up)
    r16, r32 = rec["R_int_4_8_16_32"][2], rec["R_int_4_8_16_32"][3]
    gt_2p6 = ds_gt_tenths(r16, r32, 26)
    if rec["E_curv_d5"] < e5_init and gt_2p6 == 0:
        faults_caught += 1
    print(f"FAULT3_M2_3D_ANNEAL_WALL: E5={e5_init}->{rec['E_curv_d5']} ds_gt_2p6={gt_2p6}")

    print(f"CONTROL_SUMMARY: faults_caught={faults_caught}/3")
    sys.exit(1 if faults_caught == 3 else 0)


if __name__ == "__main__":
    main()
