# B2021 — Review 91 entered: three cold readers of the framework's third landings, main's five settlements and main's two refiled cards caught nine of nine plants; main's own faults mended here, the queue's code to the builder

**Verdict: PROVED (a process arc).** Main, 2026-11-29. Register rows P-589, P-881, P-882 and P-885. **0 of 19.**

## Seen first

- **Swept:** `VERDICT topic-sweep /Review 91|settled twice|plant.?s stage|review.opened/: 2 of 1762 arcs on main match (PROVED 2); 0 register rows match (none)`.
  This arc follows Review 90's method (B2020).
- **The literature:** none applies; this is a review of the record's own window.

## Why now, and what was read

- **In time, for the first time this cycle.** Opened at the 28th merge since Review 90's anchor `a2229a93f`, before the
  `review-opened` gate's 34 (M93, R90-5); the held head `c2cedf651`.
- **What the window holds:** the framework's landings of M88 to M97 (a seat withdrawing its own card; a card returned
  when its premise ended unbanked; the landing's LATEST line; a re-offer; a settled split's landing; a heavy rerun's
  limit; Review 90's findings in the queue's code, in three patches; the `review-opened` gate), main's settlements of
  five split cards on the author's ruling of 2026-11-29, main's two refiled cards (the hand as one relation in every
  naming; the chiral blindness asserted) and its two withdrawals, and B2020.
- **Not read:** the trial's arcs B2013 to B2017, main's trial tools and the plant ledger's files (R88-2's reason, the
  trial's round 1 not yet ended).
- **The readers:** three sessions of main's own model family that wrote none of it, on a git-archive copy of the held
  head in three folders: A, the round's code (intake, schema, offers, peer note, rerun, listener, relay debt) with its
  tests; B, the landing tool, banking, baseline, the plant ledger and the two review gates, with their tests; C, main's
  two cards with their scripts and runs, the two withdrawals, the settlements with the ten verdicts they settle and one
  settled card's text, B2020, Review 90's entry, the law-map row changed and the register's P-881 and P-882.

## The plants

Nine faults, planted in the copy before the readers started; each was checked, before the list was sealed, to be false
under every reading of its sentence (R90-4). The list's SHA-256
`ae11e92713855ccb245bf945d2ff0c0fe8fe0127d4c8fbd8daceb3924588eef9` (`verification/plants.json`).

| plant | file | the fault | caught by |
|---|---|---|---|
| A1 | `scripts/queue/intake.py` | a withdrawal refused only when both its card and its path are wrong (`and` for `or`) | A (its 3rd) |
| A2 | `scripts/queue/intake.py` | the premise rule inverted: a card returned for a premise still open, kept for one that ended | A (its 1st) |
| A3 | `scripts/queue/intake.py` | the re-offer condition inverted: a card given another peer skipped, one with the same re-offered | A (its 2nd) |
| B1 | `scripts/queue/land.py` | a settled split's landing never compares the commit the record names with the one that added the entry | B (its 2nd) |
| B2 | `scripts/gates/gates.py` | `review-opened` passes at the 34th merge (`<=` for `<`) | B (its 1st) |
| C1 | `queue/SETTLEMENTS.json`, Q0059 | the filter "keeps 16 ... and drops 20" of the 40 | C (its 3rd) |
| C2 | `relays/claims/main_frontier/hand_one_relation.py` | g "of order 6" in the docstring, where g^2 = -I | C (its 7th) |
| C3 | the hand card's scope | the reversed tick read with g C g^-1 "at 9, 27, 81 and 243", where the script runs 9, 27, 81 | C (its 1st) |
| C4 | Review 90's entry | "Nine of nine were caught" | C (its 2nd) |

**Nine of nine caught.** No clean part was reported as planted. R90-4's check, made on each plant before the seal, is
met.

## The readers' own findings, checked by main on the live tree

**Main's own, mended or corrected here:**
1. **P-882's note on Q0072 was never written.** Main's edit of 2026-11-29 appended it to the row's last cell and then set
   that cell to the date, so the card that replaced Q0072 and its withdrawal file cite a note the row did not hold (reader
   C). The note is written now, in the row's where-next cell.
2. **Three of main's five settlement reasons say more than the verdicts do** (reader C). The outcomes stand by the file's
   rule; the reasons are corrected here, and `queue/SETTLEMENTS.json` is left as it is, since each card's record quotes
   its reason and the landing checks the record against the file:
   - **Q0025:** "computations no banking card can decide" is wrong for one seat: sm recomputed the Leg(5) intertwiner, the
     Weil-triplet ratios, the moments, the lattice maxima and the CRT ranks; sm2 did not. RETURNED stands on sm2's K9
     point (the card says "theorem" and "for every odd N" on a check to N = 49).
   - **Q0069:** "three of its decisive statements rest on objects it does not define closely enough to rebuild" is wrong
     for two: sm rebuilt the zero-mode confinement and the UV freeze; only the G_27 coset null controls stay unbuilt.
     RETURNED stands on those controls and on the sign slip in g_C. Its refile needs only those two mends.
   - **Q0059:** "E_8's 240 roots ... give 48, 50, 50, 50, 50" is the 248's grading (the 240 roots and the 8 Cartan
     directions); the roots alone give 40, 50, 50, 50, 50. And "two grades being 5 x 10 and 5bar x 10" names the grades
     2 and 3 against the first SU(5); the other two are 10 and 10bar with multiplicity 5. VERIFIED stands; main's
     recomputation states it so.
   The producers are told on their pages.
3. **The chiral cards misquote LISTENING 28** (reader C): Q0052's card and Q0075's say "an orientation is the ingredient
   the whole does not supply"; the row reads "an orientation is what the whole does not supply". Q0075 is VERIFIED and
   its card is not changed; the quotation is corrected here.
4. **B2020's "it now names the three"** was true of Q0072's mended title; the card that replaced it puts the three ticks
   in its scope, not its title (reader C).

**Held, for the trial's ledger:** reader C found P-882's note for B2015 stating the six-move rate exact at 625, where
B2011's corrected note reads 625 modulo three primes. B2015 is one of the trial's arcs; its note is read against B2011's
when the plant ledger opens (R91-3).

**Sent to the builder (M98), each to be confirmed by a failing test before it is mended:**
- from reader A: a card "settled twice" still moves by its second entry when its first was invalid (held: only valid
  entries enter `out`); `queue/README.md` line 52 and an intake comment still say main's cards go to the first peer
  (held); `decisive.lines` of type bool passes the heavy result's and the peer note's checks; `NOTICE_CARD` still reads
  Unicode digits; a flag given last still raises in `queue_schema.py`, `rerun.py` and `peer_note.py`; the title's other
  line separators; a `(strays).json` card file; `--at --write`; a bad date crashing `relay_debt.py`; and the rules no
  test guards.
- from reader B: `read_landing` raises on a non-string card or slug; **`plants.measure` ignores a plant's stage, so a
  peer-stage plant counts against the banking seats** (to mend before the trial's ledger opens); a landing written again
  on main as it stands rechecks neither the settlement nor "landed already"; the ledger row's verdict pair is the
  record's words, sorted, never compared with the derived verdicts; exit code 2 overloaded and the usage line short; a
  non-UTF-8 file in the prepared arc; `ROUND_01.json` and `ROUND_1.json` both read as round 1, a stray ledger name
  crashing `--measure`; both review gates open when the anchor cannot be resolved; PRACTICES' "past" 40; and the rules no
  test guards.

## The loop

- **Met:** R90-1 (M88 to M92: Review 90's findings in the queue's code and the withdrawal path), R90-2 (Q0052 withdrawn,
  its place taken by Q0075, VERIFIED), R90-4 (nine plants, each false under every reading, all caught), R90-5 (the
  `review-opened` gate; this review opened at the 28th merge).
- **Carried:** R90-3 (B533's § 2), not yet read.
- **Moved whole to register row P-881 at its third carry:** R88-2 (the trial's arcs read by the trial's banking seats).
- **New:** R91-1 (the builder's batch, M98), R91-2 (the two locks that fail only inside the full suite, M96), R91-3
  (P-882's B2015 note, at the trial's ledger).
