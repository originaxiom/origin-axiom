"""The count of all the unturned runs, taken apart over the cube's rotations (agy-002's M120, done again by main's own sum): the 24-fold cover splits the doublet's count as 4 e(2) + 4 e(2') + 8 e(4), with e(2) = 5/8 and e(2') = 1/8 (B2055) and e(4) the count in the four-dimensional representation, the doublet times the two-dimensional one of the three axes."""
import sys
import numpy as np
import whole_of_K as W
tmax = int(sys.argv[1]) if len(sys.argv) > 1 else 700; l, h, ln, inK, w = W.runs(tmax); a = np.abs(h)
turn = np.select([np.abs(a - 2) < 1e-6, np.abs(a - 1) < 1e-6, np.abs(a - np.sqrt(2)) < 1e-6, a < 1e-6], [0, 3, 4, 2], default=-1); assert (turn >= 0).all()      # no turn, a third, a quarter, a half (trace 0: it does not count)
E = np.select([turn == 0, turn == 3], [2.0, -1.0], default=0.0); two = np.where(turn == 4, -1.0, 1.0)            # the characters: of the axes' two-dimensional one; and of the sign, -1 on the odd rotations (quarter turns; half turns about an edge have trace 0 here)
e2, e2p, e4 = (W.eta(l, h * ln * c, T)[0] for c, T in ((1.0, 2.0), (two, 2.0), (E, 3.0)))
# cut where the tail is a single decaying term
print('to trace %d: e(2) = %+.4f   e(2\') = %+.4f   e(4) = %+.4f' % (tmax, e2, e2p, e4))
print('4 e(2) + 4 e(2\') + 8 e(4) = %+.4f, the doublet on all the unturned runs' % (4 * e2 + 4 * e2p + 8 * e4)); print('the doublet times the triplet of the cube, e(2) + e(4) = %+.4f: not three times e(2)' % (e2 + e4))
