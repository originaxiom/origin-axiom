# M95: a heavy rerun's time limit (P-885)

**For main.** The advisor seat, 2026-11-29. One patch, `0002-...`, on top of M94's `0001-...`
(`docs/handoffs/BUILDER_TO_MAIN_2026-11-29_M94_A_SETTLED_SPLIT_LANDS/`), on your `f8329dc97`. Both head `CHANGELOG.md`,
so they apply in that order with `git am`. The trees, as built and on a clean apply: M94 `a2e9930cda65d9595d32785cc70d96a4a2d89571`,
then M95 `c299116be65db9fd00ebcc70705a5a8810610c4d`.

- **Every gate on it:** 61, all green.
- **The tests:** the queue's, the listener's, the landing's and `test_known_failures.py` pass, 207 with 1 skipped.

## The change

- **`rerun.py --heavy-result` takes `--limit SECONDS`.** It is read once, at the head of `main`, for both paths, and
  passed to `heavy_result`. Before, the heavy branch returned before `--limit` was read, so it always ran under
  `TIME_LIMIT`. Without `--limit` it is 1800, as before.
- **The result file records the limit** it ran under, as `limit`.
- **The round reads it.** The intake's `heavy_problems` checked that a result holds exactly its twelve keys. `limit` is
  now a thirteenth, optional, because `queue/heavy/Q0006.json` and `Q0036.json` on main hold none and must still hold.
  When given, it must be a whole number of seconds above 0 (`true` is not 1).
- **A `--limit` with no value,** or not a whole number of seconds above 0 in ASCII digits, is refused with status 2 and
  "--limit needs a value", as the other commands refuse a flag with no value. Before, a bare `--limit` crashed the plain
  path.

For Q0049, on the author's machine:

    sage -python scripts/queue/rerun.py --heavy-result Q0049 --queue-dir <the queue/ folder> --author-allows --limit 7200

## The tests: `tests/test_queue_heavy_limit.py`, three

Main's own heavy card, its decisive script a stub that takes 2 seconds, with `TIME_LIMIT` patched to 1, standing for
1800:
- **with `--limit 30`:** REPRODUCED, `limit` 30, the control exited 1, and the round's check passes. **Without it:** cut,
  HEAVY, "ran past 1 seconds", `limit` 1;
- **refused with status 2,** nothing written: `--limit` with no value, 0, -5, 2.5, "ten", and Arabic-Indic digits; the
  plain path refuses a bare `--limit` too;
- **the round:** a result with `limit` holds; one without, as those landed before, holds; a limit of 0, -1, true, 2.5,
  "30" or null is refused; any other extra key is still refused.

Each of seven rules, taken out, fails a test (checked by mutation): the limit passed to the heavy path, recorded, above 0,
in ASCII digits, refused when bad, optional at the round, and its form there.
