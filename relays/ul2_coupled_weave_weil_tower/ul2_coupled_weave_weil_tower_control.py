#!/usr/bin/env python3
"""Failing control for Card UL-2 (door rule D3: exits 1 with no traceback; 0 of 19).

Deliberate mathematical perturbation on sibling module ul2_coupled_weave_weil_tower_decisive.py:
  Substitutes the orientation-mismatched triality operator -rho(L R^-1) in place of the matched
  Markoff triality partner -rho(R^-1 L), breaking both W_- = W_+^* and [W_+, W_-] = 0 by O(1).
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

import ul2_coupled_weave_weil_tower_decisive as ul2


def main() -> int:
    pert = ul2.prove_ul2_1_group_ring_and_orientation(use_matched_triality=False)
    if pert["symbolic_group_ring_commutes"] and pert["max_comm_norm_across_3_5_9_15"] < 1e-12:
        print("CONTROL DID NOT FAIL: mismatched -rho(L R^-1) still commuted")
        return 0

    print(
        f"CONTROL FAILS: as it must, orientation-mismatched triality -rho(L R^-1) breaks "
        f"symbolic_group_ring_commutes={pert['symbolic_group_ring_commutes']} with "
        f"min ||[W_+, W_-]|| = {pert['min_comm_norm_across_3_5_9_15']:.6f} > 1.3"
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
