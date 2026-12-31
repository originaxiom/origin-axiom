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
    for s in ("the sentence and the price are sm2's", "Nothing here is claimed as new", "that would be to look", "M199", "the price is halved there and not paid", "cannot be finished by more of itself", "that only if the neutral ones are in no pair", "is no wall", "an old one of ours", "four and one", "if the pair is lighter than 1.73/L", "0 of 19"): assert s in PAGE, s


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


def test_unlike_degrees_change_no_count():
    o = subprocess.run([sys.executable, "-B", "unlike_degrees.py"], cwd=HERE, capture_output=True, text=True, timeout=120); assert o.returncode == 0
    import unlike_degrees as U
    x, y, p = U.ask((1, 1, 1)), U.ask((.2, 5, 1)), U.ask((1, 1, 1), True); assert x[:2] == y[:2] == (2, 1) and x[2] != y[2] and p[:2] == (1, 0)


def test_five_halves_on_two_rooms():
    """the exception and one that is clean; the counts only, since the shape is drawn anew each time"""
    kept = {l.split(" ")[0]: l.split(" | ")[0] for l in (HERE / "five_halves_again_out.txt").read_text(encoding="utf-8").strip().split("\n")}; assert len(kept) == 4
    for run in ("2.2.2", "1.1.1.1.1"):
        o = subprocess.run([sys.executable, "-B", "five_halves_again.py", run], cwd=HERE, capture_output=True, text=True, timeout=300); assert o.returncode == 0, o.stderr[-300:]
        head = lambda s: s.split("; more than three")[0]; assert head(o.stdout) == head(kept[run.replace(".", ",")])
    assert "5: 1}" in kept["2,2,2"] and not any("5:" in v for k, v in kept.items() if k != "2,2,2")


def test_how_light_is_light():
    """section 6: the terms from the curving, the plant, and by hand: 2 x 2 L over 4 L^5/5 is 5/L^4, and w w is 4 L over 4 L^3/3"""
    run = lambda *a: subprocess.run([sys.executable, "-B", "how_light_is_light.py", *a], cwd=HERE, capture_output=True, text=True, timeout=120)
    o = run(); assert o.returncode == 0 and o.stdout == (HERE / "how_light_is_light_out.txt").read_text(encoding="utf-8") and run("plant").returncode == 1
    assert 4 / Q(4, 5) == 5 and 4 / Q(4, 3) == 3


def test_the_pair_makes_no_valley():
    """section 6: at rest and with the four flat, the bend from the four terms, by symbols and not from the seat's program"""
    import sympy as sp
    x, k, l, a, L, C, Y = sp.symbols("x k l a L C Y"); P = -k * (l * sp.exp(-3 * x) - 1) ** 2 * sp.exp(-4 * x); W = L * sp.exp(3 * x) + a * sp.exp(x) + C * sp.exp(-4 * x) + P
    s = sp.solve([W, sp.diff(W, x)], [L, C], dict=True)[0]; bend = sp.expand((sp.diff(W, x, 2).subs(s) * sp.exp(4 * x)).subs(l, Y * sp.exp(3 * x)))
    assert sp.simplify(bend - (-10 * a * sp.exp(5 * x) - 6 * k * Y * (13 * Y - 10))) == 0


def test_how_strong_gives_the_published_limits_first():
    run = lambda *a: subprocess.run([sys.executable, "-B", "how_strong.py", *a], cwd=HERE, capture_output=True, text=True, timeout=120)
    o = run(); assert o.returncode == 0 and o.stdout == (HERE / "how_strong_out.txt").read_text(encoding="utf-8") and run("plant").returncode == 1
    sys.path.insert(0, str(HERE)); import how_strong as W
    assert abs(W.limit(2, 1) - .0909) < 1e-3 and abs(W.limit(4, 1) - .2424) < 1e-3 and W.b(3, 1) < 0 < W.b(3, 2) < W.b(3, 3)


def test_the_whole_force_as_sm2_has_it():
    sys.path.insert(0, str(HERE)); import how_strong as W
    assert abs(W.whole(3, True) - 97 / 6) < 1e-9 and abs(W.whole(3, False) - 1 / 6) < 1e-9 and W.whole(1, True) < 0 and abs(W.most(1, True, 12 / 5) - .279) < 1e-3 and W.most(3, True, 12 / 5) == float("inf")
    page = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8"); assert "What passes first is not what gives weight." in page and "Both struck" in page
