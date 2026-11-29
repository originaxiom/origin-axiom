#!/usr/bin/env python3
"""P-630, part B, refiled (Q0012's settlement): the metallic trace maps' cone-point spectrum at V = 0, against
B1788's exponents on B1785's 41 lines. Data-free: B1788's exponents are the record's own tropical prediction.

    python3 relays/chat1_2026-11-29_p630_refile/p630b_check.py            # decisive: exit 0 when the claim holds
    python3 relays/chat1_2026-11-29_p630_refile/p630b_check.py --control  # one input made wrong per part; exits 1

Self-contained. The helpers (polys to predict, U, Tm, fricke, six_cycle, mu_of_V, exponent_sets, gcd_frac,
odd_multiples, all_equal) are copied from this seat's sealed p630_trace.py of 2026-11-25 (relays/chat1_2026-11-25_p630/,
SHA-256 b2bd98cf28cc8fba), each AST-identical to its original. The checks b1, b2 and main are new: b1 and b2 are that
script's cell_C1 and cell_C2 with a control switch; main carries this script's criteria.

THE EXPONENTS, PINNED ON MAIN. B1788's tropical prediction is the block below, verbatim from main's
frontier/B1788_the_closed_form_of_the_exponents/verification/tropical.py at 88a1e94745efd703a4768d8e8324651774cfce56
(file SHA-256 82a0da54bb122908), lines 11-52. B1785's 41 lines are the 41 distinct values of "alpha" in main's
frontier/B1785_the_slope_sets_the_exponents/verification/exponents.json at the same commit (file SHA-256
541552c89269f6bc), listed in ALPHAS below. On each line, the exponents are the leading exponents of m2/m3 and of m1/m3
in the up, down and lepton sectors, each in the readings S and S~: six m2/m3 and six m1/m3 exponents a line. The script
prints them all, line by line, and a DECISIVE line carries the SHA-256 of that table.

THE OBJECTS. T_m(x, y, z) = (y, U_{m-1}(y) z - U_{m-2}(y) x, U_m(y) z - U_{m-1}(y) x), U_n the Chebyshev polynomials of
the second kind, preserves I = x^2 + y^2 + z^2 - 2xyz - 1 (B471's metallic family on B181's surfaces I = V; V = 0 is
the free chain's end). At a periodic point, y = ln|mu| / ln(lambda_m) per step for an eigenvalue mu of the Jacobian,
lambda_m = (m + sqrt(m^2 + 4))/2. A set of exponents "lies in the spectrum" if every positive exponent is u y for one
unit u > 0 and some y of the spectrum. At V = 0 the spectrum of T_m is {0, -2, +2} (B1), so a line's set lies in one
direction's spectrum iff its positive exponents are all equal; and in the cone-point spectrum of T_1 to T_8 together
iff each is an odd multiple of their greatest common divisor (ln lambda_m / ln lambda_n is rational only within one
quadratic field, where it is a ratio of odd integers: the import of the old card, not re-derived).

THE CONDITION, written before this script's run. This seat knows the sealed outputs of 2026-11-25 (and its returned
card's counts); these criteria are the claim's own content, not those outputs. The claim holds iff all of:
  B1. For m = 1 to 8, T_m preserves I, fixes (1, 1, 1), and its Jacobian there has the characteristic polynomial
      (mu + 1)(mu^2 - (m^2 + 2) mu + 1), so the spectrum is y = 0, -2, +2 exactly.
  B2. The six-cycle's Jacobian (T_1^6 at (0, 0, sqrt(1 + V))) has the eigenvalue 1, its multiplier at V = 0 is phi^6
      within 1e-12, and the multiplier increases with V on [0, 10] (201 points).
  B3. The pinned m2/m3 exponents equal B1788's closed form 1/2 - (||2 q_L alpha|| + ||2 q_R alpha||)/2 in all 246 cases.
  B4. With one unit for every line: the positive exponents over all 41 lines are not all odd multiples of one common
      divisor, for the m2/m3 set and for the m2/m3 and m1/m3 sets together. So no one unit puts B1788's exponents in
      the V = 0 cone-point spectrum of T_1 to T_8.
  B5. No line's m2/m3 and m1/m3 positive exponents together lie in one direction's spectrum (all equal): 0 of 41.
Information lines, outside the verdict: the per-line table; the counts of lines whose sets lie in a spectrum one line
at a time (the returned card's C5 and C6 counts).

NOT CLAIMED: anything inside the surfaces (V > 0), where the multiplier takes every value in a range once, so any one
ratio is matched by one V; any line taken alone; data of any kind.
"""
import hashlib
import math
import sys
from fractions import Fraction as Fr

import numpy as np
import sympy as sp

CONTROL = "--control" in sys.argv


def say(text):
    print("DECISIVE: " + text, flush=True)


# ---- verbatim from frontier/B1788_the_closed_form_of_the_exponents/verification/tropical.py at 88a1e9474,
# ---- lines 11-52 (import of itertools added above the block)
import itertools
SIXY = {"Q": 1, "u": -4, "d": 2, "L": -3, "e": 6, "H": 3}
SECTORS = {"up": ("Q", "u"), "down": ("Q", "d"), "lep": ("L", "e")}
I = sp.I
QI = sp.Matrix([[I, 0], [0, -I]]); QJ = sp.Matrix([[0, 1], [-1, 0]]); QK = QI * QJ; EPS = QJ
BL = [QJ, QI, QK]
s, p, r = sp.symbols("s p r")                 # S = [[s, p], [r, -s]]
m00, m01, m10, m11 = sp.symbols("m00 m01 m10 m11")
SVARS = (s, p, r); MVARS = (m00, m01, m10, m11)


def polys(reading):
    S = sp.Matrix([[s, p], [r, -s]]) if reading == "S" else sp.Matrix([[s, r], [p, -s]])   # S~: the big entry moves to (1, 0)
    M = sp.Matrix([[m00, m01], [m10, m11]])
    Y = sp.Matrix(3, 3, lambda a, b: sp.expand(sum((BL[a].T * EPS * S * BL[b]).multiply_elementwise(M))))
    ents = [Y[a, b] for a in range(3) for b in range(3)]
    mins = [sp.expand(Y.extract(list(R_), list(C_)).det()) for R_ in itertools.combinations(range(3), 2) for C_ in itertools.combinations(range(3), 2)]
    det = sp.expand(Y.det())
    def monos(P):
        P = sp.Poly(P, *SVARS, *MVARS); return [m for m, c in P.terms() if c != 0]
    return [monos(e) for e in ents if e != 0], [monos(m) for m in mins if m != 0], monos(det)


SEXP = {"s": Fr(1, 8), "p": Fr(-1, 8), "r": Fr(3, 8)}


def trop(monolist, mu):
    ex = [SEXP["s"], SEXP["p"], SEXP["r"], mu[0], mu[1], mu[2], mu[3]]
    return min(sum(k * e for k, e in zip(m, ex)) for m in monolist)


def nd(x): x = x % 1; return min(x, 1 - x)


def E(ax, ay):
    return [nd(ax) ** 2 + nd(ay) ** 2 - Fr(1, 8), nd(ax) ** 2 + nd(ay + Fr(1, 2)) ** 2 - Fr(1, 8),
            nd(ax + Fr(1, 2)) ** 2 + nd(ay) ** 2 - Fr(1, 8), nd(ax + Fr(1, 2)) ** 2 + nd(ay + Fr(1, 2)) ** 2 - Fr(1, 8)]


def predict(P, mu):
    ents, mins, det = P
    e1 = min(trop(m, mu) for m in ents); e12 = min(trop(m, mu) for m in mins); e123 = trop(det, mu)
    return e12 - 2 * e1, (e123 - e12) - e1
# ---- end of the verbatim block


PHI = (1 + 5 ** 0.5) / 2
X_, Y_, Z_, MU = sp.symbols("x y z mu")
ALPHAS = ["0", "1/20", "1/15", "1/14", "1/13", "1/12", "1/11", "1/10", "1/9", "1/8", "2/15", "1/7", "3/20", "2/13",
          "1/6", "2/11", "1/5", "3/14", "2/9", "3/13", "1/4", "4/15", "3/11", "2/7", "3/10", "4/13", "1/3", "7/20",
          "5/14", "4/11", "3/8", "5/13", "2/5", "5/12", "3/7", "4/9", "9/20", "5/11", "6/13", "7/15", "1/2"]


def U(n, t):
    """Chebyshev U_n(t), with U_{-2} = -1 and U_{-1} = 0."""
    if n == -2:
        return sp.Integer(-1)
    a, b = sp.Integer(0), sp.Integer(1)
    if n == -1:
        return a
    for _ in range(n):
        a, b = b, sp.expand(2 * t * b - a)
    return b


def Tm(m):
    x, y, z = X_, Y_, Z_
    return sp.Matrix([y, U(m - 1, y) * z - U(m - 2, y) * x, U(m, y) * z - U(m - 1, y) * x])


def fricke(v):
    return v[0] ** 2 + v[1] ** 2 + v[2] ** 2 - 2 * v[0] * v[1] * v[2] - 1


def six_cycle():
    """Jacobian of T_1^6 at (0, 0, a), its characteristic polynomial, and mu(V)."""
    a = sp.symbols("a", positive=True)
    T = Tm(1)
    p = sp.Matrix([0, 0, a])
    J = sp.eye(3)
    for _ in range(6):
        J = T.jacobian([X_, Y_, Z_]).subs({X_: p[0], Y_: p[1], Z_: p[2]}) * J
        p = T.subs({X_: p[0], Y_: p[1], Z_: p[2]})
    assert list(p) == [0, 0, a]
    cp = sp.factor(J.charpoly(MU).as_expr())
    return a, J, cp


def mu_of_V(cp, a, V):
    roots = sp.Poly(cp.subs(a, sp.sqrt(1 + sp.nsimplify(V))), MU).nroots(n=30)
    return max(abs(complex(r)) for r in roots)


def exponent_sets():
    P = {rd: polys(rd) for rd in ("S", "St")}
    sets, sanity = {}, True
    for al in ALPHAS:
        a = Fr(al)
        e2s, e3s = [], []
        for sec, (lf, rf) in SECTORS.items():
            ql, qr = SIXY[lf], SIXY[rf]
            mu = E(ql * a, qr * a)
            for rd in ("S", "St"):
                e2, e3 = predict(P[rd], mu)
                sanity &= e2 == Fr(1, 2) - (nd(2 * ql * a) + nd(2 * qr * a)) / 2
                e2s.append(e2)
                e3s.append(e3)
        sets[al] = (e2s, e3s)
    return sets, sanity


def gcd_frac(v):
    den = 1
    for x in v:
        den = den * x.denominator // math.gcd(den, x.denominator)
    g = 0
    for x in v:
        g = math.gcd(g, int(x * den))
    return Fr(g, den)


def odd_multiples(v):
    v = [x for x in v if x > 0]
    if not v:
        return True
    g = gcd_frac(v)
    return all((x / g).denominator == 1 and (x / g).numerator % 2 == 1 for x in v)


def all_equal(v):
    v = {x for x in v if x > 0}
    return len(v) <= 1


# ---------------------------------------------------------------- this script's criteria
if CONTROL:
    SEXP["p"] = Fr(1, 8)                                            # wrong on purpose in the control (B3): the sign of p
    # (run 1 planted SEXP["s"] = 1/4, which leaves every m2/m3 exponent unchanged, so B3 could not catch it; see
    # p630b_control_run1_out.txt. Of six one-entry plants tried after that run, s = 1/4 and p = -1/4 are inert.)


def b1():
    ok = True
    for m in range(1, 9):
        T = Tm(m + 1 if CONTROL else m)                             # wrong on purpose in the control (B1): T_(m+1)
        inv = sp.expand(fricke(T) - fricke([X_, Y_, Z_])) == 0
        fixed = list(T.subs({X_: 1, Y_: 1, Z_: 1})) == [1, 1, 1]
        J = T.jacobian([X_, Y_, Z_]).subs({X_: 1, Y_: 1, Z_: 1})
        cp = sp.expand(J.charpoly(MU).as_expr())
        want = sp.expand((MU + 1) * (MU ** 2 - (m ** 2 + 2) * MU + 1))
        lam = (m + math.sqrt(m * m + 4)) / 2
        ev = sorted(complex(e).real for e in sp.Poly(cp, MU).nroots())
        ys = sorted(round(math.log(abs(e)) / math.log(lam), 6) + 0.0 for e in ev)
        good = inv and fixed and sp.expand(cp - want) == 0
        ok = ok and good
        print("  m = %d: preserves I %s, fixes (1, 1, 1) %s, charpoly as stated %s, y = %s"
              % (m, inv, fixed, sp.expand(cp - want) == 0, ys), flush=True)
    say("B1 T_1 to T_8 preserve I, fix (1, 1, 1), spectrum y = 0, -2, +2 there: %s" % ok)
    return ok


def b2():
    a, J, cp = six_cycle()
    has1 = sp.simplify(cp.subs(MU, 1)) == 0
    shift = 1 if CONTROL else 0                                       # wrong on purpose in the control (B2): V + 1
    mu0 = mu_of_V(cp, a, 0 + shift)
    exact0 = abs(mu0 - (9 + 4 * 5 ** 0.5)) < 1e-12
    Vs = np.linspace(0, 10, 201)
    mus = [mu_of_V(cp, a, float(v)) for v in Vs]
    mono = all(mus[i + 1] > mus[i] for i in range(len(mus) - 1))
    ok = has1 and exact0 and mono
    print("  six-cycle: eigenvalue 1 %s; mu(0) = %.12f, phi^6 = %.12f; increasing on [0, 10] %s"
          % (has1, mu0, 9 + 4 * 5 ** 0.5, mono), flush=True)
    say("B2 the six-cycle keeps the eigenvalue 1, mu(0) = phi^6, mu increases with V: %s" % ok)
    return ok


def main():
    r = {"B1": b1(), "B2": b2()}
    sets, sanity = exponent_sets()
    r["B3"] = bool(sanity)
    say("B3 the pinned m2/m3 exponents equal B1788's closed form in all %d cases: %s" % (len(ALPHAS) * 6, sanity))
    if CONTROL:
        sets = {al: ([Fr(1, 2)] * 6, [Fr(1, 2)] * 6) for al in ALPHAS}   # wrong on purpose (B4, B5): every exponent 1/2
    lines, c5, c6 = [], {"m2/m3": 0, "both": 0}, {"m2/m3": 0, "both": 0}
    both_equal = 0
    for al in ALPHAS:
        e2, e3 = sets[al]
        row = "%s | %s | %s" % (al, " ".join(str(x) for x in e2), " ".join(str(x) for x in e3))
        lines.append(row)
        print("  " + row, flush=True)
        c5["m2/m3"] += all_equal(e2)
        c5["both"] += all_equal(e2 + e3)
        c6["m2/m3"] += odd_multiples(e2)
        c6["both"] += odd_multiples(e2 + e3)
        both_equal += all_equal(e2 + e3)
    table = "\n".join(lines)
    say("the exponent table (41 lines: alpha | six m2/m3 | six m1/m3) has SHA-256 %s"
        % hashlib.sha256(table.encode()).hexdigest()[:16])
    allpos2 = [x for al in ALPHAS for x in sets[al][0] if x > 0]
    allpos = [x for al in ALPHAS for s_ in sets[al] for x in s_ if x > 0]
    g2, g = odd_multiples(allpos2), odd_multiples(allpos)
    r["B4"] = (not g2) and (not g)
    say("B4 with one unit for every line, all 41 lines odd multiples of one divisor: m2/m3 %s, with m1/m3 %s; "
        "so not in the cone-point spectrum: %s" % (g2, g, r["B4"]))
    r["B5"] = both_equal == 0
    say("B5 lines whose m2/m3 and m1/m3 sets together lie in one direction's spectrum: %d of 41; none: %s"
        % (both_equal, r["B5"]))
    print("  (information) one line at a time: all equal m2/m3 %d, both %d; odd multiples m2/m3 %d, both %d (of 41)"
          % (c5["m2/m3"], c5["both"], c6["m2/m3"], c6["both"]), flush=True)
    if CONTROL:
        caught = not any(r.values())
        print("CONTROL: the checks %s the errors made on purpose (B1-B5 each fail: %s)"
              % ("caught" if caught else "MISSED", caught))
        return 1 if caught else 0
    say("VERDICT: the claim holds (B1-B5): %s; failing: %s" % (all(r.values()), [k for k, v in r.items() if not v]))
    return 0 if all(r.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
