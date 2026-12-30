"""B2134, section 6: the kept list; three of its histories again by snappy; the pattern by hand."""
import pathlib, sys
from fractions import Fraction as Q
import pytest
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); KEPT = dict(l.split(None, 1) for l in (HERE / "which_pass_out.txt").read_text(encoding="utf-8").splitlines())


def test_three_are_left_of_forty_two():
    assert len(KEPT) == 42 and sorted(k for k, v in KEPT.items() if v.startswith("NOT RULED OUT")) == ["F", "FFF", "LF"] and all(v.startswith(("NOT RULED OUT", "curved below nothing", "fails")) for v in KEPT.values())


def test_some_of_them_again():
    pytest.importorskip("snappy"); import which_pass as W
    assert W.told("LF").startswith("NOT RULED OUT") and "Z/2 + Z/2" in W.told("LF") and W.told("LFFF").startswith("fails") and "4.6860" in W.told("FFFFF")


def test_the_pattern_by_hand():
    """one tick with m adds: two turnings of order m + 1 joined freely nearly commute for m = 0 and 1 alone; three ticks with m adds at one place: flat for m = 0 alone"""
    assert [m for m in range(9) if (m + 1) in (1, 2)] == [0, 1] and [m for m in range(9) if 1 - 2 * (1 - Q(1, m + 2)) >= 0] == [0]
