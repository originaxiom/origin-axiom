"""B2136: the turn by hand on the amounts; one turn from Einstein's law; the flat control; the kept run; and the page."""
import pathlib, sys
from fractions import Fraction as Q
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8"); sys.path.insert(0, str(HERE))
import gravity_writes as G


def powers(r, s): n = r * r + r * s + s * s; return sorted((Q(-r * s, n), Q(s * (r + s), n), Q(r * (r + s), n)))


def test_a_turn_takes_the_smaller_from_the_larger():
    """the books' turn: the one that goes against, p, turns round, and the others lose twice as much of it: p -> -p/(1 + 2p), q -> (q + 2p)/(1 + 2p)"""
    for r, s in ((7, 3), (5, 4), (19, 2), (8, 5)):
        p = powers(r, s); d = 1 + 2 * p[0]; new = sorted((-p[0] / d, (p[1] + 2 * p[0]) / d, (p[2] + 2 * p[0]) / d)); assert new == powers(r - s, s) and sum(new) == 1 == sum(x * x for x in new) and sum(x < 0 for x in new) == 1


def test_one_turn_from_the_law():
    o, against, kept = G.run(3.3, turns=1); assert len(o) >= 2 and abs(o[1] - G.step(o[0])) < 1e-4 and kept < 1e-7


def test_a_flat_space_does_not_turn():
    o, _, _ = G.run(3.3, k=0.0, turns=1); assert len(o) == 1


def test_the_kept_run():
    L = (HERE / "gravity_writes_out.txt").read_text(encoding="utf-8").splitlines(); law = [l.split(":")[1].split() for l in L if l.startswith("u by Einstein")]; rule = [l.split(":")[1].split() for l in L if l.startswith("u by taking")]
    assert len(law) == 3 and law == rule and [len(x) - 1 for x in law] == [6, 5, 4] and any("control" in l and l.endswith("turns: 0") for l in L)
    for cell in L[-1].split("  "):
        if ":" in cell: a, b = cell.split("(")[0].split(":"); assert abs(float(a) - float(b)) < 0.05


def test_the_page():
    for s in ("Nobody had looked", "a scalar without weight ends it", "need not be, given gravity and an even spread", "0 of 19"): assert s in PAGE, s


def test_the_four_sober_sentences():
    import are_we_sure as W
    assert W.comes_back([1])[0] == 1 and W.comes_back([2, 1, 1])[0] == 4                                       # closed histories come back
    flat, empty = W.run(3.3, flux=1., n=1), W.run(3.3, n=1); assert len(flat) == 2 and abs(flat[1] - W.step(flat[0])) < 2e-3 and len(empty) == 1
    t = (HERE / "are_we_sure_out.txt").read_text(encoding="utf-8"); assert t.count("keeps to our rule: True") == 5 and "all three the same way: ended" in t

import re

def same(a, b):
    """the words alike, and the numbers but for the last digits: a residual at the level of rounding is another on another machine (the builder, row 2706)"""
    num = re.compile(r"[-+]?\d+\.?\d*(?:[eE][-+]?\d+)?"); x, y = [list(map(float, num.findall(s))) for s in (a, b)]
    return num.sub("#", a) == num.sub("#", b) and len(x) == len(y) and all(abs(p - q) <= 1e-6 + 2e-3 * abs(p) for p, q in zip(x, y))


def test_the_kept_output_is_what_the_program_says_now():
    """Review 104: until then only the kept file was read"""
    import os, subprocess
    env = dict(os.environ, VECLIB_MAXIMUM_THREADS="1", OMP_NUM_THREADS="1")
    for name in ('gravity_writes', 'are_we_sure', 'any_start'):
        out = subprocess.run([sys.executable, "-B", name + ".py"], cwd=HERE, env=env, capture_output=True, text=True, timeout=300)
        assert out.returncode == 0 and same(out.stdout, (HERE / (name + "_out.txt")).read_text(encoding="utf-8")), name
