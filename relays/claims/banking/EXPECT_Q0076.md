# Expectation, Q0076 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0076.md on the queue's branch (fam1-v1-unset-01, main, 9ffc493b6220), read with its queue record and
its premises' statements as the card quotes them.

This seat will compute, with its own code (relays/claims/banking/q0076_own.py):
- in GL(2, Z), exactly: C of order 3; (P R)^2 = L R = (L P)^2; P (L R) P = R L and P C P = C^-1; g = L^-1 R R of order 4 with
  g (L R) g^-1 = (L R)^-1; g C g^-1 a rotation of order 3 of C's sense, not C or C^-1; tr(P R) = 1, tr((P R)^-1) = -1; the
  picks LR -> C, (LR)^-1 -> C^-1, RL -> C^-1 (T K of trace -1 and of K's sense);
- on the register Weil(N, r) as the card defines it (rho(L), rho(S) with the Gauss sum G, rho(R), C3, Pi_q, X = d_1 - d_2,
  Y(T) = Im tr(T (Pi_1 + Pi_2))), for r = +-1, at every odd multiple of 3 from 9 to 243 (a superset of the card's levels,
  which it does not list) and every odd level prime to 3 from 7 to 43: X = +-2 flipping with r where 3 | N; X Y(T) =
  -2/sqrt(3) with the picked rotation and +2/sqrt(3) with the other, for the forward, reversed and swapped ticks and the
  renamed tick P LR P; the reversed tick read with rho(g) C3 rho(g)^-1 at 9, 27, 81 giving -2/sqrt(3); and X Y = 0 prime to 3.
  Each to 1e-9; the decisive lines print counts and exact integers.
Failing control: the arrowless tick rho(LR) + rho(LR)^-1 in place of the forward one, whose phase is zero, exit 1.
Expected verdict: ACCEPT if all reproduce.
