#!/usr/bin/env python3
"""Failing control for Consensus Roadmap Step 6 joint switch-floor card.

Freezes the parity-filter bit b_3 so the 64 states collapse to 16 unitary classes
(F_2-rank 4 instead of 5), verifying that the script catches the rank drop and
exits with status 1 and zero stderr.
"""

from rm_step6_decisive import run_verification

if __name__ == "__main__":
    run_verification(plant_fault="freeze_b3_parity")
