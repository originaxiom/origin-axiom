#!/usr/bin/env python3
r"""Failing control for RM-7 (rm_step3_decisive.py).

Omits the dihedral D_5 sheet action (testing Register I alone) and falsely asserts
that the stationary cusp boundary domain is unique (0 boundary parameters). Exits 1.
"""

import subprocess
import sys
from pathlib import Path


def main():
    script = Path(__file__).resolve().parent / "rm_step3_decisive.py"
    proc = subprocess.run(
        [sys.executable, str(script), "--omit-sheet-lift-assert-unique"],
        capture_output=True,
        text=True,
    )
    sys.exit(proc.returncode if proc.returncode != 0 else 0)


if __name__ == "__main__":
    main()
