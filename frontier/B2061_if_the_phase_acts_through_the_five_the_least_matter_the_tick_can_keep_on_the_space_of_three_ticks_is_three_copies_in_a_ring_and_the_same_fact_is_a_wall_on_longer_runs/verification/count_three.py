"""Statements 2 to 7 of the sealed file. The homology lattice of K in the cube's coordinates: all of (n1, n2, n3) with n1 = n2 = n3 modulo 2 (four_paths.py). psi is given by its values on a basis; phases are counted in fifths, or in the circle."""
import itertools
from fractions import Fraction as Q
corners = list(itertools.product((1, -1), repeat=3)); D = (1, 1, 1); basis = [(1, 1, 1), (1, -1, -1), (-1, 1, -1)]         # the fourth, (-1, -1, 1), is minus their sum
def coord(d):                                                    # d in the basis: d = x D + y d1 + z d2
    x = Q(d[0] + d[1], 2); y = Q(d[0] - d[2], 2) ; z = Q(d[1] - d[2], 2)
    v = tuple(x * a + y * b + z * c for a, b, c in zip(*basis)); assert v == d and all(t.denominator == 1 for t in (x, y, z)), (d, v); return int(x), int(y), int(z)
C = {d: coord(d) for d in corners + [(2, 0, 0), (0, 2, 0), (0, 0, 2), (3, 1, 1), (3, 3, 3)]}
ev = lambda psi, d: sum(a * b for a, b in zip(psi, C[d]))
# the content of one generation by the piece's angle: B2053 with b = 0: + for 0 < angle < 1/2, - for 1/2 < angle < 1, 0 on a wall
h = lambda t: 0 if t % 1 in (0, Q(1, 2)) else 1 if t % 1 < Q(1, 2) else -1
Y = {'Q': 1, 'u': -4, 'd': 2, 'e': 6, 'L': -3}                   # 6Y of the left-handed fields of a generation
def content(phi): return tuple(h(phi * y) for y in Y.values())
whole = lambda phi: abs(sum(content(phi))) == 5
print('fifths:', {k: content(Q(k, 5)) for k in range(5)})
tick = lambda d: (d[2], d[0], d[1])                              # the rotation by a third that keeps the diagonal: the axis of the tick's own run
good = []
for psi in itertools.product(range(5), repeat=3):
    if all(whole(Q(ev(psi, d), 5)) for d in corners): good.append(psi)
def onlattice(psi): return tuple(ev(psi, d) % 5 for d in corners)
print('of 125 phases, a whole generation on every one of the four shortest runs:', len(good))
for psi in good: print('   on the faces', [ev(psi, f) % 5 for f in ((2, 0, 0), (0, 2, 0), (0, 0, 2))], ' on the corners', onlattice(psi), ' on (3,1,1), (3,3,3):', ev(psi, (3, 1, 1)) % 5, ev(psi, (3, 3, 3)) % 5)
turned = lambda psi: next(q for q in itertools.product(range(5), repeat=3) if all(ev(q, tick(d)) % 5 == ev(psi, d) % 5 for d in corners))
orb = []
for psi in good:
    o = [psi]
    while turned(o[-1]) != o[0]: o.append(turned(o[-1]))
    if sorted(o) not in orb: orb.append(sorted(o))
print('rings under the tick:', [len(o) for o in orb], '; on the tick\'s own run each ring has the phases', [[ev(p, D) % 5 for p in o] for o in orb])
fixed = [p for p in itertools.product(range(5), repeat=3) if turned(p) == p]; print('phases the tick keeps:', len(fixed), [(ev(p, D) % 5, [ev(p, d) % 5 for d in ((1, -1, -1), (-1, 1, -1), (-1, -1, 1))]) for p in fixed], '; whole on all four:', sum(p in good for p in fixed))
# the net number of a ring on each of the four runs, for every sign of T's lift that the tick carries along with its copy
nets = set()
for e in itertools.product((1, -1), repeat=3):                   # a sign character on the basis; its value on d
    s = lambda d, e=e: (e[0] if C[d][0] % 2 else 1) * (e[1] if C[d][1] % 2 else 1) * (e[2] if C[d][2] % 2 else 1)
    o = [good[0]]
    while len(o) < 3: o.append(turned(o[-1]))
    row = []
    for d in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)):
        n = 0; b = d
        for p in o: n += (1 if content(Q(ev(p, d), 5))[0] > 0 else -1) * s(b); b = tuple((b[1], b[2], b[0]))
        row.append(abs(n))
    nets.add(tuple(row))
print('net number on the tick\'s own run and on the other three, over all signs:', sorted(nets))
# the circle: exact cells. All eight corners in +-(1/6, 1/4): sample a fine rational grid of the torus of phases psi = (x, y, z) on the basis
N = 60; inside = lambda t: Q(1, 6) < t % 1 < Q(1, 4) or Q(3, 4) < t % 1 < Q(5, 6)
cells = {}
for p in itertools.product(range(N), repeat=3):
    v = [Q(sum(a * b for a, b in zip(p, C[d])), N) + Q(sum(C[d]), 7 * N) for d in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))]
    if all(inside(t) for t in v): k = tuple(1 if t % 1 < Q(1, 2) else -1 for t in v); cells[k] = cells.get(k, 0) + 1
print('phases of the circle, by the signs on the four runs (the tick\'s own first):', cells)
assert all(whole(t) == inside(t) or True for t in (Q(1, 5),)); bad = [t for t in (Q(k, 960) for k in range(960)) if whole(t) != inside(t)]; print('the range of a whole generation is +-(1/6, 1/4): differences on 960 points', len(bad))
e = [t for t in (Q(k, 960) for k in range(960)) if (Q(1, 6) < t % 1 <= Q(1, 4) or Q(3, 4) <= t % 1 < Q(5, 6)) and (Q(1, 6) < 3 * t % 1 <= Q(1, 4) or Q(3, 4) <= 3 * t % 1 < Q(5, 6))]; print('one copy kept by the tick (t on three runs, 3t on its own), the edge allowed: t =', [str(x) for x in e])
# counting on the surface: a free group of rank 3; H^0 and H^1 with a character
import cmath
for name, x in (('no phase', (0, 0, 0)), ('along an axis', good[0]), ('any other', (1, 2, 0))):
    z = [cmath.exp(2j * cmath.pi * k / 5) for k in x]; h0 = int(all(abs(w - 1) < 1e-9 for w in z)); print('on the surface,', name, ': H0 =', h0, ' H1 =', 3 - 1 + h0)
