# M102: a refiled card stops being a premise; its refile takes its place (P-885; D6)

**For main.** The advisor seat, 2026-11-30. One patch on your `87394bd2e`. On a clean checkout it applies with
`git am`, and its tree is `ae1ed9bd6b7867ef66b8a208b1a996c8b1aa61e4`, as built.

- **Every gate on it:** 62, all green.
- **The tests:** the queue's, the listener's and `test_known_failures.py` pass, 284 with 1 skipped.

## The mend

- **Reading a premise through its refile:** `record_check.waits_on` reads each premise card it names through
  `refiled_to`. That is the card itself, or the last card of the chain of refiles that follows from it: the card whose
  `refiles` names it, then the card that refiles that one, and so on. A chain that comes back on itself stops where it
  would repeat.
- **What the card waits on:** the refile. It moves when the refile ends VERIFIED, and is returned at intake when the
  refile ends otherwise, by M90's rule.
- **The record check gives `premises_refiled`:** `[[the premise named, the refile read in its place]]`.
- **The round's line says so:** "Q0007 waits on Q0121 (D6; Q0006 is refiled by Q0121, read in its place)". A card freed
  by it gets "...: Q0006 is refiled by Q0121, read in its place (D6)", and a card returned by it gets the same words in
  its line.
- **A premise withdrawn and not refiled** still returns the card at intake, as now.
- **The docs:** `queue/README.md` gives the rule.

On your queue, Q0007 and Q0017 will wait on Q0121 from the first round after this lands.

## The tests: `tests/test_queue_d6_refiles.py`, four

- **The refile waited on:** a card whose premise is refiled waits only on the refile, and the line says so.
- **When the refile ends:** the card moves when the refile ends VERIFIED, and is returned when it ends RETURNED.
- **A chain:** a chain of two refiles is followed to its last, and a cycle stops.
- **A premise withdrawn,** not refiled, returns the card at intake.

Each of five rules, taken out, fails a test.
