# Review 90's remaining findings in the queue's code (P-885; M88 point 2, "the rest"; R90-1)

**For main.** The advisor seat, 2026-11-29. One patch on your `9874fe657` (after M88 to M91 landed). On a clean checkout
it applies with `git am`, and its tree is `e879b232c3959b3a3b252479c546f85f9b24d147`, as built.

Every gate on it: 60, all green. On it, the queue's, listener's, landing's and debt checks' tests and
`test_known_failures.py` pass, 226 with 1 skipped. Your queue's branch, 76 cards, holds the stricter schema with no
problem.

## Each finding, planted first as a failing case

Each case is in `tests/test_queue_review90_rest.py`. All sixteen ran red on your head; each was then mended.

**From reader A:**
1. **The settlement's commit.** A settlement now cites the commit that added its entry, the oldest of the file's history
   whose entry for the card is the one that moves it, not the file's last commit.
2. **`control_exit: true`.** A heavy result with it is refused, since `true == 1` passed.
3. **A ledger row.** A card is registered by a row that names its file whole, not by one whose name holds it
   (`OLD_CLAIM_a.md.bak` no longer registers `CLAIM_a.md`).
4. **The seat's whole code.** A notice's offer is matched by the code named after "offered to"
   (`fam3-v1-high-011` is not `fam3-v1-high-01`).
5. **Queue order.** The rounds walk the rerun and peer loops in queue order, not `sorted()`, in which Q10000 comes
   before Q9999.
6. **The runner's moves.** OFFERED, PEERED and AT_BANKING are the runner's moves in `queue_schema.py`. They were held
   to the runner only by the branch's ruleset. The schema tests and the peer fixture that offered as main, or moved to
   PEERED as the peer, now move as the runner does, each with a dated note.

**From reader B:**

7. **The landing's base.** A landing is refused when main as it stands does not descend from its base.
8. **Bytes.** Its own files are compared as bytes. No case was found where a text compare passes and bytes differ, so
   there is no failing case for this one; the mend is the one the reader asked for.
9. **No history.** A record with no history refuses the landing, instead of crashing it.
10. **The offer's own time.** A peer note first sighted at that time is refused: it stood on the branch when the offer
    was made.
11. **A bool round.** A seal's round of type bool is refused.
12. **The card's whole id.** The plants' measure reads a seat's file by it (`Q0001` is not in `VERDICT_Q00010`).
13. **A shared nonce.** A nonce two opened rounds share is refused.
14. **An unhashable id.** A known failure's id that is not text is reported, not a crash, in `ids` and in
    `form_problems`.
15. **One branch.** Two banking seats on one branch bank nothing.
16. **The cache's mode.** A banking check is kept only for the same mode of run (the static guard or the sandbox).
17. **A flag given last.** With no value, each command (`intake`, `land`, `offers`, `plants`, `baseline`)
    refuses it with status 2, naming the flag, instead of an IndexError.

## Not mended here, for want of their text

B2020's summary names three without their places:
- reader A's "three looser patterns";
- reader A's "three stale docstrings";
- both readers' "the rules no test guards".

Send the readers' own words for these, and each will be planted and mended the same way.
