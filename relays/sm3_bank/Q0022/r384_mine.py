"""sm3 (fam1-v1-unset-06): banking recomputation for Q0042, exact, standard library only, from the card's definitions.

Lines: points v = (a, b) of (Q/Z)^2 up to sign, order lcm of the denominators. T(a, b) = (a, b - a) (row convention);
a cusp is an orbit of <T, -I>. Plain run: DECISIVE lines, exit 0. --control plants T(a, b) = (a - b, b) (the column
convention), under which K is not one cusp; the check registers it and exits 1.
"""
import sys
from fractions import Fraction as F
from math import gcd


def red(x):
    return x - (x.numerator // x.denominator)


def canon(v):
    a, b = red(v[0]), red(v[1])
    w = (red(-a), red(-b))
    return min((a, b), w)


def order(v):
    d1, d2 = v[0].denominator, v[1].denominator
    return d1 * d2 // gcd(d1, d2)


def lines_upto(nmax):
    out = set()
    for n in range(1, nmax + 1):
        for i in range(n):
            for j in range(n):
                v = (F(i, n), F(j, n))
                if order(v) == n:
                    out.add(canon(v))
    return out


def main(control):
    def T(v):
        return canon((v[0] - v[1], v[1])) if control else canon((v[0], v[1] - v[0]))

    L = lines_upto(12)
    n10 = [v for v in L if order(v) == 10]
    K = {canon((F(2, 5), F(k, 10))) for k in (1, 3, 5, 7, 9)}
    # cusp of the first carrier
    orb, v = set(), canon((F(2, 5), F(1, 10)))
    while v not in orb:
        orb.add(v)
        v = T(v)
    one_cusp = (orb == K)
    units = [u for u in range(1, 10) if gcd(u, 10) == 1]
    closure = {canon((u * v[0], u * v[1])) for v in K for u in units}
    Kp = {canon((F(1, 5), F(k, 10))) for k in (1, 3, 5, 7, 9)}
    # least level
    least = None
    for N in range(5, 200, 5):
        if not ((-3 - 2) % N == 0 and (6 - 1) % N == 0):
            least = N
            break

    def twist(v):
        return red(3 * v[0]) in (F(1, 5), F(4, 5))

    def twist_inv(v):
        return red(3 * v[0]) in (F(1, 5), F(2, 5), F(3, 5), F(4, 5))
    Pi = {v for v in L if order(v) == least and twist(v)}
    Pi_inv = {v for v in L if order(v) == least and twist_inv(v)}
    # every unit-closed set containing K contains its closure, so no unit-invariant rule selects exactly K
    any_unit_rule_exact_K = (closure == K)
    print("DECISIVE: lines of order <= 12: %d; of order 10: %d" % (len(L), len(n10)))
    print("DECISIVE: K = %s; one cusp of <T, -I>: %s" % (sorted(str(x) for x in K), one_cusp))
    print("DECISIVE: K's unit closure has %d lines; it is K union 3K: %s" % (len(closure), closure == K | Kp))
    print("DECISIVE: a unit-invariant rule can select exactly K: %s" % any_unit_rule_exact_K)
    print("DECISIVE: least level %s" % least)
    print("DECISIVE: Pi selects %d lines, exactly K: %s; Pi_inv selects %d lines, K and 3K: %s"
          % (len(Pi), Pi == K, len(Pi_inv), Pi_inv == K | Kp))
    holds = (len(L) == 266 and len(n10) == 36 and one_cusp and len(closure) == 10 and not any_unit_rule_exact_K
             and least == 10 and Pi == K and Pi_inv == K | Kp)
    print("DECISIVE: the card's claim holds on this recomputation: %s" % holds)
    return holds


if __name__ == "__main__":
    control = "--control" in sys.argv
    holds = main(control)
    sys.exit((0 if holds else 1) if control else 0)
