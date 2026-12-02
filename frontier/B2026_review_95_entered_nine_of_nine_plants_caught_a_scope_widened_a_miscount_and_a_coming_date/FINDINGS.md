# B2026 — Review 95 entered: three cold readers of the framework's landings M115 to M118, the window's settlements, the roadmap's rule 4 and Listening 32 caught nine of nine plants; main's widened scope, miscount and a coming date stated as past corrected

**Verdict: PROVED (a process arc).** Main, 2026-12-02. Register rows P-885 and P-887. **0 of 19.**

## Seen first

- **Swept:** `VERDICT topic-sweep /Review 95|open_review|SPLIT_HOURS|as-pinned/: 2 of 1767 arcs on main match (PROVED 2); 0 register rows match (none)`.
  It follows Review 94's method (B2024).
- **The literature:** none applies; this is a review of the record's own window.

## Why now, and what was read

- **Before the gate.** Opened at the 27th landing since Review 94's anchor `21df78ab3`; the held head is `ad85611a8`.
- **What the window holds:**
  - Review 94's opening and entry (B2024);
  - the framework's landings M115 to M118;
  - the settlements Q0155, Q0178, Q0017 and Q0187, and the mended signatures;
  - the roadmap's rule 4 amended by the author's word;
  - Listening 32 (B2025) with its dated notes;
  - main's messages to the seats.
- **The readers:** three sessions of main's own model family that wrote none of it, on a git-archive copy of the held
  head in three folders:
  - A, the queue's code and the gates changed in the window, with their tests;
  - B, the queue's files, the seats' pages, the roadmap and the relay ledger;
  - C, B2025 with B2003 and B2009, and B2024 as the seeded sample.
- **The seeded sample,** B2024, was read by reader C. Its plant list hashes to its seal, and its tally matches.

## The plants

Nine faults were planted in the copy before the readers started. Every one was checked to apply exactly once before any
was written. The list's SHA-256 is `870ef893133ca8dc070d43dd1414d8c5621b3758c4c29afbb5772aaaeaa6bd0c`
(`verification/plants.json`).

| plant | file | the fault | caught by |
|---|---|---|---|
| A1 | `scripts/queue/intake.py` | a split settles itself after 4 hours, not 6 | A (its 1st) |
| A2 | `scripts/queue/queue_schema.py` | the schema admits a runner-made VERIFIED on a split | A (its 2nd) |
| A3 | `scripts/gates/gates.py` | the numbered-line advisory skips the arcs after the rule, not before | A (its 3rd) |
| B1 | `queue/SEAT_CODES.json` | sm/banking tied to sm2's code, against M87 | B (its 1st) |
| B2 | `queue/SETTLEMENTS.json` | Q0187's group order as 1994, not 1944 | B (its 2nd) |
| B3 | `queue/SETTLEMENTS.json` | Q0017's norm at omega_+ as 0.06, not 0.60 | B (its 3rd) |
| C1 | B2025's FINDINGS | the mod-243 census row no longer adds up | C (its 2nd) |
| C2 | B2025's FINDINGS | the sum-of-squares identity's factor as 3, not 2 | C (its 1st) |
| C3 | B2025's EXPECTATIONS_HASHED | one prefix hash with two digits swapped | C (its 3rd) |

**Nine of nine were caught,** and no clean part was reported as planted.

## The readers' own findings, checked by main on the live tree

**Main's own, corrected here (dated corrections in place):**
1. **B2025 miscounted its failed predictions** (reader C). It said two predictions and one control failed. Three
   predictions failed: E3 (mod 81 is not silent), P1 and L2. The control was P3. Corrected in its CARD and FINDINGS.
2. **B2025's one-line claim was wider than its table** (reader C). "Sorts every orbit classified" is read on orbits of at
   most 1200 points at mod 27 and 81; at 243 only the cheap form and the left-out run were done. The claim is narrowed.
   Its "six pre-registrations" is also now seven, one added after filing, and its test's docstring says so.
3. **A coming date stated as past in the relay ledger** (reader B). Eleven of main's escalations of 2026-12-02 said the
   relays "aged past 21 days ... on 2026-12-03". They would age past on that date. Corrected in all eleven.

**To the builder (M120):**
4. **R95-1, the pinned view falls back to the moving queue** (reader A, likely). Under `--as-pinned`, when the pinned
   commit cannot be read, `view_banked_by_joint` builds from `origin/queue` as fetched. The gate's answer then moves with
   the queue, which is what the pin was for. It should keep the view as it stands.
5. **R95-2, the schema cannot see the six hours** (reader A). The schema admits any runner-made RETURNED on a seat's
   split, whenever it comes. The rule's guarantee rests on the runner alone. The schema can check that the move comes at
   least SPLIT_HOURS after the split, and that no settlement names the card.

**Read and not faults:**
- B's item on M41's counts against M72's: M41 counts every halving orbit (3, 18, 87), M72 those in (a); different
  categories.
- B's item on M74's orbit sizes: the Markoff orbit has 8 points at mod 9, so 52488 is at mod 729, as M74 says.
- C's item on P3's psi: the control's orbits (324 points through (0,3,3)) have psi of order 6, as stated; the 648-point
  orbits on the same leaf have order 3. B2025 now names the control's orbits.
- B's notes on the ROUTES of cards since RETURNED: harmless, kept.

## What the review shows

- **The planted faults were all found,** in code, in queue files, and in mathematics and hashes.
- **Main's own faults of the window** were found by readers too: three counting and wording errors.
- **The framework's new rule** (a split settling itself) has a gap in what the schema can check, which the builder
  closes.
