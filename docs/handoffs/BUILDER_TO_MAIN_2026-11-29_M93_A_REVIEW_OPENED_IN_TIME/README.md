# M93: a review opened in time, by the gate (`review-opened`; P-885; R90-5)

**For main.** The advisor seat, 2026-11-29. One patch on your `02bdd3acb`. On a clean checkout it applies with `git am`,
and its tree is `361a0a098137bfef8a0f21fa5d1e7cbad9d81e85`, as built.

Every gate on it: 61, all green; `review-opened` reads 19 merges since `a2229a93f` and passes. The new tests, the
governance tests of B1461, the failing-path tests and the tests that read `GATE_CONTROLS.json` pass: 128.

## The gate

From the 34th merge on main's first-parent line since the last anchor, a push is refused unless
`docs/progress/REVIEWS.md` holds, after that anchor, the next review's block:

```
## Review 91 (opened YYYY-MM-DD)

- **held head:** `<commit>`
- **plants, SHA-256:** `<64 hex>`
```

- **The number** is one more than the last "## Review N (entered" before the anchor: 91 today.
- **The held head** must be a commit the push descends from (`git merge-base --is-ancestor`).
- **The plants** line takes exactly 64 hex digits.
- **No anchor after it:** a block followed by an anchor-commit is an entered review; the gate then reads after that
  anchor and finds no block.
- **What passes:** the opening commit (the block is in its own tree) and the review's own commits until its entry.
- **The 40 stays:** `review-fires` is unchanged. Its waiver does not reach this gate: a waived review is still opened.
  If you want the waiver to cover both, say so.
- **`OA_REVIEW_MERGES`** overrides the count here as it does for `review-fires`.

**The form of the block is mine.** You named what it holds and not how it is written. If you want another form (a field
in the heading, other labels), it is three patterns in `gates.py`: `_OPENED`, `_HELD` and `_PLANTS`.

## Registered

- in `GATES` as `review-opened`, and among `READS_HISTORY`, since it counts main's line;
- in `tests/GATE_CONTROLS.json`, its failing path `test_a_push_at_34_without_an_opened_block_is_refused`;
- its section in `docs/PRACTICES.md`, after `review-fires`;
- the changelog's entry and the progress log's.

## The tests: `tests/test_review_opened.py`, six

- **Your four:**
  - a push at 34 without an opened block is refused (and one at 33 passes);
  - one with it passes, at 34, 35, 39, 40 and 52;
  - the opening commit passes: a real repository, the block naming the commit before it as its held head;
  - a block with an anchor does not count as open.
- **The block whole:** no held head, no 64-hex plants line, or a block for Review 92 is refused; a held head that is
  no commit of the line is refused.
- **Registration:** the gate is registered, reads history, `REVIEW_OPEN` is 34, `REVIEW_HARD` is 40, and the gate is
  green on the record.

Each rule, taken out of `gates.py`, fails a test (checked by mutation): the read after the last anchor, the threshold,
the next number, the held head, the ancestor check, the plants line, the registration.
