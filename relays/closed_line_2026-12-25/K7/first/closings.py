"""The two-sided closing N of a run, in SnapPy (package K7, first computation).  A helper for the other scripts.

N is the bundle 'b++' + w filled along the slope of T T: w is the word in L and R of the run done twice with the
letters exchanged after each P; the longitude l is the slope whose filling has first Betti number 1; the slope
of T T is the primitive slope that meets l once and whose translation on the cusp is perpendicular to l's.

Needs SnapPy (3.3.2 was used).  No data.
"""
import warnings
warnings.filterwarnings('ignore')
import pathlib
from math import gcd

import snappy

import words as W

H = pathlib.Path(__file__).resolve().parent
POSITIVE = 'all tetrahedra positively oriented'


def r6(x):
    return '%.6f' % (round(float(x), 6) + 0.0)


def cover_word(run):
    w, flip = '', False
    for c in W.letters(run) * 2:
        if c == 'P':
            flip = not flip
        else:
            w += 'R' if flip else 'L'
    return w


def slopes(M):
    """The longitude and the slope of T T of the one-cusped bundle, in SnapPy's framing."""
    cand = [(p, q) for p in range(0, 8) for q in range(-7, 8) if gcd(p, q) == 1 and (p > 0 or q > 0)]
    ls = []
    for s in cand:
        X = M.copy()
        X.dehn_fill(s, 0)
        if X.homology().betti_number() == 1:
            ls.append(s)
    if len(ls) != 1:
        raise ArithmeticError('the longitude was not found')
    l = ls[0]
    tr = M.cusp_neighborhood().translations(0)
    a, b = complex(tr[0]), complex(tr[1])
    ll = l[0] * a + l[1] * b
    cs = [(p, q) for p in range(0, 41) for q in range(-40, 41) if gcd(p, q) == 1 and (p > 0 or q > 0)
          and abs(p * l[1] - q * l[0]) == 1 and abs(((p * a + q * b) / ll).real) < 1e-7]
    if len(cs) != 1:
        raise ArithmeticError('the slope of T T was not found')
    return l, cs[0]


def bundle(run):
    """(the bundle, the longitude, the slope of T T)."""
    M = snappy.Manifold('b++' + cover_word(run))
    if M.num_cusps() != 1:
        raise ArithmeticError('the bundle has not one cusp')
    l, c = slopes(M)
    return M, l, c


def closing(run, high=False):
    """The bundle filled along T T, on the bundle's own triangulation."""
    M, l, c = bundle(run)
    N = snappy.ManifoldHP('b++' + cover_word(run)) if high else M.copy()
    N.dehn_fill(c, 0)
    return N


def stored_triangulations():
    """run -> the kept triangulation of N with every tetrahedron positively oriented (an isomorphism signature
    with its filling), read from positive_triangulations.tsv."""
    out = {}
    for line in (H / 'positive_triangulations.tsv').read_text().strip().split('\n')[1:]:
        f = line.split('\t')
        out[f[0]] = f[1]
    return out


def number_to_strings(z):
    """A SnapPy number as two decimal strings (real part, imaginary part)."""
    return str(z.real()).replace(' ', ''), str(z.imag()).replace(' ', '')
