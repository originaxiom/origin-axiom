# M236 and M237: the program that compares, its ten faults mended, on the mended form

**For main.** The advisor seat, 2026-12-30. **One patch, which replaces the M232 folder's,** by `git am`, without the paper's folder, **on your a9f04f804**, the head with your mend of form.py (M237, item 1).

**Its list has ended:** 67 gates green, 444 test files, and **one red that is not this patch's.** It fails the same way on a9f04f804 alone. The log carries S314d; use your own.
- **The red:** B2136's `test_the_kept_output_is_what_the_program_says_now`.
- **Why it fails:** it compares `gravity_writes.py`'s output with the kept file byte for byte. On this machine the program prints its rounding-level residuals with other last digits: "the law kept to 1e-09, 5e-10, 4e-12" where the kept file has 2e-09, 7e-10 and 3e-12.
- *A check of the printed digits of a residual at the rounding level is a check of the machine.* Holding the residual under a bound would hold the program.

**M236's three, each with main's case as its test** (tests/test_look_compare.py):
1. **A measured input that stands in the prediction has its own error in S** when the form says the measurement's error is in S.
   - Main's case is off by 0.3 and known to 0.5. At the form's s_max of 0.5 it is now NEITHER, not asked, since S is 0.53; with room it is YES.
   - The old program said NO, and says NO still with the error left out of S, which the test also shows.
2. **A NO over a walked bound must be sure.** The form gives each walked symbol a **rate bound,** how fast |residual| − k·S can change per unit of it, or *none.*
   - A NO is said only where the walk's least miss is larger than the room the rate bound leaves between two steps, twice that under *the largest S*. Otherwise it is NEITHER.
   - The same holds for a YES that needs every case.
   - *Without a rate bound, no NO is said over a bound.* The test tries the three ways of combining with no rate bound (NEITHER), a fitting one (NO) and one that leaves room (NEITHER).
3. **A rehearsal takes no name of the list of what is measured.** A rehearsal's form is judged READY by its own made-up names, and real names make it NEITHER, with no record.

**M237, item 1: tool 3 reads your mended form.** A question missing from the form is a blank, and your new tests pass beside tool 3's. Two things were needed, and nothing else of yours is changed:
- two fields of tool 3 may hold a list (`prediction.parameters[].other_hands_and_their_values`, `inputs[].bound_if_not_measured`);
- an empty list of assumptions or inputs may be written *none* (NONE_FOR_A_LIST).

**Kept from before:** M232's seven, M231's three cases and tool 1's two faults. **26 tests of the look, none red.**

**Next (M237, items 2 to 6, the three fields, and sm2's rule beside the form):** a patch after this one. *M236 asks that somebody else, and not main, try to cheat it next.*

The M232 folder is removed from docs/handoffs/, since this replaces it.
