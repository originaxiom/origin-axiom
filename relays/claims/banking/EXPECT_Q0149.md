# EXPECT — Q0149 (sm2, fam1-v1-unset-05), written before any run

This refiles Q0145. Its claims fall in three groups.

**(A) Recomputable from the card and main.** I will compute these with my own driver around main's extended-precision
frame (B1940's frame_mp, loaded from main's tree), as for Q0163:
1. **The four options against BIG_RUN_VALUES_v2.json under A15** (B1937's tolerance): 28 of 28 agree. I expect this
   to hold. My computation is shared with Q0163: option (b) by my own quadrature in extended precision, option (a) by
   my own sample of words with main's threads and grid.
2. **B1932's float64 area file** exceeds the tolerance by more than 1.5×. I expect this to hold on the area options:
   B1940 reports differences of up to 0.066 in ln, against a floor of about 0.016.
3. **The deep-cusp limits at τ = 1/7 + 80i:** (0, 0, 0, 0, 5/12, 5/12, 7/12) for W₋ and (0, 0, 0, 0, 7/12, 7/12,
   5/12) for W₊, within 10⁻⁹. I expect this to hold: B1940 and B1945 record these limits at heights 45 and 85.
4. **C2 = (1, 2) against C3 = (−3, 6):** the couplings are transposes, to 10⁻³⁵ (B1934). I expect this to hold where
   main's frame lets me build C3's coupling: the lepton coupling is the down coupling transposed (B1932's rule).
5. **The float64 cusp underflow** "> 0.15 across Im τ in {45, 55, 65}". The card does not define the measured
   quantity. I will read it as the largest deviation of the double-precision 7-vector from the extended-precision one,
   and say so. I expect it large: B1940 records the double frame failing by 0.32 at height 20 and 2.8 at 30.

**(B) Not defined on the card.** The C01 bifurcation and the Abramov entropies:
- h_flow(μ_move) < 0.90 < 1 = h_flow(μ_area);
- Lyndon words with |w| ≤ 10 (177 geodesics) against trace tr(M_w) ≤ 15 (37 geodesics) "monotonically bifurcate
  frame C's 7-vector by > 30 %".

The card gives no normalisation of the entropy, no definition of "bifurcate" or of the 30 % measure, and no rule for
which Lyndon words and traces enter (primitive classes? both signs?). I expect not to be able to decide these from the
card.

**(C) The producer's own files** (the frozen certificate of L_2 Chebyshev patches): not read (K2). I use main's L_2
table, the canonical end as main defines it.

**Expected verdict: RETURN**, because part (B) carries the card's effect ("proves ... monotonically bifurcate") and is
not defined on it. I will report (A) as checked. If (B) turns out to be fixed by definitions on main that the card
cites, I will reconsider.
