"""B2136, two of agy-exp's points (M168) asked again.  Nothing measured but, in part 2, that all of time is some sixty powers of ten.
1. Does the rule for the next letter need a chosen spread of starts?  2. How many turns fit between now and the shortest time?   python3 any_start.py"""
import math, random
from fractions import Fraction as Q
from math import atan, exp, log, pi
# 1.  F(u) = the share of the starts below u, for u from nought to without end; given as F(p, q) at u = p/q (q = 0: without end)
u = lambda p, q: p / q if q else math.inf
SPREADS = {"1/(1+u)^2": lambda x: 1 - 1 / (1 + x),
           "agy-exp, 2, w = 0.37": lambda x: 1 - (0.37 / (0.37 + x)) ** 2,
           "agy-exp, 1/2, w = e": lambda x: 1 - (math.e / (math.e + x)) ** .5,
           "a bell in the logarithm": lambda x: 0. if x == 0 else .5 * (1 + math.erf(log(x))) if x < math.inf else 1.,
           "waves, 1 + 0.9 sin 7v": lambda x: (lambda v: v + .9 * (1 - math.cos(7 * v)) / 7 if v < 1 else 1 + .9 * (1 - math.cos(7)) / 7)(1 - 1 / (1 + x)),
           "control: a jump at 0.7": lambda x: (lambda v: v if v < .7 / 1.7 else .7 / 1.7 + 9 * (v - .7 / 1.7))(1 - 1 / (1 + x))}
def off(F, n, tries, rnd):
    """the difference between the share by the spread and the rule b/(b+d), after n letters, along starts drawn from the spread by the chance of each letter"""
    out = []
    for _ in range(tries):
        a, b, c, d = 0, 1, 1, 0
        for k in range(n + 1):
            m = (a + c, b + d); lo, mi, hi = F(u(a, b)), F(u(*m)), F(u(c, d))
            if hi - lo < 1e-9: break
            right = (hi - mi) / (hi - lo); rule = b / (b + d)
            if k == n: out.append(abs(right - rule))
            if rnd.random() < right: a, b = m
            else: c, d = m
    out.sort(); return out
def turns(u0, drop, rnd):
    """toward the beginning: logarithms of the three lengths, each reflected where it comes to nought; how many turns before the product has fallen by e^drop"""
    r, s = u0, 1.; x = [-rnd.random(), -rnd.random(), -rnd.random()]; v = [-r * (r + s), -s * (r + s), r * s]; rnd.shuffle(v); start = sum(x); n = 0
    while True:
        i = max(range(3), key=lambda j: v[j]); t = -x[i] / v[i]; y = [p + t * q for p, q in zip(x, v)]
        if start - sum(y) > drop: return n
        x = y; x[i] = 0.; w = v[i]; v = [q + 2 * w for q in v]; v[i] = -w; n += 1
if __name__ == "__main__":
    rnd = random.Random(20261230)
    print("1. greatest and middle difference from b/(b+d) after so many letters")
    for name, F in SPREADS.items():
        print("  %-26s" % name, " | ".join("%d: %.4f %.5f" % (n, o[-1], o[len(o) // 2]) for n in (0, 2, 5, 10, 20, 40) for o in [off(F, n, 1500, rnd)] if o))
    print("2. turns between now and the shortest time, the product of the lengths going as the time")
    for name, pick in (("starts by 1/(1+u)^2", lambda: 1 / rnd.random() - 1), ("the slowest rhythm, one add each time", lambda: (1 + 5 ** .5) / 2)):
        for dec in (60, 180):
            c = sorted(turns(pick(), dec * log(10), rnd) for _ in range(4000)); print("  %-38s %3d powers of ten: one in ten below %d, middle %d, one in ten above %d, most %d" % (name, dec, c[400], c[2000], c[3600], c[-1]))
