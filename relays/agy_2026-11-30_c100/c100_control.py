#!/usr/bin/env python3
"""Standalone Failing Control for Card AGY-C100 (Refiles Q0051 Statement 2; 0 of 19).

Verifies two counterfactual corruptions of the branchless X_kappa(F_p) point-count law:
1. Flipping the inner Legendre sign from (3 + ((kappa + 2)/p)) to (3 - ((kappa + 2)/p)) fails on every p >= 5.
2. Omitting the singular fiber lines x == +-2 mod p miscounts #X_2(F_p) = p^2 + 1 on every p >= 5.
Exits with status code 1 when both planted corruptions are caught.
"""

import ast
import pathlib
import sys


def _verify_no_floats():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal found in c100_control.py")


def _leg(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def main():
    _verify_no_floats()
    primes = (5, 7, 11, 13)
    sign_flip_fails_all = True
    omit_singular_fails_all = True

    for p in primes:
        counts = [0] * p
        for x in range(p):
            for y in range(p):
                for z in range(p):
                    kap = (x * x + y * y + z * z - x * y * z - 2) % p
                    counts[kap] += 1
        mismatches_flip = sum(
            1 for kap in range(p)
            if counts[kap] != p * p + _leg(kap - 2, p) * (3 - _leg(kap + 2, p)) * p + 1
        )
        if mismatches_flip == 0:
            sign_flip_fails_all = False

        # Count kappa == 2 omitting x == +-2 mod p:
        nosig_k2 = 0
        for x in range(p):
            if (x * x - 4) % p == 0:
                continue
            for y in range(p):
                for z in range(p):
                    if (x * x + y * y + z * z - x * y * z) % p == (4 % p):
                        nosig_k2 += 1
        if nosig_k2 == counts[2 % p]:
            omit_singular_fails_all = False

    if sign_flip_fails_all and omit_singular_fails_all:
        print(
            "CONTROL_EXPECTED_COLLAPSE: flipped inner character sign (3 - ((kappa + 2)/p)) and omitted "
            "x = +-2 singular fibers both violate #X_kappa(F_p) on all tested primes -> exiting 1"
        )
        return 1

    print("UNEXPECTED: counterfactual corruptions were not caught")
    return 0


if __name__ == "__main__":
    sys.exit(main())
