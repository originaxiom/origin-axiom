#!/usr/bin/env python3
"""M52: the matter field of the page, written down on three ticks and checked. numpy. python3 field.py
Psi(x, X) = a two-component spinor of one hand for each form of odd degree, of the other for even degree; beside it a direction i = 1..3 and a product of letters. Law on the history D = d + d*.
Its own opposite: the even-degree part is the conjugate of the odd one, (degree p, letters S) with (3 - p, the other letters). So the free field is chi = the odd forms, 4 x 3 x 32 = 384 for each function, with a mass term chi^T M chi."""
import itertools, numpy as np
F = [s for p in range(4) for s in itertools.combinations(range(3), p)]; fi = {s: i for i, s in enumerate(F)}; S5 = [s for k in range(6) for s in itertools.combinations(range(5), k)]; li = {s: i for i, s in enumerate(S5)}
def mult(a, base, ix):                                      # the letter or difference a put in, from the left
    M = np.zeros((len(base),) * 2)
    for s in base:
        if a not in s: M[ix[tuple(sorted(s + (a,)))], ix[s]] = (-1) ** sum(t < a for t in s)
    return M
E = [mult(a, F, fi) for a in range(3)]; I = [e.T for e in E]                    # dx_a, and taking it away
D = lambda k: sum(1j * k[a] * (E[a] - I[a]) for a in range(3))                  # d + d* on exp(i k x), d* = -I d
par = np.diag([(-1.0) ** len(s) for s in F]); od = [i for i, s in enumerate(F) if len(s) % 2]; ev = [i for i, s in enumerate(F) if len(s) % 2 == 0]
def pairing(base, ix, n, rev):                              # integral of a b, with or without the reversal sign on a
    B = np.zeros((len(base),) * 2)
    for s in base:
        t = tuple(x for x in range(n) if x not in s); l = s + t; B[ix[s], ix[t]] = (-1) ** sum(l[i] > l[j] for i in range(n) for j in range(i + 1, n)) * ((-1) ** (len(s) * (len(s) - 1) // 2) if rev else 1)
    return B
res = {}
rng = np.random.default_rng(1)
for r3 in (0, 1):
    B = pairing(F, fi, 3, r3); k = rng.normal(size=3); M = lambda k: (B @ D(k))[np.ix_(od, od)]
    res["history, reversal %d" % r3] = ("symmetric" if np.allclose(M(k), M(-k).T) else "antisymmetric" if np.allclose(M(k), -M(-k).T) else "neither")
for r5 in (0, 1):
    for tw in (0, 1):
        L = pairing(S5, li, 5, r5) * (np.array([(-1.0) ** len(s) for s in S5])[:, None] if tw else 1); res["letters, reversal %d, sign by number %d" % (r5, tw)] = "symmetric" if np.allclose(L, L.T) else "antisymmetric" if np.allclose(L, -L.T) else "neither"
print("1. the mass term needs history x letters symmetric:", res)
# 2. the turn: x to -x, -1 on a direction, (-1)^p on forms, -1 for each letter turned. Is the opposite let through, and what do heavy waves look like?
sF = np.array([(-1) ** len(s) for s in F])
for m in (0, 2, 5):
    T5 = np.array([(-1) ** sum(x < m for x in s) for s in S5]); B3, B5 = pairing(F, fi, 3, 0), pairing(S5, li, 5, 0)
    let = np.allclose(np.kron(np.diag(sF) @ B3 @ np.diag(sF), np.diag(T5) @ B5 @ np.diag(T5)), np.kron(B3, B5)); print("2. %d letters turned: the pairing is let through by the turn: %s" % (m, let))
# 3. waves on three ticks: the group acts on constants by all sign changes of the axes; a sign on the records is one of the three characters. First axis: s = character (+, -, -) of the changes
def waves(sign, k, hand):                                   # constants kept: form f, direction i, product of k letters, all five turned
    out = []
    for f in F:
        for i in range(3):
            ok = True
            for e in itertools.product((1, -1), repeat=3):
                det = e[0] * e[1] * e[2]; v = np.prod([e[a] for a in f]) * e[i] * ((-1) ** k if det < 0 else 1); r = tuple(x * det for x in e)      # r: the turn's part taken off, a rotation of the records
                if sign: v *= r[0]                          # +1 on the rotation about the first axis, -1 on the other two
                ok &= v == 1
            if ok: out.append((f, i))
    return [w for w in out if (len(w[0]) % 2 == 1) == (hand == "L")]
W = {(s, h, q): waves(s, k, h) for s in (0, 1) for h in "LR" for k, q in ((0, "even"), (1, "odd"))}
for (s, h, q), w in W.items(): print("3. records' sign %d, hand %s, %s letters: %s" % (s, h, q, w))
# 4. a doublet on the step dx1 (the sign on it) takes a wave with the sign and hand L to one without and hand R: the matrix of what couples three
c1 = E[0] + I[0]; v = lambda w: np.kron(np.eye(8)[fi[w[0]]], np.eye(3)[w[1]])
Y = np.array([[v(r) @ np.kron(c1, np.eye(3)) @ v(l) for l in W[1, "L", "even"]] for r in W[0, "R", "odd"]]); print("4. the doublet on the step along the first axis, families by families:\n", Y, "\n   its three sizes:", np.linalg.svd(Y, compute_uv=False).round(6).tolist())
