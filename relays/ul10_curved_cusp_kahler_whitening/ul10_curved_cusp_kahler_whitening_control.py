#!/usr/bin/env python3
"""Failing control for Card UL-10 (door rule D3: exits 1 with no traceback; 0 of 19).

Deliberate mathematical perturbation on sibling module ul10_curved_cusp_kahler_whitening_decisive.py:
  Replaces curved Liouville Kahler metric whitening K_L^{-1/2} Y_f K_R^{-1/2} with the flat ansatz H = I_3
  (evaluating unwhitened Y_f Y_f^dagger directly under non-unitary GL(3, C)^5 holomorphic basis changes),
  catastrophically breaking GL(3, C)^5 basis invariance with O(10^-1) drift > 0.05 (>> 10^-12).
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

import ul10_curved_cusp_kahler_whitening_decisive as ul10


def main() -> int:
    pert = ul10.evaluate_curved_kahler_whitening(use_flat_metric_control=True)
    drift = pert["max_gl3_72trials_drift"]
    if drift < 1e-12:
        print("CONTROL DID NOT FAIL: unwhitened H = I_3 ansatz unexpectedly survived non-unitary GL(3, C)^5 scrambling")
        return 0

    print(
        f"CONTROL FAILS: as it must, replacing curved Liouville Kahler whitening with flat H = I_3 breaks "
        f"non-unitary GL(3, C)^5 basis invariance (max_gl3_72trials_drift = {drift:.6f} >> 1e-12)"
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
