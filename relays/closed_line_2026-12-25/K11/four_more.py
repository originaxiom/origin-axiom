"""K11, after its hostile reading: the four curved shapes of B2084's table that forced.py had not; their three numbers are main's, read from its page. And the least strength beside the greatest, which has no bound: det C(v) is of odd degree in a real v, so it is 0 somewhere. No data."""
import numpy as np
from forced import tensor, least, rows, sizes
R = np.random.default_rng(6)
print('the middle strength beside the greatest, the least over every value of the scalar')
for name, a, b, ang in (('LLFFLFFF', .0319, .1270, .404), ('LFLLFLLLF', .0815, .0848, .433), ('LFLFFFF', .0898, .0305, .5), ('LLLFLFFFF', .1029, .0379, .097)):
    T = tensor(a, b, -2*np.pi*ang); x, _ = least(T, False, 30, R); y, _ = least(T, True, 40, R); print('  %-10s real %.3f   complex %.3f   (the greatest at the most %.1f times the middle)' % (name, x, y, 1/min(x, y)))
zero = True
for name, a, b, ang in rows:
    T = tensor(a, b, -ang); d = lambda v: np.linalg.det(np.tensordot(v, T, 1)); u, w = R.normal(size=3), None
    while w is None or d(u)*d(w) > 0: w = R.normal(size=3)
    for _ in range(80): m = (u + w)/2; u, w = (m, w) if d(m)*d(u) > 0 else (u, m)
    s = sizes(T, u); zero &= s[2]/s[0] < 1e-6
print('on each of the twelve shapes a real v is found for which the least strength is nothing: %s' % zero)
