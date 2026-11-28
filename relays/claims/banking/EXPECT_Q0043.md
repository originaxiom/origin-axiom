# EXPECT_Q0043 — sm2 (fam1-v1-unset-05), committed before any run

Card: Q0043, the queue record's card on sm/cards (V1's own card, SM-R610; D8). Its second computation is part of Q0021 (my
verdict RETURN, sealed). Written from the card and its queue record alone. Not read: the peer's note, anything else on sm/cards.

## By hand
- rho(S) = zeta_8 P, P^2 = I, so rho(S)^2 = i I; chi_eta^r(S)^2 = e^(-pi i r/2); weight 3/2 needs rho'(S)^2 = e^(-3 pi i/2) = i, so
  the allowed r are r = 0 mod 4: {0, 4, ..., 20}.
- det(rho (x) chi_eta^(r+m)) = det(rho) chi_eta^(3(r+m)); with det rho = chi_eta^c0, admissible iff c0 + 3(r + m) = 0 mod 24. I
  will compute c0 (Q0021's card says 9). Then for m = 24n: c0 + 3r = 0 mod 24 has no solution with r = 0 mod 4 if c0 = 9.
- K2: the 27 has (SU(3), SU(2), dim) weights (6, 6, 27) and the 16 has (4, 4, 16) (counting triplets and doublets in the
  standard branchings): the 27's anomaly vanishes iff c = 0 mod 8, which on the c reachable here (multiples of 3) is c = 0
  mod 24; the 16's vanishes at c = 0 mod 6.
## What I will compute
c0; the allowed r; admissibility of every m = 24n, |n| <= 1, for every allowed r; C8's count chi_(3/2+12n)(rho) by the card's
formula for n = 0..4 (expected 3n) and its equality with -I(0, 0, 24n) (W134 with no puncture condition, the unit chi_eta^24
trivial); K2's vanishing set for the 27 and the 16 with the weights above (from the branchings, not from E8's roots).
Not computable from the card: the puncture conditions V2, V4, L6 ("B1641's float pieces"), so the index with conditions,
"three chiral 27s at some admissible |m| < 17" and the floor 17/24.
## Expectation
RETURN with those parts recomputed (REFUSE if they differ).
