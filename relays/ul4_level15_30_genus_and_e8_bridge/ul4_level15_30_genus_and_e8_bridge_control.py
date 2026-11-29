#!/usr/bin/env python3
"""Failing control for Card UL-4 (door rule D3: exits 1 with no traceback; 0 of 19).

Deliberate mathematical perturbation on sibling module ul4_level15_30_genus_and_e8_bridge_decisive.py:
  Omits the cusped-boundary Jacobi-Heisenberg shift X_3, restricting the operator algebra to
  homogeneous SL_2(Z) Weil intertwiners and p_2 even/odd sublattice series, where Z(SL_2(Z))
  parity P_flip = +-rho(-I_2) forces det(-i[H_1, H_2]) == 0 and Jarlskog J == 0 identically.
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

import ul4_level15_30_genus_and_e8_bridge_decisive as ul4


def main() -> int:
    pert = ul4.prove_ul4_2_and_3_parity_wall_and_jacobi_torsor(use_jacobi_shift=False)
    if abs(pert["active_jarlskog"]) > 1e-6:
        print("CONTROL DID NOT FAIL: homogeneous SL_2(Z) x Gamma_0(2) unexpectedly produced J != 0")
        return 0

    print(
        f"CONTROL FAILS: as it must, restricting to homogeneous SL_2(Z) x Gamma_0(2) without "
        f"Jacobi-Heisenberg translation enforces [P_flip, H] = {pert['hom_pflip_comm']:.3e} "
        f"and collapses |det_CP| = {pert['hom_det_cp_abs']:.3e} and J = {pert['active_jarlskog']:.3e} to zero"
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
