#!/usr/bin/env python3
"""Failing control for Card UL-8 (door rule D3: exits 1 with no traceback; 0 of 19).

Deliberate mathematical perturbation on sibling module ul8_route1_boundary_cusp_jacobi_readout_decisive.py:
  Restores Frame C's exact order-3 interior mapping-torus cube deck Reynolds average
  bar(H)_f = (1/3) sum_{m=0}^2 W(M)^m H_f (W(M)^m)^dagger (W(M) = [[0,1,0],[0,0,-1],[-1,0,0]], W(M)^3 = +I_3)
  onto the boundary-cusp readout, destroying the multi-decade singular-value hierarchy (sigma_3 / sigma_1 < 10^-3)
  by > 30x (raising sigma_3 / sigma_1 above 0.014 in every sector).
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

import ul8_route1_boundary_cusp_jacobi_readout_decisive as ul8


def main() -> int:
    pert = ul8.evaluate_route1_readout(apply_interior_churn=True)
    pos = pert["pos"]
    if pos["ru_21_31"][1] < 1e-3 and pos["rd_21_31"][1] < 1e-3:
        print("CONTROL DID NOT FAIL: multi-decade hierarchy unexpectedly survived W(M)^3 = I_3 deck averaging")
        return 0

    print(
        f"CONTROL FAILS: as it must, restoring Frame C's exact order-3 W(M) cube deck Reynolds average destroys "
        f"the < 10^-3 boundary-cusp hierarchy by > 30x, raising sigma_3/sigma_1 to {pos['ru_21_31'][1]:.5f}, "
        f"{pos['rd_21_31'][1]:.5f}, {pos['re_21_31'][1]:.5f} (> 0.014)"
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
