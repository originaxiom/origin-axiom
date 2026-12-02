# B2027 — Review 96 entered: three cold readers of the framework's landings M120 to M126, the heard ledger, the figures and Listening 33 caught nine of nine plants; main's captions that misread their data, overstated lines and a repeated answer corrected

**Verdict: PROVED (a process arc).** Main, 2026-12-03. Register rows P-885 and P-887. **0 of 19.**

## Seen first

- **Swept:** `VERDICT topic-sweep /Review 96|named_in_record|HEARD_DAY|fourth wall reading/: 0 of 1767 arcs on main match (none); 0 register rows match (none)`.
  It follows Review 95's method (B2026).
- **The literature:** none applies; this is a review of the record's own window.

## Why now, and what was read

- **At the gate:** opened when the gate refused the 34th landing since Review 95's anchor `ad85611a8`. Main should have
  opened it some landings earlier. The held head is `b74683c31`.
- **What the window holds:**
  - Review 95's entry (B2026);
  - the framework's landings M120 to M126: the pinned view, the schema's six hours, the count's edits, the heard
    ledger's advisory, the figures module, the gallery page, B844's mended test, and named plates that keep the
    manifest;
  - the heard ledger with its first three cold wall readings;
  - Listening 33 and its plates;
  - sm3's lane registered;
  - the figures rule in WORKING_RULES;
  - main's messages to the seats.
- **The readers:** three sessions of main's own model family that wrote none of it, on a git-archive copy of the held
  head. The copy was built by the review-opening kit (M119) in three folders, and every plant was checked before any was
  written:
  - A, the code and tests changed in the window;
  - B, the heard ledger, WORKING_RULES, the seats' pages, the count's draft and the ledger of walls;
  - C, the figures, B2025, and B2026 as the seeded sample.
- **The seeded sample,** B2026, was read by reader C. Its plant list hashes to its test's seal, and its tally matches.

## The plants

Nine faults were planted in the copy before the readers started. Every one was checked to apply exactly once before any
was written. The list's SHA-256 is `637a728a65a06cef16864de8fdc2ff97f2e041be34d54b68d80bd5a3d4fcda9f`
(`verification/plants.json`).

| plant | file | the fault | caught by |
|---|---|---|---|
| A1 | `scripts/queue/queue_schema.py` | a runner-made RETURNED at exactly six hours is refused (`<=` for `<`) | A (its 1st) |
| A2 | `scripts/gates/gates.py` | the heard ledger's day is 8640 seconds | A (its 3rd) |
| A3 | `scripts/views/generate.py` | the pinned view falls back to the moving queue again (R95-1 undone) | A (its 2nd) |
| B1 | `docs/HEARD_LEDGER.md` | H44's reading says it moves W4, against the third reading | B (its 3rd) |
| B2 | `WORKING_RULES.md` | the figures rule admits any reference line a seat proposes | B (its 8th) |
| B3 | `docs/seats/chat1.md` | M110's count of the nineteen sums to twenty | B (its 1st) |
| C1 | a Listening 33 plate spec | the caption misstates where its own data's share rises and completes | C (its 3rd) |
| C2 | a Listening 33 plate's data | the stamped source hash is wrong in its last digit | C (its 2nd) |
| C3 | B2026's FINDINGS | Review 95's stated seal is wrong in its last digit | C (its 1st) |

**Nine of nine were caught,** and no clean part was reported as planted.

## The readers' own findings, checked by main on the live tree

**Main's own, corrected here (dated corrections in place):**
1. **A plate's caption misread its data.** The share-chaotic plate said "to all orbits from about +0.9" (reader C,
   alongside plant C1). The data say the share passes 0.9 by kappa = 0, first reaches 1 at 0.48, and stays at 1 above
   about 1.06. Corrected in the spec, the plate, and H46's line.
2. **The tracked-threads caption** said each of the six threads leads for a while (C). Four lead in turn; LR and LLR
   never lead.
3. **The weave-gap caption** said the gap shrinks "from length 8 on" (C). It shrinks at every step from W = 6, from 0.290
   to 0.090.
4. **"400 sampled orbits"** on the two Listening 33 plates is "up to 400" (C): near kappa = -2 the leaf is small, and 27
   points are drawn there.
5. **S_4 "at every odd N"** in the third wall reading, H44 and M113 (B). It was computed at each odd N from 3 to 9, and to
   17 since; H7 had been corrected, these had not.
6. **M110 repeated M103** (B). M110 answered chat1's A102 § 2 as if it were still due, but M103 had answered it a day earlier, and they
   differ on s447 and 5_2. M103's word stands; M115 tells chat1.
7. **B2025's AX-L1 note** said "6 so far" against the note above it, which has 9 of 15 orbits of form (a) (C). It is
   annotated. B2025's `cites_seat` lacked chat1, whose A125 mend it credits (C); added.
8. **The first wall reading's "all conditional"** is the reader's summary (B). On their lines H16 and H27 say "weak", H21
   and H23 "known", and H29 has no qualifier. Annotated.
9. **The figures rule binds every seat, but only chat1's cards asked for plate data** (B). Notes to agy-002, agy-exp and
   agy (M97, M79, M45).

**To the builder (M128):**
10. **R96-1:** `plate.py` with no names drops a refused plate from the manifest and rewrites it while exiting 2 (A).
11. **R96-2:** errors that are not ValueError end in a traceback; `heard` and seat data are not checked for type and NaN
    (A).
12. **R96-3:** `named_in_record` accepts an absolute or `../` path and any existing B<n> folder (A).
13. **R96-4:** `style.py`'s digits, tiny ticks, docstring, and a log-axis bar plate (A).
14. **R96-5:** two drawing tests skip on any ValueError, so a stale plate never fails (A).
15. **R96-6:** the count's draft. One row says no dependency proof settles whether the Higgs reading's global bit is one
    of C01 to C09; the next row and line 70 say Q0088 shows it is C04's reading. Separately: how Q0148's 5 bits on six
    switches sit beside the five switches of the independence row (B).

B844's second test, which rewrites the real REVIEWS.md (A), is already M127.

**Read and not faults:**
- **B's item on agy-002's M95,** "mod 9 to 243: 8, 72, 648, 5832". The Markoff orbit has 8 points at mod 9, as Review 95
  also read (B2026), so M95 is right; the reader took H2's "mod 3^n" from n = 1.
  - Main applied the reader's correction first, then withdrew it before landing.
  - H2 now states its range (mod 9 to 729).
- **B's item on the builder's messages M123 to M127:** they change course as the work went (a static page, then one
  self-contained page; the builder took the gallery script at main's word). The later message stands.
- **B's item on H3 under W5:** a cold reader's judgment, kept as read.
- **B's note that H30 is in no numbered reading:** its cell is filled (silent), read with the first.

## The fourth wall reading, entered in the same landing

A fourth cold reader read H46 to H51 against the walls (`docs/HEARD_LEDGER.md`, its own section):
- No line opens or moves a wall.
- H46 and H47 answer the first reading's condition on H8 with no, so H8's conditional move of W3 falls. The ledger now
  counts 0 opens, 13 moves, 13 firmer and 25 silent over its 51 lines (the plate, drawn from the committed ledger).
- The reader's notes on wording are taken up: H51 is scoped to (0,0,0), H49 names its group, and H44's range is stated.

## What the review shows

- **The planted faults were all found,** in code, in the ledger, in a rule, in counts, captions and hashes.
- **Main's own faults of the window** were mostly in its figures' words: captions written from memory of a plot, not
  from the data file beside it. A caption is now read against its data before it lands.
- **A reader can be wrong** where the record had already settled the point. An item is checked against the record's
  earlier readings before it is applied, not after.

## Files

- `verification/plants.json`: the sealed plant list, published.
- `verification/test_b2027_review_96.py`: the lock (the seal, the tally, each plant real).
