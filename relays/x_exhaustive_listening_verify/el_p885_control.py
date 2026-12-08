#!/usr/bin/env python3
"""Failing control for Q0123 refile (el_p885_decisive.py, door rule D3: exits 1 with 0 stderr).

Truncates the Hensel polynomial jets at degree 1 (linear tangent approximation),
breaking C^3 == id at k = 4 (mod 81) and exiting 1 cleanly with zero stderr.
"""

from pathlib import Path
import subprocess
import sys


def main() -> int:
    script = Path(__file__).resolve().parent / "el_p885_decisive.py"
    proc = subprocess.run(
        [sys.executable, "-I", str(script), "--plant-fault=linear_jet_c3"],
        capture_output=True,
        text=True,
    )
    return proc.returncode if proc.returncode != 0 else 0


if __name__ == "__main__":
    sys.exit(main())
