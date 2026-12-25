"""Exact arithmetic in the field Q(zeta), zeta = e(1/120), with python-flint: an element is a polynomial in zeta with
rational coefficients, reduced modulo the 120th cyclotomic polynomial (degree 32). The field holds i, sqrt 2, sqrt 5
and every root of one whose order divides 120, which is all that the moves' lifts on the common point (unit
quaternions with sqrt 2) and their action on the functions on Z/5 (fifth roots of one, 1/sqrt 5, i) need.
Matrices are lists of rows.
"""
from flint import fmpq, fmpq_poly, fmpz_poly

N = 120
PHI = fmpq_poly(fmpz_poly.cyclotomic(N))
_X = fmpq_poly([0, 1])


def red(p):
    return p % PHI


_ZP = [fmpq_poly([1])]
for _k in range(1, N):
    _ZP.append(red(_ZP[-1] * _X))


def z(k):
    """zeta^k = e(k/120)"""
    return _ZP[k % N]


def const(a, b=1):
    return fmpq_poly([fmpq(a, b)])


ZERO = const(0)
ONE = const(1)
I = z(30)                                   # e(1/4)
SQRT2 = z(15) + z(105)                      # e(1/8) + e(-1/8)
SQRT5 = z(24) + z(96) - z(48) - z(72)       # e(1/5) + e(4/5) - e(2/5) - e(3/5)


def inv(p):
    g, s, _t = p.xgcd(PHI)
    assert g.degree() == 0
    return red(s * fmpq_poly([1 / g[0]]))


def conj(p):
    """complex conjugation: zeta -> zeta^-1"""
    r = ZERO
    for k, c in enumerate(p.coeffs()):
        if c:
            r = r + fmpq_poly([c]) * z(-k)
    return red(r)


def key(p):
    return str(p)


def mmul(A, B):
    return [[red(sum((A[i][k] * B[k][j] for k in range(len(B))), ZERO)) for j in range(len(B[0]))] for i in range(len(A))]


def mscale(c, A):
    return [[red(c * x) for x in r] for r in A]


def madd(A, B):
    return [[a + b for a, b in zip(r, s)] for r, s in zip(A, B)]


def meye(n):
    return [[ONE if i == j else ZERO for j in range(n)] for i in range(n)]


def mdagger(A):
    return [[conj(A[j][i]) for j in range(len(A))] for i in range(len(A[0]))]


def mtrace(A):
    return red(sum((A[i][i] for i in range(len(A))), ZERO))


def mkey(A):
    return '|'.join(key(x) for r in A for x in r)


def mdet(A):
    """determinant by expansion along the first row (small matrices only)"""
    n = len(A)
    if n == 1:
        return A[0][0]
    tot = ZERO
    for j in range(n):
        if A[0][j] == ZERO:
            continue
        minor = [r[:j] + r[j + 1:] for r in A[1:]]
        tot = tot + const((-1) ** j) * A[0][j] * mdet(minor)
    return red(tot)


def morder(A, bound=240):
    E = mkey(meye(len(A)))
    P = A
    m = 1
    while mkey(P) != E:
        P = mmul(P, A)
        m += 1
        assert m <= bound
    return m


def eigenphases(A, projector=None):
    """the eigenvalue phases of a matrix of finite order m dividing 120, exactly: the multiplicity of e(k/m) is
    (1/m) sum_j trace(A^j) e(-jk/m). With a projector that commutes with A: the phases on its image."""
    from fractions import Fraction
    m = morder(A)
    assert N % m == 0
    traces = []
    P = meye(len(A))
    for _ in range(m):
        traces.append(mtrace(P if projector is None else mmul(P, projector)))
        P = mmul(P, A)
    out = []
    for k in range(m):
        s = ZERO
        for j in range(m):
            s = s + traces[j] * z(-j * k * (N // m))
        s = red(s) * const(1, m)
        if s.degree() < 0:
            continue
        assert s.degree() == 0 and s[0].q == 1 and s[0].p > 0
        out += [Fraction(k, m)] * int(s[0].p)
    return m, tuple(out)
