#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): the lattice data of card Q0048 checked against each other: the Gram matrices, the quadratic forms, the
dual coset vectors, the discriminants, and h(-15) = 2 by reduced forms. The standard library only. The Weil-theta matrices, J,
the E_8 group, the F_25 Markoff variety and the Galois seam are not computed.

    python3 relays/claims/banking/code/sm2_Q0048_lattice.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0048_lattice.py --control  # the card's Gram [[2,1],[1,4]] taken as right: Q must not match
"""
import sys
from fractions import Fraction as Fr
from math import gcd
CONTROL = "--control" in sys.argv
def form_of(G): return (Fr(G[0][0], 2), Fr(G[0][1] + G[1][0], 2), Fr(G[1][1], 2))     # Q = a u^2 + b uv + c v^2 = (1/2) x G x^T
def inv(G):
    d = G[0][0] * G[1][1] - G[0][1] * G[1][0]
    return [[Fr(G[1][1], d), Fr(-G[0][1], d)], [Fr(-G[1][0], d), Fr(G[0][0], d)]], d
card_Q = (1, 1, 4)
G_card = [[2, 1], [1, 4]]; G_fix = [[2, 1], [1, 8]]
for name, G in (("the card's Gram [[2,1],[1,4]]", G_card), ("Gram [[2,1],[1,8]]", G_fix)):
    a, b, c = form_of(G); Gi, d = inv(G)
    print("   %s: Q = %s u^2 + %s uv + %s v^2, discriminant %s, det %d, dual of e_2: (%s, %s)" % (name, a, b, c, b * b - 4 * a * c, d, Gi[1][0], Gi[1][1]))
a, b, c = form_of(G_card if CONTROL else G_fix); Gi, d = inv(G_card if CONTROL else G_fix)
match_Q = (a, b, c) == card_Q
match_coset = (Gi[0][1] % 1, Gi[1][1] % 1) == (Fr(-1, 15) % 1, Fr(2, 15)) or (Gi[1][0], Gi[0][0]) == (Fr(-1, 15), Fr(8, 15))
print("DECISIVE: the card's Q = u^2 + uv + 4v^2 and cosets j (8/15, -1/15) match Gram [[2,1],[1,%d]]: %s, %s; the card's Gram "
      "[[2,1],[1,4]] gives Q = u^2 + uv + 2v^2 (discriminant -7)" % (G_card[1][1] if CONTROL else 8, match_Q, match_coset))
red = [(A, B, C) for A in range(1, 8) for B in range(-A + 1, A + 1) for C in range(A, 20)
       if B * B - 4 * A * C == -15 and gcd(gcd(A, abs(B)), C) == 1 and not (B < 0 and (A == C or abs(B) == A))]
Gp = [[4, 1], [1, 4]]; ap, bp, cp = form_of(Gp)
print("DECISIVE: reduced primitive forms of discriminant -15: %s (h(-15) = %d); L'_15's Gram [[4,1],[1,4]] gives %s u^2 + %s uv + %s v^2"
      % (red, len(red), ap, bp, cp))
print("NOT COMPUTED: the CRT Weil-theta matrices and J, the SL(2, F_3) and Heisenberg operators, the E_8 group of order 156 000, "
      "the F_25 Markoff variety and the B704 Galois seam")
ok = match_Q and match_coset and len(red) == 2 and (ap, bp, cp) == (2, 1, 2)
print("RESULT: the lattice data %s with Gram [[2,1],[1,8]] and not with the card's [[2,1],[1,4]]; the card is not decidable as filed"
      % ("agree" if ok else "do not agree"))
sys.exit(0 if ok else 1)
