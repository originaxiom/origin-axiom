"""What four seats said of B2061's wall on one evening, checked by main with its own few lines. Exact.
1. The covering law (the builder, sm3): a run done r times at the phase r t counts what the run counts at t, t + 1/r, ..., for r odd and every turn b of the cube.
2. Leaving repeated runs out does not help (chat1, the builder): runs of thirteen moves in the class (3, 3, 3) that repeat nothing.
3. The three of the wall is the number of colours (chat1, the SM seat): with n colours one generation has the charges 1, -(n+1), n-1, 2n, -n for Q, u, d, e, L; L is -n times Q always, and e is n times d only for n = 3."""
import contextlib, io, runpy
from fractions import Fraction as Q
sg = lambda x: 0 if x % 1 in (0, Q(1, 2)) else 1 if x % 1 < Q(1, 2) else -1
S = lambda t, b: sg(t + b) + sg(t - b)
bad = n = 0
for r in (3, 5, 7, 9):
    for b in (Q(0), Q(1, 8), Q(1, 6), Q(1, 4)):
        for k in range(720):
            t = Q(k, 720) + Q(1, 100003); n += 1; bad += S(r * t, r * b) != sum(S(t + Q(j, r), b) for j in range(r))
print('1. the covering law: %d cases, %d exceptions' % (n, bad))
Y = {'Q': 1, 'u': -4, 'd': 2, 'e': 6, 'L': -3}; c = Q(1, 5)
print('   a whole generation, phase 1/5, on the threefold run:', {k: sg(3 * c * y) for k, y in Y.items()}, '; its three sheets:', [{k: sg(y * c + Q(j, 3)) for k, y in Y.items()} for j in range(3)])
with contextlib.redirect_stdout(io.StringIO()): ns = runpy.run_path('four_paths.py')
mult, GX, ID3, cls, solve3, A3 = (ns[k] for k in ('mult', 'GX', 'ID3', 'cls', 'solve3', 'A3'))
def expand(s): return ''.join(s.split())
for who, w in (('chat1', 'LP LP LP LLP LP LLP LLLLLP'), ('the builder', 'LLLLLP LP LP LP LLP LP LLP'), ('the builder', 'LLLLLP LLP LP LLP LP LP LP')):
    w = expand(w); M = ID3
    for x in w: M = mult(M, GX[x])
    rep = any(len(w) % d == 0 and w == w[:d] * (len(w) // d) for d in range(1, len(w))); k = tuple(int(v) for v in solve3(A3, cls(w))) if M == ID3 else None
    print('2. %-11s %s: adds %d, swaps %d, leaves the cube unturned: %s, class %s, repeats itself: %s' % (who, w, w.count('L'), w.count('P'), M == ID3, k, rep))
ok = [n for n in range(2, 200) if 2 * n == n * (n - 1)]
for n in (2, 3, 4, 5):                                             # the anomalies with n colours: SU(n)^3, SU(n)^2 Y, SU(2)^2 Y, Y^3, gravity
    q, u, d, e, l = 1, -(n + 1), n - 1, 2 * n, -n; A = (2 - 1 - 1, 2 * q + u + d, n * q + l, 2 * n * q**3 + n * u**3 + n * d**3 + e**3 + 2 * l**3, 2 * n * q + n * u + n * d + e + 2 * l); assert not any(A), (n, A)
print('3. one generation with n colours is free of anomalies with these charges (n = 2 to 5); L = -n Q for every n; e = n d for n in', ok)
