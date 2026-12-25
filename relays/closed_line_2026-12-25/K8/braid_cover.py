"""Is the two-sided closing of a run that leaves the cube unturned the double cover of the three-sphere branched over a closed braid of
three strands? (THOUGHT.md, section 3.) For each of the nine hyperbolic closings of up to eleven adds: build the closing as K2 does
(the bundle "b++" + w filled along the curve T T), build the closed braid of the same word w with L -> s1 and R -> s2^-1, take the
double cover of its complement in which every meridian is wrapped twice, fill each lifted meridian, and ask SnapPy whether the two
closed spaces are isometric. A second program's check, not a decisive script: it needs SnapPy. One computation. No data."""
import warnings; warnings.filterwarnings('ignore')
import sys, snappy
from math import gcd
RUNS = ['LLFLLFLLF', 'FFLFLFFLL', 'LFFLFFFFF', 'FFFFFFFFF', 'FFFLFLLLFLL', 'FFFLLFLLLFL', 'FFFFLLLFLLL', 'FFLLFLFLFLL', 'FFFFLFLFLFL']
def cover_word(run):
    w, flip = '', False
    for c in run.replace('F', 'LP') * 2:
        if c == 'P': flip = not flip
        else: w += 'R' if flip else 'L'
    return w
def long(M, p, q): N = M.copy(); N.dehn_fill((p, q), 0); return N.homology().betti_number() == 1
def slope_of_TT(M):
    tr = M.cusp_neighborhood().translations(0); l = next((p, q) for p in range(-9, 10) for q in range(-9, 10) if gcd(p, q) == 1 and long(M, p, q)); a, b = complex(tr[0]), complex(tr[1]); L = l[0]*a + l[1]*b
    return next((p, q) for p in range(-40, 41) for q in range(-40, 41) if gcd(p, q) == 1 and abs(p*l[1] - q*l[0]) == 1 and abs(((p*a + q*b)/L).real) < 1e-5)
def closing(run):
    M = snappy.Manifold('b++' + cover_word(run)); N = M.copy(); N.dehn_fill(slope_of_TT(M), 0); return N
def branched_double_cover(word, sR):
    E = snappy.Link(braid_closure=[1 if c == 'L' else sR * 2 for c in word]).exterior(); nc = E.num_cusps(); out = []
    for C in E.covers(2):
        if C.num_cusps() != nc: continue
        D = C.copy()
        for k in range(nc): D.dehn_fill((1, 0), k)
        out.append(D)
    return nc, out
def decide(D, N):
    for _ in range(6):
        try: return bool(D.is_isometric_to(N))
        except Exception: D.randomize(); N.randomize()
    return None
if __name__ == '__main__':
    yes = 0
    for run in RUNS:
        N = closing(run); w = cover_word(run); nc, covs = branched_double_cover(w, -1)
        res = [decide(D, N) for D in covs]; ok = any(r is True for r in res); yes += ok
        nc2, covs2 = branched_double_cover(w, +1); res2 = [decide(D, N) for D in covs2]
        print('%-12s word %-22s the closed braid has %d pieces; the closing is isometric to its branched double cover: %s; with R -> s2 in place of s2^-1 (a control): %s' % (run, w, nc, 'yes' if ok else 'not found', 'yes' if any(r is True for r in res2) else 'no'), flush=True)
    print('isometric on %d of %d' % (yes, len(RUNS)))
    sys.exit(0 if yes == len(RUNS) else 1)
