"""NO_THIRD_BENDING.md: the same with a sign on the records. An edge whose loop has the sign closes with cosines and not with sines, and passing a block costs the sign of its crossing edges.
python3 signs.py MOST_MOVES [open]"""
import sys, warnings; warnings.filterwarnings("ignore")
import numpy as np
import layers as L
from names import runs, primitive, kept, curved
def round_with(run, w, x, y, c, ways=2):
    """the turn on the ways round on which the half turn is -1, with the sign c = (on a, on b); ways: how often the run is done"""
    n = len(run); N = ways * n; r = run * ways; M = len(w); at = [i for i in range(N) if r[i] == "F"]; W, X, Y = (lambda i: w[i % M]), (lambda i: x[i % M]), (lambda i: y[i % M]); a, b = (1, 0), (0, 1); eps = []                      # eps of the class of block i's crossing edges
    for i in range(3 * N):
        eps.append(-1 if (c[0] * b[0] + c[1] * b[1]) % 2 == 0 else 1); s = (a[0] ^ b[0], a[1] ^ b[1]); a, b = (a, s) if r[i % N] == "L" else (s, a)
    f = lambda e, p: np.sin(p) if e < 0 else np.cos(p); T = np.eye(2)
    for h, k in zip(at, at[1:] + [at[0] + N]):
        h, k = h + N, k + N; v = [1.]
        for i in range(h + 1, k): p = W(i - 1) / 2; v.append(-eps[i] * v[-1] * f(eps[i - 1], p) / f(eps[i - 1], p + Y(i)))
        e = eps[h - 1]; p = W(h - 1) / 2; first = f(e, p); p += Y(h); s = 0.
        for q, i in enumerate(range(h + 1, k + 1)): s += v[q] * f(e, p); p += X(i)
        last = -eps[k] * f(e, p); T = np.array([[0, v[-1]], [first / last, s / last]]) @ T
    return T
if __name__ == "__main__":
    top = int(sys.argv[1]); is_open = "open" in sys.argv; rows = []
    if not is_open: import closed_turn
    for n in range(1 if is_open else 5, top + 1):
        for r in runs(n):
            if r.count("F") % 2 == 0 or (not primitive(r) if is_open else not curved(r)): continue
            cs = kept(r)
            if not cs: continue
            if is_open: w, x, y, _ = L.blocks(r)
            else: w, x, y, M, z = closed_turn.shapes(r)
            for c in cs: T = round_with(r, w, x, y, c, 1 if is_open else 2); rows.append((abs(np.trace(T)) if is_open else np.sqrt(max(np.trace(T) - 2, 0)), r, "%d%d" % c, np.trace(T), np.linalg.det(T)))
    rows.sort(); print("%s histories up to %d moves, %d signs: the number that must not be nought (size of tau), least first" % ("open" if is_open else "closed", top, len(rows))); print(*["   %-12s sign %s: %.6f   (det %.4f)" % (q[1], q[2], q[0], q[4]) for q in rows[:14]], sep="\n"); print("   under 0.1: %d, under 1: %d, under 10: %d of %d; determinant right to %.0e" % (*[sum(q[0] < t for q in rows) for t in (.1, 1, 10)], len(rows), max(abs(abs(q[4]) - 1) for q in rows)))
