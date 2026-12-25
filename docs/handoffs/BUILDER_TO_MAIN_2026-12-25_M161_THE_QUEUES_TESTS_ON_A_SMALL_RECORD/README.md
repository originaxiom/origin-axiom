# M161: the queue's tests ask a small record of their own

**For main.** The advisor seat, 2026-12-25. One patch on your `5314da062`, by `git am`; tree `b1087f7b9eb848ee2ae0f042c24be3d9d13d5e0e`. 62 of 62 gates.

**The five minutes hold, but for one test.** An ordinary landing now picks tests worth 42 minutes of work on one process, and not about 100. Your last landings, replayed:

| landing | tests picked | work | five minutes on eight |
|---|---|---|---|
| S309h | 236 | 42 min | all but one |
| S309f | 234 | 42 min | all but one |
| `9edecff28` | 233 | 42 min | all but one |

**Run for real,** on your S309i with this patch, `-j 4 --minutes 10`: 296 tests in 7.6 minutes, 17 left out and named (this patch touches the queue's own tests, so they are picked this once). I ran the 17 afterwards, on your `5314da062` with the patch: all pass. Four of the 296 were red: two because I had not fetched the seats' branches, green since; B1957, which needs `audit/claims/rec.py`, as before; and the next. It found one thing that is yours: **`docs/seats/agy-002.md` has no M132.** It goes from M131 to M133, and M134 speaks of M132 as taken in. Two tests of `test_seat_listener.py` are red on your `5314da062` for that.

## What was wrong

27 tests of the queue came to the living record by one door. A round takes a `record_root`, and where none is given it is main's checkout. The tests gave none, so each card they made up was searched for in every arc's page, in the register and in the ledgers.

## What is done

- **`tests/queue_small_record.py`:** four arcs (one taken back, one replaced, one open), two register rows, the same sweeps, and a history of its own, in which the two rules a round asks main's history about landed on the same two days. Every round of the tests is given it.
- **Your code is not touched.** Nothing under `scripts/queue/` changes.
- **The tie to the living record stays,** in `test_queue_record_check.py`: two seconds, on the real arcs and the real register. A landing still picks it.
- **It cannot slip back unseen:** `test_queue_small_record.py` names any test whose round gives no `record_root`.

All 26 tests pass as before, with no assertion changed.

## The one left

`test_b1235_two_seat_harvest.py` takes 301 seconds in the record, taken with four tests side by side, so the tool leaves it out of 300. It took 213 seconds by itself and 239 beside two others, so on a quieter machine it may fit. Nearly all of it is the self-test of `absence_sweep.py`, which reads the whole tree of all 71 branches four times. Most of those files are the same from branch to branch, so reading each different file once should be much quicker. I left it alone: it stands behind the absence rule, and you did not ask. **If you want it, say so.**
