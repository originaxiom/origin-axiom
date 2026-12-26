#!/usr/bin/env python3
"""M60, question 3: a surface that can be bent. The surface with one hole, whose ways round are a and b (undone: A, B). numpy. python3 bend.py
Two even curvings of it, told by the traces of a, b, ab with x x + y y + z z = x y z. For each: take all rings up to a trace, count how often they cross a few, and lay that beside the length."""
import numpy as np, sys
from multiprocessing import Pool
INV = {"a": "A", "b": "B", "A": "a", "B": "b"}; ORD = {c: i for i, c in enumerate("abAB")}
cyc = lambda x, y, z: (ORD[y] - ORD[x]) % 4 < (ORD[z] - ORD[x]) % 4
inv = lambda w: "".join(INV[c] for c in reversed(w))
def cross(u, v):                                            # crossings of the rings u and v: lifts through a common place, each common stretch once, both senses of v
    tot = 0; n = len(u)
    for sense, w in enumerate((v, inv(v))):
        m = len(w)
        for i in range(n):
            p, r = INV[u[i - 1]], u[i]
            for j in range(m):
                q, s = INV[w[j - 1]], w[j]
                if p == q: continue
                if r != s:
                    if sense == 0 and len({p, q, r, s}) == 4: tot += cyc(p, q, r) != cyc(p, s, r)
                    continue
                k = 1
                while u[(i + k) % n] == w[(j + k) % m] and k <= n * m + n + m: k += 1
                if k > n * m + n + m: continue
                f, l = r, INV[u[(i + k - 1) % n]]; tot += cyc(f, p, q) == cyc(l, u[(i + k) % n], w[(j + k) % m])
    return tot
def rep(x, y, z):                                           # matrices with these traces and a commutator of trace -2
    A = np.array([[x, -1.], [1., 0.]]); t = (z + np.sqrt(complex(z * z - 4))) / 2; t = t.real; B = np.array([[0., t], [-1 / t, y]]); return A, B
def rings(A, B, cut, far):
    """all rings of trace up to cut: every word whose matrix has no entry sum of squares above far^2 on the way, closed to a ring; far is raised until nothing new comes"""
    g = {"a": A, "b": B, "A": np.linalg.inv(A), "B": np.linalg.inv(B)}; g = {c: tuple(m.ravel()) for c, m in g.items()}; out = {}; st = [("", (1., 0., 0., 1.))]
    while st:
        w, (p, q, r, s) = st.pop()
        for c, (e, f, h, k) in g.items():
            if w and c == INV[w[-1]]: continue
            M = (p * e + q * h, p * f + q * k, r * e + s * h, r * f + s * k)
            if M[0] ** 2 + M[1] ** 2 + M[2] ** 2 + M[3] ** 2 > far * far: continue
            v = w + c; st.append((v, M)); t = abs(M[0] + M[3])
            if 2.0001 < t <= cut and v[0] != INV[v[-1]]:
                x = min(min(y[i:] + y[:i] for i in range(len(y))) for y in (v, inv(v)))
                if x not in out and all(x != x[:d] * (len(x) // d) for d in range(1, len(x)) if len(x) % d == 0): out[x] = t
    return out
TEST = ("a", "b", "ab", "aB", "aab", "abAB" + "a", "aabb")
def work(v): return [cross(u, v) for u in TEST]
def one(arg):
    (x, y, z), cut = arg
    if z is None: z = (x * y - np.sqrt(x * x * y * y - 4 * (x * x + y * y))) / 2
    A, B = rep(x, y, z); R1 = rings(A, B, cut, 6 * cut); R = rings(A, B, cut, 12 * cut); g = {"a": A, "b": B, "A": np.linalg.inv(A), "B": np.linalg.inv(B)}
    def ln(u):
        P = np.eye(2)
        for c in u: P = P @ g[c]
        return 2 * np.arccosh(abs(np.trace(P)) / 2)
    l = np.array([ln(u) for u in TEST]); s = np.array([work(v) for v in R]).sum(0); q = s / l
    return "traces of a, b, ab: %.3f %.3f %.3f; rings up to trace %d: %d (with half the reach %d), the longest %d letters\n   lengths over that of a: %s\n   crossed over length, by that of a: %s" % (x, y, z, cut, len(R), len(R1), max(map(len, R)), (l / l[0]).round(3).tolist(), (q / q[0]).round(3).tolist())
if __name__ == "__main__":
    assert [cross("a", "b"), cross("a", "ab"), cross("ab", "aB"), cross("aab", "b"), cross("aab", "abb")] == [1, 1, 2, 2, 3]
    assert all(cross(u, "abAB") == 0 for u in ("a", "ab", "aab"))
    with Pool(4) as p:
        for o in p.map(one, [((3, 3, 3.), 110), ((3, 4, 6 - np.sqrt(11)), 110), ((3.5, 5, None), 110)], chunksize=1): print(o)
