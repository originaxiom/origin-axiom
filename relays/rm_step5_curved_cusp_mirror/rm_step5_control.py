#!/usr/bin/env python3
"""Failing control for Consensus Roadmap Step 5 curved-cusp mirror card.

Plants a mirror-breaking sign bit into the s = 0 mirror-wall test on Re tau_c = 0
and verifies that the script catches the nonzero Bargmann phase and exits with
status 1 and zero stderr.
"""

from rm_step5_decisive import run_verification

if __name__ == "__main__":
    run_verification(plant_fault="force_mirror_break_in_s0")
