"""P10's pair in our own two acts (docs/FALSIFIER_REGISTER.md, note of 2026-12-31): the program, its plant, the kept run, and the shares by hand."""
import pathlib, subprocess, sys
from fractions import Fraction as Q
HERE = pathlib.Path(__file__).resolve().parents[1] / "relays/main_2026-12-31_together"


def run(*a): return subprocess.run([sys.executable, "-B", "the_two_acts.py", *a], cwd=HERE, capture_output=True, text=True, timeout=300)


def test_the_run_and_its_plant():
    o = run(); assert o.returncode == 0 and o.stdout == (HERE / "the_two_acts_out.txt").read_text(encoding="utf-8")
    p = run("plant"); assert p.returncode == 1 and "two thirds: False" in p.stdout


def test_the_large_share_by_hand():
    """minus the tick turns three directions by a third about (1, -1, 1); the exchange tells (1, -1, 0) from the rest; their share is 2 x 2 over 3 x 2, and the two others have the rest alike, since the ring's two other lines are each other's mirror number"""
    a, b = (1, -1, 1), (1, -1, 0); tick = lambda v: (v[1], v[2], -v[0])
    assert tuple(-x for x in tick(a)) == a and sum(x * y for x, y in zip(a, b)) == 2
    dot = lambda u, v: sum(x * y for x, y in zip(u, v)); big = Q(dot(a, b) ** 2, dot(a, a) * dot(b, b)); assert big == Q(2, 3) and (1 - big) / 2 == Q(1, 6)
