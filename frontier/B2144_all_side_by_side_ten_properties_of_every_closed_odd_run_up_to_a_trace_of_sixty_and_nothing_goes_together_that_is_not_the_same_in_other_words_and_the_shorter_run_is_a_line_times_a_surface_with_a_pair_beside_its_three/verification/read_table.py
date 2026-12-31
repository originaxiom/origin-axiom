import json, itertools, math, sys
import numpy as np
from math import comb
T = sys.argv[1] if len(sys.argv) > 1 else '60'; D = json.load(open('table_%s.json' % T)); print(len(D), 'odd runs to a trace of', T, ';', sum(d['closed'] > 0 for d in D), 'evenly curved when closed')
B = {'ring': lambda d: d['signs'] == 'ring', 'each sign kept': lambda d: d['signs'] == 'each kept', 'cube root': lambda d: d['cube'], 'back': lambda d: d['back'], 'repeated': lambda d: d['times'] > 1, 'curved': lambda d: d['closed'] > 0, 'plain field': lambda d: d['plain_field']}
n = len(D)
def tail(k, K, m): p = [comb(K, i) * comb(n - K, m - i) / comb(n, m) if 0 <= m - i <= n - K else 0 for i in range(min(K, m) + 1)]; return min(sum(p[:k + 1]), sum(p[k:]))
pairs = list(itertools.combinations(B, 2)); print('A. pairs of two-valued properties:', len(pairs), '; << is rarer than one in a hundred times that')
for a, b in pairs:
    x = [B[a](d) for d in D]; y = [B[b](d) for d in D]; K, m, k = sum(x), sum(y), sum(i and j for i, j in zip(x, y)); print('  %-14s %-14s %3d %3d both %3d, by chance %5.1f  p %.0e %s%s' % (a, b, K, m, k, K * m / n, tail(k, K, m), '<<' if tail(k, K, m) < .01 / len(pairs) else '', ' no exception' if k in (0, min(K, m)) else ''))
print('B. where do three ticks and 3,3,3 stand, of all', n, '(0 least, 1 greatest):')
num = {'open size per add': lambda d: d['open'] / d['adds'], 'open size per exchange': lambda d: d['open'] / d['exchanges'], 'way per exchange': lambda d: d['way'] / d['exchanges'] if d.get('way') else np.nan, 'meets itself for its length': lambda d: d['itself'] / d['ring_length']**2, 'meets the company for its length': lambda d: d['company'] / d['ring_length']}
for nm, f in num.items(): v = np.array([f(d) for d in D]); g = v[~np.isnan(v)]; print('   %-34s' % nm, {str(r): round(float((g < f(d) - 1e-9).mean()), 3) for r in ([1], [1, 1, 1], [3, 3, 3]) for d in D if d['run'] == r and not np.isnan(f(d))})
C = [d for d in D if d['closed'] > 0]; way = np.array([d['way'] for d in C]); end = np.array([d['end'] for d in C]); cost = np.array([d['open'] - d['closed'] for d in C]); book = math.pi**2 * end / way**2 / 2; r = cost / book
print('C. cost of closing over the books\' first term:', len(C), 'runs, from', r.min().round(4), 'to', r.max().round(4))
for nm, s in (('the way alone', way), ('way for the size of the end', way / np.sqrt(end))):
    u = 1 / s**2; A = np.column_stack([np.ones_like(u), u, u**2, u**3]); c, *_ = np.linalg.lstsq(A, r, rcond=None); left = r - A @ c; o = np.argsort(-np.abs(left))[:5]; print('   a smooth function of', nm, 'leaves at most %.4f, of a spread of %.4f; it says %.4f of the spread' % (np.abs(left).max(), np.ptp(r), 1 - left.var() / r.var())); print('      most left over:', [(C[i]['run'], round(float(left[i]), 4)) for i in o], '| 3,3,3:', [round(float(left[i]), 4) for i, d in enumerate(C) if d['run'] == [3, 3, 3]])
