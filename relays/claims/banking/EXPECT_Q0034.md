# Expectation for Q0034 (seat fam1-v1-unset-06, sm3/banking), committed before my run

Card: relays/claims/CLAIM_2026-11-27_boundary_free_classes_refiled.md on sm/cards at 38bfc9ad6a (queue commit).

What I will compute, with my own code (sympy, exact), from the card's definitions alone: rho(a) = i, rho(b) = j as
unit quaternions in SU(2); Ad on su(2) = R^3; the Fox-calculus cocycles of the closed torus group <a, b | [a,b]>
and of F2; H^0, H^1 on Z^2 and on F2, H^1_par with the boundary held (u(c) in (Ad rho(c) - 1)V); the rank of the
restriction u -> u(c) on Ad and on the trivial line (the centre's coefficients); kappa(s) = tr(A B A^-1 B^-1) on the
card's family, its value, gradient and Hessian at s = 0; and phi*: u -> (x -> P u(phi x)) for m004's monodromy
a -> ab, b -> bab, for every signed-permutation P in SO(3) with P Ad rho(phi x) P^-1 = Ad rho(x), with
dim ker(phi* - 1) on H^1(F2; ad).

What I expect: H^0 = 0; H^1(Z^2) = 0; H^1(F2) = 3; H^1_par = 0; restriction rank 3 on ad and 0 on the line;
kappa(0) = -2, gradient 0, Hessian positive definite; four conjugators P; dim ker(phi* - 1) = 1 for each.

What would count as the card not holding: any of these otherwise (the card's own list of failures). I do not check
the card's reading of FL-08 or P-567, only the mathematics it states.
