"""The closed spaces of the first six runs that leave the cube unturned (agy's table, harvest row 2194), made again by main with SnapPy: volumes, the length of T T on the largest cusp, homology. F = L P. No data."""
import warnings; warnings.filterwarnings('ignore')
import snappy
from math import gcd
def long(M, p, q): N = M.copy(); N.dehn_fill((p, q), 0); return N.homology().betti_number() == 1
def sym(M):
    tr = M.cusp_neighborhood().translations(0); l = next((p, q) for p in range(-9, 10) for q in range(-9, 10) if gcd(p, q) == 1 and long(M, p, q)); a, b = complex(tr[0]), complex(tr[1]); L = l[0]*a + l[1]*b
    return next((p, q) for p in range(-20, 21) for q in range(-20, 21) if gcd(p, q) == 1 and abs(p*l[1] - q*l[0]) == 1 and abs(((p*a + q*b)/L).real) < 1e-5)
for run in ('FFF', 'LLLLFFF', 'LLFLLFLLF', 'LLFFLFLFF', 'LFFLFFFFF', 'FFFFFFFFF'):
    w, flip = '', False
    for c in run.replace('F', 'LP') * 2:
        if c == 'P': flip = not flip
        else: w += 'R' if flip else 'L'
    M = snappy.Manifold('b++' + w); c = sym(M); N = M.copy(); N.dehn_fill(c, 0); C = M.cusp_neighborhood(); C.set_displacement(C.stopping_displacement(0), 0); t = [complex(x) for x in C.translations(0)]; length = abs(c[0]*t[0] + c[1]*t[1])
    print('%-10s volume %.4f, length of T T %.4f; closed: %.4f (%s), homology %s' % (run, M.volume(), length, N.volume(), N.solution_type(), N.homology()), flush=True)
