"""Listening 32, the law's census (main, 2026-12-02; data-free): on every orbit of at most 1200 points at mod 27 and 81,
B2017's category against (does the order-6 character fit the orbit's group; its index on a point's stabilizer).
    python3 -B law_census.py"""
import collections, pathlib
from sympy.combinatorics import Permutation, PermutationGroup
HERE = pathlib.Path(__file__).resolve().parent
src = open(HERE / 'census81.py').read().split('grand = collections.Counter()')[0]
ns = {'__file__': str(HERE / 'census81.py')}; exec(compile(src, 'census81', 'exec'), ns)
rf = {}; exec(compile(open(HERE / 'rho_factors.py').read().split('cases = [')[0], 'rho', 'exec'), rf)
def law(N, v):
    O = rf['orbit'](N, v); idx = {p: i for i, p in enumerate(O)}; n = len(O)
    try:
        pc = [idx[(b, c, a)] for a, b, c in O]; ps = [idx[(b, a, (a * b - c) % N)] for a, b, c in O]
    except KeyError:
        return 'not closed under C and sigma'
    G = PermutationGroup([Permutation(pc), Permutation(ps)])
    H = PermutationGroup([Permutation([6 * pc[i] + (j + 2) % 6 for i in range(n) for j in range(6)]),
                          Permutation([6 * ps[i] + (j + 3) % 6 for i in range(n) for j in range(6)])])
    if G.order() != H.order():
        return 'does not fit'
    return 'fits, index %d' % (len(H.orbit(6 * idx[v])) // n)
for N in (27, 81):
    table = collections.Counter()
    for size, k, v in ns['all_orbits'](N):
        if size > 1200:
            table[('left out', '')] += 1; continue
        cat = ns['classify_exact'](N, v)[0]
        table[(cat, law(N, v))] += 1
    print('mod %d: (category, the character on the orbit) -> number of orbits:' % N, flush=True)
    for key, c in sorted(table.items()):
        print('    %s: %d' % (key, c), flush=True)
