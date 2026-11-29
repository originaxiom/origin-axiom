#!/usr/bin/env python3
"""Failing control for Card UL-7 (door rule D3: exits 1 with no traceback; 0 of 19).

Deliberate mathematical perturbation on sibling module ul7_i37_doublet_triplet_and_hypercharge_torsor_decisive.py:
  Breaks relative SU(5)/Spin(10) hypercharge neutrality by assigning down-quarks to the +3 Higgs doublet H_u
  while keeping charged leptons on H_d (-3), violating 6Y(H) + 6Y(Q_L) + 6Y(d_R^c) = 0.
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

import ul7_i37_doublet_triplet_and_hypercharge_torsor_decisive as ul7


def main() -> int:
    pert = ul7.prove_ul7_1_e8_kawamura_contraction(break_relative_hypercharge=True)
    if pert["forced_relative_pairing_up_plus3_down_lep_minus3"]:
        print("CONTROL DID NOT FAIL: broken relative hypercharge assignment passed Spin(10) neutrality")
        return 0

    print(
        "CONTROL FAILS: as it must, assigning down-quarks to +3 while leptons read -3 violates "
        f"Spin(10)|_{{+P_5}} hypercharge neutrality (forced_relative_pairing={pert['forced_relative_pairing_up_plus3_down_lep_minus3']})"
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
