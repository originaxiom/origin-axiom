"""B2110: the sizes under a push agree with themselves, counted by who meets whom; the curving is off just where the push has a source; a lump makes a cone; the chance is harmonic in a space as well."""
import hashlib, pathlib, sys
from math import cosh, log, pi, sinh, tanh
import pytest
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); PAGE = (HERE.parent/'FINDINGS.md').read_text(encoding='utf-8')
np = pytest.importorskip('numpy'); pytest.importorskip('scipy')
import chance as c, push as p
U = p.solve(p.bump)
def test_they_agree_with_themselves():
    for b in (0., .7, 1.8): assert abs(p.along(U, b) - p.met(U, b) - p.along(p.bump, b)) < 5e-5
    assert p.along(p.bump, 1.8) == 0 and p.along(U, 1.8) < -.04                                                                 # a way that never comes near the push has another size
    assert abs(p.along(p.bump, .7) - p.met(p.bump, .7) - p.along(p.bump, .7)) > .1                                             # and the push itself is not the answer
def test_where_the_curving_is_off():
    for r in (.5, 1., 1.4): assert abs(p.curving(U, r) - (p.curving(p.bump, r) - 2*p.bump(r))) < 1e-4 < abs(p.curving(U, r))
    for r in (1.6, 2., 3.): assert abs(p.curving(U, r)) < 1e-4 and abs(U(r)) > 1e-3
    assert '3.3262' in PAGE and abs(p.curving(U, .5) - 3.3262) < 1e-3
def test_the_push_in_the_counting():
    v = p.in_the_counting(p.bump)
    for b in (0., .7, 1.8): assert abs(p.along(v, b) - p.met(lambda r: v(r) - p.bump(r), b)) < 5e-5
    for r in (.5, 1., 1.6, 2.5): assert abs(p.curving(v, r) - 2*p.bump(r)) < 1e-4
    assert '2 e p(x)' in PAGE
def test_a_lump_makes_a_cone():
    """u is M times (cosh r ln coth(r/2) - 1)/(2 pi); a circle at the distance R has lost M sinh R of its length"""
    G = lambda r: (cosh(r)*log(1/tanh(r/2)) - 1)/(2*pi); sum_ = lambda r: sinh(r)*log(1/tanh(r/2))/(2*pi); h = 1e-4
    for r in (.4, 1.3, 2.5):
        assert abs((G(r + h) - 2*G(r) + G(r - h))/h**2 + (G(r + h) - G(r - h))/(2*h)/tanh(r) - 2*G(r)) < 1e-5 and abs((sum_(r + h) - sum_(r - h))/(2*h) - G(r)) < 1e-7
        assert abs(2*pi*(sinh(r)*G(r) - cosh(r)*sum_(r)) + sinh(r)) < 1e-12
def test_the_chance_in_a_space():
    for r in (.3, 1., 1.7): assert abs(c.in_a_space(r) - (1 - tanh(r))) < 1e-3 and abs(c.in_a_plane(r) - 2/pi*np.arctan(1/sinh(r))) < 1e-3
def test_the_sealed_page():
    assert hashlib.sha256((HERE/'sealed'/'WHAT_A_PUSH_DOES.md').read_bytes()).hexdigest() == '4bd2d861f8f5efef0f61c744c6223fa073d8b06ce40ab97ce4998c77f4368b82'
