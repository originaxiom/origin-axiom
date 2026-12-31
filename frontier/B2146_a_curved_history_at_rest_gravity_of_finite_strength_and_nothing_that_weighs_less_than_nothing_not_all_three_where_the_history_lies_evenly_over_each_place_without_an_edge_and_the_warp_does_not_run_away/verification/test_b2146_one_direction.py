"""B2146, Theorem B: both steps from the metric, for a flat and a round thing beside, with two plants, and the exact space that shows what each condition is for."""
import pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent


def test_both_steps_the_example_and_two_plants():
    P = [subprocess.Popen([sys.executable, "-B", "one_direction_any_warp.py", *a], cwd=HERE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True) for a in ([], ["two"], ["rate"])]
    out = [p.communicate(timeout=600)[0] for p in P]
    assert P[0].returncode == 0 and out[0].split() == (HERE / "one_direction_any_warp_out.txt").read_text(encoding="utf-8").split()
    assert P[1].returncode != 0 and P[2].returncode != 0


def test_the_gain_is_at_least_a_third():
    import sympy as sp
    v = sp.symbols('v', real=True)
    for share in (sp.Rational(1, 2), sp.Rational(3, 4), sp.Integer(1)): assert sp.minimum(1 - 2*v + 3*share*v**2, v) >= sp.Rational(1, 3)
    assert sp.minimum(1 - 2*v + 3*sp.Rational(1, 4)*v**2, v) < 0                                  # too near the start it is none, so the first stretch is put into a constant


def test_the_page_says_who_read_what():
    p = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")
    for s in ("read hostilely by the physical seat", "all round", "B2147"): assert s in p, s
