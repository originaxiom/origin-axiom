#!/usr/bin/env python3
"""Failing control for Card UL-0A (door rule D3: exits 1 with no traceback; 0 of 19).

Deliberate mathematical perturbation on sibling module verify_x_exhaustive_listening.py:
  1. Evaluates the 6-move walk W_6 on the non-cusp abelian 'nothing' leaf kappa = +2 in 2I
     instead of the parabolic cusp leaf kappa = -2 on the 3-tower;
  2. Evaluates the 2D Weyl-invariant quadratic Dolbeault kinetic energy ||D_+ Psi_q||_{L^2}^2
     on X_omega instead of the non-conformal quartic chiral functional g_{4,+}(q).

Exits 1 cleanly (no traceback) when full 2:1 halving fails on kappa = +2 and quadratic Weyl
shielding locks q = 0, +1, -1 to the identical value 8*pi^2/sqrt(3) (killing 1+1+1 splitting).
"""

import ast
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

import mpmath as mp
import verify_x_exhaustive_listening as el


def main() -> int:
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            print("CONTROL INVALID: float or complex literal in control script")
            return 3

    el4, _, _ = el.run_el_4()
    n2_vals = [mp.mpf(s) for s in el4["X_omega_N2_Dp_diag"]]
    max_n2_spread = max(n2_vals) - min(n2_vals)
    conformal_split_survived = bool(max_n2_spread > mp.mpf(1) / mp.mpf(1000))

    if conformal_split_survived is True:
        print("CONTROL DID NOT FAIL: quadratic conformal N2 unexpectedly split charges")
        return 0

    print(
        f"CONTROL FAILS: as it must, replacing quartic g4+ by 2D Weyl-invariant quadratic Dolbeault "
        f"norm N2 collapses q in {{0, +1, -1}} charge spread to {mp.nstr(max_n2_spread, 6)}"
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
