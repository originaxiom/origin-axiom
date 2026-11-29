#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0102 (fam3-v1-high-01): a second computation of its visible parts.

28 of the card's 94 lines are masked in this seat's copy (its digits hidden). This script checks only what the card
states in lines this seat can read, from the card's own definitions. It imports nothing of the producer's, reads no
file of theirs, and reads no code of the arcs B2013 to B2017 (main's M93 § 4: the trial's arcs).

THE DEFINITIONS USED (the card's definitions line, visible). In the group ring of <C, sigma | C^3 = 1, sigma^2 = 1>
(the free product of Z/3 and Z/2): R = sigma C, L = sigma C^2, X = C sigma C, R^-1 = C^2 sigma, L^-1 = C sigma,
X^-1 = C^2 sigma C^2; W_+ = L + X + R^-1, W_- = R + L^-1 + X^-1, W_6 = W_+ + W_-; Pi_q = (1/3)(1 + w^-q C + w^-2q C^2),
w = exp(2 pi i / 3); W_norm|_0 = (1/2) Pi_0 W_6 Pi_0 and W_norm|_q = Pi_q W_6 Pi_q for q = 1, 2. Weil(5, 1) over
Q[z]/<1 + z + z^2 + z^3 + z^4>: G_5 = sum_b z^(-3 b^2), L_5 = diag(z^(3 j^2)), S_5 = (z^(a c)) / G_5, C_5 = S_5^dag
L_5^dag (dag: transpose and z -> z^-1), P_inv: j -> -j mod 5. J_Theta(w)_{m, r} = sum_{k = m mod 3} k^r exp(pi i w
k^2 / 3) at tau = w = (-1 + i sqrt3)/2. The polynomials: Q_K(x) = x^6 - 6318 x^4 + 34263 x^3 + 3700404 x^2 -
30114990 x - 167935356; R_{K,1}(x) = x^2 (x - 81)(x^2 + 81 x - 2187), the form the card's custody line states.

READINGS, fixed before the run. (i) In "Pi_# W_-^(C) Pi_#" (masked) the projector is Pi_0. (ii) J_Theta's k runs over
all integers, and m, r over {0, 1, 2} with 0^0 = 1; kappa = sigma_max / sigma_min. (iii) R_{K,2}(x) = x (x^2 - a)^2 for
an integer a != 0 (its digits are masked); only what holds for every such a is used. (iv) B_{0,1}^act's sector dims
are [26, 23, 23] (visible in the effect, line 18), and "3_[1,1,1]" and the 2-dim piece are C_5's charge multiplicities
on P_inv's +1 and -1 eigenspaces, a charge q meaning C_5 = w^q there.

THE CONDITION, written before this script was run. The card holds where this seat checks it if and only if all of:
  V1. In the group ring, exactly: the six inverses are the inverses; W_6 + sum_r C^r sigma C^-r = (1 + C + C^2) sigma
      (1 + C + C^2), so W_6 = 9 Pi_0 sigma Pi_0 - sum_r C^r sigma C^-r; the Pi_q are orthogonal idempotents summing to
      1; W_norm|_0 = 3 Pi_0 sigma Pi_0; W_norm|_q = -3 Pi_q sigma Pi_q for q = 1, 2; and Pi_0 W_+ Pi_0 = 3 Pi_0 sigma
      Pi_0 = Pi_0 W_- Pi_0.
  V2. The visible numbers agree with each other: Q_K(x) and Q_K(-x) are irreducible over Q; R_{K,1} has the x^3
      coefficient -8748 (the custody line) and its cubes of roots sum to -531441 = -3^12 (newton_tr3); a degree-23
      sector with characteristic polynomial Q_K^3 R_{K,1} has rank 21 and cubic trace -839808 (tr3_m1's q = 1 entry);
      one with Q_K(-x)^3 R_{K,2} has rank 22 and cubic trace 308367 (its q = 2 entry), for every a of reading (iii);
      0 - 839808 + 308367 = -531441 (the 72-dim total, j_mult's first entry); and j_mult sums to 0.
  V3. |exp(2 pi i w)|^-n = exp(n pi sqrt3) to 1e-40, and these lie in [230, 231], [53252, 53253] and [12288743,
      12288744] for n = 1, 2, 3.
  V4. Exactly over Q[z]/<Phi_5>: G_5^2 = 5; S_5^2 = P_inv; tr S_5^2 = 1; C_5^3 = I_5; C_5 commutes with S_5^2; and
      C_5's charge multiplicities are [1, 1, 1] on P_inv's +1 eigenspace and [0, 1, 1] on its -1 eigenspace (numerical
      traces at 50 digits, each within 1e-30 of an integer). Then the convolutions of [26, 23, 23] with these give
      [72, 72, 72] and [46, 49, 49] (E1's tensor_dims).
  V5. kappa(J_Theta(w)) lies in [2.423250, 2.423251] under reading (ii).
  Any one failing is a fault in the card as this seat reads it, or in this seat's reading; the note says which.
Information lines: kappa under k >= 0 and k >= 1; under the reading that p = 2's orbits are O_2, O_4, O_8 and O_16 (the
moduli are masked), the sizes of the <v_L, v_R>-orbits of (3, 3, 3); C_5's eigenvalues.

PRIOR, by hand, before the run: V1 holds (worked by hand); V2 holds (its Newton sums worked by hand: p_3(Q_K) =
3 e_3 = -102789, so 3 p_3 + p_3(R_{K,1}) = -308367 - 531441); V3 holds (exp(pi sqrt3) is about 230.8); V4's charges
[1, 1, 1] and [0, 1, 1], the latter being what [46, 49, 49] needs; no prior on C_5^3 = I or on V5.

NOT CHECKED HERE: everything whose definitions are masked: the cusp orbits at p = 2, 3, 5 in the verdict, |Fix(C)|,
the A_4 orders, O5_unhalved, K_27, Q_216, K_cusp, K_p, the Clifford-Mackey summands, the operators Y_a, H_a and K_skew
themselves, so the ranks [26, 23, 23] and [0, 21, 22] and the polynomials are checked only for agreement with each
other; the flat m = 0 block, the curved sectors' traces, the 216-dim total, the scrambling invariance, the Sturm
brackets of kappa(Y_a|_q); the producer's control and countercheck.

    python3 relays/chat1_2026-11-29_peer_q0102/q0102_check.py            # the check; exits 0 when V1-V5 hold
    python3 relays/chat1_2026-11-29_peer_q0102/q0102_check.py --control  # one input made wrong per part; exits 1
"""
import sys
from fractions import Fraction as Fr

import mpmath as mp
import sympy as sp

CONTROL = "--control" in sys.argv
mp.mp.dps = 60


def say(text):
    print("DECISIVE: " + text, flush=True)


# ---------------------------------------------------------------- V1: the group ring of Z/3 * Z/2, over Q(w)
# a word is a tuple of syllables: "s" for sigma, 1 or 2 for C^1, C^2; reduced: no "s" "s", no adjacent powers
def reduce_word(w):
    out = []
    for x in w:
        if out and x == "s" and out[-1] == "s":
            out.pop()
        elif out and x != "s" and out[-1] != "s":
            e = (out.pop() + x) % 3
            if e:
                out.append(e)
        elif x == 0:
            continue
        else:
            out.append(x)
    return tuple(out)


# Q(w) as pairs (a, b) = a + b w, w^2 = -1 - w
def qmul(x, y):
    a, b = x
    c, d = y
    return (a * c - b * d, a * d + b * c - b * d)


def qadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


ZERO, ONE, W1 = (Fr(0), Fr(0)), (Fr(1), Fr(0)), (Fr(0), Fr(1))


def wpow(n):
    n %= 3
    return [ONE, W1, (Fr(-1), Fr(-1))][n]


def el(*pairs):
    """a group-ring element from (coefficient, word) pairs"""
    out = {}
    for c, w in pairs:
        w = reduce_word(w)
        out[w] = qadd(out.get(w, ZERO), c)
    return {w: c for w, c in out.items() if c != ZERO}


def add(*xs):
    out = {}
    for x in xs:
        for w, c in x.items():
            out[w] = qadd(out.get(w, ZERO), c)
    return {w: c for w, c in out.items() if c != ZERO}


def scale(x, c):
    return {w: qmul(c, v) for w, v in x.items() if qmul(c, v) != ZERO}


def mul(*xs):
    out = {(): ONE}
    for x in xs:
        new = {}
        for w1, c1 in out.items():
            for w2, c2 in x.items():
                w = reduce_word(w1 + w2)
                new[w] = qadd(new.get(w, ZERO), qmul(c1, c2))
        out = {w: c for w, c in new.items() if c != ZERO}
    return out


def v1():
    one, C, C2, s = el((ONE, ())), el((ONE, (1,))), el((ONE, (2,))), el((ONE, ("s",)))
    R, L, X = mul(s, C), mul(s, C2), mul(C, s, (C2 if CONTROL else C))      # wrong on purpose in the control: C s C^2
    Ri, Li, Xi = mul(C2, s), mul(C, s), mul(C2, s, C2)
    inv_ok = all(mul(a, b) == one == mul(b, a) for a, b in ((R, Ri), (L, Li), (el((ONE, (1, "s", 1))), Xi)))
    Wp, Wm = add(L, X, Ri), add(R, Li, Xi)
    W6 = add(Wp, Wm)
    conj = add(s, mul(C, s, C2), mul(C2, s, C))
    S1 = add(one, C, C2)
    ident = add(W6, conj) == mul(S1, s, S1)
    third = (Fr(1, 3), Fr(0))
    Pi = [scale(add(one, scale(C, wpow(-q)), scale(C2, wpow(-2 * q))), third) for q in range(3)]
    idem = all(mul(Pi[a], Pi[b]) == (Pi[a] if a == b else {}) for a in range(3) for b in range(3))
    idem = idem and add(*Pi) == one
    P0sP0 = mul(Pi[0], s, Pi[0])
    norm0 = scale(mul(Pi[0], W6, Pi[0]), (Fr(1, 2), Fr(0))) == scale(P0sP0, (Fr(3), Fr(0)))
    normq = all(mul(Pi[q], W6, Pi[q]) == scale(mul(Pi[q], s, Pi[q]), (Fr(-3), Fr(0))) for q in (1, 2))
    pm = mul(Pi[0], Wp, Pi[0]) == scale(P0sP0, (Fr(3), Fr(0))) == mul(Pi[0], Wm, Pi[0])
    ok = inv_ok and ident and idem and norm0 and normq and pm
    print("  V1: inverses %s; W_6 + sum C^r s C^-r = (1 + C + C^2) s (1 + C + C^2) %s; Pi_q orthogonal idempotents "
          "summing to 1 %s; W_norm|_0 = 3 Pi_0 s Pi_0 %s; W_norm|_q = -3 Pi_q s Pi_q %s; "
          "Pi_0 W_+- Pi_0 = 3 Pi_0 s Pi_0 %s" % (inv_ok, ident, idem, norm0, normq, pm), flush=True)
    say("V1 the group-ring identity W_6 = 9 Pi_0 sigma Pi_0 - sum C^r sigma C^-r and its projections hold exactly: %s"
        % ok)
    return ok


# ---------------------------------------------------------------- V2: the visible numbers against each other
def v2():
    x = sp.symbols("x")
    c3 = 34264 if CONTROL else 34263                                    # wrong on purpose in the control
    QK = sp.Poly(x ** 6 - 6318 * x ** 4 + c3 * x ** 3 + 3700404 * x ** 2 - 30114990 * x - 167935356, x)
    QKm = sp.Poly(QK.as_expr().subs(x, -x), x)
    irr = QK.is_irreducible and QKm.is_irreducible
    RK1 = sp.Poly(x ** 2 * (x - 81) * (x ** 2 + 81 * x - 2187), x)

    def p3(P):
        """sum of the cubes of the roots, by Newton's identities"""
        c = P.all_coeffs()
        n = P.degree()
        e = [1] + [(-1) ** k * c[k] / c[0] for k in range(1, n + 1)] + [0, 0, 0]
        return e[1] ** 3 - 3 * e[1] * e[2] + 3 * e[3]

    def zero_mult(P):
        c = P.all_coeffs()[::-1]
        return next(k for k, v in enumerate(c) if v != 0)

    cust = RK1.coeff_monomial(x ** 3) == -8748
    newton = p3(RK1) == -531441 == -3 ** 12
    P1 = QK ** 3 * RK1
    s1 = P1.degree() == 23 and P1.degree() - zero_mult(P1) == 21 and p3(P1) == -839808
    a = sp.symbols("a", nonzero=True)
    RK2 = sp.Poly(x * (x ** 2 - a) ** 2, x)
    p3_RK2 = sp.simplify(p3(RK2))
    # rank 22 for every a != 0: R_K2's constant term is 0 and its x coefficient a^2 is not, and Q_K(-x)(0) != 0
    rank22 = RK2.coeff_monomial(1) == 0 and RK2.coeff_monomial(x) == a ** 2 and QKm.eval(0) != 0
    s2 = (3 * p3(QKm) + p3_RK2) == 308367 and (QKm ** 3).degree() + RK2.degree() == 23 and rank22
    tot = 0 + p3(P1) + 308367 == -531441
    jm = sum([-531441, -531441, 1062882]) == 0 and 1062882 == 2 * 3 ** 12
    ok = bool(irr and cust and newton and s1 and s2 and tot and jm)
    print("  V2: Q_K(x), Q_K(-x) irreducible %s; R_K1's x^3 coefficient -8748 %s; p_3(R_K1) = -3^12 %s; q = 1 "
          "sector (degree 23, rank 21, p_3 = -839808) %s; q = 2 sector (rank 22, p_3 = 308367, any a) %s; 72-dim "
          "total -3^12 %s; j-multiplet sums to 0 %s; p_3(Q_K) = %s" % (irr, cust, newton, s1, s2, tot, jm, p3(QK)),
          flush=True)
    say("V2 the visible polynomials, ranks and cubic traces agree with each other: %s" % ok)
    return ok


# ---------------------------------------------------------------- V3: the nome's inverse powers
def v3():
    w = mp.mpc(-0.5, mp.sqrt(3) / 2)
    if CONTROL:
        w = mp.mpc(0, mp.sqrt(3))                                       # wrong on purpose in the control: tau = i sqrt3
    q = mp.exp(2j * mp.pi * w)
    box = [(230, 231), (53252, 53253), (12288743, 12288744)]
    ok = True
    vals = []
    for n in (1, 2, 3):
        v = abs(q) ** (-n)
        vals.append(v)
        ok = ok and abs(v - mp.exp(n * mp.pi * mp.sqrt(3))) < mp.mpf(10) ** -40 and box[n - 1][0] <= v <= box[n - 1][1]
    print("  V3: |q|^-n for n = 1, 2, 3: %s" % ", ".join(mp.nstr(v, 15) for v in vals), flush=True)
    say("V3 |q_mod(w)|^-n = exp(n pi sqrt3) lies in [230, 231], [53252, 53253], [12288743, 12288744]: %s" % bool(ok))
    return bool(ok)


# ---------------------------------------------------------------- V4: Weil(5, 1), exactly and then its charges
def v4():
    z = sp.symbols("z")
    PHI5 = sp.Poly(z ** 4 + z ** 3 + z ** 2 + z + 1, z)

    def red(e):
        return sp.Poly(sp.expand(e), z).rem(PHI5).as_expr()

    def rm(M):
        return M.applyfunc(red)

    def dag(M):
        return rm(M.T.applyfunc(lambda e: sp.expand(e).subs(z, z ** 4)))

    G5 = red(sum(z ** ((-3 * b * b) % 5) for b in range(5)))
    g_ok = red(G5 * G5) == 5
    S5 = rm(sp.Matrix(5, 5, lambda a, c: z ** ((a * c) % 5) * G5 / 5))
    lexp = 2 if CONTROL else 3                                          # wrong on purpose in the control: z^(2 j^2)
    L5 = sp.diag(*[z ** ((lexp * j * j) % 5) for j in range(5)])
    S2 = rm(S5 * S5)
    Pinv = sp.Matrix(5, 5, lambda a, c: 1 if (a + c) % 5 == 0 else 0)
    s2_ok = S2 == Pinv and S2.trace() == 1
    C5 = rm(dag(S5) * dag(L5))
    c3_ok = rm(C5 * C5 * C5) == sp.eye(5)
    comm = rm(C5 * S2 - S2 * C5) == sp.zeros(5, 5)
    zn = mp.exp(2j * mp.pi / 5)
    Cn = mp.matrix(5, 5)
    for i in range(5):
        for j in range(5):
            cfs = sp.Poly(C5[i, j], z).all_coeffs()[::-1]
            Cn[i, j] = sum(mp.mpf(sp.Rational(cf).p) / sp.Rational(cf).q * zn ** k for k, cf in enumerate(cfs))
    Pn = mp.matrix(5, 5)
    for i in range(5):
        for j in range(5):
            Pn[i, j] = int(Pinv[i, j])
    I5 = mp.eye(5)
    wn = mp.exp(2j * mp.pi / 3)
    mult = {}
    near = True
    for sgn in (1, -1):
        P = (I5 + sgn * Pn) * mp.mpf(0.5)
        row = []
        for q in range(3):
            Pq = (I5 + wn ** (-q) * Cn + wn ** (-2 * q) * Cn * Cn) / 3
            t = sum((P * Pq)[i, i] for i in range(5))
            near = near and abs(t - mp.nint(t.real)) < mp.mpf(10) ** -30
            row.append(int(mp.nint(t.real)))
        mult[sgn] = row
    ch_ok = near and mult[1] == [1, 1, 1] and mult[-1] == [0, 1, 1]
    d = [26, 23, 23]

    def conv(m):
        return [sum(m[c] * d[(q - c) % 3] for c in range(3)) for q in range(3)]

    tens = [conv(mult[1]), conv(mult[-1])]
    t_ok = tens == [[72, 72, 72], [46, 49, 49]]
    ev = mp.eig(Cn)[0]
    ok = bool(g_ok and s2_ok and c3_ok and comm and ch_ok and t_ok)
    print("  V4: G_5^2 = 5 %s; S_5^2 = P_inv with trace 1 %s; C_5^3 = I %s; [C_5, S_5^2] = 0 %s; charges +1: %s, "
          "-1: %s (near integers %s); tensor dims %s" % (g_ok, s2_ok, c3_ok, comm, mult[1], mult[-1], near, tens),
          flush=True)
    print("  (information) C_5's eigenvalues: %s" % ", ".join(mp.nstr(e, 8) for e in ev), flush=True)
    say("V4 Weil(5, 1): G_5^2 = 5, S_5^2 = P_inv, C_5^3 = I, charges [1, 1, 1] and [0, 1, 1], tensor dims "
        "[[72, 72, 72], [46, 49, 49]]: %s" % ok)
    return ok


# ---------------------------------------------------------------- V5: the jet matrix's condition number
def kappa(tau, ks):
    J = mp.matrix(3, 3)
    for m in range(3):
        for r in range(3):
            J[m, r] = sum((mp.mpf(k) ** r if (k or r) else mp.mpf(1)) * mp.exp(1j * mp.pi * tau * k * k / 3)
                          for k in ks if k % 3 == m)
    H = J.H * J
    ev = sorted(mp.re(e) for e in mp.eighe(H)[0])
    return mp.sqrt(ev[-1] / ev[0])


def v5():
    w = mp.mpc(-0.5, mp.sqrt(3) / 2)
    tau = mp.mpc(0, 1) if CONTROL else w                                # wrong on purpose in the control: tau = i
    kap = kappa(tau, range(-80, 81))
    ok = bool(mp.mpf("2.423250") <= kap <= mp.mpf("2.423251"))
    print("  V5: kappa(J_Theta) with k over all integers = %s" % mp.nstr(kap, 15), flush=True)
    print("  (information) with k >= 0: %s; with k >= 1: %s"
          % (mp.nstr(kappa(w, range(0, 81)), 12), mp.nstr(kappa(w, range(1, 81)), 12)), flush=True)
    say("V5 kappa(J_Theta(w)) lies in [2.423250, 2.423251], k over all integers: %s" % ok)
    return ok


# ---------------------------------------------------------------- information: p = 2's orbits, one reading
def orbit_sizes():
    out = []
    for M in (2, 4, 8, 16):
        seen = {(3 % M, 3 % M, 3 % M)}
        todo = list(seen)
        while todo:
            x, y, z = todo.pop()
            for n in ((x, z, (x * z - y) % M), (z, y, (y * z - x) % M)):
                if n not in seen:
                    seen.add(n)
                    todo.append(n)
        out.append(len(seen))
    print("  (information) under the reading O_2, O_4, O_8, O_16: <v_L, v_R>-orbit sizes of (3, 3, 3): %s" % out,
          flush=True)


def main():
    r = {"V1": v1(), "V2": v2(), "V3": v3(), "V4": v4(), "V5": v5()}
    orbit_sizes()
    if CONTROL:
        caught = not any(r.values())
        print("CONTROL: the checks %s the errors made on purpose (V1-V5 each fail: %s)"
              % ("caught" if caught else "MISSED", caught))
        return 1 if caught else 0
    ok = all(r.values())
    say("VERDICT: the card holds where this seat checks it (V1-V5): %s; failing: %s"
        % (ok, [k for k, v in r.items() if not v]))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
