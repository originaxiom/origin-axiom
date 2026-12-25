"""The odd runs of up to eight adds, their automorphisms, and the turn each gives the cube (standard library only; exact).

Conventions (those of the plan beside this folder).  F2 = <a, b>, l = [a, b] = a b a^-1 b^-1.
  L: a -> a, b -> b a.      P: a <-> b.      F = L P (L, then P).
A run is a cyclic word in L and F with an odd number of F.  Its automorphism psi is made by applying each letter's
substitution, in order from the first letter, to the current images of a and b.  For F alone: psi(a) = b, psi(b) = a b.

The turn of the cube is computed here WITHOUT quaternions as matrices: the quaternion group of order 8 is written as
pairs (sign, class), class in (Z/2)^2, with the product
  (s, v)(t, w) = (s t (-1)^c(v, w), v + w),   c((x1, y1), (x2, y2)) = x1 x2 + y1 y2 + y1 x2  modulo 2,
so that i = (+, (1, 0)), j = (+, (0, 1)), k = i j = (+, (1, 1)), i i = j j = k k = -1 and j i = -k.
The representation rho sends a to i and b to j.  The run's turn C is the signed permutation of the three non-zero
classes that takes the class and sign of rho(x) to those of rho(psi(x)) for x = a, b, a b.  Its trace is 3, 1, 0, -1
for no turn, a quarter, a third, a half.  The least axis n is the order of C C for a run that is not a half turn
(B2064, theorem 1: the number of times T T has to be done to bring the cube back); a half turn has no hand and no axis.
"""
import itertools

A, B = 1, 2                                   # letters of F2; inverses are -1, -2


def reduce(word):
    out = []
    for x in word:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return tuple(out)


def inverse(word):
    return tuple(-x for x in reversed(word))


def substitute(word, image_a, image_b):
    out = []
    for x in word:
        img = image_a if abs(x) == A else image_b
        out.extend(img if x > 0 else inverse(img))
    return reduce(out)


SUBST = {"L": ((A,), (B, A)), "P": ((B,), (A,))}


def letters(run):
    """The run written in L and P: every F is L P."""
    return run.replace("F", "LP")


def psi(run):
    """(psi(a), psi(b)) as reduced words."""
    x, y = (A,), (B,)
    for c in letters(run):
        ia, ib = SUBST[c]
        x, y = substitute(x, ia, ib), substitute(y, ia, ib)
    return x, y


def compose(f, g):
    """The automorphism x -> f(g(x)), each given as (image of a, image of b)."""
    return substitute(g[0], f[0], f[1]), substitute(g[1], f[0], f[1])


COMMUTATOR = (A, B, -A, -B)


def word_string(word, names=("a", "b")):
    return "*".join(names[abs(x) - 1] + ("" if x > 0 else "^-1") for x in word) if word else "1"


# ---- the classes ----------------------------------------------------------------------------------------------------
def classes(max_adds=8):
    """One word for each class under rotation of the cyclic words in L and F with an odd number of F and at most
    max_adds letters L in all (each F holds one L).  The representative is the least rotation with L before F."""
    out = []
    for size in range(1, max_adds + 1):
        seen = set()
        for bits in itertools.product("LF", repeat=size):
            if bits.count("F") % 2 == 0:
                continue
            w = "".join(bits)
            rep = min((w[i:] + w[:i] for i in range(size)), key=lambda s: s.replace("L", "0").replace("F", "1"))
            if rep not in seen:
                seen.add(rep)
                out.append(rep)
    return out


def necklace_count(max_adds=8):
    """The same count by Burnside's lemma, with no enumeration of words: for each length m the number of rotation
    classes of words of length m in two letters with an odd number of F."""
    from math import gcd, comb
    total = 0
    for m in range(1, max_adds + 1):
        fixed = 0
        for r in range(m):
            d = gcd(m, r)                       # a word fixed by this rotation is a word of length d repeated m/d times
            rep = m // d
            for f in range(d + 1):
                if (f * rep) % 2 == 1:
                    fixed += comb(d, f)
        assert fixed % m == 0
        total += fixed // m
    return total


# ---- the quaternion group as signs and classes -----------------------------------------------------------------------
def qmul(p, q):
    (s, (x1, y1)), (t, (x2, y2)) = p, q
    c = (x1 * x2 + y1 * y2 + y1 * x2) % 2
    return (s * t * (-1) ** c, ((x1 + x2) % 2, (y1 + y2) % 2))


QI, QJ = (1, (1, 0)), (1, (0, 1))
QK = qmul(QI, QJ)
AXIS = {(1, 0): 0, (0, 1): 1, (1, 1): 2}


def qinv(p):
    s, v = p
    return (s if v == (0, 0) else -s, v)


def rho(word, x=QI, y=QJ):
    out = (1, (0, 0))
    for g in word:
        h = x if abs(g) == A else y
        out = qmul(out, h if g > 0 else qinv(h))
    return out


def turn_matrix(run):
    """The signed permutation matrix C (rows and columns: the classes of i, j, k) with C e_x = rho(psi(x))."""
    pa, pb = psi(run)
    cols = [rho(pa), rho(pb), rho(reduce(pa + pb))]
    C = [[0, 0, 0] for _ in range(3)]
    for col, (s, v) in enumerate(cols):
        assert v != (0, 0)
        C[AXIS[v]][col] = s
    return C


def turn_matrix_by_letters(run):
    """The same matrix with no word of F2 written down: the pair (X, Y) of images of a, b is moved by each letter,
    read from the last letter back to the first:  L: (X, Y) -> (X, Y X);  P: (X, Y) -> (Y, X)."""
    X, Y = QI, QJ
    for c in reversed(letters(run)):
        X, Y = (X, qmul(Y, X)) if c == "L" else (Y, X)
    C = [[0, 0, 0] for _ in range(3)]
    for col, (s, v) in enumerate((X, Y, qmul(X, Y))):
        C[AXIS[v]][col] = s
    return C


def mat_mul(P, Q):
    return [[sum(P[i][k] * Q[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def det3(M):
    return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1]) - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))


IDENTITY = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
TURN_NAME = {3: "nothing", 1: "a quarter", 0: "a third", -1: "a half"}


def turn(run):
    """(name of the turn, least axis n or 0 for a half turn, the matrix C)."""
    C = turn_matrix(run)
    assert C == turn_matrix_by_letters(run) and det3(C) == 1
    tr = C[0][0] + C[1][1] + C[2][2]
    if tr == -1:
        return TURN_NAME[tr], 0, C
    C2 = mat_mul(C, C)
    n, M = 1, C2
    while M != IDENTITY:
        M, n = mat_mul(M, C2), n + 1
    return TURN_NAME[tr], n, C


# ---- the same turn from integer quaternions (a second way, for the cross-check only) ---------------------------------
def hmul(p, q):
    a1, b1, c1, d1 = p
    a2, b2, c2, d2 = q
    return (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2, a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
            a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2, a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)


LIFT = {"L": (1, -1, 0, 0), "P": (0, 1, 1, 0)}      # sqrt2 times u_L = (1 - i)/sqrt2 and u_P = (i + j)/sqrt2


def lift_trace_squared(run):
    """|tr U|^2 as a fraction (numerator, denominator): U the product of the letters' lifts; the order of the product
    does not change the real part's size.  4, 2, 1, 0 for nothing, a quarter, a third, a half."""
    from fractions import Fraction
    q = (1, 0, 0, 0)
    for c in letters(run):
        q = hmul(LIFT[c], q)                     # the later letter on the left: U = u_last ... u_first
    return Fraction(4 * q[0] * q[0], 2 ** len(letters(run))), q


def swaps(run):
    return run.count("F")


def adds(run):
    return len(run)


def abelian_matrix(run):
    """The 2 x 2 integer matrix M of psi on Z^2: column x holds the exponent sums of psi(x)."""
    pa, pb = psi(run)
    col = lambda w: (sum(1 if g == A else -1 for g in w if abs(g) == A), sum(1 if g == B else -1 for g in w if abs(g) == B))
    (m11, m21), (m12, m22) = col(pa), col(pb)
    return ((m11, m12), (m21, m22))


def invariant_factors(orders):
    """The cyclic group orders d1 | d2 | ... of the sum of Z/k over k in orders (all k positive)."""
    from math import gcd
    out = [k for k in orders if k > 1]
    changed = True
    while changed:
        changed = False
        for i in range(len(out)):
            for j in range(i + 1, len(out)):
                g = gcd(out[i], out[j])
                l = out[i] * out[j] // g
                if (out[i], out[j]) != (g, l):
                    out[i], out[j] = g, l
                    changed = True
        out = sorted(k for k in out if k > 1)
    return out


def coker_orders(M):
    """Smith normal form of a 2 x 2 integer matrix with non-zero determinant: (d1, d2)."""
    from math import gcd
    (p, q), (r, s) = M
    det = abs(p * s - q * r)
    assert det != 0
    d1 = gcd(gcd(abs(p), abs(q)), gcd(abs(r), abs(s)))
    return d1, det // d1


def homology_string(orders):
    f = invariant_factors(orders)
    return " + ".join("Z/%d" % k for k in f) if f else "0"


def first_homology(run, n):
    """(first homology of Gamma(run, n), first homology of its subgroup of index 2 generated by a, b, T T),
    each as a string, from the presentations made abelian:  Z/2n + coker(1 - M)  and  Z/n + coker(1 - M M)."""
    M = abelian_matrix(run)
    I_M = ((1 - M[0][0], -M[0][1]), (-M[1][0], 1 - M[1][1]))
    M2 = tuple(tuple(sum(M[i][k] * M[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    I_M2 = ((1 - M2[0][0], -M2[0][1]), (-M2[1][0], 1 - M2[1][1]))
    return homology_string([2 * n, *coker_orders(I_M)]), homology_string([n, *coker_orders(I_M2)])


def cover_word(run):
    """The run done twice, written in L and R, the letters exchanged after each P: the monodromy psi psi of the
    two-sided cover as a word in L (a -> a, b -> b a) and R = P L P (a -> a b, b -> b)."""
    out, parity = [], 0
    for c in letters(run) * 2:
        if c == "P":
            parity ^= 1
        else:
            out.append("LR"[parity])
    assert parity == 0
    return "".join(out)


def gap_presentation(run, n):
    """The relators of Gamma(run, n) as GAP words in a, b, T."""
    pa, pb = psi(run)
    return ["T*a*T^-1*(%s)^-1" % word_string(pa), "T*b*T^-1*(%s)^-1" % word_string(pb), "T^%d" % (2 * n)]


if __name__ == "__main__":
    cl = classes()
    print("classes:", len(cl), " by Burnside:", necklace_count())
    for r in cl:
        name, n, C = turn(r)
        f, q = lift_trace_squared(r)
        print(r, adds(r), swaps(r), name, n, f)
