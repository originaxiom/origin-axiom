"""A second program's number for RESULT.md, item 3: the three-sphere with the figure-eight knot as an axis of order n (SnapPy; the
knot's complement filled along n times its meridian). T^(2n) = 1 in the tick's group is the group of half of this space. Not the
decisive script: it needs SnapPy. No data."""
import warnings; warnings.filterwarnings('ignore')
import snappy
M = snappy.Manifold('4_1')
for n in (2, 3, 4, 5, 6, 8, 12):
    N = M.copy(); N.dehn_fill((n, 0), 0); v = float(N.volume()); kind = N.solution_type()
    hyp = kind == 'all tetrahedra positively oriented'
    print('axis of order %2d (T^%2d = 1): %s' % (n, 2 * n, ('volume %.6f, every tetrahedron positively oriented; half of it %.6f' % (v + 0.0, v / 2 + 0.0)) if hyp else 'no hyperbolic solution with every tetrahedron positively oriented (%s)' % kind))
