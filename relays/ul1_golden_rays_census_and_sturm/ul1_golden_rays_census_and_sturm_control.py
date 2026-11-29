#!/usr/bin/env python3
"""Failing control for Card UL-1 (door rule D3: exits 1 with no traceback; 0 of 19).

Deliberate mathematical perturbation on sibling module ul1_golden_rays_census_and_sturm_decisive.py:
  Replaces the 6-move triality-averaged weave W_6 = sum_{j=0}^2 C^j (L + R) C^{-j} with the
  un-averaged 2-move generator sum W_2 = L + R (which does not commute with triality C),
  destroying both the Leg(5) / Rays(31) golden kernels and Category (a) spectral halving at mod 27.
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

import ul1_golden_rays_census_and_sturm_decisive as ul1


def main() -> int:
    ul1.assert_zero_floats(pathlib.Path(__file__).resolve())
    pert_rays = ul1.prove_ul1_1_golden_rays(max_p=37, use_full_six=False)
    pert_cens = ul1.prove_ul1_2_census(levels=(27,), use_full_six=False)
    c27 = pert_cens["census_by_level"]["27"]

    if pert_rays["pure_rays_cover_golden_primes_up_to_251"] == [5, 31] and c27["a"] == 2:
        print("CONTROL DID NOT FAIL: golden rays and Category (a) survived dropping C-triality averaging")
        return 0

    print(
        f"CONTROL FAILS: as it must, replacing 6-move W_6 by un-averaged W_2 = L + R collapses "
        f"pure-cover golden primes in [3,37] to {pert_rays['pure_rays_cover_golden_primes_up_to_251']} "
        f"and mod-27 Category (a) count from 2 to {c27['a']}"
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
