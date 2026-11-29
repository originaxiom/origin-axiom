#!/usr/bin/env python3
"""P-885 failing control for RM-C2: gauge-variant U_e^H conj(U_T) fails SU(2)_L Haar basis invariance."""

from __future__ import annotations

import pathlib
import sys

import mpmath as mp
import verify_x_rem_m48_pa2 as v


def main() -> int:
    m5 = v.run_rm_5()
    drift = mp.mpf(m5["wrong_conj_ut_su2L_drift_caught"])
    if drift > v.p10_mp(-12):
        print(f"CONTROL FAILED AS EXPECTED: gauge-variant conj(U_T) PMNS drifts by {mp.nstr(drift, 5)} > 1e-12 under SU(2)_L Haar scrambling")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
