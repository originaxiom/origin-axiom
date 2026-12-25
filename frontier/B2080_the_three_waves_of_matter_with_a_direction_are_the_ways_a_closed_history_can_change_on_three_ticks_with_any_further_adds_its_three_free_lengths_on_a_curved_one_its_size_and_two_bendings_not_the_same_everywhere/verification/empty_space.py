"""B2080, section 4: which closed histories are empty space, if a constant is allowed in the law of lengths?  (agy-002's catch, M147.)  Fractions only.        python3 empty_space.py
Einstein's law with nothing there but a constant c says that the curvature (Ricci) is one number r times the measure of distance in every direction, r = 2 c/(D - 2), D all dimensions.  A space of n
dimensions with curvature k has r = (n - 1) k in each of its directions."""
from fractions import Fraction as Q
def beside(curvatures, d=4):
    """for a history with these numbers r in its three directions: (r beside it, the curvature of the d further dimensions, the constant), or None if no constant will do"""
    if len(set(curvatures)) > 1: return None
    r = Q(curvatures[0]); return r, r/(d - 1), r*(d + 3 - 2)/2
KINDS = {'the tick, no axis: round': (2, 2, 2), 'three ticks: flat': (0, 0, 0), 'hyperbolic': (-2, -2, -2), 'three ticks with adds at one place: a surface times a line': (0, -1, -1)}
if __name__ == '__main__':
    for k, c in KINDS.items():
        b = beside(c); print('%-62s %s' % (k, 'no constant will do' if b is None else 'four further dimensions of curvature %s, constant %s' % b[1:]))
