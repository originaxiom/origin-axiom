"""B2057's checks: the sealed expectation byte for byte; matter's symmetry about the edge and its curvature there; the bosons' slope, a planted wrong trace turning it round; the lowest points; the output."""
import hashlib
import importlib.util
import pathlib

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("b2057_edge_energy", HERE / "edge_energy.py")
ee = importlib.util.module_from_spec(spec); spec.loader.exec_module(ee)


def test_the_sealed_expectation():
    f = HERE / "sealed" / "THE_EDGE_EXPECTED.md"
    assert hashlib.sha256(f.read_bytes()).hexdigest() == "aa87197f2d8004fe49add079243b5cc591dc1242528c926f47282b884766d162" and "So I expect: IN PART" in f.read_text(encoding="utf-8")


def test_matter_cannot_tell_the_sides():
    even, odd = ee.lattice(1.3, 7, 20, 30, 60); x = np.linspace(0, 0.5, 41)
    F = lambda p: ee.matter(np.asarray(p, float), even)
    assert np.abs(F(x) - F(0.5 - x)).max() < 1e-9 and np.abs(F(x) - F(-x)).max() < 1e-9 and F([0.25])[0] > F([0.24])[0]
    first = np.array([0, 1.0]); e = 1e-4; G = lambda p: ee.matter(np.asarray(p, float), first) / 2
    assert abs((G([0.25 + e]) + G([0.25 - e]) - 2 * G([0.25]))[0] / e / e + 72 * (4 * np.pi) ** 2) < 5 and abs(G([0.2])[0] + 5.545) < 1e-3


def test_the_bosons_push_into_the_range():
    even, odd = ee.lattice(0.8, 7, 20, 30, 60); e = 1e-5
    slope = lambda o: float((ee.bosons(np.array([0.25 + e]), even, o, 7) - ee.bosons(np.array([0.25 - e]), even, o, 7))[0] / 2 / e)
    assert slope(odd) > 0 and slope(-odd) < 0                                              # a planted wrong sign of the reflection's trace would push the other way
    assert abs(float((ee.bosons(np.array([0.25 + e]), even, odd, 4) - ee.bosons(np.array([0.25 - e]), even, odd, 4))[0])) < 1e-9


def test_the_lowest_points():
    grid = np.arange(0, 720) / 720.0; even, odd = ee.lattice(0.5, 7, 20, 30, 60)
    F, G = (lambda x: ee.matter(x, even)), (lambda x: ee.bosons(x, even, odd, 7))
    assert np.allclose(ee.lowest(F, grid), [0.2, 0.3, 0.7, 0.8])
    for w in (0.1, 1.0, 20.0): assert np.allclose(ee.lowest(lambda x: w * F(x) + G(x), grid), [0.2, 0.8])


def test_the_output():
    t = (HERE / "edge_energy_out.txt").read_text().splitlines()
    seven, four = [l for l in t if l.startswith("p = 7")], [l for l in t if l.startswith("p = 4")]; assert len(seven) == len(four) == 6
    assert all("lowest at 1/5 3/10 7/10 4/5 | SU(5)'s other bosons" in l for l in seven + four)
    assert all(l.endswith("from 0.05 to 50: lowest at 1/5 4/5") for l in seven) and all(l.endswith("lowest at 1/5 3/10 7/10 4/5") for l in four)
    assert "phi = 1/5 : Q +, u +, d +, e +, L +" in t and "phi = 3/10: Q +, u -, d -, e -, L +" in t
