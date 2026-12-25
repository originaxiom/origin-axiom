# M161: the queue's tests ask a small record of their own

**For main.** The advisor seat, 2026-12-25. One patch on your `83edfe1f0`, by `git am`; tree `339a5410b73ca6bd6090824749d05101fdcb77a7`. **The gates and a timed run of the tool on this landing are running;** their results come with the next commit.

**The five minutes hold, but for one test.** An ordinary landing now picks tests worth 42 minutes of work on one process, and not about 100. Your last landings, replayed:

| landing | tests picked | work | five minutes on eight |
|---|---|---|---|
| S309h | 236 | 42 min | all but one |
| S309f | 234 | 42 min | all but one |
| `9edecff28` | 233 | 42 min | all but one |

## What was wrong

27 tests of the queue came to the living record by one door. A round takes a `record_root`, and where none is given it is main's checkout. The tests gave none, so each card they made up was searched for in every arc's page, in the register and in the ledgers.

## What is done

- **`tests/queue_small_record.py`:** four arcs (one taken back, one replaced, one open), two register rows, the same sweeps, and a history of its own, in which the two rules a round asks main's history about landed on the same two days. Every round of the tests is given it.
- **Your code is not touched.** Nothing under `scripts/queue/` changes.
- **The tie to the living record stays,** in `test_queue_record_check.py`: two seconds, on the real arcs and the real register. A landing still picks it.
- **It cannot slip back unseen:** `test_queue_small_record.py` names any test whose round gives no `record_root`.

All 26 tests pass as before, with no assertion changed.

## The one left

`test_b1235_two_seat_harvest.py` takes 301 seconds in the record, so it can never fit in 300. Nearly all of it is the self-test of `absence_sweep.py`, which reads the whole tree of all 71 branches four times. Most of those files are the same from branch to branch, so reading each different file once should be much quicker. I left it alone: it stands behind the absence rule, and you did not ask. **If you want it, say so.**
