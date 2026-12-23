# Do the single waves (flow 0) stay at zero when the meridian's U(1) holonomy turns, or lift as x^2? (B2037's turn.py method.)
import os, sys, math, json, numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fluxmat2 import bundle
import fluxlib as FX
D = FX.D
def sig(args):
    f, i, x, lam = args; Rr, cut = bundle(f, i); p = np.exp(2j*math.pi*x)
    return f, i, x, lam, float(D.smallest({k: p*np.asarray(v, complex) for k, v in Rr.items()}, lam, cut, .74, 11, 36, 1)[0])
if __name__ == '__main__':
    jobs = []
    for f, i in (("2''", 15), ("2", 9)):
        for x in (0., .005, .01, .02, .04): jobs.append((f, i, x, 0.))
        for x in (.01, .02, .04):
            for lam in np.arange(.02, .62, .04): jobs.append((f, i, x, float(lam)))
    with Pool(3) as p: res = p.map(sig, jobs, chunksize=1)
    json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'turn_single.json'), 'w'))
    for f, i in (("2''", 15), ("2", 9)):
        print('== %s x level-4 no. %d' % (f, i))
        print('  at eigenvalue 0:', ' '.join('x=%.3f: %.1e' % (x, s) for ff, ii, x, lam, s in res if (ff, ii) == (f, i) and lam == 0.))
        for x in (.01, .02, .04):
            row = [(lam, s) for ff, ii, xx, lam, s in res if (ff, ii) == (f, i) and xx == x and lam > 0]
            m = min(row, key=lambda r: r[1]); print('  x=%.2f: smallest over the scan at lambda %.2f (%.1e); first values %s' % (x, m[0], m[1], ' '.join('%.2f:%.1e' % r for r in row[:5])))
