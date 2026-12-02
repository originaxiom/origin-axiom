"""Listening 32, targeted (main, 2026-12-02; data-free): P1 to P4 of EXPECTATIONS.md. Orbits from seeds by the census's
moves; halving by B2011's exact sectors (B2017's categories); the character by rho_factors.test; groups by sympy.
    python3 -B targeted.py"""
import pathlib, collections
HERE = pathlib.Path(__file__).resolve().parent
src = open(HERE / 'census81.py').read().split('grand = collections.Counter()')[0]
ns = {'__file__': str(HERE / 'census81.py')}; exec(compile(src, 'census81', 'exec'), ns)
rf = {}; exec(compile(open(HERE / 'rho_factors.py').read().split('cases = [')[0], 'rho', 'exec'), rf)

def report(N, v, note):
    n, k, gh, verdict = rf['test'](N, v)
    cat = ns['classify_exact'](N, v)[0] if n <= 1200 else 'too large for exact'
    print('mod %d through %s (%s): %d points, leaf %s, category %s, |G|, |H| = %s: %s' % (N, v, note, n, k, cat, gh, verdict), flush=True)

report(729, (27, 27, 27), 'P1: the sisters at scale 27')
report(729, (3, 81, 81), "P2: the new family at scale 81")
# P3 control: an orbit on a leaf k = 18 mod 27 at mod 81, of at most 1200 points
done = 0
for size, k, v in ns['all_orbits'](81):
    if k % 27 == 18 and size <= 1200 and done < 3:
        report(81, v, 'P3 control: leaf %d = 18 mod 27' % k); done += 1
# P4: the two groups of order 216
from sympy.combinatorics import Permutation, PermutationGroup
def group(N, v):
    O = rf['orbit'](N, v); idx = {p: i for i, p in enumerate(O)}
    pc = [idx[(b, c, a)] for a, b, c in O]; ps = [idx[(b, a, (a * b - c) % N)] for a, b, c in O]
    return PermutationGroup([Permutation(pc), Permutation(ps)])
def invariants(G):
    els = list(G.generate())
    orders = collections.Counter(g.order() for g in els)
    D = G.derived_subgroup()
    return {'order': G.order(), 'abelian': G.is_abelian, 'center': G.center().order(), 'derived': D.order(),
            'derived2': D.derived_subgroup().order(), 'element orders': dict(sorted(orders.items()))}
for N, v in ((27, (3, 3, 3)), (81, (3, 9, 9)), (243, (9, 9, 9))):
    print('P4: the group through %s at mod %d: %s' % (v, N, invariants(group(N, v))), flush=True)
