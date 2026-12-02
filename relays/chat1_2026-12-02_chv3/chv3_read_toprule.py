"""CH-V3: a reading of post hoc 1's committed output (chv3_posthoc_layers_out.json), not a new computation.

Written after seeing, at the first ray point only, that the puncture weight fixes the top layer's dimension. This
checks that rule at every sampled fibre point (ray and curve) for odd N:
- (0,0,0): H^2 = e(m/N) gives a top layer of dimension m (m = 0: the representation stays irreducible);
- (2,2,2): H^2 = -e(2t/N) gives a top layer of dimension t (t = 0: irreducible).
"""
import json
import sys

d = json.load(open(sys.argv[1]))
for res in d['prime0']:
    N = res['N']
    if N % 2 == 0:
        continue
    inv2 = pow(2, -1, N)
    bad, tot = {'000': 0, '222': 0}, {'000': 0, '222': 0}
    for r in res['layers']:
        if r['where'] != 'top':
            continue
        m, D = r['m']
        P = r['P']
        tot[P] += 1
        if P == '000':
            pred = m * (N // D) if N % D == 0 else None
        else:
            j = ((m * 2 * N // D - N) // 2) % N
            pred = (j * inv2) % N
        bad[P] += pred != r['d']
    print('N=%d: rule failures %s of top layers %s' % (N, bad, tot))
