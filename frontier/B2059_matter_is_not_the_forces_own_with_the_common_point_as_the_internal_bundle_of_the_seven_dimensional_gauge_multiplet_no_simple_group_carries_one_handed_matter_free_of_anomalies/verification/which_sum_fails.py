"""B2059, last sections, at a question of the author's: do we make the contradiction ourselves?  Three whole families stand on L L P closed with an axis of six (sm3, row 2774): five phases a sixth, a sixth, a sixth, nought, a half.
Which sum is it that is not nought: one of the known forces, or one of a force that is left over beside them?
  the force of five letters (the known ones are in it), cubed:  tens less fivebars
  a circle Q left over: with the force of five letters twice, with gravity, cubed;  the usual mending by one field asks that  2 x cubed/(3 k) = with the force = with gravity/12 , k = 2 Q.Q   (indices of the letters taken as one)
By hand and exactly.  No measured number.      python3 which_sum_fails.py [plant]      the plant takes away one phase of the three, and the known force fails"""
import itertools, sys
from fractions import Fraction as F
PLANT = "plant" in sys.argv


def c(x): x = x % 1; return int(F(1, 8) < x < F(3, 8)) - int(F(5, 8) < x < F(7, 8))


P = [F(1, 6), F(1, 6), F(0) if PLANT else F(1, 6), F(0), F(1, 2)]; POINTS = (P, P[:3] + [P[4], P[3]])          # the two records mix the last two, and there the second point has them changed over
hand = lambda f: F(sum(f(p) for p in POINTS), 2); two = list(itertools.combinations(range(5), 2)); off = list(itertools.permutations(range(5), 2))
tens = hand(lambda p: sum(map(c, p))); bars = hand(lambda p: sum(c(p[i] + p[j]) for i, j in two))


def sums(q):
    force = hand(lambda p: sum(3 * c(p[i]) * q[i] for i in range(5)) + sum(c(p[i] + p[j]) * (q[i] + q[j]) for i, j in two))
    power = lambda e: hand(lambda p: sum(10 * c(p[i]) * q[i] ** e for i in range(5)) + sum(5 * c(p[i] + p[j]) * (q[i] + q[j]) ** e for i, j in two) + F(sum(c(p[i] - p[j]) * (q[i] - q[j]) ** e for i, j in off), 2))
    return force, power(1), power(3)


if __name__ == "__main__":
    print("tens %s, fivebars %s: the force of five letters, cubed: %s" % (tens, bars, tens - bars)); three = (2, 2, 2, -3, -3); a = sums(three); k = 2 * sum(x * x for x in three)
    print("the circle between the three and the two: with the force twice %s, with gravity %s, cubed %s" % a); one = (F(a[0]), F(a[1], 12), F(2 * a[2], 3 * k)); print("   the usual mending by one field asks that these be one number: %s, %s, %s" % one)
    b = sums((1, 1, -2, 0, 0)); print("a circle inside the three: with the force twice %s, with gravity %s, cubed %s" % b)
    ok = tens == bars == 3 and a[0] != 0 and len(set(one)) == 3 and b[:2] == (0, 0) and b[2] != 0; print("the known forces balance, and what is left over beside them does not" if ok else "NOT SO"); sys.exit(0 if ok else 1)
