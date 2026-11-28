#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): the parts of card Q0043 its own definitions fix: rho's determinant and the allowed twists, the
admissibility of whole units, C8's count chi_(3/2+12n)(rho) by the card's formula and W134's -I(0, 0, 24n), and K2's
vanishing sets. numpy and the standard library. The puncture conditions V2, V4, L6 are defined by reference and not computed.

    python3 relays/claims/banking/code/sm2_Q0043_weight.py            # the parts
    python3 relays/claims/banking/code/sm2_Q0043_weight.py --control  # P replaced by the identity: the count 3n must fail
"""
import cmath, math, sys
from fractions import Fraction as Fr
import numpy as np

CONTROL = "--control" in sys.argv
z8 = cmath.exp(2j * cmath.pi / 8)
P = np.eye(3, dtype=complex) if CONTROL else np.array([[0, 1, 0], [1, 0, 0], [0, 0, 1]], dtype=complex)
Linv = np.array([[1, 0, 0], [0, 0, 1], [0, -1, 0]], dtype=complex)
rS, rT = z8 * P, z8 * Linv
def chi(a):
    return cmath.exp(-1j * math.pi * a / 4), cmath.exp(2j * math.pi * a / 24)
def turns(M):
    ev = np.linalg.eigvals(M)
    out = 0.0
    for e in ev:
        t = (cmath.phase(e) / (2 * math.pi)) % 1
        if t > 1 - 1e-9: t = 0.0                        # a turn in [0, 1): an eigenvalue 1 has turn 0, not 0.999...
        out += t
    return out
def chi_k(S, T, k, d=3):
    return d + d * k / 12 - turns(cmath.exp(1j * math.pi * k / 2) * S) - turns(np.linalg.inv(cmath.exp(1j * math.pi * k / 3) * S @ T)) - turns(T)
detT = np.linalg.det(rT)
c0 = round((cmath.phase(detT) / (2 * math.pi) % 1) * 24) % 24          # det rho(T) = chi_eta(T)^c0
detS_ok = abs(np.linalg.det(rS) - chi(c0)[0]) < 1e-9
allowed = [r for r in range(0, 24, 4) if np.allclose((rS * chi(r)[0]) @ (rS * chi(r)[0]), cmath.exp(-1.5j * math.pi) * np.eye(3))]
adm_units = [(r, 24 * n) for r in allowed for n in (-1, 0, 1) if (c0 + 3 * (r + 24 * n)) % 24 == 0]
print("DECISIVE: det rho = chi_eta^%d (on S too: %s); allowed twists %s; whole units m = 24n admissible: %d" % (c0, detS_ok, allowed, len(adm_units)))
counts = [round(chi_k(rS, rT, 1.5 + 12 * n), 9) for n in range(5)]
w134 = [-(-round(chi_k(rS * chi(24 * n)[0], rT * chi(24 * n)[1], 1.5 + 12 * n), 9)) for n in range(5)]
print("DECISIVE: C8's count chi_(3/2+12n)(rho), n = 0..4: %s (3n: %s); W134's -I(0, 0, 24n): %s (the same: %s)"
      % (counts, counts == [3.0 * n for n in range(5)], w134, w134 == counts))
w27, w16 = (6, 6, 27), (4, 4, 16)
van = lambda w, c: all((x * c) % 24 == 0 for x in w)
reach = [c for c in range(24) if c % 3 == 0]
print("DECISIVE: K2 on the reachable c (multiples of 3): the 27's anomaly vanishes at %s; the 16's at %s"
      % ([c for c in reach if van(w27, c)], [c for c in reach if van(w16, c)]))
print("NOT COMPUTED: the puncture conditions V2, V4, L6 (B1641's float pieces), so the index with conditions, three chiral 27s "
      "below |m| = 17 and the floor 17/24; the weights of the 27 and 16 from E8's roots (I take them from the branchings)")
ok = c0 == 9 and detS_ok and allowed == [0, 4, 8, 12, 16, 20] and not adm_units and counts == [0.0, 3.0, 6.0, 9.0, 12.0] \
     and w134 == counts and [c for c in reach if van(w27, c)] == [0] and [c for c in reach if van(w16, c)] == [0, 6, 12, 18]
print("RESULT: the recomputed parts %s; the card is not decidable as filed" % ("hold" if ok else "do not come out"))
sys.exit(0 if ok else 1)
