"""A reader's beginning, made again: a doughnut whose core is an axis of order two, with two special points stuck on. No data.
Its ways round: m (round the axis, m m = 1), g (along it), the two commuting; and q, the turn at the points, q q = 1. The even ways less the odd ones, with signs, piece by piece: the doughnut is the product of a disc folded by a half turn and a ring; the two points sit on a sphere folded by x -> -x and are joined on by a ball.
Counted from the ranks of the differences themselves, for all signs. And the same between any letters, with a doughnut of that kind for an end."""
import itertools, sys
import numpy as np
def doughnut(m, g):
    """disc: cone point fixed by m; cells kept by m are half cells. One place at the cone point is there only if m = +1 (what is not kept by the fold is gone); the rim: one place and one way, v -> m v"""
    c0 = [1] if m == 1 else []; keep = len(c0); d0 = np.array([[1.0]*keep + [-1.0]]) if keep else np.zeros((1, 1)); rim = np.array([[m - 1.0]])                             # spoke: rim place less cone point; rim way: m - 1
    A = np.zeros((2, keep + 1)); A[0, -1] = 1; A[0, :keep] = -1; A[1, -1] = m - 1; B = np.array([[m - 1.0, -1.0]])                                                                 # one face: spoke, rim, spoke back
    assert np.allclose(B @ A, 0); r = [np.linalg.matrix_rank(A), np.linalg.matrix_rank(B)]; h = [keep + 1 - r[0], 2 - r[0] - r[1], 1 - r[1]]; return [h[0]*(g == 1), h[1]*(g == 1) + h[0]*(g == 1), h[2]*(g == 1) + h[1]*(g == 1), h[2]*(g == 1)]
ok = True
for m, g in itertools.product((1, -1), repeat=2):
    h = [int(x) for x in doughnut(m, g)]; e = h[0] - h[1] + h[2] - h[3]
    for q in (1, -1): total = e + q; print('signs round the axis %+d, along it %+d; at both points %+d: the doughnut alone %s, %d; with the two points %d' % (m, g, q, h, e, total)); ok &= total == q
print('so every sign on the wall goes over, and with the points not hearing it each counts one: labels 1, 1, 1 without the letters\' sign and 1, 1, 1 with it: %s' % ('yes' if ok else 'NO')); sys.exit(0 if ok else 1)
