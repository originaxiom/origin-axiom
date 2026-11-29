#!/usr/bin/env python3
"""P-630's fresh test (main's M95 § 5; A95 § 2): the spectra at the metallic trace maps' periodic points on the free
chain's end V = 0, against B1788's exponents line by line on B1788's own domain. Data-free.

    python3 relays/chat1_2026-11-29_p630_refile/p630c_check.py            # decisive: exit 0 when its checks hold
    python3 relays/chat1_2026-11-29_p630_refile/p630c_check.py --control  # one input made wrong per check; exits 1

WHY IT IS K7-CLEAN. P-630's earlier cards compared B1788's exponents with the cone point's spectrum only, and their
outcomes were known before their criteria (A95 § 2). This script adds the other periodic points of T_1 to T_8 on V = 0
and reads B1788's exponents per line, on B1788's per-line domain, not per slope. This seat has not computed any
periodic point's spectrum other than the cone point (1, 1, 1) and T_1's six-cycle, nor any per-line comparison. What it
knows from before: per slope, B1788's general-case m2/m3 set is all equal on 5 of 41 slopes and odd multiples of its gcd
on 14, and with the m1/m3 set joined on 0 and 0 (Q0109's information lines); a referee counted 6 of the 662 lines
degenerate in all three sectors, each carrying the single exponent 1/2 (A95 § 3).

THE OBJECTS. T_m(x, y, z) = (y, U_{m-1}(y) z - U_{m-2}(y) x, U_m(y) z - U_{m-1}(y) x) preserves
I = x^2 + y^2 + z^2 - 2xyz - 1; it is the trace map of the substitution (A, B) -> (B, A B^m) on half-traces
x = tr A/2, y = tr B/2, z = tr AB/2. On V = 0 (I = 0), the real points with |x|, |y|, |z| <= 1 are
(cos 2 pi a, cos 2 pi b, cos 2 pi (a + b)) for (a, b) on the torus R^2/Z^2 up to (a, b) ~ (-a, -b), and T_m acts there
as M_m = [[0, 1], [1, m]]: (a, b) -> (b, a + m b). Its periodic points of period dividing p are the solutions of
M_m^p v = +-v mod Z^2. lambda_m = (m + sqrt(m^2 + 4))/2.
THE SPECTRUM. For m = 1 to 8 and every p = 1, ..., 6 for which the two solution groups together hold at most 3000
points, every such point, its minimal period q, and the Jacobian of T_m^q there at 60 digits; for each eigenvalue mu,
y = ln|mu| / (q ln lambda_m), the exponent per step in the unit ln lambda_m. A point is a cone point if grad I = 0
there, an edge point if one coordinate is +-1 and it is not a cone point, interior otherwise. Y_m is the set of y found,
rounded to integers when within 1e-20 of one (any other value is recorded as found, and not used in the tests).
B1788'S EXPONENTS, PER LINE. B1785's 662 lines (alpha, b), embedded below and pinned: the SHA-256 of the string
"alpha,b;..." in exponents.json's order is 388810db7649c422 (exponents.json at 88a1e94745efd703a4768d8e8324651774cfce56,
file SHA-256 541552c89269f6bc). For each line and sector (up (Q, u), down (Q, d), lepton (L, e)), B1788's own domain,
with its functions copied verbatim from classify.py (torsion_deg, file SHA-256 dad9bc54cd9f7c0e) and domain.py
(zero_theta, file SHA-256 97757824082084dc) at the same commit:
  - degenerate (torsion_deg): m2/m3 = 1/2 exactly in both readings, and m1 = 0, so the sector gives no m1/m3 exponent;
  - excluded (zero_theta for q_L or q_R): the sector gives no exponent;
  - otherwise the tropical prediction (tropical.py's block, verbatim as in p630b_check.py): e2 and e3 in readings S and
    S~.
E_L is the set of positive exponents of line L: m2/m3 alone (E2_L), or m2/m3 and m1/m3 together (E_L).
THE TESTS, fixed before the run.
  - one direction: E lies in T_m's spectrum if there is u > 0 with every e in E equal to u y for some positive integer
    y in Y_m;
  - together: E lies in the spectrum of T_1 to T_8 together if, within one quadratic field of the lambda_m (Q(sqrt 5)
    holds lambda_1 = phi and lambda_4 = phi^3; every other m of 1 to 8 its own field), there is u > 0 with every e equal
    to u y k_m for some m in the field, y positive in Y_m, and k_m = log lambda_m / log of the field's least lambda
    (1 or 3); exponents are rational, so maps of different fields cannot mix.
THE CONDITION, written before the run. The script exits 0 if and only if its checks hold:
  S1. every torus solution found is a periodic point of T_m in (x, y, z) to 1e-40, on I = 0 to 1e-40, with the minimal
      period found in (x, y, z) equal to that on the torus mod +-;
  S2. the four cone points are found for every m, and B1's cone spectrum (y = 0, -2, +2 at (1, 1, 1)) is among them;
  S3. the per-line domain reproduces B1788's: the tropical m2/m3 equals the closed form on every non-excluded,
      non-degenerate sector, and the counts of degenerate and excluded line-sectors are printed.
THE FINDING, whatever it is, on DECISIVE lines: Y_1 to Y_8 by point class; the number of the domain's lines whose E2_L
and whose E_L lie in one direction's spectrum, and together; whether all lines' exponents together lie in the spectrum
with one unit (one field, one u). THE VERDICT RULE for P-630's lead (Q1) at V = 0, fixed now: the lead holds at V = 0 if
E_L lies in the spectrum of T_1 to T_8 together on every line of the domain with at least one exponent; otherwise it
fails at V = 0, and the card names the lines on which it holds.
PRIOR, written before the run: Y_m = {-2, -1, 0, 1, 2} for every m (y = +-1 at smooth periodic points, +-2 at the cone
points, 0 for the direction normal to the surface); edge points unsure. The lead fails at V = 0; it holds on the
degenerate lines (one exponent) and on few others.
THE CONTROL makes one input wrong for each check: the torus map's matrix with m + 1 in place of m (S1 fails: the points
are not periodic for T_m), the cone points' records removed (S2), and the closed form's 1/2 changed to 1/3 (S3).
NOT CLAIMED: points with coordinates outside [-1, 1] on V = 0 (the torus parametrisation does not reach them); V > 0;
periods beyond the bound; data of any kind.
"""
import hashlib
import sys
from fractions import Fraction as Fr

import mpmath as mp
import sympy as sp

CONTROL = "--control" in sys.argv
mp.mp.dps = 60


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


# ---- verbatim from B1788's classify.py (torsion_deg) and domain.py (zero_theta) at 88a1e9474
def torsion_deg(a, b, ql, qr):
    def k_torsion(q, k):            # k q w in Z + Z tau  <=>  k q a in Z and k q b in Z
        return (k * q * a).denominator == 1 and (k * q * b).denominator == 1
    def exact4(q): return k_torsion(q, 4) and not k_torsion(q, 2)
    return (exact4(ql) and k_torsion(qr, 2)) or (exact4(qr) and k_torsion(ql, 2))


def zero_theta(a, b, q):
    return (q * a) % Fr(1, 2) == 0 and (2 * q * b - Fr(1, 2)) % 1 == 0
# ---- end of the verbatim functions


LINES = (
    "0,0;0,1/2;1/2,0;1/2,1/2;0,1/3;1/3,0;1/3,1/3;1/3,2/3;0,1/4;1/4,0;1/4,1/4;1/4,1/2;1/4,3/4;1/2,1/4;0,1/5;0,2/5;1/"
    "5,0;1/5,1/5;1/5,2/5;1/5,3/5;1/5,4/5;2/5,0;2/5,1/5;2/5,2/5;2/5,3/5;2/5,4/5;0,1/6;1/6,0;1/6,1/6;1/6,1/3;1/6,1/2;"
    "1/6,2/3;1/6,5/6;1/3,1/6;1/3,1/2;1/3,5/6;1/2,1/6;1/2,1/3;0,1/7;0,2/7;0,3/7;1/7,0;1/7,1/7;1/7,2/7;1/7,3/7;1/7,4/"
    "7;1/7,5/7;1/7,6/7;2/7,0;2/7,1/7;2/7,2/7;2/7,3/7;2/7,4/7;2/7,5/7;2/7,6/7;3/7,0;3/7,1/7;3/7,2/7;3/7,3/7;3/7,4/7;"
    "3/7,5/7;3/7,6/7;0,1/8;0,3/8;1/8,0;1/8,1/8;1/8,1/4;1/8,3/8;1/8,1/2;1/8,5/8;1/8,3/4;1/8,7/8;1/4,1/8;1/4,3/8;1/4,"
    "5/8;1/4,7/8;3/8,0;3/8,1/8;3/8,1/4;3/8,3/8;3/8,1/2;3/8,5/8;3/8,3/4;3/8,7/8;1/2,1/8;1/2,3/8;0,1/9;0,2/9;0,4/9;1/"
    "9,0;1/9,1/9;1/9,2/9;1/9,1/3;1/9,4/9;1/9,5/9;1/9,2/3;1/9,7/9;1/9,8/9;2/9,0;2/9,1/9;2/9,2/9;2/9,1/3;2/9,4/9;2/9,"
    "5/9;2/9,2/3;2/9,7/9;2/9,8/9;1/3,1/9;1/3,2/9;1/3,4/9;1/3,5/9;1/3,7/9;1/3,8/9;4/9,0;4/9,1/9;4/9,2/9;4/9,1/3;4/9,"
    "4/9;4/9,5/9;4/9,2/3;4/9,7/9;4/9,8/9;0,1/10;0,3/10;1/10,0;1/10,1/10;1/10,1/5;1/10,3/10;1/10,2/5;1/10,1/2;1/10,3"
    "/5;1/10,7/10;1/10,4/5;1/10,9/10;1/5,1/10;1/5,3/10;1/5,1/2;1/5,7/10;1/5,9/10;3/10,0;3/10,1/10;3/10,1/5;3/10,3/1"
    "0;3/10,2/5;3/10,1/2;3/10,3/5;3/10,7/10;3/10,4/5;3/10,9/10;2/5,1/10;2/5,3/10;2/5,1/2;2/5,7/10;2/5,9/10;1/2,1/10"
    ";1/2,1/5;1/2,3/10;1/2,2/5;0,1/11;0,2/11;0,3/11;0,4/11;0,5/11;1/11,0;1/11,1/11;1/11,2/11;1/11,3/11;1/11,4/11;1/"
    "11,5/11;1/11,6/11;1/11,7/11;1/11,8/11;1/11,9/11;1/11,10/11;2/11,0;2/11,1/11;2/11,2/11;2/11,3/11;2/11,4/11;2/11"
    ",5/11;2/11,6/11;2/11,7/11;2/11,8/11;2/11,9/11;2/11,10/11;3/11,0;3/11,1/11;3/11,2/11;3/11,3/11;3/11,4/11;3/11,5"
    "/11;3/11,6/11;3/11,7/11;3/11,8/11;3/11,9/11;3/11,10/11;4/11,0;4/11,1/11;4/11,2/11;4/11,3/11;4/11,4/11;4/11,5/1"
    "1;4/11,6/11;4/11,7/11;4/11,8/11;4/11,9/11;4/11,10/11;5/11,0;5/11,1/11;5/11,2/11;5/11,3/11;5/11,4/11;5/11,5/11;"
    "5/11,6/11;5/11,7/11;5/11,8/11;5/11,9/11;5/11,10/11;0,1/12;0,5/12;1/12,0;1/12,1/12;1/12,1/6;1/12,1/4;1/12,1/3;1"
    "/12,5/12;1/12,1/2;1/12,7/12;1/12,2/3;1/12,3/4;1/12,5/6;1/12,11/12;1/6,1/12;1/6,1/4;1/6,5/12;1/6,7/12;1/6,3/4;1"
    "/6,11/12;1/4,1/12;1/4,1/6;1/4,1/3;1/4,5/12;1/4,7/12;1/4,2/3;1/4,5/6;1/4,11/12;1/3,1/12;1/3,1/4;1/3,5/12;1/3,7/"
    "12;1/3,3/4;1/3,11/12;5/12,0;5/12,1/12;5/12,1/6;5/12,1/4;5/12,1/3;5/12,5/12;5/12,1/2;5/12,7/12;5/12,2/3;5/12,3/"
    "4;5/12,5/6;5/12,11/12;1/2,1/12;1/2,5/12;0,1/13;0,2/13;0,3/13;0,4/13;0,5/13;0,6/13;1/13,0;1/13,1/13;1/13,2/13;1"
    "/13,3/13;1/13,4/13;1/13,5/13;1/13,6/13;1/13,7/13;1/13,8/13;1/13,9/13;1/13,10/13;1/13,11/13;1/13,12/13;2/13,0;2"
    "/13,1/13;2/13,2/13;2/13,3/13;2/13,4/13;2/13,5/13;2/13,6/13;2/13,7/13;2/13,8/13;2/13,9/13;2/13,10/13;2/13,11/13"
    ";2/13,12/13;3/13,0;3/13,1/13;3/13,2/13;3/13,3/13;3/13,4/13;3/13,5/13;3/13,6/13;3/13,7/13;3/13,8/13;3/13,9/13;3"
    "/13,10/13;3/13,11/13;3/13,12/13;4/13,0;4/13,1/13;4/13,2/13;4/13,3/13;4/13,4/13;4/13,5/13;4/13,6/13;4/13,7/13;4"
    "/13,8/13;4/13,9/13;4/13,10/13;4/13,11/13;4/13,12/13;5/13,0;5/13,1/13;5/13,2/13;5/13,3/13;5/13,4/13;5/13,5/13;5"
    "/13,6/13;5/13,7/13;5/13,8/13;5/13,9/13;5/13,10/13;5/13,11/13;5/13,12/13;6/13,0;6/13,1/13;6/13,2/13;6/13,3/13;6"
    "/13,4/13;6/13,5/13;6/13,6/13;6/13,7/13;6/13,8/13;6/13,9/13;6/13,10/13;6/13,11/13;6/13,12/13;0,1/14;0,3/14;0,5/"
    "14;1/14,0;1/14,1/14;1/14,1/7;1/14,3/14;1/14,2/7;1/14,5/14;1/14,3/7;1/14,1/2;1/14,4/7;1/14,9/14;1/14,5/7;1/14,1"
    "1/14;1/14,6/7;1/14,13/14;1/7,1/14;1/7,3/14;1/7,5/14;1/7,1/2;1/7,9/14;1/7,11/14;1/7,13/14;3/14,0;3/14,1/14;3/14"
    ",1/7;3/14,3/14;3/14,2/7;3/14,5/14;3/14,3/7;3/14,1/2;3/14,4/7;3/14,9/14;3/14,5/7;3/14,11/14;3/14,6/7;3/14,13/14"
    ";2/7,1/14;2/7,3/14;2/7,5/14;2/7,1/2;2/7,9/14;2/7,11/14;2/7,13/14;5/14,0;5/14,1/14;5/14,1/7;5/14,3/14;5/14,2/7;"
    "5/14,5/14;5/14,3/7;5/14,1/2;5/14,4/7;5/14,9/14;5/14,5/7;5/14,11/14;5/14,6/7;5/14,13/14;3/7,1/14;3/7,3/14;3/7,5"
    "/14;3/7,1/2;3/7,9/14;3/7,11/14;3/7,13/14;1/2,1/14;1/2,1/7;1/2,3/14;1/2,2/7;1/2,5/14;1/2,3/7;0,1/15;0,2/15;0,4/"
    "15;0,7/15;1/15,0;1/15,1/15;1/15,2/15;1/15,1/5;1/15,4/15;1/15,1/3;1/15,2/5;1/15,7/15;1/15,8/15;1/15,3/5;1/15,2/"
    "3;1/15,11/15;1/15,4/5;1/15,13/15;1/15,14/15;2/15,0;2/15,1/15;2/15,2/15;2/15,1/5;2/15,4/15;2/15,1/3;2/15,2/5;2/"
    "15,7/15;2/15,8/15;2/15,3/5;2/15,2/3;2/15,11/15;2/15,4/5;2/15,13/15;2/15,14/15;1/5,1/15;1/5,2/15;1/5,4/15;1/5,1"
    "/3;1/5,7/15;1/5,8/15;1/5,2/3;1/5,11/15;1/5,13/15;1/5,14/15;4/15,0;4/15,1/15;4/15,2/15;4/15,1/5;4/15,4/15;4/15,"
    "1/3;4/15,2/5;4/15,7/15;4/15,8/15;4/15,3/5;4/15,2/3;4/15,11/15;4/15,4/5;4/15,13/15;4/15,14/15;1/3,1/15;1/3,2/15"
    ";1/3,1/5;1/3,4/15;1/3,2/5;1/3,7/15;1/3,8/15;1/3,3/5;1/3,11/15;1/3,4/5;1/3,13/15;1/3,14/15;2/5,1/15;2/5,2/15;2/"
    "5,4/15;2/5,1/3;2/5,7/15;2/5,8/15;2/5,2/3;2/5,11/15;2/5,13/15;2/5,14/15;7/15,0;7/15,1/15;7/15,2/15;7/15,1/5;7/1"
    "5,4/15;7/15,1/3;7/15,2/5;7/15,7/15;7/15,8/15;7/15,3/5;7/15,2/3;7/15,11/15;7/15,4/5;7/15,13/15;7/15,14/15;0,1/2"
    "0;0,3/20;0,7/20;0,9/20;1/20,0;1/20,1/20;1/20,1/10;1/20,3/20;1/20,1/5;1/20,1/4;1/20,3/10;1/20,7/20;1/20,2/5;1/2"
    "0,9/20;1/20,1/2;1/20,11/20;1/20,3/5;1/20,13/20;1/20,7/10;1/20,3/4;1/20,4/5;1/20,17/20;1/20,9/10;1/20,19/20;1/1"
    "0,1/20;1/10,3/20;1/10,1/4;1/10,7/20;1/10,9/20;1/10,11/20;1/10,13/20;1/10,3/4;1/10,17/20;1/10,19/20;3/20,0;3/20"
    ",1/20;3/20,1/10;3/20,3/20;3/20,1/5;3/20,1/4;3/20,3/10;3/20,7/20;3/20,2/5;3/20,9/20;3/20,1/2;3/20,11/20;3/20,3/"
    "5;3/20,13/20;3/20,7/10;3/20,3/4;3/20,4/5;3/20,17/20;3/20,9/10;3/20,19/20;1/5,1/20;1/5,3/20;1/5,1/4;1/5,7/20;1/"
    "5,9/20;1/5,11/20;1/5,13/20;1/5,3/4;1/5,17/20;1/5,19/20;1/4,1/20;1/4,1/10;1/4,3/20;1/4,1/5;1/4,3/10;1/4,7/20;1/"
    "4,2/5;1/4,9/20;1/4,11/20;1/4,3/5;1/4,13/20;1/4,7/10;1/4,4/5;1/4,17/20;1/4,9/10;1/4,19/20;3/10,1/20;3/10,3/20;3"
    "/10,1/4;3/10,7/20;3/10,9/20;3/10,11/20;3/10,13/20;3/10,3/4;3/10,17/20;3/10,19/20;7/20,0;7/20,1/20;7/20,1/10;7/"
    "20,3/20;7/20,1/5;7/20,1/4;7/20,3/10;7/20,7/20;7/20,2/5;7/20,9/20;7/20,1/2;7/20,11/20;7/20,3/5;7/20,13/20;7/20,"
    "7/10;7/20,3/4;7/20,4/5;7/20,17/20;7/20,9/10;7/20,19/20;2/5,1/20;2/5,3/20;2/5,1/4;2/5,7/20;2/5,9/20;2/5,11/20;2"
    "/5,13/20;2/5,3/4;2/5,17/20;2/5,19/20;9/20,0;9/20,1/20;9/20,1/10;9/20,3/20;9/20,1/5;9/20,1/4;9/20,3/10;9/20,7/2"
    "0;9/20,2/5;9/20,9/20;9/20,1/2;9/20,11/20;9/20,3/5;9/20,13/20;9/20,7/10;9/20,3/4;9/20,4/5;9/20,17/20;9/20,9/10;"
    "9/20,19/20;1/2,1/20;1/2,3/20;1/2,7/20;1/2,9/20"
)


def lines_list():
    s = "".join(LINES)
    pairs = [tuple(x.split(",")) for x in s.split(";")]
    return s, [(Fr(a), Fr(b)) for a, b in pairs]


# ---------------------------------------------------------------- the trace maps and their periodic points
X_, Y_, Z_ = sp.symbols("x y z")


def U(n, t):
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


def mat_pow(M, p):
    R = ((1, 0), (0, 1))
    for _ in range(p):
        R = ((R[0][0] * M[0][0] + R[0][1] * M[1][0], R[0][0] * M[0][1] + R[0][1] * M[1][1]),
             (R[1][0] * M[0][0] + R[1][1] * M[1][0], R[1][0] * M[0][1] + R[1][1] * M[1][1]))
    return R


def solutions(N):
    """the group {v in (Q/Z)^2 : N v in Z^2}, N an integer 2 x 2 matrix with det != 0"""
    a, b, c, d = N[0][0], N[0][1], N[1][0], N[1][1]
    D = a * d - b * c
    gens = [(Fr(d, D) % 1, Fr(-c, D) % 1), (Fr(-b, D) % 1, Fr(a, D) % 1)]     # the columns of N^-1
    seen = {(Fr(0), Fr(0))}
    todo = [(Fr(0), Fr(0))]
    while todo:
        v = todo.pop()
        for g in gens:
            w = ((v[0] + g[0]) % 1, (v[1] + g[1]) % 1)
            if w not in seen:
                seen.add(w)
                todo.append(w)
    assert len(seen) == abs(D)
    return seen


def canon_pm(v):
    w = ((-v[0]) % 1, (-v[1]) % 1)
    return min(v, w)


def spectrum(m, control=False):
    Mt = ((0, 1), (1, m + 1 if control else m))         # the control's wrong torus map: m + 1 in place of m (S1)
    T = Tm(m)
    J = T.jacobian([X_, Y_, Z_])
    Tf = sp.lambdify((X_, Y_, Z_), list(T), "mpmath")
    Jf = sp.lambdify((X_, Y_, Z_), J.tolist(), "mpmath")
    lam = (m + mp.sqrt(m * m + 4)) / 2
    pts = {}
    for p in range(1, 7):
        Mp = mat_pow(Mt, p)
        sizes = [abs((Mp[0][0] - e) * (Mp[1][1] - e) - Mp[0][1] * Mp[1][0]) for e in (1, -1)]
        if sum(sizes) > 3000:
            break
        for e in (1, -1):
            N = ((Mp[0][0] - e, Mp[0][1]), (Mp[1][0], Mp[1][1] - e))
            for v in solutions(N):
                pts.setdefault(canon_pm(v), p)
    found, ok = {}, True
    for v in pts:
        # the minimal period on the torus mod +-
        q, w = None, v
        for k in range(1, 7):
            w = ((Mt[0][0] * w[0] + Mt[0][1] * w[1]) % 1, (Mt[1][0] * w[0] + Mt[1][1] * w[1]) % 1)
            if canon_pm(w) == canon_pm(v):
                q = k
                break
        a, b = v
        P0 = [mp.cos(2 * mp.pi * a), mp.cos(2 * mp.pi * b), mp.cos(2 * mp.pi * (a + b))]
        Ival = P0[0] ** 2 + P0[1] ** 2 + P0[2] ** 2 - 2 * P0[0] * P0[1] * P0[2] - 1
        X, Jac, qx = list(P0), mp.eye(3), None
        for k in range(1, 7):
            Jac = mp.matrix(Jf(*X)) * Jac
            X = [mp.mpf(t) for t in Tf(*X)]
            if max(abs(X[i] - P0[i]) for i in range(3)) < mp.mpf(10) ** -40:
                qx = k
                break
        good = q is not None and qx == q and abs(Ival) < mp.mpf(10) ** -40
        ok = ok and good
        if not good:
            continue
        grad = [2 * P0[0] - 2 * P0[1] * P0[2], 2 * P0[1] - 2 * P0[0] * P0[2], 2 * P0[2] - 2 * P0[0] * P0[1]]
        if max(abs(g) for g in grad) < mp.mpf(10) ** -30:
            cls = "cone"
        elif any(abs(abs(t) - 1) < mp.mpf(10) ** -30 for t in P0):
            cls = "edge"
        else:
            cls = "interior"
        ev = mp.eig(Jac)[0]
        ys = []
        for mu in ev:
            y = mp.log(abs(mu)) / (q * mp.log(lam))
            yi = int(mp.nint(y))
            ys.append(yi if abs(y - yi) < mp.mpf(10) ** -20 else "%s" % mp.nstr(y, 12))
        found.setdefault(cls, set()).update(ys)
        found.setdefault(cls + " points", [0])[0] += 1
        if [round(float(t), 12) for t in P0] == [1.0, 1.0, 1.0]:
            found["(1,1,1)"] = sorted(ys)
    periods = sorted(set(pts.values()))
    return ok, found, periods, len(pts)


# ---------------------------------------------------------------- B1788's exponents per line
def line_sets(control=False):
    P = {rd: polys(rd) for rd in ("S", "St")}
    s, lines = lines_list()
    out, tally, s3 = [], {"degenerate": 0, "excluded": 0, "tropical": 0}, True
    for a, b in lines:
        e2s, e3s = [], []
        for sec, (lf, rf) in SECTORS.items():
            ql, qr = SIXY[lf], SIXY[rf]
            if torsion_deg(a, b, ql, qr):
                tally["degenerate"] += 1
                e2s += [Fr(1, 2), Fr(1, 2)]
                continue
            if zero_theta(a, b, ql) or zero_theta(a, b, qr):
                tally["excluded"] += 1
                continue
            tally["tropical"] += 1
            mu = E(ql * a, qr * a)
            half = Fr(1, 3) if control else Fr(1, 2)        # the control's wrong closed form (S3)
            for rd in ("S", "St"):
                e2, e3 = predict(P[rd], mu)
                s3 = s3 and e2 == half - (nd(2 * ql * a) + nd(2 * qr * a)) / 2
                e2s.append(e2)
                e3s.append(e3)
        out.append(((a, b), [x for x in e2s if x > 0], [x for x in e2s + e3s if x > 0]))
    return s, out, tally, s3


FIELDS = [[(1, 1), (4, 3)]] + [[(m, 1)] for m in (2, 3, 5, 6, 7, 8)]   # (m, k_m) within a field


def lies(E, allowed):
    """is there u > 0 with every e in E equal to u * a for some a in `allowed` (positive rationals)?"""
    if not E:
        return None
    e0 = min(E)
    for a0 in allowed:
        u = e0 / a0
        if all(any(e == u * a for a in allowed) for e in E):
            return True
    return False


def main():
    res = {}
    Y = {}
    s1 = True
    s2 = True
    for m in range(1, 9):
        ok, found, periods, n = spectrum(m, control=CONTROL)
        s1 = s1 and ok
        if CONTROL:
            found.pop("cone", None)                          # the control's emptied cone list (S2)
            found.pop("cone points", None)
        cone_ok = found.get("cone points", [0])[0] == 4 and found.get("(1,1,1)") == [-2, 0, 2]
        s2 = s2 and cone_ok
        Y[m] = sorted({y for c in ("cone", "edge", "interior") for y in found.get(c, set()) if isinstance(y, int)})
        cnt = {c: found.get(c + " points", [0])[0] for c in ("cone", "edge", "interior")}
        print("  m = %d: periods %s, %d points; cone %s (%s points), edge %s (%s points), interior %s (%s points); "
              "(1,1,1): %s" % (m, periods, n, sorted(found.get("cone", set()), key=str), cnt["cone"],
                               sorted(found.get("edge", set()), key=str), cnt["edge"],
                               sorted(found.get("interior", set()), key=str), cnt["interior"],
                               found.get("(1,1,1)")), flush=True)
        say("Y_%d by class: cone %s, edge %s, interior %s" % (m, sorted(found.get("cone", set()), key=str),
                                                              sorted(found.get("edge", set()), key=str),
                                                              sorted(found.get("interior", set()), key=str)))
    res["S1"], res["S2"] = s1, s2
    say("S1 every torus solution is a periodic point of T_m on I = 0 with the same minimal period: %s" % s1)
    say("S2 the four cone points found for every m, (1, 1, 1) with y = -2, 0, +2: %s" % s2)
    s, lines, tally, s3 = line_sets(control=CONTROL)
    res["S3"] = s3
    say("the 662 lines' string has SHA-256 %s (pinned 388810db7649c422)" % hashlib.sha256(s.encode()).hexdigest()[:16])
    say("S3 the tropical m2/m3 equals the closed form on every tropical sector: %s; line-sectors: degenerate %d, "
        "excluded %d, tropical %d" % (s3, tally["degenerate"], tally["excluded"], tally["tropical"]))
    pos = {m: [Fr(y) for y in Y[m] if y > 0] for m in Y}
    together_sets = []
    for F in FIELDS:
        together_sets.append(sorted({Fr(y) * k for m, k in F for y in pos[m]}))
    counts = {}
    holds_on = []
    nonempty = 0
    for (L, E2, E) in lines:
        if E:
            nonempty += 1
        for name, S in (("m2/m3", E2), ("with m1/m3", E)):
            one = any(lies(set(S), pos[m]) for m in range(1, 9)) if S else None
            tog = any(lies(set(S), al) for al in together_sets) if S else None
            counts.setdefault((name, "one direction"), 0)
            counts.setdefault((name, "together"), 0)
            counts[(name, "one direction")] += bool(one)
            counts[(name, "together")] += bool(tog)
            if name == "with m1/m3" and tog:
                holds_on.append("%s,%s" % L)
    say("lines with at least one exponent: %d of 662" % nonempty)
    for name in ("m2/m3", "with m1/m3"):
        say("%s: lines lying in one direction's spectrum %d, in T_1 to T_8's together %d" %
            (name, counts[(name, "one direction")], counts[(name, "together")]))
    allE = set(x for (L, E2, E) in lines for x in E)
    allE2 = set(x for (L, E2, E) in lines for x in E2)
    g2 = any(lies(allE2, al) for al in together_sets)
    g = any(lies(allE, al) for al in together_sets)
    say("one unit for all lines, together: m2/m3 %s, with m1/m3 %s" % (g2, g))
    lead = counts[("with m1/m3", "together")] == nonempty
    say("P-630's lead (Q1) at V = 0, by the rule fixed before the run: %s; it holds on %d lines: %s"
        % ("holds" if lead else "fails", len(holds_on), holds_on[:12]))
    if CONTROL:
        caught = not res["S1"] and not res["S2"] and not res["S3"]
        print("CONTROL: the checks %s the errors made on purpose (S1, S2, S3 each fail: %s)"
              % ("caught" if caught else "MISSED", caught))
        return 1 if caught else 0
    ok = all(res.values())
    say("CHECKS: S1 %s, S2 %s, S3 %s" % (res["S1"], res["S2"], res["S3"]))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
