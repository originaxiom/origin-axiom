"""sm3 (fam1-v1-unset-06): banking recomputation for Q0131 (SM-R384's 2/5 cusp K, the u = 3 Galois bit, the least
level, Pi and Pi_inv, and the unit-invariant rules).

lines.py: the lines of order 1 to 12 up to sign, T and its cusps, units, p-parts, the nine features the card lists for
its 14 rules (fractions, standard library).
Plain run: DECISIVE lines, exit 0. --control reads T in the column convention T(a, b) = (a - b, b); K is then not one
cusp, exit 1.
"""
import sys
from fractions import Fraction as Fr
import lines as Lm


def main(control):
    L = Lm.lines()
    o10 = [v for v in L if Lm.order(v) == 10]
    K = {Lm.canon((Fr(2, 5), Fr(k, 10))) for k in (1, 3, 5, 7, 9)}
    Kp = {Lm.canon((Fr(1, 5), Fr(k, 10))) for k in (1, 3, 5, 7, 9)}
    k1, k2 = Lm.cusp(min(K), control) == K, Lm.cusp(min(Kp), control) == Kp
    U = Lm.unit_closure(K)
    lv = next(N for N in range(5, 1000, 5) if (-3 - 2) % N != 0 or (6 - 1) % N != 0)
    Pi = {v for v in L if Lm.order(v) == lv and (3 * v[0]) % 1 in (Fr(1, 5), Fr(4, 5))}
    Pinv = {v for v in L if Lm.order(v) == lv and (3 * v[0]) % 1 in (Fr(1, 5), Fr(2, 5), Fr(3, 5), Fr(4, 5))}
    print("DECISIVE: lines of order <= 12: %d, of order 10: %d; |K| = %d, |K'| = %d; K one <T, -I>-cusp %s, K' one %s; K "
          "unit-closed %s, its unit closure %d lines = K and K' %s, 3K = K' %s; least level %d; Pi = K %s, Pi_inv = K and "
          "K' %s" % (len(L), len(o10), len(K), len(Kp), k1, k2, U == K, len(U), U == K | Kp,
                     {Lm.scale(3, v) for v in K} == Kp, lv, Pi == K, Pinv == K | Kp))
    if control:
        return k1
    inv = all(all(f(Lm.scale(u, v)) for u in Lm.units(Lm.order(v))) for f in Lm.FEATURES.values() for v in L if f(v))
    car = [Lm.canon((Fr(2, 5), Fr(1, 10))), Lm.canon((Fr(2, 5), Fr(1, 2)))]
    sig = lambda v: tuple(f(v) for f in Lm.FEATURES.values())
    atom = [v for v in L if sig(v) == sig(car[0])]
    S = set(car)
    while True:
        S2 = set().union(*[Lm.cusp(v) for v in Lm.unit_closure(S)])
        if S2 == S:
            break
        S = S2
    print("DECISIVE: the nine listed features each unit-invariant on the 266 lines: %s (so every Boolean combination is "
          "unit-closed and none selects K); the least set holding both carriers that is unit-closed: %d lines; a Boolean "
          "combination of the features: %d; closed under T and the units: %d (K and K': %s)"
          % (inv, len(Lm.unit_closure(car)), len(atom), len(S), S == K | Kp))
    return k1


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
