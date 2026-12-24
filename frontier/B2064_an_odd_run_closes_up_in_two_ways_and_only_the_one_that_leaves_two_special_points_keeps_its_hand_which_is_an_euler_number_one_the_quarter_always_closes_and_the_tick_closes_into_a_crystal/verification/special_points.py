"""Theorem 2 another way: the net hand of the closed space, added up at its two special points alone, against the open space's S/2 (B2053; one sign for all of them, which hand is called which, is a convention). No data.
Near a special point with an axis of order n the turn T acts on spin and state by the constant matrix  M = e(theta) sigma e^(-i pi sigma / 2n) x U  (sigma the reflection that turns the core round; seen in a frame that does not turn), and on the directions by a turn of pi / n in the disc and -1 along the core.
M to the 2n is 1 exactly when the state closes. The point counts (1/n) sum over odd m < 2n of tr(M^m) / |det(1 - dT^m)|, and both points count alike (l is +1 on spin and state together)."""
from fractions import Fraction as Q
import numpy as np
half = Q(1, 2); sg = lambda x: 0 if x % 1 in (0, half) else 1 if x % 1 < half else -1
S = lambda t, b: sg(t + b) + sg(t - b); SY = np.array([[0, -1j], [1j, 0]]); e = lambda x: np.exp(2j*np.pi*float(x))
def M(t, b, n): return np.kron(e(t) * SY @ (np.cos(np.pi/2/n)*np.eye(2) - 1j*np.sin(np.pi/2/n)*SY), np.diag([e(b), e(-b)]))
def count(t, b, n):
    m0, tot = M(t, b, n), 0
    for m in range(1, 2*n, 2): d = np.diag([1, 1, -1]).astype(float); a = m*np.pi/n; d[:2, :2] = [[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]]; tot += np.trace(np.linalg.matrix_power(m0, m)) / abs(np.linalg.det(np.eye(3) - d))
    return 2 * tot / n
cases = bad = 0; worst = 0; seen = {}
for name, b in (('none', Q(0)), ('a quarter', Q(1, 8)), ('a third', Q(1, 6)), ('a half', Q(1, 4))):
    for n in range(1, 25):
        for d in range(0, 96*n):
            t = Q(d, 96*n); closes = all((n*(2*t + 2*b*s)) % 1 == half for s in (1, -1))
            if not closes: continue
            assert np.allclose(np.linalg.matrix_power(M(t, b, n), 2*n), np.eye(4)); c = count(t, b, n); cases += 1; off = abs(c - S(t, b)/2); worst = max(worst, off); bad += off > 1e-9; seen.setdefault(name, set()).add(round(c.real))
print('closings (turn of the cube, axis to order 24, phase): %d; the special points give S/2, sign and all, in all but %d, the furthest off by %.0e; values met: %s' % (cases, bad, worst, {k: sorted(v) for k, v in seen.items()}))
print('at the quarter with the least axis, each point by itself:', {name: float(round((count(Q(1, 4), b, n) / 2).real, 12)) for name, b, n in (('none', Q(0), 1), ('a quarter', Q(1, 8), 2), ('a third', Q(1, 6), 3))})
