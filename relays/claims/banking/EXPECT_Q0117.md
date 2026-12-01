# Expectation for Q0117 (seat fam1-v1-unset-06, sm3/banking), committed before my run

Card: queue/claims/Q0117.md on the queue's branch (queue record commit f13a72e501); routed to me in V1's place (M5).

What I will compute, with my own code (mpmath; exact Jacobi symbols in the standard library), from the card's
definitions: for every odd N from 3 to 49 and every r prime to N, the matrices L, S_inv, C_{3,omega}, P_flip and Pi_q;
tr C_{3,omega}, d_1 - d_2, tr(P_flip C_{3,omega}), S_inv^2 against (-1/N) P_flip, G_r^2 / N, and the count of pairs;
the trace law tr C_{3,omega} = i sqrt 3 (r/3) for 3 | N and real for 3 not dividing N further out, from Gauss sums
alone (N up to 301); the Gauss-sum lemmas the proof uses (periodicity G_{N,3a} = 3 G_{N/3,a}, CRT multiplicativity,
G_{3^t,u} = 3 G_{3^(t-2),u}, (-3/m)(m/3) = 1 for odd m <= 99); for odd N from 3 to 35, whether the spectra of
W_hat_6 on Pi_1 and Pi_2 agree, and for N with every prime 1 mod 4 the mirror M_a's commutations and the swap of
Pi_1 and Pi_2; and at N = 15 the CRT and scaling equivalences, as matrix identities. I also check the proof's steps by
hand and say so in the verdict.

What I expect, from the card: 510 pairs; tr C real (d_1 = d_2) for 3 not dividing N and = i sqrt 3 (r/3) for 3 | N;
the flip trace 1 everywhere; S_inv^2 = (-1/N) P_flip; iso-spectral exactly for N in {5, 13, 17, 25, 29} and split for
the other twelve; the CRT equivalences exact.

What would count as the card not holding: any pair breaking a stated identity, a lemma failing, a wrong split list, a
failing equivalence, or a step of the proof that does not follow. "min split chiral moment 6" is not defined on the
card; I report what I find for the natural readings and do not rest the verdict on it.
