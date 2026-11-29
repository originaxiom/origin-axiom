#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0065: an own check of the card's defined arithmetic, sharing nothing with the
producer's code. M = L R = [[2, 1], [1, 1]] acting on (Z/30)^2: its order mod 30; the exact-order-30 points (gcd of the
coordinates with 30 equal to 1); the least k < 60 with M^k fixing one of them; how many it fixes; their orbits under <M>.
Frame C's W(gamma), Y_hat and the readouts are not defined on the card and are not recomputed.
    python3 relays/claims/banking/q0065_own.py                 the decisive run
    python3 relays/claims/banking/q0065_own.py --plant-rl      the failing control: M = R L^2 in place of L R
Exit 0 when the values come out as the card states; 1 otherwise."""
import sys
from math import gcd

ARGS = sys.argv[1:]
if ARGS not in ([], ["--plant-rl"]):
    print("usage: no argument, or --plant-rl"); sys.exit(2)
M = ((3, 2), (1, 1)) if ARGS == ["--plant-rl"] else ((2, 1), (1, 1))
N = 30
ok = True
def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got))
    if not good:
        ok = False
mm = lambda A, B: tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) % N for j in range(2)) for i in range(2))
act = lambda A, v: ((A[0][0] * v[0] + A[0][1] * v[1]) % N, (A[1][0] * v[0] + A[1][1] * v[1]) % N)
I = ((1, 0), (0, 1))
P, order = M, 1
while P != I:
    P = mm(P, M); order += 1
pts = [(a, b) for a in range(N) for b in range(N) if gcd(gcd(a, b), N) == 1]
Mk, kmin = I, None
for k in range(1, 60):
    Mk = mm(Mk, M)
    fixed = [v for v in pts if act(Mk, v) == v]
    if fixed:
        kmin = k
        break
seen, orbits = set(), []
for v in fixed:
    if v in seen:
        continue
    o, w = [], v
    while w not in seen:
        seen.add(w); o.append(w); w = act(M, w)
    orbits.append(len(o))
show("M mod 30: order; exact-order-30 points; the least k < 60 with M^k fixing one; how many it fixes; orbits under <M>",
     (order, len(pts), kmin, len(fixed), sorted(orbits)),
     (order, kmin, len(fixed), len(orbits)) == (60, 12, 96, 8))
sys.exit(0 if ok else 1)
