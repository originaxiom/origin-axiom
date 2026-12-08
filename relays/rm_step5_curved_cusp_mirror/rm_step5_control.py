#!/usr/bin/env python3
"""Failing control for Consensus Roadmap Step 5 curved-cusp mirror card.

Invokes rm_step5_decisive.py with --plant-fault=force_mirror_break_in_s0 in
isolated mode (-I) and exits 1 with zero stderr.
"""

from pathlib import Path
import subprocess
import sys


def main() -> None:
    script = Path(__file__).resolve().parent / "rm_step5_decisive.py"
    proc = subprocess.run(
        [sys.executable, "-I", str(script), "--plant-fault=force_mirror_break_in_s0"],
        capture_output=True,
        text=True,
    )
    sys.exit(proc.returncode if proc.returncode != 0 else 0)


if __name__ == "__main__":
    main()
