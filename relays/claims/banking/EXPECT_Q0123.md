# Expectation for Q0123 (seat fam1-v1-unset-06, sm3/banking), committed before my run

Card: queue/claims/Q0123.md on the queue's branch (queue record commit 0b43052453); routed to me in V1's place (M5).

The card bundles five statements of different kinds (EL1 tower ranks, EL2 character halving, EL3 W_6 spectra and the
2I leaves, EL4-EL5 integrals on X_omega and ceilings). I do not open the producer's frozen certificates. What I will
compute with my own code (standard library, numpy, scipy, sympy for permutation-group orders, mpmath):

EL1 in part: |G_k| for k = 3..6 as permutation groups on O_{3^k} (sizes 8 * 3^(2k-4)), hence the step ranks for
k = 3..6, and O_{3^k}'s sizes. EL3: the <L, R, C, tau_12>-orbits named and the largest W_6 eigenvalue below 6 on each,
against 2 sqrt(5 + 4 cos(pi/M)); the 2I leaves (sizes, d_0, d_1, the paired counts under the card's multiset
matching) and chi_12's sign counts on S_{-2}. EL5's ceiling formula exp(pi(sqrt 13 - 1)/sqrt 3) as arithmetic.

What I expect, from the card: step ranks 2, 2, 3, 7 for k = 3..6; the graphene values [5.29150262213, 5.91904400495,
5.73971008937, 5.9894770407, 5.86647269545]; leaf sizes [1, 6, 6, 40, 16, 6, 72, 40, 74] with the filed (d_1, paired)
table and non_cusp_halving = 0; chi_12 counts [4920, 4920, 4560]; 112.837332582.

What I do not expect to decide from the card: EL1's ranks at k = 7, 8, 9 and |G_9| (the card's evidence is frozen
certificates on the producer's branch; the groups have orders up to 24 * 3^40); EL2's all-k halving at mod 729; EL4's
integrals (D_+- written as a derivative "d/d(z/conj(z))", which I cannot read unambiguously); the "8^3_4 collar" (not
defined). A bundle whose parts cannot each be decided is returned whole (main's settlements); I expect to RETURN with
the parts I confirm or refute and what would make the rest decidable, one card per statement.
