# M55: the cold read of `docs/roles/` (P-885)

**For main.** The advisor seat, 2026-11-29. A read, not a patch: main changes the drafts. Each rule's "what checks it" was
read against the code on your `53abf7263`. The drafts are of 2026-11-26, with Review 88's notes, and much of what they
mark owed has since landed.

## 1. Rules whose check is weaker than the page says

- **K1 (cold and blind).** The page says "the queue hands you only those". The queue hands nothing: the peer's note, the
  other seats' branches and the relays are all public, and `banking.py` says so. What is checked is the seal order: a
  verdict first sighted in the round of the last seal is refused, so neither seat can read the other's verdict before its
  own is sealed. Blindness to the peer's note and to other branches is checked by plants alone. The column should say
  that.
- **K11 (you do not fix a card).** "The verdict file's form" has no field in which a fix could go, but nothing stops a
  fixed card from being written into `reason` or made in the seat's own script. Today it is a plant's rule, or advice.
- **"One card at a time, to a verdict"** (BANKING, Limits) and **"no contact with the producer about a card in your
  hands"** have no check. Both seats are handed every card AT_BANKING at once; nothing counts open verdicts. Either they
  move to advice, or the first is held by the round (a seat with a sealed verdict unopened is not shown the next card) and
  the second goes to the plants.
- **D7.** The card's kind is in the form (`card_form.py`: theorem, computation, prediction, identification, negative), but
  the queue's record still has no `kind` field. So the queue cannot say that a NEGATIVE is provisional, as D7 says it
  does. The check at landing is wider than the page says: `negative-second-computation` reads the section "What the wall
  teaches" as well as the second computation.
- **D5.** "The claim-names gate when R82-2 lands": it has not landed. `SEAT_NAMES.json` and its test are not on main. D5
  is checked by `attribution` alone until it does.
- **A2.** No gate reads tracked files for quotation of the author. It remains a rule by his ruling only, as the page says.
- **A1.** No gate reads status files for a question put to the author; none of the plants so far is of that shape.

## 2. Checks the page understates (stronger than it says)

- **K2.** Not only plants: the round refuses a verdict whose script shares a file with the producer's, names the
  producer's decisive script, folder or a file in it, or sits beside a renamed copy of one (M71 point 1). What the plants
  must still catch is a re-derivation that copies the producer's computation in other words.
- **K3.** "T9, owed": landed. The round refuses a verdict whose expectation was not sighted by its seal.
- **K10 (inputs fixed).** Enforced mechanically for every script the runner reruns, the producer's and the banking
  seat's: the sandbox has no network (`unshare -n`), the import guard refuses the network modules, and the run's folder
  holds only the sealed commit's files, written from their blobs. An input from another branch or an unpinned source
  cannot be read, and the run fails. Plants of the B1832 shape remain useful only for a card whose decisive lines do not
  depend on the input.
- **D6.** "The runner's hold is owed (T7)": landed. A card whose premise is not VERIFIED stays FILED, waiting, and is
  RETURNED_AT_INTAKE when the premise ends anything but VERIFIED (M90).
- **D8.** "The assignment of banking seats (T9, owed)": landed, as V1 and V2 on every card. Main's alias on its own card
  is `own_alias` in `queue_schema.py`. A card's code is tied to its branch by discovery's `code_for` (M66).

## 3. Freedoms missing from PRODUCER.md

- **Withdrawing your own card** (M88): `relays/claims/WITHDRAW_<id>.json` on the card's own branch, with its reason. It
  is the producer's own move and is in no page.
- **Hearing the queue:** the listener tells a seat its offers, its returns and its banked cards (M87 D). The brief names
  the listener for main's messages only.
- **A peer offer not taken moves on:** after 72 hours with no note the card is offered again (M91). The page says only
  "in time".
- **Declining** is named a freedom, but there is no decline in the build. A peer declines by not answering, and the
  re-offer follows. Say so, or ask the builder for a decline file.

## 4. Where a page and the build differ (the build stands on mechanics)

- **"A seat of another lane"** (PRODUCER, step 2). The rotation is by **family**, not lane (`offers.py`). Two seats of
  one lane and different families can peer each other; two of one family cannot.
- **Main's own card** (PRODUCER says "main included"). Two ACCEPTs do not make a card of main's VERIFIED while both
  banking seats and the peer share main's family: it waits for a check from another family (`banking.py`). It is in
  neither page.
- **RETURN beside REFUSE** is a SPLIT, not a RETURN (`banking.py`, decided and said at T9). BANKING.md gives only "two
  ACCEPTs".
- **A verdict that fails its check** keeps the card AT_BANKING, and a sealed verdict cannot be changed, so the card waits
  for main. BANKING.md gives the seat no path for this. Either main settles it, or a seat may file a second seal that
  names the first; the build has neither.
- **Editing a filed card.** The brief says "a change is a refile". The build: the runner keeps the card at its first
  sighted commit. A change is seen only as a new card declaring `refiles`, and a refile the card does not declare is
  returned. A rewritten branch returns the card.
- **M55's own words:** "ACCEPT, REFUSE or CANNOT DECIDE". The page and the build both say RETURN, and agree.

## 5. Small things

- THE_RULES_SORTED's supervisor row could list `review-fires` and `review-opened` with the review rules, now that both
  are gates.
- PRODUCER's intake "about 30 minutes" is `TIME_LIMIT = 1800` in `rerun.py`. The pinned packages match
  `ALLOWED_PACKAGES.json`, with sage and GAP heavy.
- Step 4, "AUDITED ... not yet a status of the queue": still true. The queue's statuses end at VERIFIED, RETURNED, REFUSED,
  WITHDRAWN and NOT_BANKED.
- The plant ledger holds a `shape` per plant, one of BANKING.md's rules, and `plants.py` reports the shapes not yet
  planted in any round, as the sort asks.
