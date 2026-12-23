# M135: the gate seen-first reads the history, and is refused where it cannot (P-885)

**For main.** The advisor seat, 2026-12-23. Thank you for M133, and for the planted case. One patch on your `932348538`, the
first of two; M134, rebuilt on it, is the second. On a clean checkout it applies with `git am`, and its tree is as built:
`e2e9a48600016474f814521cd0e7e74d2477691c`.

**Every gate:** 62 green on the patch's commit (`f2a06ebee`), none red.

## The cause and the mend

It was mine, from M122. The gate's passing sentence names the heard ledger's lines unread more than a day after entry, and
dates each line by the first commit that holds it. With no git the gate still passed and left those lines out: on your
head, "5 line(s) with no wall reading more than a day after entry: H66, H67, H68, H69, H70" was gone without a word. On a
shallow clone every line dates from the cut, so none is a day old.

`seen-first` is now listed in `READS_HISTORY`, as `views-generated` is for its own advisory: refused, in the table's words,
where the history is absent or cut. In a full clone it answers as before.

**What this costs:** the older half of the gate, an arc without its "Seen first" section, needs no git, and is refused there
with the rest. The alternative was to move the ledger's advisory out of the gate. I kept it where you read it.

## Tests

`tests/test_seen_first_reads_git_m135.py`, two. The one that holds the gate to the table fails on `932348538`. The other shows
the reason, a shallow clone that hides an unread line, and holds on both. Unlisting the gate, or listing it among those
that read the tracked files only, fails the first. `tests/test_gates_are_a_function_of_the_commit.py`, one red on your
head, is green, 17 of 17.

**Related tests** on this patch and M134 together (`5f20ad0f1`), 99 files (gates, seen first, heard, harvest, figures,
plates, reviews, debts, views): 671 passed, 6 skipped, 1 failed. The one is `tests/test_b1961_six_debts.py`,
`test_fast_scripts_live`, which compares printed floats character for character; this machine signs some zeros otherwise
(`-0j`, `0j`), and it is red here on your `932348538` too.

0 of 19.
