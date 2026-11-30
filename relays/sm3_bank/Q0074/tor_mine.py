"""m004's twisted torsions by Fox calculus on Riley's presentation (Wada's quotient det Phi(dR/dx) / det Phi(y - 1))."""
from fractions import Fraction as F
from itertools import product
import sympy as sp
import census_mine

t = sp.symbols("t")
W = census_mine.RELATOR


def fox_x(word, img):
    """Phi(dR/dx) with Phi(g) = t * img(g) (img a matrix), as a matrix polynomial in t"""
    n = img["x"].shape[0]
    total = sp.zeros(n, n)
    prefix = sp.eye(n)
    for ch in word:
        g = ch.lower()
        M = t * img[g] if ch == g else (t * img[g]).inv()
        if ch == "x":
            total += prefix
        elif ch == "X":
            total -= prefix * M
        prefix = prefix * M
    return total


def wada(img):
    num = sp.factor(sp.simplify(fox_x(W, img).det()))
    den = sp.factor(sp.simplify((t * img["y"] - sp.eye(img["y"].shape[0])).det()))
    return num, den, sp.factor(sp.simplify(num / den))


def normal(expr):
    """strip units c t^k from a polynomial (numerator over denominator kept)"""
    n, d = sp.fraction(sp.together(expr))
    def strip(p):
        P = sp.Poly(sp.expand(p), t)
        c = P.all_coeffs()
        while c and c[-1] == 0:
            c.pop()
        P = sp.Poly(c, t)
        return sp.expand(P.as_expr() / P.LC())
    return sp.factor(strip(n) / strip(d))


def quat_matrix(q):
    a, b, c, d = (sp.Rational(x.numerator, x.denominator) for x in q)
    return sp.Matrix([[a + b * sp.I, c + d * sp.I], [-c + d * sp.I, a - b * sp.I]])


def ad_su2(M):
    E = [sp.Matrix([[sp.I, 0], [0, -sp.I]]), sp.Matrix([[0, 1], [-1, 0]]), sp.Matrix([[0, sp.I], [sp.I, 0]])]
    Mi = M.inv()
    cols = []
    for e in E:
        Y = sp.simplify(M * e * Mi)
        cols.append([sp.simplify(-(Y * f).trace() / 2) for f in E])
    return sp.Matrix(cols).T


def ad_sl2(M):
    E = [sp.Matrix([[1, 0], [0, -1]]), sp.Matrix([[0, 1], [0, 0]]), sp.Matrix([[0, 0], [1, 0]])]
    Mi = M.inv()
    cols = []
    for e in E:
        Y = sp.expand(M * e * Mi)
        cols.append([Y[0, 0], Y[0, 1], Y[1, 0]])
    return sp.Matrix(cols).T
