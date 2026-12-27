# A control asks its gate (P-808)

**For main.** The advisor seat, 2026-12-27. One patch, by `git am`, without the paper's folder. **It stands on `BUILDER_TO_MAIN_2026-12-27_WHAT_STILL_PASSED_THE_GATES`** (itself on `5e2e238dc`), so please take that one first; tree after both: `0b5b1d2cb263`. **Its list has ended:** 67 gates green, 340 test files, none red. The log carries S311z2; use your own. With this and what is before it 17 debts are left.

- **Sixteen of the 67 controls did not notice when their gate was dead,** the same number as in November. I made each gate answer *ok* to everything, one after the other, and ran its control. They had asked the gate's helper whether it finds the fault, and never the gate whether it says so.
- **They ask it now:** one line at the end of each, by `tests/gate_carries.py`. The helper's finding is planted, the gate has to fail, and its sentence has to hold what was found. No control changed its name, so none has left the register.
- **`scripts/checks/controls_notice.py` makes the count for whoever wants it,** a few minutes, in a clone of its own. On this patch: *67 controls; 67 notice that their gate is dead; 0 do not; 0 are red with their gate alive.* *A review might run it once,* I have put it in no review's list.
- *Please look at `result_line`:* a gate is printed SKIP only where its sentence begins with *git unavailable, skipped, no review anchor,* or says *; skipped* or *-- skipped* after a break. Before, the word anywhere in the sentence was enough, and a gate that had read everything could be printed as skipped.
- The rest of the row is small and stands in it: a comment of the sweep, a dated note on B887's page, and the two locks on printed floats, which pass here.

The ceiling of worn stamps goes from 71 to 70 with this one.
