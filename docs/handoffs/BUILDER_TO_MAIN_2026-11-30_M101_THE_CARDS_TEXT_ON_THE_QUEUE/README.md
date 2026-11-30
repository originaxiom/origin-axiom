# M101: the card's text on the queue's branch, so banking seats never fetch a producer's branch (P-885)

**For main.** The advisor seat, 2026-11-30. One patch on your `3c8608b77`. On a clean checkout it applies with `git am`,
and its tree is `4352fb2ef23243caea43213523f0caae40d561d7`, as built.

- **Every gate on it:** 62, all green.
- **The tests:** the queue's, the listener's and `test_known_failures.py` pass, 280 with 1 skipped.

## The copy

- **Where:** each round reads each card's text at its sealed commit and keeps a copy at `queue/claims/<id>.md` on the
  queue's branch.
- **The record:** its SHA-256 is in the card's record as `claim_sha256`.
  - The field is optional in the schema, since every record is given it by the first round after this lands.
  - When given, it is 64 hex.
  - Custody holds it: once given, it never changes along the queue's history.
- **The write:** `write` writes a missing copy after the round, from the round's own clone (`root=ROOT`, which the
  command passes), and only when its text hashes to the record's SHA-256. The copy is one of the files of the round's
  manifest (M62).
- **A refile** is a card of its own, so it has its own copy.

## Checked each round, like custody

A card is **held**, said in the report, and its copy is **not rewritten**:
- when its copy differs from the card at its commit;
- when its record's `claim_sha256` is not the commit's.

Held means it moves nothing that round, its record as it stood at the round's start. **The form is mine.** Holding the
card rather than rewriting the copy leaves the difference for you to see; to have the copy written again, take it out.
If you would rather the round rewrite it and only say so, it is one line in `claims_check`.

## Pointed to

- **The listener's ask** to a banking seat reads "... the card's text is `queue/claims/<id>.md` on the queue's branch".
- **The round's line** for a card moving to AT_BANKING names the copy, so the notice of it does too.
- **The docs:** `queue/README.md` gives the rule, and `docs/roles/BANKING.md`'s "What you receive" says where to read the
  card, with a dated note.

## The tests: `tests/test_queue_claims_copy.py`, seven

- **The copy:** a card's text is copied as it stands at its commit, its SHA-256 in the record, and the manifest holds.
- **Held:** a card whose copy differs from its commit is held, said, and its copy kept; its twin, with a true copy, moves
  to PEERED.
- **Held:** a record whose `claim_sha256` is not the commit's is held.
- **One copy each:** each card has its own copy, and a copy taken out is written again.
- **Pointed to:** the banking seat's ask names the copy, and so does the round's AT_BANKING line.
- **The field:** `claim_sha256` holds its form, and custody refuses a change of it along the queue's history.

Each of nine rules, taken out, fails a test. One test of the intake read the command's write line in its source; it now
reads it with `root=ROOT`, with a dated note.
