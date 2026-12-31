"""P-1004, a try by hand and number: if a history sits still in a larger space that turns along with it, what has half a spin in all directions and lives on the history: how does it turn when the history turns?
Kind one: four more over each place, y a spinor of the history (B2145).  Kind two: three more, turning as the history's own directions (the history a least surface in an even space of six), and a line.
A turning of the history by R acts on the eleven's half spins through the four flat (nothing), the three, and the ones beside.  Count what is left, by its spin under the history's turning."""
import functools, numpy as np
s0, s1, s2, s3 = np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]); k = lambda *m: functools.reduce(np.kron, m)
G = [k(*([s3] * i + [s] + [s0] * (4 - i))) for i in range(5) for s in (s1, s2)]; G.append(k(s3, s3, s3, s3, s3))
rot = lambda a, b: G[a] @ G[b] / 4 - G[b] @ G[a] / 4                                      # turns direction a into b, on half spins
flat, three, beside = [0, 1, 2, 3], [4, 5, 6], [7, 8, 9, 10]
J = [1j * rot(three[1], three[2]), 1j * rot(three[2], three[0]), 1j * rot(three[0], three[1])]
a, b, c, d = beside
left = [1j * (rot(a, b) + rot(c, d)) / 2, 1j * (rot(a, c) + rot(d, b)) / 2, 1j * (rot(a, d) + rot(b, c)) / 2]        # one of the two kinds of turnings of four: y as a spinor
right = [1j * (rot(a, b) - rot(c, d)) / 2, 1j * (rot(a, c) - rot(d, b)) / 2, 1j * (rot(a, d) - rot(b, c)) / 2]
along = [1j * rot(b, c), 1j * rot(c, a), 1j * rot(a, b)]                                   # the three beside turn as the history's directions do; d is the line
def closes(T): return all(np.allclose(T[i] @ T[(i + 1) % 3] - T[(i + 1) % 3] @ T[i], 1j * T[(i + 2) % 3]) for i in range(3))
def content(T):
    ev = np.round(np.linalg.eigvalsh(sum(t @ t for t in T)), 6); return {j: int(sum(np.isclose(ev, j * (j + 1)))) // int(2 * j + 1) for j in (0, .5, 1, 1.5, 2) if any(np.isclose(ev, j * (j + 1)))}
sg = lambda T: T if closes(T) else [-t for t in T]
for n, T in (('alone (nothing beside turns)', J), ('four more, as a spinor', [x + y for x, y in zip(sg(J), sg(left))]), ('three more, as the directions, and a line', [x + y for x, y in zip(sg(J), sg(along))])):
    print('%-44s' % n, 'a turning, one way round or the other:', closes(sg(T)), '| of the 32, by spin under the history\'s turning:', content(T))
