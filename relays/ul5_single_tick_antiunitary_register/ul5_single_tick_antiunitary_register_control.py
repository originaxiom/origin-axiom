#!/usr/bin/env python3
"""Failing control for Card UL-5 (door rule D3 & M54 Clause 3: exits 1 with no traceback; 0 of 19).

Deliberate mathematical perturbation required by M54 Clause 3:
  Substitutes the det = -1 swap element P = [[0, 1], [1, 0]] (represented by A = rho(S) K, conjugate to its
  own inverse P = P^-1 in GL(2, Z)) in place of the single tick Sigma = rho(L) A, verifying that neither the
  Clifford/Heisenberg trace mod N nor the charge-rotation square invariant Tr[(T C_3^{+-1})^2] separates T from T^-1.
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

import ul5_single_tick_antiunitary_register_decisive as ul5


def main() -> int:
    pert = ul5.evaluate_all_levels(use_self_inverse_control=True)
    if pert["clifford_separated_count"] > 0 or pert["c3_separated_count"] > 0:
        print("CONTROL DID NOT FAIL: self-inverse det=-1 swap P unexpectedly separated T from T^-1")
        return 0

    print(
        f"CONTROL FAILS: as M54 requires, substituting det=-1 self-inverse swap P (A = rho(S) K) collapses "
        f"clifford_separated_count={pert['clifford_separated_count']}/48 and "
        f"c3_separated_count={pert['c3_separated_count']}/48 to zero (sample Tr[(A C3)^2, (A C3^-1)^2]={pert['sample_traces_div3'][:3]})"
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
