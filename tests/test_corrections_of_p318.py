"""The corrections of P-318 that can be worked out again (2026-12-27): what the notes say is computed here, and the notes are there."""
import itertools
import pathlib
from fractions import Fraction

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SWAP = str.maketrans("LR", "RL")


def _first(w):
    return min(w[i:] + w[:i] for i in range(len(w)))


def _classes(most):
    words = {_first("".join(t)) for n in range(2, most + 1) for t in itertools.product("LR", repeat=n) if len(set(t)) == 2}
    return {w for w in words if not any(len(w) % d == 0 and w[:d] * (len(w) // d) == w for d in range(1, len(w)))}


def _page(arc):
    return next((ROOT / "frontier").glob(arc + "_*")).joinpath("FINDINGS.md").read_text(encoding="utf-8")


def test_fifty_five_of_the_745_words_are_their_own_mirror_image():
    words = _classes(12); turned = {w for w in words if _first(w.translate(SWAP)[::-1]) == w}; straight = {w for w in words if _first(w.translate(SWAP)) == w}
    assert (len(words), len(turned), len(straight), len(turned | straight)) == (745, 53, 13, 55)
    missed = sorted(straight - turned); assert missed == ["LLLRLLRRRLRR", "LLLRRLRRRLLR"]
    assert all(" ".join(w) in _page("B879") for w in missed) and "55" in _page("B1199")


def test_snappy_agrees_on_the_two_that_were_missed_and_on_a_word_that_is_not_one():
    snappy = pytest.importorskip("snappy")
    turns = lambda w: bool(snappy.Manifold("b++" + w).symmetry_group().is_amphicheiral())
    assert turns("LLLRLLRRRLRR") and turns("LLLRRLRRRLLR") and not turns("LLLRLRRR"[:-1])


def test_the_self_dual_surface_is_not_that_of_the_complete_structure():
    """kappa = x^2 + y^2 + z^2 - x y z - 2 in the traces, I the same in their halves less one"""
    for x, y, z in ((3, 3, 3), (1, 2, 5), (0, 4, -1)):
        kappa = x * x + y * y + z * z - x * y * z - 2; a, b, c = (Fraction(v, 2) for v in (x, y, z))
        assert a * a + b * b + c * c - 2 * a * b * c - 1 == Fraction(kappa - 2, 4)
    assert (Fraction(3 - 2, 4), Fraction(-2 - 2, 4)) == (Fraction(1, 4), -1) and "kappa = 3" in _page("B25")


def test_the_cubic_of_the_27_has_no_term_without_a_part_in_the_10():
    """under SO(10) and the U(1) beside it the 27 is 1 (4) + 10 (-2) + 16 (1); a term of the invariant cubic has the charge nought, and an even number of spinors"""
    q = {"1": 4, "10": -2, "16": 1}; terms = [t for t in itertools.combinations_with_replacement(q, 3) if sum(q[r] for r in t) == 0 and t.count("16") % 2 == 0]
    assert sorted(map(sorted, terms)) == [["1", "10", "10"], ["10", "16", "16"]] and all("10" in t for t in terms)
    assert "nought for every s and t" in _page("B1092") and "nought for every s and t" in _page("B1099")


def test_the_triplet_goes_with_the_doublet_at_every_flux():
    Q, D = (Fraction(1, 6), -1, 1), (Fraction(-1, 3), 2, -2)
    assert all(d == -2 * a for a, d in zip(Q, D))
    for flux in itertools.product((-2, 0, 3), repeat=3):
        w, v = sum(a * f for a, f in zip(Q, flux)), sum(d * f for d, f in zip(D, flux))
        assert all(v ** k == (-2) ** k * w ** k for k in (1, 2, 3))
    assert "ind(D) = (-2)^k ind(Q)" in _page("B1484")
