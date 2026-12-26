"""M12: the tick alone, whose words are nothing (psi psi(x) = x leaves no word of a and b); and the one whole number that the ladder has beside its counts, the number of words' classes, t t. No data."""
import numpy as np
from ladder import ladder, moves, runs, after, small
p = 1000003; I = np.eye(4, dtype=np.int64); x = ladder(moves('F'), I, I, np.diag([1, -1, -1, -1]), p)
print('the tick, four numbers with T as 1, -1, -1, -1: goes with the ladder %s, stands %s, net %d, by the formula %d' % (x[0], x[1], x[2], small(x[3], p)))
ok = x[0] and x[2] == -2
for w in runs(8):
    if w.count('F') % 2 == 0: continue
    q = 10**9 + 7; one = np.array([[1]]); J, J2 = after(moves(w), one, one, q)[2], after(moves(w)*2, one, one, q)[2]; t = small(int(J[0, 0] + J[1, 1]) % q, q); D = (J2 - np.eye(2, dtype=np.int64)); det = small((int(D[0, 0])*int(D[1, 1]) - int(D[0, 1])*int(D[1, 0])) % q, q); ok &= abs(det) == t*t
print('on every odd run of up to eight letters the rules leave t t classes of words, t the trace: %s' % ok)
