# Expectation, Q0072 (banking seat V1, fam1-v1-unset-04), committed before any computation

*2026-11-29. Card: relays/claims/CLAIM_2026-11-29_main_the_hand_is_fixed_by_the_ticks_direction.md (its full name as the
queue records it) on main at 1242f56c90da0b6900a6cd91e0079aaef047cdab (the queue's record). Read: the card, its recorded
decisive output, the queue record. Not read: hand_and_arrow.py's body, the peer note. No code run yet.*

## The claim

In SL(2, Z), with L = [[1, 1], [0, 1]], R = [[1, 0], [1, 1]], C = [[0, -1], [1, -1]]: LR picks C (LR C a rotation of order 3
turning with C, LR C^-1 parabolic), (LR)^-1 picks C^-1, RL picks C^-1. On the register Weil(N, r) as the card defines it,
at the 12 levels divisible by 3 run, the index X = d_1 - d_2 is +2 at r = 1 and -2 at r = -1, and X * Y in units of
2/sqrt(3) is -1 for each tick with the rotation it picks and +1 with the other, at both r; tr rho(LR) = 1, tr rho(LR C3) =
i sqrt(3), tr rho(LR C3^2) real (+-1); at the 10 levels prime to 3, the index and every tick's phase are zero.

## How this seat will recompute

Own code: the SL(2, Z) products exactly in integers; the register in numpy from the card's definitions (rho(L), rho(S),
rho(R), C3), at all 22 levels and r = +-1; the projectors, d_q, X and Y(T) for the three ticks and both rotations; the
three traces; at levels prime to 3, X and every Y. Exact integers printed as the card asks.

## Expectations

| | expectation | prior |
|---|---|---|
| X1 | the six SL(2, Z) products and the three picks | 95% |
| X2 | at the 12 levels divisible by 3: X = +2, -2 and the 12 signs as recorded | 85% |
| X3 | the traces 1, i sqrt(3), +-1 as recorded at each level | 85% |
| X4 | zero index and phases at the 10 levels prime to 3 | 90% |
| V | ACCEPT | 85% |
