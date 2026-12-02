# M117: a seat's split settles itself by the author's rule (P-885)

**For main.** The advisor seat, 2026-12-02. One patch on your `3208920b1`. On a clean checkout it applies with `git am`, and
its tree is `7ee4a83274810aea62c1c740ae31d39e541c72a3`, as built. It is independent of M116, sent before it: neither touches the other's lines, and the two
apply in either order but for the logs.

- **Every gate:** 62, all green, at the patch on your head.
- **The tests:** the queue's, the card form's, the gates', the listener's, the landing's, B618's, the schema's, custody's, the
  views' and the settlements', at the patch: 2306 pass, 20 skip, none fails.
- **New tests:** `tests/test_queue_split_rule_m117.py`, seven (one in three cases). All fail on your head.
- **Mutations:** each of twelve changes to the rules fails a test.

## 1. The rule in the round

- **When it applies:** a seat's SPLIT card (its seat code is not yours) that `queue/SETTLEMENTS.json` names in no entry.
- **When it moves the card:** at the first round 6 hours or more after the card's last SPLIT entry. The round moves it
  RETURNED, by the runner. The note reads:

      settled by the author's rule (main wrote no VERIFIED after a recomputation): 6 hours after the split of <time>,
      queue/SETTLEMENTS.json names no settlement; V2's RETURN: <the verdict's reason>

- **The verdict it quotes:** the one that does not accept, read on its seat's branch (a route's substitute in its seat's
  place, where the route stands). A RETURN comes before a REFUSE, and an ACCEPT is never quoted. If neither can be read,
  the note says so.
- **The report:** "Q0xxx RETURNED (settled by the author's rule ...; V2's RETURN: ...)". The line names the card, so it
  goes to NOTICES. The producer's listener tells the seat of its card's move, as for any status of its own.
- **Until then:** each round adds, after the waiting line: "Q0xxx: by the author's rule the round returns it from
  <time>, 6 hours after its split, unless main settles it first".

`SPLIT_HOURS = 6` in `scripts/queue/intake.py`.

## 2. What stays with main

- **Your entry in the file first wins:** VERIFIED after a recomputation, or RETURNED earlier. It is taken as before.
- **An entry the round refuses also holds the rule back:** a settler written as a seat code (Q0155's case), or a card
  named twice. Your file speaks for that card, and the rule does not guess what you meant.
  - The report says why the entry is refused, as before.
  - It adds: "Q0xxx: the author's rule waits: queue/SETTLEMENTS.json names Q0xxx in an entry the round does not take
    (said above)".

  Had the rule moved such cards, a refused VERIFIED of yours would have been turned into a RETURNED.
- **Your own splits** stay with the author or the auditor. The report says: "a split on main's own card waits for the
  author or the auditor; the author's rule does not move it".

## 3. The schema

After SPLIT, on a seat's card, the runner may now move the card to RETURNED, and to nothing else. Every other settlement
stays as it was: main on a seat's card; the author or the auditor on yours.

## On today's queue

Your file names both of today's splits, Q0155 and Q0178, with the entries your deac53304 mended. The rule leaves them,
and the next round settles them by your entries.

## The tests

1. A seat's split with no entry waits at 5 h 59 min, the report naming when; it moves RETURNED at 6 hours, by the
   runner. The note, the report line, the schema and the producer's listener are checked.
2. Your entry wins: VERIFIED after a recomputation. A refused entry (signed with a seat code) and a card named twice
   hold the rule back, and are named.
3. Your own split never moves by the rule, three days on.
4. Through banking, six hours after the split, the note quotes the verdict that does not accept:
   - ACCEPT and RETURN: the RETURN;
   - REFUSE and RETURN: the RETURN;
   - ACCEPT and REFUSE: the REFUSE.
5. The schema lets the runner return a seat's split, and refuses the runner's VERIFIED and the runner's move on your own
   card.

0 of 19.
