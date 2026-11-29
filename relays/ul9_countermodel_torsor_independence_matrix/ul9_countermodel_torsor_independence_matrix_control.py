#!/usr/bin/env python3
"""Failing control for Card UL-9 (door rule D3: exits 1 with no traceback; 0 of 19).

Deliberate mathematical perturbation on sibling module ul9_countermodel_torsor_independence_matrix_decisive.py:
  Conflates Switch 1 (S02 orientation bit) with Switch 2 (C04 hypercharge reading bit), claiming a single
  coupled involution decides both simultaneously, which collapses rank_{F_2}(R) from 5 to 4 and det_{F_2}(R) to 0.
"""

import os
import sys
import traceback


def crash_handler(et, ev, tb):
    traceback.print_exception(et, ev, tb)
    print("CONTROL INVALID: unexpected exception; a crash is not a failing control")
    sys.stdout.flush()
    os._exit(3)


sys.excepthook = crash_handler
sys.dont_write_bytecode = True

import ul9_countermodel_torsor_independence_matrix_decisive as ul9


def main() -> int:
    pert = ul9.compute_independence_matrix(conflate_s1_s2_control=True)
    if pert["f2_rank"] == 5 and pert["f2_det"] == 1:
        print("CONTROL DID NOT FAIL: conflating S02 and C04 unexpectedly preserved full F_2 rank 5")
        return 0

    print(
        f"CONTROL FAILS: as it must, conflating S02 orientation with C04 hypercharge reading "
        f"reduces f2_rank={pert['f2_rank']} and collapses f2_det={pert['f2_det']} (R_equals_I5={pert['R_equals_I5']})"
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
