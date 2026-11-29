#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0078 (fam3-v1-high-02, refiling Q0060): a second computation in other code.

Q0078 refiles Q0060 with its definitions written out: the Weil matrices built from U_T and U_S, the Galois action as
the substitution zeta -> zeta_u, the Weyl chords, A_4, B_4 and Sym^2 over Z[omega]/(15), and the N = 105 Legendre
signs. This script checks its definitions line in exact cyclotomic arithmetic, using this seat's own field code from
its Q0060 check (relays/chat1_2026-11-29_peer_q0060/q0060_check.py, copied in unchanged). It imports nothing of the
producer's and reads no file of theirs.

THE DEFINITIONS USED (the card's definitions line). N = 15, zeta = e^(2 pi i/15), inv2 = 8. U_T = diag(zeta^(8 j^2)),
U_S = 15^(-1/2) [zeta^(-jk)], U_S^-1 = 15^(-1/2) [zeta^(jk)], U_L = U_S^-1 U_T^-1 U_S, U_A = U_T U_L, P_15 = U_S^2.
So U_A = (1/15) [sum_k zeta^(8 j^2 + jk - 8 k^2 - kl)], with entries in Q(zeta_15). The card's substitution
zeta -> zeta_u is the Galois map sigma_u on every entry, with 15^(-1/2) fixed (it enters only sqrt(15) tr U_S, as
sum_j zeta^(-j^2)). g_3 = sum_{a=1,2} (a/3) zeta^(5a), g_5 = sum_{b=1..4} (b/5) zeta^(3b), g_15 = g_3 g_5. Weyl chords
W(p, q)_jk = [k = j - p] zeta^(8 p q + q j). Over Z[omega]/(15): A_4 = [[1, 1], [0, 1]], B_4 = [[1, 0], [-omega, 1]],
Sym^2([[a, b], [c, d]]) = [[a^2, 2ab, b^2], [ac, ad + bc, bd], [c^2, 2cd, d^2]], M_chord = Sym^2(A_4 B_4) -
Sym^2(B_4 A_4). This seat's reading of the sign vectors: each unit u gives (s_u(g_3), s_u(g_5), s_u(g_15), 0), with
s_u(g) = 0 or 1 as sigma_u fixes or negates g, and theta gives (0, 0, 0, 1), as theta negates M_chord and fixes the
Gauss sums; their F_2-span is the group, of order 2^rank.

THE CONDITION, written before any of this was run. The card holds where this seat checks it if and only if all of:
  R1. (Z/15)^x = {1, 2, 4, 7, 8, 11, 13, 14}; g_3^2 = -3, g_5^2 = 5, g_15^2 = -15 exactly; the card's g_3 and g_5 equal
      the quadratic sums sum_x zeta_3^(x^2) and sum_x zeta_5^(x^2); the Hecke count
      |{(a, b) : (a + 2b)(a + b) - b^2 = 1 mod 15}| is 40.
  R2. P_15 = U_S^2 is the parity; U_A is unitary and commutes with P_15; the seven parity-even observables (g_3, g_5,
      g_15, tr U_A, tr U_A^2, tr(P_15 U_A), sqrt(15) tr U_S) have kernel {1, 4} under the substitution, and the
      quotient has order 4 and exponent 2.
  R3. The kernel of the pair (tr(W(1, 0) U_A), tr(W(0, 1) U_A)) under the substitution is {1}.
  R4. tr(Sym^2(A_4 B_4)^k) = tr(Sym^2(B_4 A_4)^k) mod 15 for k = 1, 2, 3; exactly 6 of M_chord's 9 entries are non-zero
      mod 15; word reversal negates M_chord; the sign vectors have F_2-rank 3, so the group has order 8.
  R5. At N = 105, the 48 units' Legendre vectors ((u/3), (u/5), (u/7)) have F_2-rank 3, and ((u/3), (u/5)(u/7)) rank 2.
  Any one failing is a fault in the card as this seat reads it, or in this seat's reading; the note says which.
Information lines: each observable's value and orbit size; U_A against B446's formula U_weil(A) (main's pipeline.py,
rewritten in this seat's Q0060 check), up to a scalar.

PRIOR, by hand, before the run: R1, R2, R4 and R5 hold (R2's kernel is fixed by g_3 and g_5 alone, as in Q0060; R4's
trace equality holds because B_4 A_4 is conjugate to A_4 B_4). R3 is new here, and this seat has no prior on it.

THE CONTROL, AND WHAT CHANGED AFTER THE FIRST RUN (the condition is unchanged). The first control run (at
ed35c283b's successor 30d2b7e84, q0078_control_out_run1.txt) missed R2's planted input: with g_5 made rational
(weights (b^2/5) = 1), the kernel stays {1, 4}, since tr U_A^2 and tr(P_15 U_A) carry the same character mod 5. R2's
planted input is now the quartic sum sum_x zeta_5^(x^4), which no quadratic character can match; the check itself is
unchanged, and the decisive run was repeated with this script (run 2). Main's sandboxed rerun then returned
run 2 at intake, since the script changed sys.path to import this seat's Q0060 code; that code is now copied in
unchanged, nothing else changed, and the run was repeated again (run 3).

NOT CHECKED HERE: the masked effect and scope lines; P-642's conjecture, and how S02, S03, CKM and theta are
conditioned; the second computation in F_61; the card's controls.

    python3 relays/chat1_2026-11-29_peer_q0078/q0078_check.py            # the check; exits 0, prints the verdict
    python3 relays/chat1_2026-11-29_peer_q0078/q0078_check.py --control  # one input made wrong per part; exits 1
"""
import cmath
import math
import sys
from fractions import Fraction


CONTROL = "--control" in sys.argv
N = 15


# ---------------------------------------------------------------- this seat's field code, copied unchanged from its
# Q0060 check (relays/chat1_2026-11-29_peer_q0060/q0060_check.py): exact arithmetic in Q(zeta_n)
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


def weil_exponents(B, N):
    (a, b), (c, d) = B
    assert math.gcd(b % N, N) == 1
    ib2 = pow(2 * b % N, -1, N)
    return [[(ib2 * (a * k * k - 2 * j * k + d * j * j)) % N for k in range(N)] for j in range(N)]


def say(text):
    print("DECISIVE: " + text, flush=True)


def leg(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def g3_card():
    return sum((Z.powers(N, [5 * a], leg(a, 3)) for a in (1, 2)), Z(N))


def g5_card(power=1):
    return sum((Z.powers(N, [3 * b], leg(pow(b, power, 5), 5)) for b in (1, 2, 3, 4)), Z(N))


# ---------------------------------------------------------------- R1
def r1():
    U = units(N)
    g3, g5 = g3_card(), g5_card()
    g15 = g3 * g5
    sq = (g3 * g3 == -3) and (g5 * g5 == 5) and (g15 * g15 == -15)
    quad = (g3 == Z.powers(N, [5 * x * x for x in range(3)])) and (g5 == Z.powers(N, [3 * x * x for x in range(5)]))
    t = 4 if CONTROL else 3                                # wrong on purpose in the control: (a + 3b)(a + b) - b^2
    h = sum(1 for a in range(N) for b in range(N) if ((a + (t - 1) * b) * (a + b) - b * b) % N == 1)
    ok = U == [1, 2, 4, 7, 8, 11, 13, 14] and sq and quad and h == 40
    print("  units %s; squares %s; the card's sums are the quadratic sums %s; Hecke count %d" % (U, sq, quad, h),
          flush=True)
    say("R1 the units, the Gauss squares and sums, the Hecke count 40: %s" % ok)
    return ok


# ---------------------------------------------------------------- the card's U_A, exactly
def UA_entries():
    """(U_A)_jl as elements of Q(zeta_15): (1/15) sum_k zeta^(8 j^2 + jk - 8 k^2 - kl)."""
    return [[Z.powers(N, [8 * j * j + j * k - 8 * k * k - k * l for k in range(N)]) * Fraction(1, 15)
             for l in range(N)] for j in range(N)]


def UA_float():
    z = cmath.exp(2j * math.pi / N)
    return [[sum(z ** ((8 * j * j + j * k - 8 * k * k - k * l) % N) for k in range(N)) / 15 for l in range(N)]
            for j in range(N)]


def r2(UA):
    # P_15 = U_S^2: (1/15) sum_k zeta^(-jk - kl) = [j + l = 0]
    par = all(Z.powers(N, [-j * k - k * l for k in range(N)]) * Fraction(1, 15) == (1 if (j + l) % N == 0 else 0)
              for j in range(N) for l in range(N))
    F = UA_float()
    unit = max(abs(sum(F[i][k] * F[j][k].conjugate() for k in range(N)) - (1 if i == j else 0))
               for i in range(N) for j in range(N)) < 1e-12
    commP = max(abs(F[(-j) % N][(-l) % N] - F[j][l]) for j in range(N) for l in range(N)) < 1e-12
    tr1 = sum((UA[j][j] for j in range(N)), Z(N))
    # tr U_A^2 = (1/225) sum over j, l, k, k' of zeta^(e(j,l,k) + e(l,j,k'))
    ex = []
    for j in range(N):
        for l in range(N):
            for k in range(N):
                a = 8 * j * j + j * k - 8 * k * k - k * l
                for k2 in range(N):
                    ex.append(a + 8 * l * l + l * k2 - 8 * k2 * k2 - k2 * j)
    tr2 = Z.powers(N, ex) * Fraction(1, 225)
    trP = sum((UA[(-j) % N][j] for j in range(N)), Z(N))
    trS = Z.powers(N, [-j * j for j in range(N)])           # sqrt(15) tr U_S
    g3 = g3_card()
    g5 = Z.powers(N, [3 * pow(x, 4, 5) for x in range(5)]) if CONTROL else g5_card()   # control: a quartic sum
    named = [("g_3", g3), ("g_5", g5), ("g_15", g3 * g5), ("tr U_A", tr1), ("tr U_A^2", tr2), ("tr(P_15 U_A)", trP),
             ("sqrt15 tr U_S", trS)]
    for name, m in named:
        v = m.value()
        print("  %-14s orbit size %d, value %.10f %+.10fi" % (name, orbit_size(m, N), v.real, v.imag), flush=True)
    K = kernel([m for _, m in named], N)
    order, exp2 = quotient(K, N)
    # information: U_A against B446's U_weil(A), up to a scalar
    EW = weil_exponents([[2, 1], [1, 1]], N)
    z = cmath.exp(2j * math.pi / N)
    W = [[z ** EW[j][l] / math.sqrt(N) for l in range(N)] for j in range(N)]
    c = W[0][0] / F[0][0]
    prop = max(abs(W[j][l] - c * F[j][l]) for j in range(N) for l in range(N)) < 1e-12
    print("  P_15 the parity %s; U_A unitary %s, commutes with P_15 %s; (information) B446's U_weil(A) = c U_A with "
          "c = %.10f %+.10fi: %s" % (par, unit, commP, c.real, c.imag, prop), flush=True)
    ok = par and unit and commP and K == [1, 4] and order == 4 and exp2
    say("R2 the seven observables' kernel is %s, the quotient of order %d, exponent 2 %s (the card: {1, 4}, V_4): %s"
        % (K, order, exp2, ok))
    return ok


def r3(UA):
    def chord_trace(p, q):
        # tr(W(p, q) U_A) = sum_j zeta^(8pq + qj) (U_A)_{j - p, j}
        acc = Z(N)
        for j in range(N):
            acc = acc + Z.powers(N, [8 * p * q + q * j]) * UA[(j - p) % N][j]
        return acc
    pair = [chord_trace(1, 0), chord_trace(0, 1)]
    if CONTROL:
        pair = [Z.const(N, 1), Z.const(N, 2)]               # wrong on purpose in the control: rational inputs
    for name, m in zip(("tr(W(1,0) U_A)", "tr(W(0,1) U_A)"), pair):
        v = m.value()
        print("  %-15s orbit size %d, value %.10f %+.10fi" % (name, orbit_size(m, N), v.real, v.imag), flush=True)
    K = kernel(pair, N)
    ok = K == [1]
    say("R3 the Weyl-chord pair's kernel is %s (the card: {1}): %s" % (K, ok))
    return ok


# ---------------------------------------------------------------- R4, over Z[omega]/(15)
def zw_mul(x, y):
    (a, b), (c, d) = x, y                                   # (a + b w)(c + d w), w^2 = -1 - w
    return ((a * c - b * d) % N, (a * d + b * c - b * d) % N)


def zw_add(x, y):
    return ((x[0] + y[0]) % N, (x[1] + y[1]) % N)


def mat_mul(X, Y):
    n, m, p = len(X), len(Y), len(Y[0])
    out = [[(0, 0)] * p for _ in range(n)]
    for i in range(n):
        for j in range(p):
            acc = (0, 0)
            for k in range(m):
                acc = zw_add(acc, zw_mul(X[i][k], Y[k][j]))
            out[i][j] = acc
    return out


def sym2(M):
    (a, b), (c, d) = M
    two = (2, 0)
    return [[zw_mul(a, a), zw_mul(two, zw_mul(a, b)), zw_mul(b, b)],
            [zw_mul(a, c), zw_add(zw_mul(a, d), zw_mul(b, c)), zw_mul(b, d)],
            [zw_mul(c, c), zw_mul(two, zw_mul(c, d)), zw_mul(d, d)]]


def tr(M):
    acc = (0, 0)
    for i in range(len(M)):
        acc = zw_add(acc, M[i][i])
    return acc


def r4():
    one, zero, mw = (1, 0), (0, 0), (0, N - 1)
    A4 = [[one, one], [zero, one]]
    B4 = [[one, zero], [mw, one]]
    S_ab, S_ba = sym2(mat_mul(A4, B4)), sym2(mat_mul(B4, A4))
    eq = True
    P1, P2 = S_ab, S_ba
    for k in (1, 2, 3):
        eq = eq and tr(P1) == tr(P2)
        P1, P2 = mat_mul(P1, S_ab), mat_mul(P2, S_ba)
    Mc = [[zw_add(S_ab[i][j], ((-S_ba[i][j][0]) % N, (-S_ba[i][j][1]) % N)) for j in range(3)] for i in range(3)]
    nonzero = sum(1 for i in range(3) for j in range(3) if Mc[i][j] != (0, 0))
    Mrev = [[zw_add(S_ba[i][j], ((-S_ab[i][j][0]) % N, (-S_ab[i][j][1]) % N)) for j in range(3)] for i in range(3)]
    negated = all(zw_add(Mrev[i][j], Mc[i][j]) == (0, 0) for i in range(3) for j in range(3))
    g3, g5 = g3_card(), g5_card()
    g15 = g3 * g5
    vecs = []
    for u in units(N):
        vecs.append(tuple(0 if m.sigma(u) == m else 1 for m in (g3, g5, g15)) + (0,))
    theta_sign = 0 if CONTROL else (1 if negated else 0)   # wrong on purpose in the control: theta read as trivial
    vecs.append((0, 0, 0, theta_sign))
    rank = f2_rank(vecs)
    print("  traces equal for k = 1, 2, 3: %s; M_chord non-zero entries mod 15: %d; word reversal negates it: %s; "
          "sign vectors' F_2-rank %d, group order %d" % (eq, nonzero, negated, rank, 2 ** rank), flush=True)
    ok = eq and nonzero == 6 and negated and rank == 3
    say("R4 Sym^2 traces equal, 6 non-zero entries, negated by theta, F_2-rank 3 (order 8): %s" % ok)
    return ok


def f2_rank(vecs):
    rows = [int("".join(map(str, v)), 2) for v in vecs]
    rank = 0
    while rows:
        piv = max(rows)
        if piv == 0:
            break
        rows.remove(piv)
        top = piv.bit_length() - 1
        rows = [r ^ piv if (r >> top) & 1 else r for r in rows]
        rank += 1
    return rank


def r5():
    M = 105
    U = [u for u in range(1, M) if math.gcd(u, M) == 1]
    bit = lambda s: 0 if s == 1 else 1                     # noqa: E731
    third = 3 if CONTROL else 7                             # wrong on purpose in the control: (u/3) for (u/7)
    triple = [(bit(leg(u, 3)), bit(leg(u, 5)), bit(leg(u, third))) for u in U]
    pair = [(bit(leg(u, 3)), bit(leg(u, 5) * leg(u, 7))) for u in U]
    rt, rp = f2_rank(triple), f2_rank(pair)
    print("  N = 105: %d units; ranks %d and %d" % (len(U), rt, rp), flush=True)
    ok = len(U) == 48 and rt == 3 and rp == 2
    say("R5 N = 105: F_2-ranks 3 and 2: %s" % ok)
    return ok


def main():
    UA = UA_entries()
    r = {"R1": r1(), "R2": r2(UA), "R3": r3(UA), "R4": r4(), "R5": r5()}
    if CONTROL:
        caught = not any(r.values())
        print("CONTROL: the checks %s the errors made on purpose (R1-R5 each fail: %s)"
              % ("caught" if caught else "MISSED", caught))
        return 1 if caught else 0
    say("VERDICT: the card holds where this seat checks it (R1-R5): %s; failing: %s"
        % (all(r.values()), [k for k, v in r.items() if not v]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
