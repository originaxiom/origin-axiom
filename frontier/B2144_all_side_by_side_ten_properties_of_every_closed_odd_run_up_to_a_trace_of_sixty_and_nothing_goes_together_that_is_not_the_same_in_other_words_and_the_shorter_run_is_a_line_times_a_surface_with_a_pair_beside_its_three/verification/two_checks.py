import json, itertools, math
import numpy as np
# 1. a cube root and reading backwards: is the coincidence arithmetic by threes?  A run that reads the same backwards is a symmetric table, up to turning round.
A = [(a, b, c, d) for a, b, c, d in itertools.product(range(3), repeat=4) if (a * d - b * c) % 3 == 2]; S = [m for m in A if m[1] == m[2]]
f = lambda L: (sum((m[0] + m[3]) % 3 == 0 for m in L), len(L)); print('tables by threes that turn over: trace nothing', f(A), '; symmetric ones', f(S))
for T in (60,):
    D = json.load(open('table_%d.json' % T)); b = [d for d in D if d['back']]; o = [d for d in D if not d['back']]; print('  to a trace of', T, ': back', sum(d['cube'] for d in b), 'of', len(b), '(a third is %.1f)' % (len(b) / 3), '| not back', sum(d['cube'] for d in o), 'of', len(o))
# 2. the cost of closing: how much is the books' first term; and is what is left the books' second number of the OPEN shape?
D = json.load(open('table_60.json')); C = [d for d in D if d['closed'] > 0]; cost = np.array([d['open'] - d['closed'] for d in C]); book = np.array([math.pi**2 * d['end'] / d['way']**2 / 2 for d in C])
print('cost against the first term: share of the spread', 1 - ((cost - book)**2).sum() / ((cost - cost.mean())**2).sum(), '; largest miss', np.abs(cost / book - 1).max())
print('runs that lose all their curving when closed:', sum(d['closed'] == 0 for d in D), 'of', len(D))
