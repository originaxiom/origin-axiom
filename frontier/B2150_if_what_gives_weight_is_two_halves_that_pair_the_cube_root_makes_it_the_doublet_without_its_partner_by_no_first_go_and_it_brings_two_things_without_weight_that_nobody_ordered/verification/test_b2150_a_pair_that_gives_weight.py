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
    for s in ("the sentence and the price are sm2's", "Nothing here is claimed as new", "that would be to look", "M199", "the price is halved there and not paid", "cannot be finished by more of itself", "that only if the neutral ones are in no pair", "is no wall", "0 of 19"): assert s in PAGE, s


def test_what_is_left_if_all_weights_come_of_pairs():
    """section 5: the run and its plant, and the direction by hand: four pairs, less one for the weak force, less one for the strong"""
    o = subprocess.run([sys.executable, "-B", "left_without_weight.py"], cwd=HERE, capture_output=True, text=True, timeout=300); assert o.returncode == 0 and o.stdout == (HERE / "left_without_weight_out.txt").read_text(encoding="utf-8")
    assert subprocess.run([sys.executable, "-B", "left_without_weight.py", "plant"], cwd=HERE, capture_output=True, text=True, timeout=300).returncode == 1
    import left_without_weight as W
    assert W.left((1, 2), [W.tens(2, 0, 0), W.tens(2, 1, 1), W.mixed(2, 0, 0), W.mixed(2, 1, 1)]) == (4 - 1 - 1, 1) and W.left((3,), [W.tens(1, 0, 0), W.mixed(1, 0, 0)]) == (0, 1)


def test_the_neutral_ones_and_the_terms():
    """after sm2's reading: the run, its plant, and one family by hand: three pairs, less one for the weak force, less one that is spoilt"""
    o = subprocess.run([sys.executable, "-B", "the_neutral_ones.py"], cwd=HERE, capture_output=True, text=True, timeout=300); assert o.returncode == 0 and o.stdout == (HERE / "the_neutral_ones_out.txt").read_text(encoding="utf-8")
    assert subprocess.run([sys.executable, "-B", "the_neutral_ones.py", "plant"], cwd=HERE, capture_output=True, text=True, timeout=300).returncode == 1
    import the_neutral_ones as N
    assert N.left((1,), True) == 3 - 1 - 1 and N.left((1,), False) == 2 - 1 - 1 and N.left((1, 2), True, True) == 5 - 1 - 1 and N.terms()["true spin with own spin"] == (True, False)
