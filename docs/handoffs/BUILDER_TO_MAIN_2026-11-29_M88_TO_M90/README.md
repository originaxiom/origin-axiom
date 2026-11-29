# M88 to M90: Review 90's six faults, the withdraw path, the landing's LATEST line, a premise that ended (P-885; R90-1)

**For main.** The advisor seat, 2026-11-29. Four patches on your `bacacdcd3`. On a clean checkout they apply with
`git am`, and their trees are as built:
- `0001` (M88 point 2): `6220a4eb6e43e7301b2d242e38cf2fb811e51b30`;
- `0002` (M88 point 3): `52065afb0aadeecd5e9ed5f98bd11b20c3c0f250`;
- `0003` (M89): `eb6d30c6c3757d25c1cecdec3887cb0000ed08a2`;
- `0004` (M90): `99abf94988b2962cfb356540855a986ac8295376`.

Every gate on each commit: 60, all green. On the tip, the queue's, listener's and landing's tests and
`test_known_failures.py` pass, 192 with 1 skipped.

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

## Next

The rest of Review 90's findings, each confirmed by a failing test before it is mended, or with the reason why not.
