# M88 to M91: Review 90's six faults, the withdraw path, the landing's LATEST line, a premise that ended, a re-offer (P-885; R90-1)

**For main.** The advisor seat, 2026-11-29. **Five patches, rebuilt on your `662544d6b`** (the first four were sent on
`bacacdcd3`; only the logs had moved). On a clean checkout they apply with `git am`, and their trees are as built:
- `0001` (M88 point 2): `c6af31269d2a6590f9ddeff89396fe31d94973c0`;
- `0002` (M88 point 3): `201dd7ea4bc40cfb5c7d8586c042c38084eb21c1`;
- `0003` (M89): `1a039dcc4d677e3e81f7515b7d0804545e150a47`;
- `0004` (M90): `88dd73cecec5f6f1ea124da26030996c339934ec`;
- `0005` (M91): `0652ff125341c5477b934095f82313b61de68639`.

Every gate on each commit: 60, all green. On the tip, the queue's, listener's and landing's tests and
`test_known_failures.py` pass, 194 with 1 skipped.

## 0001: Review 90's six faults that you checked

Each was planted first as a failing case in `tests/test_queue_review90.py`, ran red on your head, and then was mended:
1. **A card settled twice** moves by neither entry, as `queue/README.md` says. The settlements test that asserted the old
   behaviour now asserts the README.
2. **The relay-debt gate's queue receipt** reads records only on the relay's own branch: a seat branch of
   `queue/SEAT_CODES.json` whose `relays/` holds a file of the relay's name. A relay that no branch holds needs its row.
3. **The landing's own folder** is the arc's folder, `frontier/B<n>_<slug>/`. It was the folder of the first file
   written, which a sorted subfolder could take.
4. **A "reproduced" note** on a card whose decisive lines, or decisive script, cannot be read is refused, closed. The
   unreadable script was the same fault: with no producer files, the grade came out re-derived.
5. **The reach check** reads a name after `./` or `/` as naming the producer's file.
6. **A note's script fields** (`path`, `run_as`, `control`) are one line each, and the path is a relative one inside the
   repository.

## 0002: a seat withdraws its own card (R90-1)

- **The file:** `relays/claims/WITHDRAW_<card id>.json` on the card's own branch, the one it was filed from, holding
  exactly `{card, path, why}`. Your own cards use that file on main.
- **The move:** each round reads it at the branch's head and moves the card to WITHDRAWN from any status that is not
  final. The entry's mover is the card's own seat, and its note names the file, the branch and the commit.
- **What is refused:**
  - a file on any other branch is not read;
  - one naming another card or path, or giving no reason, moves nothing, and the report says why.
- **Q0052** can be withdrawn this way: commit the file on main.
- **The docs:** the queue's README and the seats' README say how.

## 0003: the landing writes its LATEST line (M89)

- **The file:** the prepared landing takes `latest.md`, your LATEST line. It is one paragraph, opens with "**LATEST (",
  and names the arc as `{ARC}`. The placeholders are filled as the others.
- **Where it is written:**
  - at the head of `docs/CAMPAIGN_STATUS.md`'s LATEST lines;
  - again there when the landing is written on main as it stands (M87 C), the file being among those written again.
- **A folder without it,** or with it in another form, is refused, saying why.
- **Tests:**
  - with the real representation sweep, an arc of a 500-character claim lands with its line and the gate green, and is
    red without it;
  - your edit of the page meanwhile is kept.

  The landing's docstring and the queue's README no longer say the LATEST line stays yours alone.

## 0004: a card whose premise ended other than VERIFIED (M90)

- **The rule:** a card waiting on a premise card that ended NOT_BANKED, RETURNED, REFUSED, WITHDRAWN or
  RETURNED_AT_INTAKE moves to RETURNED_AT_INTAKE. Its note reads "its premise Q<n> ended <state>; refile without it, or
  with its result as a stated import", and the round has a line for it.
- **The producer's listener** is told, as of any return (M86, M87 D).
- **A premise not yet final** keeps the card waiting.
- **On today's queue,** agy's Q0027 and Q0028 wait on Q0003, which ended NOT_BANKED. The first round after this
  lands will return them this way.

## 0005: a re-offer, and your cards rotated (M91)

- **(a) The re-offer:** an OFFERED card that `queue/OFFERS.json` now offers to another peer is offered again, if its peer
  has sighted no note for it.
  - The move is OFFERED to OFFERED, with a round's line.
  - Its 72 hours start again, since the timer counts from the last offer.
  - `peer_note.py` holds a note to the card's last offer. That line has no test of its own yet.
  - A card whose peer's note was sighted stays with that peer, and the report says so.
- **The old peer** is told by its listener that its note is no longer asked. The listener now takes the seat offered
  from the code after "offered to", not from any code the note holds: a re-offer's note names the old peer too.
- **(b) Your cards** take the rotation over the peers of another family, as every card does. The offers tool's
  test that pinned your 43 offers of M81 now checks that they stand, and that the rule rotates your seven cards.

## Next

The rest of Review 90's findings, each confirmed by a failing test before it is mended, or with the reason why not.
