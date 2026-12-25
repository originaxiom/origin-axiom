"""The number of hands of a flat coefficient V on a closed run, by one formula, and why no field of SU(5) can run along it. No data.
The matter waves are forms; the net number of hands with coefficients V is the Euler number with coefficients V. At a special point T turns space over; only its odd powers stand still there, each with sign +1, so
      N(V) = 1/2 x sum over the two special points of ( dim V[T = 1] - dim V[T = -1] ),   whatever the axis.
Check against the lists of closed_and_still.py: every closing field of SU(5), each of the sixteen states of the exterior algebra."""
import itertools
from fractions import Fraction as Q
h = Q(1, 2); sg = lambda x: 0 if x % 1 in (0, h) else 1 if x % 1 < h else -1
def waves(a, b): return (sg(Q(1, 4) + a + b) + sg(Q(1, 4) + a - b)) // 2                          # B2063's sum at the quarter, for a state on which T acts by exp(2 pi i a)
def formula(a): return 1 if a % 1 == 0 else -1 if a % 1 == h else 0                               # both points alike when the fibre is trivial
bad = n = 0
for b, ax in ((Q(0), 1), (Q(1, 8), 2), (Q(1, 6), 3)):
    for t in itertools.combinations_with_replacement([Q(k, 2*ax) for k in range(2*ax)], 5):
        if sum(t) % 1: continue
        for k in (0, 2, 4):
            for c in itertools.combinations(t, k): n += 1; bad += waves(sum(c, Q(0)), b) != formula(sum(c, Q(0)))
print('states gone through: %d; the sum over angles and the formula part ways: %d' % (n, bad))
import sympy as sp
x = sp.symbols('x1:6'); s = sp.symbols('s')
def content(t):                                                                                    # sum over the even part of the exterior algebra of (hand) x exp(s x weight), T with the signs t
    f = sp.Rational(1, 2)*(sp.prod([1 + ti*sp.exp(s*xi) for ti, xi in zip(t, x)]) + sp.prod([1 - ti*sp.exp(s*xi) for ti, xi in zip(t, x)])); return f
last = {x[4]: -x[0] - x[1] - x[2] - x[3]}
for t in ((1, 1, 1, 1, 1), (1, 1, 1, -1, -1), (1, -1, -1, -1, -1)):
    f = content(t); c = [sp.factor(sp.expand(sp.simplify(sp.diff(f, s, k).subs(s, 0)/sp.factorial(k)).subs(last))) for k in (0, 1, 3)]; print('T = %s: hands %s, first moment %s, third moment %s' % (t, c[0], c[1], c[2]))
