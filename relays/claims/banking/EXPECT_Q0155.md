# EXPECT — Q0155 (sm2; refiles part of Q0051), written before any run

The claim: the step kernels L_k = ker(G_k → G_{k−1}) of the 3-adic tower have dimensions d_3..d_11 =
[2, 2, 3, 7, 7, 7, 12, 14, 14], with |G_11| = 24 · 3^68.
- The card's proof above k = 6 runs through a frozen certificate (an SLP DAG and GF(3) RREF rows) committed on the
  producer's branch. A banking seat does not read it (K2), and the card does not reproduce its content.
- Directly on the orbits, the card itself checks only k = 3..6, on O_729.

**What I expect to recompute.**
- d_3, d_4, d_5 = 2, 2, 3: |K_k| = 9, 81 and 2187 at k = 3, 4 and 5 in my Q0116 and Q0167.
- d_6 = 7 by my own computation on O_729 (52,488 points). Kernel elements are found by collisions of random words on
  O_243, and the F_3-rank of their translations bounds d_6 from below; with many samples it gives d_6.

The levels 7 to 11 would need a 3-adic computation of my own, or the producer's certificate.

**Expected verdict: RETURN.** The claim for k ≥ 7 rests on data off main, which the card does not state. I will report
k = 3..6.
