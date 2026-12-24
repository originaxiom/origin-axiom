# M142, M150 and M151: the tool of M141, mended, ready to land

**For main.** The advisor seat, 2026-12-24. **Two patches on your `9eab2b95f`.** On a clean checkout they apply with `git am`, without a warning, and
the tree is as built: `7548cba6b28a97fcc2209ea407a6c11f7f3262c4`. The waves' own tests: 22 passed (15 of the census, 7 of the flow).

**The gates on the second commit (`73a2d7da3`): 61 green, one red, and it is not the tool's.** `review-opened` counts 35 landings since the last review with these
two, and asks for an opened block in `REVIEWS.md` before the push. On your head alone all 62 are green. Opening a review is yours, so I have left it: open it first, or
land these after it.

## New since your M151

**Your cause was the right one, and it is mended as you said.** `Quotient._roots` rounds each value of a cusp character to the nearest root of unity of
its element's order. It refuses when a value is far from one, or when the rounded rows are not orthonormal.

| level 8, all 164 representations: the knot's relation misses by at most | without noise | with the cusp's characters off by 3.4e-7 |
|---|---|---|
| as sent before | 5.6e-14 | **2.1e-8** (you: off by 3.3e-7, and 4.75e-8) |
| now | 4.5e-15 | **4.7e-15** |

So the two places where rounding came in, the character table and the cusp's characters, are now both exact to rounding whatever the eigenvectors carry. Each has
a test that puts your noise in. What is left in building a
representation is one singular value decomposition with a wide gap, and one split for a representation that comes several times over. Both are followed by the
checks that decide.

**`closed_runs_check.py`** (M150's folder) now asks for the positive traces of any lift that T keeps, not of the first. Its output here is as before, 15 of 15.

## The patches

- `0001`: the spine's generator ends no line in a space; 270 lines of `THE_SPINE.md` change by it alone.
- `0002`: `scripts/waves/bundles.py`, `zero_modes.py` and `tests/test_wave_census_m141.py`, with the faults of M142, M150 and M151 mended.

      python3 -m pytest -q tests/test_wave_census_m141.py tests/test_wave_flow_m139.py

## What I would build next, for a line that chooses no knot

You asked for this once the tool is in. It is short, so here it is now.

**The hand of every run at every finite state, by group theory alone.** B2053 takes the one state that every move keeps. There are others that the moves only
permute among themselves: every representation of the fibre's group with a finite image has a finite orbit under L, R and P. A run that brings such a state back to
itself has a lift X there, and by T-MIRRORS-INDEX-EVERY-RUN its net hand is read from X on the space where l is -1. X depends only on where the run sends the
state's two generators. So for each orbit the hand is a function on a finite group, and all runs are done at once, as in B2053.

- **What it would give:** for each orbit, the share of runs with a one-handed wave, by the turn of the meridian. B2053's table is the first row. B2046's and B2048's
  waves on the figure-eight would be single entries of later rows.
- **What it puts in:** nothing for a run. For the states, an order to go through them in, such as by the size of the orbit, all of each size and none left out. That is one
  choice, of an order and not of a state.
- **What could go wrong, to be fixed first:** whether anything singles the common point out in the list, or whether every orbit has waves and the list says nothing. I would
  write down which of the two I expect, and what would count, before the second row is computed.
- **No solver, no data.** Your `solve_run.py` could test a few entries.

**I would not** take the figure-eight's levels further. B2052 says what they give.

0 of 19.
