"""On a closed run the field T of SU(5) along it must have T^(2n) = 1, n the order of the axis: its five angles are whole multiples of 1/2n with whole sum. For each such field: the hands of the ten and the five-bar at the quarter, and whether they are free of anomalies (all fifteen equal, the SM seat's statement, or none). Exact; every field, up to order. No data."""
import itertools
from fractions import Fraction as Q
from collections import Counter
half = Q(1, 2); sg = lambda x: 0 if x % 1 in (0, half) else 1 if x % 1 < half else -1; S = lambda t, b: (sg(t + b) + sg(t - b)) // 2; TEN = list(itertools.combinations(range(5), 2))
def free(h): return len(set(h)) == 1                                  # proved for a field in general position; a field that leaves a larger group asks for no less on its torus
for name, b, orders in (('none', Q(0), (1, 3)), ('a quarter', Q(1, 8), (2, 6)), ('a third', Q(1, 6), (3, 9))):
    for n in orders:
        tab = Counter(); ex = []
        for a in itertools.combinations_with_replacement(range(2*n), 5):
            if sum(a) % (2*n): continue
            al = [Q(x, 2*n) for x in a]; h = [S(Q(1, 4) + al[i] + al[k], b) for i, k in TEN] + [S(Q(1, 4) - x, b) for x in al]
            kind = 'a whole generation' if free(h) and h[0] else 'nothing charged' if free(h) else 'not balanced'; tab[kind] += 1
            if kind == 'a whole generation': ex.append(tuple(map(str, al)))
        print('turn %-9s axis %d: %3d fields that close: %s; whole at %s' % (name, n, sum(tab.values()), dict(tab), ex[:3] + (['...'] if len(ex) > 3 else [])))
