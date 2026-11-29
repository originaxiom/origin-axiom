#!/usr/bin/env python3
"""Failing control for Card UL-3 (door rule D3: exits 1 with no traceback; 0 of 19).

Deliberate mathematical perturbation on sibling module ul3_six_e8_survivors_decisive.py:
  Replaces the orientation-reversing peripheral longitude inversion lam_hom -> lam_hom^-1
  with the orientation-preserving identity lam_hom -> +lam_hom (k = 0 trivially passes every
  chiral manifold!), erasing the chirality obstruction across all 5 non-amphicheiral survivors.
"""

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

import ul3_six_e8_survivors_decisive as ul3


def main() -> int:
    ul3.assert_zero_floats(pathlib.Path(__file__).resolve())
    pert = ul3.run_all_checks(flip_longitude=False)
    if pert["amphicheiral_survivors"] == ["m004"] and pert["psl2_chirality_obstruction_primes"] == [None, 17, 17, 13, 13, 11]:
        print("CONTROL DID NOT FAIL: chiral survivors remained obstructed without longitude inversion")
        return 0

    print(
        f"CONTROL FAILS: as it must, omitting orientation-reversing longitude inversion lam -> lam^-1 "
        f"collapses chirality obstructions to {pert['psl2_chirality_obstruction_primes']} "
        f"and falsely admits {pert['amphicheiral_survivors']}"
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
