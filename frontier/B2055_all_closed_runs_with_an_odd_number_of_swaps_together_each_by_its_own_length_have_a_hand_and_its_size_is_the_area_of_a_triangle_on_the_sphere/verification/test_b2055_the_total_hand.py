"""B2055's checks: the sum over the runs against the area at three angles, quickly; a planted wrong triangle refused; the area from the three
directions and at its two ends; the long table by its output."""
import importlib.util
import pathlib
import re

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("b2055_total_hand", HERE / "total_hand.py")
th = importlib.util.module_from_spec(spec); spec.loader.exec_module(th)


def test_the_runs_against_the_area():
    for a in (0.40, 0.60, 0.75):
        e, tail, n = th.eta(a * np.pi, 200)
        assert abs(abs(e) - th.area(a * np.pi)) < 2e-5, (a, e)
        wrong = float(np.arccos((1.5 - np.cos(a * np.pi)) / np.sqrt(3 * (1 - np.cos(a * np.pi)))) / np.pi) if a > 0.5 else 0.5      # v1 v3 = +1/2, a planted fault
        assert abs(abs(e) - wrong) > 1e-2


def test_the_area_itself():
    for a in np.linspace(0.17, 0.83, 23):
        assert abs(th.area(a * np.pi) - th.area_from_directions(a * np.pi)) < 1e-9
    assert abs(th.area(np.pi / 4) - 5 / 8) < 1e-12 and abs(th.area(3 * np.pi / 4) - 1 / 8) < 1e-12
    assert abs(th.area(np.pi / 6 + 1e-9) - 1) < 1e-3 and th.area(5 * np.pi / 6 - 1e-9) < 1e-3                      # once round at one end, closed at the other


def test_the_output():
    t = (HERE / "total_hand_out.txt").read_text()
    rows = re.findall(r"A = ([0-9.]+) pi: from the runs ([+-][0-9.]+)   from the area ([0-9.]+)", t)
    assert len(rows) == 12 and all(abs(abs(float(e)) - float(w)) < 1e-4 for _, e, w in rows)
    assert float(re.search(r"largest difference in size, at 12 angles: ([0-9.e+-]+)", t).group(1)) < 1e-4
