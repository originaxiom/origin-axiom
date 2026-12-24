"""The hands of all closed runs at once, nothing picked. A run of size n with an odd number of swaps is w P, w a word of n letters L, R (P L = R P),
so there are 2^n of them, counted with their starting points. At the common point the moves lift to the binary octahedral group; the hand of
w P is the sign of tr(U_w U_P), nothing if the trace is 0. The lifts of L, R, P are fixed up to one sign for {L, R} and one for P, so the
hands of two runs of one size compare without a choice. N(n) = right minus left over all runs, exactly. No data."""
from fractions import Fraction as Fr
from collections import Counter
import numpy as np
import common_point as cp
uP = cp.lift("P"); uL = cp.lift("L"); uR = uP @ uL @ np.linalg.inv(uP)            # the swap carries L to R
assert min(np.abs(uR - s * cp.lift("R")).max() for s in (1, -1)) < 1e-9
W = uL + uR; print("on the doublet: L + R has eigenvalues", np.round(np.linalg.eigvals(W), 6), "= +-sqrt2 +- i, modulus", round(abs(np.linalg.eigvals(W)[0]), 6), "= sqrt3; commutes with the swap: %.0e" % np.abs(W @ uP - uP @ W).max())
key = lambda U: tuple(np.round(U.ravel(), 5) + 0.0)
cur = {key(np.eye(2, dtype=complex)): (np.eye(2, dtype=complex), 1)}; seq, wal = [], []
for n in range(1, 41):
    new = {}
    for U, c in cur.values():
        for g in (uL, uR):
            V = U @ g; k = key(V); new[k] = (V, new.get(k, (V, 0))[1] + c)
    cur = new; right = left = none = 0
    for U, c in cur.values():
        t = np.trace(U @ uP); assert abs(t.imag) < 1e-9
        if t.real > 1e-9: right += c
        elif t.real < -1e-9: left += c
        else: none += c
    assert right + left + none == 2 ** n; seq.append(right - left); wal.append(Fr(none, 2 ** n))
print("elements reached:", len(cur)); print("N(n), n = 1..20:", seq[:20]); print("share with no hand, n = 1..12:", [str(x) for x in wal[:12]])
print("N(n)/2^n:", ["%.4f" % (x / 2 ** (i + 1)) for i, x in enumerate(seq[:16])])
r2 = np.sqrt(2)                                                                  # the closed form, from the three spin characters
def closed(n): return -((5 + 3 * r2) / 6 * ((r2 + 1j) ** n).imag + (5 - 3 * r2) / 6 * ((-r2 + 1j) ** n).imag + (1j ** n).imag / 3)
print("closed form against the count, n = 1..30: largest relative miss %.0e" % max(abs(closed(k + 1) - x) / 3 ** ((k + 1) / 2) for k, x in enumerate(seq[:30])))
print("the turn per move: %.6f degrees = arctan(1/sqrt2); the shrink per move: %.6f = sqrt3/2" % (np.degrees(np.angle(r2 + 1j)), np.sqrt(3) / 2))
print("group algebra: rates of L + R on the spin side")
el = [U for U, _ in cur.values()]; G = {key(np.eye(2, dtype=complex)): np.eye(2, dtype=complex)}; todo = list(G.values())
while todo:
    x = todo.pop()
    for g in (uL, uR, uP):
        y = x @ g
        if key(y) not in G: G[key(y)] = y; todo.append(y)
idx = {k: i for i, k in enumerate(G)}; M = np.zeros((len(G), len(G)))
for k, U in G.items():
    for g in (uL, uR): M[idx[key(U @ g)], idx[k]] += 1
Z = np.zeros_like(M); 
for k, U in G.items(): Z[idx[key(-U)], idx[k]] = 1
odd = (np.eye(len(G)) - Z) / 2; ev = np.linalg.eigvals(odd @ M @ odd); ev = ev[abs(ev) > 1e-6]
print("  order of the group with signs: %d; eigenvalues on the spin side:" % len(G), Counter(str(np.round(complex(round(x.real, 4), round(x.imag, 4)), 4)) for x in ev))
