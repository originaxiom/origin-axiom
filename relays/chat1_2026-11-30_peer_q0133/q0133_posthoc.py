#!/usr/bin/env python3
"""Post hoc, outside the verdict (after run 2): F5's count for the vev set {N} in R^6 is 1 here against the card's 20.
This prints, as information only, the matter parity found (solved directly), the count with the commuting rows left out,
and the number of weights the parity is constrained on. Uses the check's own functions.

    python3 relays/chat1_2026-11-30_peer_q0133/q0133_posthoc.py
"""
import itertools
import pathlib
import sys
from fractions import Fraction as Fr

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import q0133_check as C  # noqa: E402

W27 = C.W27
psi = (4, 3, 5, 6, 4, 2)
chi = (0, 5, 3, 6, 4, 2)
Y = (0, 0, Fr(-1, 2), -1, Fr(-2, 3), Fr(-1, 3))
groups = {}
for m in W27:
    groups.setdefault((C.dot(m, Y), C.dot(m, psi), C.dot(m, chi)), []).append(m)
mult = {n: groups.get((v[3], v[4], v[5]), []) for n, v in C.MAIN.items()}
odd, even = ['Q', 'u^c', 'd^c', 'L', 'e^c'], ['H_u', 'H_d']
wN = (1, 0, 0, 0, 0, 0)
rows, tg = [], []
for n in odd + even:
    for w in mult[n]:
        rows.append([int(x) for x in w])
        tg.append(Fr(1, 2) if n in odd else Fr(0))
rows.append(list(wN))
tg.append(Fr(0))
print("constrained weights: %d (plus the vev)" % (len(rows) - 1))
print("count without the commuting rows: %s" % C.count_solutions(rows, tg))
full = rows + [[int(x) for x in C.A.row(j)] for j in (2, 4, 5)]
print("count with them: %s" % C.count_solutions(full, tg + [Fr(0)] * 3))
# the solution, by search over (1/6) Z^6 / Z^6 (denominators of the weights' dual are at most 6 here)
for h in itertools.product(range(12), repeat=6):
    x = [Fr(k, 12) for k in h]
    if all(((sum(Fr(r[i]) * x[i] for i in range(6)) - t) % 1) == 0 for r, t in zip(full, tg + [Fr(0)] * 3)):
        print("a matter parity for {N}: x = %s" % [str(v) for v in x])
        break
