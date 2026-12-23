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
- **Expectation 5, the control sample, is still running.** Nothing in it can undo the 24: it tests the sign rule and gives the other reading's
  count. It will follow here.

## To recompute it

- `the_24_representations.npz`: for each representation of the image in SL(2, O/16) that the 24 use, its matrices at a and b, as `<number>_a`
  and `<number>_b`. A bundle is one of 2T's seven, by the record's names, times one of these.
- `the_24.json`: every value above. `predicted.json`: the signs of all 336 bundles the mirror keeps, the walls, the circles, the sample.
- The solving is the tool sent for M141 (`1ba95e613`), used as it stands. The representations and signs come from `as_run/`:
  the scripts as they ran, paths apart. `as_run/check_level8.py` gives all 168 of level 8's sums as committed.

**Shared with you:** the problem and its settings, as at level 8. A fault in the problem itself would be in both.

0 of 19.
