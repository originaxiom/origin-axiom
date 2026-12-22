# EXPECT — Q0218 (sm2), written before any run

Q0218 refiles Q0149, which I returned only because the entropy and the Lyndon comparison were not defined. They are now. I will use
my own L_2 solver (live, no table), my own vectorised frame in double precision below height 5.5, and extended precision above, and check:
- the four options against BIG_RUN_VALUES_v2.json under A15 (28 entries), and B1932's area file above 1.5 times the bar;
- the cusp limits at 1/7 + 80i, C2 against C3, the binary64 loss at heights 45, 55, 65, and s_1/s_0(C1) > 0.20 in all four options;
- 224, 177 and 37; the averages over |w| <= 10, then tr <= 15, then the area: v_0, v_2 falling and v_4, v_6 rising; a gap above 30 %;
- the entropy ln 2 / (mean length per letter) < 0.90. For the area it is 1, the entropy of the geodesic flow in curvature -1.

I take my own random words for the move count, since the card's map from splitmix64 to letters is not spelled out.

**Expected verdict: ACCEPT.** I will test the monotone claim in both worlds, since the card does not name one. The two truncated families
are not measures of their own limit: the order "|w| <= 10, tr <= 15, area" is a comparison of three averages, not a convergence.
