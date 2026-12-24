"""The web seat's card W-T1 beside the closed tick (main; exact; no data).
1. t and t - 1 both invertible over the whole numbers: one record none, two records four polynomials; the tick is among them.
2. The golden tie b = a a b^-1 a b a^-1 a^-1 gives the tick's own group: x0 = b a^-1, x1 = a x0 a^-1, and a x1 a^-1 = x1 x0.
3. With the turn done six times nothing, the things are the special points of one kind in the crystal, and to compare is to turn the other point by a third about this one and turn it over. Four to a cell: T_4."""
import itertools
from fractions import Fraction as Q
import numpy as np
pol = set()
for a, b, c, d in itertools.product(range(-6, 7), repeat=4):
    det, tr = a*d - b*c, a + d
    if abs(det) == 1 and abs(det - tr + 1) == 1: pol.add((1, -tr, det))
print('1. one record:', [t for t in (1, -1) if abs(t - 1) == 1] or 'none', '; two records, x^2 + p x + q:', sorted(pol), '; the tick L P has trace 1 and determinant -1:', (1, -1, -1) in pol)
def red(w):
    o = []
    for x in w: o.pop() if o and o[-1] == x.swapcase() else o.append(x)
    return ''.join(o)
inv = lambda w: w[::-1].swapcase()
# in the free group on a, b the relator of the tie, and the same said with x0, x1
rel = red('aaBabAA' + 'B'); x0 = 'bA'; x1 = red('a' + x0 + 'A'); x2 = red('a' + x1 + 'A'); say = red(inv(x1) + x2 + inv(x0)); cyc = lambda w: min(min(w[i:] + w[:i] for i in range(len(w))) for w in (w, inv(w)))
def core(w):
    while len(w) > 1 and w[0] == w[-1].swapcase(): w = w[1:-1]
    return w
print('2. the tie is the same relation as a x1 a^-1 = x1 x0:', cyc(core(rel)) == cyc(core(say)))
A, B = (np.diag([-1, -1, 1]), np.array([0, -.5, -.5])), (np.diag([-1, 1, -1]), np.array([-.5, .5, 0])); T = (np.array([[0, 0, 1], [1, 0, 0], [0, -1, 0]]), np.zeros(3))
mul = lambda p, q: (p[0] @ q[0], p[0] @ q[1] + p[1]); inve = lambda p: (p[0].T, -p[0].T @ p[1]); fix = lambda p: np.linalg.solve(np.eye(3) - p[0], p[1])
# all conjugates of T by words of up to 5 letters: one for each point, and comparing them turns the points
W = {(): (np.eye(3, dtype=int), np.zeros(3))}; gens = [A, B, T, inve(A), inve(B), inve(T)]; level = [()]; elems = {}
def k(p): return tuple(p[0].flatten().astype(int)) + tuple(np.round(2*p[1]).astype(int))
todo = [(np.eye(3, dtype=int), np.zeros(3))]; elems[k(todo[0])] = todo[0]
for _ in range(7):
    new = []
    for p in todo:
        for g in gens:
            q = mul(p, g)
            if k(q) not in elems and np.max(np.abs(q[1])) <= 2: elems[k(q)] = q; new.append(q)
    todo = new
things = {}
for p in elems.values(): t = mul(mul(p, T), inve(p)); things.setdefault(tuple(np.round(2*fix(t)).astype(int)), set()).add(k(t))
print('3. special points met: %d, each with exactly one thing on it: %s; all have whole coordinate sums (in half cells, even):' % (len(things), all(len(v) == 1 for v in things.values())), all(sum(p) % 2 == 0 for p in things))
pts = [p for p in things if max(map(abs, p)) <= 2]; un = lambda key: (np.array(key[:9]).reshape(3, 3), np.array(key[9:]) / 2); th = {p: un(next(iter(things[p]))) for p in things}
cell = sorted({tuple(x % 2 for x in p) for p in pts}); idx = {c: i for i, c in enumerate(cell)}; table = {}
for p in pts:
    for q in pts: r = th[p][0] @ (np.array(q) / 2) + th[p][1]; table.setdefault((idx[tuple(x % 2 for x in p)], idx[tuple(x % 2 for x in q)]), set()).add(idx[tuple(int(round(2*x)) % 2 for x in r)])
M = [[table[i, j] for j in range(4)] for i in range(4)]; ok = all(len(c) == 1 for row in M for c in row); M = [[min(c) for c in row] for row in M]
print('   modulo the cell: %d points, comparison well defined: %s, table %s; each row turns the other three: %s; a > (b > c) = (a > b) > (a > c): %s' % (len(cell), ok, M, all(M[i][i] == i and sorted(M[i]) == [0, 1, 2, 3] and all(M[i][j] != j for j in range(4) if j != i) for i in range(4)), all(M[a][M[b][c]] == M[M[a][b]][M[a][c]] for a in range(4) for b in range(4) for c in range(4))))
