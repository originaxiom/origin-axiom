"""B2080, section 6, point 5: on three ticks, what does the energy of empty space at one loop do to the three free lengths?  Four further flat dimensions, massless free fields.
A field's energy for each place of the other dimensions is, for a boson, minus a sum over the space's own motions g of (trace of g on the field) x (something that falls like the
seventh power of the length of the way), and plus it for a fermion (B2066).  For matter that is the forms with a direction the trace of a half-turn is 0, and minus one stands at the
special points and does not know the lengths; so only the shifts count, by the edges X, Y, Z:  X Y Z sum 1/|(n1 X, n2 Y, n3 Z)|^7.        python3 what_holds_the_shape.py"""
from itertools import product
from math import exp, log, pi
import numpy as np
def trace24(d):
    """trace of diag(d) on the forms with a direction, 24 numbers"""
    a, b, c = d; return (1 + (a + b + c) + (a*b + b*c + c*a) + a*b*c)*(a + b + c)
def box(u, v, N=14):
    """the sum at X Y Z = 1 with X = e^u, Y = e^v, Z = e^-(u + v); the rest beyond N by an integral over a ball's outside is below 1e-4 and the same to first order"""
    X, Y, Z = exp(u), exp(v), exp(-u - v); n = np.arange(-N, N + 1); A, B, C = np.meshgrid(n*X, n*Y, n*Z, indexing='ij'); r2 = A*A + B*B + C*C; r2[N, N, N] = np.inf; return float((r2**-3.5).sum())
FERMIONS = 24*16*2                       # for each function on the two-sided space: 24 numbers, 16 states of the five, two states of a hand
BOSONS = (24*5 + 14)/2                   # the forces of SU(5) and the lengths of all seven dimensions; each part is even or odd under T, so half as many functions
if __name__ == '__main__':
    print('trace on the forms with a direction: half-turns %s, minus one %d' % ([trace24(d) for d in ((1, -1, -1), (-1, 1, -1), (-1, -1, 1))], trace24((-1, -1, -1))))
    print('fermions %d, bosons %d for each function: more fermions, so the energy is plus the sum' % (FERMIONS, BOSONS))
    e = 1e-3; f0 = box(0, 0); huu = (box(e, 0) + box(-e, 0) - 2*f0)/e**2; hvv = (box(0, e) + box(0, -e) - 2*f0)/e**2; huv = (box(e, e) + box(-e, -e) - box(e, -e) - box(-e, e))/(4*e*e)
    ev = np.linalg.eigvalsh([[huu, huv], [huv, hvv]]); print('equal edges: sum %.6f, slope %.1e, second differences in the shape %.3f and %.3f' % (f0, abs(box(e, 0) - box(-e, 0))/(2*e), *ev))
    rng = np.random.default_rng(1); worse = sum(box(*p) > f0 for p in rng.uniform(-1, 1, size=(400, 2))); print('of 400 other shapes with the same volume %d have more energy' % worse)
    print('the size: at equal shape the energy goes like the size to the power 3 - 7 = -4, so the shifts alone push the space open and hold no size; with the turns of the forces it is the other way (with_the_turns.py)')
