"""What has which of the four signs? B2124, section 7; main's own; exact, no size.
The add: a -> a, b -> a + b. The exchange: a <-> b. A thing has the signs (s, e) if the add multiplies it by s and the exchange by e.
1. joint states of two records: commuting ones give the polynomials in a and b, anticommuting ones 1, (a, b) and the area a b.
2. the three signs that two records can carry besides none, moved by the add and by the exchange.
3. one piece of matter with such a sign, two, or three pieces of unlike signs."""
from itertools import combinations, permutations
from math import comb
import sympy as sp

SIGNS = ((-1, 1), (1, -1), (-1, -1))
ANTI = {0: (sp.Matrix([[1]]), sp.Matrix([[1]])), 1: (sp.Matrix([[1, 1], [0, 1]]), sp.Matrix([[0, 1], [1, 0]])), 2: (sp.Matrix([[1]]), sp.Matrix([[-1]]))}
SIDES = {'nothing': (1, 1), 'area': (1, -1), 'order of the three signs': (-1, -1), 'area and order': (-1, 1)}


def commuting(k):
    add, ex = sp.zeros(k + 1), sp.zeros(k + 1)
    for i in range(k + 1):
        for j in range(i + 1): add[i - j, i] += comb(i, j)
        ex[k - i, i] = 1
    return add, ex


def moved():
    """the two moves on the three signs"""
    out = []
    for f in (lambda c: (c[0], c[0] * c[1]), lambda c: (c[1], c[0])):
        m = sp.zeros(3)
        for i, c in enumerate(SIGNS): m[SIGNS.index(f(c)), i] = 1
        out.append(m)
    return out


def together(m, k):
    """what a move does to k unlike ones taken together, an exchange of two of them counting minus"""
    c = list(combinations(range(m.rows), k)); return sp.Matrix(len(c), len(c), lambda i, j: m.extract(list(c[i]), list(c[j])).det())


def joint(add, ex):
    out = []; one = sp.eye(add.rows)
    for s in (1, -1):
        for e in (1, -1): out += [(s, e)] * len(sp.Matrix.vstack(add - s * one, ex - e * one).nullspace())
    return out


def matter(k):
    """k pieces of matter with unlike signs, each a form with no record in it or with both: the sides that are there"""
    add, ex = moved(); a, x = together(add, k), together(ex, k); return {'none': joint(a, x), 'both': joint(a, -x)}


if __name__ == '__main__':
    print('commuting records, degree 0 to 8:', [joint(*commuting(k)) for k in range(9)])
    print('anticommuting records, degree 0 to 2:', [joint(*ANTI[k]) for k in range(3)])
    for k in (1, 2, 3): print('%d piece(s) of matter with unlike signs; without the area, and with it:' % k, matter(k)['none'], matter(k)['both'])
