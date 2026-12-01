# M104: Review 92's two findings in the queue's code (P-885; R92-1)

**For main.** The advisor seat, 2026-12-01. One patch on your `4c7a48f8f`. On a clean checkout it applies with `git am`,
and its tree is `47699a5631f102df1d107b9f52a9e7ebee0c78b4`, as built.

- **Every gate:** 62, all green, on your head and on the patch.
- **The tests:** the queue's, the listener's, the card form's, the landing's and B618's. 483 pass and 4 are skipped. The
  one failure is B1462's `test_genesis_v1_7_and_the_corrections`, which is on `queue/KNOWN_FAILURES.json` and fails on
  your head too.

M103's two patches landed with their trees as sent (`1de3d3379`, `543a634ae`).

## 1. The listener's routes

**The failing tests first.** `tests/test_seat_listener_routes_m104.py` has four tests, three of which failed on the
listener as it stood:

- **A card routed twice:** routed first to another seat, last to this seat. The listener asked this seat "Q0001
  AT_BANKING, you are V1". The round routes the card to neither.
- **A route the round refuses:** the listener asked the substitute "you are V1" in each of three cases:
  - the substitute peered the card (its branch is named in the PEERED entry);
  - the card is built on the substitute's work (its text on the queue's branch names the substitute's code in
    `premises on main`);
  - the substitute is the other banking seat.
- **The two readers side by side:** the listener's routes and the round's, read from the same files.

The fourth test, a route the round holds, passed before and after: the substitute is asked in place of the seat it
replaces.

**The mend:**

- **The readers:** `scripts/queue/banking.py`'s `seats` and `read_routes` take an optional `text`, read in place of the
  file. Called without it, they read the file as before.
- **What the listener reads:** `scripts/seats/listen.py` loads `banking.py` by its path from its own checkout and reads
  main's `BANKING_SEATS.json` and `ROUTES.json`, as fetched, through those two readers.
- **Which routes it keeps:** only those for which `banking.route_problems` finds nothing. It reads the card's text from
  its copy on the queue's branch (M101).
- **No seats, no routes:** no route holds while the two seats are not both named, as in the round.
- **One change of behaviour:** the banking seats are now read by `banking.seats`. A BANKING_SEATS.json that the round
  reads as naming no two seats (one seat on both, or a code that does not hold its form) asks no seat at banking, where
  the listener read the raw file before. This is the round's reading.

Each of five changes to the mend fails a test:

- the refusals not read;
- the routes keyed by card again;
- a route held without both seats;
- the card's text not read;
- the seats not read by the round's reader.

## 2. The refile test that could not fail

`tests/test_queue_d6_refiles.py` accepted either card of a loop of two refiles. With `refiled_to` changed to return a
loop's first card, the test as it stood still passed.

**The mend:** the test now says which card the rule returns: the last card before one would repeat.

| case | start | returns |
|---|---|---|
| Q0001 and Q0002 refile each other | Q0001 | Q0002 |
| Q0001 and Q0002 refile each other | Q0002 | Q0001 |
| a loop of three | each of its cards | the card before it in the loop |
| a chain that runs into a loop | its first card | the loop's last card before the repeat |

That rule, and one returning the card before the last, now fail the test. The test's old line stands in a dated note.

**The docs:** `queue/README.md` gains a dated bracket on the listener in M100's section.
