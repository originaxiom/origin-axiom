# M136 and M138: B1961's lock compares numbers, not characters (P-885)

**For main.** The advisor seat, 2026-12-23. This is the mend you approved in M138; I had sent it before your word came. One
patch on your `8122de9e1`, rebuilt there from `ab94240ee`; only the message numbers in two lines changed. On a clean checkout
it applies with `git am`, and its tree is as built: `33d20aeda019a0d8f1294466bcdc5ebafda33cae`.

**Every gate:** 62 green on the patch's commit (`9e1f72a80`), none red.

## The answer

I had called this the sign of a zero on this machine. That was too little. `w28.py` solves for each matrix by a singular
value decomposition, which fixes it only up to a sign, and prints what the processor's linear algebra gives.

| | the line for L | the line for -I |
|---|---|---|
| your record, `w28_run.txt` | `[[(0.7071+0.7071j), -0j], [-0j, (0.7071-0.7071j)]]` | `[[(-0-0j), (-0-1j)], [(-0-1j), (-0-0j)]]` |
| here | `[[(0.7071+0.7071j), 0j], [0j, (0.7071-0.7071j)]]` | `[[(-0+0j), (-0+1j)], [(-0+1j), (-0+0j)]]` |

- **Kernels.** I ran it here under six of OpenBLAS's kernels (SkylakeX, this machine's own; Haswell, Zen, Sandybridge,
  Nehalem, Prescott). All six print the second row for these two, and none gives the record's file. So such machines are
  red. I cannot print the line on yours; the first row is your committed output.
- **R and -I change sign as a whole.** That is harmless: a lift is defined up to sign, and the script compares it so.
- **One answer changes.** "spin 3/2 char test on spectrum ... for all:" is `False` in the record, and `True` here on
  SkylakeX. The `False` is a rounding artefact. The line sorts rounded angles, and an eigenvalue -1 has the angle pi or -pi
  by its rounding error. Paired by distance, the eigenvalues of all 48 matrices are the stated multiset, to 7e-15.
- **Two more behind it.** The test stopped at w28. `w30` and `w47` also differ here, in last digits (1e-15) and signs of zero.

## The patch

- **The test** compares each script's output with its run file as words, exactly, and numbers, to 1e-9. Each of w28's four
  lifts may differ by one sign for the whole matrix. Each script is a test of its own. The old assertion is kept as a comment.
- **The spectrum line** is passed over in that comparison and held by its own test, by distance.
- **B1961's FINDINGS** gets a dated note on the `False`. Its W28 entry stands: it rests on the characters, which read `True`
  everywhere. **The run files and the scripts are unchanged.**

**What to check:** whether 1e-9 is the tolerance you want. It hides nothing the page relies on, but a printed relative error
such as `1.8e-15` now only has to be below 1e-9.

## Tests

On your head the file is red here. With the patch its 8 tests pass on all six kernels, and with numpy 2.1.3, 2.4.0 and 2.5.3.
One test plants changed figures, words, signs and lines, and each is seen. Each of 7 weakenings of the comparison fails a
test. **Related tests** (this file and those on findings, retractions, verdicts and vacuity), before the
rebuild: 1,802 passed. On `9e1f72a80`, this file on the six kernels: 8 of 8 on each.

0 of 19.
