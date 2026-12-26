"""M71, question 3: rings of the two records in a closed curved history. Own code; the matrices are those of M69 beside it.
python3 closed_asked.py [--control]   (the control closes nothing: it asks the run once, not twice, to bring a motion back; exit 1)"""
import os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(HERE, os.pardir, "M69"))
from ways import build, ETA
sys.path.insert(0, HERE)
from crossings import *
sys.argv = [sys.argv[0]] + [a for a in sys.argv[1:] if a == "--control"]
CONTROL = "--control" in sys.argv
ok = True


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""), flush=True)


def off(y, base):
    A_ = base / y[:, None]
    c = np.linalg.lstsq(A_, np.ones(len(y)), rcond=None)[0]
    return 100 * np.sqrt(np.mean((A_ @ c - 1) ** 2))


xs = np.array(SLOPES, float)


def two(M):
    """how often the twelve rings cross the two lines that a run with these numbers keeps"""
    w, v = np.linalg.eig(np.array(M, float))
    return np.stack([abs(xs[:, 0] * v[1, i].real - xs[:, 1] * v[0, i].real) for i in (0, 1)], 1)


LIST = rings(11)
N_ = np.array([len(w) for w in LIST])
CROSS = np.array([[cross_a(apply(f, w)) for f in MAPS] for w in LIST], float)
good, crowd, lines_ = {}, {}, {}
for nm in ("FFFFF", "LFLFLF", "LFFLFFF", "LLFLFLF"):
    D = build(nm, 5)
    A, B, T = D["gen"]
    inv = lambda m: ETA @ m.T @ ETA
    G = {1: A, 2: B, -1: inv(A), -2: inv(B)}

    def mat(w):
        m = np.eye(4)
        for x in w:
            m = m @ G[x]
        return m

    def size(w):
        t1 = np.trace(m := mat(w))
        d = max(2 * (np.trace(m @ m) + 4) - t1 ** 2, 0)
        return float(np.arccosh(max((t1 + np.sqrt(d)) / 4, 1)))
    h = D["h"]
    app = lambda w: ring(sum(((h[x] if x > 0 else tuple(-y for y in reversed(h[-x]))) for x in w), ()))
    # the run is the turn: T w T = run(w); so the run done twice changes nothing at all
    once = max(np.abs(T @ G[k] @ T - mat(h[k])).max() / np.abs(mat(h[k])).max() for k in (1, 2))
    back = max(np.abs((G[k] if CONTROL else T @ T @ G[k] @ T @ T) - (T @ G[k] @ T if CONTROL else G[k])).max() for k in (1, 2))
    r2 = [ring(sum(((h[x] if x > 0 else tuple(-y for y in reversed(h[-x]))) for x in h[k]), ())) for k in (1, 2)]
    print("%s: the run makes %d and %d letters of a and b, done twice %d and %d" % (nm, len(ring(h[1])), len(ring(h[2])), len(r2[0]), len(r2[1])))
    say("   the run is the turn of space, and done twice it brings every motion back", once < 1e-6 and back < 1e-6)
    S = np.array([size(w) for w in LIST])
    q = np.unique(np.round(S, 4), return_counts=True)
    print("   %d rings of up to 11 letters have %d sizes; the shortest, %.4f, is spelled with %s letters" % (len(LIST), len(q[0]), q[0][0], sorted(len(w) for w, s in zip(LIST, S) if abs(s - q[0][0]) < 2e-4)))
    far = size(r2[0])
    print("   the ring a has size %.4f, and what two runs make of it, %d letters, %.4f" % (size((1,)), len(r2[0]), far))
    say("   the same motion in the history, and another ring of the records", abs(far - size((1,))) < 1e-3 and len(r2[0]) > 100)
    M = np.array([[sum(np.sign(x) for x in h[k] if abs(x) == j) for k in (1, 2)] for j in (1, 2)])
    W, wt = two(M), np.exp(-2 * S)
    print("   by letters, off the two weavings of its own run: " + " ".join("%d: %.1f" % (n, off((wt[N_ <= n, None] * CROSS[N_ <= n]).sum(0), W)) for n in range(2, 12)))
    crowd[nm], lines_[nm] = (wt[:, None] * CROSS).sum(0), W
    good[nm] = off((wt[:, None] * CROSS).sum(0), W)
print("each crowd (down) against the two weavings of each run (across): " + ", ".join(crowd))
own = True
for a_ in crowd:
    r = [off(crowd[a_], lines_[b_]) for b_ in lines_]
    own &= int(np.argmin(r)) == list(crowd).index(a_)
    # and against the best two lines of all, by twos of degrees
    th = np.radians(np.arange(0, 180, 3))
    best = min((off(crowd[a_], np.stack([abs(xs[:, 0] * np.sin(t) - xs[:, 1] * np.cos(t)) for t in (s, u)], 1)), round(np.degrees(s)), round(np.degrees(u))) for i, s in enumerate(th) for u in th[i + 1:])
    print("   %-8s %s   best two lines %.1f at %d and %d degrees" % (a_, " ".join("%6.1f" % x for x in r), *best))
print("   nearest to those of its own run, each: %s" % own)
say("none has come down to its own two", min(good.values()) > 3)
print("ALL:", ok)
sys.exit(0 if ok else 1)
