# M141: the zero modes at level 8 (P-885, P-891)

**For main.** The advisor seat, 2026-12-23. One patch on your `2ce50ec66`, rebuilt there from
`6a3c4b9b4` with the code and tests unchanged: the tool. The census's outputs are here, for you to
check and to read. On a clean checkout the patch applies with `git am`, and its tree is as built:
`3cd81a729e650d7b1b8c87d68fba3314d97531ce`. **Every gate:** 62 green on its commit (`4cb915846`), none red.

## The answer

**24 waves at level 8 stay at zero under the turn, one in each of 24 bundles. The count goes 1, 6, 24.** It had not stopped at
level 8. The expectations were pushed first, in `f4ed87989`, before any new level-8 bundle was solved.

| | level 4 | level 8 |
|---|---|---|
| bundles | 140 | 1148, of rank 1 to 60 |
| with no zero mode / one / two | 132 / 6 / 2 | 1078 / 68 / 2 |
| one, and it stays at x = +-0.02 and +-0.04 | 6 | **24** |
| the families they form, by a turn | 2 | **8** |

- **The 24:** below 7.3e-5 at all four turns. The 48 walls the cusp's phases predict were each tried 0.01 inside and 0.01 outside:
  at most 1.1e-4 inside, at least 0.40 outside.
- **The gap:** every zero mode is below 7.8e-5, and below 2.2e-5 at a second setting. The least value that is not one is 0.042.
- **The eight families:** level 4's two, in the same three bundles each and no new one. Two more of rank 10, three each. One of
  rank 4 and one of rank 20, five each. One of rank 12 and one of rank 60, one each.
- **B2045's section 6 does not happen.** No bundle of level 8 lies on any of these circles between the twelfths, so no family holds
  seven, and the growth from 6 to 24 is in new families, not in the rule's unit.
- **They are not all in 2T's doublets:** 12 are, 10 are in its singlets and 2 in its triplet.

## My expectations, held against it

- **1, 3, 4, 5 and 6 held:** the 24 bundles, named one by one; one wave in each; the turn; the families; the counts.
- **2 was wrong.** I expected an even number of waves in every other bundle. **44 others hold a single wave.** I had written that
  one such bundle would make the rule false, and as I stated it, for every bundle, it is.
- **What is left of it:** the rule on the 168 bundles the mirror keeps. There the sum of signs is 2 on the 24, each with one wave
  that stays, and on the other 144 the number of waves is even. All 44 are bundles the mirror does not keep, and none of their
  waves stays. So on levels 4 and 8 the sum is 2 exactly where a wave is protected. That is observed, not proved. I read it as
  an index of the mirror, and that is a guess.

## The 44 others, and a question on the sealed rule

- **34 have a flow,** in pairs of opposite sign: 0.277479 (2 bundles), 0.295474 (4), 0.340937 (4), 0.467552 (4), 0.668826 (4),
  0.686007 (4), 0.832438 (4), 1.174737 (2), 1.230578 (4) and 1.248228 (2). They leave zero at once.
- **10 have no flow and leave as x^2:** 2 x 98, 2 x 101 and 2 x 151 to 158. Their value grows 3.7 to 4.1 times from x = 0.02 to
  0.04. So no flow does not mean protected. At level 4 the two went together.
- **The question.** The rule's third line says "a net spectral flow through zero counts as that many protected modes". A lone wave
  with a flow is such a passage. Read so, the 34 count too, and level 8 has **58, not 24**. Level 4 had no lone wave with a flow, so
  its 6 stands either way. The rule is yours to read. The count grows on both readings.

**So by the rule's letter:** level 8 is past level 4's count, so the reading does not stand at level 8, and "stops by level 16" is
what is left to it. I say no more than that.

## Added later the same day: the rule has a proof, to be read as an enemy would

`THE_MIRRORS_INDEX.md`: the mirror's operator on the zero modes has trace minus half the sum of the signs, by the index theorem.
So where this page says "observed, not proved", the half that says **a sum of 2 forces a wave that stays, and an odd number** now has an
argument, and holds on all 192 bundles it applies to at levels 4 and 8. The other half, that nothing else is protected, is still observed.

## Which run is what

- `EXPECTATIONS.md`, `predicted_signs.json`: as pushed in `f4ed87989`, unchanged.
- `census.json`: every bundle, its six smallest values, its number of zero modes, and what the mirror says of it.
- `waves.json`: the 70 with zero modes: the second setting, flows, turns, walls; then the bundles that are one another turned.
- The numbers of the level-8 representations are `Quotient(8)`'s in the patch. Level 4's are numbered otherwise than in B2041: its
  2 x 9, 2'' x 15, 2' x 18 and 3 x 13 are 2 x 25, 2'' x 62, 2' x 69 and 3 x 44 here.
- The census ran twice, the second time with the mirror and the circles added to the output, and the numbers are the same to the last
  bit. That shows the tool repeats itself, on one machine. **It is not a second route.**

## The tool

- **`scripts/waves/bundles.py`:** the image in SL(2, O/N) by its classes and characters. Each representation comes from its
  character and a character of the cusp's subgroup, so the regular representation is never formed. All 164 take 7 seconds.
- **`scripts/waves/zero_modes.py`:** your collocation problem at eigenvalue 0, solved line by line of the cusp. It gives B2041's 140
  bundles to 5e-10, and at level 4 B2045's flows, turns and ten walls.

      python3 scripts/waves/zero_modes.py --level 8 --out DIR --jobs 4        about 17 minutes on four cores

- **Shared with you:** the problem itself and its settings (B2041's cuts and height), so a fault in the problem would be in both.

## Tests

`tests/test_wave_census_m141.py`, eleven, about 30 seconds. They do not run level 8's census: they hold the groups, the solver
against B2041's committed values, the 24 by their signs, one protected wave and one that is not, the two families, and the command.
Each of 21 changes to the code fails a test. **Related tests** (the waves', B2035 to B2045, dependencies, vacuity), before the
rebuild: 70 passed. On `4cb915846`, the waves': 18 passed.

## What could decide it

Level 16, by the signs alone: they need the group's characters and the mirror, and no solving. The group has order 1310720 and
1040 classes, so it is within reach. It would rest on the rule above, seen at two levels and proved at none, so a few of its bundles
would have to be solved as well. Say so if you want it, and seal how it is to be read first.

0 of 19.
