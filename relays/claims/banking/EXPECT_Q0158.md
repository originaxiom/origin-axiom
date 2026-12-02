# EXPECT — Q0158 (sm2, fam1-v1-unset-05), written before any run

The card is a "theorem" card: a scale-joint audit of whether the measure C01 plays the part of the cusp depth (B1945)
in frame C on the whole. Its conclusions are counts of "joints", which the card does not define: "0 joints removed",
"1-for-1 joint conservation", "C09 strictly orthogonal".

**What can be recomputed from the card and main.** The frame is main's, read with main's extended-precision instrument
(B1940's frame_mp.fbar, loaded from main's tree, with the end fixed at L_2 = 11/5 as the card states). The 24-point
averages r_2 and r_1 are what fbar returns. The triplet's normalisation does not enter the ratios. With that I expect to
check:
- **(S1)** The cusp exponents on y = 12 to 16:
  - up-S (1/10, 1/2) and down-S (1/5, 11/20), within the card's 5e-4;
  - the (−a, −b) ↔ (a, b) symmetry;
  - invariance under Y → (7/3) Y, which holds trivially, since the ratios are scale-invariant;
  - positivity for y ≤ 2.

  I expect these to hold. The exponents should match B1945 on main.
- **(S2a)** The word counts. Binary Lyndon words of length 10 number (1/10) Σ_{d|10} μ(d) 2^(10/d) = 99, not 106.
  106 is the number of non-constant necklaces of length 10, which includes 7 periodic ones: (LR)^5 and the squares of
  the six Lyndon words of length 5. Their words number 1,022 = 2^10 − 2. I expect the card's "106 primitive Lyndon
  geodesics" to be a misnaming: its classes are necklaces, not primitive classes. I will check which set its numbers use
  if I can recompute ⟨y⟩ = 1.5371 and 83.175 % from the definitions given.
- **(S2b, S2c, S3)** The L R^n turnaround (Δ_s → 2 ln 2), the y^−α area family and the horocycle cutoff. These are
  defined well enough to recompute in part, at heights main's frame reaches. I expect them to reproduce if the card's
  arithmetic is right. I have no independent prior on their digits.

**What I do not expect to decide.** The card's effect is that the conjecture "is FALSE" and that every rescue "conserves
the exact joint count (0 joints removed)". A joint is not defined on the card, and neither are its count and what
"removing" one means. So the theorem the card states cannot be checked as a theorem. Its numerical observations can be,
at finite truncations: n ≤ 256, α = 1.001 and 2.01, and length-10 words.

**Expected verdict: RETURN.** The card's conclusion rests on undefined terms. Its count of "primitive Lyndon" classes
is, I expect, a necklace count. I will report which numerical parts reproduce.
