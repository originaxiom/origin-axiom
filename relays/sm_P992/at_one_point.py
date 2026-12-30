"""P-992, answer to sm3: three ticks, one of the parted forces' lowest waves (odd under a shift by half of two lengths), Q and u in their light waves, and a term at ONE of the two points.  Does the heavy one fall into Q and u?  Exact small matrices.   python3 at_one_point.py"""
import itertools
import numpy as np
s = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]; one = np.eye(2)
R = {0: (1, -1, -1), 1: (-1, 1, -1), 2: (-1, -1, 1)}; H = .5; mot = {0: (R[0], (H, H, 0)), 1: (R[1], (0, H, H)), 2: (R[2], (H, 0, -H))}; centre = np.array([.25, .25, .25])                # the three screw motions; the turn is x -> (1/2, 1/2, 1/2) - x, its places 1/4 + halves
sign = {A: {g: (1 if g == A else -1) for g in range(3)} for A in range(3)}
def places():
    left = {tuple(centre + np.array(v)) for v in itertools.product((0, H), repeat=3)}; out = []
    while left:
        p = left.pop(); o = {p} | {tuple(np.round((np.array(r) * p + u) % 1, 9)) for r, u in mot.values()}; out.append(p); left -= o
    return out
def heavy(A, x):
    """lowest wave of a force with the sign A: which step it runs along, and its value at x"""
    for a in range(3):
        f = lambda y: sum(c * np.cos(2 * np.pi * (np.array(r) * y + np.array(u))[a] - 2 * np.pi * .25) for (r, u), c in [(((1, 1, 1), (0, 0, 0)), 1)] + [(mot[g], sign[A][g]) for g in range(3)])
        if max(abs(f(y)) for y in np.random.default_rng(1).random((20, 3))) > 1e-9: return a, f
light = lambda i, A=None: np.kron(s[i] @ (s[A] if A is not None else one), np.eye(3)[:, i:i + 1])                                                       # (spin x direction, own spin)
unit = lambda i, j: np.kron(one, np.outer(np.eye(3)[i], np.eye(3)[j])); pts = places(); print("the two points, one place of each:", [tuple(float(v) for v in p) for p in pts])
for A in range(3):
    a, f = heavy(A, None); halves = {v: f(np.array(pts[0]) + .1 + np.array(v)) / f(np.array(pts[0]) + .1) for v in ((H, H, 0), (0, H, H), (H, 0, H))}; print("sign %d: the wave runs along step %d; under the three shifts that keep both points: %s; at the two points %s" % (A + 1, a + 1, [int(round(x)) for x in halves.values()], [round(float(f(np.array(p))), 3) for p in pts]))
    fall = lambda K: max(abs(np.trace(light(i, A).conj().T @ K @ light(j))) * max(abs(f(np.array(p))) for p in pts) for i in range(3) for j in range(3)); print("   a term at one point alone: directions alike %.0e; own spin and direction joined, but no direction told from another %.0e; one direction told from another %.2f" % (fall(np.eye(6)), fall(sum(np.kron(s[k], np.array([[0, 0, 0], [0, 0, -1], [0, 1, 0]]) if k == 0 else np.array([[0, 0, 1], [0, 0, 0], [-1, 0, 0]]) if k == 1 else np.array([[0, -1, 0], [1, 0, 0], [0, 0, 0]])) for k in range(3))), max(fall(unit(i, j)) for i in range(3) for j in range(3))))
