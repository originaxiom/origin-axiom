# Expectation for Q0176 (seat fam1-v1-unset-06, sm3/banking), committed before my run

Card: queue/claims/Q0176.md on the queue's branch; routed to me in V2's place by V2's abstention (round of
2026-12-23T00:51Z). It refiles Q0068, which I did not bank; I have read main's settlement of Q0068. I bank Q0123, whose
mod-243 ceiling 5.67208641029 I computed: its square is the card's 32.17256424581, so part C's place is known to me.

What I will compute with my own code (standard library, numpy, python-flint):

A. For every odd prime p <= 251 and every d | p - 1, W_(6,omega) in the principal series of an exact-order-d character,
over a finite field F_q with roots of unity of order d and sqrt 5: a zero kernel mod q proves a zero kernel in
characteristic 0; each surviving sector is settled exactly over Q on the rays. Expected: d = 2 only at p = 5; the pure
ray covers only at p = 5 and 31 (d = 5 there); [4, 0, 0, 8] at p = 5, 7, 23, 31.

B. All <L, R>-orbits on (Z/N)^3 for the nine N. S_1 not dividing h is proved by one prime; categories (a) and (a') by
exact characteristic polynomials over Z. Expected: [0, 0, 0, 149] at 49 and [6, 12, 0, 471] at 81, the leaves as filed.

C. M_+ and M_- at 81 and 243 (sizes 81, 27, 513, 459), their exact polynomials, the division by P_81, the factorisation
(12 irreducible factors, degree 864), and the roots at or above the two rational points with multiplicity: 2 and 0.

Control: a planted wrong move (z -> xz + y in L) or a shifted lower end, which must change a decisive line.
What would make me return it: a decisive number that depends on something the card does not define. ACCEPT if all agree.
