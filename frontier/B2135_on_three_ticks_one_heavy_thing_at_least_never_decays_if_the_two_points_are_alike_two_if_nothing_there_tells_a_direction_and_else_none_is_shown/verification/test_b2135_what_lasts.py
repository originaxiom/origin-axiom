"""B2135: the shifts and the points by hand; the sorts; terms at a point that tell a direction and that do not; the kept run; and the page."""
import itertools, pathlib, sys
from fractions import Fraction as Q
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8"); sys.path.insert(0, str(HERE))
import what_lasts as W


def test_the_shifts_by_hand():
    """the images of the origin are the halves with an even number of ones; a shift keeps that set only if it is itself even"""
    even = {p for p in W.HALVES if sum(2 * x for x in p) % 2 == 0}; assert set(W.POINTS[0]) in (even, set(W.HALVES) - even) and len(W.POINTS) == 2
    assert len(W.KEEP) == 8 and set(W.STILL) == even and len(W.STILL) == 4


def test_a_quarter_does_not_do():
    s = (Q(1, 4), Q(0), Q(0)); assert not all(W.conj(s, g) in W.G for g in W.G)


def test_at_a_point_a_shift_is_a_half_turn():
    p = min(W.POINTS[0])
    for s in W.STILL[1:]:
        q = tuple((a + b) % 1 for a, b in zip(p, s)); assert q != p and any(W.do(g, p) == q and sorted(g[0]) == [-1, -1, 1] for g in W.G)


def test_the_sorts():
    one = [W.sort(k) for k in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]; assert len(set(one)) == 3 and all(any(t) for t in one)
    assert tuple((a + b) % 2 for a, b in zip(one[0], one[1])) == one[2] and not any(W.sort((1, 1, 1))) and not any(W.sort((0, 0, 0)))


def pairs(d, d2):
    """two fields with the same letters, pointing along the steps d and d2, joined at one point: are the joined waves of one sort?
    (a field along a step is nothing at the point unless the turn takes it over once more)"""
    f, h = W.waves((1, 0), d, 1, 1), W.waves((1, 0), d2, 1, 1); p = min(W.POINTS[0]); return [W.sort(k) == W.sort(q) for (k, a), (q, b) in itertools.product(f.items(), h.items()) if W.at(a, p) * W.at(b, p)]


def test_a_term_that_tells_a_direction_breaks_it_and_one_that_does_not_does_not():
    assert pairs(0, 0) and all(pairs(0, 0)) and pairs(0, 1) and not any(pairs(0, 1))


def test_the_kept_run():
    t = (HERE / "what_lasts_out.txt").read_text(encoding="utf-8"); assert "letters alike, directions alike                  64 |    0 |" in t and "letters alike, directions told apart             96 |   96 |" in t and "light ones are all of the plain sort: True" in t
    assert [l.rsplit(" ", 1)[1] for l in t.splitlines() if "things that last" in l] == ["1", "2", "3"]


def test_the_page():
    for s in ("one heavy thing at least", "stands on no list", "What it does not say", "That was wrong", "0 of 19"): assert s in PAGE, s

import re

def same(a, b):
    """the words alike, and the numbers but for the last digits: a residual at the level of rounding is another on another machine (the builder, row 2706)"""
    num = re.compile(r"[-+]?\d+\.?\d*(?:[eE][-+]?\d+)?"); x, y = [list(map(float, num.findall(s))) for s in (a, b)]
    return num.sub("#", a) == num.sub("#", b) and len(x) == len(y) and all(abs(p - q) <= 1e-6 + 2e-3 * abs(p) for p, q in zip(x, y))


def test_the_kept_output_is_what_the_program_says_now():
    """Review 104: until then only the kept file was read"""
    import os, subprocess
    env = dict(os.environ, VECLIB_MAXIMUM_THREADS="1", OMP_NUM_THREADS="1")
    for name in ('what_lasts',):
        out = subprocess.run([sys.executable, "-B", name + ".py"], cwd=HERE, env=env, capture_output=True, text=True, timeout=300)
        assert out.returncode == 0 and same(out.stdout, (HERE / (name + "_out.txt")).read_text(encoding="utf-8")), name
