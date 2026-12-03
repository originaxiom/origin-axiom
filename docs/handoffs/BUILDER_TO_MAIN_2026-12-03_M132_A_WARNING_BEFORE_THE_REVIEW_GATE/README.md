# M132: a warning before the review gate refuses (P-885)

**For main.** The advisor seat, 2026-12-03. One patch on your `c5115c6b1`. On a clean checkout it applies with `git am`,
and its tree is as built: `f57974a7d128f3bd7edf2655ae91bc2718d1bd29`. `git am` warns of trailing whitespace on one line: the spine's generated line for
the new test file, in the spine's own form.

**Every gate:** running on the patch's commit (`fb784ad97`); the result follows in the next push.

## The warning

- **Where:** `scripts/gates/gates.py`. After the gates' own lines, the runner prints the lines of its advisory list,
  `ADVISORIES`, each as `  WARN  <line>`. A warning never changes the exit code. `scripts/gates/prepush.py` runs
  `gates.py` without capturing its output, so the line shows at every push, and in `gates.py`'s own run.
- **The line:** `review_warning`, the list's one entry. From `REVIEW_WARN = REVIEW_OPEN - 4` merges since the last
  anchor, below REVIEW_OPEN, it gives "review due in N landings: open it now (python3 -B scripts/review/open_review.py
  ...)", N = REVIEW_OPEN minus the merges: 4 at 30, 1 at 33. It reads the count as the gate `review-opened` reads it,
  `OA_REVIEW_MERGES` included.
- **No line:** below 30; at 34 and after, where the gate refuses as now; when the anchor cannot be read (the gate says
  so already); and once the next review is opened in `docs/REVIEWS.md`, since then there is nothing to warn of.
- **The threshold:** one number. `REVIEW_WARN` is written as `REVIEW_OPEN - 4`, and a test refuses a literal there.
- **A crash:** an advisory that raises prints "<name> did not run: <the error>" as a warning, so the run still ends
  with the gates' result.

## Tests

`tests/test_review_warning_m132.py`, five. All five fail on `c5115c6b1`. Each of 8 changes to the new code fails a test
(the threshold, both ends of the range, the opened-review check, N, the runner's print, the advisory list's read, the
list's entry).

## Gates and related tests

Running; the results follow.

0 of 19.
