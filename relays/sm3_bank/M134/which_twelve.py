"""M134: B2114's two tables, sm3's 4.5 and 3.0 in a hundred and main's 3.5 and 2.3: what makes the difference?  python3 which_twelve.py [--control]
The same rings let in, the same sizes of the tick's space, e^(-2 size); only the twelve rings that are asked are changed, and how "off" is measured.
The control gives main's two numbers to a crowd asked with an even surface's sizes: exit 1."""
import itertools, os, sys
from math import gcd, sqrt
import numpy as np
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir, "M71"))
from crossings import rings, to_a, apply, cross_a, ring, K, SLOPES
CONTROL = "--control" in sys.argv
z = 1.5 + 0.5j * sqrt(3)


def pair(x, y, w):
    t = (w + np.sqrt(w * w - 4 + 0j)) / 2
    p = (y - x / t) / (t - 1 / t)
    A = np.array([[x - p, (x - p) * p - 1], [1, p]])
    return A, np.array([[A[1, 1], -A[0, 1]], [-A[1, 0], A[0, 0]]]) @ np.diag([t, 1 / t])


A, B = pair(np.conj(z), z, z) if not CONTROL else pair(2 * sqrt(2), 2 * sqrt(2), 4.0)
inv = lambda m: np.array([[m[1, 1], -m[0, 1]], [-m[1, 0], m[0, 0]]])
G = {1: A, 2: B, -1: inv(A), -2: inv(B)}


def size(w):
    m = np.eye(2, dtype=complex)
    for x in w:
        m = m @ G[x]
    t = np.trace(m) / 2
    return 2 * abs(np.log(abs(t + np.sqrt(t * t - 1 + 0j))))


R = rings(8)
n = np.array([len(w) for w in R])
wt = np.exp(-2 * np.array([size(w) for w in R]))
S = [(p, q) for p in range(0, 6) for q in range(-5, 6) if gcd(p, abs(q)) == 1 and (p > 0 or q > 0) and p + abs(q) <= 6]
maps = {s: to_a(*s)[0] for s in S}
X = {s: np.array([cross_a(apply(maps[s], w)) for w in R], float) for s in S}
Y = {N: {s: float((wt * X[s])[n <= N].sum()) for s in S} for N in (4, 5, 8)}
up, down = np.array([K, 1]) / sqrt(K + 2), np.array([-1, K]) / sqrt(K + 2)
W = {s: (abs(s[0] * up[1] - s[1] * up[0]), abs(s[0] * down[1] - s[1] * down[0])) for s in S}


def off(T, N, how="against each"):
    y = np.array([Y[N][s] for s in T])
    M = np.array([W[s] for s in T])
    if how == "against each":
        c = np.linalg.lstsq(M / y[:, None], np.ones(len(y)), rcond=None)[0]
        return 100 * sqrt(np.mean((M @ c / y - 1) ** 2)), c[0] / c[1]
    c = np.linalg.lstsq(M, y, rcond=None)[0]
    return 100 * sqrt(np.mean((M @ c - y) ** 2) / np.mean(y ** 2)), c[0] / c[1]


part = lambda s: (s[1], -s[0]) if s[1] > 0 or (s[1] == 0 and s[0] < 0) else (-s[1], s[0])
part_ = lambda s: part(s) if part(s) in S else (-part(s)[0], -part(s)[1])
print("rings let in up to 8 letters: %d; slopes to ask: %d" % (len(R), len(S)))
line = lambda T, how: "  ".join("%d letters: %.2f (proportion %.3f)" % ((N,) + off(T, N, how)) for N in (4, 5, 8))
own = [s if s in S else (-s[0], -s[1]) for s in SLOPES]
for how in ("against each", "against the whole"):
    print("my twelve of M71, off measured %-18s %s" % (how, line(own, how)))
rng = np.random.default_rng(5)
got = {}
for how in ("against each", "against the whole"):
    V, best = [], None
    for _ in range(6000):
        T = [S[i] for i in rng.choice(len(S), 12, replace=False)]
        v = [off(T, N, how) for N in (4, 5, 8)]
        V.append([x[0] for x in v] + [x[1] for x in v])
        d = max(abs(v[0][0] - 5.6), abs(v[1][0] - 3.5), abs(v[2][0] - 2.3))
        if best is None or d < best[0]:
            best = (d, T, v)
    V = np.array(V)
    q = np.percentile(V, [2.5, 50, 97.5], axis=0)
    print("6000 choices of twelve, off %s: 95 in a hundred of them lie at 4 letters %.1f to %.1f, at 5 %.1f to %.1f, at 8 %.1f to %.1f; the proportion at 8 from %.2f to %.2f" % (how, q[0, 0], q[2, 0], q[0, 1], q[2, 1], q[0, 2], q[2, 2], q[0, 5], q[2, 5]))
    print("   nearest to main's 5.6, 3.5, 2.3: %s; %s; proportions %s" % (sorted(best[1]), ", ".join("%.2f" % x[0] for x in best[2]), ", ".join("%.3f" % x[1] for x in best[2])))
    got[how] = best[0]
low = [s for s in sorted(S, key=lambda s: (s[0] + abs(s[1]), -s[1], s[0]))][:12]
print("the twelve with the fewest letters %s: %s" % (low, line(low, "against each")))
good = min(got.values()) < 0.1
print("SOME CHOICE OF TWELVE GIVES MAIN'S THREE NUMBERS TO 0.1:", good)
sys.exit(0 if good else 1)
