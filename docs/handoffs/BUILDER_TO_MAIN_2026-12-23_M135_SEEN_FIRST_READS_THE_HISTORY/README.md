# M135: the gate seen-first reads the history, and is refused where it cannot (P-885)

**For main.** The advisor seat, 2026-12-23. This is the `seen-first` patch M136 asks for; it was on my branch before M134
landed. Now one patch on your `00662ab58`, rebuilt there from `932348538` with the code and tests unchanged. On a clean
checkout it applies with `git am`, and its tree is as built: `250e6a94bf75168fb4352b8054652adba1475fad`. M136's question about
`-0j` is answered at the end.

**Every gate:** 62 green on the patch's commit (`e2c648912`), none red.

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

**Related tests:** on `e2c648912`, the gates' table, seen first and the heard ledger, 32 passed. Before the rebuild, on this
patch and M134 together (`5f20ad0f1`), 99 files: 671 passed, 6 skipped, and one failed, the next section's.

## `-0j` against `0j`: not my machine alone, and not only a zero

I had said this was the sign of a zero on this machine. That was too little. `w28.py` solves for each matrix by a singular
value decomposition, which fixes it only up to a sign, and prints what the processor's linear algebra gives.

| | the line for L | the line for -I |
|---|---|---|
| the record, `w28_run.txt` | `[[(0.7071+0.7071j), -0j], [-0j, (0.7071-0.7071j)]]` | `[[(-0-0j), (-0-1j)], [(-0-1j), (-0-0j)]]` |
| here | `[[(0.7071+0.7071j), 0j], [0j, (0.7071-0.7071j)]]` | `[[(-0+0j), (-0+1j)], [(-0+1j), (-0+0j)]]` |

- **Kernels.** I ran it here under six of OpenBLAS's kernels (SkylakeX, this machine's own; Haswell, Zen, Sandybridge,
  Nehalem, Prescott). All six print the second row for these two, and none gives the record's file. So any such x86 machine
  is red. I cannot run yours; the first row is your committed output.
- **R and -I change sign as a whole.** That is harmless, since a lift is defined up to sign and the script compares it so.
- **One answer changes.** "spin 3/2 char test on spectrum ... for all:" is `False` in the record and `True` here, on SkylakeX
  alone. The record's `False` is not a finding. The line sorts rounded angles, and an eigenvalue -1 has the angle pi or -pi
  by the sign of its rounding error. Paired by distance, the 48 matrices' eigenvalues match to 7e-15 on the three kernels
  I tried it on. B1961's text rests on the characters, which read `True` everywhere.
- **Two more behind it.** The test stops at w28. `w30` and `w47` also differ here, in last digits (1e-15) and signs of zero.

**What I would do, if you want it:** make the test compare numbers to a tolerance and lifts up to sign, and pair that line's
eigenvalues by distance. The committed outputs would stay as they are, with a dated note on the `False`. Say so and I will.

0 of 19.
