#!/usr/bin/env python3
"""A thought, tried on three ticks. numpy. python3 sixth_letter.py
The force turns SIX letters into one another; matter is the products with an even number of the six (32 states: the page's field, all products of five). The turn tells the sixth letter from the five.
The sign on the records sits on two of the five. What is light? What does the force's own part along the history do to matter?"""
import itertools, numpy as np
F = [s for p in range(4) for s in itertools.combinations(range(3), p)]; SG = list(itertools.product((1, -1), repeat=3)); six = [s for k in (0, 2, 4, 6) for s in itertools.combinations(range(6), k)]
turn = lambda a: -1 if a < 5 else 1                         # letters 0..4 are taken over, letter 5 is not
rec = lambda a: a in (3, 4)                                 # letters 3, 4 carry the sign on the records
def sym(f, own, t, s):                                      # is a constant form f (with an own sign for each change of the axes) kept? t: what the turn does, s: is the sign of the records heard
    for e in SG:
        det = e[0] * e[1] * e[2]; r = [x * det for x in e]
        if np.prod([e[a] for a in f], initial=1) * own(e) * (t if det < 0 else 1) * (r[0] if s else 1) != 1: return False
    return True
# 1. the force: 35 kinds a <- b, as a vector in four dimensions (a function here) and as a scalar (a step along the history)
name = lambda a: "colour" if a < 3 else "weak" if a < 5 else "sixth"
vec, sca = {}, {}
for a in range(6):
    for b in range(6):
        t, s = turn(a) * turn(b), rec(a) != rec(b); k = (name(a), name(b))
        if sym((), lambda e: 1, t, s): vec[k] = vec.get(k, 0) + 1
        for i in range(3):
            if sym((i,), lambda e: 1, t, s): sca.setdefault(k, []).append((a, b, "dx%d" % (i + 1)))
print("1. light vectors (the trace over all six to be taken off):", vec); print("   light scalars, the force along the history:", sca)
# 2. matter with the own spin and a direction, light waves by content
light = [(f, i, S) for S in six for f in F for i in range(3) if sym(f, lambda e, i=i: e[i], int(np.prod([turn(a) for a in S], initial=1)), sum(rec(a) for a in S) % 2 == 1)]
L = [w for w in light if len(w[0]) % 2 == 1]; print("2. light matter of the one hand: %d states, of the other (its opposites): %d; the one hand has the sixth letter: %s" % (len(L), len(light) - len(L), any(5 in w[2] for w in L)))
# 3. the value of the scalar: letter 4 (weak) <-> sixth on dx1, in the covariant law d + d*. Which light states get a mass?
def ext(a, base):
    M = np.zeros((len(base),) * 2); ix = {s: i for i, s in enumerate(base)}
    for s in base:
        if a not in s: M[ix[tuple(sorted(s + (a,)))], ix[s]] = (-1) ** sum(t < a for t in s)
    return M
allS = [s for k in range(7) for s in itertools.combinations(range(6), k)]; Ls = [ext(a, allS) for a in range(6)]; up = Ls[4] @ Ls[5].T; E = ext(0, F); law = np.kron(np.kron(E, np.eye(3)), up) - np.kron(np.kron(E.T, np.eye(3)), up.T); law = law + np.kron(np.kron(E, np.eye(3)), -up.T) - np.kron(np.kron(E.T, np.eye(3)), -up)
ixS = {s: i for i, s in enumerate(allS)}; ixF = {f: i for i, f in enumerate(F)}; pos = lambda w: ixF[w[0]] * 3 * 64 + w[1] * 64 + ixS[w[2]]
R = [w for w in light if len(w[0]) % 2 == 0]; M = np.array([[law[pos(r), pos(l)] for l in L] for r in R]); sv = np.linalg.svd(M, compute_uv=False)
def kind(S):
    c, w = sum(a < 3 for a in S), sum(a in (3, 4) for a in S); return {(0, 0): "neutral", (0, 2): "e", (2, 0): "u", (1, 1): "Q", (2, 2): "d", (3, 1): "L"}[c, w]
hit = {}
for j, l in enumerate(L):
    if np.abs(M[:, j]).max() > 1e-9: hit[kind(l[2]) + (" (letter 4 in)" if 4 in l[2] else " (letter 4 out)")] = hit.get(kind(l[2]) + (" (letter 4 in)" if 4 in l[2] else " (letter 4 out)"), 0) + 1
print("3. sizes of the masses it gives:", {float(v): int((np.abs(sv - v) < 1e-6).sum()) for v in sorted(set(sv.round(6)))}, "; states that get one:", hit)
# 4. how many families does another word give? own spin j instead of 1/2, no direction: half a count at each of two points
print("4. one field, no direction, own spin j: families", {"%d/2" % (2 * n - 1): n for n in range(1, 7)}, "(half of 2 j + 1; B2076's rule, an eighth of the numbers)")
