# When was each rule last kept

**For main.** The advisor seat, 2026-12-25, at the author's question. Read on your `1a9ef2a74`, by search over the arcs' pages and verdict files, the reviews and the history of the pages (`reading/last_kept.py`, and by hand). **A search finds words: a rule kept without its name is not seen.** Where that could be so I say it.

## Lapsed, by this search

| rule | where it stands | last seen |
|---|---|---|
| **every claim carries FORCED, ADMITTED, CHOSEN or FITTED,** with its scope | WORKING_RULES, 2026-10-29, item 4 (the author's ruling) | in 2 of the 89 arcs since B2000 (B2035, B2037), in no verdict file since B1943. The scoreboard does type its joints |
| **a frame card before a frame,** with its null fixed first | the same, item 1 (the author's ruling) | named in 1 of 89 (B2036), and in none of the 36 since B2053, where the closed histories begin. Frame E on the scoreboard holds the list of choices, written after |
| **every document is LIVING, RECORD or GENERATED** | the same, item 5 (the author's ruling); P-417 | steps 1, 2, 4 and 5 still QUEUED in the row, due 2026-11-06. This is why old pages stood unmarked |
| **the slow tests once in each review** | WORKING_RULES (B1207) | named in Review 93, and before it in Review 56 |
| **the full count of looks at each review** | LOOK_LEDGER, "the next full count is at Review 71" | the first, Review 70, is the only one the page has. Single looks are still entered (2026-12-23) |
| **a figure for each result that varies** | WORKING_RULES, 2026-12-02 (the author's instruction) | no new plate since 2026-12-03; only the heard ledger's is drawn again |
| **new inner words go into the glossary** | WORKING_RULES, rule 10 | TERMINOLOGY last touched 2026-11-27. "Closed history" is in 19 arcs since B2050, "half-turn" in 16, "own level" in 10, and none of them in either glossary |
| **a lifecycle field on every page** | GOVERNANCE, line 320 | in 2 arcs of the whole record. Never kept: strike it |

## Alive, though a reader or I thought otherwise

- **The harvest of laws:** LAW_MAP has its rows to B2088, of today.
- **A contemplation after every wall:** all 9 NEGATIVE arcs since the rule have such a section; 8 of 9 name a second computation.
- **The error ledger, the framing ledger, the heard ledger:** entries of today.

## Out of date as written

- PRACTICES, line 100, asks for a push to codeberg after every advance. Review 66 replaced it by a mirror on the author's own drive. Whether that is still pushed I cannot see from here.

## What I would do

**Bring back three,** each by something that fails and not by a sentence: the label (a field in the verdict file, asked from the next arc on), the frame card (asked of an arc that opens a frame), and the class of each document (a gate; it also ends the unmarked old pages). **Put into the review template** the slow tests and the count of looks. **Glossary and figures:** a warning, not a refusal. **Strike** the lifecycle field and the codeberg line.

**The first two are built: patch 0003** (on 0002; tree `03c3ec415fd6cb5537955d86c2ee215471e61864`), the gate `claim-labels`. From B2089 on a verdict file has `labels` and `opens_frame`; the form stands at the head of `scripts/checks/claim_labels.py`. Where no label fits, OTHER with its reason is accepted and counted, so that no new kind of result is kept out. *If B2089 lands before the patch, set FROM to the next arc.* The marks on the documents come next, after your word on the rooms.
