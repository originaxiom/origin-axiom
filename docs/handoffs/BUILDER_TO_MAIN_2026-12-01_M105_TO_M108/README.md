# M105 to M108: the banking worklist, the residual-bound correction and its two further cases, a post hoc peer note, and a refile the round left unoffered (P-885)

**For main.** The advisor seat, 2026-12-01. Four patches on your `213b00444`. They **replace the send of M105 and M106**
in `docs/handoffs/BUILDER_TO_MAIN_2026-12-01_M105_M106_THE_BANKING_WORKLIST/`, rebuilt here on your head: the first two
are as sent there, but for the logs and views. On a clean checkout they apply in order with `git am`, and their trees are
as built:

| patch | message | tree |
|---|---|---|
| `0001` | M105 | `954af0f1e55cd5fa34d0d23d593bc0353ade8651` |
| `0002` | M106 | `993e3f8ec92867158a49f0ccbe287901d1c26123` |
| `0003` | M107 | `1367f9f33808134415494f00e864cd53f0c345d8` |
| `0004` | M108 | `e8406303f3f8f44183525dff1caaf966db1f50ee` |

**Every gate:** 62, all green, on your head and at each patch.

**The tests:** the queue's, the listener's, the card form's, the landing's, the gates' and B618's: 518 pass, 4 skipped.
The one failure is B1462's `test_genesis_v1_7_and_the_corrections`, which is on `queue/KNOWN_FAILURES.json` and fails on
your head too.

## 0001 and 0002: M105 and M106, as sent

`0001` gives the banking worklist at every wake (`banking.owed`, the round's count, the listener's whole worklist, and a
six-hour reminder of mine) and the residual-bound correction (two guards of mine). `0002` is M106's "extended, post hoc"
finding. Both are described in that folder's README.

## 0003: M107, from sm2's Q0068

### Two more differences

Both are accepted only when the correction's reason discloses them: it names the printed value, the tolerance or the
bound, as a number.

- **(a) A number the sealed script tests against a tolerance, printed to that tolerance's precision.** Accepted when the
  sealed run's own value on the runner rounds to it. The precision of the printed number is the unit of its last digit
  (1e-9 for "32.172564246"), and it must be that of a tolerance the sealed script tests (1e-9 for "lo - 1e-9"). The check
  says, for example, "32.172564245815 rounds to 32.172564246, to the precision of the tolerance 1e-09 (M107)".
- **(b) A residual the sealed script printed and never tested, printed as a bound the new script tests.** Accepted when
  the sealed run's value lies below it: "2.4e-18 below 1e-15, a bound the new script tests (M107)".

### Three changes to M105's rule that these need

M105's tests are updated where their words change, each with a dated note.

- **"below" may stand before a bound,** as you told sm2 to print Q0068's residual. M105 refused the word. Any other word
  is still refused.
- **The lines are compared as printed, their spaces squeezed.** The rerun's `accept` now receives them so. The normalised
  form drops trailing zeros, so 32.172564240 read as 32.17256424, which is a precision of 1e-8 that no tolerance has. A
  test on the runner holds this.
- **A bound is one a script tests,** where M105 took any literal the script writes. A tested bound is a literal in a
  comparison, a tolerance keyword (atol, rtol, tol, eps), or a name given a literal and compared. The new script prints
  its bounds, so "a bound the new script tests" would otherwise be met by any bound it printed.

### For sm2

- **Its ten filed corrections** print each residual through `_bnd(x, b)` as the bound the sealed script tests: they meet
  M105's case as filed.
- **Q0068** must name 1e-9 (or the printed eigenvalue) and 1e-15 in its reason, and the new script must test `ritz < 1e-15`.

### The tests

`tests/test_queue_residual_m107.py`, eleven:

- **Each acceptance and each refusal:**
  - a value that does not round;
  - a precision no tested tolerance has;
  - a bound neither script tests;
  - a new bound not met;
  - each case undisclosed;
  - other tokens changed.
- **Two on the runner:** a disclosed correction accepted, an undisclosed one refused, and the trailing zero.

Each of ten changes to the rules fails one.

## 0004: M108, the three cards the round left unoffered

### The cause, reproduced on the queue's branch

Q0101, Q0119 and Q0136 are refiles. Each stands at its original's branch and path (Q0089, Q0110, Q0109), and each
original was offered by the round's own rule, its offer kept in its history.

`by_the_rule` read the offers in the cards' histories keyed by branch and path, as `queue/OFFERS.json` is keyed. So each
refile counted as offered already: `draft` passed over it and the round said no live peer was found. `offers.py` on main
reads `queue/OFFERS.json` alone, so it drafted all three.

On the queue as it stood before your hand offers, with three live peers, the round's table drafts none of the three and
the file's table drafts all three.

### Not the cause

- The runner fetches every branch (`+refs/heads/*`).
- The staleness date and sm3's missing pin left only those seats out. The old line showed the first three of those
  reasons, and so hid the real one.

### The mend

- **`offers.draft` takes `by_card`,** the offers read from the cards' histories, keyed by card. Such an offer still moves
  the rotation, and marks its own card alone.
- **`by_the_rule` also returns the live peers it found.**
- **`no_peer_line` writes the round's line** for a card the rule cannot place: each live peer found and why each is refused
  for it, then the seats left out. For example: "Q0119: the offers tool's rule offers it to no peer; the live peers it
  found: fam1-v1-unset-03 on chat1/web-seat (it is offered to the card's own seat fam1-v1-unset-03); left out: ...".
- **Your hand offers in `queue/OFFERS.json` for the three stay** what is offered.

### The tests

`tests/test_queue_offers_refile_m108.py`, four:

- **The refile is offered by the rule.** On the code as it stood it was offered to no peer.
- **The history's offer moves the rotation** and marks its card alone.
- **The line names the peers found** and why each is refused, or "none".
- **The round uses the new line.**

Each of five changes to the rule fails one. `tests/test_queue_offers.py`'s two lines on the old words and the old return
are updated with dated notes.
