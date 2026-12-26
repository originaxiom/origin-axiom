"""M117: the letters' scalars, terms by how often each kind and its opposite comes; which of the three phases of the kinds the terms fix"""
import itertools
import numpy as np
from count import V, neg, add, ext, minus, norm, tens, bar, fbar, r45, r15b, sgn, rho
G = 26
def arr(ws, s=1):
    A = np.zeros((G,) * 4)
    for w in ws: w = w if len(w) == 4 else norm(w); A[tuple(s * x for x in w)] += 1
    return A
inv = lambda A: sum(sgn(p) * A[norm(tuple(rho[p[i]] - rho[i] for i in range(5)))] for p in itertools.permutations(range(5)))
kinds = [[norm(w) for w in fbar], r45, r15b]; H = []
for ws in kinds:
    for s in (1, -1):
        p = [None] + [np.fft.fftn(arr(ws, s * k)) for k in range(1, 5)]; h = [np.ones_like(p[1])]
        for n in range(1, 5): h.append(sum(p[k] * h[n - k] for k in range(1, n + 1)) / n)
        H.append(h)
tot, ch = {}, set()
for e in itertools.product(range(5), repeat=6):
    if not 1 <= sum(e) <= 4: continue
    A = np.ones((G,) * 4, complex)
    for h, n in zip(H, e): A = A * h[n]
    m = int(round(inv(np.fft.ifftn(A).real)))
    if m: tot[sum(e)] = tot.get(sum(e), 0) + m; q = (e[0] - e[1], e[2] - e[3], e[4] - e[5]); ch.add(q)
print("terms by order:", tot, "| sum", sum(tot.values())); r = np.linalg.matrix_rank(np.array(sorted(ch))); print("phases of the three kinds that the terms fix:", r, "| so books have", sum(tot.values()) + 2 - r, "numbers for the force and the letters' scalars, the force's strength and angle among them")
