#!/usr/bin/env python3
"""Failing control for Card UL-11 (door rule D3: exits 1 with no traceback; 0 of 19).

Deliberate mathematical perturbation on sibling module ul11_weil5_exterior_up_unification_and_level30_decisive.py:
  Restricts the up-sector Yukawa search to linear Weil_5^(x)3 without passing to the even exterior Fock algebra
  Lambda^even(Weil_5) = 1 (+) Lambda^2 (+) Lambda^4, reproducing B1953's obstruction (0 SL_2(F_5) invariants).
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

import ul11_weil5_exterior_up_unification_and_level30_decisive as ul11


def main() -> int:
    pert = ul11.verify_weil5_exterior_unification(use_linear_weil5_up_control=True)
    if pert["active_up_invariants_ok"]:
        print("CONTROL DID NOT FAIL: linear Weil_5^(x)3 unexpectedly admitted an SL_2(F_5) up-sector invariant")
        return 0

    print(
        f"CONTROL FAILS: as it must, restricting to linear (Weil_5 (+) Weil_5^*)^(x)3 without Lambda^2(Weil_5) yields "
        f"linear_6y_zero_trilinears = {pert['linear_6y_zero_trilinears_of_1000']}/1000 (5-ality forbids 6Y = 0 Yukawas)"
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
