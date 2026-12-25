"""Shared definitions of the second computation of K7: runs, their automorphisms of the free group on a, b, the lift of a run
at the common point (unit quaternions), and the action of a run on a pair of matrices. Standard library only. No data."""
from fractions import Fraction
from math import gcd

# ---------------------------------------------------------------- runs
def letters(run):
    """A run in L and F written in L and P (F = L P)."""
    return run.replace('F', 'LP')

def rotations(run):
    return [run[i:] + run[:i] for i in range(len(run))]

def reverse_class(run):
    """The reverse of a run as a cyclic word in L and P, written again in L and F (the rotation that ends in P is taken, so
    that every P follows its L)."""
    w = letters(run)[::-1]
    while not w.endswith('P'):
        w = w[1:] + w[:1]
    return w.replace('LP', 'F')

def classes(n):
    """One representative (the least rotation, F before L) of every class under rotation of words of n letters L, F with an
    odd number of F."""
    seen, out = set(), []
    for m in range(2 ** n):
        w = ''.join('F' if (m >> (n - 1 - i)) & 1 else 'L' for i in range(n))
        if w.count('F') % 2 == 0 or w in seen:
            continue
        rs = rotations(w)
        seen.update(rs)
        out.append(min(rs))
    return sorted(out)

def root(run):
    """(shorter word, power) with run = word ** power, power largest."""
    n = len(run)
    for d in range(1, n + 1):
        if n % d == 0 and run[:d] * (n // d) == run:
            return run[:d], n // d

# ---------------------------------------------------------------- words in a, b (capital letter = inverse)
def reduce_word(w):
    out = []
    for c in w:
        if out and out[-1] == c.swapcase():
            out.pop()
        else:
            out.append(c)
    return ''.join(out)

def inverse_word(w):
    return w[::-1].swapcase()

def apply_hom(images, w):
    """images: dict a -> word, b -> word. The image of the word w, freely reduced."""
    parts = []
    for c in w:
        parts.append(images[c] if c.islower() else inverse_word(images[c.lower()]))
    return reduce_word(''.join(parts))

SUBST = {'L': {'a': 'a', 'b': 'ba'}, 'P': {'a': 'b', 'b': 'a'}}

def psi_words(run):
    """psi(a), psi(b): each letter's substitution applied, in order from the first letter, to the current images."""
    x, y = 'a', 'b'
    for c in letters(run):
        x, y = apply_hom(SUBST[c], x), apply_hom(SUBST[c], y)
    return {'a': x, 'b': y}

def compose(f, g):
    """The automorphism w -> f(g(w)) as a dict of images."""
    return {'a': apply_hom(f, g['a']), 'b': apply_hom(f, g['b'])}

def exponent_matrix(images):
    """((exponent sum of a in the image of a, of b in the image of a), (the same for the image of b))."""
    def e(w):
        return (w.count('a') - w.count('A'), w.count('b') - w.count('B'))
    return (e(images['a']), e(images['b']))

def parity(w):
    """The class of a word modulo 2: (exponent sum of a, exponent sum of b) modulo 2."""
    return ((w.count('a') + w.count('A')) % 2, (w.count('b') + w.count('B')) % 2)

CLASS_NAME = {(1, 0): 'a', (0, 1): 'b', (1, 1): 'ab', (0, 0): '0'}

def homology_of_closing(run):
    """The first homology of N from the presentation < a, b | psi(psi(a)) = a, psi(psi(b)) = b >: the two invariant factors of
    the 2 x 2 matrix of exponent sums of the relators."""
    p = psi_words(run)
    (m11, m12), (m21, m22) = exponent_matrix(compose(p, p))
    r = ((m11 - 1, m12), (m21, m22 - 1))
    g = gcd(gcd(abs(r[0][0]), abs(r[0][1])), gcd(abs(r[1][0]), abs(r[1][1])))
    det = abs(r[0][0] * r[1][1] - r[0][1] * r[1][0])
    if g == 0:
        return (0, 0)
    return (g, det // g)

# ---------------------------------------------------------------- the common point: unit quaternions over Q(sqrt 2)
class Q2:
    """p + q sqrt 2 with p, q rational."""
    __slots__ = ('p', 'q')
    def __init__(self, p=0, q=0):
        self.p, self.q = Fraction(p), Fraction(q)
    def __add__(self, o): return Q2(self.p + o.p, self.q + o.q)
    def __sub__(self, o): return Q2(self.p - o.p, self.q - o.q)
    def __neg__(self): return Q2(-self.p, -self.q)
    def __mul__(self, o): return Q2(self.p * o.p + 2 * self.q * o.q, self.p * o.q + self.q * o.p)
    def __eq__(self, o): return self.p == o.p and self.q == o.q
    def __repr__(self): return '%s+%s r2' % (self.p, self.q)

def qmul(u, v):
    a1, b1, c1, d1 = u
    a2, b2, c2, d2 = v
    return (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2,
            a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
            a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2,
            a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)

def qconj(u):
    return (u[0], -u[1], -u[2], -u[3])

ZERO, ONE, HALF_R2 = Q2(0), Q2(1), Q2(0, Fraction(1, 2))
QI, QJ, QK = (ZERO, ONE, ZERO, ZERO), (ZERO, ZERO, ONE, ZERO), (ZERO, ZERO, ZERO, ONE)
Q1 = (ONE, ZERO, ZERO, ZERO)
U_L = (HALF_R2, -HALF_R2, ZERO, ZERO)           # (1 - i) / sqrt 2:  i -> i,  j -> j i
U_P = (ZERO, HALF_R2, HALF_R2, ZERO)            # (i + j) / sqrt 2:  i <-> j
U_OF = {'L': U_L, 'P': U_P}

def lifts_are_right():
    """The two lifts do what the definition asks of them."""
    def conj_by(u, v):
        return qmul(qmul(u, v), qconj(u))
    ji = qmul(QJ, QI)
    return (conj_by(U_L, QI) == QI and conj_by(U_L, QJ) == ji and conj_by(U_P, QI) == QJ and conj_by(U_P, QJ) == QI)

def lift(run):
    """U with (a -> i, b -> j) after psi equal to conjugation by U: the product of the letters' lifts, the last letter first."""
    u = Q1
    for c in letters(run):
        u = qmul(U_OF[c], u)
    return u

def unturned(run):
    u = lift(run)
    return u == Q1 or u == tuple(-x for x in Q1)

def turn_order(run):
    """The least n with U ** n = +-1: 1 no turn, 2 a half turn, 3 a third, 4 a quarter."""
    u, n = lift(run), 1
    v = u
    minus = tuple(-x for x in Q1)
    while not (v == Q1 or v == minus):
        v = qmul(v, u); n += 1
    return n

# ---------------------------------------------------------------- a run acting on a pair of matrices
def pair_map(run, A, B, mul):
    """(rho(psi(a)), rho(psi(b))) from (rho(a), rho(b)): the letters taken from the last to the first, L: (X, Y) -> (X, Y X),
    P: (X, Y) -> (Y, X). mul multiplies two matrices."""
    X, Y = A, B
    for c in reversed(letters(run)):
        if c == 'L':
            Y = mul(Y, X)
        else:
            X, Y = Y, X
    return X, Y

# the names used by the record for the classes of up to eleven adds (PLAN_K7.md, B2064's larger_runs.py)
RECORD_NAME = ['FFF', 'LLLLFFF', 'LLFLLFLLF', 'LLFFLFLFF', 'LFFLFFFFF', 'FFFFFFFFF', 'FFLFLFFLL',
               'FFFLFLLLFLL', 'FFFLLFLLLFL', 'FFFFLLLFLLL', 'FFLLFLFLFLL', 'FFFFLFLFLFL', 'FFFLLLLLLLL', 'FFLLLLFLLLL']
