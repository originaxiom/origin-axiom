"""M175 (P-965): what goes round through one of the two special points and back gives the point a weight.  By the trace of the turn over what each field has at a place (with what is not real taken off), and by the heat of the turn near its point.  No measured number.  python3 weight_of_a_point.py"""
import math
from functools import reduce
import numpy as np
T7 = np.diag([1, 1, 1, 1, -1, -1, -1.]); tr = np.trace(T7); sym = (tr ** 2 + np.trace(T7 @ T7)) / 2                                      # a way along each of seven directions; a pair of ways
s = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]; k = lambda *m: reduce(np.kron, m); I = np.eye(2)
g = [k(s[0], I, I), k(s[1], I, I), k(s[2], s[0], I), k(s[2], s[1], I), k(s[2], s[2], s[0]), k(s[2], s[2], s[1]), k(s[2], s[2], s[2])]; turn = g[4] @ g[5] @ g[6]; hand = np.trace(turn)
have = {"the force, 24 waves": 24 * (tr - 2), "what gives mass: 5 letters, 2 parts, 3 directions, each letter and each direction turned": 5 * 2 * 3 * (-1) * (-1), "gravity's own waves": sym - 2 * tr, "matter": hand.real}
print("the turn's trace on matter's spin, before any label: %.0e" % abs(hand)); S = 0
for nm, v in have.items(): S += v; print("   %-90s trace %+3.0f, weight %+3.0f" % (nm, v, -v))
print("in all: weight %+.0f; without what gives mass %+.0f; without gravity's own %+.0f" % (-S, -(S - 30), -(S - 2)))
# the heat of the turn at its point: the integral over space of the heat from x to -x; flat, then curved by -1
r = np.linspace(1e-6, 12, 400001)
for t in (.001, .01, .05): flat = np.trapezoid(4 * math.pi * r ** 2 * (4 * math.pi * t) ** -1.5 * np.exp(-r ** 2 / t), r); R = r[r < 40 * t ** .5]; bent = np.trapezoid(4 * math.pi * np.sinh(R) ** 2 * (4 * math.pi * t) ** -1.5 * 2 * R / np.sinh(2 * R) * np.exp(-t - R ** 2 / t), R); print("heat of the turn at its point, time %.3f: flat %.6f (1/8), curved %.6f" % (t, flat, bent))
one = 1 / (1024 * math.pi ** 2); V = 5.2274; print("a point weighs %.1e/a^4 for each 1, so %.1e/a^4 in all" % (one, -S * one))
loops = (1 / ((4 * math.pi) ** 3.5 * math.gamma(3.5))) ** .2
for L in (1.12, 2., 5., 20.): a = (2 * S * one / (2 * V * L)) ** .25; print("size %.2f (gravity's length in seven = 1): to pay for the curving the shortest length has to be %.3f, that is %.2f of the one at which gravity's loops grow large" % (L, a, a / loops))
