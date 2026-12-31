"""B2147: the near neighbourhood of the sheet from the metric, with a plant; the way back; the source law; the page."""
import math, pathlib, subprocess, sys
import sympy as sp
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")


def run(*a): return subprocess.run([sys.executable, "-B", "near_the_sheet.py", *a], cwd=HERE, capture_output=True, text=True, timeout=300)


def test_the_near_neighbourhood_and_its_plant():
    o = run(); assert o.returncode == 0 and o.stdout.split() == (HERE / "near_the_sheet_out.txt").read_text(encoding="utf-8").split()
    assert "Ricci along the history: {2}  out of it: {3}  mixed all nothing: True" in o.stdout and run("plus").returncode != 0


def test_the_way_back_must_be_slow():
    """a factor e^(2u) over flat space, u' = -p, p = r^b: the least of Ricci over p/r, from the law for a changed scale, against the seat's three numbers"""
    for N, q in ((13, 10), (27, 24)):
        for b in (sp.Rational(-1, 2), sp.Integer(-1), sp.Integer(1)):
            u1, u2 = -1, -b                                        # at r = 1, first order in u: Ric = -(N-2) Hess u - (Lap u) g
            lap = u2 + (q - 1)*u1; got = (-(N - 2)*u2 - lap, -(N - 2)*u1 - lap, -lap)
            assert got == (q - 1 + (N - 1)*b, q - 1 + b + N - 2, q - 1 + b)
        assert q - 1 - (N - 1) < 0 < q - 1 - sp.Rational(1, 2)*(N - 1)


def test_a_ball_shaped_history_cannot_do_without_the_twist():
    """without the twist a field that is the same everywhere lowers the area: the second order is -3 V^2"""
    s, v = sp.symbols('s v'); assert sp.diff((1 - s**2*v**2)**sp.Rational(3, 2), s, 2).subs(s, 0) == -3*v**2


def test_the_page():
    for w in ("The physical seat's", "made to measure", "What it does not say", "Read by main alone", "0 of 19"): assert w in PAGE, w
