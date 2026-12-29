"""B2126: the exact form on random tables, the short form where masses lie far apart, and the control. No measured number."""
import importlib.util
import pathlib

import numpy as np

p = pathlib.Path(__file__).resolve().parent / "what_is_ours_in_the_long_relation.py"
s = importlib.util.spec_from_file_location(p.stem, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)


def test_three_points_on_a_line_and_the_control():
    good, moved = [], []
    for _ in range(300):
        a, t, l = m.things(*m.draw(2))
        if a[0] <= 0 or l[0] <= 0: continue
        good.append(m.line(a, t, l)); moved.append(m.line(a, t, l * np.array([1.2, .8, 1.1])))
    assert len(good) > 100 and max(good) < 1e-3 and np.median(moved) > .05


def test_far_apart_one_line_and_one_side():
    off, side = [], []
    for _ in range(600):
        a, t, l = m.things(*m.draw(5))
        if a[0] <= 0 or l[0] <= 0: continue
        off.append(m.far(a, t, l)); side.append((l[0] - a[0]) * (l[1] - a[1]) > 0)
    assert len(off) > 100 and np.median(off) < .01 and np.mean(side) > .98


def test_the_plain_theory_says_nothing_of_the_shares():
    """partners that weigh the same: every r_i is nothing, so that any shares keep the relation; partners that do not: they are not all nothing"""
    a = np.array([1e-4, 1e-2, 1.]); r = lambda l: [np.prod(l - a[i]) / np.prod(np.delete(a, i) - a[i]) for i in range(3)]
    assert r(a) == [0, 0, 0] and min(map(abs, r(a * np.array([1.5, 1.5, 1.5])))) > 1e-5


def test_a_term_that_is_added_takes_a_no_away_and_a_small_one_does_not():
    """sm3's: it hangs on the lightest d-kind and on nothing heavier"""
    q = pathlib.Path(__file__).resolve().parent / "what_is_added.py"; s2 = importlib.util.spec_from_file_location(q.stem, q); w = importlib.util.module_from_spec(s2); s2.loader.exec_module(w)
    assert w.lost(0, 300) == 0 and w.lost(.1, 600) < 1 and w.lost(3, 600) > 20


def test_what_the_points_can_bring_does_no_harm_where_any_table_does():
    """the SM seat's (M146): the allowed form against any table, which is the control; and a row of its own does harm once it is like the row"""
    q = pathlib.Path(__file__).resolve().parent / "what_the_points_can_bring.py"; s3 = importlib.util.spec_from_file_location(q.stem, q); w = importlib.util.module_from_spec(s3); s3.loader.exec_module(w)
    assert w.looks_like_a_no(3, "any", 1500) > 50 and w.looks_like_a_no(3, "allowed", 1500) < 2 and w.looks_like_a_no(1, "row", 1500) > 100 and w.looks_like_a_no(.03, "row", 1500) < 5


def test_a_letter_that_is_added_or_taken_without_counting_joins_two_alike():
    """the SM seat's (M151): in whole numbers, for two tens, for a ten and a five-bar, for the neutral one; and with a count of the letters in it not (the control)"""
    q = pathlib.Path(__file__).resolve().parent / "does_not_count.py"; s4 = importlib.util.spec_from_file_location(q.stem, q); w = importlib.util.module_from_spec(s4); s4.loader.exec_module(w)
    assert len(w.law("plain")) == 10 and all(map(w.alike, w.law("plain"))) and not any(map(w.alike, w.law("counts")))
    for a, b in ((2, 2), (2, 4), (0, 4)): assert w.split("plain", a, b) and all(w.split("plain", a, b))


def test_a_term_at_a_point():
    """a weight at a point multiplies: the lightest pair comes apart by a part of the term, the same for a lightest of 1e-2 and of 1e-5"""
    import pathlib, re, subprocess, sys
    here = pathlib.Path(__file__).resolve().parent; r = subprocess.run([sys.executable, "-B", str(here / "a_term_at_a_point.py")], capture_output=True, text=True, timeout=120); assert r.returncode == 0
    got = [[float(x) for x in re.findall(r": (\d\.\de-\d\d)", l)] for l in r.stdout.splitlines() if l.strip().startswith("term")]; assert len(got) == 6 and all(len(g) == 4 for g in got)
    for eps, g in zip((1e-1, 1e-2, 1e-3) * 2, got): assert all(.1 * eps < x < .7 * eps for x in g), (eps, g)
