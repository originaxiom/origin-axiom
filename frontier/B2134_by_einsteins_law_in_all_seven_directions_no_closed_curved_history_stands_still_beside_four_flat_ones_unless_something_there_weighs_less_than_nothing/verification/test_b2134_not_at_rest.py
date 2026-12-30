"""B2134, section 8: what a ray sees beside a size that runs, by hand from the sizes; the edge; the kept run; and the page."""
import math, pathlib
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")


def ray(L, a, t, k, h=1e-4):
    """a ray along the history: R_tt + R_yy for sizes a (three times, flat) and L (three times, curved by k)"""
    d = lambda f: (f(t + h) - f(t - h)) / (2 * h) / f(t); s = lambda f: (f(t + h) - 2 * f(t) + f(t - h)) / h ** 2 / f(t)
    return -3 * s(a) - 3 * s(L) + s(L) + 2 * d(L) ** 2 + 3 * d(L) * d(a) + 2 * k / L(t) ** 2


def test_the_ray_is_the_second_change_of_the_logarithm():
    one = lambda t: 1.0
    for L in (lambda t: 1 + t * t / 3, lambda t: 2 + math.sin(t), lambda t: math.exp(t / 2)):
        h = 1e-4; t = 0.7; two = (math.log(L(t + h)) - 2 * math.log(L(t)) + math.log(L(t - h))) / h ** 2; assert abs(ray(L, one, t, -1) + 2 * two + 2 / L(t) ** 2) < 1e-5


def test_on_the_edge_and_the_control():
    one = lambda t: 1.0
    for L in (lambda t: t, lambda t: math.sin(t), lambda t: math.sinh(t)): assert abs(ray(L, one, 0.8, -1)) < 1e-5
    assert ray(lambda t: 1.0, one, 0.8, -1) < -1.9 and ray(lambda t: 1.0, one, 0.8, 1) > 1.9          # a round one may rest


def test_ours_would_have_to_be_braked():
    """the history at rest, ours of size a: allowed only if 3 a''/a is at most - 2/(L L)"""
    assert ray(lambda t: 1.0, lambda t: math.exp(t / 5), 0.8, -1) < 0 and ray(lambda t: 1.0, lambda t: math.cos(0.9 * t), 0.3, -1) > 0


def test_the_kept_run():
    t = (HERE / "not_at_rest_out.txt").read_text(encoding="utf-8"); assert "along the history = -2 [ (ln L)'' + 1/L^2 ]: True" in t and "0.000: falls in after 1.57" in t and "1.000: still there" in t


def test_the_page():
    for s in ("## 8. The wall does not need the rest", "falls in, or it has always grown", "What this leaves open"): assert s in PAGE, s

import sys

import re

def same(a, b):
    """the words alike, and the numbers but for the last digits: a residual at the level of rounding is another on another machine (the builder, row 2706)"""
    num = re.compile(r"[-+]?\d+\.?\d*(?:[eE][-+]?\d+)?"); x, y = [list(map(float, num.findall(s))) for s in (a, b)]
    return num.sub("#", a) == num.sub("#", b) and len(x) == len(y) and all(abs(p - q) <= 1e-6 + 2e-3 * abs(p) for p, q in zip(x, y))


def test_the_kept_output_is_what_the_program_says_now():
    """Review 104: until then only the kept file was read"""
    import os, subprocess
    env = dict(os.environ, VECLIB_MAXIMUM_THREADS="1", OMP_NUM_THREADS="1")
    for name in ('not_at_rest',):
        out = subprocess.run([sys.executable, "-B", name + ".py"], cwd=HERE, env=env, capture_output=True, text=True, timeout=300)
        assert out.returncode == 0 and same(out.stdout, (HERE / (name + "_out.txt")).read_text(encoding="utf-8")), name
