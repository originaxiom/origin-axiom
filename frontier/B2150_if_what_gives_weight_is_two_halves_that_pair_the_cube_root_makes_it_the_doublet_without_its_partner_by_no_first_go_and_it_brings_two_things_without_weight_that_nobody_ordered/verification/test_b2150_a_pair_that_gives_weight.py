"""B2150: the tie and how it leans, from the 24 changes; what hears a phase lies above; what is left without weight, with its control; the page."""
import pathlib, subprocess, sys
from fractions import Fraction as Q
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8"); sys.path.insert(0, str(HERE))
import a_pair_that_gives_weight as A


def test_the_run_again():
    import re
    o = subprocess.run([sys.executable, "-B", "a_pair_that_gives_weight.py"], cwd=HERE, capture_output=True, text=True, timeout=300); assert o.returncode == 0
    cut = lambda t: re.sub(r"by at least [0-9.]+", "", t); assert cut(o.stdout) == cut((HERE / "a_pair_that_gives_weight_out.txt").read_text(encoding="utf-8"))
    assert "left without weight 2" in o.stdout and "the control, one pair shared by the three: 0 left" in o.stdout


def test_the_tie_by_hand():
    """by the sizes of charges: colour's 4/3 for one, 8/3 with none left, 4/3 for two into an opposite; the weak force's 3/4 for one; the label's squares"""
    y = {"Q": Q(1, 6), "u": Q(-2, 3)}; label = lambda a, b: -2 * Q(3, 5) * y[a] * y[b]
    assert Q(8, 3) + label("Q", "u") == Q(14, 5) == Q(4, 3) + Q(3, 2) + label("Q", "Q")
    assert (Q(8, 3) - Q(4, 3)) * 11 - Q(3, 2) * Q(22, 3) == Q(11, 3) and A.main()[2] == 2


def test_the_page():
    for s in ("the sentence and the price are sm2's", "Nothing here is claimed as new", "that would be to look", "M199", "the price is halved there and not paid", "0 of 19"): assert s in PAGE, s
