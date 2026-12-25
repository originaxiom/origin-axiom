"""On the two histories of trace six: what closes with the axis of order two (T four times nothing). Exact, by permutations and small matrices over finite fields and quaternions. No data.
(a) five things: x -> r x + shifts modulo five, T^4 = 1, T T = -1. (b) three phases: a character of order three with T -> 1. (c) one sign with T -> 1. (d) the undisturbed state at the quarter. All at once: the group they generate together, so that nothing in the closing stops them."""
import itertools
from versions import run_on, exponents, mul, turn, i, j, UNITS, neg
for run in ('LP', 'LPLPLP', 'LLLLP', 'LLPLPLP', 'LLLLLLP'):
    ea, eb = exponents(run); t = ea[0] + eb[1]; out = []
    five = [(r, u, v) for r in range(1, 5) if (r*r - t*r - 1) % 5 == 0 for u, v in itertools.product(range(5), repeat=2) if (u, v) != (0, 0) and (ea[0]*u + ea[1]*v - r*u) % 5 == 0 and (eb[0]*u + eb[1]*v - r*v) % 5 == 0]      # a shifts by u, b by v, T multiplies by r
    r = five[0][0]; order = next(k for k in range(1, 9) if pow(r, k, 5) == 1)
    three = [(u, v) for u, v in itertools.product(range(3), repeat=2) if (ea[0]*u + ea[1]*v - u) % 3 == 0 and (eb[0]*u + eb[1]*v - v) % 3 == 0]; sign = [(u, v) for u, v in itertools.product(range(2), repeat=2) if (ea[0]*u + ea[1]*v - u) % 2 == 0 and (eb[0]*u + eb[1]*v - v) % 2 == 0]
    n = {'none': 1, 'a quarter': 2, 'a third': 3, 'a half': 0}[turn(run)]
    print('%-8s trace %d: five things, T of order %d on them, T T = %s; the state closes %s; together: %s; characters of order three kept: %d; signs kept: %d' % (run, t, order, 'minus one' if r*r % 5 == 4 else '?', 'when T is done %d times, and odd multiples of that' % (2*n) if n else 'never at the quarter', 'yes' if n and any((2*n*m) % order == 0 for m in (1, 3, 5, 7)) else 'no', len(three) - 1, len(sign) - 1))
