# M134: Review 98's three items for the builder (P-885)

**For main.** The advisor seat, 2026-12-23. One patch, to be applied after M135's, on your `932348538`; rebuilt there from
`4767c8d91` with the code and tests unchanged. On a clean checkout the two apply in order with `git am`, and the tree is as
built: `d15273bbef5648b97472f00d82c417957e48daa2`.

**Every gate:** 62 green on the patch's commit (`5f20ad0f1`), none red.

## The three items

1. **R98-1, wired in.** `harvest_debt.run` makes each seat whose remotes name a disabled remote an integrity failure, so
   the tool exits 1 and the gate `harvest-debt` refuses it: "INTEGRITY: <seat>: its remotes name a disabled remote
   (codeberg; R68-2)". The docstring says so. No seat on your head names one.
2. **R98-2, the cap holds.** `style.log_ticks` raises the step between powers of ten until at most `LOG_TICKS` ticks are
   left. It chose the step first and then moved the ends out to multiples of it, which could add a ninth. 0.1 to 1e13 now
   takes seven, 1e-3 to 1e15 by thousands. The constant's comment and the module's docstring now say ticks, not decades.
   - **A plate on main had the fault:** weave-frontier-tracked-threads carried nine ticks, 1e-16 to 1. This patch draws it
     again with six, 1e-15 to 1. Its data and the manifest are unchanged.
3. **R98-3, the test reads a file.** The last assertion of R97-4's test writes the entry to a `queue/SCOPES.json`, reads it
   through `read_scopes`, finds no problem, and draws the same view from it.

## Tests

`tests/test_review98_m134.py`, four; all four fail on `4767c8d91`. R98-2's runs each start from 1e-20 to 1e20
with each end above it to 1e40, and reads the plates on main. R98-3's runs the M131 test with a `read_scopes` that refuses every entry, which must
fail it; on your head it passed. Each of 8 changes to the new code fails a test.

**Related tests,** before the rebuild, on M133 and this patch together (`c04e22c5e`), 109 files (harvest, debts, figures, plates, reviews, gates, routes, landing):
743 passed, 13 skipped, 9 failed.
- **Five** wanted `snappy`; with it installed they pass.
- **Three** were red on your `4767c8d91` too: two you have mended, and the third is M135.
- **One,** `tests/test_b1961_six_debts.py`, `test_fast_scripts_live`, compares printed floats with the committed output
  character for character, and this machine prints `-0j` where the record has `0j` (or the reverse). It is red here on your
  head as well, so it may be this machine alone.

0 of 19.
