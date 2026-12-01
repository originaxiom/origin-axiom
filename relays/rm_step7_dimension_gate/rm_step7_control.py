#!/usr/bin/env python3
r"""Failing control for Roadmap Step 7 (rm_step7_decisive.py).

Tests the falsified hypothesis that intrinsic 3D Clifford algebra Cl(3, 0) carries a
nonzero anticommuting chirality grading or that an unwarped 4D product R x M^3 over
a hyperbolic 3-manifold (K_3 = -1) solves the 4D Einstein equations. Exits 1 cleanly.
"""

import subprocess
import sys
from pathlib import Path


def main():
    script = Path(__file__).resolve().parent / "rm_step7_decisive.py"
    proc = subprocess.run(
        [sys.executable, str(script), "--assert-intrinsic-4d-without-cone"],
        capture_output=True,
        text=True,
    )
    sys.exit(proc.returncode if proc.returncode != 0 else 0)


if __name__ == "__main__":
    main()
