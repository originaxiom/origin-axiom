"""B2059's checks: the numbers of roots; the controls, both ways; the groups to rank 4 afresh; the hands against a direct count at a random place; the long run by its output."""
import importlib.util
import pathlib
import re

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("b2059_forces_own", HERE / "forces_own.py")
fo = importlib.util.module_from_spec(spec); spec.loader.exec_module(fo)


def test_the_roots():
    want = {"A4": 20, "B3": 18, "C3": 18, "D4": 24, "G2": 12, "F4": 48, "E6": 72, "E7": 126, "E8": 240}
    for g, n in want.items():
        C = fo.positive(g); assert 2 * len(C) == n == len(fo.roots(g)) and (C >= 0).all() and C.shape[1] == int(g[1:])


def test_the_controls():
    assert list(fo.controls().values()) == [True, True, False, False]


def test_the_small_groups_afresh():
    for g in ("A1", "A2", "A3", "B2", "C3", "G2", "D4", "F4"):
        name, n, seen, hand, good = fo.study(g); r = int(g[1:]); assert seen == 2 ** r * (2 ** (r + 1) - 1) and hand > 0 and good == 0


def test_the_signs_at_random_places():
    rng = np.random.default_rng(5); C = fo.positive("E6")
    for _ in range(200):
        a = np.mod(C @ rng.uniform(0, 1, 6), 1.0); s = np.sign(np.sin(2 * np.pi * a)); assert (s == np.where(a < 0.5, 1, -1)).all() and not fo.free(s, C)


def test_the_output():
    t = (HERE / "forces_own_out.txt").read_text(); assert len(re.findall(r"free of anomalies: 0$", t, re.M)) == 30 and "29 groups, 607282 positions, free of anomalies: 0" in t
    assert "the 16 of Spin(10) yes, 10 + 5bar of SU(5) yes, 10 + 5 of SU(5) no, 10 alone no" in t


def test_the_three_lines_for_every_rank():
    """agy-exp's M94: beta(t) (beta(t)^2 - 1/4) is negative for every field that stands, so the two sums cannot both vanish; main's own code, exact"""
    import subprocess, sys, pathlib
    here = pathlib.Path(__file__).resolve().parent; r = subprocess.run([sys.executable, "-B", str(here / "any_rank.py")], capture_output=True, text=True, timeout=300)
    assert r.returncode == 0 and r.stdout == (here / "any_rank_out.txt").read_text(encoding="utf-8") and "0 have both sums 0" in r.stdout and "the sum is negative at each" in r.stdout


def test_never_three():
    """P-954: whole or parted, one point or two: never three families of the force's own matter; and the count can say three"""
    import subprocess, sys
    r = subprocess.run([sys.executable, "-B", str(HERE / "never_three.py")], capture_output=True, text=True, timeout=300); assert r.returncode == 0 and r.stdout == (HERE / "never_three_out.txt").read_text(encoding="utf-8")
    for l in r.stdout.splitlines(): a, b = l.split("; with any square "); assert "3.0" not in a and " 3," not in a and "3.0" in b and l.endswith("are [1.0]")


def test_never_three_with_an_axis():
    """the rule and the count again, the plant, and the four by hand: three quarters make the fourth one too"""
    import pathlib, subprocess, sys
    from fractions import Fraction as Q
    here = pathlib.Path(__file__).resolve().parent; run = lambda *a: subprocess.run([sys.executable, "-B", "never_three_with_an_axis.py", *a], cwd=here, capture_output=True, text=True, timeout=300)
    o = run(); assert o.returncode == 0 and o.stdout == (here / "never_three_with_an_axis_out.txt").read_text(encoding="utf-8")
    assert run("plant").returncode == 1
    assert (-3 * Q(1, 4)) % 1 == Q(1, 4) and (3 * Q(1, 4) + Q(3, 4)) % 1 == Q(1, 2)


def test_the_state_and_the_axis():
    """after sm3's break: the run, its plant, sm3's case by hand, and the page says that it was wrong"""
    import subprocess, sys
    from fractions import Fraction as Q
    from itertools import combinations
    run = lambda *a: subprocess.run([sys.executable, "-B", "state_and_axis.py", *a], cwd=HERE, capture_output=True, text=True, timeout=300)
    o = run(); assert o.returncode == 0 and o.stdout == (HERE / "state_and_axis_out.txt").read_text(encoding="utf-8") and run("plant").returncode == 1
    hand = lambda x: (Q(1, 8) < x % 1 < Q(3, 8)) - (Q(5, 8) < x % 1 < Q(7, 8)); u = [Q(1, 3)] * 3 + [Q(0)] * 2
    assert sum(u) == 1 and sum(map(hand, u)) == 3 == sum(hand(a + b) for a, b in combinations(u, 2))
    t = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8"); assert "It is false, and sm3 has broken it" in t and "three only with an axis that is put in" in t


def test_no_circle_left():
    """main's search again, three dimensions and the control; the kept run has the eight of four, all nought"""
    import sys
    sys.path.insert(0, str(HERE)); import no_circle_left_main as N
    n, tab = N.search(8, 2, 40); assert {(k[0], k[1]) for k in tab} == {((1, 7), (3, 5)), ((3, 5), (1, 7))}
    n, tab = N.search(12, 3, 40); assert n == 17 and {k[:3] for k in tab} == {((0, 4, 8), (0, 4, 8), 0.0)}
    kept = (HERE / "no_circle_left_main_out.txt").read_text(encoding="utf-8").splitlines(); four = [l for l in kept if l.count(",") > 5 and "in 1/12" in l]; assert len(four) == 8 and all("V +0, V with V +0" in l for l in four)


def test_why_none_leaves_three():
    """sm3's six steps by main's own program: the hand sits on what l leaves alone; evenly spaced phases never give more than one; with the axis six only a sixth three times over; points alike, none free"""
    import sys
    sys.path.insert(0, str(HERE)); import no_circle_never_three as W
    assert W.first(8, 2, 20) and W.first(12, 3, 20) and not W.bad and max(W.second().values()) == 1
    assert W.third(4) == [] and W.third(12) == [(2, 2, 2)] and W.third(20) == [(3, 3, 3), (3, 3, 4)] and all(W.fourth(2 * n)[1:] == (e, []) for n, e in ((2, 6), (6, 140)))
    kept = (HERE / "no_circle_never_three_out.txt").read_text(encoding="utf-8"); assert kept.rstrip().endswith("all as sm3 has it") and "{(0, 0.0): " in kept.splitlines()[2] and "dimensions 4" in kept.splitlines()[2]


def test_which_sum_fails():
    run = lambda *a: subprocess.run([sys.executable, "-B", "which_sum_fails.py", *a], cwd=HERE, capture_output=True, text=True, timeout=120)
    import subprocess, sys
    o = run(); assert o.returncode == 0 and o.stdout == (HERE / "which_sum_fails_out.txt").read_text(encoding="utf-8") and "the known forces balance" in o.stdout and run("plant").returncode == 1
