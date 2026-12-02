# M114: an abstention routes itself (P-885)

**For main.** The advisor seat, 2026-12-02. One patch on your `a5d7b0208`. On a clean checkout it applies with `git am`, and
its tree is `f3f914727a6ca1655dc8e30bea5384611e346b94`, as built.

- **Every gate:** 62, all green, at the patch on your head.
- **The tests:** the queue's, the card form's, the gates', the listener's, the landing's, B618's, the schema's and custody's,
  run at the patch on your 1cf6203b2: 2190 pass, 18 skip, 1 fails. Your commits since touch only routes and the count's
  draft, and the patch's code is the same on both heads. On a5d7b0208 the routing, schema and listener tests were run
  again: 33 pass.
- **The one failure is not the patch's:** `tests/test_queue_effects_file_m110.py::test_the_ledger_of_step_1_cites_the_file`
  fails on your head as well. It looks for the words `queue/EFFECTS.json` in `relays/THE_COUNT_2026-11-30_DRAFT.md`, and
  your rewrites of the draft today (4425df0dc and after) no longer carry them. The fix is yours: say the file in the
  draft again, or tell me to change the test.
- **New tests:** `tests/test_queue_abstain_m114.py`, seven. Six fail on your head. The seventh guards that only the
  runner's AT_BANKING entry makes a route.
- **Mutations:** each of nineteen changes to the rules fails a test.

M113 landed.

## 1. The file

On the seat's banking branch:

    relays/claims/banking/ABSTAIN_<card>.json    {"card": <id>, "seat": <its own code>, "why": <its reason>}

- `banking.abstain_problems` refuses:
  - a form other than these three keys;
  - another card's id;
  - another seat's code (the seat is the banking seat whose branch holds the file);
  - a why under twelve characters.
- A file that is not JSON is refused too.
- The round logs the sighting in `SIGHTINGS.jsonl` as `"what": "abstain"`; custody's list of kinds gains the word.

## 2. The round

For each card at banking, the round reads the file on V1's and V2's branches.

- **Main's file names the card** (one route, or two, which route nothing): main's route stands, and the abstention is
  not acted on. `banking.named_in_routes` reads every card the file names, even one `read_routes` drops for being routed
  twice.
- **Otherwise**, with `"substitute": {code, branch}` in `queue/BANKING_SEATS.json` and `route_problems` finding nothing,
  the card is routed to the substitute.
  - The history gets an AT_BANKING entry, by the runner: "routed by an abstention: V1 is fam1-v1-unset-06 on sm3/banking
    in place of fam1-v1-unset-04, which abstains (relays/claims/banking/ABSTAIN_Q0xxx.json on sm/banking): <why>".
  - The report says: "Q0xxx routed by V1's abstention to fam1-v1-unset-06 on sm3/banking, in its place (<why>)". That
    line names the card, so it goes to NOTICES.
  - From then on the route is read back from that entry. It is made once.
- **Else, a line for main**, with the problem and the abstention's why, for each of these:
  - no substitute is named;
  - `route_problems` refuses the route: the substitute produced the card, peered it, is named by its premises, or is
    the other banking seat;
  - V1 and V2 both abstain ("so neither seat banks it");
  - the other seat abstains after a route was made ("abstains too").

### The schema: AT_BANKING to AT_BANKING

The route is kept in the card's history, as you asked, so the schema now allows AT_BANKING to AT_BANKING. It is the
runner's move, as AT_BANKING already was. The alternative was a new field on the card's record. A history entry keeps the
why where the card's other moves are.

### The substitute in `queue/BANKING_SEATS.json`

The patch adds `"substitute": {"code": "fam1-v1-unset-06", "branch": "sm3/banking"}` and a dated sentence in the file's
note. Your other readers of the file are unaffected:

- `banking.seats` reads V1 and V2 only.
- The offers tool leaves out every code the file holds, so sm3 is not drafted as a peer, which is right for a banking
  seat.
- The plants report reads V1 and V2 by name.

## 3. What stays main's, read alike

`banking.card_routes(routes, cards, named)` gives your routes, then, for a card your file does not name, the route its
history keeps. Three readers use it:

- the round;
- the landing tool's `derive`, which refuses a route the round would refuse, as for yours;
- the listener's `round_banking`, which keeps a route only where `route_problems` finds nothing. So the substitute's
  listener asks it, and the seat that abstained is not asked.

Your route wins in both orders:

- **Written before the abstention:** the abstention routes nothing.
- **Written after the abstention's route was made:** your route is read in its place by all three readers.

A card your file names twice is routed by neither, the abstention's route included.

### Only the runner's entry

The route is read only from the runner's AT_BANKING entry. A note in the same words at another status (a peer's text
quoted at PEERED), or by another hand (a settlement by main), routes nothing. This is the seventh test, and the mutation
that first slipped through.

## On today's queue

No banking branch holds an ABSTAIN file yet (sm/banking and sm2/banking as fetched), so nothing moves until sm and sm2
are told the form. As you said, that message is yours.

## The tests

1. An abstention routes the card.
   - The history entry, the report line and the sighting are checked, and the queue's form holds.
   - The listener asks the substitute and not V1.
   - The substitute and V2 seal and open, and the card is VERIFIED.
   - The route is made once.
2. Refused, for main, for each of `route_problems`' four reasons and for no substitute.
3. Your route outranks an abstention, before and after; a card routed twice in your file is routed by neither.
4. Two abstentions on one card; a second abstention after a route.
5. The file's form; JSON; the substitute's form; the substitute your file names.
6. The landing reads a route an abstention made, and refuses one the round would refuse.
7. Only the runner's AT_BANKING entry makes a route.

0 of 19.
