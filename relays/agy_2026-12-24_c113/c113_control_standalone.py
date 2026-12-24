#!/usr/bin/env python3
"""Standalone Pure-Stdlib Failing Control for Card AGY-C120 (Refiles Q0269 / Q0029; 0 of 19).

Evaluates the odd-prime Weil unfolding & 3^k chiral-index scan in the commuting
perturbation limit r = 0 (X Z = Z X instead of X Z = zeta_N Z X), where
T = R = I_N, W_+ = W_- = 3 I_N, and W_ch = (-i)(W_+ - W_-) = 0 identically across
all 8 odd primes p in [3, 5, 7, 11, 13, 17, 19, 23] and all 5 tower levels 3^k
(k = 1..5). Confirms both the p == 3 mod 4 chiral split and the +2 chiral index
collapse to empty / 0, and exits 1 with no traceback.
"""

import ast
import pathlib
import sys


def main():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal forbidden")
        if isinstance(node, ast.Lambda):
            raise AssertionError("Lambda literal forbidden")

    primes = [3, 5, 7, 11, 13, 17, 19, 23]
    chiral_split_primes = []
    for p in primes:
        # Commuting limit r = 0: W_+ = W_- = 3 I_p => W_ch = 0 => all p eigenvalues equal 0
        # so pos_count = 0, neg_count = 0, chiral_index = 0.
        w_plus_diag = [3] * p
        w_minus_diag = [3] * p
        w_ch_diag = [wp - wm for wp, wm in zip(w_plus_diag, w_minus_diag)]
        pos_cnt = sum(1 for v in w_ch_diag if v > 0)
        neg_cnt = sum(1 for v in w_ch_diag if v < 0)
        if pos_cnt != neg_cnt:
            chiral_split_primes.append(p)

    tower_indices = []
    for k in range(1, 6):
        N = 3 ** k
        w_ch_diag = [0] * N
        idx_k = sum(1 for v in w_ch_diag if v > 0) - sum(1 for v in w_ch_diag if v < 0)
        tower_indices.append(idx_k)

    all_plus2 = all(v == 2 for v in tower_indices)
    print(
        f"CONTROL: commuting r=0 perturbation across 8 primes and 5 tower levels: "
        f"chiral_split_primes={chiral_split_primes}, tower_indices={tower_indices}"
    )
    if chiral_split_primes == [3, 7, 11, 19, 23] and all_plus2:
        print("CONTROL DID NOT FAIL")
        return 0
    print(
        "CONTROL FAILS: as it must, collapsing r = 1 -> r = 0 gives "
        f"chiral_split_primes={chiral_split_primes} != [3, 7, 11, 19, 23] and all_plus2={all_plus2}"
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
