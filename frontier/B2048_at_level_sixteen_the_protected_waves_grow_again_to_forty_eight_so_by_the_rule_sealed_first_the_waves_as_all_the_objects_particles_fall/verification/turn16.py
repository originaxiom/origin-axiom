# B2048, step 2: the turn on the ten bundles of rank 10 by the RECORD'S solver (B2035's dirac.smallest; B2045's settings:
# height 0.74, 11 x 36 points, cut 11 at rank 10), at x = 0, +-0.02, +-0.04. Reads bundles16.npz (check16.py); writes
# turn16.json. No module of the builder's is imported.
import os, sys, glob, json, math, time, numpy as np
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, glob.glob(os.path.normpath(os.path.join(HERE, '..', '..', 'B2035_*', 'verification')))[0]); sys.dont_write_bytecode = True
import dirac as D
B = np.load(os.path.join(HERE, 'bundles16.npz'))
def job(args):
    key, x = args; ab = B[key]; p = np.exp(2j * math.pi * x); t = time.time()
    s = D.smallest({'a': p * ab[0], 'b': p * ab[1]}, 0., 11., .74, 11, 36, 2)
    return dict(bundle=key, rank=len(ab[0]), x=x, s=[float(v) for v in s[:2]], seconds=round(time.time() - t, 1))
if __name__ == '__main__':
    jobs = [(k, x) for k in sorted(B.files) for x in (0., .02, -.02, .04, -.04)]
    with Pool(3) as pool: rows = pool.map(job, jobs)
    rows.sort(key=lambda r: (r['bundle'], r['x']))
    json.dump(rows, open(os.path.join(HERE, 'turn16.json'), 'w'), indent=1)
    worst = max(max(r['s'][0] for r in rows if r['bundle'] == k) for k in B.files)
    print('solves', len(rows), '| the largest value at eigenvalue 0 over every bundle and turn: %.1e' % worst)
