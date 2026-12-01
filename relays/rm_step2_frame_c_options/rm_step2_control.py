#!/usr/bin/env python3
"""Failing control for Consensus Roadmap Step 2 Frame C four-option card.

Substitutes B1932's uncorrected float64 area reference values into the A15
agreement check (2.52x and 1.74x > 1.0x tolerance) and verifies deterministic,
architecture-independent failure with exit code 1 and zero stderr.
"""

from rm_step2_decisive import run_verification

if __name__ == "__main__":
    run_verification(plant_fault="assert_uncorrected_b1932_agrees")
