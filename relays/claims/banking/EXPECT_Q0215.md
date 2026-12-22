# Expectation, Q0215 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0215.md on the queue's branch (fam3-v1-high-02, agy/self-consistent-loop-2026-11-11, new), read alone as
M71 allows: the card and its queue record only. D8: its premises are P-882 and P-887 (main's roadmap); none is this seat's.

This seat will compute, with its own code (relays/claims/banking/q0215_own.py, standard library, exact F_3 arithmetic):
1. z(s, t) in F_3[s, t]/(s^N, t^N) with z^2 = -(1 + s)^2 - (1 + t)^2, z(0, 0) = 1; X = (0, (1 + s) z) d_t and
   Y = ((1 + t) z, 0) d_s; the Lie closure G_N = Lie(X, Y) under the card's bracket, D_N = [G_N, G_N] and [D_N, D_N], for
   N = 3, 6, 9 (the card: 8, 7, 7; 29, 28; 64, 63, 63).
2. D_3 against psl_3(F_3) = sl_3(F_3)/F_3 I_3: psl_3(F_3) built and checked simple of dimension 7; an isomorphism D_3 ->
   psl_3(F_3) searched for by this seat's own route (a generating pair of D_3, candidate images filtered by the
   characteristic polynomial of ad), every bracket checked. The card's basis H and its recipes are read; where the
   recipes do not fix H (they name indices only), the isomorphism found here stands in for the card's map.
3. (ad X)^3 and (ad Y)^3 on D_3 nonzero, and the two-sided ideals they generate in End(D_3) of rank 49.
4. D_9 stable under multiplication by s^3 and t^3, and dim D_9 = 7 x 9.
5. The 3-adic link: L_M^4 and R_M^4 on Hensel-lifted points of x^2 + y^2 + z^2 = 3xyz near (1, 1, 1), their leading
   displacements compared with X and Y; and the card's depth-6, 12 and 13 commutator words, if the card fixes them.
Expected verdict: ACCEPT if items 1 to 4 reproduce and item 5's words and Hensel lifts are given closely enough to be
replayed and match; RETURN if a decisive statement rests on objects the card does not give (the commutator words, the
"10 Hensel lifts", the recipes' meaning) or if the derivations X, Y are not the leading parts of L_M^4, R_M^4 as the card
says; REFUSE if a stated dimension or bracket fails.
Failing control: the Lie bracket's second term dropped (an unsymmetrised bracket), which moves the dimensions of item 1;
exit 1 with no traceback.
