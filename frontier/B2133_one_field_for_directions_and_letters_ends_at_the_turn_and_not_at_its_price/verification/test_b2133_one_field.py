"""B2133: the kept run again; the cost by hand; and what the page says."""
import pathlib, subprocess, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8"); sys.path.insert(0, str(HERE))
import one_field as O


def test_the_run_again():
    r = subprocess.run([sys.executable, "-B", str(HERE / "one_field.py")], capture_output=True, text=True, timeout=120); assert r.returncode == 0 and r.stdout == (HERE / "one_field_out.txt").read_text(encoding="utf-8")


def test_one_five_form_leaves_thirty_and_a_generator_does_not():
    """a form that is there leaves 6 + 24; without the form all 91 are left, so that the count is no accident of the program"""
    assert O.left([1.] * 14, [O.volume("re")])[:4] == (30, 6, 24, 0) and O.left([1.] * 14, [{}])[0] == 91


def test_an_even_number_of_directions_would_keep_the_hand():
    """the control: the same program, with two motions turned over and not three"""
    g = O.gammas(14); hand = np.eye(128)
    for x in g: hand = hand @ x
    two = g[1] @ g[2]; three = two @ g[3]; assert abs(two @ hand - hand @ two).max() < 1e-12 and abs(three @ hand + hand @ three).max() < 1e-12 and abs(np.trace(three)) < 1e-12


def test_the_cost_by_hand():
    """- K ((trace)^2 - |a|^2) / |a|^2"""
    a = np.random.default_rng(8).normal(size=(3, 3)); a = a + a.T; by_hand = lambda K: -K * (np.trace(a) ** 2 - np.sum(a * a)) / np.sum(a * a)
    for K in (-1, 1): assert abs(O.cost(a, K) - by_hand(K)) < 1e-12


def test_the_page():
    for s in ("the turn turns an odd number of directions over", "Here main told the author", "What would open it again", "0 of 19"): assert s in PAGE, s
