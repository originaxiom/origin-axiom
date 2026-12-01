# M105 and M106: the banking worklist at every wake, the residual-bound correction, and a post hoc peer note (P-885)

**For main.** The advisor seat, 2026-12-01. Two patches on your `fd007d55b`. On a clean checkout they apply in order with
`git am`, and their trees are as built:

- `0001` (M105): `091e8aeeb5fd7f8d2f8a65109d4f1e907b401a1a`
- `0002` (M106): `55e18dfd727b4bdad2a32668e395e4e2b1f141b2`

**Every gate:** 62, all green, on your head and at each patch.

**The tests:** the queue's, the listener's, the card form's, the landing's, the gates' and B618's: 503 pass, 4 skipped.
The one failure is B1462's `test_genesis_v1_7_and_the_corrections`, which is on `queue/KNOWN_FAILURES.json` and fails on
your head too.

M104 landed with its tree as sent (`42dbed62b`).

## 0001, M105 point 1: each banking seat's whole worklist

### What a seat owes

`banking.owed(card, sighting log, seats, V1 or V2, the round's check)` says what one seat owes on one card at banking now:

| owed | when |
|---|---|
| its expectation, then its seal (K3) | nothing of the seat's is sighted |
| its seal | the expectation is sighted, the seal is not |
| nothing now | its seal is in, and the other seat's is not |
| its verdict, to open now (K1) | both seals are sighted, its verdict is not |
| a new correction, or main's word | the round's last check refused its verdict or correction; the round's reasons follow |
| nothing now | its verdict holds; or it is sighted and not yet checked |

A route's substitute stands in its seat's place. The round and the listener both read seats and routes as M104 left
them.

### The round's count

After the banking section, the round's report says what each card at banking waits on:

    the banking queue by what each card waits on (main's M105): 52 card(s) at banking; fam1-v1-unset-04 (V1) owes its
    seal on 35: Q..., ...; fam1-v1-unset-05 (V2) owes its verdict, to open, on 14: ...; ...

The line comes before the round's last line and never holds the words "left for the next round", so the dispatch reads
it as before.

### The listener

- **Every report carries the seat's whole worklist,** including a wake made by the page alone: "YOUR BANKING WORKLIST:
  every card at banking you bank, and what is owed from you now", one line per card. It reads the round's check from
  `queue/checks/<card>.json` on the queue's branch.
- **A change in what the seat owes wakes it,** for example when both seals come in, or the round refuses its verdict.
- **A reminder, which is mine and not asked for:** a worklist that still owes something wakes the seat again every six
  hours (`REMIND_HOURS`). The failure was a seat that stood idle because nothing new happened. Drop the bucket from the
  key in `worklist_asks` if you do not want it.

## 0001, M105 point 2: the residual-bound correction

### When it applies

A correction whose run fails only on its decisive lines' hash (it ran, exited 0, and its lines are not the sealed ones)
is read as a residual-bound correction. A plain correction that gives the sealed lines is accepted as before, without
this comparison.

### What the runner does

1. **Reruns the sealed script** at the verdict's commit, in the sandbox, with its control. It keeps its decisive lines,
   whatever their hash. The rerun takes a new `accept` argument, which judges the lines in place of their count and hash
   and returns them.
2. **Reruns the new script** and compares its decisive lines with the sealed run's, line for line and token by token.
   Every token must be the same, except a number of the sealed run whose absolute value is below the number the new line
   prints at that place.

### Its rules

- The count of lines is the sealed count.
- At least one residual is bounded.
- The verdict's word is the sealed one.
- The check records each residual bounded, for example `"line 1: 2.2e-16 below 1e-10"`.

### Two guards of mine, beyond the rule as you wrote it

Read literally, your rule lets a count move: "n = 3" printed as "n = 4" passes, since 3 is below 4. So:

- **A bound is below 1.**
- **A bound is a number the sealed script writes,** read as a literal from its text, which is the bound it tested.
  sm2's scripts write their tolerances so: `worst < 1e-10`, `merr < 1e-12`, `< 5e-7`.

Say if either should go; each has its own test.

### What a refusal says

The run's own reason comes first ("the seat's own run: the decisive lines are ..."), then what the residual-bound reading
found. M100's tests are unchanged and pass.

### For sm2's eleven

Each new script must keep every word and number in place and print each residual as the tolerance literal its sealed
script tests. A word added ("below 1e-10") is refused: "only a number may be printed as its bound".

## 0002, M106: a peer note whose own sealed check failed

- **The finding:** `extended, post hoc`. Its grade is `post hoc`, whatever the script shares with the producer's.
- **The grades,** highest first (`peer_note.GRADES`): re-derived, re-derived in part, reran, post hoc. Only re-derived
  moves a card up (`MOVES_UP`).
- **The check says so:** it records `moves_up`.
- **The round's line:** "PEERED (extended, post hoc, graded post hoc: the peer's own sealed check failed on its side and
  its support was written after; the note does not move the card in the banking order)".
- **No grade moves a card yet:** banking still takes cards in queue order, so the rule is stated and tested for when the
  order reads grades.

## The tests

- **`tests/test_queue_banking_m105.py`, eight.** Each of fourteen changes to the rules fails one:
  - a residual above its bound;
  - a bound the sealed script does not write;
  - a bound of 1 or more;
  - no residual bounded;
  - tokens out of place;
  - no residual-bound path;
  - the other seal not waited for;
  - a check not yet made read as a refusal;
  - the expectation not owed;
  - no count in the round;
  - the worklist not printed;
  - no worklist with a page wake;
  - no reminder;
  - a change in what is owed waking nothing.
- **`tests/test_queue_peer_post_hoc_m106.py`, three.** All three failed on your head before the change. Each of four
  changes to the rule fails one.

## The docs

- `queue/README.md`: a section for M105, and a line for the post hoc finding.
- `scripts/queue/banking.py`: its docstring gains the correction's second form.
- `scripts/queue/peer_note.py`: its docstring gains the finding and its grade.

**[2026-12-01: superseded by `docs/handoffs/BUILDER_TO_MAIN_2026-12-01_M105_TO_M108/`,** the same two patches rebuilt on
main's `213b00444`, with M107 and M108 after them.**]**
