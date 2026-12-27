"""NO_THIRD_BENDING.md: what the turn done twice does, on any history, open or closed, to the ways round on which the half turn is -1; from the blocks (SnapPy's shapes, whichever way round they stand).
python3 closed_turn.py MOST_MOVES"""
import sys, warnings; warnings.filterwarnings("ignore")
import numpy as np, snappy, layers as L
from names import runs, twice, act, curved
def shapes(run, closed=True):
    """w, x, y of the blocks of the run done twice: x at the (old) pivot, y at the other or the new pivot; block i is SnapPy's block i + 1"""
    n = len(run); M = snappy.Manifold("b++" + twice(run))
    if closed: M.dehn_fill((0, 1))
    z = np.array([complex(s) for s in M.tetrahedra_shapes("rect")]); z = np.roll(z, -1); an = np.array([np.angle(z), np.angle(1 / (1 - z)), np.angle(1 - 1 / z)]); o = np.cumsum([0] + [c == "F" for c in run * 2])[:-1] % 2; return an[1], np.where(o, an[0], an[2]), np.where(o, an[2], an[0]), M, z
def twice_round(run, w, x, y):
    """2 by 2 from one F to itself after the run done twice; and the least of all the terms that are added, over the largest"""
    N = len(w); r = run * (N // len(run)); at = [i for i in range(N) if r[i] == "F"]; T = np.eye(2); least = 9.
    for h, k in zip(at, at[1:] + [at[0] + N]):
        W, X, Y = (lambda i: w[i % N]), (lambda i: x[i % N]), (lambda i: y[i % N]); b = [1.]                       # the fan's layers h + 1 .. k, the first set to one
        for i in range(h + 1, k): p = W(i - 1) / 2; b.append(b[-1] * np.sin(p) / np.sin(p + Y(i)) ); least = min(least, b[-1] / b[-2])     # an edge of two layers: born below, gone above
        p = W(h - 1) / 2; first = np.sin(p); p += Y(h); s = 0.; terms = []
        for q, i in enumerate(range(h + 1, k + 1)): terms.append(np.sin(p)); s += b[q] * np.sin(p); p += X(i)
        last = np.sin(p); least = min(least, first / last, min(terms) / last); T = np.array([[0, b[-1]], [first / last, s / last]]) @ T
    return T, least
if __name__ == "__main__":
    for run in ("LLFLFFF", "LF", "LLF", "FFF"): w, x, y, _, _ = shapes(run, False); T, m = twice_round(run, w, x, y); t = np.trace(L.tau(run)); print("open %-8s trace of the turn done twice %.6f, from the layers' formula %.6f, det %.6f, least term %.3f" % (run, np.trace(T), t * t - 2 * np.linalg.det(L.tau(run)), np.linalg.det(T), m))
    tot = [0, 0, 0, 0]; rows = []
    for n in range(5, int(sys.argv[1]) + 1):
        for r in runs(n):
            if r.count("F") % 2 == 0 or not curved(r): continue
            w, x, y, M, z = shapes(r); T, m = twice_round(r, w, x, y); rows.append((np.trace(T), r, m, z.imag.min() > 0, np.linalg.det(T), M.solution_type(), float(M.volume()), int(np.trace(act(r)))))
    print("%d closed histories up to %s moves: all blocks right on %d; all terms positive on %d; trace of the turn done twice: least %.3f; determinant 1 to %.0e of the trace" % (len(rows), sys.argv[1], sum(q[3] for q in rows), sum(q[2] > 0 for q in rows), min(q[0] for q in rows), max(abs(q[4] - 1) / q[0] for q in rows)))
    rows.sort(); print("least traces:", *["%s %.3f (least term %.2f, volume %.4f)" % (q[1], q[0], q[2], q[6]) for q in rows[:12]], sep="\n   "); print("not all terms positive:", *["%s trace %.3f, least term %.3f" % (q[1], q[0], q[2]) for q in rows if q[2] <= 0][:25], sep="\n   ")
