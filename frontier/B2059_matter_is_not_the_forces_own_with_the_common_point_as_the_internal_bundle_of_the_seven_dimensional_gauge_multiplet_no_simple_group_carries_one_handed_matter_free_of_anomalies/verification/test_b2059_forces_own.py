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
