"""B2139: light brakes, dust pushes, empty runs; the first law is kept; the page."""
import pathlib, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8"); sys.path.insert(0, str(HERE))
import comes_to_rest as C


def test_light_brings_to_rest():
    t, y = C.run(1, 0, until=1e10); assert np.max(np.abs(y[5:8, -1])) * t[-1] < 1e-4 and np.max(np.abs(y[1:4, -1] - y[1:4, -2])) < 1e-3 and abs(y[4, -1] * t[-1] - .5) < 1e-3


def test_dust_pushes_all_alike():
    t, y = C.run(0, 1, until=1e10); assert np.allclose(y[5:8, -1] * t[-1], 1 / 3, atol=2e-3) and abs(y[4, -1] * t[-1] - 1 / 3) < 2e-3


def test_empty_goes_on_and_keeps_the_first_law():
    t, y = C.run(0, 0, until=1e10); H, K = y[4, -1] * t[-1], y[5:8, -1] * t[-1]; p = np.array([H] * 3 + list(K)); p = p / p.sum(); assert abs((p * p).sum() - 1) < 1e-6 and np.max(np.abs(K)) > .5


def test_the_page():
    for w in ("come to rest by themselves", "It is no solution", "Read by nobody yet", "light is not enough for today", "0 of 19"): assert w in PAGE, w
