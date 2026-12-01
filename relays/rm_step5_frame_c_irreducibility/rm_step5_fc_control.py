#!/usr/bin/env python3
r"""Failing control for RM-6 (rm_step5_fc_decisive.py).

Falsely asserts that Frame C's generation metric joint C07 (H = I_3 vs H_cov(tau))
or covariant triplet section joint C03 (D_{-1/2} R vs D_{3/2} D_{-1/2} R) leaves
the dimensionless 7-vector unchanged. Exits 1 cleanly with zero stderr.
"""

import subprocess
import sys
from pathlib import Path


def main():
    script = Path(__file__).resolve().parent / "rm_step5_fc_decisive.py"
    proc = subprocess.run(
        [sys.executable, str(script), "--assert-c07-or-c03-reducible"],
        capture_output=True,
        text=True,
    )
    sys.exit(proc.returncode if proc.returncode != 0 else 0)


if __name__ == "__main__":
    main()
