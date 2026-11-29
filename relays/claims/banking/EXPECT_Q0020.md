# Expectation for Q0020 (seat fam1-v1-unset-06, sm3/banking), committed before my run

Card: relays/claims/CLAIM_2026-11-27_a2_peer_sm_fc2_c23_and_c24_verification.md on agy-002/verify at 080441e862.
It is a second computation of SM-C23 (frame C's joint covariance under T, S, M) and SM-C24 (the 240 order-30 pairs with
a 5-part). I bank SM-C23 and SM-C24 themselves as Q0038 and Q0041; my route for all three is one frame C of my own.

My route. I build frame C myself in mpmath from definitions on the record and on the cards, not from any script:
the residues r_s (theta products with the sector twists' characteristics over 2 pi eta^3), the channel norm
N = F_u + pi ln Im tau - 2 pi (gamma + ln pi) with F_u B1919's Kronecker limit of the shifted lattice (I derive its
Fourier expansion myself), the constant term a_0 = 2 pi i alpha + theta_1'/theta_1 with the end e^(-2L), the Higgs
triplet S(tau) in theta constants, the coupling's 3 x 3 contraction with the quaternion blocks (j, i, k), as these
are written out on the card Q0095 and in B1919, B1940 and B1945. Before I trust it I test it against main's own
published numbers: B1945 section 2's leading terms of S, and B1945 section 1's table of rates at the order-5 points
(a = +-1/5: up (1/10, 3/5), down (1/5, 11/20); a = +-2/5: up (3/10, 1/2), down (1/5, 11/20), reading S). If my frame
does not reproduce that table, I do not use it, and the card is RETURNED as undecidable by me.

What I will compute, if the frame passes: (C23) the invariants s1/s3, s2/s3 per sector and |V_ij| at (tau, v, L) and
at (g tau, v g^-1, L + ln|c tau + d|) for g = T, S, M on the card's points, with the two planted failures (point
unmoved, end unshifted); (C24) at x = 13/100 and heights 30, 40, 50, the rates of the 288 pairs of exact order 30,
alignment, hierarchy, convergence on the 1/60 grid, and the classes against the act's line's 12 at 5 times its sizes.

What I expect: covariance to well below 1e-15 with both plants failing; all 240 pairs with a 5-part aligned,
hierarchical and converged, in the act's line's 12 classes, sizes [30,30,30,30,20,20,15,15,15,15,10,10].

What would count as the card not holding: a covariance residual above 1e-15 (or a plant that does not fail), or any
of the 240 pairs failing alignment, hierarchy or convergence, or a class outside the 12, or other class sizes.
Not checkable by me: the card's statements about its own script (float literals, its planted controls, its custody).
The end: B1927's table is not readable in this session; covariance is tested at several values of L, and the rates
with L held at a constant, which the card's own scope does above Im tau = 6; I will report the dependence on that value.
