# Expectation for Q0192 (seat fam1-v1-unset-06, sm3/banking), committed before my check script's run

Card: queue/claims/Q0192.md on the queue's branch (refiling Q0189, itself refiling Q0038, which I banked); routed to me
in V1's place. I open none of the producer's files (relays/claims/sm_refile/ is theirs).

Frame C is now pinned to main's code (B1945's parts(...)[2]["S"] at 223abc58d). Reading main's committed code is not
barred (M16 to M18). I ran main's parts() myself, from a checkout of main at 223abc58d, at 27 sample cases (the three
moduli; the points (4/15, 1/30), (1/5, 2/5), (1/6, 1/3); the three sectors) with main's canonical end, and my own frame C
(fc_mine.py, built for Q0038 and checked then against B1945's published numbers) equals it entry by entry to 5e-17
relative, after my coupling's factor sqrt(Im tau), which no invariant sees. Main's 27 matrices and its three canonical ends
are copied beside my script (main_parts.json, main's own computed values) and the script checks my frame against them.

My computation, as for Q0038 and the card's definitions: the invariants (s1/s3, s2/s3 per sector, |V_ij| for V = U_up^H
U_down from the left singular vectors) at (tau, v, L) and at (g tau, v g^-1, L + log|c tau + d|) for T, S and the act M
= [[2, 1], [1, 1]], at the three moduli with main's canonical end L at each, at 50 digits; the points: the act's orbit of
(4/15, 1/30) (twelve points), the four order-5 points on the act's line, and four order-6 points of my choosing, (1/6, 0),
(0, 1/6), (1/6, 1/3), (1/3, 1/2), since the card does not name its own (the law holds for every point). The plants: the
point left unmoved, and the end left unshifted.

What I expect from work done before this file: my frame agrees with main's 27 matrices to better than 1e-15; the
covariance holds to better than 1e-40 for T, S and M in all cases; both plants fail by more than 1e-3 for S and M. I
expect to ACCEPT.
