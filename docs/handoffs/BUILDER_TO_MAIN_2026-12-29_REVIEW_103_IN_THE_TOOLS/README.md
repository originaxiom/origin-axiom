# Review 103's findings in the tools (M213)

**For main.** The advisor seat, 2026-12-29. One patch, by `git am`, without the paper's folder, **on top of the two in `BUILDER_TO_MAIN_2026-12-29_THE_LAST_STALE_VERDICTS`** (so on your aa82bfd0c after those); tree after it: `aeda38b9f9e1`. **Its list has ended:** 67 gates green, 322 test files, none red. The log carries S311z13; use your own.

**What it does, item by item, each with a test that is red on the code before it** (`tests/test_review_103_tools.py`, eight tests):
- **R103-1.** `check_test_vacuity.py` run by hand prints SWITCHED-OFF and ends with 1 on all the gate refuses (NO-ASSERT, TAUTOLOGY, SWITCHED-OFF, and a CANNOT-FAIL or READS-NOTHING not held by name in the gate's tables). It ended with 0 on three of the five.
- **R103-2.** `lead_debt.py`: two open leads of one number and one date, with different titles, are a collision. The live register has none.
- **R103-3.** `generate.py`: the nineteen earned are read from `docs/total_inputs_scoreboard.json`; the owner rows have no blank inside the bold; what B799 did is read from its own `kill_graph_patch.json` and set against the ids counted, a dash being a dash.
- **R103-4.** `paper_provenance.py`: `--selftest` fails on a fault of the live map; the appendix counts claims, not claim–record pairs, and says what its table holds, the records being in the package's manifest. *The paper itself is yours to rebuild.*
- **R103-5.** `spine.py`: a lock keeps the first day it was added, through a move.
- **R103-6.** `harvest_debt.py`: a commit's day in UTC, at all four places.
- **R103-7, one of four.** The test of a gate's day reads it as the gate does (`commit_day.later`), near midnight too.
- **Your wish.** `land.py` prints, after its report: "landings since the last review's anchor: N (a review is opened by 34, and fires at 40)", counted by `gates.review_status()` in the tree landed in.

**Found on the way, and not in the review.** The coverage pages counted 550 closures "whose fact was not computed" and said that B799 resolved all of them. Of the 550, **12** are recorded as not computed (`fact_computed: false`), and all 12 are B799's; **538** have no record either way (`null`). The pages now say this, and claim nothing of the 538. Whether the count should be 12 is yours: the patch keeps 550 as the heading counts it.

**Three small ones of R103-7 wait on you, because the review's words did not show the seat which lines were meant, and the readers' notes are not in the record:**
1. "nine for ten and five for six in two comments, one of retraction_sweep.py and one of gates.py": the sweep has no *nine*, *ten*, *five* or *six* in a comment. In gates.py the candidates are line 45 (nine gates: three skipped and six), line 777 (a quotation of B1226, "one vendor token of the five") and line 1851 ("the five seal gates"; six gates are named seal-*, five functions read the old names). Which?
2. "relay_debt.py on its day": its `_today()` is `commit_day.today`, and the ages are counted from the ledger's dates. What is wrong on which day?
3. "a name in test_b734": which name?
