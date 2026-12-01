"""sm3's exact Z[omega] arithmetic for Q0122 (omega^2 = -1 - omega); 2 x 2 matrices as tuples (a, b, c, d)."""
import cmath
import math


class ZW:
    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a, self.b = a, b

    def __add__(self, o):
        o = o if isinstance(o, ZW) else ZW(o)
        return ZW(self.a + o.a, self.b + o.b)

    __radd__ = __add__

    def __neg__(self):
        return ZW(-self.a, -self.b)

    def __sub__(self, o):
        return self + (-(o if isinstance(o, ZW) else ZW(o)))

    def __mul__(self, o):
        o = o if isinstance(o, ZW) else ZW(o)
        # (a + b w)(c + d w) = ac + (ad + bc) w + bd w^2, w^2 = -1 - w
        return ZW(self.a * o.a - self.b * o.b, self.a * o.b + self.b * o.a - self.b * o.b)

    __rmul__ = __mul__

    def conj(self):
        # conj(w) = w^2 = -1 - w
        return ZW(self.a - self.b, -self.b)

    def __eq__(self, o):
        o = o if isinstance(o, ZW) else ZW(o)
        return self.a == o.a and self.b == o.b

    def __hash__(self):
        return hash((self.a, self.b))

    def c(self):
        return self.a + self.b * complex(-0.5, math.sqrt(3) / 2)

    def __repr__(self):
        return "%d%+dw" % (self.a, self.b)


W = ZW(0, 1)
W2 = W * W


def mm(X, Y):
    a, b, c, d = X
    e, f, g, h = Y
    return (a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h)


def minv(X):
    a, b, c, d = X
    return (d, -b, -c, a)


def mneg(X):
    return tuple(-x for x in X)


def mconj(X):
    return tuple(x.conj() for x in X)


def det(X):
    a, b, c, d = X
    return a * d - b * c


def word(s, gens):
    """s a string over a, b, A = a^-1, B = b^-1, multiplied left to right"""
    M = (ZW(1), ZW(0), ZW(0), ZW(1))
    for ch in s:
        M = mm(M, gens[ch])
    return M


def gens_of(A, B):
    return {"a": A, "b": B, "A": minv(A), "B": minv(B)}


def eq(X, Y):
    return all(x == y for x, y in zip(X, Y))


def cmat(X):
    return [[X[0].c(), X[1].c()], [X[2].c(), X[3].c()]]
