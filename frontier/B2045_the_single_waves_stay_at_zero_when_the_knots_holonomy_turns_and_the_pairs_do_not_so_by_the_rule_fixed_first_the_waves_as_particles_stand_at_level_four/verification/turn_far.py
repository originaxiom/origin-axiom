# How far does the single waves' protection go? smallest singular value at eigenvalue 0 for x up to 1/2, and the theta-of-x^2 singles at small x.
import os, sys, math, json, numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from turn_single import sig
if __name__ == '__main__':
    jobs = [(f, i, x, 0.) for f, i in (("2''", 15), ("2", 9)) for x in (-.04, .1, .2, .3, .4, .5)]
    jobs += [(f, i, x, 0.) for f, i in (("2''", 2), ("2'", 3)) for x in (0., .005, .01, .02, .04, -.04, .1, .25, .5)]
    jobs += [(f, i, x, lam) for f, i in (("2''", 2), ("2'", 3)) for x in (.02,) for lam in (.02, .06)]
    with Pool(3) as p: res = p.map(sig, jobs, chunksize=1)
    json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'turn_far.json'), 'w'))
    for f, i in (("2''", 15), ("2", 9), ("2''", 2), ("2'", 3)):
        print('%s x %d at eigenvalue 0: ' % (f, i) + ' '.join('x=%+.3f: %.1e' % (x, s) for ff, ii, x, lam, s in sorted(res, key=lambda r: r[2]) if (ff, ii) == (f, i) and lam == 0.))
        sc = [(lam, s) for ff, ii, x, lam, s in res if (ff, ii) == (f, i) and lam > 0]
        if sc: print('   scan at x = 0.02: ' + ' '.join('lambda %.2f: %.1e' % r for r in sc))
