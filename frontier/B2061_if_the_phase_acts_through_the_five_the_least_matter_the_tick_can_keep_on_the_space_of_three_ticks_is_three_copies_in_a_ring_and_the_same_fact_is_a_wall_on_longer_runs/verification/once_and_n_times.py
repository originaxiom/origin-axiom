"""One fact behind sections 3 and 5: a phase that is whole once is never whole three times over. And whether that is special to three; and what happens if every move, and not the tick alone, is to keep the matter. Exact."""
import itertools, runpy, io, contextlib
from fractions import Fraction as Q
with contextlib.redirect_stdout(io.StringIO()): ns = runpy.run_path('least_copies.py')
Y = (1, -4, 2, 6, -3); h = lambda t: 0 if t % 1 in (0, Q(1, 2)) else 1 if t % 1 < Q(1, 2) else -1
whole = lambda t: abs(sum(h(t * y) for y in Y)) == 5
br = sorted({Q(k, 2 * abs(y)) for y in Y for k in range(2 * abs(y))} | {Q(1)}); W = [(a, b) for a, b in zip(br, br[1:]) if whole((a + b) / 2)]
J = []                                                           # neighbouring cells joined where the wall between them is whole too
for a, b in W: J = J[:-1] + [(J[-1][0], b)] if J and J[-1][1] == a and whole(a) else J + [(a, b)]
W = J; assert W == [(Q(1, 6), Q(1, 4)), (Q(3, 4), Q(5, 6))], W    # B2056's range and its mirror image, open intervals
for n in range(2, 13):
    I = [(max(a, (c + j) / n), min(b, (d + j) / n)) for a, b in W for c, d in W for j in range(n)]; I = [(a, b) for a, b in I if a < b]
    print('whole once and whole %2d times over: %-46s with a fifth of a turn: %s' % (n, 'never' if not I else 'yes, first between %s and %s' % min(I), 'yes' if whole(Q(n, 5)) else 'no'))
# every move keeps the matter: then the rotation that turns the tick's own diagonal round keeps it too, and the content there is its own opposite
orbits, net, D, turn, tick = ns['orbits'], ns['net'], ns['D'], ns['turn'], ns['tick']; B = ns['B']; sgn = ns['sgn']
def moved(c, R):                                                  # the copy carried along by a rotation R (a signed permutation): values at R d are the old ones at d
    k, e = c; k2 = tuple(sum(R[r][s] * k[s] for s in range(3)) % 5 for r in range(3)); inv = lambda b: tuple(sum(R[s][r] * b[s] for s in range(3)) for r in range(3)); return k2, tuple(0 if sgn(e, inv(b)) == 1 else 1 for b in B)
rot = [R for p in itertools.permutations(range(3)) for s in itertools.product((1, -1), repeat=3) for R in [tuple(tuple(s[r] if p[r] == c else 0 for c in range(3)) for r in range(3))]
       if sum(R[0][a] * (R[1][b] * R[2][c] - R[1][c] * R[2][b]) for a, b, c in ((0, 1, 2), (1, 2, 0), (2, 0, 1))) == 1]; assert len(rot) == 24
seen = set(); most = 0; n = 0
for k in itertools.product(range(5), repeat=3):
    for e in itertools.product((0, 1), repeat=3):
        if (k, e) in seen: continue
        o = {moved((k, e), R) for R in rot}; seen |= o; n += 1; most = max(most, abs(net(o, D)[0]), abs(net(o, D)[1]))
print('collections kept by all 24 rotations: %d orbits; the most that stands, net, on the tick\'s own run: %d' % (n, most))
