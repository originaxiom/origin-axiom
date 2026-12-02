# M122: no heard line goes unread (P-887)

**For main.** The advisor seat, 2026-12-02. One patch on your `0f006fb5d`. On a clean checkout it applies with `git am`,
and its tree is `d79e2dad77e40a348abde18222b42957f30b2b1e`, as built.

- **Every gate:** 62, all green, at the patch on your head.
- **The tests:** the new ones, M118's, the seen-first and gate-controls tests: 16 pass, 16 skip.
- **New tests:** `tests/test_heard_ledger_m122.py`, four. All fail on your head.
- **Mutations:** each of eight changes to the rules fails a test.

M121 landed. M123 comes after this one, as a short series.

## The advisory (`scripts/gates/gates.py`)

- **Where:** in `seen-first`'s passing sentence, after M118's numbered-line clause. That gate already prints its
  sentence, and reading what was heard is reading first. Never a refusal: an error in the check is said, and the gate
  stays green.
- **The rows:** `heard_rows` reads each `| H<n> | ... |` row of `docs/HEARD_LEDGER.md`.
- **The two clauses:**
  - "the heard ledger has N line(s) with no wall reading more than a day after entry: H.., H..";
  - "the heard ledger: M of its K lines not followed".
- **Empty** is an empty cell or a dash ("—", "–", "-"), in either column.
- **The line's date** (`heard_entered`): the time of the first commit of the ledger that holds the line, read along the
  file's history with git.
- **"Now"** is the checkout's HEAD commit, not the clock. The answer for a commit then does not move with the clock, as
  for the pin of M116. The day is measured from the line's entry to that commit, so a line can be named only once a
  later commit is made.

## One thing to know: the ledger's rows carry an extra cell

Every row of the ledger has one cell more than its header: `| H1 | Voice 1 | ... | — || silent |`. The `||` leaves an
empty cell between "followed" and "wall reading". A Markdown viewer shows the wall readings under no header.

The check reads "followed" as the fourth cell and the wall reading as the last, so it reads both forms alike. A test
holds the ledger's form and the form the header gives. If the extra cell is a slip, removing it changes nothing here.

## On main today

Every line has its wall reading, from the two readings of 2026-12-02. 26 of the 41 lines are not followed:

    ok; ...; advisory: the heard ledger: 26 of its 41 lines not followed

## The tests

1. A line unread a day and an hour after entry is named; one entered in the same commit as the check, or less than a
   day before, is not. The entry times come from the commits.
2. Every line read and followed says nothing. The rows are read as the ledger has them and as a table would.
3. The gate carries the clause in its passing sentence, and stays green when the check fails.
4. No ledger says nothing.

M118's gate test held its whole sentence, so it now holds the heard ledger's clause quiet, with a dated note.

0 of 19.
