# the family waves' coefficients at rational frequencies m = 2 kappa (kappa real), per part, normalised by agy-002's half-angle phase
import os, glob, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for _b in ('B2035', 'B2038', 'B2041', 'B2045'):
    sys.path.insert(0, glob.glob(os.path.normpath(os.path.join(HERE, '..', '..', _b + '_*', 'verification')))[0])
sys.path.insert(0, HERE)
import json, cmath, math, sys
from fractions import Fraction as F
pass
from sw_test import load
def rational_rows(f, w=None):
    D = load(f, w); out = {}
    for j, Dj in D.items():
        for (a, b), (c, e) in Dj.items():
            if b != 0: continue                      # m = a + b w rational iff b = 0
            m = a; ph = cmath.exp(0.5j * (0 if m > 0 else math.pi))   # exp(i arg(kappa)/2)
            out.setdefault(j, []).append((m, c * ph, e))
    return {j: sorted(v, key=lambda r: (abs(r[0]), r[0])) for j, v in out.items()}
if __name__ == '__main__':
    for f, w in (('level4_digits_2pp_15.json', None), ('level4_digits2_3_13.json', 0)):
        R = rational_rows(f, w); print('==', f, w)
        for j, v in sorted(R.items()):
            ref = v[0][1]
            print('  part %d (%d rational m):' % (j, len(v)), ' '.join('%d:%+.3f%+.3fi' % (m, (c/ref).real, (c/ref).imag) for m, c, e in v[:16]))
