#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0060 (fam3-v1-high-02): a second computation in other code, by other means.

The card's effect line is masked in this seat's copy; its definitions line is not. This script checks the numbers of
the definitions line at N = 15 and two of its ranks at N = 105, in exact cyclotomic arithmetic written here (integer
vectors reduced modulo the cyclotomic polynomial, the Galois maps as permutations of exponents). It imports nothing of
the producer's and reads no file of theirs. The Weil matrices follow main's B446 formula (pipeline.py, U_weil, read on
main and rewritten here): U(B)_jk = N^(-1/2) e_N( (2b)^(-1) (a k^2 - 2 j k + d j^2) ), B = [[a, b], [c, d]].

THE DEFINITIONS USED. N = 15, A = [[2, 1], [1, 1]], S = [[0, -1], [1, 0]], zeta = e^(2 pi i / n). g_p = the quadratic
Gauss sum sum_{x mod p} zeta_p^(x^2) (p = 3, 5, 7, 35); g_15 = g_3 g_5, as the card defines it. P_15 = U_S^2 (checked
here to be the parity j -> -j). The Hecke commutant order is B446's count of (alpha, beta) mod N with
alpha^2 + t alpha beta + beta^2 = 1, t = tr A, checked also as the order of A's centraliser in SL(2, Z/15) by brute
force. The seven moments: g_3, g_5, g_15, tr U_A, tr U_A^2 (the matrix square), tr(P_15 U_A), tr(sqrt(15) U_S).

THE GALOIS ACTION, this seat's reading (the card does not say how sigma_a acts on N^(-1/2)). Convention 1, the one
tested: sigma_a (a in (Z/15)^x) acts on the entries of sqrt(N) U(B), which lie in Q(zeta_15), and fixes the scalar
N^(-1/2); every moment is then a fixed power of 15^(-1/2) times an element of Q(zeta_15). Convention 2, information
only: every moment is an element of Q(zeta_60) (sqrt(15) = -i g_3 g_5), acted on by (Z/60)^x.

THE CONDITION, written before any of this was run. The card's definitions line holds where this seat checks it if and
only if all of:
  P1. phi(15) = 8 and (Z/15)^x is Z/2 x Z/4 (order 8, three elements of order 2, none of order 8); g_3^2 = -3,
      g_5^2 = 5, g_15^2 = -15 exactly; the Hecke commutant order is 40 by both counts.
  P2. Under convention 1, the pointwise Galois kernel of the seven moments in (Z/15)^x is exactly {1, 4}, and the
      quotient (Z/15)^x / {1, 4} has order 4 and exponent 2 (so it is (Z/2)^2, index 4, not 2).
  P3. At N = 105, in Q(zeta_105): the moments {g_3, g_35} have a Galois quotient of order 4 and exponent 2 (F_2-rank 2,
      the card's orphan_pair_rank); and {g_3, g_5, g_7}, this seat's reading of the card's undefined "orphan" set at
      N = 105, have a quotient of order 8 and exponent 2 (F_2-rank 3, the card's orphan_N105_rank). Rank 3 is the most
      any quadratic data can give at N = 105, since (Z/105)^x has 2-rank 3.
  Any one failing is a fault in the card as this seat reads it, or in this seat's reading; the note says which.
Information lines, outside the verdict: each moment's orbit size and numeric value; the identity
sum_{x mod 15} zeta_15^(x^2) = g_3 g_5; the agreement of every exact moment with B446's floating matrices; and the
kernel and quotient under convention 2.

PRIOR, by hand, before the run: P1 and P2 hold, the kernel fixed by g_3 and g_5 alone, every trace a quadratic
character times itself; under convention 2 the kernel is {1, 49} in (Z/60)^x, the quotient of order 8 and exponent 2,
since tr U_A = g_15 / sqrt(15) = i brings in i.

NOT CHECKED HERE: the word reversal on Sym^2(A_4 B_4) - Sym^2(B_4 A_4) and b766_mod15_nonzero = 6 (A_4 and B_4 are
not defined in this seat's copy); matrix_f2_rank = 3; what "orphan" means at N = 105; the masked effect line (P-642's
conjecture, the conditioning of S02 and S03); the producer's second computation in F_61; the card's controls.

    python3 relays/chat1_2026-11-29_peer_q0060/q0060_check.py            # the check; exits 0, prints the verdict
    python3 relays/chat1_2026-11-29_peer_q0060/q0060_check.py --control  # one input made wrong per part; exits 1
"""
import cmath
import itertools
import math
import sys
from fractions import Fraction

CONTROL = "--control" in sys.argv


def say(text):
    print("DECISIVE: " + text, flush=True)


# ---------------------------------------------------------------- exact arithmetic in Q(zeta_n)
def pmul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        if x:
            for j, y in enumerate(q):
                r[i + j] += x * y
    return r


def pdivexact(p, q):
    """p / q for integer polynomials (lowest degree first), q monic, exact division asserted."""
    p = list(p)
    out = [0] * (len(p) - len(q) + 1)
    for i in range(len(out) - 1, -1, -1):
        c = p[i + len(q) - 1]
        out[i] = c
        for j, y in enumerate(q):
            p[i + j] -= c * y
    assert all(x == 0 for x in p), "inexact division"
    return out


CYC = {}


def cyclo(n):
    if n not in CYC:
        p = [-1] + [0] * (n - 1) + [1]
        for d in range(1, n):
            if n % d == 0:
                p = pdivexact(p, cyclo(d))
        CYC[n] = p
    return CYC[n]


class Z:
    """An element of Q(zeta_n), kept as a vector over the powers zeta_n^0 .. zeta_n^(n-1) with Fraction entries."""

    def __init__(self, n, v=None):
        self.n = n
        self.v = v if v is not None else [Fraction(0)] * n

    @staticmethod
    def powers(n, exps, coeff=1):
        z = Z(n)
        for e in exps:
            z.v[e % n] += coeff
        return z

    def __add__(self, o):
        return Z(self.n, [x + y for x, y in zip(self.v, o.v)])

    def __sub__(self, o):
        return Z(self.n, [x - y for x, y in zip(self.v, o.v)])

    def __mul__(self, o):
        if isinstance(o, (int, Fraction)):
            return Z(self.n, [x * o for x in self.v])
        r = [Fraction(0)] * self.n
        for i, x in enumerate(self.v):
            if x:
                for j, y in enumerate(o.v):
                    if y:
                        r[(i + j) % self.n] += x * y
        return Z(self.n, r)

    def sigma(self, a):
        r = [Fraction(0)] * self.n
        for k, x in enumerate(self.v):
            r[(a * k) % self.n] += x
        return Z(self.n, r)

    def embed(self, m):
        """the same element in Q(zeta_m), n | m (zeta_n = zeta_m^(m/n))."""
        s = m // self.n
        r = [Fraction(0)] * m
        for k, x in enumerate(self.v):
            r[(s * k) % m] += x
        return Z(m, r)

    def canon(self):
        """the reduction modulo Phi_n: a canonical vector of length phi(n)."""
        q = cyclo(self.n)
        p = list(self.v)
        deg = len(q) - 1
        for i in range(len(p) - 1, deg - 1, -1):
            c = p[i]
            if c:
                for j, y in enumerate(q):
                    p[i - deg + j] -= c * y
        return tuple(p[:deg])

    def __eq__(self, o):
        return self.canon() == (o.canon() if isinstance(o, Z) else Z.const(self.n, o).canon())

    @staticmethod
    def const(n, c):
        z = Z(n)
        z.v[0] = Fraction(c)
        return z

    def value(self):
        return sum(complex(x) * cmath.exp(2j * math.pi * k / self.n) for k, x in enumerate(self.v))


def units(n):
    return [a for a in range(1, n) if math.gcd(a, n) == 1]


def gauss(p, n, power=2):
    """sum_{x mod p} zeta_p^(x^power), as an element of Q(zeta_n), p | n."""
    return Z.powers(n, [(n // p) * pow(x, power, p) for x in range(p)])


def kernel(moments, n):
    return [a for a in units(n) if all(m.sigma(a) == m for m in moments)]


def quotient(K, n):
    """order and exponent-2 test of (Z/n)^x / K."""
    U = units(n)
    order = len(U) // len(K)
    exp2 = all((a * a) % n in K for a in U)
    return order, exp2


def orbit_size(m, n):
    return len({m.sigma(a).canon() for a in units(n)})


# ---------------------------------------------------------------- the Weil matrices of B446, sqrt(N) U(B) exactly
def weil_exponents(B, N):
    (a, b), (c, d) = B
    assert math.gcd(b % N, N) == 1
    ib2 = pow(2 * b % N, -1, N)
    return [[(ib2 * (a * k * k - 2 * j * k + d * j * j)) % N for k in range(N)] for j in range(N)]


def weil_float(B, N):
    E = weil_exponents(B, N)
    return [[cmath.exp(2j * math.pi * E[j][k] / N) / math.sqrt(N) for k in range(N)] for j in range(N)]


def matmul_f(X, Y):
    n = len(X)
    return [[sum(X[i][k] * Y[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def trace_f(X):
    return sum(X[i][i] for i in range(len(X)))


# ---------------------------------------------------------------- P1
def hecke_count(A, N):
    t = A[0][0] + A[1][1]
    return sum(1 for al in range(N) for be in range(N) if (al * al + t * al * be + be * be) % N == 1 % N)


def centraliser_count(A, N):
    (a, b), (c, d) = A
    n = 0
    for x, y, z, w in itertools.product(range(N), repeat=4):
        if (x * w - y * z) % N != 1:
            continue
        # [[x, y], [z, w]] A == A [[x, y], [z, w]]
        if ((x * a + y * c - a * x - b * z) % N == 0 and (x * b + y * d - a * y - b * w) % N == 0 and
                (z * a + w * c - c * x - d * z) % N == 0 and (z * b + w * d - c * y - d * w) % N == 0):
            n += 1
    return n


def p1():
    N = 15
    U = units(N)
    orders = [next(k for k in range(1, 20) if pow(a, k, N) == 1) for a in U]
    grp = len(U) == 8 and orders.count(2) == 3 and 8 not in orders and 4 in orders
    g3, g5 = gauss(3, N), gauss(5, N)
    g15 = g3 * g5
    sq = (g3 * g3 == -3) and (g5 * g5 == 5) and (g15 * g15 == -15)
    A = [[3, 1], [2, 1]] if CONTROL else [[2, 1], [1, 1]]   # wrong on purpose in the control: trace 4, not 3
    h, c = hecke_count(A, N), centraliser_count(A, N)
    print("  phi(15) = %d, element orders %s; g_3^2 = -3, g_5^2 = 5, g_15^2 = -15: %s; Hecke count %d, centraliser %d"
          % (len(U), sorted(orders), sq, h, c), flush=True)
    ok = grp and sq and h == 40 and c == 40
    say("P1 phi(15) = 8, (Z/15)^x = Z/2 x Z/4, the three Gauss squares, Hecke commutant order 40 (both counts): %s"
        % ok)
    return ok


# ---------------------------------------------------------------- P2 and the information lines
def moments15():
    N = 15
    A, S = [[2, 1], [1, 1]], [[0, -1], [1, 0]]
    EA, ES = weil_exponents(A, N), weil_exponents(S, N)
    g3 = gauss(3, N)
    g5 = gauss(5, N, 4) if CONTROL else gauss(5, N)       # wrong on purpose in the control: x^4 in place of x^2
    g15 = g3 * g5
    # P_15 = U_S^2: (sqrt15 U_S)^2 = 15 P, checked entry by entry
    sq = [[Z.powers(N, [ES[j][k] + ES[k][l] for k in range(N)]) for l in range(N)] for j in range(N)]
    parity = all(sq[j][l] == (15 if (j + l) % N == 0 else 0) for j in range(N) for l in range(N))
    trA = Z.powers(N, [EA[j][j] for j in range(N)])                            # times 15^(-1/2)
    trA2 = Z.powers(N, [EA[j][k] + EA[k][j] for j in range(N) for k in range(N)]) * Fraction(1, 15)
    trPA = Z.powers(N, [EA[(-j) % N][j] for j in range(N)])                    # times 15^(-1/2)
    trS = Z.powers(N, [ES[j][j] for j in range(N)])                            # sqrt(15) U_S: scale 1
    named = [("g_3", g3, 0), ("g_5", g5, 0), ("g_15", g15, 0), ("tr U_A", trA, 1), ("tr U_A^2", trA2, 0),
             ("tr(P_15 U_A)", trPA, 1), ("tr(sqrt15 U_S)", trS, 0)]
    return named, parity


def p2():
    N = 15
    named, parity = moments15()
    K = kernel([m for _, m, _ in named], N)
    order, exp2 = quotient(K, N)
    # information: orbit sizes, values, agreement with B446's floating matrices
    UA = weil_float([[2, 1], [1, 1]], N)
    US = weil_float([[0, -1], [1, 0]], N)
    P = matmul_f(US, US)
    fl = {"tr U_A": trace_f(UA), "tr U_A^2": trace_f(matmul_f(UA, UA)), "tr(P_15 U_A)": trace_f(matmul_f(P, UA)),
          "tr(sqrt15 U_S)": math.sqrt(N) * trace_f(US)}
    agree = True
    for name, m, half in named:
        val = m.value() / (math.sqrt(N) ** half)
        if name in fl and not CONTROL:
            agree = agree and abs(val - fl[name]) < 1e-9
        print("  %-15s orbit size %d under (Z/15)^x, value %.10f %+.10fi"
              % (name, orbit_size(m, N), val.real, val.imag), flush=True)
    identity = Z.powers(N, [x * x for x in range(N)]) == named[0][1] * gauss(5, N)
    print("  P_15 = U_S^2 is the parity: %s; sum_x zeta_15^(x^2) = g_3 g_5: %s; exact moments agree with B446's "
          "floating matrices to 1e-9: %s" % (parity, identity, agree), flush=True)
    print("  convention 1: kernel %s, quotient order %d, exponent 2: %s" % (K, order, exp2), flush=True)
    # convention 2, information only: everything in Q(zeta_60)
    M = 60
    i60 = Z.powers(M, [15])
    g3, g5 = gauss(3, M), gauss(5, M)
    sqrt15 = Z.const(M, 0) - i60 * g3 * g5
    assert abs(sqrt15.value() - math.sqrt(15)) < 1e-12 and sqrt15 * sqrt15 == 15
    inv_sqrt15 = sqrt15 * Fraction(1, 15)
    m2 = [m.embed(M) * inv_sqrt15 if half else m.embed(M) for _, m, half in named]
    for (name, _, _), z in zip(named, m2):
        if name in fl and not CONTROL:
            assert abs(z.value() - fl[name]) < 1e-9, name
    K2 = kernel(m2, M)
    o2, e2 = quotient(K2, M)
    print("  convention 2 (information): kernel in (Z/60)^x %s, quotient order %d, exponent 2: %s" % (K2, o2, e2),
          flush=True)
    ok = parity and K == [1, 4] and order == 4 and exp2
    say("P2 convention 1: the seven moments' Galois kernel is {1, 4}, the quotient (Z/2)^2 (order 4, exponent 2): %s"
        % ok)
    return ok


# ---------------------------------------------------------------- P3
def p3():
    N = 105
    g3, g5, g7, g35 = gauss(3, N), gauss(5, N), gauss(7, N), gauss(35, N)
    pair = [g3, g3] if CONTROL else [g3, g35]             # wrong on purpose in the control: g_3 for g_35
    triple = [g3, g5, g5] if CONTROL else [g3, g5, g7]    # wrong on purpose in the control: g_5 for g_7
    Kp, Kt = kernel(pair, N), kernel(triple, N)
    op, ep = quotient(Kp, N)
    ot, et = quotient(Kt, N)
    print("  N = 105: {g_3, g_35} quotient order %d, exponent 2 %s; {g_3, g_5, g_7} quotient order %d, exponent 2 %s"
          % (op, ep, ot, et), flush=True)
    ok = op == 4 and ep and ot == 8 and et
    say("P3 N = 105: {g_3, g_35} has F_2-rank 2 and {g_3, g_5, g_7} F_2-rank 3: %s" % ok)
    return ok


def main():
    r = {"P1": p1(), "P2": p2(), "P3": p3()}
    if CONTROL:
        caught = not any(r.values())
        print("CONTROL: the checks %s the errors made on purpose (P1, P2 and P3 each fail: %s)"
              % ("caught" if caught else "MISSED", caught))
        return 1 if caught else 0
    say("VERDICT: the card's definitions line holds where this seat checks it (P1-P3): %s; failing: %s"
        % (all(r.values()), [k for k, v in r.items() if not v]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
