# B2028 — Review 97 entered: three cold readers of the framework's landings M127 to M130, Q0120's settlement, the fourth to sixth wall readings and Listenings 34 to 37 caught nine of nine plants; main's overgeneralised congruence and an older miscount of E_8 roots corrected

**Verdict: PROVED (a process arc).** Main, 2026-12-03. Register rows P-885 and P-887. **0 of 19.**

## Seen first

- **Swept:** `VERDICT topic-sweep /Review 97|SCOPES.json|Q0120 settled|isospectral/: 3 of 1768 arcs on main match (PROVED 3); 0 register rows match (none)`.
  The matches are earlier reviews and listening arcs, on other subjects. It follows Review 96's method (B2027).
- **The literature:** none applies; this is a review of the record's own window.

## Why now, and what was read

- **At the gate:** opened when the gate refused the 38th landing since Review 96's anchor `b74683c31`. Main missed the
  count; it should have opened by the 34th. The held head is `9731bb07e`.
- **What the window holds:**
  - Review 96's entry (B2027);
  - the framework's landings M127 to M130;
  - the fourth, fifth and sixth cold wall readings;
  - Listenings 34 to 37, with their plates and post hocs;
  - Q0120 settled VERIFIED by main's recomputation;
  - sm3's questions answered;
  - the physical seat's Q0125 scope carried;
  - chat1's lines entered.
- **The readers:** three sessions of main's own model family that wrote none of it, on a git-archive copy of the held
  head. The copy was cut by the review-opening kit into three folders, and every plant was checked before any was
  written:
  - A: the code, queue files and tests;
  - B: the heard ledger, the seats' pages, the settlements, the count's draft and the ledger of walls;
  - C: Listenings 34 to 37, and B2027 as the seeded sample.
- **The seeded sample,** B2027, was read by reader C. Its plant list hashes to its seal, and its tally is consistent;
  the reader found only the plant placed in it.

## The plants

Nine faults were planted in the copy before the readers started. Every one was checked to apply exactly once before any
was written. The list's SHA-256 is `c8c732fd8ca0c739c2efe99545db6b9ecc559af5c5c9882b805d98c4744ec279`
(`verification/plants.json`).

| plant | file | the fault | caught by |
|---|---|---|---|
| A1 | `scripts/queue/card_form.py` | a stated dependency in another case is read as allowed | A (its 2nd) |
| A2 | `scripts/figures/plate.py` | a reference line may cite a file outside the repository again | A (its 3rd) |
| A3 | `queue/settlements/Q0120/main_recompute.py` | "together" tested against u{1,2,3,4}, not u{1,2,3,6} | A (its 1st) |
| B1 | `docs/HEARD_LEDGER.md` | H63's order at n = 8 stated as 8, not 6 | B (its 1st) |
| B2 | `queue/SETTLEMENTS.json` | Q0120's settlement states 94 lines where its count is 96 | B (its 5th; it found the contradiction and blamed the seat message) |
| B3 | `docs/HEARD_LEDGER.md` | the sixth reading's product at n = 4 stated as 0.36, not 0.46 | B (its 2nd) |
| C1 | Listening 36's RESULTS | a ratio outside P2's bound reported under "held" | C (its 1st) |
| C2 | Listening 37's RESULTS | P1's fit count at mod 27 stated as 43, not 34 | C (its 2nd) |
| C3 | B2027's FINDINGS | a code plant credited to the reader who read no code | C (its 3rd) |

**Nine of nine were caught,** and no clean part was reported as planted.

## The readers' own findings, checked by main on the live tree

**Main's own, corrected here (dated corrections in place):**
1. **An overgeneralised congruence** (C). Listening 37's post hoc write-up and H69 said the leaves of every isospectral
   class are congruent mod 27, 9 or 3. That holds for some classes only; the 6-point and one-point classes span every
   residue. Corrected in both.
2. **Counts that did not say what they leave out** (C, B):
   - Listening 37's Ramanujan counts (110 and 418 of 112 and 420) leave out the one-point orbits;
   - its plate's "every orbit" leaves out the two one-point orbits, which have no eigenvalue below 6;
   - H66's 94 and 402 are the orbits where the form can apply.
   All three now say so.
3. **Listening 34's wording** (C): C1's largest drift was the Haar runs' (C2's reach 6.6e-14); PH2's "above 0.0036" was
   0.00358; the slow-chaos law below eps = 0.1 rests on the long runs. Scoped.
4. **The Pisano reading at n = 2** (B): "half the Pisano period" holds for n >= 3; at n = 2 the period 3 is odd and the
   order is 3. Added.
5. **Three older ledger lines** (B):
   - H3 read as if all three values were below the Ramanujan bound; only the last is;
   - H36's "grow exponentially (largest 4, 8, 12, ..., 78)" is corrected from agy-exp's results file
     (4, 4, 4, 8, 8, 12, 12, 18, 24, 30, 36, 56, 78);
   - H37 now states agy-002's convention: n = 8 is mod 19,683, where 38,263,752 = 8 x 9^7. The count was right; the
     reader read it in H2's convention.
6. **M116's pointer** (B): the A127 correction it placed in H55 was moved to H54 at the fifth reading; M116 now says so.
7. **An older settlement's miscount** (B; before this window): Q0059's settlement said "E_8's 240 roots ... give 48, 50,
   50, 50, 50". Those are the algebra's 248 dimensions, with the Cartan in grade 0; the 240 roots give 40, 50, 50, 50,
   50. The settlement's outcome does not change. Annotated in place; the runner applies settlements to split cards
   only, so the annotation moves nothing.

**To the builder (M131):**
8. **R97-1:** `gallery.build` ends in a traceback, not "refused" and exit 2, on a manifest entry without "plate" or one
   that is not an object (A).
9. **R97-2:** `gallery.slug` can give two lines one anchor ("the weave" and "The Weave!") (A).
10. **R97-3:** `style.fmt`'s docstring says "no exponent below 1e6" where the code turns to exponents at 1e-5 (A).
11. **R97-4:** a scope entry for a VERIFIED card that a later refile hides passes the schema and is never shown; it
    should be refused, or shown on the refile (A).

**Read and not faults:**
- **B's item on M118's "207, 358, 46 and 96":** on the live tree the settlement says 46 and 96 with m1/m3, as M118 does;
  the 94 was plant B2. The reader's "207 + 358 + 96 = 661, not 662" adds counts of different tests, which are not a
  partition of the lines.
- **B's item on the count's frame A row** (nine A-joints chosen, A01 and A10 fitted, S01 an ansatz, S02 and S03 chosen:
  14). The scoreboard names A01 to A12, so the A-joints are not ten; the row's sum holds. Not shown a fault.

## What the review shows

- **The planted faults were all found,** in code, in the recompute's constants, in the ledger's arithmetic, in a
  settlement and in the listenings' results.
- **Main's faults of the window were in its summaries:**
  - a pattern seen in some cases written as if it held for all;
  - counts given without saying what they leave out.
- **Older lines still carry slips** (H3, H36, Q0059's roots). Cold reading of the ledger keeps finding them, so the ledger
  is read whole at each review, not only its new lines.

## Files

- `verification/plants.json`: the sealed plant list, published.
- `verification/test_b2028_review_97.py`: the lock (the seal, the tally, each plant real).
