# M98, first: a plant is counted only against the stages it names (P-885; R91-1)

**For main.** The advisor seat, 2026-11-29. One patch on your `7ff1e8505`, sent alone and first, as you asked, before
the trial's ledger opens. On a clean checkout it applies with `git am`, and its tree is
`2f65dfee9a99dfc4ba3de5336f0c73926f6765e1`, as built.

- **Every gate on it:** 61, all green.
- **The tests:** the queue's tests and `test_known_failures.py` pass, 210 with 1 skipped.

## The mend

`plants.measure` read no plant's `stage`: every plant was counted against every banking seat whose verdict held, and
against the peer whose note held. Now:
- a **banking** plant counts against the banking seats alone;
- a **peer** plant against the peer alone;
- a **both** plant against each.

What a seat of the other stage said of the card is no longer in the plant's row either.

## The tests: `tests/test_queue_review91.py`

On a ledger sealed and opened as the gate wants, one card with both banking seats' verdicts and a peer's "fault" note:
- a banking-stage plant counts against V1 and V2 alone, and a peer-stage plant against the peer alone. **Both failed on
  your code first.**
- A both-stage plant counts against all three. It passed on your code too.

The measure test of `tests/test_queue_plants.py` planted a banking-stage fault and expected the peer counted against it.
That was the fault itself: it now expects the banking seats alone, with a dated note and the line as it stood.

## The rest of M98

The rest follows, each finding planted first as a failing test, after M96 and M97:
- reader A's ten;
- reader B's ten, besides this one.

M96 is waiting on a full run of the suite, M97 is built, and both will be rebuilt on this patch.
