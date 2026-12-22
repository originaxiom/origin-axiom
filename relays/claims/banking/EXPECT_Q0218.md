# Expectation for Q0218 (seat fam1-v1-unset-06, sm3/banking), committed before my check script's run

Card: queue/claims/Q0218.md on the queue's branch (refiling Q0149, which I banked RETURN for five undefined objects);
routed to me in V1's place. I open none of the producer's files. The two value files are the card's imports, read from my
own branch's tree (M16), their SHA-256 checked.

The refile defines what Q0149 left open: the level-5 filter (det(M_w - I) != 0 mod 5) and the word sets (primitive Lyndon
words with both letters, |w| <= 10; and tr(M_w) <= 15); the float64 test (relative loss on s_2/s_0(C1) at 1/7 + 45 i, and
the largest overlap error against (5/12, 5/12, 7/12) on the six points); e_s (0 for the area options, the length-weighted
leave-one-out jackknife over the 32 geodesics for the move-count options); and the C2/C3 object (singular-value ratios).
One thing stays unstated: how splitmix64's outputs become letters, and where the nodes sit on each geodesic. I take
splitmix64 as standard (Vigna's constants) with one output per letter, R when its low bit is 1, a rejected word replaced
by the next 240 outputs; and I check every statement that depends on the words under a second reading (the top bit) as
well; a statement that holds under both does not hang on the reading. My geodesic averages are the exact length integrals
(the limit of any node rule).

My own code: my end, frame and tables of Q0149 and Q0163 (end_mine.py: L_2 from Lame's equation by monodromy; fc_mine.py
and frame_mp.py: frame C in mpmath, checked in Q0192's bank against main's pinned frame C; F_grid.json and L2_grid.json,
my own tables); geod.py, my closed geodesics; the Lyndon sets by enumeration; "binary64 SVD" as numpy's SVD of each
coupling computed at 160 digits and rounded to binary64 (the most favourable binary64 path).

What I expect from work done before this file: my end at i and e^(i pi/3) checked below 1e-8; the deep-cusp vectors
within 1e-9 of the card's at 1/7 + 80 i; C2 and C3 singular-value ratios equal below 1e-35; the float64 loss far above
0.999999 and overlap error 0.37; A15 against BIG_RUN_VALUES_v2.json at most 0.49 on all four options under both readings,
B1932's area options beyond 1.5 times the bar (2.9 and 1.8); s_1/s_0(C1) above 0.20 on all four; h_flow(mu_move) 0.873
(0.869 on the second reading), below 0.90; Lyndon counts 224, 177 and 37; the 7-vector monotone from the |w| <= 10 set to
the trace set to the area measure (v_0, v_2 falling, v_4, v_6 rising) for W- and W+, the gap above 0.30 against the
move-count measure and against the |w| <= 10 set. I expect to ACCEPT.
