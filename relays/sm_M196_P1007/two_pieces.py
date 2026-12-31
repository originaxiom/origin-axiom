"""Rows a, b, 1 with a, b > 1: two pieces along a torus (B2080, Theorem 1b), each a surface times a line. Such a room has no even shape. One shape can be
reckoned with all the same: THE TWO PIECES FAR APART, with a long flat neck between them. Light is then what stands on one piece alone, and what
stands along the neck and fits on both sides.

The pieces: the first over a disc with two p-th turns, p = a + 1, its line U; the second over a disc with two q-th turns, q = b + 1, its line V; the line of
each goes round the edge of the other. Kept phases: w at the points of the second is k/q; V hears nothing; U hears 2k/q; x at the points of the first has x^p = U,
so if U hears nothing it is j/p at one point and - j/p at the other. (Checked below against the run's own words.)
The turn: on the second piece a half-turn of the disc, turning its line V round (the two special points are there); on the first a mirror of the disc that changes its points.

What stands on a piece: with the direction along the line, the surface's steps; with the direction in it, steps read as directions, and changes of shape (quadratic
differentials), and with no phase the measure of distance; each alone or with a step along the line. How many: by Riemann and Roch with the phases at the points and at the end.
Along the neck: of the 24 numbers of forms times directions each piece lets twelve through; what both let through, stands.
THE TEST: for p = 2 the two pieces are one line times a surface (B2080, Theorem 1), where the list is known for every shape: three and none for k = 0, 1, - 1, else four and one."""
import itertools, sys
from fractions import Fraction as F
from math import floor
import numpy as np
DIR = ("s", "U", "V"); FORMS = [f for n in range(4) for f in itertools.combinations(range(3), n)]; IDX = {(f, d): 8 * d + i for d in range(3) for i, f in enumerate(FORMS)}
def wedge(f, g):
    w = list(f) + list(g)
    if len(set(w)) < len(w): return None, 0
    s = 1
    for i in range(len(w)):
        for j in range(i): s *= -1 if w[j] > w[i] else 1
    return tuple(sorted(w)), s
def vec(terms):
    """terms: (number, forms one after the other, direction)"""
    v = np.zeros(24, complex)
    for c, fs, d in terms:
        f, s = (), 1
        for g in fs: f, e = wedge(f, (g,)); s *= e
        v[IDX[f, d]] += c * s
    return v
def lets_through(edge, line, kind, eps=1):
    """the twelve boundary values of a piece: edge the direction round its rim, line its line; kind: nothing (no phase at its points), phase, half (two half-turns with a sign)"""
    s = 0; out = []
    for l in ((), (line,)):
        if kind == "nothing": out += [vec([(1, l + f, line)]) for f in ((), (s, edge))] + [vec([(1, l + (g,), d)]) for g in (s, edge) for d in (s, edge)]
        else:
            out += [vec([(1, l + (g,), line)]) for g in (s, edge)]
            if kind == "half": out += [vec([(1, l + f, d)]) for f in ((), (s, edge)) for d in (s, edge)]
            else:
                for c in (1, -1): out.append(vec([(1, l, s), (1j * c, l, edge), (1j * eps * c, l + (s, edge), s), (-eps, l + (s, edge), edge)])); out.append(vec([(1, l + (s,), s), (1j * c, l + (s,), edge), (1j * c, l + (edge,), s), (-1, l + (edge,), edge)]))
    M = np.array(out).T; assert np.linalg.matrix_rank(M) == 12; return M
SHARP = 1                                                                                             # 0 in the second control: the points counted as if nothing turned there
def turn_of(line): return np.diag([(-1.) ** (f.count(line) + (d == line)) for d in range(3) for f in FORMS])
TURN = turn_of(2)                                                                                     # it turns V round and leaves U
ODD = np.array([len(f) % 2 for d in range(3) for f in FORMS])
def neck(kind1, kind2, e1=1, e2=1):
    """what both let through, by the turn's sign and by odd and even"""
    A, B = lets_through(2, 1, kind1, e1), lets_through(1, 2, kind2, e2); u, d, v = np.linalg.svd(np.hstack([A, -B])); K = A @ v[(d > 1e-9).sum():].conj().T[:12]; out = {}
    for sg in (1, -1):
        for odd in (1, 0): Q = np.diag((ODD == odd).astype(float)) @ (np.eye(24) + sg * TURN) / 2; out[sg, odd] = np.linalg.matrix_rank(Q @ K, tol=1e-9)
    assert sum(out.values()) == K.shape[1]; return out
def shapes(points, end):
    """quadratic differentials that die away in the neck: points (order, phase as a part of a round), end the phase there"""
    fr = [x % 1 for _, x in points] + [end % 1]; S = sum(fr); assert S.denominator == 1; n = [floor(2 + (x % 1) - SHARP * F(2, m)) for m, x in points] + [2 if end % 1 else 1]; return max(0, -3 + sum(n) - int(S))
def light(p, q, k, j):
    """(of the one hand, of the other) for the phase k/q, and j/p if U hears nothing"""
    on2 = shapes([(q, F(k, q)), (q, F(k, q))], F(-2 * k, q)) + shapes([(q, F(-k, q)), (q, F(-k, q))], F(2 * k, q))
    if 2 * k % q:                                                                                     # U hears something: nothing on the first piece and nothing along the neck
        plus = (on2 + 1) // 2; assert on2 % 2 == 1; return 2 + plus, on2 - plus                       # a step along the line's direction, one read as a direction, and the changes of shape, on which the turn's trace is 1 (two special points)
    on1 = shapes([(p, F(j, p)), (p, F(-j, p))], F(0)) + shapes([(p, F(-j, p)), (p, F(j, p))], F(0)); assert on1 % 2 == 0      # the mirror changes the two kinds: half and half, whichever sign is kept
    kind = lambda m, i: "nothing" if i % m == 0 else "half" if m == 2 else "phase"; found = set()
    for e1, e2 in itertools.product((1, -1), repeat=2):
        N = neck(kind(p, j), kind(q, k), e1, e2)
        for sg in (1, -1):
            for up in range(on2 + 1):                                                                 # of the changes of shape on the second piece `up` are of the one hand; the two special points ask for a difference of three
                a, b = N[sg, 1] + on1 // 2 + up, N[sg, 0] + on1 // 2 + on2 - up
                if a - b == 3: found.add((a, b))
    return found.pop() if len(found) == 1 else None                                                   # None: nothing fits with the two special points, or more than one thing does
def the_list(p, q):
    out = {}
    for k in range(q):
        for j in range(p): x = light(p, q, k, j); out[x] = out.get(x, 0) + 1
    return out
def words(rows, times=1):
    A, B = np.array([1, 0]), np.array([0, 1])
    for n in rows * times:
        for m in "L" * (n - 1) + "F": A, B = (A, A + B) if m == "L" else (A + B, A)
    return A, B
def phases_as_said(a, b):
    p, q = a + 1, b + 1; A, B = words((a, b, 1)); t = int(A[0] + B[1]); K = [(x, y) for x in range(t) for y in range(t) if (A[0] * x + A[1] * y - x) % t == 0 and (B[0] * x + B[1] * y - y) % t == 0]
    ok = t == p * q == len(K)
    for x, y in K: w = y + a * x; ok &= q * w % t == 0 and (p * x - 2 * w) % t == 0
    return ok
def test():
    return all(light(2, m, k, j) == ((3, 0) if k in (0, 1, m - 1) else (4, 1)) for m in range(3, 31) for k in range(m) for j in (0, 1))
ROWS = ((3, 5), (5, 3), (5, 5), (3, 11), (11, 3), (5, 7), (7, 5), (5, 9), (9, 5))
if __name__ == "__main__":
    if "--control" in sys.argv:
        TURN = turn_of(1); lost = [(a, b, sum(light(a + 1, b + 1, k, j) is None for k in range(b + 1) for j in range(a + 1))) for a, b in ROWS]
        print("control 1, the wrong line turned round: phases for which nothing fits with the two special points: %s; %s" % (", ".join("%d on %d,%d,1" % (n, a, b) for a, b, n in lost), "it fails on every room, as it must" if all(n for _, _, n in lost) else "NOT ON EVERY ROOM"))
        print("   (the test at p = 2 does not see it: %s. There the first piece is flat and has a line both ways.)" % ("true" if test() else "NOT TRUE")); TURN = turn_of(2); SHARP = 0; bad = not test()
        print("control 2, the points counted as if nothing turned there: the test at p = 2 %s" % ("fails, as it must" if bad else "PASSES, SO IT IS WORTH NOTHING")); sys.exit(1 if bad and all(n for _, _, n in lost) else 0)
    good = test(); print("THE TEST, p = 2, against the list that is known for a line times a surface, q = 3 to 30, every phase: %s" % ("the same" if good else "NOT THE SAME"))
    for a, b in ROWS:
        ph = phases_as_said(a, b); good &= ph; L = the_list(a + 1, b + 1); good &= L == {(3, 0): 2 * a + 7, (4, 1): (a + 1) * (b + 1) - 2 * a - 7}
        print("rows %d,%d,1: %d phases, as said above: %s; far apart: %s" % (a, b, (a + 1) * (b + 1), ph, ", ".join("%d and %d, %d times" % (*x, n) for x, n in sorted(L.items()))))
    print("ALL GOOD" if good else "NOT GOOD"); sys.exit(0 if good else 1)
