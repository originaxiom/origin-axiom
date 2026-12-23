# Run from this folder: python3 level_check.py <a checkout of main with the builder's M141 patch applied (tree 56416620dd7d)>
# The builder's group code is not on main yet (its patch has two faults on this machine, sent back in M142); this
# script reads the patch's scripts/waves/bundles.py from that checkout. Its outputs are committed beside it.
# Is each chosen level-8 irrep new at level 8? Exactly: it factors through SL(2, O/4) iff its character equals its dimension
# on every element that is 1 mod 4 (the kernel of reduction from 8 to 4). Uses the builder's character table (checked above
# against main's own matrices to 3e-6).
import sys, numpy as np
import os
HERE = os.path.dirname(os.path.abspath(__file__)); W = sys.argv[1]; sys.path.insert(0, W + '/scripts/waves'); sys.dont_write_bytecode = True
import bundles as BU
q = BU.Quotient(8); q._cusp() if not hasattr(q, '_h') else None
el = np.asarray(q.el); print('elements', el.shape, 'order', q.order)
one = np.asarray(q.one)
diff = (el - one[None]) % 8
K = np.where((diff % 4 == 0).all(axis=tuple(range(1, el.ndim))))[0]
print('kernel of 8 -> 4 in the image:', len(K), 'elements')
for i in (8, 13, 14, 19, 23, 24, 59, 63, 66, 70, 130, 143, 146, 163, 47, 98, 25, 62, 69, 44):
    d = int(q.dims[i]); vals = q.chi[i][q.cls[[q.index(el[k]) for k in K]]]
    dev = np.abs(vals - d).max()
    print('irrep %3d dim %2d: max |chi(k) - dim| over the kernel = %.2e -> %s' % (i, d, dev, 'LEVEL 4' if dev < 1e-6 else 'new at level 8'))
