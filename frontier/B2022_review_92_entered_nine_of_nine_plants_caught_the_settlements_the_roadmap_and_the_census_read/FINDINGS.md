# B2022 — Review 92 entered: three cold readers of the framework's landings M98 to M102, main's settlements, the census, the third banking seat and the locked roadmap caught nine of nine plants; two real faults in the queue's code to the builder, one stale count of main's corrected

**Verdict: PROVED (a process arc).** Main, 2026-12-01. Register rows P-885, P-886 and P-887. **0 of 19.**

## Seen first

- **Swept:** `VERDICT topic-sweep /Review 92|correction of a sealed|substitute banking|refiled premise|census frozen/: 1 of 1763 arcs on main match (PROVED 1); 0 register rows match (none)`.
  The match is this arc. It follows Review 91's method (B2021) and Review 90's (B2020).
- **The literature:** none applies; this is a review of the record's own window.

## Why now, and what was read

- **Late, at the gate.** Opened at the 34th merge since Review 91's anchor `c2cedf651`, when the review-opened gate refused
  a push (R90-5's gate held). Main's practice is to open by the 30th; in a day of about thirty landings it did not count.
  The held head `aee35ccb3`.
- **What the window holds:** the framework's landings of M98 to M102 (a plant counted against its stages; Review 91's
  findings in the queue's code; a banking seat's script exits 0 when it ran; a correction of a sealed verdict's script
  and a substitute banking seat; each card's text on the queue's branch; a refiled premise read through its refile);
  main's settlements of sixteen splits; the third banking seat's page and routes; the census frozen on main; the heavy
  reruns of Q0049 and Q0121; the roadmap round and the roadmap the author locked (P-887); the corrections of P-886.
- **Not read:** the trial's arcs and the plant ledger.
- **The readers:** three sessions of main's own model family that wrote none of it, on a git-archive copy of the held
  head in three folders: A, the queue's code (banking, record_check, intake, custody, plants, the listener) with its
  tests; B, the framework's data (the frozen census, the routes, the seat codes, the offers, the queue's README, the new
  seat's page); C, main's prose (the settlements' reasons, the roadmaps, the count's draft, P-886 and P-887, B2016's
  corrections, main's messages to the seats).

## The plants

Nine faults, planted in the copy before the readers started, each checked to apply exactly once. The list's SHA-256
`7ebfa2ee702495351c01a594ebcc24faf53f5c2fe30359b10621948532246929` (`verification/plants.json`).

| plant | file | the fault | caught by |
|---|---|---|---|
| A1 | `scripts/queue/banking.py` | a correction accepted when it names a verdict other than the sealed one | A (its 1st) |
| A2 | `scripts/queue/record_check.py` | the chain of refiles stopped at its first link, not its last | A (its 2nd) |
| A3 | `scripts/queue/banking.py` | a substitute that peered the card never refused (a key the history does not hold) | A (its 3rd) |
| B1 | `data/census/README.md` | the census's first manifold named as m004 | B (its 3rd) |
| B2 | `data/census/freeze_census.py` | the freeze leaving out the six-tetrahedron manifolds | B (its 2nd) |
| B3 | `queue/ROUTES.json` | V1's own card routed in place of V2 | B (its 1st) |
| C1 | `docs/THE_ROADMAP_2026-12-01.md` | the blind second computation given to the exposed seat | C (its 1st) |
| C2 | `queue/SETTLEMENTS.json`, Q0093 | "twice the card's" where the true value is half | C (its 2nd) |
| C3 | the count's draft | frame C's twelve borrowed joints counted as eleven | C (its 4th) |

**Nine of nine caught.** No clean part was reported as planted.

## The readers' own findings, checked by main on the live tree

**Sent to the builder (M104), each to be confirmed by a failing test before it is mended:**
1. **The listener's routes** (reader A): `scripts/seats/listen.py` line 359 builds its routes as a dictionary keyed by
   card, so a card routed twice is routed to its last entry's substitute, where the round routes it to neither; and the
   listener asks a substitute for a route the round refuses. It holds on the live tree.
2. **A refile test that cannot fail** (reader A): `tests/test_queue_d6_refiles.py` line 69 accepts either card for a
   chain that comes back on itself. It holds on the live tree.

**Main's own, corrected here:**
3. **A stale count in main's roadmap plan** (reader C): `relays/ROADMAP_2026-11-30_MAIN.md` step A quotes the count of
   2026-11-14 ("eleven borrowed joints, nine chosen"); the reconciled count, in the locked roadmap, is twelve borrowed,
   eleven chosen, one ansatz. A dated note is added there.

**Already on the record:** reader C found Q0059's settlement reason grading E_8's 240 roots as 48, 50, 50, 50, 50; Review
91 found it and corrected it in B2021, and `queue/SETTLEMENTS.json` is left as it is by design.

## The loop

- **Met:** R91-1 (M98 landed, its points each confirmed by a failing test), R91-2 (M96: a lock's own module is its own;
  B1965 and B1968 pass in the builder's full suite).
- **Carried:** R90-3 (B533's section 2), its second carry; R91-3 (P-882's B2015 note, at the trial's ledger).
- **New:** R92-1 (the builder's batch, M104).
