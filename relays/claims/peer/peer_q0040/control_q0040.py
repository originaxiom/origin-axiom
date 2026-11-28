#!/usr/bin/env python3
"""Failing control for peer verification of Q0040: corrupts first relator letters and verifies rejection."""
import sys
from verify_q0040 import load_census_k, build_target_groups, surjection_classes


def main():
    rows = load_census_k()[:25]
    grp_2t = build_target_groups()["2T"]
    orig_m004 = None
    pert_m004 = None
    mismatch = 0
    for r in rows:
        c_orig = surjection_classes(grp_2t, r["gens"], r["rels"])[1]
        bad_rels = [(w[0].swapcase() + w[1:]) if w else w for w in r["rels"]]
        c_pert = surjection_classes(grp_2t, r["gens"], bad_rels)[1]
        if c_orig != c_pert:
            mismatch += 1
        if r["name"] == "m004":
            orig_m004, pert_m004 = c_orig, c_pert
    print(
        f"CONTROL: first_25_census_manifolds 2T_mismatches={mismatch} "
        f"m004_orig={orig_m004} m004_perturbed={pert_m004}"
    )
    if mismatch > 0 or pert_m004 != 2:
        print("CONTROL FAILS: relator first-letter inversion changes 2T surjection counts")
        return 1
    print("CONTROL DID NOT FAIL")
    return 0


if __name__ == "__main__":
    sys.exit(main())
