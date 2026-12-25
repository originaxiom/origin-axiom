"""agy-002's counterexample (M138), by main's own code: when the fifteen charged states of a generation stand, does the neutral sixteenth, (s, z) = (even, 1)? With each needed version taken once, its net number is 1 if the version (even, 1) is among
them, less 1 if the version (even, -1) is. The latter cannot be mended by further versions: the number of (even, -1) less that of (even, 1) is N as soon as a charged state has the number -1. Exact. No data."""
from collections import Counter
from fractions import Fraction as Q
from every_version import all_fields, by_rule, by_solving
def sixteenth(f, n): m = by_solving(f, n); return m.get((0, Q(0)), 0) - m.get((0, Q(1, 2)), 0)
for turned in (False, True):
    for n in range(1, 7 if not turned else 5):
        c = Counter(sixteenth(f, n) for f in all_fields(n, turned) if by_rule(f)); print('%s, axis %d: %3d can stand; the neutral state has the hand of the others in %3d, none in %2d, the opposite one in %2d' % ('pairs (S, T)' if turned else 'T alone    ', n, sum(c.values()), c[1], c[0], c[-1]))
h = ((0, Q(0)),)*3 + ((1, Q(0)),)*2; print('the half-turn, three left and two turned: the neutral state', sixteenth(h, 1), 'with the others, so a whole generation')
