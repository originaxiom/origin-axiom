#!/usr/bin/env python3
"""Failing control for Card UL-0B (door rule D3: exits 1 with no traceback; 0 of 19).

Deliberate mathematical perturbation on sibling module verify_x_mixed_towers_and_hasse.py:
  1. Replaces 2-adic coprime factor M = 8 (mod 216 = 27 * 8) with odd prime M = 5 (mod 135 = 27 * 5)
     in the B_6 x O_M base-reduction table;
  2. Removes the Delta_{3^k}(g) != 0 character filter on the mod-2 1-jet group when counting
     fixed points on O_8.

Exits 1 cleanly (no traceback) when M = 5 produces 10 unpaired charged modes (breaking full halving)
and unfiltered order-3 elements exhibit fixed-point counts [0, 1, 2, 4] != [1].
"""

import ast
import os
import pathlib
import sys
import traceback


def crash_handler(et, ev, tb):
    traceback.print_exception(et, ev, tb)
    print("CONTROL INVALID: unexpected exception; a crash is not a failing control")
    sys.stdout.flush()
    os._exit(3)


sys.excepthook = crash_handler
sys.dont_write_bytecode = True

import verify_x_mixed_towers_and_hasse as mh


def main() -> int:
    if mh.audit_zero_float_ast(pathlib.Path(__file__).resolve()) != 0:
        print("CONTROL INVALID: float or complex literal in control script")
        return 3

    mh2 = mh.prove_mh2_all_3k_2m_halving()
    mh3 = mh.prove_mh3_base6_mixed_reduction()

    deg_m5 = mh3["base6_table"]["5"]["unpaired_charged_deg"]
    unfiltered_fix = mh2["fix_counts_o8_unfiltered_c3_nonzero"]

    if deg_m5 == 0 and unfiltered_fix == [1]:
        print("CONTROL DID NOT FAIL: M=5 halved with 0 unpaired modes and unfiltered fix count stayed [1]")
        return 0

    print(
        f"CONTROL FAILS: as it must, replacing M=8 by odd prime M=5 yields unpaired_charged_deg={deg_m5} != 0, "
        f"and dropping the Delta!=0 filter yields O_8 fixed-point counts {unfiltered_fix} != [1]"
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
