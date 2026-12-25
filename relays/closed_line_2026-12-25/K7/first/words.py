"""Exact tools for the unturned runs and their closed spaces (package K7, first computation).

Standard library only. No data: nothing here is compared with a measured value.

Conventions, as fixed for the package:
  F2 = <a, b>, l = a b a^-1 b^-1.  L: a -> a, b -> b a.  P: a <-> b.  F = L P (L, then P).
  A run is a cyclic word in L and F with an odd number of F.  Its automorphism psi is built by applying each
  letter's substitution, in order from the first letter, to the current images of a and b; so, as a map,
  psi = s_(last letter) o ... o s_(first letter).
  The two-sided closing N of an unturned run has the group G1 = < a, b | psi(psi(a)) = a, psi(psi(b)) = b >.
  The common point: a -> i, b -> j in the unit quaternions.
Words are tuples of nonzero integers: 1 = a, 2 = b, a negative number is the inverse.
An automorphism is a dictionary {1: image of a, 2: image of b}.
"""
import itertools

# ---------------------------------------------------------------- words in a and b

def red(w):
    out = []
    for g in w:
        if out and out[-1] == -g:
            out.pop()
        else:
            out.append(g)
    return tuple(out)


def inv(w):
    return tuple(-g for g in reversed(w))


def subst(w, img):
    """The word w with each letter replaced by its image, freely reduced."""
    out = []
    for g in w:
        for h in (img[g] if g > 0 else inv(img[-g])):
            if out and out[-1] == -h:
                out.pop()
            else:
                out.append(h)
    return tuple(out)


IDENT = {1: (1,), 2: (2,)}
ELL = (1, 2, -1, -2)                                   # l = a b a^-1 b^-1
S_L = {1: (1,), 2: (2, 1)}                             # a -> a, b -> b a
S_L_INV = {1: (1,), 2: (2, -1)}
S_P = {1: (2,), 2: (1,)}                               # a <-> b
TAU = {1: (-1,), 2: (1, 2, -1)}                        # a -> a^-1, b -> a b a^-1; it is its own inverse and sends l to l^-1
IOTA = {1: (2, -1, -2), 2: (2, 1, -2, -1, -2)}         # a -> b a^-1 b^-1, b -> b a b^-1 a^-1 b^-1; minus one on Z^2, keeps l


def after(q, p):
    """The automorphism q o p (p first)."""
    return {1: subst(p[1], q), 2: subst(p[2], q)}


def letters(run):
    """The run written in L and P."""
    return run.replace('F', 'LP')


def auto(lp):
    """For a word c_1 ... c_n in the letters L and P: the pair (s_cn o ... o s_c1, its inverse)."""
    f, g = IDENT, IDENT
    for c in lp:
        f = after(S_L if c == 'L' else S_P, f)
        g = after(g, S_L_INV if c == 'L' else S_P)
    if after(f, g) != IDENT or after(g, f) != IDENT:
        raise ArithmeticError('the inverse is wrong')
    return f, g


def psi(run):
    return auto(letters(run))[0]


def psi_inv(run):
    return auto(letters(run))[1]


def relators(run):
    """The two relators of G1: psi(psi(a)) a^-1 and psi(psi(b)) b^-1."""
    p = psi(run)
    p2 = after(p, p)
    return [red(p2[1] + (-1,)), red(p2[2] + (-2,))]


def abel(p):
    """The 2 x 2 integer matrix of an automorphism on Z^2: column x holds the exponent sums of the image of x."""
    return [[sum((1 if g > 0 else -1) for g in p[x] if abs(g) == r) for x in (1, 2)] for r in (1, 2)]


CLASS_NAME = {(1, 0): 'a', (0, 1): 'b', (1, 1): 'a b', (0, 0): '0'}


def word_class(w):
    """The class of a word in F2 modulo 2: (number of a, number of b) modulo 2."""
    return (sum(1 for g in w if abs(g) == 1) % 2, sum(1 for g in w if abs(g) == 2) % 2)


def class_map(p):
    """What an automorphism does to the three non-zero classes modulo 2, as a dictionary of names."""
    return {name: CLASS_NAME[word_class(subst(w, p))] for name, w in (('a', (1,)), ('b', (2,)), ('a b', (1, 2)))}


def show_map(m):
    return ', '.join('%s -> %s' % (k, m[k]) for k in ('a', 'b', 'a b'))


# ---------------------------------------------------------------- the runs

def classes(maxadds):
    """One representative for each class of cyclic words in L and F with an odd number of F and at most maxadds
    letters (each F holds one L): the rotation that comes first when F is put before L."""
    out = []
    for size in range(1, maxadds + 1):
        seen = set()
        for t in itertools.product('FL', repeat=size):
            w = ''.join(t)
            if w.count('F') % 2 == 0:
                continue
            k = min(w[i:] + w[:i] for i in range(size))
            if k not in seen:
                seen.add(k)
                out.append(k)
    return out


def rotations(run):
    return [run[i:] + run[:i] for i in range(len(run))]


def record_spelling(run):
    """The rotation that comes first when L is put before F (the spelling of K2's table and of B2064)."""
    return min(rotations(run), key=lambda w: w.replace('L', '0').replace('F', '1'))


def root(run):
    """(the shortest word of which the run is a power, the exponent)."""
    n = len(run)
    for d in range(1, n + 1):
        if n % d == 0 and run[:d] * (n // d) == run:
            return run[:d], n // d
    raise ArithmeticError


def own_reverse(run):
    """Is the reversed word a rotation of the run?"""
    return run[::-1] in rotations(run)


# ---------------------------------------------------------------- quaternions with integer entries

def qmul(p, q):
    a, b, c, d = p
    e, f, g, h = q
    return (a * e - b * f - c * g - d * h, a * f + b * e + c * h - d * g, a * g - b * h + c * e + d * f, a * h + b * g - c * f + d * e)


def qconj(p):
    return (p[0], -p[1], -p[2], -p[3])


Q_I, Q_J = (0, 1, 0, 0), (0, 0, 1, 0)
U_L, U_P = (1, -1, 0, 0), (0, 1, 1, 0)        # sqrt2 times the lifts: u_L = (1 - i)/sqrt2, u_P = (i + j)/sqrt2


def lift(run):
    """sqrt2^m times the lift U of the run (m its number of letters L and P); the last letter stands leftmost."""
    U = (1, 0, 0, 0)
    for c in letters(run):
        U = qmul(U_L if c == 'L' else U_P, U)
    return U


def rho(w):
    q = (1, 0, 0, 0)
    for g in w:
        e = Q_I if abs(g) == 1 else Q_J
        q = qmul(q, e if g > 0 else qconj(e))
    return q


def lift_carries(run):
    """U rho(x) U^-1 = rho(psi(x)) for x = a, b, exactly."""
    U, p = lift(run), psi(run)
    n = sum(t * t for t in U)
    return all(qmul(qmul(U, e), qconj(U)) == tuple(n * t for t in rho(p[x])) for x, e in ((1, Q_I), (2, Q_J)))


def unturned(run):
    """Is the lift plus or minus one?"""
    U = lift(run)
    return U[1] == 0 and U[2] == 0 and U[3] == 0


def turn(run):
    """The turn of the cube, from 4 (Re U)^2 / |U|^2 = 4, 2, 1, 0."""
    U = lift(run)
    n = sum(t * t for t in U)
    v = 4 * U[0] * U[0]
    if v % n:
        raise ArithmeticError('not one of the four turns')
    return {4: 'none', 2: 'a quarter', 1: 'a third', 0: 'a half'}[v // n]


# ---------------------------------------------------------------- first homology

def gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)


def smith2(m):
    """The invariant factors (d1 divides d2) of a 2 x 2 integer matrix."""
    d1 = 0
    for row in m:
        for x in row:
            d1 = gcd(d1, x)
    det = abs(m[0][0] * m[1][1] - m[0][1] * m[1][0])
    return (d1, det // d1) if d1 else (0, 0)


def homology(run):
    """H_1 of G1 = Z^2 / (A^2 - 1), A the matrix of psi: its two invariant factors."""
    A = abel(psi(run))
    B = [[sum(A[i][k] * A[k][j] for k in (0, 1)) - (1 if i == j else 0) for j in (0, 1)] for i in (0, 1)]
    return smith2(B)


def homology_string(run):
    d = homology(run)
    parts = ['Z/%d' % x for x in d if x > 1] + ['Z' for x in d if x == 0]
    return ' + '.join(parts) if parts else '0'


# ---------------------------------------------------------------- F2 x| Z, the group of the bundle

class Bundle:
    """The group E = < a, b, S | S x S^-1 = psi(psi(x)) >; "twice" below is psi o psi.  An element is a triple (j, f, k)
    standing for S^j f S^k, f a reduced word in a and b.  Equality is decided exactly: S^j f S^k is the identity
    exactly when j + k = 0 and f is empty."""

    def __init__(self, run):
        p, q = auto(letters(run))          # auto() has tested that q is the inverse of p
        self.twice = after(p, p)
        self.twice_inv = after(q, q)

    def shift(self, f, k):
        """psi^(2k) (f)."""
        for _ in range(abs(k)):
            f = subst(f, self.twice if k > 0 else self.twice_inv)
        return f

    def mul(self, x, y):
        j = x[2] + y[0]
        if j == 0:
            return (x[0], red(x[1] + y[1]), y[2])
        if len(x[1]) <= len(y[1]):                      # f S^j = S^j psi^(-2j) (f)
            return (x[0] + j, red(self.shift(x[1], -j) + y[1]), y[2])
        return (x[0], red(x[1] + self.shift(y[1], j)), j + y[2])     # S^j f = psi^(2j) (f) S^j

    @staticmethod
    def inverse(x):
        return (-x[2], inv(x[1]), -x[0])

    def word(self, w, img):
        """The product of the images of the letters of w (a tuple of nonzero integers over the generators)."""
        out = (0, (), 0)
        for g in w:
            e = img[abs(g)]
            out = self.mul(out, e if g > 0 else self.inverse(e))
        return out

    def equals(self, x, f, k):
        """Is S^j g S^i equal to f S^k ?"""
        return x[0] + x[2] == k and x[1] == self.shift(f, -x[0])
