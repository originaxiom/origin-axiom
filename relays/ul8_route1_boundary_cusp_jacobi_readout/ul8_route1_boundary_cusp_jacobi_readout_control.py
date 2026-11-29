#!/usr/bin/env python3
"""Failing control for Card UL-8 (door rule D3: exits 1 with no traceback; 0 of 19).

Deliberate mathematical perturbation on sibling module ul8_route1_boundary_cusp_jacobi_readout_decisive.py:
  Restores interior mapping-torus W(M)^3 = I_3 cyclic deck averaging (F_3 DFT mixer) onto the boundary-cusp
  readout, collapsing the multi-decade singular-value hierarchy (sigma_3 / sigma_1 < 10^-3) back above 0.15.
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
        f"CONTROL FAILS: as it must, restoring interior W(M)^3 = I_3 cyclic deck averaging destroys "
        f"the boundary-cusp hierarchy, raising sigma_3/sigma_1 to {pos['ru_21_31'][1]:.4f}, "
        f"{pos['rd_21_31'][1]:.4f}, {pos['re_21_31'][1]:.4f} (> 0.15)"
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
