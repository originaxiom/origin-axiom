#!/usr/bin/env python3
"""What stands if nothing is chosen? Words only: two records x, y, a run f of odd determinant, T T = 1. No space, no lengths, no direction. numpy. python3 unchosen.py
A label is a phase on each record that the run leaves as it is. For each label: what is constant (degree 0) and what is a step told by its values on the records, up to a trivial one (degree 1)."""
import itertools, cmath, numpy as np
from collections import Counter
def inv(w): return tuple(-c for c in reversed(w))
def red(w):
    o = []
    for c in w:
        if o and o[-1] == -c: o.pop()
        else: o.append(c)
    return tuple(o)
def app(f, w): return red(tuple(d for c in w for d in (f[c] if c > 0 else inv(f[-c]))))
Lm, Pm = {1: (1,), 2: (2, 1)}, {1: (2,), 2: (1,)}
def run(a):
    f = {1: (1,), 2: (2,)}
    for k in a:
        for g in [Lm] * k + [Pm]: f = {i: app(f, g[i]) for i in (1, 2)}
    return f
def fox(w, c):
    s, o = 1, [0, 0]
    for q in w:
        i = abs(q) - 1
        if q > 0: o[i] += s; s *= c[i]
        else: s /= c[i]; o[i] -= s
    return o, s
def name(a): return "".join("L" * k + "P" for k in a)
def labels(f, t):                                           # phases of order dividing t (their number is |det(H - 1)| = t)
    z = [cmath.exp(2j * cmath.pi * k / t) for k in range(t)]; return [(p, q) for p in z for q in z if abs(fox(f[1], (p, q))[1] - p) < 1e-9 and abs(fox(f[2], (p, q))[1] - q) < 1e-9]
def stands(f, c):
    triv = abs(c[0] - 1) + abs(c[1] - 1) < 1e-9; f2 = {i: app(f, f[i]) for i in (1, 2)}; K = np.array([np.array(fox(f2[i], c)[0]) - np.eye(2)[i - 1] for i in (1, 2)]); T = np.array([fox(f[i], c)[0] for i in (1, 2)])
    u, s, vh = np.linalg.svd(K); Z = vh[np.sum(s > 1e-7):].conj().T
    if triv: return 1, Z.shape[1], []
    b = np.array([c[0] - 1, c[1] - 1]); b = b / np.linalg.norm(b); Q = Z - np.outer(b, b.conj() @ Z); q, s, _ = np.linalg.svd(Q, full_matrices=False); q = q[:, s > 1e-7]; return 0, q.shape[1], [round(float(x.real), 6) for x in np.linalg.eigvals(q.conj().T @ T @ q)] if q.shape[1] else []
seen = Counter(); by = {}; bad = []
for k in (1, 3, 5):
    for a in itertools.product(range(1, 6), repeat=k):
        if sum(a) + k > 12 or min(a[i:] + a[:i] for i in range(k)) != a: continue
        f = run(a); ab = lambda w: np.array([w.count(1) - w.count(-1), w.count(2) - w.count(-2)]); t = int(ab(f[1])[0] + ab(f[2])[1]); lb = labels(f, t); r = [stands(f, c) for c in lb]; by[name(a)] = (t, len(lb), sum(x[0] + x[1] for x in r))
        if len(lb) != t or any((x[0], x[1]) not in ((1, 0), (0, 1)) or x[2] not in ([], [-1.0]) for x in r): bad.append(name(a))
print("histories tried: %d; on each the number of labels is its trace, and each label lets exactly one thing stand (the constant for no label, one step that T turns round for every other). Exceptions: %s" % (len(by), bad))
print("how many stand:", {n: v[2] for n, v in sorted(by.items(), key=lambda q: (q[1][0], len(q[0])))[:10]})
f = run((1, 1, 1)); lb = labels(f, 4); F = run((1,)); s = lambda c: tuple(int(round(x.real)) for x in c); print("three ticks: labels", [s(c) for c in lb], "; the single tick takes", {s(c): s((fox(F[1], c)[1], fox(F[2], c)[1])) for c in lb})
