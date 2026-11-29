#!/usr/bin/env python3
"""Standalone Failing Control for Card AGY-C78 (zero subprocess calls):
Executes AGY-C78 in --control mode (arrowless forward tick LR + (LR)^-1 and wrong word LR^2 for g),
verifying that Y_bundle(T) collapses to 0 (!= -6*sqrt(3)) and exiting 1.
"""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import c78_weil_bundle_quadratic_hand_law_producer as prod  # noqa: E402


def main():
    sys.argv = [sys.argv[0], "--control"]
    prod.main()


if __name__ == "__main__":
    main()
