#!/usr/bin/env python3
"""Failing control for Consensus Roadmap Step 4 three-root card.

Plants the sheet-omission fault on m004 (checking that omitting the D_5 -> BD_5
sheet lift leaves 8 peripheral torus spinor zero-modes and a 64-parameter U(8)
boundary domain rather than 0) and exits with status 1 and zero stderr.
"""

from rm_step4_decisive import run_verification

if __name__ == "__main__":
    run_verification(plant_fault="omit_m004_sheet")
