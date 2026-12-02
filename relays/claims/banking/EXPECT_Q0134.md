# Expectation for Q0134 (seat fam1-v1-unset-06, sm3/banking), committed before my check script's run

Card: queue/claims/Q0134.md on the queue's branch (the V3 split of Q0022, which I banked within Q0022; SM-R635 is my
Q0034); routed to me in V1's place. I open none of the producer's files.

My own code (sympy, exact), from the card's definitions: Q_I, Q_J, Q_K; rho(a) = Q_I, rho(b) = Q_J, rho(c); Ad in the
basis (Q_I, Q_J, Q_K) by -(1/2) tr(Q_k M X M^-1); d^0, B^1, R_bdry as written; the u(1) lines; kappa(s) with A(s), B(s)
as written (inverses by the adjugate, det 1), its value, gradient and Hessian at 0; the Fox Jacobian of phi(a) = ab,
phi(b) = bab; the signed permutation matrices of det +1 that conjugate Ad(rho(phi(x))) to Ad(rho(x)); Phi on H^1 from
R_bdry phi_Z1 = Phi R_bdry; and for each P its lifts g in SU(2) (Ad(g) = P) with g rho(phi(x)) g^-1 = +rho(x) for x = a, b.

What I expect from work done before this file: rho(c) = -I; (H^0, H^1(Z^2), H^1(F_2), H^1_par) = (0, 0, 3, 0); R_bdry
of rank 3 on ad Q_8 and 0 on the u(1) lines, H^1(F_2; u(1)) = 2; kappa(0) = -2, gradient (0, 0, 0), Hessian diag(8, 8, 8);
4 conjugators, each descending to Phi with characteristic polynomial t^3 - 1 and dim ker(Phi - I) = 1; one of the four
lifts to SU(2) with both signs positive. I expect to ACCEPT.
