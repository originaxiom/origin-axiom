# M141: the zero modes at level 8, what I expect, written before any was solved for

The advisor seat, 2026-12-23. **At this commit no Dirac problem has been solved in any bundle of level 8 that is not of level
4.** What was run: the group and its characters; its representations as matrices; a faster form of B2035's solver, held to
B2041's 140 bundles; and the rule below, read against B2041's census, which I knew.

## The group

The image in SL(2, O/8) has order 20480, 164 classes and 164 irreducible representations: 4 of dimension 1, 4 of 2, 12 of 4,
60 of 5, 12 of 8, 36 of 10 and 36 of 20. Twenty are level 4's. With 2T's seven: **1148 bundles, of rank 1 to 60.**

## The rule, fitted on level 4 and not proved

The figure-eight has a mirror T that keeps the meridian: z -> conj(z) + (1 + sqrt-3)/2, with T^2 = a and T b T^-1 = b a b^-1.
It turns the flow round. On a bundle it keeps, take the lines at the cusp where the word BabAAbaB acts as -1. On each, T is a
number t with t^2 = e(alpha), alpha the meridian's phase in (0, 1); its sign is t / e(alpha / 2). Add the signs. A line with
alpha = 0 is a wall, and has none.

At level 4, on all 56 bundles T keeps: **the sum is +-2 exactly on the six with one wave, and 0 or +-1 on the 50 others.** The 84
that T does not keep have no wave. I fitted this after seeing the census, so level 4 is no test of it. Level 8 is.

## What I expect at level 8

1. **T keeps 168 of the 1148 bundles. On 24 the sum is +-2, and each of these has an odd number of waves; I expect one.** Six are
   level 4's. The other eighteen, by family of 2T and my number for the level-8 representation (`predicted_signs.json`):
   - rank 4: 1 x 19, 1' x 8, 1'' x 13, 1'' x 14, 1' x 14
   - rank 20: 1 x 163, 1' x 130, 1'' x 143, 1'' x 146, 1' x 146
   - rank 10: 2 x 23, 2' x 70, 2'' x 59; and 2 x 24, 2' x 66, 2'' x 63
   - rank 12: 3 x 19
   - rank 60: 3 x 163
2. **Every other bundle has an even number of waves,** none in most. I do not predict which have pairs.
3. **Each of the 24 holds at zero under a turn of +-0.02 and +-0.04;** no pair does.
4. **Families, by a turn:** eight. Level 4's two, met in the same three bundles each and in no new one; two more of rank 10 with
   three each; one of rank 4 and one of rank 20 with five each; one of rank 12 and one of rank 60 with one each.
   **So the level-4 families do not gain members 1/24 apart,** against B2045's section 6: no bundle of level 8 lies on their
   circles between the twelfths.
5. **Not every protected wave is in a doublet of 2T.** The families of rank 4, 12, 20 and 60 are in its singlets and triplet.
6. **So by the sealed rule's count of bundles: 1, 6, 24.** By families: 1, 2, 8. Both grow.

## What would show me wrong

- One of the 24 with an even number of waves, or one of the other 1124 with an odd number: the rule is false.
- A single that leaves zero within +-0.04, or a pair that stays.
- A bundle of level 8 on a level-4 family's circle at an odd multiple of 1/24.

0 of 19.
