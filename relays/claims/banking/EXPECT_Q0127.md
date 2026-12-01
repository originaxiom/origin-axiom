# Expectation for Q0127 (seat fam1-v1-unset-06, sm3/banking), committed before my run

Card: queue/claims/Q0127.md on the queue's branch (queue record commit 1d5046ec5e); routed to me in V1's place (M5).

What the card defines and I will compute with my own code (standard library, numpy, mpmath): over SL(2, F_5) (order
120), every pair (L, C) with C^3 = I, X = C L C^-1, R^-1 = C^2 L C^-2, sorted by X R^-1 = +C or -C and by the order of
<L, R>; Weil(5, r) for r = 1..4 with the card's G_r, L_5, S_5, P_inv, the fibre lift L_fib, R_fib, C_fib, X_fib, K_cusp,fib
and the identities (S_5 L_5)^3 = I, S_5^2 = P_inv, C_fib^3 = I, the C-equivariance and X_fib R_fib^-1 = P_inv C_fib;
the 24 Weyl operators D(a, b): their sum, Ad(Weil(5, 1)) on them (transitivity, phases), the points L R fixes and
negates, and Ad(C_fib)'s eigenspace dimensions on the even and odd 12; the r in {1, 4} vs {2, 3} invariants (G_r,
tr(L^2)/(tr L)^2 on W_+ and W_-, tr L and tr L R on Ext^even of dimension 16) and their Galois conjugacy.

What I expect, from the card: no bosonic triple generating more than 6 elements; 240 faithful lifts, all spinorial;
the Weil identities; sum D(v) = -(I - 5 P_inv), one Ad-orbit of 24 with phase 1, 0 strict and 4 antipodal fixed points
on b = 3a, [4, 4, 4] twice; G_1 = G_4 = -sqrt 5, G_2 = G_3 = sqrt 5, the ratios +-sqrt(5)/5, tr L = (7 -+ 3 sqrt 5)/2 and
tr L R = (5 -+ sqrt 5)/2 on Ext^even, conjugate under sqrt 5 -> -sqrt 5.

What the card does not define: the 72-dimensional Mackey blocks B_{m, c_2} over Q_216 = O_243 / K_27 (given by
reference to arcs on main and to a countercheck's construction), so the curved sector dims, the H_1, H_2, K_skew traces,
the net cubic traces, the singular-value counts and the scrambling statements on B_{0,1}^act (x) Weil(5, r) are not
decidable from the card; nor is the flat O_27 (x) Weil(5, 1) case without the base's operator conventions. Under the
settled reading of K4 I expect to RETURN, with the fibre-level parts confirmed or refuted.
