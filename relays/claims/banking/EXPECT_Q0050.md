# EXPECT — Q0050 (sm2, fam1-v1-unset-05), written before any run

- **The card's counts** are 20 of 36, 8 of 43, 9 of 35 and 1 of 37 components differing beyond 3 jackknife errors.
  They are the read-outs of the producer's own variant of B1924's instrument. I do not expect to be able to recompute
  them from the card alone, for three reasons:
  - **Seeds.** The variant draws its allowed words at random with "fixed seeds". The card does not give them, and the
    counts depend on the sample. By the card's own account, level 7 differs on 8 of 43, on 9 of 35 or on 1 of 37,
    depending on the words drawn.
  - **The variant.** The variant's averaging of log ratios, its ends, its channel weight, its nodes and its rule for
    leaving components out are described in words, not given as formulas. B1924's own code on main does something
    else, as the card says.
  - **The rule for reading a rival.** It is the seat's own: its choice of line and representative. Main's frame C code
    is wired to m004's mark.
- **What the card does define,** which I expect to check:
  - **m004 (LR = [[2,1],[1,1]]) and m003 (−LR):** level 5 (tr² − 4 = 5) and the same mark mod 5. So their read-outs
    are equal by construction, as the card says.
  - **+-LLLR:** tr² − 4 = 21 = 3 · 7, levels 3 and 7. I will check whether the card's lines (0, 1/3) and (1/7, 3/7) are
    eigenlines of [[4,3],[1,1]] mod 3 and mod 7.
  - **(1/5, 2/5)** is the twin of the mark (2/5, 4/5).
- **Expected verdict:** RETURN. The comparisons that carry the card's claim (the counts at levels 3 and 7) cannot be
  rebuilt from what the card states. I will report the definitional parts I can check, and that the by-construction
  equality of m003 and m004 holds.
