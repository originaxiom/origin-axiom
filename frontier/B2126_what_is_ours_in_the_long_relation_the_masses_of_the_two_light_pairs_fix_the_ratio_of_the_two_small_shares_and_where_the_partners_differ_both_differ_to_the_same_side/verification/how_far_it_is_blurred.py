"""How far can what goes round blur the two sentences? Letters and round numbers alone. X = strength over 4 pi at the size of the history; rho gets 1 + N X.
N on the five cases that are computed (rows 2409 to 2510): 12.5, 8.6, 3.5, 4.6, -3.4 with their errors."""
N = {'LFLFLFFF 01': (12.5, .2), 'LFLFFFF 11': (8.6, .3), 'LFLFFFF 01': (3.5, 1.2), 'LLFLFFFF 01': (4.6, 3.2), 'FFFFFL 11': (-3.4, 1.0)}
from math import pi
for a in (1/50, 1/25, 1/10):
    X = a / (4 * pi); lo, hi = min(n - e for n, e in N.values()) * X, max(n + e for n, e in N.values()) * X
    print('strength %.3f: the factor on rho lies between 1 %+.3f and 1 %+.3f over all five cases; for one history known to %.4f to %.4f' % (a, lo, hi, .2 * X, 3.2 * X))
print('the sign rule: an e-kind that is off from its d-kind by the part d (in squares) keeps its side if d is larger than that')
for d in (.05, .1, .3, 1., 3.):
    # ratio of shares t1/t2 = -(l1-m1)(l2-m1)/((l1-m2)(l2-m2)); far apart ~ (l1-m1) l2/(m2 (l2-m2)); move rho by 1 percent
    f = lambda r: ((1 + d) * r - 1) ; g = lambda r: (1 + d) * r / ((1 + d) * r - 1)
    print('both off by %4.2f: the ratio of the shares moves by %.1f percent if rho moves by 1; if the second alone is off by it, by %.1f' % (d, 100 * abs(f(1.01) * g(1.01) / (f(1) * g(1)) - 1), 100 * abs(g(1.01) / g(1) - 1)))
