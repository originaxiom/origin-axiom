"""A thought of main's, 2026-12-25 (P-912), read by nobody yet. A history whose trace has an odd factor m keeps phases of order m on its records; the half-turn h turns them round. So read up to h the versions are 1+, 1-, and for each pair {z, 1/z} one version of two dimensions
in which h exchanges the two. How many copies of a state with the sign s under h (fields: S = h's own on the five, nothing along T) stand in each? The two special points are T' and e T', e = (b a) h (B2074); a version rho gives
half of tr rho(T') + s tr rho(e T'). Checked with matrices for the runs of trace 3 and 6, any axis: the sum over the odd powers of T is the same since T acts by 1 on a version it keeps. No data."""
import cmath, itertools
from collections import Counter
def H(word):
    M = [[1, 0], [0, 1]]
    for x in word: N = {'L': [[1, 1], [0, 1]], 'P': [[0, 1], [1, 0]]}[x]; M = [[sum(M[i][k]*N[k][j] for k in (0, 1)) for j in (0, 1)] for i in (0, 1)]
    return M
for word in ('LLLP', 'LLLLLLP', 'LLPLPLP', 'LLLPLLLPLLLP'):
    M = H(word); t = M[0][0] + M[1][1]; m = t
    while m % 2 == 0: m //= 2
    keep = [(x, y) for x in range(m) for y in range(m) if ((M[0][0]*x + M[1][0]*y - x) % m, (M[0][1]*x + M[1][1]*y - y) % m) == (0, 0)]        # phases x/m, y/m of a, b that the run leaves
    pairs = {frozenset(((x, y), ((-x) % m, (-y) % m))) for x, y in keep}; res = Counter()
    for s in (1, -1):
        for eps in (1, -1): res['1' + '+-'[eps < 0], s] = (1 + s*eps)/2
        for p in pairs:
            if len(p) == 2:                                                             # rho(T') = 1; rho(ba) = diag(z, 1/z), rho(h) = the exchange: tr rho(e T') = 0
                (x, y), _ = tuple(p); z = cmath.exp(2j*cmath.pi*(x + y)/m); tr = sum(row[i] for i, row in enumerate([[0, z], [1/z, 0]])); res['pair', s] += (2 + s*tr.real)/2
    print('%-13s trace %2d, odd part %2d: phases kept %2d, pairs %d; copies of a state even / odd under h: version 1+ %d / %d, 1- %d / %d, all the pairs %d / %d' % (word, t, m, len(keep), sum(len(p) == 2 for p in pairs), res['1+', 1], res['1+', -1], res['1-', 1], res['1-', -1], res['pair', 1], res['pair', -1]))
