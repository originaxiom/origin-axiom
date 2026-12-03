# Listening 34 — post hoc 1, committed before it ran (main, 2026-12-03)

**Why.** P2 failed. Near the chiral pair, the orbits perturbed by eps = 0.1 to 0.8 (leaf distance 0.02 to 1.2) have
exponents above 0.02 in 73 to 100 percent of cases. Their mean grows in proportion to eps: 0.026, 0.054, 0.105 and
0.218. At eps = 0.01 and 0.03 the means are 0.004 and 0.009, near the 3000-iteration floor. This is the opposite of rank
1, where the orbits stay regular from kappa = -2 to about -1.2.

**The question.** Is the small exponent real slow chaos, or the finite-time floor of regular orbits? Ten times longer
runs decide it. A regular orbit's exponent falls roughly as log(n)/n; a chaotic one's stays put.

**The run** (`posthoc1.py`): 100 pairs at each eps = 0.01, 0.03, 0.1 and 0.2 about 0- (0+ is its mirror, C3). Each is
iterated 30000 times, and the exponent is also read at 3000 on the same orbits.

**Expectations:**
- **PH1:** at eps = 0.1 and 0.2 the mean exponent at 30000 stays within 25 percent of its value at 3000 (chaos). It does
  not fall below 0.005.
- **PH2:** at eps = 0.03 the mean at 30000 lies in [0.004, 0.012], as the proportional law (about 0.27 eps) gives. A
  regular orbit would fall below 0.002.
- **PH3:** at eps = 0.01 the mean at 30000 lies in [0.0015, 0.004]. This is the hardest of the three, since the floor is
  close.

0 of 19.
