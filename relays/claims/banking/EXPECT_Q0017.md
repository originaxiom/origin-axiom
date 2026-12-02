# Expectation, Q0017 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0017.md on the queue's branch (fam3-v1-high-03, agy-002/verify, 8556e7942de3), read alone as M71
allows: the claim card only, with its queue record. D8: it rests on B1992, B1993, B2014, B2016 and B2017 and touches
P-629, P-845, P-882; none is this seat's work.

This seat will compute, with its own code (relays/claims/banking/q0017_own.py), from the card's definitions:
- B1: Leg(5) as the signed-line representation on P^1(F_5); the diagonal bundles B x Leg(5) with g_{C_3} = (C_tr,
  negC_0), W_+, W_-, W_6, H_0 and H_1; P_neu and P_{2,chg} exactly (H_1 by GF(p) charpolys, p == 1 mod 3, joined by
  CRT); their unpaired parts (each over the gcd). Expected: on O_27^(3,3,3) x Leg(5) and O_81^(3,3,3) x Leg(5) the
  charged part (y^2 - 6y + 4)^2 (y^2 + 6y + 4)^2 and the neutral leftover (y^2 - 20)^2 (y^2 - 8)^2, the same as on Q_6
  x Leg(5) (Q_6 found as the 6-point block quotient of O_27 with three C-fixed blocks); 0 unpaired on O_27^(3,3,15) x
  Leg(5) and on P^1(F_2) x O_27 x Leg(5). The all-k statement is the card's argument, checked here at k = 3, 4 only;
  P^1(F_2) x O_81 x Leg(5) is not computed (its size).
- B2: [W_L, W_R] = 0 on Leg(5); E_{phi^2}, the card's tau_mir basis, and i(W_L - W_R) on it against sqrt3 phi^2 sigma_y.
- B3: the Siegel and Weierstrass maps at 45 digits as written: SL(2, Z) equivariance under S and T; I4_Siegel on
  Re tau = 1/2 stationary at y* = 2.2726755929 with the card's Hessian signs; I6_Siegel on Re tau = 0 stationary at
  y* = 2.3052230811 with its signs; I_6 on Re tau = 1/2 against 11/90.
- B4: psi_5 for y^2 = 4x^3 - 1 against the card's polynomial (sympy division polynomials); I_4, I_6 and the norm split
  of Phi^wp at omega_+ (expected 1/5, 2/45, 0 : 0 : 4/5 : 1/5) and at tau = i (2/9, 17/288); V_wp(omega_+) against
  (27/8) 5^(1/3) |g_3|^(2/3).
Failing control: the Legendre signs dropped (Leg(5) as the plain permutation representation), which must move B1's
defects, exit 1.
Expected verdict: ACCEPT if these reproduce; items whose reading the card leaves open will be named.
