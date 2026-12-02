"""Listening 32: the index-3 orbits (the character fits; its order-3 part survives on a point's stabilizer), those that
halve in form (a) against those that do not: size, leaf, C's fixed points, |G|, the stabilizer's order, and sigma's fixed
points.
    python3 -B index3.py"""
import collections, pathlib
from sympy.combinatorics import Permutation, PermutationGroup
HERE = pathlib.Path(__file__).resolve().parent
src = open(HERE / 'census81.py').read().split('grand = collections.Counter()')[0]
ns = {'__file__': str(HERE / 'census81.py')}; exec(compile(src, 'census81', 'exec'), ns)
rf = {}; exec(compile(open(HERE / 'rho_factors.py').read().split('cases = [')[0], 'rho', 'exec'), rf)
for N in (27, 81):
    rows = collections.Counter()
    for size, k, v in ns['all_orbits'](N):
        if size > 1200:
            continue
        O = rf['orbit'](N, v); idx = {p: i for i, p in enumerate(O)}; n = len(O)
        try:
            pc = [idx[(b, c, a)] for a, b, c in O]; ps = [idx[(b, a, (a * b - c) % N)] for a, b, c in O]
        except KeyError:
            continue
        G = PermutationGroup([Permutation(pc), Permutation(ps)])
        H = PermutationGroup([Permutation([6 * pc[i] + (j + 2) % 6 for i in range(n) for j in range(6)]),
                              Permutation([6 * ps[i] + (j + 3) % 6 for i in range(n) for j in range(6)])])
        if G.order() != H.order() or len(H.orbit(6 * idx[v])) // n != 3:
            continue
        cat = ns['classify_exact'](N, v)[0]
        cfix = sum(1 for i in range(n) if pc[i] == i); sfix = sum(1 for i in range(n) if ps[i] == i)
        rows[(cat, n, k % 27, cfix, sfix, G.order(), G.order() // n)] += 1
    print('mod %d index-3 orbits: (category, points, leaf mod 27, C fixes, sigma fixes, |G|, |stabilizer|) -> count' % N)
    for key, c in sorted(rows.items()):
        print('    %s: %d' % (key, c), flush=True)
