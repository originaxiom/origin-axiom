# Expectation for Q0128 (seat fam1-v1-unset-06, sm3/banking), committed before my run

Card: queue/claims/Q0128.md on the queue's branch (queue record commit 8cef4ff1ad); routed to me in V1's place (M5).

What I will compute with my own code (standard library, mpmath, numpy), from the card's definitions:
E1: the four spin lifts (eps_1 A_0, eps_2 B_0): K_bdry, the trace triples, tr[A, B] = -2; the Nielsen moves' action on
the sign triples against theta_L, theta_R on the characteristics through Phi (equivariance), and the order of the
permutation group on the three mixed lifts; all integer solutions of x^2 + y^2 + z^2 = xyz in [-3000, 3000]^3 (counts
by sign class) and their descent by Vieta moves to (3, 3, 3) or the mixed orbit; the card's proof steps checked by hand
(divisibility by 3, signs in Sigma_4, the tie-case identity, the root sandwich).
E2: at tau = omega the three |theta|, ((sum |theta|^4) / |eta|^4)^3, |eta(omega)| against 3^(1/8) Gamma(1/3)^(3/2)/(2 pi);
the series theta_00^4 theta_01^4 theta_10^4 = 16 p prod (1 - p^(2n))^12 to p^60 in integers; exp(-l_sys) =
(7 - 3 sqrt 5)/2, exp(-pi sqrt 3) and their ratio against the 10^6 brackets.
E3: c_0(2; y) recomputed from the lattice sum's definition (its x-average, numerically) against the card's closed form,
the y^1 coefficient 2 pi zeta(3)/45 of its square; E_2(omega) from its q-series and E_2_hat(omega) = 0; the series
theta_00^4 - theta_01^4 - theta_10^4 = 0 to p^60.
E4: the Jacobi jet matrix J_Theta as integer u-series, det J_Theta = 2 u^2 theta_00(u^3) prod (1 - u^(6n))^8 to u^180;
at omega, (|det J| / |eta|^9)^3 = 16 and the singular-value ratios against [481251, 481252] and [412668, 412669] / 10^6,
and their invariance under random unitaries.

What I expect, from the card: all of these as filed (box counts [70, 210, 280]; S_3 of order 6; 432; 16).
What would count as the card not holding: any identity, count, bracket or the c_0 form failing.
