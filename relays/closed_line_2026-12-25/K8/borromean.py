"""For three ticks: the closed braid of the word L R L R L R with L -> s1, R -> s2^-1 is the link of three rings in which no two are
linked (the Borromean rings, L6a4 in the tables). SnapPy: the two complements are isometric. A second program's check. No data."""
import warnings; warnings.filterwarnings('ignore')
import sys, snappy
E = snappy.Link(braid_closure=[1, -2, 1, -2, 1, -2]).exterior(); B = snappy.Manifold('L6a4')
same = bool(E.is_isometric_to(B))
print('the closure of (s1 s2^-1)^3: %d pieces, volume %.6f; the Borromean rings: volume %.6f; isometric: %s' % (E.num_cusps(), float(E.volume()) + 0.0, float(B.volume()) + 0.0, 'yes' if same else 'no'))
sys.exit(0 if same else 1)
