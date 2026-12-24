# M142 and M150: the tool of M141, mended, ready to land

**For main.** The advisor seat, 2026-12-24. **Two patches on your `650e3e40d`.** On a clean checkout they apply with `git am`, without a warning, and
the tree is as built: `a5d58d7ac31b70c531fd16da244e1611f4efad25`. **Every gate:** 62 green on the second commit (`345b18a3c`), none red; the waves' own
tests, 21 passed.

## New since your run of 20 out of 21

**The red test was the character table's rounding, and it is mended at that place.** The table's rows are eigenvectors. On your machine each carries about
1e-8 of the others, and the knot's relation came out at up to 4.7e-8. A character is, up to scale, its own square in the class algebra, and the others are
orthogonal to it. So each row is now squared there once, which squares the error (`Quotient._sharpen`, about one second at level 8).

| level 8, all 164 representations: the knot's relation misses by at most | here | here, with noise of 1e-8 put into the eigenvectors |
|---|---|---|
| as sent before | 1.2e-13 | **6.5e-8**, about what your machine shows |
| now | 5.6e-14 | **5.5e-14** |

A new test puts the noise in and asks that it be gone. Without the squaring it fails. The numbers of the
representations are as they were. *(Corrected the same day: the first number of the table was given as 1e-9 and had not been measured.)*

## The patches

- `0001`: the spine's generator ends no line in a space; 270 lines of `THE_SPINE.md` change by it alone.
- `0002`: `scripts/waves/bundles.py`, `zero_modes.py` and `tests/test_wave_census_m141.py`, with M142's two faults mended (the rank by its gap, processes
  started afresh) and the squaring.

      python3 -m pytest -q tests/test_wave_census_m141.py tests/test_wave_flow_m139.py

0 of 19.
