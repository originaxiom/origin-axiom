"""B1223's lock (M227; its verification folder was empty): the cubic's S3 acts trivially on the object's three faces.
K = Q[x]/(x^3 - 12x - 5) is irreducible with a discriminant that is not a square, so its Galois closure has group S3 and
one quadratic subfield, Q(sqrt(disc)). The faces are Q(sqrt-3), Q(sqrt5), Q(sqrt-15). If Q(sqrt(disc)) is none of them,
the two fields meet in Q and the group of the compositum is S3 x V4, direct; triality would need V4 x| S3 = S4.
The control: x^3 - 2 has the resolvent Q(sqrt-3), a face, and the same check sees it."""
import glob, json, pathlib
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
ARC = pathlib.Path(glob.glob(str(ROOT / "frontier" / "B1223_*"))[0])
FACES = {-3, 5, -15}


def resolvent(coeffs):
    sympy = pytest.importorskip("sympy")
    x = sympy.symbols("x")
    f = sympy.Poly(sum(c * x ** i for i, c in enumerate(reversed(coeffs))), x)
    d = int(sympy.discriminant(f))
    sq = 1
    for p, e in sympy.factorint(d).items():      # the sign stays as the factor -1
        if e % 2:
            sq *= p
    return f.is_irreducible, d, sq, sympy.sqrt(d).is_integer


def test_the_cubics_resolvent_is_no_face():
    irreducible, d, sq, square = resolvent([1, 0, -12, -5])
    assert irreducible and d == 6237 and not square and sq == 77
    assert sq not in FACES


def test_the_control_a_cubic_whose_resolvent_is_a_face():
    irreducible, d, sq, square = resolvent([1, 0, 0, -2])
    assert irreducible and d == -108 and not square and sq == -3
    assert sq in FACES


def test_the_page_says_what_is_made_again():
    page = (ARC / "FINDINGS.md").read_text(encoding="utf-8")
    assert "6237 = 3⁴·7·11" in page and "ℚ(√77)" in page and "Direct ≠ semidirect" in page
    assert json.loads((ARC / "arc_verdict.json").read_text(encoding="utf-8"))["verdict"] == "NEGATIVE"
