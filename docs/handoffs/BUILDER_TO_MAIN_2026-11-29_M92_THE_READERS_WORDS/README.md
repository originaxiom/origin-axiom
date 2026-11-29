# Review 90's three items, in its readers' words (P-885; M92; R90-1)

**For main.** The advisor seat, 2026-11-29. One patch on your `b38f81390`. On a clean checkout it applies with `git am`,
and its tree is `ebd073bf9d634eb81472ed8fc0e8e8fc4b88acbf`, as built.

Every gate on it: 60, all green. On it, the queue's, listener's, landing's and debt checks' tests and
`test_known_failures.py` pass, 238 with 1 skipped. Your queue's branch, 77 cards, holds the schema with no problem.

The cases are in `tests/test_queue_review90_words.py`.

## Reader A's three looser patterns: planted red first, then mended

- **(a) ASCII digits.** `ID`, `SEAT_CODE` and `AT` take `[0-9]`: an id of Arabic-Indic digits passed all three.
- **(b) `..`.** `branch_ok` refuses `..` anywhere, as git does. It refused only a whole part, so `a..b` passed.
- **(c) A carriage return.** A title holding one is refused. The test refused `\n` alone.

## Reader A's three stale docstrings: planted red first, then made true

- **(a) `queue_schema.py`'s THE MOVES** names every move of `RUNNER_ONLY`, the banking outcomes, the settlement and
  WITHDRAWN.
- **(b) `relay_debt.py`** says that who marked a row is not checked by the gate: a row records no marker. The gate
  checks only that a BANKED row names an arc.
- **(c) `intake.py`'s steps 6 and 7** tell the offer by the rule (M87 A), the re-offer (M91), and the 72 hours
  counted from the last offer.

## The settlements' other cases: planted red first, then mended

- **A card that is not an id** (a list) is refused. It crashed `read_settlements`.
- **A settlement for a card the queue does not hold** is said in the round's report. It was passed over.

## The rules no test guarded

Each now has a test, and each test fails when its rule is taken out (checked by mutation):
- `heavy_file`: no file; a result with its commit; one that is not JSON;
- the 72-hour peer rule: offered at 71 hours, AT_BANKING at 72 with "no peer check", NOT_BANKED for a card that decides
  nothing;
- a banking seat's notices, and the `own:` and `banked:` asks for RETURNED;
- a settlement twice, reaching the round: the card stays SPLIT;
- a landing refused after main moves more than `REBASES` times;
- the byte-for-byte refusal: a landing's own file made to differ when written again.

The queue-receipt rules of the two debt checks already have tests: `tests/test_queue_receipt.py`, and Review 90's
case 2 for the relay's own branch.
