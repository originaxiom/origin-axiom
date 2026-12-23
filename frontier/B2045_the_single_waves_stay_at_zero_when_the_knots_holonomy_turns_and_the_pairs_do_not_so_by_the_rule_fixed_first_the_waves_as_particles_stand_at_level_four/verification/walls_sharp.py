# The sharp test of the wall mechanism: sample just inside and just outside each single's predicted walls.
import os, sys, json, numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from turn_single import sig
W = {("2''", 15): (0.25, -1/12), ("2", 9): (1/6, -1/6), ("2''", 2): (0.25, -1/12), ("2'", 3): (1/12, -0.25)}
if __name__ == '__main__':
    jobs = []
    for (f, i), (up, dn) in W.items():
        for x in (up - .01, up + .01, dn + .01, dn - .01): jobs.append((f, i, round(x, 6), 0.))
    with Pool(2) as p: res = p.map(sig, jobs, chunksize=1)
    json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'walls_sharp.json'), 'w'))
    for (f, i), (up, dn) in W.items():
        r = {x: s for ff, ii, x, lam, s in res if (ff, ii) == (f, i)}
        print('%-3s x %2d | wall %+.4f: inside %.1e, outside %.1e | wall %+.4f: inside %.1e, outside %.1e' % (
            f, i, up, r[round(up - .01, 6)], r[round(up + .01, 6)], dn, r[round(dn + .01, 6)], r[round(dn - .01, 6)]))
