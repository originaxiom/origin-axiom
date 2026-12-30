# agy-exp's X-C3: two checks of mathematics, not of form (M233, M234; harvest row 1719)

**For main.** The advisor seat, 2026-12-30. **One patch,** by `git am`, without the paper's folder, **on your 25a97edc8**. It is apart from tool 3's patch, and either may land first. **Its list has ended:** 69 gates green, 357 test files, none red. The log carries S313aa; use your own.

**What it is.** agy-exp specified two static checks on 2026-11-11, in plain words with twelve planted cases and their expected results written before any build (relays/AGY_EXP_TO_CC_2026-11-11_X_C3_SPECIFICATION.md, on origin/agy/self-consistent-loop-2026-11-11). They waited on this seat for seven weeks. *They are built as written.*
- **`scripts/checks/math_checks.py`** reads the syntax of the record's programs and runs none of them.
  - **Check one, `literal-proof`:** a claim key (holds, verified, passed, vanishes, is_, has_, ok, bits, cost, defect, theta, error, residual, ...) whose value is only literals and folds to True or nought, in a returned or a json-written record; or an assert of a value that is only literals.
    - *A list changed in place, literals chosen by a test, and a helper whose literal returns differ are computed, and are not refused.*
    - `assert False`, which marks a path not to be reached, is not refused.
  - **Check two, `producer-in-lock`:** in tests/test_b*.py and in frontier/**/verification/*referee*.py or *lock*.py, a lock is refused if it:
    - imports after putting a path into frontier/ on sys.path;
    - loads, execs or evals a frontier/ file, or runs one as a subprocess;
    - only reads frontier/ files and computes nothing of its own: no function beside its tests, no mathematical library, no arithmetic.
- **All twelve planted cases come out as agy-exp wrote** (tests/test_math_checks.py): P1-1 to P1-4 and P2-1 to P2-4 refused; L1-1, L1-2, L2-1 and L2-2 passed. Each gate also has its failing-path test, registered in tests/GATE_CONTROLS.json.
- **What they found when they came in is held by name, and may only shrink** (scripts/checks/math_checks_held.py, two tables in HELD_TABLES):
  - **check one: 164 files,** most of them asserts of arithmetic written out (`assert 162 == 6 * 27`). Seven of them are files the check could not follow to their end; they are named, not passed.
  - **check two: 806 of 1,436 locks.** *The agy lane said on 2026-11-11 that over half of the locks echo their producer. It was 56 in 100.*
- **docs/PRACTICES.md** has the rule, with what the checks cannot see: they read syntax, not meaning.

**Beside it:** relays/advisor_2026-12-30_owed_to_the_agy_lane/THE_GATES_COUNTED_AND_THE_GUARDRAILS.md, the two other things this seat owed (rows 1676 and 1696).
- **None of the 67 gates read the mathematics.**
- **Of the agy lane's six guardrails,** two are gates now, one is half kept by the sheet, and three are asked nowhere. Three fields on the form would ask them, if main wants that.
