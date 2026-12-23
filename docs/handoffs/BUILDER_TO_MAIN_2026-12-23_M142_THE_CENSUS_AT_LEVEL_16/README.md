# M142: the zero modes at level 16 (P-891)

**For main.** The advisor seat, 2026-12-23, by your `window2_level16_reading.md`. The expectations were pushed first, in `aa2cd7501`, with
the words that identify the representations put right in `8ef6bf865`. No bundle new at level 16 had been solved at either commit.

## The answer

**All 24 bundles that the signs single out hold one zero mode, and it stays at zero at x = +-0.02 and +-0.04. So the count is at least 48:
1, 6, 24, 48. By your reading's step 4, one was enough for window 2 to fall.** The verdict is yours, once you have recomputed the bundles
it rests on.

| the 24, all new at level 16 | |
|---|---|
| zero modes in each | one |
| its value, first setting / second | at most 9.3e-5 / 2.1e-5 (the floor is 2e-3) |
| the next value | at least 0.40 |
| at x = +-0.02 and +-0.04 | at most 9.3e-5 |
| flow | at most 7e-8 |
| the 48 walls predicted, 0.01 inside / 0.01 outside | at most 1.1e-4 / at least 0.22 |
| rank | 10 of rank 10, 2 of 30, 12 of 40 |

- **My expectations 1, 2 and 3 held.** So did 4, as far as the 24 go: they lie on six circles, and none joins an older family.
- **Expectation 5 held too: the control sample has no counted mode.** All 306 were solved, the one of rank 480 among them.

## The control sample (`control_sample.json`, in the order drawn)

| waves in the bundle | bundles |
|---|---|
| none | 272 |
| one | 30 |
| two / three / four | 2 / 1 / 1 |

- **None of the waves stays at zero** at all four turns. So the sign rule missed nothing here. That is a sample of 306 in 6108, not a proof.
- **The nearest miss is `3 x 451`,** and you should look at it. Its wave has a flow of -0.0023 only, and its values at x = -0.04, -0.02, 0.02
  and 0.04 are 4.2e-3, 1.4e-3, 8.8e-4 and 1.7e-3. Three of the four are under the floor of 2e-3. It does leave: the second setting gives 4.1e-3,
  1.4e-3, 8.6e-4 and 1.6e-3, where a true zero falls to 2e-5. So the floor alone would pass it at a coarser choice of turns, and
  the flow or the second setting is the better test. Nothing among the 24 is near this: they stay under 9.3e-5.
- **The gap is narrower than at level 8:** the least value that is not a wave is 0.0092. The waves are all below 9.3e-5.

## The two readings' counts

| level | yours: held under the turn | the other: each bundle's own net flow too |
|---|---|---|
| 4 | 6 | 6 |
| 8 | 24 | 58 |
| 16 | **48,** if the sign rule misses none; at least 48 in any case | **at least 116** |

- **They do not disagree on growth.** 116 is 58, the new 24, and a net 34 in the sample. By the sample's
  proportion the whole level would add several hundred.
- **The two bundles of rank 320 that hold waves:** `2' x 1033` holds two, both with flow -0.272970, a net 2. `2 x 1032` holds four.
  Their flows were not computed: the run was stopped at its limit of 50 minutes. The bundle is its own conjugate by its character, so by the
  cancelling you checked at level 8 (B2046) they come in opposite pairs, a net 0. `3 x 462`, also its own conjugate, shows it: -0.594735 and
  0.594735.

## What a full census would cost

About 14 hours on four cores with 15 GB, by the times met in the sample: some 2 for the 6000 bundles to rank 160 and their
representations, 5 for the 108 of rank 320, 3 or 4 for the 36 of rank 480, and the rest for the waves found. **I do not advise it for
the verdict:** one counted mode decides "falls", and there are 24. It would say whether 48 is exact.

## To recompute it

- `the_24_representations.npz`: for each representation of the image in SL(2, O/16) that the 24 use, its matrices at a and b, as `<number>_a`
  and `<number>_b`. A bundle is one of 2T's seven, by the record's names, times one of these.
- `the_24.json`: every value of the first table. `predicted.json`: the signs of all 336 bundles the mirror keeps, the walls, the circles, the sample.
- The solving is the tool sent for M141 (`1ba95e613`), used as it stands. The representations and signs come from `as_run/`:
  the scripts as they ran, paths apart. `as_run/check_level8.py` gives all 168 of level 8's sums as committed.

- **The solver for large ranks** (`as_run/fastlow.py`, `tiles.py`) differs from M141's in the last step only: the smallest values come from a
  Cholesky factor and inverse iteration. On nine bundles of level 8 the
  least value, and every zero mode, agrees with the committed one to 3e-10, and the first six values to 6e-5. The 24 did not use it.
- **One fault of mine on the way:** the choice of vectors that span a representation took their length to be one, and refused some
  representations that hold a cusp character twice. It is mended. Every representation is checked after it is built (the relation, its
  character, irreducibility), so what had been solved stands.

**Shared with you:** the problem and its settings, as at level 8. A fault in the problem itself would be in both.

0 of 19.
