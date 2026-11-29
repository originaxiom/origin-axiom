#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): what card Q0036 (SM-R612b; my Q0024 code, written out again) lets a banking seat check without frame A: the algebraic identity that caps the
Jacobian rank, the value of D on the base line under the card's definition, and the counting of the menu of lines. sympy and
the standard library.

    python3 relays/claims/banking/code/sm2_Q0036_algebra.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0036_algebra.py --control  # c scaling m1/m3 by c (not 1/c): the identity must fail
"""
import sys
from fractions import Fraction as Fr
import sympy as sp

CONTROL = "--control" in sys.argv
c, x, y = sp.symbols("c x y", positive=True)          # x = (m2/m3)_d, y = (m1/m3)_d on the base line
e23, e13 = c * x, (c * y if CONTROL else y / c)       # lepton ratios after c
d12, d23 = sp.log(y / x), sp.log(x)
l12, l23 = sp.log(e13 / e23), sp.log(e23)
ident = sp.simplify(sp.expand_log((l12 - d12) + 2 * (l23 - d23), force=True))
D_as_written = sp.simplify(c ** 2 * (e23 / x) * (y / e13))
D_without = sp.simplify((e23 / x) * (y / e13))
print("DECISIVE: (ln(m1/m2)_e - ln(m1/m2)_d) + 2 (ln(m2/m3)_e - ln(m2/m3)_d) on the base line = %s" % ident)
print("DECISIVE: D on the base line: as the card writes it, c^2 (ratio)(ratio) = %s; the two ratios alone = %s" % (D_as_written, D_without))
lines = [(Fr(j, 10), Fr(k, 10)) for j in range(10) for k in range(10) if (j, k) != (0, 0)]
unsigned = {min(v, ((-v[0]) % 1, (-v[1]) % 1)) for v in lines}
print("DECISIVE: the menu of lines: %d, unsigned pairs %d" % (len(lines), len(unsigned)))
print("NOT COMPUTED: frame A (B1838's channel norms, B1726's coupling, B1840's L_2, B1842's instrument), so the five image "
      "counts [5, 10, 51, 7, 3], the Jacobian ranks and the plants")
ok = ident == 0 and len(lines) == 99 and len(unsigned) == 51 and not CONTROL
print("RESULT: the algebra and the counting %s; D = c^2 only without the leading c^2 of the card's definition; the card is not "
      "decidable as filed" % ("hold" if ok else "do not come out"))
sys.exit(0 if ok else 1)
