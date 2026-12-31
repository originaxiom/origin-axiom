"""EXPECT_NEAR_THE_BORDER.md: two kinds of families on an evenly curved room, one force at one place with the law stopped at L (in units of the curving). Which kind pairs, near the border?
The waves of matter with a twist of spin j: building blocks (k, nu) with the level (j + 1/2)^2 + nu nu - k k, as often as k stands in (1/2) x (j), and with the density nu nu + k k (B2080).
The one family has j = 1/2, the two have j = 3/2.  python3 near_the_border.py      --control: both kinds with the same waves"""
import sys
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import exp1
BAD = "--control" in sys.argv; J = (.5, .5) if BAD else (.5, 1.5)
def weights(j): return [k for s in ((j + .5, j - .5) if j else (.5,)) for k in np.arange(-s, s + .5)]
def waves(j, t): return sum((1 + 2 * t * k * k) * np.exp(-t * ((j + .5) ** 2 - k * k)) for k in weights(j)) / (2 * j + 1)          # for each number that matter carries
# held against the general rule for short times: 2, then 1, then (2/3) j (j + 1), from the curving and from the square of what the twist turns
for j in (0, .5, 1, 1.5, 2):
    x = np.linspace(0, .02, 9); c = np.polyfit(x, [waves(j, t) for t in x], 4)[::-1]; assert abs(c[0] - 2) < 1e-9 and abs(c[1] - 1) < 1e-6 and abs(c[2] - 2 / 3 * j * (j + 1)) < 1e-3, (j, c)
def loop(j, m, L): return quad(lambda s: np.exp(-2.5 * s) * waves(j, np.exp(s)) * np.exp(-np.exp(s) * m * m), -2 * np.log(L), 14, epsabs=0, epsrel=1e-13, limit=400)[0]
def weight(j, strength, L):
    """the weight that a pair gives at this strength; 0 below the border"""
    f = lambda m: strength * loop(j, m, L) - 1; return 0. if f(0) <= 0 else brentq(f, 0, 3 * L, xtol=1e-14)
print("%s\n   L | the pull on the two over that on the one, less 1, times L^4 | the greatest weight of the two while the one has none, times L" % ("CONTROL, both kinds with the waves of the one" if BAD else "one force at one place"))
last = 0
for L in (2, 4, 8, 16, 32): a, b = loop(J[0], 0, L), loop(J[1], 0, L); last = weight(J[1], 1 / a, L) * L; print("%4d | %.4f | %.4f" % (L, (b / a - 1) * L ** 4, last))
L = 8; a, b = loop(J[0], 0, L), loop(J[1], 0, L); print("L = 8, by the strength, in parts of what the one would need: weight of the two, of the one (in units of the curving)")
for s in (b and a / b * .9999, (1 + a / b) / 2, 1, 1.0005, 1.002, 1.01, 1.1): print("   %.5f: %.4f  %.4f" % (s, weight(J[1], s / a, L), weight(J[0], s / a, L)))
sys.exit(1 if BAD and last < 1e-6 else 0 if last > 1 else 2)
