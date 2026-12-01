#!/usr/bin/env python3
"""Failing control for Consensus Roadmap Step 2 Frame C four-option card.

Plants naive IEEE-754 float64 SVD in the cusp strip y > 5.5 (reproducing B1932's
double-precision underflow on mixing positions) and verifies that the A15 check
against BIG_RUN_VALUES_v2.json catches the mismatch and exits 1 with zero stderr.
"""

from rm_step2_decisive import run_verification

if __name__ == "__main__":
    run_verification(plant_fault="use_float64_in_cusp")
