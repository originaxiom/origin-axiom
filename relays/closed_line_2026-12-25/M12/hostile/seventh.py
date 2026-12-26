"""Is F F F F L F L curved? Its two-sided space cut anew: a short curve is taken out and put back, till all pieces are the right way round. (Cutting the first form anew at random did not do it.) Floating point, data-free."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent.parent/'K10/first'))
import snappy
from how_many import twice
N = snappy.Manifold('b++' + twice('FFFFLFL')); N.dehn_fill((0, 1)); good = None
for C in N.dual_curves(max_segments=8):
    D = N.drill(C)
    for _ in range(20):
        E = D.filled_triangulation(); E.dehn_fill((1, 0), 0); E.randomize()
        if E.solution_type() == 'all tetrahedra positively oriented' and abs(float(E.volume()) - float(N.volume())) < 1e-6: good = E; break
    if good: break
print('F F F F L F L:', 'all pieces the right way round, volume %.6f, classes %s; before the cut %.6f, %s' % (float(good.volume()), good.homology(), float(N.volume()), N.homology()) if good else 'no such cutting found')
