"""B2080, section 1: which closed odd histories are curved, read off the letters, against SnapPy.  A history is its t ticks with the adds before each, m_i counting the tick's own
one.  Expected: t = 1 never hyperbolic; t = 3 only if every m_i > 1; t = 5 and more always.  In floating numbers; "no" means that no solution was met in sixty tries.
    python3 which_curved.py ADDS        (every odd history of up to so many adds, closed with no axis; L one add, F = L P the tick)"""
import warnings; warnings.filterwarnings("ignore")
import sys
from itertools import product
from how_many import twice
def runs(n):
    """odd cyclic words in L and F of length n, once each"""
    seen, out = set(), []
    for t in product('LF', repeat=n):
        r = ''.join(t)
        if r not in seen and r.count('F') % 2: seen |= {r[i:] + r[:i] for i in range(n)}; out.append(r)
    return out
def places(r): i = r.index('F'); w = r[i + 1:] + r[:i + 1]; return [len(x) + 1 for x in w.split('F')[:-1]]
def rule(r): m = places(r); return len(m) >= 5 or (len(m) == 3 and min(m) > 1)
def met(r, tries=60):
    """the volume of a hyperbolic structure on the closed two-sided space, or 0; a solution with a tetrahedron turned over counts only if a Dirichlet domain is built from it"""
    import snappy
    M = snappy.Manifold('b++' + twice(r)); M.dehn_fill((0, 1)); some = False
    if M.fundamental_group().num_generators() < 2: return 0.0             # the tick: a round sphere
    for _ in range(tries):
        s = M.solution_type()
        if s == 'all tetrahedra positively oriented': return float(M.volume())
        if s == 'contains negatively oriented tetrahedra' and M.volume() > .9: some = M.copy()
        M.randomize()
    if some:
        for _ in range(12):
            try: return float(snappy.ManifoldHP(some).dirichlet_domain().volume())
            except Exception: some.randomize()
    return 0.0
if __name__ == '__main__':
    from multiprocessing import Pool
    R = [r for n in range(1, int(sys.argv[1]) + 1) for r in runs(n)]
    with Pool(3) as p: V = p.map(met, R, chunksize=2)
    for r, v in zip(R, V): print('%-11s ticks %d, places %-22s rule %-3s met %s' % (r, len(places(r)), places(r), 'yes' if rule(r) else 'no', '%.5f' % v if v else 'no'))
    print('%d histories, %d against the rule' % (len(R), sum(rule(r) != (v > 0) for r, v in zip(R, V))))
