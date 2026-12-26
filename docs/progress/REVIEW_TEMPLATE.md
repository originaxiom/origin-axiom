# The review template (GOVERNANCE §15; instituted 2026-07-16)

*Every decadal review follows this template. The REQUIRED core is small by
design — a review that is too heavy to run is worse than a light one that
runs. Schema and governance changes are proposed as separate arcs, never
inside a review.*

## Before anything: the review is opened (2026-12-26; practised since Review 91, and not on this page until today)

A review is due from 20 landings after the last anchor. It is opened **by the 34th**: from then on the gate `review-opened` refuses a push while none is open.

1. **The held head.** One commit is chosen that all readers read; nothing that lands later is in their copy.
2. **The plants.** Main writes a list of faults into copies of that commit, and seals it. *The SHA-256 of the list stands on main in a landing before the one
   that enters the review, so that everybody can see that the list is older than the reports.*
3. **The opened block** in `docs/progress/REVIEWS.md`, with these two lines, which the gate reads:

   ```
   ## Review N (opened YYYY-MM-DD)
   - held head: `<commit>`
   - plants, SHA-256: `<64 hex>`
   ```
4. **The folders.** `python3 -B scripts/review/open_review.py` cuts them from the held head and plants them, all or none. It prints counts and never a plant.
5. **Three to five cold readers,** who have built none of what they read, each with a folder of its own. They are told that there are faults and not how many, and are
   given no example that resembles one. **The code is read by two who do not know of each other** (R101-9): at Review 101 the one saw what the other passed over.
6. **One more reader gets the argument whole** (R101-9): the page on which the work in hand rests, with every arc that it stands on, no plant and no hint, and one
   sentence: *break it.* At Review 101 this reader took the middle out of a page that three hostile readings and a strict count had let stand (B2098).
7. **What comes back** is checked by main at its source, each finding. The plants caught and missed are said in the entry; a plant that was missed says what the reading
   cannot see.

The entry, `## Review N (entered YYYY-MM-DD; B…)`, comes after that. It states the three lines of GOVERNANCE § 15 that `review-core` asks for, `fresh-clone:`,
`sample seed:` and `gate controls:`, and from Review 101 on the two of items 10 and 11 below.

## REQUIRED core (every review)

**Start here (Review 58, 2026-10-02).** Run `python3 scripts/review/review_tools.py --json <out>` first. It prints the
mechanical content of items 1, 1b, 2, 3, 4, 5 and 7 below — the loop with **the age of every carried item**, the
branch inventory matched on the leaf, the seals, the provenance sweep on added lines, the new error classes, the
window's unglossed vocabulary, the gates no test names, and **the arcs to be read in full, drawn by seed** (do not
choose them). Do not re-write these checks by hand: Review 57 and the first draft of Review 58 both produced wrong
findings that way. The tools do not judge; everything below still has to be read and decided.

1. **The loop (first, always).** Open the previous review's
   `### Action items` block. Every `- [ ]` item is either resolved (`[x]`,
   with the evidence pointer) or explicitly carried (`[>]`, restated in
   this review's own block with the same id). The `review-actions` gate
   fails the suite if a superseded block retains open items.
1b. **The branch inventory (B763 rule, 2026-07-22).** Run
   `git branch -r --no-merged` on the remote (there is one since 2026-10-21) and classify EVERY unmerged
   ref: stale (delete), frozen-record (must appear in B763's registry or
   gain an entry there), or live (process before this review closes). An
   unclassified unmerged branch is a review blocker.
   **Match on the branch LEAF, not on the full ref (R57-1b, 2026-09-14).**
   `git branch -r` prints `<remote>/<full/path/to/branch>`, while
   `HARVEST_LEDGER`'s keys are the **leaf** — deliberately, because the
   attribution rule forbids the vendor token some path prefixes carry, so
   the two registers **cannot** be equal by construction. Comparing full
   refs therefore reports registered branches as unregistered: it did, on
   **three** in Review 57, and all three findings were **withdrawn** the
   same day. Compare `ref.rsplit("/", 1)[-1]` against the ledger's keys.
2. **The declared modulus.** State what this review sampled and what it
   can and cannot certify (the window of merges, which arcs read in full
   vs skimmed, which locks re-run vs trusted-green). Silent truncation is
   forbidden (GOVERNANCE §15).
3. **Advancement.** What moved between LAW_MAP strength classes
   (THEOREM / LAW / MECHANISM / PLACEMENT / WALL) this window; what has
   been stuck in one class longest; whether any row's stated status
   exceeds its banked evidence.
4. **Error-class recurrence.** Check the window's disclosed errors against
   `docs/ERROR_LEDGER.md`: which known class recurred (cite instances);
   any NEW class gets a ledger entry. The question is always "what
   standing rule would have caught this," not "who slipped."
5. **The provenance spot-sweep.** Grep the window's public-facing files
   for external-verification pretense (the Review-18 phrase list +
   PROVENANCE.md §0); verify papers carry true status; verify new
   load-bearing inner terms are glossed in TERMINOLOGY.md.
6. **The §5.1 promotion sweep.** Candidates meeting the §5 bars, processed
   through the gates or explicitly deferred with the blocker named.
7. **Protocol integrity.** Spot-verify the window's sealed hashes against
   their banked lines; confirm hash-first order was honored; note any
   omission repaired (with the repair PR).
8. **The action items block** (parseable; this is what the loop closes
   next time):

   ```
   ### Action items (Review N)
   - [ ] RN-1: <item> (owner: <seat/owner>; source: <arc/PR>)
   - [>] RN-2: <carried item, restated> (carried from R(N-1)-4)
   ```

   **The ranked leads become action items (the owner's ruling of 2026-11-04 on P-659, M5).** Every direction-changing
   lead the review ranks for the owner is entered here as an action item with its first step, so the carry-age rule fires
   on it; a lead the review ranks but does not carry is declined in the same block with its reason.

9. **The documents (step 7 of the protocol in `docs/progress/REVIEWS.md`; added here 2026-12-25 by the author's ruling).** It stood in the
   protocol since 2026-08-09 and not in this list, and so it stopped.
   - **Every tenth review, 100 the first:** all documents are read, room by room, and the reading is entered in
     `docs/progress/DOCUMENT_READINGS.md`. *It belongs to the tenth review itself, and the gate asks for it at that review's own entry* (R102-7: here stood *at the next one's*). `python3 scripts/review/documents.py` prints the work list, `--form <n>` an empty reading.
     A reader does not read what it wrote.
   - **Every review from 101 on:** its entry names each declared debt of `doc-currency` that is older than two reviews.
   - The gate `documents-read` refuses the review's own entry without them.
   - **Two pages want a new block of this review before its landing:** `docs/LEAD_REGISTER.md` and `docs/PRICED_DOORS.md`. The gate `views-fresh` refuses
     the landing if either has not been touched since the last review's anchor (main, at Review 102).
10. **The slow lane** (WORKING_RULES, B1207; in this list since 2026-12-26, since it was named in Review 93 and before it in Review 56).
   `OA_SLOW=1 bash scripts/run_suite.sh`, quiescent, once for each review; its first full run took 4 h 45 min. The entry says
   `slow-lane: <passed>, <failed> @ <commit>`, or `slow-lane: OWED, last run <day>` where it could not be run. The gate `review-core` asks for the line.
11. **The looks** (`docs/LOOK_LEDGER.md`; in this list since 2026-12-26, since the first full count, of Review 70, was the last). The window's
   arcs that touched measured data, each with its row in the ledger, and the count since the last review:
   `looks: <n> new, <N> in all`. None is an answer: `looks: 0 new, <N> in all`. The gate `review-core` asks for the line.

## OPTIONAL enrichments (any subset; declare which ran)

- **Methodology delta** — a standing-rule proposal distilled from the
  window's error instances (files as a separate arc).
- **Governance delta** — an amendment proposal per §10 (separate arc).
- **Source-code health** — toolkit duplication, dead scripts, lock
  runtimes, environment drift vs REPRODUCIBILITY.md.
- **View regeneration** — LAW_MAP / status views rebuilt from metadata;
  hand-maintained docs reconciled against generated state.
- **Reader-path check** — walk one entry path (README → claim → lock) as
  a stranger; file the friction found.

## Banking

The review is one entry in `docs/progress/REVIEWS.md` (append-only), ends
with its action-items block, and adds `anchor-commit:` once the merge hash
exists (a follow-up one-line PR is the established pattern). The counter
(`scripts/gates/gates.py review-due`) reads the last anchor.
