# Expectation for Q0033 (seat fam1-v1-unset-06, sm3/banking), committed before my run

Card: relays/claims/CLAIM_2026-11-27_b1380_the_puncture_refiled.md on sm/cards at 522837e8c96 (queue commit).

What I will compute, with my own code (standard library and sympy only), from the card's definitions alone:
1. The compact surfaces with boundary whose fundamental group is free of rank 2 (chi = -1), and that no closed
   surface has fundamental group F2 (H1 of every closed surface listed, against Z^2 torsion-free and non-abelian).
2. The peripheral classes in H1 = Z^2 for S(1,1), S(0,3), N(1,2), N(2,1), from explicit presentations I write.
3. The abelianisations of sigma and sigma^2, their characteristic polynomials, and whether any eigenvalue is a root
   of unity; whether any power A^k (1 <= k <= 60), and any GL(2,Z)-conjugate (the criterion is conjugation-invariant,
   checked through the eigenvalues), fixes a nonzero class up to sign.
4. On S(1,1): sigma([a,b]) and sigma^2([a,b]) are conjugate to [a,b] or its inverse in F2 (cyclic reduction).

What I expect: four surfaces; no closed one; peripheral classes nonzero on S(0,3), N(1,2), N(2,1) and zero on
S(1,1); characteristic polynomials t^2 - t - 1 and t^2 - 3t + 1, no root of unity; so sigma and sigma^2 pass the
card's criterion on S(1,1) only; and sigma([a,b]) conjugate to [a,b]^(+-1).

What would count as the card not holding: a second surface passing the criterion, a closed surface with group F2, a
root-of-unity eigenvalue, or sigma([a,b]) not conjugate to [a,b]^(+-1).

Hypothesis named (K4): sufficiency on S(1,1) rests on the Dehn-Nielsen-Baer theorem for surfaces with boundary
(an automorphism preserving the peripheral class is induced by a homeomorphism); it is not recomputed and the verdict
is conditional on it. The card's own criterion is a necessary condition; that it is necessary is argued, not computed.
