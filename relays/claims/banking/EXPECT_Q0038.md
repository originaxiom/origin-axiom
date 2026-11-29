# Expectation for Q0038 (seat fam1-v1-unset-06, sm3/banking), committed before my run

Card: relays/claims/CLAIM_2026-11-27_frame_c_joint_covariance_refiled.md on sm/cards at 1c5b13d0ae (SM-C23).

My route: the frame C of my own described in EXPECT_Q0020.md on this branch (mpmath; validated first against B1945's
Higgs leading terms and its table of rates at the order-5 points; if it fails that, this card is RETURNED).
What I will compute: at the card's three moduli 0.13 + 1.2i, 0.31 + 1.5i, -0.2 + 2.0i and its twenty points (the act's
orbit of (4/15, 1/30) at order 30, the four order-5 points on the act's line {k(1,2)/5}, four order-6 points), for
g = T, S and M = [[2,1],[1,1]]: the invariants (s1/s3, s2/s3 per sector, |V_ij| of U_up^H U_down, reading S) at
(tau, v, L) and at (g tau, v g^-1, L + ln|c tau + d|), at 50 digits, at several L; and the plants: point unmoved, end
unshifted.
What I expect: residuals far below 1e-15 for all 180 cases; both plants failing by orders of magnitude.
What would count as the card not holding: a residual above 1e-15 for S or M at any modulus, or a plant not failing.
Which four order-6 points the card used is not stated; I take four of my own choosing and say which.
