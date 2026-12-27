"""NO_THIRD_BENDING.md, section 2: what the argument asks of a closed history is less than that every term is positive. It is enough that the four numbers of every fan (from one F to the next) are not negative, and even that those of a whole round are not.
python3 sums.py MOST_MOVES"""
import sys, warnings; warnings.filterwarnings("ignore")
import numpy as np
import closed_turn as C
from names import runs, curved
def fans(run, w, x, y):
    N = len(w); r = run * (N // len(run)); at = [i for i in range(N) if r[i] == "F"]; out = []; W, X, Y = (lambda i: w[i % N]), (lambda i: x[i % N]), (lambda i: y[i % N])
    for h, k in zip(at, at[1:] + [at[0] + N]):
        b = [1.]
        for i in range(h + 1, k): p = W(i - 1) / 2; b.append(b[-1] * np.sin(p) / np.sin(p + Y(i)))
        p = W(h - 1) / 2; first = np.sin(p); p += Y(h); s = 0.
        for q, i in enumerate(range(h + 1, k + 1)): s += b[q] * np.sin(p); p += X(i)
        last = np.sin(p); out.append(np.array([[0, b[-1]], [first / last, s / last]]))
    return out
def least_of_round(f):
    """over all places where a round can begin: the best least entry, over the greatest, of the whole product"""
    best = -9.
    for j in range(len(f)):
        T = np.eye(2)
        for m in f[j:] + f[:j]: T = m @ T
        best = max(best, T.min() / T.max())
    return best
if __name__ == "__main__":
    tot = every = 0; left = []; near = []
    for n in range(5, int(sys.argv[1]) + 1):
        for r in runs(n, 1):
            if not curved(r): continue
            w, x, y, M, z = C.shapes(r); f = fans(r, w, x, y); tot += 1; m = min(q[1].min() for q in f); v = min(q[0, 1] for q in f); ok = min(m, v) >= 0; every += ok; near.append((min(m, v), r))
            if not ok: left.append((r, min(m, v), least_of_round(f)))
    print("%d evenly curved closed odd histories up to %s moves: no fan with a negative number on %d; of the %d others the whole round has none on %d" % (tot, sys.argv[1], every, len(left), sum(q[2] > 0 for q in left))); print("the others:", *["%s: least number of a fan %.3f, least of a whole round over its greatest %.4f" % q for q in left], sep="\n   "); near.sort(); print("nearest to it among the rest:", *["%s %.3f" % (q[1], q[0]) for q in near if q[0] >= 0][:8], sep="  ")
    for k in (12, 16, 20, 25, 30): r = "FFFFF" + "L" * k; w, x, y, M, z = C.shapes(r); f = fans(r, w, x, y); print("five ticks and a row of %d L: least number of a fan %.3f, least of a whole round %.4f, trace %.4g (%s)" % (k, min(min(q[1].min(), q[0, 1]) for q in f), least_of_round(f), np.trace(np.linalg.multi_dot(f[::-1])), M.solution_type()))
