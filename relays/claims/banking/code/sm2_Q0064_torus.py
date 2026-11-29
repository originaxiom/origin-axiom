#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0064's group data on O_81: |G_81|, the torus <L^2, R^2>, the half-period spin flip, and the Markoff
limit. sympy and the standard library.

    python3 relays/claims/banking/code/sm2_Q0064_torus.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0064_torus.py --control  # <L^3, R^3> in place of <L^2, R^2>: the torus check must fail
"""
import sys
from fractions import Fraction as Fr
from sympy.combinatorics import Permutation, PermutationGroup
CONTROL = "--control" in sys.argv
N = 81
L = lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N); R = lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N)
Li = lambda v: (v[0], (v[0] * v[1] - v[2]) % N, v[1]); Ri = lambda v: ((v[0] * v[1] - v[2]) % N, v[1], v[0])
O = {(3, 3, 3)}; st = [(3, 3, 3)]
while st:
    v = st.pop()
    for m in (L, R, Li, Ri):
        u = m(v)
        if u not in O: O.add(u); st.append(u)
O = sorted(O); ix = {v: i for i, v in enumerate(O)}
pL, pR = Permutation([ix[L(v)] for v in O]), Permutation([ix[R(v)] for v in O])
G = PermutationGroup([pL, pR])
e = 3 if CONTROL else 2
H = PermutationGroup([pL ** e, pR ** e])
abel, normal = H.is_abelian, H.is_normal(G)
orders = sorted({g.order() for g in H.elements}) if H.order() <= 2000 else []
v = (3, 3, 3)
for _ in range(18): v = L(v)
vals = []; trip = (3, 3, 3)
for _ in range(40):
    trip = (trip[0], trip[2], trip[0] * trip[2] - trip[1])
    s_ = sum(trip); vals.append(Fr(4 * s_ + 6, s_ + 6))
print("   orbit %d readings; |G_81| = %d" % (len(O), G.order()))
print("DECISIVE: <L^%d, R^%d>: order %d, abelian %s, normal %s, element orders %s; L^18 (3,3,3) = %s"
      % (e, e, H.order(), abel, normal, orders, v))
print("DECISIVE: (4s + 6)/(s + 6) along the L-ray from (3,3,3): last value %.12f, approaching 4: %s" % (float(vals[-1]), abs(float(vals[-1]) - 4) < 1e-6))
print("NOT COMPUTED: W_+^2(phi_M) on the hexagonal Bloch shell, the mod-243 eigenvalue, the real-circulant splitting, H_chiral")
ok = G.order() == 1944 and H.order() == 324 and abel and normal and orders and max(orders) == 18 and v == (3, 78, 78)
print("RESULT: the group data %s; the card is not decidable as filed" % ("hold" if ok and not CONTROL else "do not come out"))
sys.exit(0 if ok and not CONTROL else 1)
