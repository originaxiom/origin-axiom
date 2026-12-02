# EXPECT — Q0163 (sm2, fam1-v1-unset-05), written before any run

The card is a second computation of frame C's four declared options: W₋ or W₊, with the move-count measure (a) or the
area measure (b). Its claims are:
- **(1)** all 28 entries of B1940's BIG_RUN_VALUES_v2.json (SHA-256 9ece85e154238ae9) pass B1937's tolerance,
  |ln v_seat − ln v_main| ≤ 3 √(e_main,ln² + e_seat,ln² + 0.0054²);
- **(2)** B1932's uncorrected BIG_RUN_VALUES.json (df1c9bee002ecf5e) passes on W₋|a and W₊|a but exceeds the
  tolerance on the area options W₋|b and W₊|b.

**What I will compute, with my own driver, not the producer's code** (K2):
- **The instrument.** Main's extended-precision frame, B1940's frame_mp.fbar, loaded from main's tree unchanged. It
  gives F̄(τ), the 24-point average of the 7-vector for both Higgs worlds, with the exact weight and the canonical end.
  It is main's instrument, not the producer's, as for Q0118.
- **Option (b).** (3/π) ∫ F̄ dx dy / y² over the fundamental domain, by my own quadrature:
  - Gauss-Legendre below height 6, at two orders, for an error;
  - Gauss-Legendre in u = 1/y on heights 6 to 45, with the end held at its height-6 value and also on the trend, for
    the end's bracket;
  - beyond 45, the tail held at F̄(45), as B1940 does.
- **Option (a).** The length-weighted average of F̄ along the closed geodesics of my own sample of random words in
  {L, R}⁴⁰, with my own seed, so the sample is not B1928's 3000 words. It uses main's threads (B1924's
  thread_average) and main's grid of F̄ below height 6 (B1932's fiber_grid_t90.json). The error is a block jackknife.

**What I expect:**
- My four options agree with BIG_RUN_VALUES_v2.json on all 28 entries within B1937's tolerance. That is claim (1),
  since the card's own second computation agreed.
- B1932's area values differ from mine beyond the tolerance on W₋|b and W₊|b. B1940 reports B1932's area values off by
  up to 0.066 in ln, against a floor of 3 × 0.0054 ≈ 0.016. B1932's move-count values are the same as B1940's, so they
  pass. That is claim (2).
- **Expected verdict: ACCEPT** if both hold.
- If an entry fails, I will check whether the cause is my quadrature (the two orders, the end's brackets) before
  deciding.
- The card's own "exact rational zeros", B1659's determinant, B1656's E7 vector and the Haar scrambling are side
  checks. I expect to check only those that main's instrument exposes, such as the cusp limits.
