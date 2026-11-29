#!/usr/bin/env python3
"""Failing control for Card UL-6 (door rule D3: exits 1 with no traceback; 0 of 19).

Deliberate mathematical perturbation on sibling module ul6_mackey_marker_weil_isomorphism_decisive.py:
  Replaces the canonical Z/3Z quotient character phase (theta = 0 mod 2 pi / 3) with a non-canonical
  ninth-root phase twist theta = 2 pi / 9 between W_+ = L + X + R^-1 and W_- = R + L^-1 + X^-1,
  splitting the charged sectors in bulk and destroying the 3-mode chiral blindness law across all 9 bundles.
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

import ul6_mackey_marker_weil_isomorphism_decisive as ul6


def main() -> int:
    pert = ul6.run_all(use_kernel_twist_control=True)
    if pert["bundle_checks_passed_of_9"] == 9:
        print("CONTROL DID NOT FAIL: 3-mode chiral blindness survived an outside ninth-root phase twist")
        return 0

    print(
        f"CONTROL FAILS: as it must, injecting non-canonical phase twist 2*pi/9 collapses "
        f"native_bundles_chiral_marker_minus3_0_3_in_q_eq_j={pert['bundle_checks_passed_of_9']}/9 "
        f"and ninth_roots_equal_q1_q2={pert['ninth_root_checks_passed_of_6']}/6"
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
