"""The second part of P-318's corrections (2026-12-27): what the notes say is worked out here."""
import importlib.util
import json
import pathlib

import mpmath as mp
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
arc = lambda a: next((ROOT / "frontier").glob(a + "_*"))


def _coefficients(most):
    """of eta(2t)^3 eta(6t)^3 = q prod (1 - q^2n)^3 (1 - q^6n)^3, the first at 1"""
    c = [1] + [0] * most
    for k in [m for n in range(1, most + 1) for m in (2 * n, 6 * n) for _ in range(3) if m <= most]:
        for i in range(most, k - 1, -1): c[i] -= c[i - k]
    return [0] + c


def _L(a, s):
    """by the functional equation, weight 3, level 12, sign plus"""
    A = 2 * mp.pi / mp.sqrt(12)
    return sum(a[n] * (mp.gammainc(s, A * n) / (A * n) ** s + mp.gammainc(3 - s, A * n) / (A * n) ** (3 - s)) for n in range(1, 60) if a[n]) * A ** s / mp.gamma(s)


def test_the_first_coefficient_of_the_harmonic_wave_is_pi_over_an_l_value():
    with mp.workdps(25):
        a = _coefficients(400); assert a[1:14] == [1, 0, -3, 0, 0, 0, 2, 0, 9, 0, 0, 0, -22]
        assert abs(_L(a, 5) - sum(mp.mpf(a[n]) / mp.mpf(n) ** 5 for n in range(1, 401))) < mp.mpf(10) ** -9                      # the sign and the level are right
        value, gamma = mp.pi / _L(a, 2), 2 ** (mp.mpf(17) / 3) * mp.pi ** 3 / mp.gamma(mp.mpf(1) / 3) ** 6; omega = mp.gamma(mp.mpf(1) / 3) ** 3 / (2 ** (mp.mpf(4) / 3) * mp.pi)
        assert abs(value - gamma) < mp.mpf(10) ** -18 and abs(gamma - 8 * mp.pi / omega ** 2) < mp.mpf(10) ** -18
        assert abs(mp.quad(lambda u: 2 / mp.sqrt(3 + 3 * u * u + u ** 4), [0, 1, 10, mp.inf]) - omega) < mp.mpf(10) ** -12                # dx / sqrt(x^3 - 1) from 1 on, x = 1 + u^2
        kept = json.loads((arc("B1295") / "verification" / "cusp_coefficient.json").read_text())["c0"]["value_imag"]
        assert abs(abs(mp.mpf(repr(kept))) - value) < mp.mpf(10) ** -12


def test_the_gap_of_b172_does_not_have_the_label_it_was_given():
    """a short run of the arc's new script: a tenth of the phases, and still more than fifty errors off"""
    p = arc("B172") / "verification" / "the_label_of_the_gap.py"; spec = importlib.util.spec_from_file_location("the_label_of_the_gap", p); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    v, e = m.density(2.3891, M=6000, times=4); w = (3 * m.g - 3 * m.s) % 1; c, _ = m.density(2.5189, M=6000, times=1)
    assert abs(v - 0.6116258) < 5e-6 and abs(v - w) > 1e-4 and abs(v - w) > 20 * e and abs(c - m.g) < 1e-6


def test_both_letters_at_once_come_as_often_as_the_product():
    np = pytest.importorskip("numpy"); g, s = (5 ** .5 - 1) / 2, 2 ** .5 - 1; n = np.arange(1, 1_000_001)
    both = (((n * g) % 1 >= 1 - g) & ((n * s) % 1 >= 1 - s)).mean(); assert abs(both - g * s) < 2e-4


def test_the_deeper_blocks_of_the_full_census_are_one_cusped():
    snappy = pytest.importorskip("snappy"); full, one = snappy.OrientableCuspedCensus, snappy.OrientableCuspedCensus(num_cusps=1)
    for at, first, other in ((20000, "o9_02339", "o9_03172"), (80000, "o10_018089", "o10_021213")):
        block = full[at:at + 800]; assert all(M.num_cusps() == 1 for M in block) and (full[at].name(), one[at].name()) == (first, other)
