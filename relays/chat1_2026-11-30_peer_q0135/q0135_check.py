"""Peer check of Q0135 (card at 224247acd), the visible pencil part of its decisive line E2, by fam1-v1-unset-03.

Recomputed in other code from the card's visible definitions only (lines 19 to 32 and 48 to 51 of the card, read
through the mask). The Mackey-block parts (E1, E3, E4) rest on masked definitions and are not checked; nor is E2's
overlap ceiling ("tested 270, viol [0, 0]"), since the overlap itself is not defined in the visible card.

Objects. For (h, u, w) in C^3 x C^3 x C, A(h, u, w) = u h^T + h u^T - (u . h) I_3 + w [h]_x, with a . b = sum a_k b_k
(bilinear) and [h]_x v = h x v. Singular values ascending, sigma_1 <= sigma_2 <= sigma_3 (the card's sigma_3 is the
largest: its bound N <= sigma_3 <= sqrt(2) N). r = |h . h| for unit h; h = cos(a) e_1 + i sin(a) e_2 with cos(2a) = r.

CONDITION (written before any run; each P holds or the verdict is False):
P1 det A = (h . h)(u . h)(u . u + w^2) as a polynomial identity in 7 independent symbols (sympy, exact).
P2 tr(S^dag K) = 0 for S = u h^T + h u^T - (u . h) I_3 and K = w [h]_x, as a polynomial identity in the symbols and
   independent symbols for their conjugates (sympy, exact).
P3 at h . h = 0, over 40 exact Gaussian-rational trials (h = c (s^2 - t^2, i (s^2 + t^2), 2 s t), c, s, t, u, w with
   small random Gaussian-integer parts, so h^dag h is not 1): A h = 0, det A = 0, and e_2(A A^dag), the sum of its
   principal 2x2 minors (= sigma_2^2 sigma_3^2 when sigma_1 = 0), equals (h^dag h)^2 |u . u + w^2|^2.
   Reported, not in the verdict (the card does not name the range basis): the determinant of A from the domain
   basis {conj h, h x conj h} to the range basis {h, h x conj h}, both orthonormalised, against
   -(h^dag h)(u . u + w^2); and the same with the domain basis on both sides.
P4 for e = e_1 (every real unit e by covariance, A(R e, R u, w) = R A(e, u, w) R^T for R in SO(3)): N <= sigma_3 <=
   sqrt(2) N, N = sqrt(|u|^2 + |w|^2), over 20000 random (u, w) and 40 Nelder-Mead searches each for the least and the
   largest sigma_3 / N, with tolerance 1e-9; and both bounds attained: sigma_3 / N = 1 at u = 0, w = 1, and sqrt(2) at
   u = (1, 0, 0), w = i.
P5 the floor sigma_2 / sigma_3 >= f(r) = max(0, (sqrt(1 + r) - 3 sqrt(2) sqrt(1 - r)) / (3 (sqrt(1 + r) + sqrt(2)
   sqrt(1 - r)))) for 21 values of r on [0, 1] in steps of 1/20, 17/19, and 40 values of r = 17/19 + (2/19) k / 40
   (k = 1..40), each by 3000 random (u, w) and 12 Nelder-Mead searches for the least sigma_2 / sigma_3: no value below
   f(r) - 1e-9. A search; it cannot prove the floor.
P6 f's numerator is positive exactly for r > 17/19 on [0, 1], and f(1) = 1/3 (sympy, exact).
P7 with u_k(M) = tr(sigma_k M) / 2 and w(M) = (i / 2) tr(M): u . u + w^2 = -det M (sympy identity). For 12 exact
   Gaussian-rational spinors xi, with eps = [[0, 1], [-1, 0]] and h_0 = (1 / sqrt 2) tr(sigma_k xi (eps conj xi)^dag)
   / |xi|^2 (worked as g = sqrt(2) h_0, so exact): h_0 . h_0 = 0 and h_0^dag h_0 = 1; the linear map
   L: vec(M^T) -> vec A(h_0, u(M), w(M)) is a Kronecker product (its realignment has rank 1); and the characteristic
   polynomial of L^dag L is (x - 2)(x - 1)^2 (x - 1/2). That is the basis-free content of A(h_0, M) = (1 / sqrt 2)
   K_L M^T K_R^T with K_L^dag K_L = diag(1, 2) and K_R^dag K_R = diag(2, 1) (singular values of L: the products of
   K_L's and K_R's over sqrt 2), and ||A(h_0, M)||_op <= sqrt(2) ||M||_op follows (||K_L|| ||K_R|| / sqrt 2 = the
   largest singular value of L = sqrt 2). Reported, not in the verdict: whether K_L^dag K_L is diagonal in the
   standard basis.

PLANTS (one wrong input per condition; --plant X runs that one and exits 1 if caught; --control runs all, exits 1
if every plant is caught):
P1 the right side with (u . u - w^2). P2 K = w h h^T (symmetric) in place of w [h]_x. P3 the right side without
(h^dag h)^2. P4 the upper constant 1.3 in place of sqrt 2. P5 f read at r = 1 for every r. P6 2 sqrt 2 in place of
3 sqrt 2 in f. P7 u_k(M) = tr(sigma_k M), the 1/2 dropped.

PRIOR, by hand, before the run: P2 holds for any symmetric S and antisymmetric K; P6's threshold is 1 + r = 18 (1 - r);
P4's sqrt 2 witness (the 2x2 block [[-1, -i], [i, -1]] has eigenvalues 0, -2); h_0 null and unit for unit xi (Fierz).
P1, P3, P5 and P7's spectrum unknown.
WHAT THIS SEAT KNEW BEFORE: the card through the mask only (not its scripts or outputs). This seat filed its own P-879
card (M3's two-sector floor, relays/chat1_2026-11-25_m3/card_m3.py, 2026-11-28), so it has a stake in P-879; its relays
of 2026-11-19 and 2026-11-24 cite B1966's floor of 1/3 at a real argument and B1973 on P-879, so f(1) = 1/3 was known.
No earlier peer note of this seat checks this pencil. Not blind to the mass ratios (W-L1); nothing here uses them.

Decisive lines print booleans, counts and exact values only, so float noise across library versions cannot move them.
"""
import random
import sys

import numpy as np
import sympy as sp
from scipy.optimize import minimize

PLANT = None
if len(sys.argv) > 2 and sys.argv[1] == "--plant":
    PLANT = sys.argv[2]
CONTROL = len(sys.argv) > 1 and sys.argv[1] == "--control"


def cross_matrix(h):
    return sp.Matrix([[0, -h[2], h[1]], [h[2], 0, -h[0]], [-h[1], h[0], 0]])


def bil(a, b):
    return sum(a[k] * b[k] for k in range(3))


def A_sym(h, u, w, plant=None):
    H, U = sp.Matrix(h), sp.Matrix(u)
    S = U * H.T + H * U.T - bil(u, h) * sp.eye(3)
    K = w * (H * H.T if plant == "P2" else cross_matrix(h))
    return S, K


# ---------- P1 ----------
def p1(plant=None):
    h = sp.symbols("h1:4")
    u = sp.symbols("u1:4")
    w = sp.Symbol("w")
    S, K = A_sym(h, u, w)
    lhs = (S + K).det()
    rhs = bil(h, h) * bil(u, h) * (bil(u, u) + (-1 if plant == "P1" else 1) * w ** 2)
    return sp.expand(lhs - rhs) == 0


# ---------- P2 ----------
def p2(plant=None):
    h = sp.symbols("h1:4")
    u = sp.symbols("u1:4")
    w = sp.Symbol("w")
    hb = sp.symbols("hb1:4")
    ub = sp.symbols("ub1:4")
    wb = sp.Symbol("wb")
    S, K = A_sym(h, u, w, plant)
    Sb, _ = A_sym(hb, ub, wb)  # conj(S), with the conjugates as independent symbols
    Sdag = Sb.T
    return sp.expand((Sdag * K).trace()) == 0


# ---------- exact Gaussian-rational helpers ----------
def gi(rng, m=3):
    return sp.Integer(rng.randint(-m, m)) + sp.I * sp.Integer(rng.randint(-m, m))


def conjv(v):
    return [sp.conjugate(x) for x in v]


def herm(a, b):  # a^dag b
    return sp.expand(sum(sp.conjugate(a[k]) * b[k] for k in range(3)))


def crossv(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def e2(Mx):
    t = 0
    for i in range(3):
        for j in range(i + 1, 3):
            t += Mx[i, i] * Mx[j, j] - Mx[i, j] * Mx[j, i]
    return sp.expand(t)


# ---------- P3 ----------
def p3(plant=None, report=None):
    rng = random.Random(3133)
    ok = True
    n = 0
    r1_hits = r2_hits = 0
    while n < 40:
        c, s, t = gi(rng), gi(rng), gi(rng)
        h = [sp.expand(c * (s ** 2 - t ** 2)), sp.expand(c * sp.I * (s ** 2 + t ** 2)), sp.expand(c * 2 * s * t)]
        if all(x == 0 for x in h):
            continue
        u = [gi(rng) for _ in range(3)]
        w = gi(rng)
        n += 1
        S, K = A_sym(h, u, w)
        A = (S + K).applyfunc(sp.expand)
        hh = herm(h, h)
        q = sp.expand(bil(u, u) + w ** 2)
        Ah = (A * sp.Matrix(h)).applyfunc(sp.expand)
        detA = sp.expand(A.det())
        AAd = (A * A.H).applyfunc(sp.expand)
        rhs = sp.expand((1 if plant == "P3" else hh ** 2) * q * sp.conjugate(q))
        ok = ok and all(x == 0 for x in Ah) and detA == 0 and sp.expand(e2(AAd) - rhs) == 0
        # the readings, not in the verdict
        ch = conjv(h)
        x = [sp.expand(z) for z in crossv(h, ch)]
        nx = herm(x, x)  # = (h^dag h)^2 for null h
        dom = [sp.Matrix(ch), sp.Matrix(x)]
        rng_b = [sp.Matrix(h), sp.Matrix(x)]
        nd = [hh, nx]
        nr = [hh, nx]

        def det2(left, nl):
            B = sp.zeros(2, 2)
            for i in range(2):
                for j in range(2):
                    B[i, j] = sp.expand((left[i].H * A * dom[j])[0, 0])
            # det over sqrt of the norms: (B00 B11 - B01 B10) / sqrt(nl0 nl1 nd0 nd1)
            num = sp.expand(B[0, 0] * B[1, 1] - B[0, 1] * B[1, 0])
            return num, nl[0] * nl[1] * nd[0] * nd[1]

        target = sp.expand(-hh * q)
        num1, den1 = det2(rng_b, nr)
        num2, den2 = det2(dom, nd)
        # num / sqrt(den) == target  <=>  num^2 == target^2 den and the signs agree (checked through num * conj(target))
        r1 = sp.expand(num1 ** 2 - target ** 2 * den1) == 0 and sp.re(sp.expand(num1 * sp.conjugate(target))) >= 0
        r2 = sp.expand(num2 ** 2 - target ** 2 * den2) == 0 and sp.re(sp.expand(num2 * sp.conjugate(target))) >= 0
        r1_hits += bool(r1)
        r2_hits += bool(r2)
    if report is not None:
        report["P3 readings"] = (r1_hits, r2_hits, n)
    return ok, n


# ---------- numeric helpers ----------
def A_num(h, u, w, upper=None):
    H = np.asarray(h, dtype=complex)
    U = np.asarray(u, dtype=complex)
    X = np.array([[0, -H[2], H[1]], [H[2], 0, -H[0]], [-H[1], H[0], 0]], dtype=complex)
    return np.outer(U, H) + np.outer(H, U) - (U @ H) * np.eye(3) + w * X


def unpack(z):
    return z[0:3] + 1j * z[3:6], z[6] + 1j * z[7]


# ---------- P4 ----------
def p4(plant=None):
    rng = np.random.default_rng(4133)
    e = np.array([1.0, 0, 0])
    hi = 1.3 if plant == "P4" else np.sqrt(2)

    def ratio(z):
        u, w = unpack(z)
        N = np.sqrt(np.sum(np.abs(u) ** 2) + abs(w) ** 2)
        if N == 0:
            return 1.0
        return np.linalg.svd(A_num(e, u, w), compute_uv=False)[0] / N

    vals = [ratio(rng.normal(size=8)) for _ in range(20000)]
    lo_min = min(vals)
    hi_max = max(vals)
    for _ in range(40):
        r = minimize(ratio, rng.normal(size=8), method="Nelder-Mead", options={"maxiter": 3000, "xatol": 1e-12,
                                                                              "fatol": 1e-14})
        lo_min = min(lo_min, r.fun)
        r = minimize(lambda z: -ratio(z), rng.normal(size=8), method="Nelder-Mead",
                     options={"maxiter": 3000, "xatol": 1e-12, "fatol": 1e-14})
        hi_max = max(hi_max, -r.fun)
    w1 = ratio(np.array([0, 0, 0, 0, 0, 0, 1, 0.0]))
    w2 = ratio(np.array([1, 0, 0, 0, 0, 0, 0, 1.0]))
    held = lo_min >= 1 - 1e-9 and hi_max <= hi + 1e-9
    attained = abs(w1 - 1) < 1e-12 and abs(w2 - np.sqrt(2)) < 1e-12 and w2 <= hi + 1e-9
    return held and attained, (lo_min, hi_max, w1, w2)


# ---------- P5 ----------
def f_num(r, c=3.0):
    a = np.sqrt(1 + r)
    b = np.sqrt(1 - r)
    return max(0.0, (a - c * np.sqrt(2) * b) / (3 * (a + np.sqrt(2) * b)))


def p5(plant=None, report=None):
    rng = np.random.default_rng(5133)
    rs = [k / 20 for k in range(21)] + [17 / 19] + [min(1.0, 17 / 19 + (2 / 19) * k / 40) for k in range(1, 41)]
    worst = []
    ok = True
    for r in rs:
        a = np.arccos(r) / 2
        h = np.array([np.cos(a), 1j * np.sin(a), 0])
        fr = f_num(1.0 if plant == "P5" else r)

        def ratio(z):
            u, w = unpack(z)
            s = np.linalg.svd(A_num(h, u, w), compute_uv=False)
            return s[1] / s[0] if s[0] > 0 else 1.0

        m = min(ratio(rng.normal(size=8)) for _ in range(3000))
        for _ in range(12):
            res = minimize(ratio, rng.normal(size=8), method="Nelder-Mead",
                           options={"maxiter": 3000, "xatol": 1e-12, "fatol": 1e-14})
            m = min(m, res.fun)
        worst.append((r, m, fr))
        if m < fr - 1e-9:
            ok = False
            if plant == "P5":
                break
    if report is not None:
        report["P5 margins"] = worst
    return ok, len(worst)


# ---------- P6 ----------
def p6(plant=None):
    r = sp.Symbol("r", real=True)
    c = 2 if plant == "P6" else 3
    num = sp.sqrt(1 + r) - c * sp.sqrt(2) * sp.sqrt(1 - r)
    # on [0, 1] the numerator is positive iff 1 + r > 2 c^2 (1 - r)
    # (both sides non-negative, so squaring keeps the order; the numerator increases with r, so one root decides)
    thr = sp.solve(sp.Eq(1 + r, 2 * c ** 2 * (1 - r)), r)
    f1 = sp.simplify((num / (3 * (sp.sqrt(1 + r) + sp.sqrt(2) * sp.sqrt(1 - r)))).subs(r, 1))
    # the numerator's sign at either side of the threshold (exact rationals)
    t = thr[0]
    left = sp.simplify(num.subs(r, t - sp.Rational(1, 1000)))
    right = sp.simplify(num.subs(r, t + sp.Rational(1, 1000)))
    at = sp.simplify(num.subs(r, t))
    good = (t == sp.Rational(17, 19) and at == 0 and bool(left < 0) and bool(right > 0) and f1 == sp.Rational(1, 3))
    return good, (t, f1)


# ---------- P7 ----------
SIG = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.Matrix([[1, 0], [0, -1]])]
EPS = sp.Matrix([[0, 1], [-1, 0]])


def uw_of(M, plant=None):
    k = 1 if plant == "P7" else sp.Rational(1, 2)
    u = [sp.expand(k * (SIG[i] * M).trace()) for i in range(3)]
    w = sp.expand(sp.I / 2 * M.trace())
    return u, w


def p7(plant=None, report=None):
    m = sp.symbols("m1:5")
    M = sp.Matrix([[m[0], m[1]], [m[2], m[3]]])
    u, w = uw_of(M, plant)
    ident = sp.expand(bil(u, u) + w ** 2 + M.det()) == 0
    rng = random.Random(7133)
    ok = ident
    diag_std = 0
    n = 0
    x = sp.Symbol("x")
    target = sp.expand((x - 2) * (x - 1) ** 2 * (x - sp.Rational(1, 2)))
    while n < 12:
        xi = sp.Matrix([gi(rng), gi(rng)])
        nxi = sp.expand((xi.H * xi)[0, 0])
        if nxi == 0:
            continue
        n += 1
        eta = EPS * xi.conjugate()
        g = [sp.expand((SIG[k] * xi * eta.H).trace() / nxi) for k in range(3)]  # g = sqrt(2) h_0
        null = sp.expand(bil(g, g)) == 0
        unit = sp.expand(herm(g, g) / 2) == 1
        # L_g: vec(M^T) -> vec A(g, u(M), w(M)); A(h_0) = A(g) / sqrt 2, so L^dag L = L_g^dag L_g / 2
        cols = []
        # vec(M^T) is column-stacked M^T: entries M^T[0, 0], M^T[1, 0], M^T[0, 1], M^T[1, 1]
        for (i, j) in [(0, 0), (1, 0), (0, 1), (1, 1)]:
            E = sp.zeros(2, 2)
            E[j, i] = 1  # M^T[i, j] = 1  <=>  M[j, i] = 1
            uu, ww = uw_of(E, plant)
            S, K = A_sym(g, uu, ww)
            Am = (S + K).applyfunc(sp.expand)
            cols.append([Am[a, b] for b in range(3) for a in range(3)])  # column-stacked vec
        L = sp.Matrix(cols).T  # 9 x 4
        G = (L.H * L / 2).applyfunc(sp.expand)
        cp = sp.expand(G.charpoly(x).as_expr())
        spec = sp.expand(cp - target) == 0
        # realignment for L = P (x) Q, P 3x2 (K_R), Q 3x2 (K_L): rows (p, q) pairs, R[(pr, pc), (qr, qc)] = L[(pr*3+qr)
        # ... column-stacked: vec index of A[a, b] is b*3 + a; vec(M^T) index of (i, j) is j*2 + i; (K_R kron K_L)
        # entry [(b, a), (j, i)] = K_R[b, j] K_L[a, i]; realign to rows (b, j) and columns (a, i)
        R = sp.zeros(6, 6)
        for b in range(3):
            for jj in range(2):
                for a in range(3):
                    for ii in range(2):
                        R[b * 2 + jj, a * 2 + ii] = L[b * 3 + a, jj * 2 + ii]
        kron = R.rank() == 1
        if kron:
            # K_L's Gram up to scale, in the standard basis: a column of R's row space
            row = [R[rr, :] for rr in range(6) if any(v != 0 for v in R[rr, :])][0]
            KL = sp.Matrix(3, 2, lambda a, ii: row[a * 2 + ii])
            GL = (KL.H * KL).applyfunc(sp.expand)
            diag_std += int(GL[0, 1] == 0)
        ok = ok and null and unit and spec and kron
    if report is not None:
        report["P7 K_L^dag K_L diagonal in the standard basis"] = (diag_std, n)
    return ok, n


def run_all(plant=None, report=None):
    res = {}
    res["P1"] = p1(plant if plant == "P1" else None)
    res["P2"] = p2(plant if plant == "P2" else None)
    res["P3"] = p3(plant if plant == "P3" else None, report)
    res["P4"] = p4(plant if plant == "P4" else None)
    res["P5"] = p5(plant if plant == "P5" else None, report)
    res["P6"] = p6(plant if plant == "P6" else None)
    res["P7"] = p7(plant if plant == "P7" else None, report)
    return res


ONE = {"P1": lambda pl: p1(pl), "P2": lambda pl: p2(pl), "P3": lambda pl: p3(pl)[0], "P4": lambda pl: p4(pl)[0],
       "P5": lambda pl: p5(pl)[0], "P6": lambda pl: p6(pl)[0], "P7": lambda pl: p7(pl)[0]}


def main():
    if PLANT:
        held = ONE[PLANT](PLANT)
        print("DECISIVE: plant %s alone, its check holds: %s" % (PLANT, held))
        sys.exit(1 if not held else 0)
    if CONTROL:
        caught = {k: not ONE[k](k) for k in ONE}
        print("CONTROL: plants %s; each planted check fails: %s (%s)" % (sorted(caught), all(caught.values()), caught))
        sys.exit(1 if all(caught.values()) else 0)
    rep = {}
    p1v = p1()
    print("DECISIVE: P1 det A = (h . h)(u . h)(u . u + w^2) as a polynomial identity: %s" % p1v)
    p2v = p2()
    print("DECISIVE: P2 tr(S^dag w [h]_x) = 0 as a polynomial identity: %s" % p2v)
    p3v, n3 = p3(None, rep)
    print("DECISIVE: P3 at h . h = 0, %d exact trials: A h = 0, det A = 0, e_2(A A^dag) = (h^dag h)^2 |u . u + w^2|^2: "
          "%s" % (n3, p3v))
    p4v, d4 = p4()
    print("  P4 least and largest sigma_3 / N found %.6f, %.6f; witnesses %.6f, %.6f" % d4)
    print("DECISIVE: P4 N <= sigma_3(A(e_1, u, w)) <= sqrt(2) N, 20000 samples and 80 searches, both bounds "
          "attained: %s" % p4v)
    p5v, n5 = p5(None, rep)
    for (r, m, fr) in rep["P5 margins"][:21:5] + rep["P5 margins"][-1:]:
        print("  P5 r %.6f: least sigma_2 / sigma_3 found %.6f, floor %.6f" % (r, m, fr))
    print("  P5 least margin found over all r: %.6f" % min(m - fr for (r, m, fr) in rep["P5 margins"]))
    print("DECISIVE: P5 sigma_2 / sigma_3 >= f(r) at %d values of r, no value below the floor: %s" % (n5, p5v))
    p6v, d6 = p6()
    print("DECISIVE: P6 f's numerator positive iff r > %s, f(1) = %s: %s" % (d6[0], d6[1], p6v))
    p7v, n7 = p7(None, rep)
    print("DECISIVE: P7 u . u + w^2 = -det M; %d spinors: h_0 null and unit, L a Kronecker product, L^dag L's "
          "characteristic polynomial (x - 2)(x - 1)^2 (x - 1/2): %s" % (n7, p7v))
    print("  readings, not in the verdict: P3 det to {h, h x conj h} = -(h^dag h)(u . u + w^2) in %d of %d, with the "
          "domain basis on both sides in %d of %d" % (rep["P3 readings"][0], rep["P3 readings"][2],
                                                     rep["P3 readings"][1], rep["P3 readings"][2]))
    print("  reading, not in the verdict: K_L^dag K_L diagonal in the standard basis for %d of %d spinors"
          % rep["P7 K_L^dag K_L diagonal in the standard basis"])
    v = all([p1v, p2v, p3v, p4v, p5v, p6v, p7v])
    print("VERDICT: P1 to P7 hold: %s" % v)


if __name__ == "__main__":
    main()
