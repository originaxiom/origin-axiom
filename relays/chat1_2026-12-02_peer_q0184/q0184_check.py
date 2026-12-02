#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0184 (fam2-v1-unset-01; new; roadmap P-887: Gauss elimination on the
two-register seam of Q0180, the positive reduced electric energy, and its quartic scaling for a quadratic source). A
second computation in this seat's own code (sympy, exact rationals and symbols). Nothing of the producer's is read or
run. No frame is involved; no measured value is used.

    python3 relays/chat1_2026-12-02_peer_q0184/q0184_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-02_peer_q0184/q0184_check.py --control    # each plant alone in turn; exits 1 if all
                                                                           # are caught
    python3 relays/chat1_2026-12-02_peer_q0184/q0184_check.py --plant G2   # one plant alone; exits 1 if caught

THE CARD, as read through the mask (most digits of the definitions are masked). For real finite flux E, divergence D
and matter amplitude u: the functional (E^T E)/2 + F_2(u) - x^T (D E - rho(u)), x free; H = D D^T; Gauss is D E = rho;
ker H = ker D^T, range H = range D, so admissible densities are orthogonal to ker H; the minimizing flux E_* = D^T
H^+ rho (H^+ the Moore-Penrose inverse); the reduced energy V = rho^T H^+ rho / 2 > 0 on every nonzero admissible rho.
The Q0180 seam: e = (1, 1, 1)^T, H = c (3 I - e e^T) + w I, c > 0, realized by D = [sqrt(c) B, sqrt(w) I] with B the
cyclic triangle incidence (the zero columns dropped at w = 0); Gauss at w = 0 needs e^T rho = 0, at w > 0 every rho is
admissible, and the uniform part of V is (e^T rho)^2 / (6 w). If rho is quadratic in u, V(lambda u) = lambda^4 V(u), so
d/dlambda at 1 is 4 V; with F_2 quadratic it is 2 F_2 + 4 V; on F_2's zero subspace a stationary state has rho = 0.

READINGS. The masked 2s (the kinetic 1/2, the quadratic, the scaling exponents), the 3 in 3 I - e e^T, the 6 in 6 w,
the 4 and 2 of the derivatives and "c > 0" are read as written above; B's columns are read as (1, -1, 0), (0, 1, -1),
(-1, 0, 1). These are the readings that make the card's own statements hold together; if one is wrong, the condition
below tests the reading, not the card.

WHAT THIS SEAT KNEW BEFORE: PEER_Q0180: on Fix(C) the seam matrix Sigma_DN(6 I - W_6) + omega I_3 is a symmetric
circulant c (3 I - J) + omega I on the flat orbits, with kernel 1_3 at omega = 0, a uniform source unsolvable there and
the matrix positive definite at omega > 0. The rest is standard linear algebra; nothing here is new as mathematics.
Not blind to the mass ratios (W-L1); nothing here uses them.

THE CONDITION, written before this script's first run. The card holds where this seat checks it iff G1 to G3 hold:
  G1. For six seeded rational D (shapes 3x5, 4x6 of rank 2, 5x3, 2x2, 1x4, 6x4 of rank 3), H = D D^T: ker H = ker D^T
      and range H = range D (as subspaces); for rho = D y (y seeded), E_* = D^T H^+ rho solves D E = rho, is
      orthogonal to ker D, and E_*^T E_* / 2 = rho^T H^+ rho / 2 = V; for 3 seeded rho off range D (where it is
      proper) D E = rho has no solution; H^+ restricted to a basis of range D has positive leading minors, so V > 0
      for every nonzero admissible rho; and the stationary point of the card's functional in (E, x) is E_* (its
      x-equation is Gauss, its E-equation E = D^T x).
  G2. With symbols c, w > 0: D D^T = c (3 I - e e^T) + w I for D = [sqrt(c) B, sqrt(w) I]; H e = w e; for symbolic
      rho, rho^T H^-1 rho / 2 = (e^T rho)^2 / (6 w) + |rho - (e^T rho / 3) e|^2 / (2 (3 c + w)); at w = 0 (D = sqrt(c)
      B) range H = e^perp, so Gauss needs e^T rho = 0, and there V = |rho|^2 / (6 c).
  G3. For rho(u) = D q(u), q(u) = (u^T Q_j u)_j with seeded symmetric Q_j (u in R^4; two seeded D of G1's shapes
      3x5 and 4x6 of rank 2): rho(lambda u) = lambda^2 rho(u), so it stays in range D; V(lambda u) = lambda^4 V(u);
      d/dlambda at 1 of lambda^2 F_2 + lambda^4 V is 2 F_2 + 4 V (F_2 = |u|^2); so with F_2 >= 0 stationarity forces
      V = 0, hence rho = 0 (G1's positivity), and V > 0 at a seeded u with rho(u) != 0.
  A failure is a fault in the card as this seat reads it, or in this seat's reading or code; the note says which.
Reported, not judged: the ranks, the dimensions of ker D, and V at the seeded rho.

PLANTS (--plant G# runs that part alone, exits 1 if caught; --control runs each alone in turn): G1 E_* = D^T H rho (no
pseudoinverse); G2 B's third column (1, 0, 1); G3 a cubic source (u^T Q_i u)(u_1).

NOT CHECKED HERE: the electric interpretation itself (taking the seam scalar as a Gauss multiplier), whether the native
source action lies in this class, P-887, Q0008, the card's control and seals.
"""
import random
import sys

import sympy as sp

PARTS = ["G1", "G2", "G3"]
PLANT = sys.argv[sys.argv.index("--plant") + 1] if "--plant" in sys.argv else None
CONTROL = "--control" in sys.argv


def say(text):
    print("DECISIVE: " + text, flush=True)


def rmat(rng, rows, cols, rank=None):
    """A seeded rational matrix; with rank given, a product of two random factors."""
    def q():
        return sp.Rational(rng.randint(-9, 9), rng.randint(1, 4))
    if rank is None:
        return sp.Matrix(rows, cols, lambda i, j: q())
    A = sp.Matrix(rows, rank, lambda i, j: q())
    B = sp.Matrix(rank, cols, lambda i, j: q())
    return A * B


def same_span(A, B):
    """Column spaces of A and B are equal."""
    ra, rb = A.rank(), B.rank()
    return ra == rb == A.row_join(B).rank()


def colspace(M):
    cs = M.columnspace()
    return sp.Matrix.hstack(*cs) if cs else sp.zeros(M.rows, 0)


def nullspace(M):
    ns = M.nullspace()
    return sp.Matrix.hstack(*ns) if ns else sp.zeros(M.cols, 0)


SHAPES = [(3, 5, None), (4, 6, 2), (5, 3, None), (2, 2, None), (1, 4, None), (6, 4, 3)]


def g1(plant=None, rep=None):
    rng = random.Random(184)
    ok = True
    rows = []
    for (m, n, rk) in SHAPES:
        D = rmat(rng, m, n, rk)
        H = D * D.T
        Hp = H.pinv()
        ok = ok and same_span(nullspace(H), nullspace(D.T)) and same_span(colspace(H), colspace(D))
        kerD = nullspace(D)
        Vs = []
        for _ in range(3):
            y = sp.Matrix(n, 1, lambda i, j: sp.Rational(rng.randint(-7, 7), rng.randint(1, 3)))
            rho = D * y
            if rho == sp.zeros(m, 1):
                continue
            E = D.T * (H if plant == "G1" else Hp) * rho
            V = (rho.T * Hp * rho)[0] / 2
            ok = ok and sp.simplify(D * E - rho) == sp.zeros(m, 1)
            ok = ok and (kerD.cols == 0 or sp.simplify(kerD.T * E) == sp.zeros(kerD.cols, 1))
            ok = ok and sp.simplify((E.T * E)[0] / 2 - V) == 0 and V > 0
            # the stationary point of E^T E / 2 - x^T (D E - rho): E = D^T x, D D^T x = rho
            x = sp.Matrix(sp.symbols("x0:%d" % m))
            sol = sp.solve(list(D * D.T * x - rho), list(x), dict=True)
            ok = ok and bool(sol) and sp.simplify(D.T * x.subs(sol[0]) - E) == sp.zeros(n, 1)
            Vs.append(V)
        # off the range, where range D is proper
        off = 0
        if D.rank() < m:
            P = colspace(D)
            for _ in range(3):
                z = sp.Matrix(m, 1, lambda i, j: sp.Rational(rng.randint(-7, 7), 1))
                if P.row_join(z).rank() == P.cols:
                    continue
                off += 1
                ok = ok and D.row_join(z).rank() > D.rank()
        # positivity: H^+ on a basis of range D
        P = colspace(D)
        G = P.T * Hp * P
        minors = [G[:k, :k].det() for k in range(1, G.rows + 1)]
        ok = ok and all(v > 0 for v in minors)
        rows.append({"shape": (m, n), "rank D": D.rank(), "dim ker D": kerD.cols, "dim ker H": H.rows - H.rank(),
                     "off-range rho tried": off, "V": [str(v) for v in Vs]})
    if rep is not None:
        rep["G1"] = rows
    return ok


def g2(plant=None, rep=None):
    c, w = sp.symbols("c w", positive=True)
    e = sp.Matrix([1, 1, 1])
    cols = [(1, -1, 0), (0, 1, -1), (1, 0, 1) if plant == "G2" else (-1, 0, 1)]
    B = sp.Matrix.hstack(*[sp.Matrix(col) for col in cols])
    D = sp.sqrt(c) * B
    D = D.row_join(sp.sqrt(w) * sp.eye(3))
    H = sp.simplify(D * D.T)
    ok = sp.simplify(H - (c * (3 * sp.eye(3) - e * e.T) + w * sp.eye(3))) == sp.zeros(3, 3)
    ok = ok and sp.simplify(H * e - w * e) == sp.zeros(3, 1)
    r = sp.Matrix(sp.symbols("r0:3"))
    V = sp.simplify((r.T * H.inv() * r)[0] / 2)
    s = (e.T * r)[0]
    perp = r - (s / 3) * e
    want = s ** 2 / (6 * w) + (perp.T * perp)[0] / (2 * (3 * c + w))
    ok = ok and sp.simplify(V - want) == 0
    # w = 0: the zero columns dropped
    D0 = sp.sqrt(c) * B
    H0 = sp.simplify(D0 * D0.T)
    perp_basis = sp.Matrix.hstack(sp.Matrix([1, -1, 0]), sp.Matrix([0, 1, -1]))
    ok = ok and H0.rank() == 2 and same_span(colspace(H0), perp_basis) and (H0 * e) == sp.zeros(3, 1)
    rp = sp.Matrix(sp.symbols("p0:2"))
    rho0 = perp_basis * rp
    V0 = sp.simplify((rho0.T * H0.pinv() * rho0)[0] / 2)
    ok = ok and sp.simplify(V0 - (rho0.T * rho0)[0] / (6 * c)) == 0
    if rep is not None:
        rep["G2"] = {"V": "(e^T rho)^2 / (6 w) + |rho_perp|^2 / (2 (3 c + w))", "rank H at w = 0": H0.rank()}
    return bool(ok)


def g3(plant=None, rep=None):
    rng = random.Random(1840)
    lam = sp.symbols("lam", positive=True)
    u = sp.Matrix(sp.symbols("u0:4"))
    ok = True
    out = []
    for (m, n, rk) in [(3, 5, None), (4, 6, 2)]:
        D = rmat(random.Random(184 + m), m, n, rk)
        H = D * D.T
        Hp = H.pinv()
        # a quadratic source inside range D: rho(u) = D (u^T Q_j u)_j
        Qs = []
        for _ in range(n):
            M = sp.Matrix(4, 4, lambda i, j: sp.Rational(rng.randint(-5, 5), 1))
            Qs.append((M + M.T) / 2)
        q = sp.Matrix([(u.T * Qj * u)[0] * (u[0] if plant == "G3" else 1) for Qj in Qs])
        rho = D * q
        rho_l = rho.subs({ui: lam * ui for ui in u}, simultaneous=True)
        if plant != "G3":
            ok = ok and sp.expand(rho_l - lam ** 2 * rho) == sp.zeros(m, 1)
        V = sp.expand((rho.T * Hp * rho)[0] / 2)
        V_l = sp.expand((rho_l.T * Hp * rho_l)[0] / 2)
        ok = ok and sp.expand(V_l - lam ** 4 * V) == 0
        F2 = sp.expand((u.T * u)[0])
        dE = sp.diff(lam ** 2 * F2 + V_l, lam).subs(lam, 1)
        ok = ok and sp.expand(dE - (2 * F2 + 4 * V)) == 0
        # stationarity with F_2 = 0 forces V = 0: V's value at a seeded u is positive when rho(u) != 0
        u0 = {ui: sp.Rational(rng.randint(-4, 4), 1) for ui in u}
        r0, v0 = rho.subs(u0), V.subs(u0)
        ok = ok and (v0 > 0 if r0 != sp.zeros(m, 1) else v0 == 0)
        out.append({"shape": (m, n), "V at a seeded u": str(v0)})
    if rep is not None:
        rep["G3"] = out
    return bool(ok)


FN = {"G1": g1, "G2": g2, "G3": g3}


def run(only, plant=None, rep=None):
    return {p: FN[p](plant, rep) for p in only}


def main():
    if PLANT:
        held = run([PLANT], PLANT)[PLANT]
        print("plant %s alone, its check holds: %s" % (PLANT, held))
        sys.exit(1 if not held else 0)
    if CONTROL:
        caught = {p: not run([p], p)[p] for p in PARTS}
        print("CONTROL: each planted check fails: %s (%s)" % (all(caught.values()), caught))
        sys.exit(1 if all(caught.values()) else 0)
    rep = {}
    res = run(PARTS, None, rep)
    say("G1 Gauss elimination on six seeded D: %s: %s" % (rep["G1"], res["G1"]))
    say("G2 the seam: %s: %s" % (rep["G2"], res["G2"]))
    say("G3 the quadratic source: %s: %s" % (rep["G3"], res["G3"]))
    say("VERDICT: the card holds where this seat checks it (G1-G3): %s; %s" % (all(res.values()), res))


if __name__ == "__main__":
    main()
