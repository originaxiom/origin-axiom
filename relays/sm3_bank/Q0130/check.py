"""sm3 (fam1-v1-unset-06): banking recomputation for Q0130, the refiled cross-family check of SM-C23 and SM-C24.

fc_mine.py: sm3's frame C (as in its Q0020 bank), term for term the card's written definition. c23.py: the 180 named
cases at 60 digits, the three plants at the card's first case, five U(3)^4 scrambles. c24.py: the 288 pairs of exact
order 30 at x = 13/100, y = 30, 40, 50, 30 + 2y digits, L = 22493/10000.
Plain run: DECISIVE lines, exit 0. --control plants two faults (the point unmoved as SM-C23's law; the point read
transposed in SM-C24); both halves then fail, exit 1.
"""
import sys
from collections import Counter
import mpmath as mp
import c23
import c24
import fc_mine as fc

TOL = mp.mpf(10) ** -40


def half23(control):
    n_act, n, cases, worst = c23.run("point" if control else None)
    law = all(w < TOL for w in worst.values())
    print("DECISIVE: SM-C23: act orbit %d, points %d, cases %d; every case below 1e-40 for T %s, S %s, M %s"
          % (n_act, n, cases, worst["T"] < TOL, worst["S"] < TOL, worst["M"] < TOL))
    if control:
        return law
    hz = c23.haar()
    mp.mp.dps = 60
    x, y, L0 = c23.MODULI[0]
    t, L = mp.mpc(c23.q(x), c23.q(y)), c23.q(L0)
    v = c23.points()[0][0]
    vm = (c23.q(v[0]), c23.q(v[1]))
    base = c23.inv_Y(c23.Ys(t, vm, L))
    br = {}
    for plant, gname in (("point", "S"), ("end", "S"), ("wrong", "M")):
        g = c23.G[gname]
        t2, w, L2 = fc.act(g, t, vm, L)
        if plant == "point":
            w = vm
        if plant == "end":
            L2 = L
        if plant == "wrong":
            a, b, c, d = g
            w = ((vm[0] * a + vm[1] * c) % 1, (vm[0] * b + vm[1] * d) % 1)
        br[plant] = max(abs(p - r) for p, r in zip(base, c23.inv_Y(c23.Ys(t2, w, L2))))
    print("DECISIVE: SM-C23: five U(3)^4 scrambles below 1e-45 %s; at the first case (13/100 + 6/5 i, (4/15, 1/30), 2.66) the "
          "plants break by: point unmoved under S %s, end unshifted under S %s, action v g under M %s"
          % (hz < mp.mpf(10) ** -45, mp.nstr(br["point"], 3), mp.nstr(br["end"], 3), mp.nstr(br["wrong"], 3)))
    return law


def half24(control):
    P = c24.pairs30()
    R = {v: c24.rates(v, control) for v in P}
    five = [v for v in P if v[0].denominator % 5 == 0]
    non = [v for v in P if v not in five]
    line = [v for v in five if (v[1] * 30) % 5 == (2 * v[0] * 30) % 5]
    conv = sum(1 for v in five if R[v]["g30"] == R[v]["g40"])
    al = sum(1 for v in five if R[v]["aligned"])
    hi = sum(1 for v in five if R[v]["hier"])
    r30, r40 = max(R[v]["res30"] for v in five), max(R[v]["res40"] for v in five)
    cl, cf = Counter(R[v]["g40"] for v in line), Counter(R[v]["g40"] for v in five)
    sl, sf = sorted(cl.values(), reverse=True), sorted(cf.values(), reverse=True)
    inside, fx = set(cf) <= set(cl), all(cf[k] == 5 * cl[k] for k in cf)
    nonc = sum(1 for v in non if R[v]["g30"] == R[v]["g40"] and R[v]["res30"] < 1e-3 and R[v]["res40"] < 1e-3)
    print("DECISIVE: SM-C24: pairs %d, with a 5-part %d, on the act's line %d; of the %d converged %d, aligned %d, "
          "hierarchical %d; largest distance to the grid %s on 30-40 and %s on 40-50"
          % (len(P), len(five), len(line), len(five), conv, al, hi, mp.nstr(r30, 3), mp.nstr(r40, 3)))
    print("DECISIVE: SM-C24: classes on the line %d, sizes %s; of the 240 %d, sizes %s; all among the line's %s, each 5 "
          "times %s; pairs without a 5-part converged to 1e-3 on both intervals: %d of %d"
          % (len(cl), sl, len(cf), sf, inside, fx, nonc, len(non)))
    return conv == 240 and al == 240 and hi == 240 and inside and fx and sl == [6, 6, 6, 6, 4, 4, 3, 3, 3, 3, 2, 2]


if __name__ == "__main__":
    control = "--control" in sys.argv
    oks = [half23(control), half24(control)]
    print("DECISIVE: the card's claim holds on this recomputation: %s" % all(oks))
    sys.exit((1 if not any(oks) else 0) if control else 0)
