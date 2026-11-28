#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): what card Q0044 fixes without frame C: B1977's 96 points as the order-30 points whose 5-part lies on
the act's line, and the count of the card's 16 (five slow points and every eighth). The standard library only. Frame C and
the second assembly are not computed.

    python3 relays/claims/banking/code/sm2_Q0044_points.py            # the counts
    python3 relays/claims/banking/code/sm2_Q0044_points.py --control  # the line taken as every non-vertical 5-part: 96 must fail
"""
import sys
from math import gcd
CONTROL = "--control" in sys.argv
pts = [(A, B) for A in range(30) for B in range(30) if 30 // gcd(30, gcd(A, B)) == 30]
def on_line(v):
    x, y = (6 * v[0]) % 30 // 6, (6 * v[1]) % 30 // 6
    if (x, y) == (0, 0): return False
    return x != 0 if CONTROL else (x != 0 and (y - 2 * x) % 5 == 0)
line = [v for v in pts if on_line(v)]
every8 = len(range(0, len(line), 8))
print("DECISIVE: order-30 points with the 5-part on the act's line {k(1,2)/5}: %d; every eighth of them: %d; with five slow points: "
      "%d, so the card's 16 needs %d of the slow points among the every-eighth" % (len(line), every8, every8 + 5, every8 + 5 - 16))
print("NOT COMPUTED: frame C and the second assembly (B1940's frame_mp, B1919's F_u, B1927's end, the triplet's q-series), so the "
      "rates and least diagonals at the 16 points")
ok = len(line) == 96 and every8 == 12
print("RESULT: the card's counting %s; the card is not decidable as filed" % ("holds" if ok else "does not come out"))
sys.exit(0 if ok else 1)
