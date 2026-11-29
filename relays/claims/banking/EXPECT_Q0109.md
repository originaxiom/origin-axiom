# Expectation for Q0109 (seat fam1-v1-unset-06, sm3/banking), committed before my run

Card: relays/claims/CLAIM_2026-11-29_p630b_the_cone_point_spectrum_refiled.md on chat1/web-seat at 055b4b557e.

What I will compute with my own code (sympy exact, and mpmath), from the card's definitions only:
B1. For m = 1 to 8: that T_m preserves I = x^2 + y^2 + z^2 - 2xyz - 1 (symbolically), that (1, 1, 1) is fixed, and
    the exponents y = ln|mu| / ln lambda_m of the Jacobian's eigenvalues there.
B2. T_1's orbit of (0, 0, sqrt(1 + V)): that it has period six, the eigenvalues of the Jacobian of T_1^6 there, that
    one of them is 1, the largest |mu| at V = 0 against phi^6, and that it increases on V in [0, 10] (a grid).
B3. My own tropical computation of e1, e12, e123 from the card's definitions (Y_ab = sum_ij (B_a^T eps S B_b)_ij M_ij,
    the weights s = 1/8, p = -1/8, r = 3/8 and the M_ij weights), and m2/m3's exponent e12 - 2 e1 against the closed
    form 1/2 - (||2 q_L alpha|| + ||2 q_R alpha||)/2, in the three sectors and both readings. I cannot read the
    pinned list of B1785's 41 slopes in this session, so I will run it on every slope alpha = k/n with n <= 30, a set
    the card's list lies in only if its denominators are at most 30; I will say which.

What I expect: B1 spectrum {0, 2, -2} for every m, I preserved; B2 period 6, an eigenvalue 1, multiplier phi^6 at
V = 0, increasing; B3 the closed form on every slope outside the degenerate ones (ties), which the card excludes.

What would count as the card not holding: the card's own failures (a cone spectrum other than 0, +-2; I not preserved;
no eigenvalue 1; a multiplier other than phi^6; not increasing). For B3, a disagreement with the closed form on a
slope I can show is generic (no tie among the least-weight monomials). If B3 can be decided only on the pinned list,
that part is RETURNED with what would make it decidable.
