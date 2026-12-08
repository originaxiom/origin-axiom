#!/usr/bin/env python3
"""Failing control for Consensus Roadmap Step 2 Frame C four-option card.

Invokes rm_step2_decisive.py with --plant-fault=assert_uncorrected_b1932_agrees
in isolated mode (-I) and exits 1 cleanly with zero stderr.
"""

from pathlib import Path
import subprocess
import sys


def main() -> None:
    script = Path(__file__).resolve().parent / "rm_step2_decisive.py"
    proc = subprocess.run(
        [sys.executable, "-I", str(script), "--plant-fault=assert_uncorrected_b1932_agrees"],
        capture_output=True,
        text=True,
    )
    sys.exit(proc.returncode if proc.returncode != 0 else 0)


if __name__ == "__main__":
    main()
