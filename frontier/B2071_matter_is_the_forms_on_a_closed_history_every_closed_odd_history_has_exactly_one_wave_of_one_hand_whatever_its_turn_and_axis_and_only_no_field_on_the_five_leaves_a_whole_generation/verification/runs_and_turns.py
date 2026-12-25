"""The versions of the undisturbed state (P-911): a -> x i, b -> y j, with x and y phases; a sign on x or y changes nothing (state x sign = state). How many does an odd run keep, and how many have a hand? Exact counting over all odd runs to a size. No data.
The run H keeps a version if H(x, y) = (x, y) up to signs. If no sign is needed T acts as on the undisturbed state; if one is, T is multiplied by a unit quaternion.
The hand is B2063's rule at the quarter: with b = half the turn of the cube that T gives, there is one for b = 0, 1/8, 1/6 and none for b = 1/4 (T times a half-turn)."""
import itertools, sys
from fractions import Fraction as Q
one, i, j, k = (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)
def mul(p, q): a, b, c, d = p; e, f, g, h = q; return (a*e - b*f - c*g - d*h, a*f + b*e + c*h - d*g, a*g - b*h + c*e + d*f, a*h + b*g - c*f + d*e)
neg = lambda q: tuple(-x for x in q); inv = lambda q: (q[0], -q[1], -q[2], -q[3]); norm = lambda q: sum(x*x for x in q)
UNITS = [q for q in itertools.product((-1, 0, 1), repeat=4) if norm(q) in (1, 2, 4)]                       # up to a length: the 48 turns of the cube
def run_on(run, a, b):
    for m in run: a, b = (a, mul(b, a)) if m == 'L' else (b, a)
    return a, b
def turn(run, sx=1, sy=1):                                                                                 # the quaternion T with T a T^-1 = H(a), T b T^-1 = H(b), signs sx, sy laid over; its class by |real part|^2 / length
    A, B = run_on(run, i, j); A = A if sx > 0 else neg(A); B = B if sy > 0 else neg(B)
    T = next(q for q in UNITS if mul(q, i) == mul(A, q) and mul(q, j) == mul(B, q)); return {4: 'none', 2: 'a quarter', 1: 'a third', 0: 'a half'}[4*T[0]**2 // norm(T)]
def exponents(run):
    ea, eb = (1, 0), (0, 1)
    for m in run: ea, eb = (ea, (eb[0] + ea[0], eb[1] + ea[1])) if m == 'L' else (eb, ea)
    return ea, eb
def lifts(run):
    ea, eb = exponents(run); t = ea[0] + eb[1]; N = 4*abs(t); got = {}
    for x, y in itertools.product(range(N // 2), repeat=2):                                                # x/N, y/N in [0, 1/2): one for each class up to signs
        s = [(ea[0]*x + ea[1]*y - x) % N, (eb[0]*x + eb[1]*y - y) % N]
        if all(v in (0, N // 2) for v in s): got[(Q(x, N), Q(y, N))] = turn(run, -1 if s[0] else 1, -1 if s[1] else 1)
    return t, got
def odd(n):
    while n % 2 == 0: n //= 2
    return n
def runs(size):
    seen = set()
    for n in range(1, size + 1):
        for bits in itertools.product((0, 1), repeat=n):
            c = min(bits[x:] + bits[:x] for x in range(n))
            if sum(bits) % 2 and (n, c) not in seen: seen.add((n, c)); yield ''.join('L' + 'P'*x for x in bits)
def table(size):
    out = []
    for r in runs(size): t, got = lifts(r); out.append({'run': r, 't': t, 'turn': turn(r), 'kept': len(got), 'hand': sum(v != 'a half' for v in got.values()), 'plain': sum(1 for (x, y), v in got.items() if v == turn(r)), 'level': odd(t*t + 4), 'adds': r.count('L')})
    return out
if __name__ == '__main__':
    T = table(int(sys.argv[1]) if len(sys.argv) > 1 else 8); print('odd runs to 8 adds, one for each class:', len(T)); rule = lambda r: r['t'] if r['t'] % 2 else r['t']//2 if r['adds'] % 2 == 0 else r['t']//4
    print('kept = the trace, exceptions:', [r for r in T if r['kept'] != r['t']]); print('with a hand = t for t odd, t/2 for an even number of adds, t/4 for an odd number and t even, exceptions:', [r for r in T if r['hand'] != rule(r)]); print('where the undisturbed state itself has a hand that is the odd part of the trace, exceptions:', [r for r in T if r['turn'] != 'a half' and r['hand'] != odd(r['t'])])
    print('%-13s %5s  %-10s %5s %12s %10s' % ('run', 'trace', 'cube', 'kept', 'with a hand', 'own level'))
    for r in sorted(T, key=lambda r: (r['t'], r['adds']))[:18]: print('%-13s %5d  %-10s %5d %12d %10d' % (r['run'], r['t'], r['turn'], r['kept'], r['hand'], r['level']))
