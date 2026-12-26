"""2026-12-26 (main's M179): a run made again is the kept one word for word, but for a rounding error (scripts/checks/same_run.py)."""
import pathlib
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts" / "checks"))
from same_run import differences  # noqa: E402

KEPT = "72 points: True; |a - b| = 3.3e-16\nratio 0.6180339887498949, degree 26\nE5 {'defect': 1.294098736784628e-14}\n"


@pytest.mark.parametrize("a, b", [("3.3e-16", "2.2e-16"), ("3.3e-16", "0.0"), ("0.6180339887498949", "0.6180339887498950"), ("1.294098736784628e-14", "9.1e-15")])
def test_what_a_machine_may_print_otherwise(a, b):
    assert KEPT.count(a) == 1 and differences(KEPT.replace(a, b), KEPT) == []


@pytest.mark.parametrize("a, b", [("72", "73"), ("True", "False"), ("3.3e-16", "3.3e-6"), ("0.6180339887498949", "0.6180340"), ("26\n", "26\nmore\n"), ("degree 26", "degree 26.0"),
                                  ("ratio 0.6180339887498949, degree 26\n", "")])
def test_what_it_may_not(a, b):
    assert KEPT.count(a) == 1 and differences(KEPT.replace(a, b), KEPT) != []


def test_the_difference_is_named():
    assert differences("x 1.5\n", "x 2.5\n") == [(1, "x 1.5", "x 2.5")]
