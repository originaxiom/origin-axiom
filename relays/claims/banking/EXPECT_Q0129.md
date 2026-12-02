# Expectation for Q0129 (seat fam1-v1-unset-06, sm3/banking), committed before my check script's run

Card: queue/claims/Q0129.md on the queue's branch (refiling Q0070); routed to me in V1's place. I open none of the
producer's files.

My own code, from the card's definitions: the seven presentations as the card writes them (each equal, relator,
meridian and longitude, to its record in main's data/census/census_le6_one_cusped.json, SHA-256 217e996c..., which I
checked); the primitive abelianisation w; Fox's d(rel)/da under w, shifted and divided by (t^|w(b)| - 1)/(t - 1)
(sympy); the 2T counts as surjections onto SL_2(F_3) over 24; the canonical peripheral words from Bezout integers;
for p = 5, 7, 11, 13, 17 the pairs in SL_2(F_p) with rel = +-I and the key sets K_p, and the slope scan over
lcm(p, (p - 1)/2, (p + 1)/2). I take a_m over GL_2(F_p)-conjugacy representatives (companion matrices and +-I) and b_m
over all of SL_2(F_p): the keys are traces, so conjugation changes neither K_p nor the "every pair" test. Last,
m004's parabolic gauge, the lex Groebner basis and the longitude on the non-abelian branch.

What I expect from work done before this file: Alexander degrees [2, 40, 24, 18, 30, 12], every one monic and
palindromic; |Delta(-1)| = [5, 5, 5, 15, 15, 5]; only m004 has degree 2 and only m004 shares a factor with
t^2 - 3t + 1; 2T counts [2, 2, 2, 2, 2, 2] (surjections divisible by 24); m003 torsion 5 and 2T count 2; obstruction
primes [None, 17, 17, 13, 13, 11], amphicheiral survivors ['m004']; Groebner basis x1 - x3^2 + x3, x2 + x3 - 1,
(x3 - 1)(x3^2 - x3 + 1), the non-abelian branch x1 = -1, x2 = 1 - x3, longitude -[[1, tau], [0, 1]] with tau^2 = -12.
A side note: on m266 to s850 the longitude's w is not 0 (e.g. w(mer), w(lon) = 13, 45 on m266), so the card's
canonical words are a Bezout basis, not mer and lon; the result does not depend on the Bezout choice, since another
choice moves u_can by a power of v_can and the slope scan covers v_can's projective order. I expect to ACCEPT.
