#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0264 (fam3-v1-high-02; refiles Q0250, which this seat's note returned): the flat-line determinant on 66 cusp tori, where
its largest value sits, and the twisted cohomology of 14 manifolds. This seat's own code; nothing of the producer's, its
referee's or the banking seats' was read or run. Data-free.

    python3 relays/chat1_2026-12-23_peer_q0264/q0264_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-23_peer_q0264/q0264_check.py --control    # each plant in turn; exits 1 if all are caught

INPUT: q0264_input.json beside this script, from SnapPy by q0264_extract.py: integers and words, plus double-precision starting
values that are solved again here. Main's frozen census file is not opened.
METHOD (not the card's). The shapes by Newton on the logarithmic gluing equations; the cusp shape as the derivative of the longitude's
log holonomy against the meridian's along the deformation curve (no cusp is developed). The determinant's gradient and
Hessian from theta_1'/theta_1. The largest value also by a search of the whole torus, so Lin and Wang's theorem is not
needed. The holonomy by Newton on the words. Cohomology as cocycles modulo coboundaries in any presentation.

THE CONDITION, written before the first run on the cohort. The card holds where this seat checks it iff:
  T1. There are 63 manifolds with at most 4 tetrahedra and 11 with at most 3; every shape solves its equations to 1e-40 with Im z > 0;
      on the 14, lambda's translation over mu's from the holonomy gives the same reduced shape, up to a mirror, to 1e-25.
  T2. D(1/2, 0) D(0, 1/2) D(1/2, 1/2) = 4 to 1e-25 on all 66.
  T3. The Hessian at the largest 2-torsion value is negative definite on 53 and has a positive eigenvalue on exactly the card's 13.
      The top eigenvalue is above 1e-6 in size each time, so no sign is in doubt.
  T4. On the 13, Newton reaches a point off the 2-torsion with gradient below 1e-20 and a negative definite Hessian; on all 66 the largest
      value found by a 96 x 96 grid with an ascent from its best 6 points is the 2-torsion value (53) or the peak's (13), to 1e-12.
      m003: sqrt 3 at a point of order 3; s772: 201466533 is the rounding of 1e8 times the peak.
  T5. With |Re| of the reduced shape: 10 of the 13 at 4499/10000 or more, m141, m170, m185 below; m015, m035, m038 locked and above.
      The shapes of m003, m004, s772 are (1 + i sqrt 3)/2, 2 i sqrt 3, (1 + i sqrt 7)/2 up to a mirror, to 1e-25.
  T6. On the 14: J d_0 = 0 to 1e-40, the cocycles of Ad (3-dimensional) have dimension 4 and H^1 dimension 1, H^0 = 0.
  T7. The lifts to SL(2, C) number 36, and each has H^0 = H^1 = 0 with coefficients in C^2.
      (Ranks from singular values in double precision: the gap between the least kept and the largest dropped is above 1e6.)
READINGS. J depends on the presentation, and this seat's has fewer generators than the card's dual spine, so its size bound on singular
values (> 1e-4) is not tested, only the ranks. "Right nullity 4" is the dimension of the cocycles, the same in every
presentation. BEFORE THE RUN: debugged on m004 only, whose shape is known.
T1 to T7 are the lines of this seat's Q0250 script in its third form, known to hold; its history is in that folder.
NEW FOR Q0264, the corrected line of the card, written before its first run:
  T8. With M = [[p, q], [r, s]], (a, b) M = (a p + b r, a q + b s) and tau' = (s tau + q)/(r tau + p): D((a, b) M | tau') = D(a, b | tau) to 1e-25 for 8
      matrices M, 2 generic characters and all 66 shapes, with Im tau' > 0. The form printed on Q0250 (tau' = M^-1 . tau) fails at M = T for each.
      On all 66 the three 2-torsion values at tau' are those at tau in another order, and the sign of the top Hessian eigenvalue at the largest is the same.
      By hand: a q + b s - (a p + b r) tau' = (b - a tau)/(r tau + p).
  T9. |Re tau| of m141, m170, m185 begins 0.413978, 0.394545, 0.350753 (the card prints six decimals; compared by a script, difference below one unit).
"""
import itertools
import json
import pathlib
import sys

import mpmath as mp
import numpy as np

mp.mp.dps = 50
pi, I = mp.pi, mp.mpc(0, 1)
THIRTEEN = ["m003", "m010", "m029", "m116", "m118", "m119", "m141", "m160", "m170", "m180", "m185", "s772", "s779"]
Z2 = [(mp.mpf(1) / 2, mp.mpf(0)), (mp.mpf(0), mp.mpf(1) / 2), (mp.mpf(1) / 2, mp.mpf(1) / 2)]


def gauss(M, rhs):
    """least squares by the normal equations"""
    return mp.lu_solve(M.H * M, M.H * rhs)


def cusp_shape(row):
    z = [mp.mpc(*map(mp.mpf, s)) for s in row["shapes"]]
    n, eq = len(z), row["gluing"]
    ev = lambda r, z: sum(r[0][j] * mp.log(z[j]) + r[1][j] * mp.log(1 - z[j]) for j in range(n))
    jac = lambda r, z: [r[0][j] / z[j] - r[1][j] / (1 - z[j]) for j in range(n)]
    target = [I * pi * mp.nint(mp.im(ev(r, z)) / pi) for r in eq]
    for _ in range(12):
        f = mp.matrix([ev(r, z) - t for r, t in zip(eq, target)])
        d = gauss(mp.matrix([jac(r, z) for r in eq]), f)
        z = [a - b for a, b in zip(z, d)]
    res = max(abs(ev(r, z) - t) for r, t in zip(eq, target))
    # the deformation curve: the kernel of the edge rows
    E = mp.matrix([jac(r, z) for r in eq[:-2]])
    w, U = mp.eighe(E.H * E)
    k = min(range(n), key=lambda i: w[i])
    gap = sorted(w)[1] if n > 1 else 1
    v = U[:, k]
    dm, dl = (sum(a * v[j] for j, a in enumerate(jac(r, z))) for r in eq[-2:])
    return reduced(dl / dm), res, min(mp.im(x) for x in z), gap


def reduced(t):
    """in the fundamental domain with 0 <= Re, so up to a mirror"""
    if mp.im(t) < 0:
        t = mp.conj(t)
    for _ in range(200):
        t -= mp.nint(mp.re(t))
        if abs(t) >= 1 - mp.mpf(10) ** -26:
            break
        t = -1 / t
    return mp.mpc(abs(mp.re(t)), mp.im(t))


class Det:
    def __init__(s, t):
        s.t, s.y = t, mp.im(t)
        s.N = int(mp.sqrt(60 * mp.log(10) / (pi * s.y))) + 3
        s.c = [(-1) ** n * mp.exp(I * pi * t * (n + mp.mpf(1) / 2) ** 2) for n in range(-s.N, s.N)]
        q = mp.exp(2 * I * pi * t)
        eta = mp.exp(2 * I * pi * t / 24)
        for n in range(1, int(60 * mp.log(10) / (2 * pi * s.y)) + 3):
            eta *= 1 - q ** n
        s.eta = abs(eta)

    def th(s, u):
        e = [(2 * I * pi * (n + mp.mpf(1) / 2)) for n in range(-s.N, s.N)]
        x = [c * mp.exp(k * u) for c, k in zip(s.c, e)]
        return sum(x), sum(k * v for k, v in zip(e, x)), sum(k * k * v for k, v in zip(e, x))

    def __call__(s, a, b, order=0):
        a, b = a - mp.nint(a), b - mp.nint(b)
        f, f1, f2 = s.th(b - a * s.t)
        D = (mp.exp(-pi * a * a * s.y) * abs(f) / s.eta) ** 2
        if not order:
            return D
        g, h = f1 / f, f2 / f - (f1 / f) ** 2                                # of ln theta_1
        ga, gb = -2 * mp.re(s.t * g) - 4 * pi * a * s.y, 2 * mp.re(g)
        H = mp.matrix([[2 * mp.re(s.t ** 2 * h) - 4 * pi * s.y, -2 * mp.re(s.t * h)], [-2 * mp.re(s.t * h), 2 * mp.re(h)]])
        return D, mp.matrix([ga, gb]), H                                     # the gradient and Hessian of ln D


def top(H):
    return (H[0, 0] + H[1, 1]) / 2 + mp.hypot((H[0, 0] - H[1, 1]) / 2, H[0, 1])


def newton(F, p, steps=60):
    """damped: ln D may not fall"""
    v = F(*p)
    for _ in range(steps):
        D, g, H = F(*p, 1)
        if mp.norm(g) < mp.mpf(10) ** -40:
            break
        d = -mp.lu_solve(H, g) if top(H) < 0 else g / mp.norm(H)
        k = mp.mpf(1)
        while k > mp.mpf(10) ** -12:
            q = (p[0] + k * d[0], p[1] + k * d[1])
            w = F(*q)
            if w >= v * (1 - mp.mpf(10) ** -45):
                break
            k /= 2
        p, v = q, w
    return p


def search(F):
    """the largest value over the torus: a double-precision grid, then an ascent from its 6 best points"""
    N, t, y = 96, complex(F.t), float(F.y)
    g = np.arange(N) / N - 0.5 + 1 / (3 * N)
    a, b = np.meshgrid(g, g, indexing="ij")
    n = np.arange(-F.N, F.N) + 0.5
    c = np.array([complex(x) for x in F.c])
    u = b - a * t
    f = sum(ck * np.exp(2j * np.pi * k * u) for ck, k in zip(c, n))
    D = np.exp(-2 * np.pi * a ** 2 * y) * np.abs(f) ** 2
    best = np.argsort(D.ravel())[::-1][:6]
    ends = [newton(F, (mp.mpf(float(a.ravel()[i])), mp.mpf(float(b.ravel()[i])))) for i in best]
    return max(((F(*p), p) for p in ends), key=lambda e: e[0])


# ------------------------------------------------------------------------------------------- the holonomy and cohomology
def mword(w, G):
    M = mp.eye(2)
    for ch in w:
        X = G[ch.lower()]
        M = M * (X if ch.islower() else mp.matrix([[X[1, 1], -X[0, 1]], [-X[1, 0], X[0, 0]]]))
    return M


def holonomy(row):
    """Newton (least squares) on det = 1, relators = +-1, tr mu = +-2, gauge fixed by four entries of the start"""
    gens = row["generators"]
    x0 = [mp.mpc(*map(mp.mpf, row["matrices"][g][i][j])) for g in gens for i in (0, 1) for j in (0, 1)]
    unpack = lambda x: {g: mp.matrix([[x[4 * k], x[4 * k + 1]], [x[4 * k + 2], x[4 * k + 3]]]) for k, g in enumerate(gens)}
    G = unpack(x0)
    sg = [mp.nint(mp.re(mword(w, G)[0, 0])) for w in row["relators"]]
    st = 2 * mp.sign(mp.re(tr(mword(row["meridian"], G))))
    # gauge: the tangent to conjugation is removed by three linear conditions at the start
    basis = [mp.matrix([[1, 0], [0, -1]]), mp.matrix([[0, 1], [0, 0]]), mp.matrix([[0, 0], [1, 0]])]
    tang = [[e for g in gens for e in list(b * G[g] - G[g] * b)] for b in basis]

    def F(x):
        G = unpack(x)
        out = [G[g][0, 0] * G[g][1, 1] - G[g][0, 1] * G[g][1, 0] - 1 for g in gens]
        for w, s in zip(row["relators"], sg):
            out += list(mword(w, G) - s * mp.eye(2))
        out.append(tr(mword(row["meridian"], G)) - st)
        return out + [sum(mp.conj(t) * (a - b) for t, a, b in zip(T, x, x0)) for T in tang]
    x = list(x0)
    h = mp.mpf(10) ** -25
    for _ in range(9):
        f = F(x)
        cols = []
        for k in range(len(x)):
            y = list(x)
            y[k] += h
            cols.append([(a - b) / h for a, b in zip(F(y), f)])
        d = gauss(mp.matrix(cols).T, mp.matrix(f))
        x = [a - b for a, b in zip(x, d)]
    return unpack(x), max(abs(v) for v in F(x)), sg


tr = lambda M: M[0, 0] + M[1, 1]


def ad(M):
    a, b, c, d = M[0, 0], M[0, 1], M[1, 0], M[1, 1]                          # on (e, h, f) by M X M^-1
    out = mp.matrix(3, 3)
    Mi = mp.matrix([[d, -b], [-c, a]])
    for k, X in enumerate((mp.matrix([[0, 1], [0, 0]]), mp.matrix([[1, 0], [0, -1]]), mp.matrix([[0, 0], [1, 0]]))):
        Y = M * X * Mi
        out[0, k], out[1, k], out[2, k] = Y[0, 1], Y[0, 0], Y[1, 0]
    return out


def fox(rel, gens, rep, n):
    inv = {g: rep[g] ** -1 for g in gens}
    J = {g: mp.matrix(n, n) for g in gens}
    P = mp.eye(n)
    for ch in rel:
        g = ch.lower()
        if ch.islower():
            J[g] += P
            P = P * rep[g]
        else:
            P = P * inv[g]
            J[g] -= P
    return J, P


def cohomology(row, rep, n):
    """(dim H^0, dim Z^1, dim H^1, |J d_0|, relators hold, least gap)"""
    gens = row["generators"]
    d0 = mp.matrix(n * len(gens), n)
    for k, g in enumerate(gens):
        for i in range(n):
            for j in range(n):
                d0[n * k + i, j] = rep[g][i, j] - (i == j)
    J = mp.matrix(n * len(row["relators"]), n * len(gens))
    hold = mp.mpf(0)
    for m, w in enumerate(row["relators"]):
        F, P = fox(w, gens, rep, n)
        hold = max(hold, mp.norm(P - mp.eye(n)))
        for k, g in enumerate(gens):
            for i in range(n):
                for j in range(n):
                    J[n * m + i, n * k + j] = F[g][i, j]
    err = mp.norm(J * d0)
    gap, ranks = float("inf"), []
    for M in (d0, J):
        s = np.linalg.svd(np.array([[complex(M[i, j]) for j in range(M.cols)] for i in range(M.rows)]), compute_uv=False)
        s = np.append(s, 1e-17 * s[0])
        cut = [s[i] / max(s[i + 1], 1e-17 * s[0]) for i in range(len(s) - 1)]
        r = int(np.argmax(cut)) + 1
        ranks.append(r)
        gap = min(gap, cut[r - 1])
    z1 = n * len(gens) - ranks[1]
    return n - ranks[0], z1, z1 - ranks[0], err, hold, gap


def lifts(row, G, sg):
    """every choice of signs under which all relators are +1"""
    out = []
    for e in itertools.product((1, -1), repeat=len(row["generators"])):
        s = dict(zip(row["generators"], e))
        if all(v * mp.fprod(s[c.lower()] for c in w) == 1 for v, w in zip(sg, row["relators"])):
            out.append({g: s[g] * G[g] for g in G})
    return out


def second(rows, plant=None):
    r = {"T6": True, "T7": True}
    shapes, count, gaps = {}, 0, []
    for row in rows:
        G, res, sg = holonomy(row)
        r["T6"] &= res < mp.mpf(10) ** -40
        mu, la = mword(row["meridian"], G), mword(row["longitude"], G)
        N = mu * mp.sign(mp.re(tr(mu))) - mp.eye(2)
        K = la * mp.sign(mp.re(tr(la))) - mp.eye(2)
        i = max(range(4), key=lambda i: abs(N[i // 2, i % 2]))
        shapes[row["name"]] = reduced(K[i // 2, i % 2] / N[i // 2, i % 2])
        A = {g: (mp.eye(3) if plant == "flat" else ad(G[g])) for g in G}
        h0, z1, h1, err, hold, gap = cohomology(row, A, 3)
        r["T6"] &= (h0, z1, h1) == (0, 4, 1) and max(err, hold) < mp.mpf(10) ** -40 and gap > 1e6
        gaps.append(gap)
        L = lifts(row, G, sg)
        count += len(L)
        for S in L:
            if plant == "trivial":
                S = {g: mp.eye(2) for g in S}
            h0, z1, h1, err, hold, gap = cohomology(row, S, 2)
            r["T7"] &= (h0, h1) == (0, 0) and max(err, hold) < mp.mpf(10) ** -40 and gap > 1e6
            gaps.append(gap)
        if plant:
            return r, shapes, gaps
    r["T7"] &= count == 36
    return {k: bool(v) for k, v in r.items()}, shapes, gaps


def first(rows, plant=None):
    e25 = mp.mpf(10) ** -25
    r = {}
    small = [w for w in rows if w["tetrahedra"] <= 4]
    r["T1"] = len(small) == 63 and sum(w["tetrahedra"] <= 3 for w in small) == 11 and len(rows) == 66
    r["T2"] = r["T3"] = r["T4"] = True
    tau, off, tops = {}, [], []
    for row in rows:
        t, res, im, gap = cusp_shape(row)
        n = row["name"]
        tau[n] = t
        r["T1"] &= res < mp.mpf(10) ** -40 and im > 0 and gap > mp.mpf(10) ** -10
        F = Det(t)
        v = [F(*p) for p in Z2]
        r["T2"] &= abs(v[0] * v[1] * v[2] - (5 if plant == "product" else 4)) < e25
        if plant == "product":
            return {k: bool(x) for k, x in r.items()}, tau
        k = max(range(3), key=lambda i: v[i])
        H = F(*Z2[k], 1)[2]
        w = top(H)
        tops.append(abs(w))
        big, at = search(F)
        if w < 0:
            r["T4"] &= abs(big - v[k]) < mp.mpf(10) ** -12
        else:
            off.append(n)
            p = at
            D, g, K = F(*p, 1)
            away = min(abs(2 * p[0] - mp.nint(2 * p[0])) + abs(2 * p[1] - mp.nint(2 * p[1])), 1) > 1e-6
            r["T4"] &= mp.norm(g) < mp.mpf(10) ** -20 and top(K) < 0 and away and D > v[k]
            if n == "m003":
                r["T4"] &= abs(D - mp.sqrt(3)) < e25 and all(abs(3 * x - mp.nint(3 * x)) < e25 for x in p)
            if n == "s772":
                r["T4"] &= mp.nint(D * 10 ** 8) == 201466533
    r["T3"] = off == (THIRTEEN[:-1] if plant == "list" else THIRTEEN) and len(rows) - len(off) == 53 and min(tops) > 1e-6
    lim = mp.mpf(4499) / 10000
    re = {n: mp.re(t) for n, t in tau.items()}
    r["T5"] = [n for n in off if re[n] < lim] == ["m141", "m170", "m185"] and all(re[n] >= lim and n not in off for n in ("m015", "m035", "m038"))
    more = [n for n in re if re[n] >= lim and n not in off]
    half = mp.mpf(1) / 2
    for n, t in (("m003", mp.mpc(half, mp.sqrt(3) / 2)), ("m004", mp.mpc(0, 2 * mp.sqrt(3))), ("s772", mp.mpc(half, mp.sqrt(7) / 2))):
        r["T5"] &= abs(tau[n] - t) < e25
    if plant is None:
        print("  report: least |top eigenvalue| of ln D's Hessian %s; locked with |Re| >= 0.4499: %s" % (mp.nstr(min(tops), 3), more))
    return {k: bool(x) for k, x in r.items()}, tau


def covariance(tau, plant=False):
    """T8; the plant uses the old form"""
    ms = [(1, 1, 0, 1), (0, -1, 1, 0), (1, 0, 1, 1), (1, 1, -1, 0), (2, 1, 1, 1), (3, 2, 1, 1), (2, 3, 1, 2), (-1, 0, 0, -1)]
    chars = [(mp.mpf(23) / 100, mp.mpf(41) / 100), (mp.mpf(137) / 1000, -mp.mpf(382) / 1000)]
    good, old_fails = True, True
    for n, t in tau.items():
        F = Det(t)
        v = [F(*c) for c in chars]
        z = [F(*c) for c in Z2]
        k = max(range(3), key=lambda i: z[i])
        sg = mp.sign(top(F(*Z2[k], 1)[2]))
        for p, q, r, s in ms:
            u = (s * t + q) / (r * t + p) if not plant else (s * t - q) / (-r * t + p)
            if mp.im(u) <= 0:
                return False
            G = Det(u)
            mv = lambda c: (c[0] * p + c[1] * r, c[0] * q + c[1] * s)
            good &= all(abs(G(*mv(c)) - x) < mp.mpf(10) ** -25 for c, x in zip(chars, v))
            w = [G(*c) for c in Z2]
            good &= all(abs(x - y) < mp.mpf(10) ** -25 for x, y in zip(sorted(w), sorted(z)))
            m = max(range(3), key=lambda i: w[i])
            good &= mp.sign(top(G(*Z2[m], 1)[2])) == sg
        H = Det(t - 1)                                                       # the old form at M = T: M^-1 . tau = tau - 1
        old_fails &= all(abs(H(c[0], c[0] + c[1]) - x) > mp.mpf(10) ** -6 for c, x in zip(chars, v))
    return bool(good and old_fails)


def main():
    d = json.loads(pathlib.Path(__file__).with_name("q0264_input.json").read_text())["manifolds"]
    grp = [w for w in d if "generators" in w]
    if "--control" in sys.argv:
        got = {"product": not first(d, "product")[0]["T2"], "list": not first(d, "list")[0]["T3"],
               "covariance": not covariance({"m004": 2 * I * mp.sqrt(3)}, plant=True), "flat": not second(grp, "flat")[0]["T6"], "trivial": not second(grp, "trivial")[0]["T7"]}
        print("CONTROL: each planted fault fails its line:", all(got.values()), got)
        return 1 if all(got.values()) else 0
    r, tau = first(d)
    r2, sh, gaps = second(grp)
    r["T1"] = r["T1"] and len(sh) == 14 and all(abs(sh[n] - tau[n]) < mp.mpf(10) ** -25 for n in sh)
    r.update(r2)
    r["T8"] = covariance(tau)
    r["T9"] = [int(abs(mp.re(tau[n])) * 10 ** 6) for n in ("m141", "m170", "m185")] == [413978, 394545, 350753]
    print("  report: |Re| of m141, m170, m185:", [mp.nstr(abs(mp.re(tau[n])), 9) for n in ("m141", "m170", "m185")])
    print("  report: least gap between kept and dropped singular values %.1e" % min(gaps))
    for k in sorted(r):
        print("DECISIVE: %s holds: %s" % (k, r[k]))
    print("DECISIVE: VERDICT: the card holds where this seat checks it (T1 to T9): %s" % all(r.values()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
