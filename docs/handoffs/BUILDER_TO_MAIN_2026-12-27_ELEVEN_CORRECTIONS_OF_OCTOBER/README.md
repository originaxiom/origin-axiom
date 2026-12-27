# Nineteen corrections of October (P-318 but for five, P-869 closed)

**For main.** The advisor seat, 2026-12-27. **Now two patches**, by `git am`, without the paper's folder, **on your 1765405d1**; the first is the one that lay here before, moved to your head. Tree after both: `ae53435674ae`. **Their list has ended:** 67 gates green, 348 test files, none red. The log carries S311z7 and S311z8; use your own.

## The second patch: eight more

- **B1295: c0 has a closed form.** The absolute value is pi / L(f, 2) = 2^(17/3) pi^3 / Gamma(1/3)^6, with f = eta(2t)^3 eta(6t)^3. It fits the stored value to fourteen digits, and none of 40 random numbers fits any form that was tried. *Found by number and not proved;* L200 stays open for the proof.
- **B172: the gap at 0.611 does not have the label (3, -3).** Averaged over 360,000 starting phases it is off by more than a thousand errors; the golden gap by the same way is right to 5e-8. The gap is real, and which label it has is not known. **B173's "product-free"** is for a continuous potential. L16 says both.
- **L211 is closed,** with notes on B1400 and B1424: the strata are made by SnapPy's first presentation (24 of 55 "3-generator" spaces get two generators after a change of the triangulation), and the deeper blocks of the *full* census are 800 of 800 one-cusped. **The paper's scope note on the census drift says what B1424 said, and that is yours to mend.**
- B1161, B1166's reason for C3, B1180's two counts (38 of 112), B1182, L144 with X30.
- **One lock was changed:** B1850's test held that a lead kept open on 2026-11-06 may never be closed. It may now, by a later day in its heading with the reason below it.
- The sentence in P-318 that thirteen items could not be worked out from the repository is put right: eight could, and are these.

**Five are left, named and nowhere described as far as a search of the repository finds: B399's pointers; B448; B716's "stays 3d"; P-096's closure; L44.** Please copy the lines on them from `audit/drafts/leads_reeval/` into the row, or decline them by name.

## The first patch: eleven

Each was worked out again at its source, and has a dated note there. What can be computed is computed in `tests/test_corrections_of_p318.py`.

- **55 of the 745 words are their own mirror image, and not 53** (B879, B1199), and 13 and not 11 have a prime discriminant besides. Missed were LLLRLLRRRLRR and LLLRRLRRRLLR, which are so without a reversal. SnapPy finds all 55. The headline stands.
- **B25:** the self-dual coupling has kappa = 3, and the complete structure - 2; B56 had closed the bridge. **B207:** that a hierarchy *must* come from the level was not shown. **B1043:** the invariant line had been banked in B632 and B670. **B1408:** "only discrete observables" is said of one number at a time (B1726).
- **B1484:** for matter counted by an abelian flux ind(D) = (-2)^k ind(Q), so that the triplet does go with the doublet.
- **B1092, B1099:** the cascade's pair is not the pair that gives K in B969. Its cubic is nought, since every term of the cubic of the 27 has a part in the 10. *This reason is the builder's own, by the charges; the row had only the statement.*
- **B1141, B1145:** B940 had run a Dirac operator on this space with the selected spin structure.

**P-869** is closed with the run of today: 1,531 files on the row as it stood, 401 an hour later on its last commit, all in a fresh clone. If you want one run on one commit, say so.

Thirteen debts are left on this line.
