# Run from this folder: python3 turn_m141.py (reads reps.npz beside it; about an hour on three cores at rank 20). It
# streams to turn_m141.jsonl (not tracked) and collects the rows into turn_m141.json, the committed output;
# python3 turn_m141.py --collect does the collecting alone.
# Main's check of M141, step 2: the turn test on the deciding level-8 bundles by the RECORD'S solver (B2035's
# dirac.smallest, B2037's turn.py method, the settings of B2045's turn test), on matrices built and checked in step 1.
# No module of the builder's is imported here.
import sys, glob, json, math, time, numpy as np
from multiprocessing import Pool
import os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, glob.glob(os.path.join(HERE, '..', '..', 'B2035_*', 'verification'))[0]); sys.dont_write_bytecode = True
import dirac as D
REPS = np.load(os.path.join(HERE, 'reps.npz'))
OUT = os.path.join(HERE, 'turn_m141.jsonl')
CUT = {1: 16., 2: 15., 3: 14., 4: 13., 5: 13., 6: 12.}
def job(args):
    key, x = args; ab = REPS[key]; p = np.exp(2j * math.pi * x); d = len(ab[0]); t = time.time()
    s = D.smallest({'a': p * ab[0], 'b': p * ab[1]}, 0., CUT.get(d, 11.), .74, 11, 36, 2)
    return dict(bundle=key, rank=d, x=x, s=[float(v) for v in s[:2]], seconds=round(time.time() - t, 1))
def collect():
    rows = [json.loads(l) for l in open(OUT)]
    rows.sort(key=lambda r: (r['rank'], r['bundle'], r['x']))
    json.dump(rows, open(OUT.replace('.jsonl', '.json'), 'w'), indent=1)
    return len(rows)
if __name__ == '__main__' and '--collect' in sys.argv:
    print('collected', collect(), 'rows into turn_m141.json'); sys.exit(0)
if __name__ == '__main__':
    keys = sorted(REPS.files, key=lambda k: len(REPS[k][0]))
    jobs = [(k, x) for k in keys for x in (0., .02, -.02, .04, -.04)]
    with Pool(3) as pool, open(OUT, 'w') as fh:
        for r in pool.imap_unordered(job, jobs):
            fh.write(json.dumps(r) + '\n'); fh.flush()
    print('done', len(jobs)); print('collected', collect(), 'rows into turn_m141.json')
