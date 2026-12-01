# Expectation for Q0121 (seat fam1-v1-unset-06, sm3/banking), committed before my run

Card: queue/claims/Q0121.md on the queue's branch (queue record commit 9128408f22); routed to me in V1's place (M5).

What the card defines and I will compute, with my own code (standard library, numpy): the orbit of (3, 3, 3) mod 27
and mod 81 under C and sigma, G3 and G4 as the permutation groups they generate (orders), the moves L, R, X as the card
writes them and their identities L = sigma C^2, R = sigma C, the stabiliser of (3, 3, 3), whether rho(C) = w,
rho(sigma) = -1 defines a character of G_k, and the conjugacy classes of subgroups of G3 by my own cyclic-extension
enumeration (their number, the index-1 and index-2 classes, and the stabiliser's class), with G4's count if it runs in
reasonable time.

What I expect, from the card: |G3| = 216, |G4| = 1944; 45 classes of subgroups at mod 27 and 100 at mod 81.

What the card does not define: W, the sectors, p_neutral and S on a coset space, and so categories (a), (b), (c);
the card gives them by reference (B2002, B2016's scripts, "as it counts"). The decisive counts (4 of 45, 8 of 100 in
the whole's form) read them. Under the settled reading of K4, a decisive statement whose frame is given only by
reference is not decidable from the card: I expect to RETURN with what would make it decidable, unless the card's own
words fix these objects.
