#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0277 (fam3-v1-high-01; refiles Q0271): the vanishing mixed second derivatives of the volume at the word
RRRLLL, and the five terms of the excess volume of long closed orbits. This seat's own code (mpmath; neck.py beside this file); nothing of the producer's
is read or run. Of the card it uses the definitions and the three printed seeds.

    python3 relays/chat1_2026-12-24_peer_q0277/q0277_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-24_peer_q0277/q0277_check.py --control    # each plant in turn; exits 1 if all are caught

EXPLORED BEFORE THIS SCRIPT, and said so: the ground cycles, the three families and their fits, at 70 digits; so N2, N3 and N4 were known to hold when written. N1
had not been run (this seat ran the same code on RL and RRLL for Q0270).

THE CONDITION (definitions are the card's). The card holds where this seat checks it iff:
  N1. At the fixed point of F_L^3 o F_R^3 with all six shapes in the upper half plane, a trace coordinate is a root of the card's octic, tr J is the root of the
      card's quartic between 54 and 55, det J = 1; with unit eigenvectors the larger mixed second derivative of the summed volume is above 1 along the
      straight coordinates and below 1e-45 along the curved ones.
  N2. From each printed seed Newton needs at most 4 steps to a residual below 1e-38; every orbit of the three families, up to k = 14, 11 and 9, has all its
      shapes in the upper half plane. (BY HAND: then it is the hyperbolic structure of the once-punctured torus bundle of that word, which is unique;
      so the volume does not depend on the seed or on how the orbit was found.)
  N3. Fitted on the five values of k before the last: |D_1| < 1e-15, |D_2| > 1e-5, the last value met within 1e-22, floor(10^12 D_2) = 390147065, 3840331693,
      557577467.
  N4. Without the term k lambda^(-2k), fitted on the three values before the last, the last value is missed by more than 1000 times as much.
REPORTED, no condition: D_2 with the three terms of the third order added (eight values of k): how many of the card's twelve decimals belong to the coefficient.
PLANTS: a sign in the second-order term of the coordinates (N1); a seed with one coordinate replaced (N2 or N3); k lambda^(-2k) replaced by k^2 lambda^(-2k)
(N3); lambda of Golden used for Silver (N3).
NOT CHECKED: the card's code, control, countercheck and seals; why D_1 = 0 and D_2 is not.
"""
import sys
import time

import mpmath as mp

import neck

mp.mp.dps = 70
TOL = mp.mpf(10) ** -60
FAM = {"Golden": ("LLR", "LR", 6, (490534293383, -939999756981, 952985224324, -174745960605), range(6, 15)),
       "Silver": ("LLLR", "LLRR", 2, (356251674185, -805532277159, 745889731504, -443392924755), range(2, 12)),
       "Bronze": ("LLLLRR", "LLLRRR", 2, (349975519057, -695930555716, 614137267646, -504843837449), range(2, 10))}
WANT = {"Golden": 390147065, "Silver": 3840331693, "Bronze": 557577467}


class Jet:
    """a + b X + c Y + d X Y, X^2 and Y^2 dropped: enough for the mixed derivative at the origin of functions whose arguments have no X^2 or Y^2 to carry"""

    def __init__(s, a, b=0, c=0, d=0):
        s.v = tuple(mp.mpmathify(x) for x in (a, b, c, d))

    def __add__(s, o):
        o = o if isinstance(o, Jet) else Jet(o)
        return Jet(*(x + y for x, y in zip(s.v, o.v)))

    __radd__ = __add__

    def __mul__(s, o):
        o = o if isinstance(o, Jet) else Jet(o)
        a, b = s.v, o.v
        return Jet(a[0] * b[0], a[0] * b[1] + a[1] * b[0], a[0] * b[2] + a[2] * b[0], a[0] * b[3] + a[3] * b[0] + a[1] * b[2] + a[2] * b[1])

    def inv(s):
        a, b, c, d = s.v
        return Jet(1 / a, -b / a ** 2, -c / a ** 2, -d / a ** 2 + 2 * b * c / a ** 3)


def mixed(w):
    """d^2 D/dX dY and d^2 D/dX dconj(Y) for the Bloch-Wigner function D along a holomorphic jet"""
    a, b, c, d = w.v
    la, lb = mp.log(abs(a)), mp.log(abs(1 - a))
    D1 = (-la / (1 - a) - lb / a) / 2j
    D2 = (-la / (1 - a) ** 2 + lb / a ** 2) / 2j
    ac = mp.conj(a)
    D11 = (-1 / (2 * ac * (1 - a)) + 1 / (2 * (1 - ac) * a)) / 2j
    return D2 * b * c + D1 * d, D11 * b * mp.conj(c)


def run(ju, jv, seq):
    h = o = mp.mpc(0)
    for q in seq:
        if q == "L":
            e = (jv * jv + 1).inv()
            ju, jv, w = ju * e, ju * jv * e, jv * jv * e
        else:
            e = (ju * ju + 1).inv()
            ju, jv, w = ju * jv * e, jv * e, e
        m = mixed(w)
        h, o = h + m[0], o + m[1]
    return ju, jv, h, o


def n1(sign=1):
    seq = "RRRLLL"                                                           # F_R three times, then F_L: F = F_L^3 o F_R^3
    orb = neck.base("LLLRRR", TOL)
    if orb is None:
        return False, None
    u0, v0 = orb[0]
    octic = [1, -1, 6, -5, 21, 15, 7, -3, 3]
    z = (u0 * u0 + v0 * v0 + 1) / (u0 * v0)
    zero = min(abs(mp.polyval(octic, c)) for c in (z, mp.conj(z)))
    J = neck.monodromy(seq, orb)
    tr, det = J[0][0] + J[1][1], J[0][0] * J[1][1] - J[0][1] * J[1][0]
    small = lambda x: abs(x) < mp.mpf(10) ** -45
    ok = small(zero) and small(det - 1) and small(mp.polyval([1, -114, 4264, -58910, 192359], tr)) and 54 < mp.re(tr) < 55 and small(mp.im(tr))
    sq = mp.sqrt(tr ** 2 - 4)
    e = []
    for x in ((tr + sq) / 2, (tr - sq) / 2):
        w = (J[0][1], x - J[0][0])
        n = mp.sqrt(abs(w[0]) ** 2 + abs(w[1]) ** 2)
        e.append((w[0] / n, w[1] / n))
    a, b, hl, ol = run(Jet(u0, e[0][0], e[1][0]), Jet(v0, e[0][1], e[1][1]), seq)
    M = mp.matrix([[1 - J[0][0], -J[0][1]], [-J[1][0], 1 - J[1][1]]])
    P = mp.lu_solve(M, mp.matrix([a.v[3], b.v[3]])) * sign
    a, b, hc, oc = run(Jet(u0, e[0][0], e[1][0], P[0]), Jet(v0, e[0][1], e[1][1], P[1]), seq)
    lin, cur = max(abs(hl), abs(ol)), max(abs(hc), abs(oc))
    return bool(ok and lin > 1 and small(cur)), dict(trace=mp.nstr(mp.re(tr), 10), straight=mp.nstr(lin, 8), curved=mp.nstr(cur, 3))


def families(seeds=None):
    out, ok, rep = {}, True, {}
    for name, (H, P, k0, z, ks) in FAM.items():
        z = (seeds or {}).get(name, z)
        cyc = neck.base(P, TOL)
        first = neck.polish(P[::-1] * k0 + H[::-1], neck.iterate(P[::-1] * k0 + H[::-1], neck.seed(*z)), mp.mpf(10) ** -38)
        o, steps = neck.family(H, P, k0, neck.seed(*z), ks, cyc, TOL)
        if o is None or first[0] is None:
            return False, None, {name: "lost"}
        pos = all(neck.positive(*o[k]) for k in ks)
        J = neck.monodromy(P[::-1], cyc)
        tr = mp.re(J[0][0] + J[1][1])
        V0 = neck.volume(P[::-1], cyc)
        out[name] = ((tr + mp.sqrt(tr * tr - 4)) / 2, {k: neck.volume(*o[k]) - k * V0 for k in ks})
        ok &= first[1] <= 4 and pos
        rep[name] = dict(steps=first[1], positive=pos, points=len(o[max(ks)][1]))
    return ok, out, rep


def fits(data, square=False, wrong=False):
    rep, n3, n4 = {}, True, True
    for name, (lam, dV) in data.items():
        if wrong and name == "Silver":
            lam = data["Golden"][0]
        ks = sorted(dV)
        T = [lambda k: mp.mpf(1), lambda k: lam ** -k, lambda k: k * lam ** -k, lambda k: lam ** (-2 * k), lambda k: k ** (2 if square else 1) * lam ** (-2 * k)]
        X = [lambda k: lam ** (-3 * k), lambda k: k * lam ** (-3 * k), lambda k: k * k * lam ** (-3 * k)]

        def fit(K, B):
            c = mp.lu_solve(mp.matrix([[b(k) for b in B] for k in K]), mp.matrix([dV[k] for k in K]))
            return c, abs(dV[ks[-1]] - sum(c[i] * B[i](ks[-1]) for i in range(len(B))))
        c, res = fit(ks[-6:-1], T)
        _, res3 = fit(ks[-4:-1], [T[0], T[1], T[3]])
        more, _ = fit(ks[-8:], T + X)
        n3 &= bool(abs(c[2]) < mp.mpf(10) ** -15 and abs(c[4]) > mp.mpf(10) ** -5 and res < mp.mpf(10) ** -22 and int(mp.floor(c[4] * 10 ** 12)) == WANT[name])
        n4 &= bool(res3 > 1000 * res)
        rep[name] = dict(D1=mp.nstr(c[2], 3), D2=int(mp.floor(c[4] * 10 ** 12)), missed=mp.nstr(res, 3), without=mp.nstr(res3 / res, 3), D2_third_order=mp.nstr(more[4] * 10 ** 12, 13),
                         D1_third_order=mp.nstr(more[2], 2))
    return n3, n4, rep


def main():
    t = time.time()
    if "--control" in sys.argv:
        _, data, _ = families()
        bad = {"Bronze": (349975519057, 695930555716, 614137267646, -504843837449)}
        o2, d2, _ = families(bad)
        got = {"a sign": not n1(-1)[0], "a seed": not (o2 and fits(d2)[0]), "k^2": not fits(data, square=True)[0], "wrong lambda": not fits(data, wrong=True)[0]}
        print("CONTROL: each planted fault fails its line:", all(got.values()), got)
        return 1 if all(got.values()) else 0
    a1 = n1()
    a2, data, rep = families()
    a3, a4, fr = fits(data) if data else (False, False, None)
    print("  report: RRRLLL:", a1[1])
    print("  report: orbits:", rep)
    for k, v in (fr or {}).items():
        print("  report: fit,", k, v)
    print("  time: %d s" % (time.time() - t), file=sys.stderr)
    r = {"N1": a1[0], "N2": a2, "N3": a3, "N4": a4}
    for k, v in r.items():
        print("DECISIVE: %s holds: %s" % (k, bool(v)))
    print("DECISIVE: VERDICT: the card holds where this seat checks it (N1 to N4): %s" % all(r.values()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
