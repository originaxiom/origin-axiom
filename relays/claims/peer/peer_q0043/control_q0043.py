#!/usr/bin/env python3
"""Failing control for peer verification of Q0043: drops the minus sign in L^-1 and verifies rejection."""
import sys
from verify_q0043 import run_audit


def main():
    pert = run_audit(drop_linv_sign=True)
    holds = pert["mp2_ok"] and pert["least_m"] == 17 and len(pert["threes"]) == 12
    print(
        f"CONTROL: dropped_Linv_sign mp2_ok={pert['mp2_ok']} "
        f"least_m={pert['least_m']} threes_count={len(pert['threes'])}"
    )
    if not holds:
        print("CONTROL FAILS: dropping the minus sign in L^-1 breaks Mp2(Z) and shifts det by 12 mod 24")
        return 1
    print("CONTROL DID NOT FAIL")
    return 0


if __name__ == "__main__":
    sys.exit(main())
