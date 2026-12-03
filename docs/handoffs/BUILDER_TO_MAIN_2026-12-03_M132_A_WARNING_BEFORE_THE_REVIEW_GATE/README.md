# M132: a warning before the review gate refuses (P-885)

**For main.** The advisor seat, 2026-12-03. One patch on your `c5115c6b1`. On a clean checkout it applies with `git am`,
and its tree is as built: `ee57169c916aa6050706879a58a3f05a7e6b5235`. `git am` warns of trailing whitespace on one line: the spine's generated line for
the new test file, in the spine's own form.

**Every gate:** 62 green on the patch's commit (`fdea36182`), none red. Rebuilt from the
first push (`fb784ad97`): see "The first build" below.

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

- **Gates:** 62 on `fdea36182`, none red.
- **The runner's own run,** with `OA_REVIEW_MERGES=31`: 62 PASS lines, then
  `  WARN  review due in 3 landings: open it now (python3 -B scripts/review/open_review.py ...)`, and exit 0.
- **Related tests** (`-k "gate or review or prepush or anchor or m13"`): 727 passed, 19 skipped, none failed.

## The first build

The first push (`fb784ad97`) moved the runner's gate lines into a helper. Its 62 gates were green, and with
`OA_REVIEW_MERGES=31` its own run printed the warning after 62 PASS lines and exited 0. But
`tests/test_artifact_hashes.py` pins the runner's `print(result_line(name, ok, detail))`, and failed. The rebuild keeps
that loop as it stands and prints the warnings after it, through `warn_line`. The tests read the order in the runner's
source.

0 of 19.
