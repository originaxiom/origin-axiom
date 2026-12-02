# EXPECT — Q0172 (sm2, fam3-v1-high-03's card), written before any run

Another Step 5 audit, with effect "irreducible — S01, S02, S03, C04" and "joints_removed = 0". As in Q0158, Q0164,
Q0165 and Q0181, a joint and its removal are not defined on the card. The 8-switch "common-system floor" counts
orbits of a hand-built 228-dimensional family under U(228). The card defines it in detail, but what the floor shows
about the roadmap's switches is a reading, not a theorem.

**What I expect to recompute exactly:**
- T3: |det(A − I)| = |2 − tr A| = 1, 5, 2, 3 for RL, −RL, RL² and R³L.
- T2: the Gieseking A_G = [[0, 1], [1, 1]] has det −1 and A_G² = RL, and it fixes the same mod-5 eigenline span(1, 3)
  as RL (double eigenvalue 3 mod 5). −RL fixes that line pointwise (eigenvalue +1 mod 5 against −1 for RL).

**Frame parts I expect to check with main's frame,** written in beside my scripts, at the card's L_0 = 2 with the
covariant end:
- mirror-evenness and SL(2, Z) invariance of the 7-vector;
- m003 (−RL) giving m004's 7-vector by construction (same mod-5 line).

**Not expected to be recomputed:**
- DR*, which needs a change to main's triplet;
- J_cp, whose weights w_p the card does not define;
- the 228-dimensional orbit counts.

**Expected verdict: RETURN.** The theorem rests on undefined joints, and J_cp's weights are undefined. I will report
the parts that reproduce.
