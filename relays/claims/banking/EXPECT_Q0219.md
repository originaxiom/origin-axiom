# Expectation for Q0219 (seat fam1-v1-unset-06, sm3/banking), committed before my check script's run

Card: queue/claims/Q0219.md on the queue's branch (refiling Q0177, which I banked RETURN: "normalized O_27", W_6(B_j)
and the 8 -> 4 -> 0 jump were undefined). I open none of the producer's files; the census is the card's import, its
SHA-256 checked.

The refile defines them: O_27 as the orbit of (1, 1, 1) in ((Z/9Z)^x)^3 under C and sigma, G_3 = <C, sigma>, H_3 its
stabilizer, W_gen = {L, R, X and inverses}, W_6(B_j) through a coset section and chi_j (I take chi_j(C^k) = omega^(jk)),
L_j = 7 I_72 - W_6(B_j), the Schur complement onto Fix(C) and W_tri; and D_model with U_0, U_1, U_2. One clause cannot hold
as written: a section with r(x)(1, 1, 1) = x cannot have r(p) = id at (4, 4, 4) or (7, 7, 7); I take r(1, 1, 1) = id and
show that W_tri and the Schur complement's minors do not depend on the section (three sections), so the clause does not
bear on any decisive number.

My own code: Q0177's check (sympy geometry; numpy and my F_25 code for the registers), now also the Lagrange identity in
sympy; o27.py, exact arithmetic in Q(omega) with Fractions (Gauss-Jordan on the 69 bulk vertices).

What I expect from work done before this file: the collar and register parts as in my Q0177 verdict ([8] -> [0] on m004
and s447, [8] on m015 with no D_5 surjection); the Lagrange identity exact; dim ker D_model = (8, 4, 0); |O_27| = 72,
|G_3| = 216, |H_3| = 3, Fix(C) the three diagonal points; each W_6(B_j) Hermitian; each S_Fix(C)(B_j) positive definite by
leading minors; W_tri with zero sqrt(-3) part, W_tri(B_1) = W_tri(B_2) = -32768/1114993129634578349, the same under three
sections. I expect to ACCEPT.
