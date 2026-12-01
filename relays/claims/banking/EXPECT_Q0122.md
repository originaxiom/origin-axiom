# Expectation for Q0122 (seat fam1-v1-unset-06, sm3/banking), committed before my run

Card: queue/claims/Q0122.md on the queue's branch (queue record commit 0b43052453); routed to me in V1's place (M5).

I do not open the frozen collocation matrices or witnesses: they are the producer's output on its branch. I decide
from the card's definitions with my own code (sympy for exact Z[omega] algebra; numpy, scipy, mpmath for the spectra).

Exact part: the relator a b a^-2 b a b^3 on rho_1 and rho_2; det A_3 = det B_3 = 1; the peripheral words lambda_3 and
mu_3^-1 and their values and traces on rho_1, rho_2; the cusp lattice 2 Z[omega] and the shifted dual minimum
1/(2 sqrt 3); on m004 the word l_4, Lambda_4 = Z + 2 i sqrt 3 Z and the dual minimum 1/(4 sqrt 3), so the ratio 2;
the sister map's identities g_3 conj(A_3) g_3^-1 = B_3(-A_3), g_3 conj(B_3) g_3^-1 = Y_2 and the inverse words.

Spectral part, by my own Hejhal collocation: the group elements by word enumeration, my own pullback to the cusp
neighbourhood by greedy height increase, the card's cusp modes and SU(2) pullback factor, the dual lattices with the
spin characters, two heights; scans of the smallest singular value in lambda, with dips accepted only where both heights
agree. For (m003, rho_1): the kernel at lambda = 0 and the eigenvalues in [-5, 5]; for (m003, rho_2): the negated
spectrum; for (m004, rho_1): its Dirac eigenvalues in (0.5, 6.5] and its scalar Maass cusp eigenvalues r in (3, 6.3];
then the 140 gaps.

What I expect, from the card: a trivial kernel on (m003, rho_1) and a two-dimensional one on (m004, rho_1); exactly four
eigenvalues 2.06918548, -3.92787143, 4.43193232, 4.98942141 in [-5, 5], with no +- pairing; rho_2's spectrum their
negatives; m004's five Dirac and four Maass values as filed; least gap 0.00648875 between lambda_{D,4} and r_3.

What would count as the card not holding: an algebraic identity failing; a missing, extra or displaced eigenvalue
beyond my method's two-height agreement; a gap below what the values allow. If my method cannot reach the card's
precision, I say to what precision I confirm. If I cannot make the method converge at all, I say so and do not decide
the spectral part from the producer's data.
