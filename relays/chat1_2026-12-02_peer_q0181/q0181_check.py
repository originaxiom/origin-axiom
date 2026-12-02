#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0181 (fam3-v1-high-03; roadmap step 5, M86: frame C's single-point cusp
depth C10 across thirteen height-selection principles), in part: a second computation in this seat's own code. Nothing
of the producer's or of main's code is read or imported; the Lame uniformiser below is this seat's own, copied from its
q0165_check.py. No frame C read-out is evaluated (the card's own rule) and nothing is compared with any measured value.

    python3 relays/chat1_2026-12-02_peer_q0181/q0181_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-02_peer_q0181/q0181_check.py --control    # every plant at once; exits 1 if all caught
    python3 relays/chat1_2026-12-02_peer_q0181/q0181_check.py --plant H3   # one plant alone, its part alone; exits 1
                                                                           # if caught

THE CARD (unmasked): no principle of thirteen selects a unique finite cusp height Im tau > 1, so C10 is irreducible. Its
claims checked here, by module: M1a (the act M = L R on X(30): cusps, orbits, fixed counts, traces mod 5 and 6, elliptic
lifts); M1b (only N = 2 and 3 give M^k an elliptic lift); M2a-c (positive words: fixed sets on the cusp leaf V_0, no
real Fuchsian fixed points, trace classes to length 10; the elliptic moves' fixed triples); M3a (Mayer's operator at s =
1 and the Farey leading eigenvalue at s = 1/2); M3b (four invariant potentials: S-invariance, minimum at rho, saddle at
i, rising above y = 1); M3c (the Petersson ladder's peaks); M4a (the Lame end's values at rho and i, its decrease toward
the pinching infima, L~'s rise); M5 (CM, Fricke and geodesic-apex heights; class number one). Not covered: M4b (the six
geometric heights), M6 (B1945's shift-invariance), M1b's general deck-automorphism statement (it is the definition of
elliptic points), the card's Sturm chains as such, its referee's out-of-sample points.

DEFINITIONS, the card's (its definitions line, unmasked). L = [[1, 1], [0, 1]], R = [[1, 0], [1, 1]], M = L R; cusps of
X(N) the pairs +-v of vectors of order N in (Z/N)^2 (columns, M acting on the left); M^k has an interior fixed point on
Y(N) when M^k mod N lies in the SL(2, Z/N)-conjugacy class of +-S, +-ST or +-(ST)^2 (S = [[0, -1], [1, 0]], ST = [[0,
-1], [1, 1]]): then some element of M^k Gamma(N) is elliptic. On V_0 = {X^2 + Y^2 + Z^2 - X Y Z = 0}: L(X, Y, Z) = (X,
Z, X Z - Y), R(X, Y, Z) = (Z, Y, Y Z - X); a word acts letter by letter from the right. Mayer's operator (L_s h)(u) =
sum_{k >= 1} (u + k)^(-2s) h(1 / (u + k)); G_{s, r} the same with r^(-k); the Farey leading eigenvalue at s is the r
with rho(G_{s, r}) = 1 (read so: the card's 2.0 at s = 0 and 1.0 at s = 1 fit). Potentials: V_eta = -(1/2) ln y - 2
ln|eta|; E(tau, s) = sum' y^s / |m tau + n|^(2s) (its Fourier expansion); |j|^2; F_m = y^((4 + m)/4) |eta|^m |E_2*|,
E_2* = E_2 - 3 / (pi y). The Lame end as in this seat's q0165_check.py: L_2 = pi - rho, L_max = 2 pi / A - rho, A = 2 pi
min |M_21| (the card's A_max = min|c_0| in its normalisation), L~ = L + (1/2) ln y - (gamma_E + ln pi). Class number
h(D) by reduced primitive forms; tau_D = (-b + sqrt D) / (2a) for the principal form.

WHAT THIS SEAT KNEW BEFORE: Lame's equation, the accessory parameter and the end (PEER_Q0147, PEER_Q0165, its step 2
notes); main's B1667 table at rho (L_2 2.7864751429, L_max 0.6920800405, area 6, read today for Q0165); the act's orbits
on level points (W-LV1, B1978, B1980); the Markoff cubic and Fricke traces (October); class number one, the
Gauss-Kuzmin-Wirsing constant, Mayer's operator, the Kronecker limit formula, the Faltings height's minimum at rho, the
Epstein zeta function's minimum at the hexagonal lattice (textbook). Not blind to the mass ratios (W-L1); nothing here
uses them.

THE CONDITION, written before this script's first run. The card holds where this seat checks it if and only if H1 to H8
all hold:
  H1. X(30) has 288 cusps; M has order 60 in PSL(2, Z/30); its orbits on the cusps are four of 12 and four of 60; for k
      = 1 to 59, M^k fixes a cusp only for k in {12, 24, 36, 48}, each fixing 48 (96 vectors).
  H2. For N in {2, 3, 5, 6, 10, 15, 30}, the k in 1 .. ord_N (M's order in PSL(2, Z/N)) with an elliptic lift are: N =
      2, {1, 2} (class of ST: rho); N = 3, {1} (class of S: i); none for the others. tr M^k mod 5 is in {2, 3} for k = 1
      to 60; mod 6, tr M^k is in {0, +-1} exactly for k in {2, 3, 4} among k = 1 .. ord_6.
  H3. Of the 2046 positive words of length 1 to 10, 20 have trace 2 and 2026 trace >= 3. On V_0, with exact arithmetic:
      R^-1 L R^-1 fixes (2 sqrt 2, 2 sqrt 2, 4), L^-1 R fixes (3, 3, 3), L R^-1 fixes (3, 3, 6); of the 30 positive
      words of length <= 4, the fixed set on V_0 is finite (possibly empty) for 26 and positive-dimensional exactly for
      LLL, RRR, LLLL, RRRR (Groebner bases); the eight words L, R, LL, LR, RL, RR, LLR, LRR have no real fixed point
      with X, Y, Z > 2.
  H4. At rho, c = 0: L_2 = 2.786475, L_max = 0.692080, L~_2 = 0.992609 (each within 5e-7), A = 6 and at i A = 4 sqrt 2
      (within 1e-20). On x = 0 and x = 1/2, y in {1.25, 1.5, 2, 3, 4, 6, 8} (each with its own c_*): L_2, L_max and A
      strictly decrease, stay above pi - ln(8/pi), pi/2 - ln(8/pi) and 4, and L~_2 strictly increases.
  H5. Exactly 13 discriminants D in [-200, -3] have h(D) = 1: -3, -4, -7, -8, -11, -12, -16, -19, -27, -28, -43, -67,
      -163; their heights sqrt|D| / 2 run from 0.866025 to 6.383573; j(tau_D) is an integer within 1e-20 for each. The
      Fricke points give the eight heights sqrt N, N | 30; L^n R's axis apex is sqrt(n^2 + 4n) / 2, 1.118034 at n = 1
      and 6.928203 at n = 12 (fixed points by its matrix).
  H6. V_eta, E(tau, 2), E(tau, 3), |j|^2: S-invariant at tau_g = 13/100 + 107/100 i within 1e-20; at rho a minimum
      (Hessian positive definite for V_eta, E(tau, 2), E(tau, 3); j(rho) = 0 within 1e-25 for |j|^2); at i a saddle
      (Hessian determinant < 0, all four); d/dy > 0 on x in {0, 1/4, 1/2}, y in {1.05, 1.5, 2, 3, 4, 6, 8}, all four.
  H7. F_m is S-invariant at tau_g within 1e-20 (m = 1 to 6); on x = 0 or on x = 1/2, its peak over y in (1, 10) is at
      y*(1) = 5.565738 (within 5e-7) and y*(6) = 2.11489 (within 5e-6), and y*(m) strictly decreases for m = 1 to 6.
  H8. rho(L_1) = 1 within 1e-21; its second eigenvalue is -0.3036630029 within 5e-11; d rho(L_s)/ds at s = 1 is -pi^2 /
      (6 ln 2) within 1e-11; the Farey leading eigenvalue is 2 at s = 0, 1.365112277 at s = 1/2 (within 5e-10), 1 at s =
      1, strictly decreasing on s in {0, 1/4, 1/2, 3/4, 1}.
  A failure is a fault in the card as this seat reads it, or in this seat's reading or computation; the note says which.
Information: the gaps to the pinching limits and their ratios between y = 4 and 8; L~_2 at i and on the sample points
against L~_2(rho); |j|^2's Hessian at rho (expected zero: j vanishes to third order there, so no Hessian can confirm
that minimum); the peaks y*(m) on both columns.

PRIOR, by hand: H1: M has order 3, 2 and 5 in PSL(2, Z/p) for p = 2, 3, 5, but M^30 = -I mod 3 and +I mod 5, so its
order mod 30 is 60; the orbit counts hold if the card counted right. H2: M = ST mod 2 and tr M = 3 = 0 mod 3, so N = 2
and 3 lift; tr M^k = L_2k is 2 or 3 mod 5. H3: the trace count is immediate; the three fixed triples hold by hand (with
the maps applied from the right); L^3 and L^4 fix {X = -1} and {X = 0} on V_0. H4: this seat's Q0165 uniformiser gives
A(i) = 4 sqrt 2; the values at rho as main's table; the limits plausible (L_2(inf) = pi + ln pi - 3 ln 2, a
thrice-punctured sphere's). H5: the Heegner-Stark list with the four non-maximal orders. H6: textbook; |j|^2's Hessian
at rho is zero (to be seen). H7: unknown; the peaks are reachable at x = 0 (E_2*(i) = 0). H8: the classical values; the
Farey reading is this seat's.

RUN 2. Run 1 (outputs q0181_run1_*) printed H1 to H3 and H5 to H7 and was stopped by this seat in H8: mpmath's lerchphi
at 80 digits took 0.13 s a call, about 170 s an operator. Run 2 sums the same Lerch series directly (lerch_vec), for
speed only; the condition is unchanged.

RUN 3. Run 2 printed H4 False (this seat's solver; see q0181_posthoc_h4.py). Its control exited 1 by a crash, not a
catch: the H3 plant made a fixed set among the eight words positive-dimensional, which sympy's solver returned without
Z, and the H8 plant made mpmath's eig fail to converge; the H5 plant (forms with a = c counted for b < 0) was inert,
there being no such form at a class-number-one discriminant. Run 3 changes only the plants' paths: H3 counts an
unsolvable system as a failure, a failed eig gives nan, and the H5 plant now counts imprimitive forms. The unplanted
computation and the condition are unchanged.

PLANTS (--control: all at once; --plant H#: one alone; exit 1 if caught): H1 M = L R^2 in place of L R; H2 ST replaced
by S^2 in the elliptic classes; H3 R(X, Y, Z) = (Z, Y, Y Z + X); H4 A read as pi min |M_21|; H5 imprimitive forms
counted too (since run 3; run 2's H5 plant was inert); H6 E(tau, 2)'s constant term doubled; H7 E_2* = E_2 - 6 / (pi y);
H8 the collocation's operator with (u + k)^(-s) in place of (u + k)^(-2s).
"""
import itertools
import math
import sys
from fractions import Fraction as Fr

import mpmath as mpm
import sympy as sp

PARTS = ["H1", "H2", "H3", "H4", "H5", "H6", "H7", "H8"]
if "--control" in sys.argv:
    PLANT = set(PARTS)
elif "--plant" in sys.argv:
    PLANT = {sys.argv[sys.argv.index("--plant") + 1]}
else:
    PLANT = set()
DPS_U = 34


def say(text):
    print("DECISIVE: " + text, flush=True)


def info(text):
    print("  (information) " + text, flush=True)


# ---------------------------------------------------------------- integer 2 x 2 matrices mod N
def mul(A, B, N=None):
    a, b, c, d = A
    e, f, g, h = B
    out = (a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h)
    return tuple(x % N for x in out) if N else out


def neg(A, N):
    return tuple((-x) % N for x in A)


def inv(A, N=None):
    a, b, c, d = A
    out = (d, -b, -c, a)
    return tuple(x % N for x in out) if N else out


def mpow(A, k, N):
    out = (1, 0, 0, 1)
    for _ in range(k):
        out = mul(out, A, N)
    return out


def sl2(N):
    return [(a, b, c, d) for a, b, c, d in itertools.product(range(N), repeat=4) if (a * d - b * c) % N == 1 % N]


def psl_order(A, N):
    I = (1 % N, 0, 0, 1 % N)
    mI = neg(I, N)
    P = A
    for k in range(1, 10000):
        if P in (I, mI):
            return k
        P = mul(P, A, N)
    return None


LM, RM = (1, 1, 0, 1), (1, 0, 1, 1)
S_, ST_ = (0, -1, 1, 0), (0, -1, 1, 1)


# ---------------------------------------------------------------- H1, H2
def h1():
    M = mul(RM, RM) if "H1" in PLANT else None
    M = mul(LM, M) if M else mul(LM, RM)
    N = 30
    vecs = [(a, c) for a in range(N) for c in range(N) if math.gcd(math.gcd(a, c), N) == 1]
    cusps = {}
    for v in vecs:
        key = min(v, ((-v[0]) % N, (-v[1]) % N))
        cusps[key] = True
    cl = sorted(cusps)
    ncusp = len(cl)
    Mn = tuple(x % N for x in M)

    def act(A, v):
        w = ((A[0] * v[0] + A[1] * v[1]) % N, (A[2] * v[0] + A[3] * v[1]) % N)
        return min(w, ((-w[0]) % N, (-w[1]) % N))
    order = psl_order(Mn, N)
    seen, orbits = set(), []
    for v in cl:
        if v in seen:
            continue
        orb, w = [], v
        while w not in orb:
            orb.append(w)
            w = act(Mn, w)
        seen |= set(orb)
        orbits.append(len(orb))
    fixed = {}
    P = (1, 0, 0, 1)
    for k in range(1, 60):
        P = mul(P, Mn, N)
        f = sum(1 for v in cl if act(P, v) == v)
        if f:
            fixed[k] = f
    ok = (ncusp == 288 and order == 60 and sorted(orbits) == [12] * 4 + [60] * 4
          and fixed == {12: 48, 24: 48, 36: 48, 48: 48})
    say("H1 X(30): %d cusps; M's order in PSL(2, Z/30) %s; orbit sizes %s; k with fixed cusps %s: %s"
        % (ncusp, order, sorted(orbits), fixed, ok))
    return ok


def h2():
    M = mul(LM, RM)
    found, ords = {}, {}
    for N in (2, 3, 5, 6, 10, 15, 30):
        G = sl2(N)
        reps = [S_, ST_, mul(ST_, ST_)]
        if "H2" in PLANT:
            reps = [S_, mul(S_, S_), mul(ST_, ST_)]
        reps = [tuple(x % N for x in r) for r in reps]
        reps += [neg(r, N) for r in reps]
        ell = set()
        for g in G:
            gi = inv(g, N)
            for r in reps:
                ell.add(mul(mul(g, r, N), gi, N))
        Mn = tuple(x % N for x in M)
        o = psl_order(Mn, N)
        ords[N] = o
        ks = [k for k in range(1, o + 1) if mpow(Mn, k, N) in ell]
        found[N] = ks
    tr5 = sorted({(mpow(M, k, 10 ** 30)[0] + mpow(M, k, 10 ** 30)[3]) % 5 for k in range(1, 61)})
    hits6 = [k for k in range(1, ords[6] + 1) if (mpow(M, k, 6)[0] + mpow(M, k, 6)[3]) % 6 in (0, 1, 5)]
    want = {2: [1, 2], 3: [1], 5: [], 6: [], 10: [], 15: [], 30: []}
    ok = found == want and tr5 == [2, 3] and hits6 == [2, 3, 4]
    say("H2 elliptic lifts of M^k by level %s (orders %s); tr M^k mod 5 %s; mod 6 hits at %s: %s"
        % (found, ords, tr5, hits6, ok))
    return ok


# ---------------------------------------------------------------- H3
X, Y, Z = sp.symbols("X Y Z")
V0 = X ** 2 + Y ** 2 + Z ** 2 - X * Y * Z


def Lmap(p):
    x, y, z = p
    return (x, z, sp.expand(x * z - y))


def Rmap(p):
    x, y, z = p
    if "H3" in PLANT:
        return (z, y, sp.expand(y * z + x))
    return (z, y, sp.expand(y * z - x))


def Linv(p):
    x, y, z = p
    return (x, sp.expand(x * y - z), y)


def Rinv(p):
    x, y, z = p
    return (sp.expand(x * y - z), y, x)


def word_map(w, p):
    for ch in reversed(w):
        p = {"L": Lmap, "R": Rmap, "l": Linv, "r": Rinv}[ch](p)
    return p


def h3():
    cnt2 = cnt3 = other = 0
    for n in range(1, 11):
        for w in itertools.product("LR", repeat=n):
            A = (1, 0, 0, 1)
            for ch in w:
                A = mul(A, LM if ch == "L" else RM)
            t = A[0] + A[3]
            if t == 2:
                cnt2 += 1
            elif t >= 3:
                cnt3 += 1
            else:
                other += 1
    a = sp.sqrt(2) * 2
    trip = []
    for w, pt in (("rLr", (a, a, sp.Integer(4))), ("lR", (3, 3, 3)), ("Lr", (3, 3, 6))):
        im = word_map(w, tuple(sp.Integer(v) if not isinstance(v, sp.Expr) else v for v in pt))
        trip.append(all(sp.simplify(u - v) == 0 for u, v in zip(im, pt)))
    pos_dim, finite = [], 0
    for n in range(1, 5):
        for w in itertools.product("LR", repeat=n):
            w = "".join(w)
            img = word_map(w, (X, Y, Z))
            polys = [sp.expand(u - v) for u, v in zip(img, (X, Y, Z))] + [V0]
            G = sp.groebner(polys, X, Y, Z, order="grevlex")
            if list(G.exprs) == [1] or G.is_zero_dimensional:
                finite += 1
            else:
                pos_dim.append(w)
    fuchs = 0
    for w in ("L", "R", "LL", "LR", "RL", "RR", "LLR", "LRR"):
        img = word_map(w, (X, Y, Z))
        polys = [sp.expand(u - v) for u, v in zip(img, (X, Y, Z))] + [V0]
        G = sp.groebner(polys, X, Y, Z, order="lex")
        if list(G.exprs) == [1]:
            continue
        try:
            sols = [tuple(s_) for s_ in (sp.solve_poly_system(list(G.exprs), X, Y, Z) or [])]
        except Exception:
            try:
                sols = [(d[X], d[Y], d[Z]) for d in sp.solve(list(G.exprs), [X, Y, Z], dict=True)]
            except Exception:
                fuchs = None
                break
        for s_ in sols:
            vals = [complex(sp.N(v, 40)) for v in s_]
            if all(abs(v.imag) < 1e-25 and v.real > 2 for v in vals):
                fuchs += 1
    ok = (cnt2 == 20 and cnt3 == 2026 and other == 0 and all(trip) and finite == 26
          and sorted(pos_dim) == sorted(["LLL", "RRR", "LLLL", "RRRR"]) and fuchs == 0)
    fuchs = "unsolved" if fuchs is None else fuchs
    say("H3 traces of the 2046 positive words: 2 for %d, >= 3 for %d, other %d; the three fixed triples %s; "
        "length <= 4: finite %d, positive-dimensional %s; real fixed points with X, Y, Z > 2 among the eight: %s: %s"
        % (cnt2, cnt3, other, trip, finite, sorted(pos_dim), fuchs, ok))
    return ok


# ---------------------------------------------------------------- H4: the Lame end (as in this seat's q0165_check.py)
class Torus:
    def __init__(self, tau):
        self.tau = mpm.mpc(tau)
        self.q = mpm.exp(1j * mpm.pi * self.tau)
        qq = mpm.exp(2j * mpm.pi * self.tau)
        self.E2 = 1 - 24 * mpm.nsum(lambda n: n * qq ** n / (1 - qq ** n), [1, mpm.inf])
        E4 = 1 + 240 * mpm.nsum(lambda n: n ** 3 * qq ** n / (1 - qq ** n), [1, mpm.inf])
        E6 = 1 - 504 * mpm.nsum(lambda n: n ** 5 * qq ** n / (1 - qq ** n), [1, mpm.inf])
        self.g2 = 4 * mpm.pi ** 4 * E4 / 3
        self.g3 = 8 * mpm.pi ** 6 * E6 / 27
        self.lap = [None, self.g2 / 20, self.g3 / 28]     # wp = 1/z^2 + sum_k lap[k] z^(2k)
        for k in range(3, 130):
            self.lap.append(mpm.mpf(3) / ((2 * k + 3) * (k - 2)) *
                            mpm.fsum(self.lap[m] * self.lap[k - 1 - m] for m in range(1, k - 1)))
        self.rconv = min(abs(m + n * self.tau) for m in range(-3, 4) for n in range(-3, 4) if (m, n) != (0, 0))

    def wp(self, z):
        t = [mpm.jtheta(1, mpm.pi * z, self.q, d) for d in range(3)]
        return -mpm.pi ** 2 * (t[2] * t[0] - t[1] ** 2) / t[0] ** 2 - mpm.pi ** 2 * self.E2 / 3

    def wp1(self, z):
        t = [mpm.jtheta(1, mpm.pi * z, self.q, d) for d in range(4)]
        return -mpm.pi ** 3 * (t[3] * t[0] ** 2 - 3 * t[2] * t[1] * t[0] + 2 * t[1] ** 3) / t[0] ** 3

    def pole_distance(self, z):
        n0 = int(mpm.nint(mpm.im(z) / mpm.im(self.tau)))
        best = mpm.inf
        for n in (n0 - 1, n0, n0 + 1):
            m0 = int(mpm.floor(mpm.re(z - n * self.tau)))
            for m in range(m0 - 1, m0 + 3):
                best = min(best, abs(z - (m + n * self.tau)))
        return best

    def step(self, c, a, h, Y, N=80):
        p = [self.wp(a), self.wp1(a)]
        for n in range(N - 1):
            conv = mpm.fsum(p[k] * p[n - k] for k in range(n + 1))
            p.append((6 * conv - (self.g2 / 2 if n == 0 else 0)) / ((n + 2) * (n + 1)))
        qk = [pk / 4 for pk in p]
        qk[0] += c
        out = mpm.matrix(2, 2)
        for col in range(2):
            y = [Y[0, col], Y[1, col]]
            for n in range(N - 1):
                y.append(-mpm.fsum(qk[k] * y[n - k] for k in range(n + 1)) / ((n + 2) * (n + 1)))
            out[0, col] = mpm.fsum(y[n] * h ** n for n in range(N + 1))
            out[1, col] = mpm.fsum(n * y[n] * h ** (n - 1) for n in range(1, N + 1))
        return out

    def transport(self, c, z0, z1):
        Y = mpm.eye(2)
        a = z0
        while abs(z1 - a) > mpm.mpf(10) ** (-mpm.mp.dps + 5):
            hmax = mpm.mpf("0.3") * self.pole_distance(a)
            h = z1 - a
            if abs(h) > hmax:
                h = h / abs(h) * hmax
            Y = self.step(c, a, h, Y)
            a = a + h
        return Y

    def frob(self, c, K=120):
        Q = [c] + [self.lap[j] / 4 for j in range(1, K + 1)]
        a, b = [mpm.mpf(1)], [mpm.mpf(0)]
        for k in range(1, K + 1):
            a.append(-mpm.fsum(Q[j] * a[k - 1 - j] for j in range(k)) / (4 * k * k))
            b.append((-4 * k * a[k] - mpm.fsum(Q[j] * b[k - 1 - j] for j in range(k))) / (4 * k * k))
        return a, b


def series(co, z, der=False):
    """sum co[k] z^(2k) and its z-derivative"""
    z2 = z * z
    v = mpm.fsum(co[k] * z2 ** k for k in range(len(co)))
    if not der:
        return v
    d = mpm.fsum(2 * k * co[k] * z ** (2 * k - 1) for k in range(1, len(co)))
    return v, d


def uniformise(T, c, maxlen=8):
    """the monodromy in the Frobenius basis at 0 and what follows from it"""
    tau = T.tau
    B0 = -(1 + tau) / 2
    Pa = T.transport(c, B0, B0 + 1)
    Pb = T.transport(c, B0, B0 + tau)
    PP = Pb ** -1 * Pa ** -1 * Pb * Pa
    a, b = T.frob(c)
    zm = B0 / abs(B0) * T.rconv * mpm.mpf("0.3")
    Pm = T.transport(c, B0, zm)
    lz = mpm.log(zm)
    sq = mpm.exp(lz / 2)
    p1, d1 = series(a, zm, True)
    p2, d2 = series(b, zm, True)
    y1, y1d = sq * p1, sq * (p1 / (2 * zm) + d1)
    y2 = y1 * lz + sq * p2
    y2d = y1d * lz + y1 / zm + sq * (p2 / (2 * zm) + d2)
    Fm = mpm.matrix([[y1, y2], [y1d, y2d]])
    C = Pm ** -1 * Fm
    Ci = C ** -1
    Ma, Mb, MP = Ci * Pa * C, Ci * Pb * C, Ci * PP * C
    tr = [Ma[0, 0] + Ma[1, 1], Mb[0, 0] + Mb[1, 1], (Ma * Mb)[0, 0] + (Ma * Mb)[1, 1]]
    target = mpm.matrix([[-1, -2j * mpm.pi], [0, -1]])
    mp_err = max(abs(MP[i, j] - target[i, j]) for i in range(2) for j in range(2))
    fps = []
    for M in (Ma, Mb, Ma * Mb):
        A2, B1, C0 = M[1, 0], M[0, 0] - M[1, 1], -M[0, 1]
        disc = mpm.sqrt(B1 * B1 - 4 * A2 * C0)
        fps += [(-B1 + disc) / (2 * A2), (-B1 - disc) / (2 * A2)]
    rho = mpm.fsum(mpm.re(f) for f in fps) / len(fps)
    spread = max(abs(mpm.re(f) - rho) for f in fps)
    # A_cusp: 2 pi min |M_21| over reduced words, by length
    gens = [(0, Ma), (1, Ma ** -1), (2, Mb), (3, Mb ** -1)]
    inv = {0: 1, 1: 0, 2: 3, 3: 2}
    level = [(g, M) for g, M in gens]
    best = {}
    cur = mpm.inf
    for L in range(1, maxlen + 1):
        for g, M in level:
            v = abs(M[1, 0])
            if v > mpm.mpf(10) ** -20:
                cur = min(cur, v)
        best[L] = 2 * mpm.pi * cur
        if L < maxlen:
            level = [(h, M * Mh) for g, M in level for h, Mh in gens if h != inv[g]]
    return {"tr": tr, "mp_err": mp_err, "rho": rho, "spread": spread, "A": best[maxlen], "A6": best.get(6),
            "L2": mpm.pi - rho, "Lmax": 2 * mpm.pi / best[maxlen] - rho, "frob": (a, b), "Ma": Ma, "Mb": Mb}


def solve_c(T, c0=0, tol=None):
    tol = tol or mpm.mpf(10) ** -(mpm.mp.dps - 6)
    c = mpm.mpc(c0)
    B0 = -(1 + T.tau) / 2
    h = mpm.mpf(10) ** -12

    def trs(cc):
        Pa = T.transport(cc, B0, B0 + 1)
        Pb = T.transport(cc, B0, B0 + T.tau)
        return Pa[0, 0] + Pa[1, 1], Pb[0, 0] + Pb[1, 1]
    for _ in range(40):
        ta, tb = trs(c)
        if max(abs(mpm.im(ta)), abs(mpm.im(tb))) < tol:
            return c
        ta2, tb2 = trs(c + h)
        da, db = (ta2 - ta) / h, (tb2 - tb) / h
        J = mpm.matrix([[mpm.im(da), mpm.re(da)], [mpm.im(db), mpm.re(db)]])
        d = mpm.lu_solve(J, mpm.matrix([-mpm.im(ta), -mpm.im(tb)]))
        dc = mpm.mpc(d[0], d[1])
        if abs(dc) > mpm.mpf(1) / 4:
            dc = dc / abs(dc) / 4
        c = c + dc
    return None




def end_at(tau, c0=0):
    T = Torus(tau)
    c = solve_c(T, c0)
    if c is None:
        return None, None
    U = uniformise(T, c)
    if "H4" in PLANT:
        U["A"] = U["A"] / 2
        U["Lmax"] = 2 * mpm.pi / U["A"] - U["rho"]
    return U, c


def tilde(L, tau):
    return L + mpm.log(mpm.im(tau)) / 2 - (mpm.euler + mpm.log(mpm.pi))


def h4():
    mpm.mp.dps = DPS_U
    rho = mpm.exp(1j * mpm.pi / 3)
    Ur, _ = end_at(rho)
    Ui, _ = end_at(mpm.mpc(0, 1))
    l2, lm, lt = Ur["L2"], Ur["Lmax"], tilde(Ur["L2"], rho)
    ok = (abs(l2 - mpm.mpf("2.786475")) <= mpm.mpf("5e-7") and abs(lm - mpm.mpf("0.692080")) <= mpm.mpf("5e-7")
          and abs(lt - mpm.mpf("0.992609")) <= mpm.mpf("5e-7") and abs(Ur["A"] - 6) < mpm.mpf("1e-20")
          and abs(Ui["A"] - 4 * mpm.sqrt(2)) < mpm.mpf("1e-20"))
    lim = {"L2": mpm.pi - mpm.log(8 / mpm.pi), "Lmax": mpm.pi / 2 - mpm.log(8 / mpm.pi), "A": mpm.mpf(4)}
    ys = [mpm.mpf(v) for v in ("1.25", "1.5", "2", "3", "4", "6", "8")]
    mono = True
    gaps = {}
    for x in (mpm.mpf(0), mpm.mpf(1) / 2):
        c = mpm.mpc(0)
        rows = []
        for y in ys:
            U, c = end_at(mpm.mpc(x, y), c)
            if U is None:
                mono = False
                break
            rows.append({k: U[k] for k in ("L2", "Lmax", "A")} | {"Lt": tilde(U["L2"], mpm.mpc(x, y))})
        if len(rows) < len(ys):
            continue
        for k in ("L2", "Lmax", "A"):
            mono = mono and all(rows[i][k] > rows[i + 1][k] for i in range(len(rows) - 1))
            mono = mono and all(r[k] > lim[k] for r in rows)
            gaps[(float(x), k)] = (rows[4][k] - lim[k], rows[6][k] - lim[k])
        mono = mono and all(rows[i]["Lt"] < rows[i + 1]["Lt"] for i in range(len(rows) - 1))
    ok = bool(ok and mono)
    say("H4 at rho: L_2 - 2.786475 %.1e, L_max - 0.692080 %.1e, L~_2 - 0.992609 %.1e, A - 6 %.1e; "
        "A(i) - 4 sqrt 2 %.1e; the columns x = 0, 1/2 monotone and above the limits: %s: %s"
        % (float(l2 - mpm.mpf("2.786475")), float(lm - mpm.mpf("0.692080")), float(lt - mpm.mpf("0.992609")),
           float(Ur["A"] - 6), float(Ui["A"] - 4 * mpm.sqrt(2)), mono, ok))
    for (x, k), (g4, g8) in sorted(gaps.items()):
        info("x = %s, %s: gap to the limit at y = 4 %.3e, at y = 8 %.3e, ratio %.3f" % (x, k, float(g4), float(g8),
                                                                                        float(g8 / g4)))
    info("L~_2 at i minus at rho: %.6f" % float(tilde(Ui["L2"], mpm.mpc(0, 1)) - lt))
    return ok


# ---------------------------------------------------------------- H5
def class_number(D):
    h = 0
    forms = []
    a = 1
    while 3 * a * a <= -D:
        for b in range(-a + 1, a + 1):
            if (b * b - D) % (4 * a):
                continue
            c = (b * b - D) // (4 * a)
            if c < a:
                continue
            if b < 0 and (a == c):
                continue
            if math.gcd(math.gcd(a, abs(b)), c) != 1 and "H5" not in PLANT:
                continue
            h += 1
            forms.append((a, b, c))
        a += 1
    return h, forms


def jfun(tau):
    qq = mpm.exp(2j * mpm.pi * tau)
    E4 = 1 + 240 * mpm.nsum(lambda n: n ** 3 * qq ** n / (1 - qq ** n), [1, mpm.inf])
    E6 = 1 - 504 * mpm.nsum(lambda n: n ** 5 * qq ** n / (1 - qq ** n), [1, mpm.inf])
    return 1728 * E4 ** 3 / (E4 ** 3 - E6 ** 2)


def h5():
    mpm.mp.dps = 60
    ones = [D for D in range(-200, -2) if D % 4 in (0, 1) and class_number(D)[0] == 1]
    want = [-163, -67, -43, -28, -27, -19, -16, -12, -11, -8, -7, -4, -3]
    hs = [mpm.sqrt(-D) / 2 for D in ones]
    jerr = mpm.mpf(0)
    for D in ones:
        a, b, c = class_number(D)[1][0]
        tau = (-b + mpm.sqrt(D)) / (2 * a)
        j = jfun(tau)
        jerr = max(jerr, abs(mpm.im(j)), abs(mpm.re(j) - mpm.nint(mpm.re(j))))
    fr = sorted(mpm.sqrt(N) for N in (1, 2, 3, 5, 6, 10, 15, 30))
    apex = []
    for n in (1, 12):
        a_, b_, c_, d_ = 1 + n, n, 1, 1
        disc = mpm.sqrt((d_ - a_) ** 2 + 4 * b_ * c_)
        r1, r2 = ((a_ - d_) + disc) / (2 * c_), ((a_ - d_) - disc) / (2 * c_)
        apex.append(abs(r1 - r2) / 2)
    ok = (ones == want and abs(min(hs) - mpm.mpf("0.866025")) <= mpm.mpf("5e-7")
          and abs(max(hs) - mpm.mpf("6.383573")) <= mpm.mpf("5e-7") and jerr < mpm.mpf("1e-20") and len(fr) == 8
          and abs(apex[0] - mpm.mpf("1.118034")) <= mpm.mpf("5e-7")
          and abs(apex[1] - mpm.mpf("6.928203")) <= mpm.mpf("5e-7"))
    say("H5 h(D) = 1 for D in [-200, -3]: %s; heights %.6f to %.6f; j's distance from integers %.1e; Fricke heights %d "
        "(top %.6f); apexes %.6f, %.6f: %s" % (ones, float(min(hs)), float(max(hs)), float(jerr), len(fr),
                                              float(fr[-1]), float(apex[0]), float(apex[1]), ok))
    return ok


# ---------------------------------------------------------------- H6, H7: potentials
def eta_abs(tau):
    y = mpm.im(tau)
    qq = mpm.exp(2j * mpm.pi * tau)
    return mpm.exp(-mpm.pi * y / 12) * abs(mpm.qp(qq))


def V_eta(tau):
    return -mpm.log(mpm.im(tau)) / 2 - 2 * mpm.log(eta_abs(tau))


def sigma(n, a):
    return mpm.fsum(mpm.mpf(d) ** a for d in range(1, n + 1) if n % d == 0)


def E_ns(tau, s):
    x, y = mpm.re(tau), mpm.im(tau)
    s = mpm.mpf(s)
    c0 = 2 * mpm.zeta(2 * s) * y ** s * (2 if "H6" in PLANT and s == 2 else 1)
    c1 = 2 * mpm.sqrt(mpm.pi) * mpm.gamma(s - mpm.mpf(1) / 2) * mpm.zeta(2 * s - 1) / mpm.gamma(s) * y ** (1 - s)
    tot = mpm.mpf(0)
    n = 1
    while True:
        t = n ** (s - mpm.mpf(1) / 2) * sigma(n, 1 - 2 * s) * mpm.besselk(s - mpm.mpf(1) / 2, 2 * mpm.pi * n * y) * \
            mpm.cos(2 * mpm.pi * n * x)
        tot += t
        if 2 * mpm.pi * n * y > mpm.mp.dps * 2.31 + 10:
            break
        n += 1
    return c0 + c1 + 8 * mpm.pi ** s * mpm.sqrt(y) / mpm.gamma(s) * tot


def j2(tau):
    return abs(jfun(tau)) ** 2


def E2star(tau):
    qq = mpm.exp(2j * mpm.pi * tau)
    E2 = 1 - 24 * mpm.nsum(lambda n: n * qq ** n / (1 - qq ** n), [1, mpm.inf])
    return E2 - (6 if "H7" in PLANT else 3) / (mpm.pi * mpm.im(tau))


def F_m(tau, m):
    y = mpm.im(tau)
    return y ** (mpm.mpf(4 + m) / 4) * eta_abs(tau) ** m * abs(E2star(tau))


def grad_hess(f, x0, y0):
    g = lambda x, y: f(mpm.mpc(x, y))  # noqa: E731
    fx = mpm.diff(g, (x0, y0), (1, 0))
    fy = mpm.diff(g, (x0, y0), (0, 1))
    fxx = mpm.diff(g, (x0, y0), (2, 0))
    fyy = mpm.diff(g, (x0, y0), (0, 2))
    fxy = mpm.diff(g, (x0, y0), (1, 1))
    return (fx, fy), (fxx, fxy, fyy)


def h6():
    mpm.mp.dps = 30
    fs = {"V_eta": V_eta, "E2": lambda t: E_ns(t, 2), "E3": lambda t: E_ns(t, 3), "|j|^2": j2}
    tg = mpm.mpc(mpm.mpf(13) / 100, mpm.mpf(107) / 100)
    sinv = {k: abs(f(-1 / tg) - f(tg)) / abs(f(tg)) for k, f in fs.items()}
    rho = (mpm.mpf(1) / 2, mpm.sqrt(3) / 2)
    ok = all(v < mpm.mpf("1e-20") for v in sinv.values())
    det_i, min_rho, rising = {}, {}, True
    for k, f in fs.items():
        _, (a, b, c) = grad_hess(f, mpm.mpf(0), mpm.mpf(1))
        det_i[k] = a * c - b * b
        if k == "|j|^2":
            min_rho[k] = abs(jfun(mpm.mpc(*rho))) < mpm.mpf("1e-25")
            _, (a2, b2, c2) = grad_hess(f, *rho)
            info("|j|^2's Hessian at rho: %.1e, %.1e, %.1e" % (float(a2), float(b2), float(c2)))
        else:
            _, (a2, b2, c2) = grad_hess(f, *rho)
            min_rho[k] = a2 > 0 and a2 * c2 - b2 * b2 > 0
        for x in (mpm.mpf(0), mpm.mpf(1) / 4, mpm.mpf(1) / 2):
            for y in ("1.05", "1.5", "2", "3", "4", "6", "8"):
                dy = mpm.diff(lambda yy: f(mpm.mpc(x, yy)), mpm.mpf(y))
                rising = rising and dy > 0
    ok = ok and all(v < 0 for v in det_i.values()) and all(min_rho.values()) and rising
    say("H6 S-invariance (relative) %s; minimum at rho %s; Hessian determinant at i %s; d/dy > 0 on the grid %s: %s"
        % ({k: "%.0e" % float(v) for k, v in sinv.items()}, min_rho, {k: "%.2e" % float(v) for k, v in det_i.items()},
           rising, ok))
    return ok


def peak(m, x):
    f = lambda y: mpm.log(F_m(mpm.mpc(x, y), m))  # noqa: E731
    grid = [mpm.mpf(1) + mpm.mpf(k) / 20 for k in range(1, 181)]
    vals = [f(y) for y in grid]
    i = max(range(len(vals)), key=lambda k: vals[k])
    return mpm.findroot(lambda y: mpm.diff(f, y), grid[i])


def h7():
    mpm.mp.dps = 30
    tg = mpm.mpc(mpm.mpf(13) / 100, mpm.mpf(107) / 100)
    sinv = max(abs(F_m(-1 / tg, m) / F_m(tg, m) - 1) for m in range(1, 7))
    cols = {}
    for x in (mpm.mpf(0), mpm.mpf(1) / 2):
        cols[float(x)] = [peak(m, x) for m in range(1, 7)]
    good = [x for x, p in cols.items() if abs(p[0] - mpm.mpf("5.565738")) <= mpm.mpf("5e-7")
            and abs(p[5] - mpm.mpf("2.11489")) <= mpm.mpf("5e-6") and all(p[i] > p[i + 1] for i in range(5))]
    ok = bool(sinv < mpm.mpf("1e-20") and good)
    say("H7 S-invariance %.1e; columns matching the card's y*(1) and y*(6) with a decreasing ladder: %s: %s"
        % (float(sinv), good, ok))
    for x, p in cols.items():
        info("x = %s: y*(m) = %s" % (x, ", ".join("%.7f" % float(v) for v in p)))
    return ok


# ---------------------------------------------------------------- H8: Mayer and Farey by collocation
def collocation(n):
    nodes = [(1 - mpm.cos(mpm.pi * (2 * j + 1) / (2 * n))) / 2 for j in range(n)]
    coef = []
    for j in range(n):
        poly = [mpm.mpf(1)]
        den = mpm.mpf(1)
        for i in range(n):
            if i == j:
                continue
            poly = [mpm.mpf(0)] + poly
            for k in range(len(poly) - 1):
                poly[k] -= nodes[i] * poly[k + 1]
            den *= nodes[j] - nodes[i]
        coef.append([p / den for p in poly])
    return nodes, coef


def lerch_vec(z, sig, a, M):
    """[sum_{k >= 0} z^k (a + k)^-(sig + m) for m = 0 .. M - 1], 0 < z < 1, by direct summation"""
    out = [mpm.mpf(0)] * M
    tol = mpm.mpf(10) ** -(mpm.mp.dps + 5)
    k = 0
    zk = mpm.mpf(1)
    while True:
        b = 1 / (a + k)
        t = zk * b ** sig
        for m in range(M):
            out[m] += t
            t *= b
        if zk * b ** sig < tol or k > 200000:
            break
        k += 1
        zk *= z
    return out


def operator(s, r, nodes, coef):
    n = len(nodes)
    sig = (s if "H8" in PLANT else 2 * s)
    A = mpm.matrix(n, n)
    for i, u in enumerate(nodes):
        sums = []
        for m in range(n):
            if r == 1:
                sums.append(mpm.zeta(sig + m, u + 1))
        if r != 1:
            sums = lerch_vec(1 / r, sig, u + 1, n)
            sums = [v / r for v in sums]
        for j in range(n):
            A[i, j] = mpm.fsum(coef[j][m] * sums[m] for m in range(n))
    return A


def spectrum(A):
    try:
        ev = mpm.eig(A, left=False, right=False)
    except RuntimeError:
        return [mpm.nan, mpm.nan]
    return sorted(ev, key=lambda v: -abs(v))


def h8():
    mpm.mp.dps = 80
    nodes, coef = collocation(36)
    one = mpm.mpf(1)
    ev = spectrum(operator(one, 1, nodes, coef))
    lead, second = ev[0], ev[1]
    h = mpm.mpf("1e-12")
    dl = (spectrum(operator(one + h, 1, nodes, coef))[0] - spectrum(operator(one - h, 1, nodes, coef))[0]) / (2 * h)
    target = -mpm.pi ** 2 / (6 * mpm.log(2))

    def far(s, r0):
        f = lambda r: mpm.re(spectrum(operator(s, r, nodes, coef))[0]) - 1  # noqa: E731
        return mpm.findroot(f, (r0, r0 * mpm.mpf("1.01")), solver="secant", tol=mpm.mpf(10) ** -40)
    rs = {}
    for s in (Fr(0), Fr(1, 4), Fr(1, 2), Fr(3, 4)):
        sv = mpm.mpf(s.numerator) / s.denominator
        rs[s] = far(sv, 2 - sv)
    rs[Fr(1)] = mpm.mpf(1) if abs(lead - 1) < mpm.mpf("1e-21") else mpm.nan
    seq = [rs[k] for k in sorted(rs)]
    ok = (abs(lead - 1) < mpm.mpf("1e-21") and abs(second + mpm.mpf("0.3036630029")) <= mpm.mpf("5e-11")
          and abs(dl - target) < mpm.mpf("1e-11") and abs(rs[Fr(0)] - 2) < mpm.mpf("1e-20")
          and abs(rs[Fr(1, 2)] - mpm.mpf("1.365112277")) <= mpm.mpf("5e-10")
          and all(seq[i] > seq[i + 1] for i in range(len(seq) - 1)))
    say("H8 Mayer at s = 1: leading - 1 %.1e, second + 0.3036630029 %.1e, slope + pi^2/(6 ln 2) %.1e; Farey r(0) - 2 "
        "%.1e, r(1/2) - 1.365112277 %.1e, decreasing %s: %s"
        % (float(abs(lead - 1)), float(abs(second + mpm.mpf("0.3036630029"))), float(abs(dl - target)),
           float(abs(rs[Fr(0)] - 2)), float(rs[Fr(1, 2)] - mpm.mpf("1.365112277")),
           all(seq[i] > seq[i + 1] for i in range(len(seq) - 1)), ok))
    info("r(s) at s = 0, 1/4, 1/2, 3/4: %s" % ", ".join(mpm.nstr(rs[k], 12) for k in sorted(rs)[:4]))
    return ok


def main():
    res = {}
    only = PLANT if "--plant" in sys.argv else set(PARTS)
    for p, f in (("H1", h1), ("H2", h2), ("H3", h3), ("H5", h5), ("H6", h6), ("H7", h7), ("H8", h8), ("H4", h4)):
        if p in only:
            res[p] = bool(f())
    if only == set(PARTS):
        verdict = all(res[p] for p in PARTS)
        say("VERDICT: the card holds where this seat checks it (H1-H8): %s; %s" % (verdict, {p: res[p] for p in PARTS}))
    if PLANT:
        caught = all(not res[p] for p in PLANT)
        print("plants %s caught: %s" % (sorted(PLANT), caught))
        sys.exit(1 if caught else 0)


if __name__ == "__main__":
    main()
