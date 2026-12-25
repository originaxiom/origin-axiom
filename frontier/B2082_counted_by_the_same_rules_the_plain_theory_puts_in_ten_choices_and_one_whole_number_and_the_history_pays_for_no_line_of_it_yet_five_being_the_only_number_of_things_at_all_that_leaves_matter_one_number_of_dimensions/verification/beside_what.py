"""B2082: for every number N of things, in which numbers D of further dimensions is matter of N things, all of one hand, free of anomalies, with SU(N) gauged and nothing else
there; the same for Spin(2N) and one of its spinors; which signs can run along a history in four; and the Standard Model's own table.  Fractions only.
The sum of (hand) e^(t charge) over the states is a half of two products (B2075); a part of it that is not 0 at one point is not 0; that the others vanish for every charge is the
page's proof, tried here at several points.     python3 beside_what.py [--control]        (--control gives one state the other hand and exits 1)"""
import sys
from fractions import Fraction as Q
from math import factorial
def points(n, free=False):
    """whole-number charges, five sets; with the sum 0 unless free"""
    out = []
    for b in range(1, 6): p = [(3*a*a + b*a + 1) % 17 - 8 for a in range(n if free else n - 1)]; out.append(p if free else p + [-sum(p)])
    return out
def times(a, b, top): return [sum(a[i]*b[k - i] for i in range(k + 1)) for k in range(top + 1)]
def e(x, top): return [Q(x)**k/factorial(k) for k in range(top + 1)]
def parts(x, top, minus=(), spin=False):
    """the parts of degree 0 ... top of the sum over the even sets of things; `minus`: the places with the sign -1 along the history; `spin`: Spin(2N), the charges halved and no condition on their sum"""
    out = [Q(0)]*(top + 1)
    for s in (1, -1):
        p = [Q(1)] + [Q(0)]*top
        for i, c in enumerate(x):
            z = s*(-1 if i in minus else 1)
            f = [u + z*v for u, v in zip(e(Q(c, 2), top), e(-Q(c, 2), top))] if spin else [(1 if k == 0 else 0) + z*v for k, v in enumerate(e(c, top))]
            p = times(p, f, top)
        out = [a + b/2 for a, b in zip(out, p)]
    return out
def free(n, D, minus=(), spin=False, flip=False):
    """no part of degree D/2 + 1, D/2 - 1, ... is left (gravity's factor has every even degree, B2075)"""
    m = D//2 + 1
    for x in points(n, spin):
        p = parts(x, m, minus, spin)
        if flip: p = [a - 2*b for a, b in zip(p, e(x[0] + x[1], m))]          # the control
        if any(p[k] for k in range(m, -1, -2)): return False
    return True
def fits(n, top, **k): return [D for D in range(2, top + 1, 2) if free(n, D, **k)]
def told(n, top):
    """Theorem 1, as the page has it: for SU(n)"""
    return [D for D in range(4, top + 1, 4) if n % 2 == 0 or n == 1 or D <= 2*n - 6]
def told_spin(n, top): return [D for D in range(4, top + 1, 4) if n % 2 == 0 or D <= 2*n - 6]
SM = {'Q': (6, 1), 'u': (3, -4), 'd': (3, 2), 'L': (2, -3), 'e': (1, 6)}         # states, charge times six, all taken left-handed
def table(m): return sum(n*y**m for n, y in SM.values())
LEAST = [(3, 2, 0), (-3, 1, 1), (-3, 1, -1), (1, 2, 0)]                           # sm3's: colour, weak, charge; fourteen states that feel all three forces
def sick(S):
    col = lambda c: {3: 1, -3: -1, 1: 0}[c]
    return [sum(col(c)*w for c, w, y in S), sum(w*y for c, w, y in S if abs(c) == 3), sum(abs(c)*y for c, w, y in S if w == 2), sum(abs(c)*w*y for c, w, y in S), sum(abs(c)*w*y**3 for c, w, y in S),
            sum(abs(c) for c, w, y in S if w == 2) % 2]
if __name__ == '__main__':
    control = '--control' in sys.argv; ok = []
    print('matter of N things, one hand, SU(N) gauged, nothing else there: the numbers of further dimensions up to 24')
    for n in range(1, 14): got = fits(n, 24, flip=control and n == 5); ok.append(got == told(n, 24)); print('  N = %2d: %s%s' % (n, got or 'none', '   <- exactly one' if len(got) == 1 else ''))
    print('one spinor of Spin(2N), gauged')
    for n in range(1, 12): got = fits(n, 20, spin=True); ok.append(got == told_spin(n, 20)); print('  2N = %2d: %s%s' % (2*n, got or 'none', '   <- exactly one' if len(got) == 1 else ''))
    print('four further dimensions, a closed odd history with no axis: how many of the things may turn their sign along it')
    for n in range(2, 14): got = [k for k in range(0, n + 1, 2) if free(n, 4, minus=tuple(range(k)))]; ok.append(got == [k for k in range(0, n + 1, 2) if n % 2 == 0 or k <= n - 5]); print('  N = %2d: %s%s' % (n, got or 'none', '   <- exactly one, and it is no field' if got == [0] else ''))
    odd = {m: table(m) for m in range(1, 14, 2)}; ok += [odd[1] == odd[3] == 0, all(odd[m] > 0 for m in range(5, 14, 2)), all(table(m) > 0 for m in range(0, 14, 2)), all(6**m > 3*4**m + 2*3**m for m in range(5, 14))]
    print('the Standard Model\'s own table, sum of (states) (6 Y)^m for odd m:', odd, '-> four further dimensions and no other number')
    ok.append(not any(sick(LEAST)) and sum(abs(c)*w for c, w, y in LEAST) == 14); print('sm3\'s fourteen states that feel all three forces: what is left of each anomaly', sick(LEAST))
    print('all as the page says' if all(ok) else 'NOT as the page says'); sys.exit(0 if all(ok) else 1)
