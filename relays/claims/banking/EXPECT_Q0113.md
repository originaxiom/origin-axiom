# Expectation for Q0113 (seat fam1-v1-unset-06, sm3/banking), committed before my run

Card: queue/claims/Q0113.md on the queue's branch (queue record commit af612b14d8); routed to me in V1's place (M5).

What I will compute, with my own code (mpmath), from the card's definitions alone: for L_N (N = 3, 7, 11, 15, 19;
Q = u^2 + u v + c v^2, c = (N+1)/4) and L'_15 (Q' = 2u^2 + u v + 2v^2), the vector-valued thetas Th^even_j and
Th^odd_j over the dual cosets j e*, as lattice sums. (1) Equivariance under T and S: I build the Weil representation
of the discriminant form myself (rho(T) e_g = e(Q(g)) e_g, rho(S) e_g = (const/sqrt N) sum_h e(-B(g, h)) e_h) and test
Th(tau + 1) = rho(T) Th(tau) and Th(-1/tau) = tau^k rho(S) Th(tau), k = 1 even and k = 2 odd, at tau_0 = 23/100 +
137/100 i, the constant fixed by the transformation itself and checked to be an eighth root of unity. (2) L_3's odd
vector vanishes. (3) At omega_+ = 1/2 + i sqrt(3)/2, which gamma = [[1, -1], [1, 0]] fixes, Th(omega_+) is an
eigenvector of rho(gamma) (the "locking"), and the sector q it falls in under the reading C_3 = rho(gamma)^-1 up to the
sign that makes C_3 cube to 1. (4) V_odd over the fundamental domain: a grid scan of F, Newton on the lines x = 0 and
x = 1/2, the 2D Hessian by finite differences, the location y* and V*, and V(omega_+), V(i), V(6i/5).

What I expect, from the card: equivariance holds for all six lattices; L_3 odd vanishes; the locking holds with even in
q = 2 and odd in q = 1; L_7 and L'_15 peak at omega_+ with V(omega_+) > V(i) > V(6i/5); L_11, L_15, L_19 have their
global maximum on x = 0 at y* = 1.510994739, 2.267789662 (V* = 0.1043626076), 2.910076101, a strict 2D maximum there,
and a saddle on x = 1/2.

What would count as the card not holding: an equivariance failure for my Weil representation under every eighth-root
constant; L_3 odd nonzero; Th(omega_+) not an eigenvector; a different peak, location or value (to 9 digits); a
maximum that is not global over F. The card does not define its generators (L, S_inv, C_3) or r_eff; where a decisive
statement depends on them (the sector labels q), I state my reading and whether the labels depend on the convention.
