"""The same from four starts that have nothing in common.   python3 starts.py [m]"""
import sys
import numpy as np
import sizes as z
def four(m):
    i = np.arange(1 << (m + 1)); a, b, c = [(i >> (m - k)) & 1 for k in range(3)]; rng = np.random.default_rng(7)
    return {'the number of letters': np.ones(len(i)), 'l three times as dear as r': np.where(a == 0, 3., 1.), 'the exchanges alone, runs nearly for nothing': np.where(a != b, 1., .05), 'thrown at random on three letters': rng.uniform(.2, 3, 8)[4*a + 2*b + c]}
if __name__ == '__main__':
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 8; E = []
    for name, f in four(m).items(): H = z.find(m, f, 55); E.append(H[-1]); print('%-45s from %s to %s' % (name, ' '.join('%.3f' % v for v in H[0]), ' '.join('%.6f' % v for v in H[-1])), flush=True)
    E = np.array(E); print('the ends differ by less than 1e-8:', bool((E.max(axis=0) - E.min(axis=0)).max() < 1e-8))
