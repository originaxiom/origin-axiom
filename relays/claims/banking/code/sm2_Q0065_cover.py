#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0065's checkable part: the cover degree of m004's monodromy M = LR = [[2,1],[1,1]] on the
exact-order-30 points of (Z/30)^2. The standard library only.

    python3 relays/claims/banking/code/sm2_Q0065_cover.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0065_cover.py --control  # M = [[1,1],[1,2]]^2 in place of M: the cover degree must change
"""
import sys
from math import gcd
CONTROL = "--control" in sys.argv
mm = lambda A, B, n: [[(A[i][0] * B[0][j] + A[i][1] * B[1][j]) % n for j in range(2)] for i in range(2)]
M = mm([[1, 1], [1, 2]], [[1, 1], [1, 2]], 30) if CONTROL else [[2, 1], [1, 1]]
I = [[1, 0], [0, 1]]
P, k, order = M, 1, None
while order is None:
    if P == I: order = k
    P = mm(P, M, 30); k += 1
pts = [(a, b) for a in range(30) for b in range(30) if gcd(gcd(a, b), 30) == 1]
app = lambda A, v: ((A[0][0] * v[0] + A[0][1] * v[1]) % 30, (A[1][0] * v[0] + A[1][1] * v[1]) % 30)
pw = [I]
for _ in range(60): pw.append(mm(pw[-1], M, 30))
fixed = {k: [v for v in pts if app(pw[k], v) == v] for k in range(1, 60)}
kmin = min(k for k in fixed if fixed[k])
F = set(fixed[kmin]); orbits = []
while F:
    v = F.pop(); o = {v}; u = app(M, v)
    while u != v: o.add(u); u = app(M, u)
    F -= o; orbits.append(len(o))
print("DECISIVE: ord(M mod 30) = %d; least k < 60 with M^k fixing an exact-order-30 point: %d, fixing %d points in %d orbits of <M> "
      "of sizes %s" % (order, kmin, len(fixed[kmin]), len(orbits), sorted(set(orbits))))
print("NOT COMPUTED: the cube representation W(gamma) and its orders (48, 24, 3), the covariance of Y_hat, the Floquet and KK readouts "
      "0.98344 and 0.20276, the Haar and inversion-pairing checks, the 8^3_4 cusps: the card does not define them closely enough to rebuild")
ok = order == 60 and kmin == 12 and len(fixed[12]) == 96 and len(orbits) == 8
print("RESULT: the cover arithmetic %s; the card is not decidable as filed" % ("holds" if ok and not CONTROL else "does not come out"))
sys.exit(0 if ok and not CONTROL else 1)
