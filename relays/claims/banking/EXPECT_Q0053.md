# Expectation, Q0053 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: global Z^3 Markoff cusp orbits and 2-adic parities, the 2-adic closure, p-adic Casimir sheets and Chebyshev laws to
mod 625, and the X_omega mirror lock (agy/cusp-action-2026-11-20, ee7b84743e73), read alone as M71 allows: the claim card
only.

This seat will compute, with its own code (relays/claims/banking/q0053_own.py):
- E1 #X_{-2}(F_3); the positivity identities modulo the surface (sympy); on all solutions in a box (brute force), the sign
  classes, |g(v)| = g(|v|), the orbit count by descent, the mod-2 classes of v/3, and their split under C; the M_cyc 3-cycle;
  the primitive mod-4 test; the group <L, R> on the four mod-2 classes. Expected 3 orbits, [[0,1,1],[1,0,1],[1,1,0],[1,1,1]],
  1 + 3, order 12, A_4.
- E2 N_{2^k}, k = 3..7: sizes, the order of <L, R> on them, the largest orbit, the factors of W_+ = P_L + P_R on them.
  Expected [32, 64, 256, 512, 2048], 24 each, [24, 12, 24, 24, 24], (x^2 - x + 2)(x^2 + x + 2).
- E3 eta_k's lift-independence and invariance (sympy); the orbits of N_125 minus 5 N_25 and N_343 minus 7 N_49; the factored
  P_{5,3}, P_{7,3}, P_{5,4} as written and their root brackets; that W_+ on O_125, the deck quotients of O_343 and O_625 carry
  those roots (numerically), and the bounds on the other lines as far as this seat can state them. Expected [25, 120],
  14 x 1176, [49, 25], 1677861, 1855165, 1989420 (in 10^-6).
- E4 on X_omega: [tau*, W_6*] = 0 and tau* Pi_1 = Pi_2 tau* on polynomials modulo the surface to degree 4; the filtered charged
  dimensions; the pullback signs of Omega under L, R, C, sigma, tau. Expected D(D + 1)/2 and [1, 1, 1, 1, -1].
Failing control: tau replaced by the identity in the pullback, which must give +1 where the card has -1.
Expected verdict: ACCEPT if all reproduce.
