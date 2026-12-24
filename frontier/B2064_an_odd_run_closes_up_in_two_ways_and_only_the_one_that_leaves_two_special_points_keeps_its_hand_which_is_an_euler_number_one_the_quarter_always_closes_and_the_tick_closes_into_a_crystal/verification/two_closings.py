"""How the open end of a closed run with an odd number of swaps closes, and which states go on over it (P-902). Exact; no data.
The end is a Klein bottle, T l T^-1 = l^-1. On its two-sided cover, a torus with the curves a = T T and l, T keeps a and turns l over. A closing is a disc's worth of space, with an axis of order n (n = 1: none), put in along a curve that T keeps up to its sense: a or l.
A field that is smooth over a disc is, seen in the flat frame of the end, multiplied by -1 round its edge; with an axis of order n that is asked of the n-th power.
Spin and state together go round   l as (-1)(-1) = +1;   T T as X X = e(2 theta) U U, U having the angles +-b (Pin+: the reflection's own square is +1)."""
from fractions import Fraction as Q
half = Q(1, 2); sg = lambda x: 0 if x % 1 in (0, half) else 1 if x % 1 < half else -1
S = lambda t, b: sg(t + b) + sg(t - b)
TURN = [('none', Q(0)), ('a quarter', Q(1, 8)), ('a third', Q(1, 6)), ('a half', Q(1, 4))]; Y = {'Q': 1, 'u': -4, 'd': 2, 'e': 6, 'L': -3}
def closes(t, b, n): return all((n * (2*t + 2*b*s)) % 1 == half for s in (1, -1))
print('along l: the n-th power is +1 for every n, never -1: no closing keeps the state')
for t0 in (Q(1, 4), Q(3, 4)):
    for name, b in TURN: print('phase %s, the cube turned by %-9s: S = %+d, axes that close along T T: %s' % (t0, name, S(t0, b), [n for n in range(1, 30) if closes(t0, b, n)][:4] or 'none'))
# a phase that acts by hypercharge: every cell of the circle, exactly
for name, b in TURN:
    walls = sorted({((s*b + Q(k, 2)) / y) % 1 for y in Y.values() for s in (1, -1) for k in range(2 * abs(y))}); cells = [((x + z) / 2) % 1 for x, z in zip(walls, walls[1:] + [walls[0] + 1])]
    whole = [(x, z) for x, z, m in zip(walls, walls[1:] + [walls[0] + 1], cells) if len({S(m*y, b) for y in Y.values()}) == 1 and S(m, b)]
    # closing for Q asks 4 n b = 0 and 2 n phi = 1/2 - 2 n b; then u has -8 n phi = -4 (1/2 - 2 n b) = 8 n b = 0, and must equal 1/2 - 2 n b
    ok = [n for n in range(1, 241) if (4*n*b) % 1 == 0 and (half - 2*n*b) % 1 == 0]
    print('hypercharge phase, turn %-9s: %3d cells; a whole generation of one hand on %s; Q and u both close for axes %s%s' % (name, len(cells), [tuple(map(str, w)) for w in whole] or 'none', ok[:3] or 'none', ', and then 2 n phi = 0' if ok else ''))
print('fifth roots (B2058, B2061): the n-th power of e(2 k / 5) is a fifth root of one, never -1:', all((n * Q(2*k, 5)) % 1 != half for k in range(5) for n in range(1, 11)))
print('phase 0 (the gauge multiplet\'s neutral fermion, B2059): closes for', {name: [n for n in range(1, 30) if closes(Q(0), b, n)][:3] for name, b in TURN})
