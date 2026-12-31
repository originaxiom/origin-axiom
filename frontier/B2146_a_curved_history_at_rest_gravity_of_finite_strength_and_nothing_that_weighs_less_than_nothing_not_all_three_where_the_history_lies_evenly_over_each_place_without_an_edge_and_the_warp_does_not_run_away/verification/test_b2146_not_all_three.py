"""B2146: the step from the metric, with its controls; the inequality that ends the proof; the two spaces that have two of the three; the page."""
import pathlib, sys
import sympy as sp
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8"); sys.path.insert(0, str(HERE))
import the_step as T


def test_the_step_and_its_controls():
    assert T.step() == 0 and T.step(0) == 0 and "with the curving where there is none: False" in (HERE / "the_step_out.txt").read_text(encoding="utf-8")


def test_two_of_the_three():
    """in the plain frame, one line z, u = 1/f, density D = e^(7 A) f^3: the web seat's cheaper door has the ray and no finite content; f = c z^(1/2) has both rays' room and an end"""
    z = sp.symbols('z', positive=True)
    ray = lambda f, D: sp.simplify(sp.diff(D * sp.diff(sp.log(1 / f), z), z) / D - 2 / f**2)
    f = z / sp.sqrt(2); A = -sp.log(z); D = sp.exp(6 * A) * f**3                             # dr^2 + e^(2r) flat + 1/2 history, z = e^(-r); four further directions: n + 2 = 6
    assert sp.simplify(ray(f, D)) == 0 and sp.integrate(D, (z, 0, 1)) == sp.oo
    c = sp.symbols('c', positive=True); f = c * sp.sqrt(z); D = sp.exp(-sp.Rational(3, 5) * sp.log(z)) * f**3
    r = sp.simplify(ray(f, D) * z**2); assert sp.simplify(r.subs(z, sp.Rational(1, 100)).subs(c, 10)) > 0 and sp.integrate(D, (z, 0, 1)).is_finite is not False


def test_the_page():
    for s in ("The web seat's", "**No loops, no line and no saddle enter.**", "What is left open", "with an edge", "0 of 19"): assert s in PAGE, s
