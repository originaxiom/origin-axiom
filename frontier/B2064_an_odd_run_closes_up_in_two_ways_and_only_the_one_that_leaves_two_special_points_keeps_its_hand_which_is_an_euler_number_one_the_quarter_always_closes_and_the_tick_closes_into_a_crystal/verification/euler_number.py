"""The hand as an Euler number, checked where it can be done by hand (main, 2026-12-24; exact; no data). In flat space the waves are the constants, so for a crystal group G the two hands are the constant forms of even and of odd degree that G keeps.
S x E for the state carried exactly = forms: one hand sees degrees 0 and 2, the other 1 and 3. Net = even less odd = half the number of kinds of special points (points where the hand is turned over by an inversion)."""
import itertools
from fractions import Fraction as Q
import numpy as np
half = Q(1, 2); I = ((1, 0, 0), (0, 1, 0), (0, 0, 1)); mat = lambda d: tuple(tuple(d[i] if i == j else 0 for j in range(3)) for i in range(3))
def mul(p, q): return (tuple(tuple(sum(p[0][i][k]*q[0][k][j] for k in range(3)) for j in range(3)) for i in range(3)), tuple((p[1][i] + sum(p[0][i][k]*q[1][k] for k in range(3))) % 1 for i in range(3)))
def group(gens):
    G = {(I, (Q(0),)*3)}; todo = list(G)
    while todo:
        g = todo.pop()
        for h in gens:
            k = mul(g, h)
            if k not in G: G.add(k); todo.append(k)
    return G
def forms(G):                                                        # constant forms kept: (1/|G|) sum of the characters on degrees 0..3
    out = [0]*4
    for m, _ in G: a = np.array(m, float); t = np.trace(a); out[0] += 1; out[1] += t; out[2] += (t*t - np.trace(a @ a))/2; out[3] += np.linalg.det(a)
    return [int(round(x/len(G))) for x in out]
def special(G):                                                      # points p with g p = p + whole shift for a g that is -1 up to a rotation with no other fixed direction: isolated and turned over
    pts = set()
    for m, v in G:
        a = np.array(m, float)
        if round(np.linalg.det(a)) != -1 or abs(np.linalg.det(a - np.eye(3))) < 1e-9: continue
        inv = np.linalg.inv(np.eye(3) - a)
        for s in itertools.product((-2, -1, 0, 1, 2), repeat=3): p = inv @ (np.array([float(x) for x in v]) + s); pts.add(tuple(Q(float(x)).limit_denominator(48) % 1 for x in p))
    kinds = 0; left = set(pts)
    while left:
        p = left.pop(); kinds += 1; left -= {tuple((sum(m[i][k]*p[k] for k in range(3)) + v[i]) % 1 for i in range(3)) for m, v in G}
    return kinds
A, B = (mat((-1, -1, 1)), (Q(0), half, half)), (mat((-1, 1, -1)), (half, half, Q(0))); INV = (mat((-1, -1, -1)), (Q(0),)*3); C = ((0, 0, 1), (1, 0, 0), (0, -1, 0)); T = (C, (Q(0),)*3)
for name, gens in (('three-torus over -1: the parity cover of three ticks', [INV]), ('with one screw besides', [INV, A]), ('three ticks', [INV, A, B]), ('the tick, P a -3', [A, B, T])):
    G = group(gens); f = forms(G); k = special(G); print('%-52s order %2d: constant forms of degree 0, 1, 2, 3: %s; even less odd %d; kinds of special points %d' % (name, len(G), f, f[0] + f[2] - f[1] - f[3], k)); assert 2*(f[0] + f[2] - f[1] - f[3]) == k
# the local match, every odd run that has a hand: the direction bundle V has T = -C there; the space has a turn by pi / n in the disc (or that and a half turn), the core turned round
for name, b, n in (('none', Q(0), 1), ('a quarter', Q(1, 8), 2), ('a third', Q(1, 6), 3), ('a half', Q(1, 4), 1)):
    plane = (2*b + half) % 1; tang = {Q(1, 2*n) % 1, Q(-1, 2*n) % 1}; print('turn %-9s: V turns the plane at a special point by %s of a circle, the space by +-%s: %s' % (name, plane, Q(1, 2*n), 'the same' if plane in tang or (-plane) % 1 in tang else 'not the same'))
