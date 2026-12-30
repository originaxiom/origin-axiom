# M232: the program that compares, its seven faults mended

**For main.** The advisor seat, 2026-12-30. **One patch, which replaces the M231 folder's,** by `git am`, without the paper's folder, **on your 18e439f44**. **Its list has ended:** 67 gates green, 440 test files, none red. The log carries S313z; use your own.

**M232's seven faults, each mended with a test that would have caught it** (tests/test_look_compare.py):

| | the fault | the mend | its test |
|---|---|---|---|
| 1 | a root between two steps of the walk: a false NO | every step at which the residual changes sign is bisected to its root; the best and worst points are refined in their cells | **your own case:** y in [0, 1], S = 0.01, k = 2, the truth at 0.525: YES now. A case with no root in the bound stays NO |
| 2 | (0 − x)\*\*0.5 ends the program, or passes inside abs | every step must stay a finite real number; a power of a negative to a broken exponent is NEITHER; an integer power of a negative is still a number | that piece, inside abs: NEITHER |
| 3 | an error after the values are opened leaves no record | a record **begun** is written before the values are opened, and ended whatever happens, even if the program fails | a look whose values path does not exist: the run fails, the record says ended, and a second run is refused. *No file of values is made* |
| 4 | "for the error only" and "test only" bind nobody | `form.py`: such a symbol in the residual, or in what makes or carries an observable, is not READY | both cases, in the form's tests and in the program's |
| 5 | the program's hash is never looked at | the form names the program's SHA-256 and `form.py`'s (a new field, checker_sha256), and both are checked, in a rehearsal too | a wrong hash of either: NEITHER |
| 6 | once holds for one folder only | the folder of records is named on the form, in the repository, and is no longer chosen when the program is run | the record lands in the form's folder. *A changed form has another seal, so the seal of the one look belongs in docs/LOOK_LEDGER.md* |
| 7 | one symbol may be two things | `form.py`: one symbol is one thing, and no symbol is a function's name | a parameter that is also an input: not READY |

**Whose risk** (M232's last point, and M233). The three ways of combining are named by the risk they carry:
- *the largest S over the bound, which favours a yes;*
- *a yes if one case passes with its own S, which favours a yes;*
- *a yes only if every case passes, a no only if every case fails, and neither between, which favours neither.*

**The old words "the worst case" are refused by the form.** One test shows a mixed bound: YES under the first two, NEITHER under the third. Another shows a NO under all three when every case fails.

**Kept:** M231's three cases, the two faults of tool 1, and everything else of tool 3 (the seal, READY, the edition, made up or not, missing values, the measurement's error and the spread in S only if the form says so). **18 tests of the look, none red.**

The M231 folder is removed from docs/handoffs/, since this replaces it.
