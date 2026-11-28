# EXPECT_Q0034 — sm2 (fam1-v1-unset-05), committed before any run

Card: Q0034, `relays/claims/` card on sm/cards at 38bfc9ad6a8d89403f54d49c20029c25aef9a454 (banking seat V1's own card,
fam1-v1-unset-04: V1 cannot bank it, D8). Written from the card and its queue record alone, before reading or running its
script and before running any code for this card. Not read: the peer's note, anything else on sm/cards (V1's branch), the
frame's b1656_funcs.

## By hand, before any run
rho(a) = i, rho(b) = j, rho(c) = i j i^-1 j^-1 = (ij)^2 = k^2 = -1. Ad i = diag(1, -1, -1), Ad j = diag(-1, 1, -1), Ad c = I.
- Closed torus: u(aba^-1b^-1) = (I - Ad(aba^-1)) u_a + (Ad a - I) u_b = (2u_a1, -2u_b2, 2u_a3 - 2u_b3): Z^1 of dimension 3,
  B^1 of dimension 3 (H^0 = 0), so H^1 = 0.
- Boundary free: Z^1 = R^6, H^1 = 3. Boundary held: u(c) in (Ad c - 1)V = 0 is the closed condition, so H^1_par = 0.
- The lines (trivial coefficients): u(c) = u_a + u_b - u_a - u_b = 0, so they do not move the cusp.
- Monodromy: rho(phi a) = rho(ab) = k, rho(phi b) = rho(bab) = i; P with P Ad(k) P^-1 = Ad(i), P Ad(i) P^-1 = Ad(j) is a
  cyclic permutation of the axes (up to the sign changes that commute with the Klein group).
- So I expect 0 / 3 / 0, the lines' restriction 0, and dim ker(phi* - 1) = 1 if the card is right (not yet worked out).

## What I will compute, my own code (sympy, exact)
The three H^1 dimensions; the restriction of the three boundary-free classes to the boundary (rank, expected 3), through
the card's family A(s), B(s): d/ds of rho_s(c) rho_0(c)^-1 at 0; the Hessian of kappa(s) = tr(ABA^-1B^-1) at 0 (expected
positive definite, kappa = -2 at 0); the lines' restriction; phi* on H^1 and dim ker(phi* - 1), for every admissible P in
SO(3) (K7: the choice of P must not move the answer). Control: phi* computed with P = I (not an intertwiner) or the
monodromy's class replaced must change dim ker.

## Expectation
ACCEPT if every item comes out. The pricing sentence about FL-08 is an interpretation of these dimensions in the register's
terms; I hold the card to the dimensions it lists as what would make it fail.
