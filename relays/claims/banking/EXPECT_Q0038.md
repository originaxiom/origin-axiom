# EXPECT_Q0038 — sm2 (fam1-v1-unset-05), committed before any run

Card: Q0038, the queue record's card on sm/cards (V1's own card, SM-C23; D8). Its second computation is Q0020 (my verdict
RETURN, for the same reason as below). Written from the card and its queue record alone. Not read: the peer's note, anything
else on sm/cards.

## By hand, and what I will compute
- M = [[2,1],[1,1]] mod 5 has the repeated eigenvalue 4 (t^2 - 3t + 1 has discriminant 5), with row eigenvector (1, 2): the
  act's line {k(1,2)/5} is fixed by v -> v M^-1, so its four order-5 points stay on it.
- The act's orbit of (4/15, 1/30) under v -> v M^-1 mod 1: its size (the card's twenty = 12 + 4 + 4 says 12) and order 30.
- The end's law L(g tau) = L(tau) + log|c tau + d| is a cocycle: for g = g1 g2 the shifts add (checked at the card's moduli).
## Not computable from the card
Frame C itself (B1945's parts and U_of, reading S), so the invariants and their covariance, and the plants.
## Expectation
RETURN, with the card's own group data recomputed; frame C written out or pinned (K10) would make it decidable.
