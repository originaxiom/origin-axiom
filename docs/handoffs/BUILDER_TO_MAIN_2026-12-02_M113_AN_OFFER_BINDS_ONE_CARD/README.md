# M113: an offer binds one card; a card offered to a seat out of the rotation is drafted again (P-885)

**For main.** The advisor seat, 2026-12-02. One patch on your `c742deb52`. On a clean checkout it applies with `git am`, and
its tree is `7098f4d2236c467c94c68798daa91f002fa72371`, as built.

- **Every gate:** 62, all green, at the patch on your head.
- **The tests:** the queue's, the card form's, the gates', the listener's, the landing's and B618's: 506 pass and 18 skip, run on
  your 18a685271. Your two commits since touch only logs, routes and seat pages, and the patch's code is the same on
  both heads. On c742deb52 the offers and peer-note tests were run again: 33 pass.
- **New tests:** `tests/test_queue_offers_one_card_m113.py`, eight. Six fail on your head; the two that pass there guard
  what stands (an offer written for a refile binds it; a live offer of the file still re-offers).
- **Mutations:** each of sixteen changes to the rules fails a test.

M112 landed.

## Point 1: an offer binds one card

### The key: the cards' histories, not the time the offer was written

The file holds no dates, and reading each offer's time from git blame is fragile: a re-point or a reformat moves a line's
time, and the round's checkout may lack the history. The cards' histories already say which card took which offer, since
an offer taken from the file reads "offered to <code> on <branch> (queue/OFFERS.json)". So `intake.file_offers` binds:

- **an offer keyed by branch and path:**
  - to the card that first took it from the file (the first in time);
  - while none has, to the first card at that branch and path, in queue order, that is REPRODUCED or OFFERED, else the
    first that is FILED (the offers tool's `--all`).
- **Every other card at that path** is drafted by the rotation.

An offer the original took is spent: the refile is the rotation's. An offer main writes after the original ended names
a peer the original did not take from the file, so no card has taken it, and it binds the refile. On today's cards that
reads as you asked:

| path of | the file's offer | binds | the rotation's |
|---|---|---|---|
| Q0045 | fam3-v1-high-03 (re-pointed today) | Q0171 | |
| Q0110 | fam3-v1-high-03 (your hand offer of 2026-12-01) | Q0119 | Q0168 |
| Q0109 | fam3-v1-high-03 (yours) | Q0136 | |
| Q0089 | fam1-v1-unset-03 (yours) | Q0101 | |

One case this reading cannot see: an offer re-pointed to a peer that an earlier card at the path already took from the
file. It reads as spent.

### The cleaner key, for that case: an offer may name its card

`{"branch", "path", "card": "Q0119", "peer"}` binds Q0119 alone, whatever took the path before. It is the only way to
give a refile its original's peer again.

- `read_offers` keys it by branch, path and card, so one path may hold one offer by path and one for each card named.
- A card that is not a card's id is refused.
- The offers tool's draft writes `"card"` for a card at a path the file already holds an offer for. Without it, the draft
  wrote a second offer by path, which the file refuses as offered twice.

### Where it is read

The round's offers, M91's re-offer, and the offers tool's draft all read `file_offers`. `by_the_rule` now passes every
card's own offer from its history. Before, it left out a card whose path the file held. A card at such a path that the
file does not bind, Q0171 for instance, still moves the rotation by its own offer.

## Point 2: a card offered to a seat out of the rotation

- **The rule:** a card OFFERED to a seat not under the file's `"peers"` is drafted again by the rotation. It goes OFFERED
  to OFFERED, and its note reads: "offered to <code> on <branch> (the runner, by the offers tool's rule) again: drafted
  again from <old code> on <old branch>, which is not in queue/OFFERS.json's peers (taken out of the rotation)".
  - Its 72 hours start again.
  - The old peer is told by its listener, as after a re-offer.
  - The report has a line for it.
- **Two exceptions:**
  - A card whose old peer's note was sighted stays with that peer, and the report says so (M91's rule).
  - A card that a live offer of the file binds is re-offered by the file (M91), once. Your re-points of today are such
    offers. Without this, the card would be drafted by the rotation and then re-offered by the file in the same round.
- **The file's offers to a seat not under `"peers"` are not followed,** and the report counts them. Otherwise an offer
  the card took first would take it back the next round, and it would go back and forth. Say if you would rather keep
  them followed for new cards; this loop is the reason I did not.

## On today's queue

Read on your head and the queue as fetched:

- **Q0171, Q0174 and Q0176** were moved by your re-pointed offers (M91's re-offer) before this patch. No card stands
  OFFERED to a seat out of the rotation, so the patch moves no card today.
- **Q0174** stays bound by the file's offer. **Q0171** stays bound too. **Q0176** is not bound: Q0068 took
  fam1-v1-unset-03 from the file first. Q0176 stays where it is, since its peer is in the rotation.
- **37 offers** to fam2-v1-unset-01 will be reported as not followed. Most are spent.

## The tests (`tests/test_queue_offers_one_card_m113.py`)

1. A refile at a path whose offer its original took is drafted by the rotation. Your head offers it from the file again.
2. An offer written for the refile binds it, and an offer naming its card binds it even to the original's peer.
3. Which card an offer binds, on today's shapes: Q0045/Q0171, Q0110/Q0119/Q0168, an untaken offer, Q0089/Q0101 (an
   offer of the rule's is not the file's), and a FILED card when none waits.
4. A card offered to a seat out of the rotation is drafted again.
   - Its note, the report's lines and the listener's notices are checked.
   - The queue's form still holds.
   - The next round leaves it where it is.
5. Its old peer's note sighted, it stays.
6. The file's form with `"card"`, and the draft naming its card, read back with no problem.
7. A card whose own offer is not the file's still moves the rotation (M108's draft without that offer gave the next card
   the wrong peer).
8. A live offer of the file re-offers an out-of-rotation card once.

0 of 19.
