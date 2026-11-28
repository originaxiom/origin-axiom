#!/usr/bin/env python3
"""Failing control for peer verification of Q0037: substitutes psi for U1-eta and verifies rejection."""
import sys
from verify_q0037 import run_audit


def main():
    perturbed = run_audit(use_wrong_direction=True)
    residuals_trivial = all(v[1] == [] for v in perturbed["g_summary"].values())
    holds = (
        perturbed["equal_singlets"]
        and residuals_trivial
        and perturbed["eta_over_5_in_sm"]
        and perturbed["pure_hypercharge_congruence"]
    )
    print(
        f"CONTROL: wrong_direction=psi equal_singlets={perturbed['equal_singlets']} "
        f"residuals_trivial={residuals_trivial} pure_U1Y={perturbed['pure_hypercharge_congruence']}"
    )
    if not holds:
        print("CONTROL FAILS: substituting psi breaks singlet equality and leaves a nontrivial Z/4 residual")
        return 1
    print("CONTROL DID NOT FAIL")
    return 0


if __name__ == "__main__":
    sys.exit(main())
