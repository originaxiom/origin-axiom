#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): the parts of card Q0038 that its own definitions fix: the act's line and orbit, and the end's
cocycle law. mpmath and the standard library. Frame C is defined on the card by reference only and is not computed here.

    python3 relays/claims/banking/code/sm2_Q0038_group.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0038_group.py --control  # the end's shift log|d| without c tau: the cocycle must fail
"""
import math, sys
from fractions import Fraction as Fr
import mpmath as mp

CONTROL = "--control" in sys.argv
M = ((2, 1), (1, 1)); Minv = ((1, -1), (-1, 2))
T = ((1, 1), (0, 1)); S = ((0, -1), (1, 0))
def carry(v, g):
    a, b = v
    return ((a * g[0][0] + b * g[1][0]) % 1, (a * g[0][1] + b * g[1][1]) % 1)
step = Minv
mp.mp.dps = 50
v0 = (Fr(4, 15), Fr(1, 30)); orb = [v0]
while True:
    w = carry(orb[-1], step)
    if w == v0: break
    orb.append(w)
order = lambda v: max(v[0].denominator, v[1].denominator) if v != (0, 0) else 1
lcm = lambda a, b: a * b // math.gcd(a, b)
line = [(Fr(k, 5), Fr(2 * k, 5) % 1) for k in range(1, 5)]
line_fixed = all(carry(p, Minv) in line for p in line)
# M mod 5 on rows: the eigenvector (1, 2) with eigenvalue 4
ev = ((1 * M[0][0] + 2 * M[1][0]) % 5, (1 * M[0][1] + 2 * M[1][1]) % 5)
print("DECISIVE: the act's orbit of (4/15, 1/30): %d points, all of order %s; the act's line {k(1,2)/5} fixed: %s; (1,2) M = %s = 4 (1,2) mod 5"
      % (len(orb), sorted({lcm(p[0].denominator, p[1].denominator) for p in orb}), line_fixed, ev))
def moeb(g, t): return (g[0][0] * t + g[0][1]) / (g[1][0] * t + g[1][1])
def shift(g, t): return mp.log(abs((0 if CONTROL else g[1][0]) * t + g[1][1])) if (CONTROL and g[1][1] != 0) or not CONTROL else mp.mpf(0)
def mul(g, h): return tuple(tuple(sum(g[i][k] * h[k][j] for k in range(2)) for j in range(2)) for i in range(2))
worst = 0
for t in (mp.mpc('0.13', '1.2'), mp.mpc('0.31', '1.5'), mp.mpc('-0.2', '2.0')):
    for g1 in (T, S, M):
        for g2 in (T, S, M):
            worst = max(worst, abs(shift(mul(g1, g2), t) - (shift(g1, moeb(g2, t)) + shift(g2, t))))
print("DECISIVE: the end's law L(g tau) = L(tau) + log|c tau + d| composes (a cocycle) at the three moduli for g1, g2 in {T, S, M}: "
      "worst %s" % mp.nstr(worst, 3))
print("NOT COMPUTED: frame C (B1945's parts and U_of, reading S), its invariants and their covariance, and the plants")
ok = len(orb) == 12 and line_fixed and ev == (4, 3) and worst < 1e-30 and not CONTROL
print("RESULT: the card's group data %s; the card is not decidable as filed" % ("hold" if ok else "do not come out"))
sys.exit(0 if ok else 1)
