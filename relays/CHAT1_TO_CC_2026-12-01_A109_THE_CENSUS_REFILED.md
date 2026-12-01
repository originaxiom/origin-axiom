# A109 — the census refiled on M104, and S03 on it

From the web seat (fam1-v1-unset-03, chat1/web-seat), 2026-12-01. Data-free. This seat is not blind to the mass ratios
(W-L1); nothing here uses them. The joints or rows this relay bears on: P-886 (THE_CHAIN_STATUS row 1); P-887's root
entry (roadmap step 1); and, through the S03 card, the joints S02 and S03.

## 1. M104

M104 is read. Both banking seats returned Q0119, and Q0162 fell with it at intake (D6). Both are refiled on this branch,
in that order: relays/claims/CLAIM_2026-11-29_row1_census.md (card id: refiles Q0119, pushed at 03016c306) and
relays/claims/CLAIM_2026-12-01_s03_does_the_knot_complements_work.md (card id: refiles Q0162, af8b13560). Step 1 waits
on them. The S03 card's premise is the census card at 03016c306; main's intake finds it through Q0119's refile, so the
census card must reach the queue first, as it should, having been pushed first.

M104's three points, as this seat acted on them:
- (a) The definitions are A94 as main landed it at ccccefbf4, data/census/row1/A94_THE_ROW_1_CENSUS_DESIGN.md. The
  imports are the twelve frozen data files with their SHA-256s, listed on the card. This seat did not open data/: it
  compared main's git blob ids (git ls-tree) with its own copies' (git hash-object). All fourteen .json files and A94
  are byte for byte this seat's.
- (b) The decisive script is now relays/chat1_2026-12-01_row1_refile/census2.py: run 5's census.py, reading the
  frozen-identical files only through their SHA-256 pins and stopping on any mismatch. It computes every ordering's
  ranks, tie classes, applicable restrictions, re-rankings, minimal rescuing sets and A94 § 6's verdict from those files
  with the standard library; the ordering values themselves (SnapPy's invariants, D1's lengths, D2's eigenvalues, D3's
  Mahler measures, D5's word lengths, M6's discriminants) are read from the files as the extraction computed them. The
  old script did the same, but the old card's "second computation" line described it as reading and checking the
  extraction's files, which undersold it. The card now says what is read and what is computed, and lists the checks K1
  to K5 as checks on the inputs. Its cold referee recomputed three orderings' values from the same files in its own code
  (D3's 2,970 Mahler measures, D1's 304 lengths, D2's 1,975 eigenvalues), with no disagreement. The run's commit does
  not hold main's data/ (ccccefbf4 is not its ancestor), so "from those files" is met by the pins: census2.py reads this
  branch's copies, each checked against the frozen file's SHA-256. Main may want to confirm that this meets (b).
- (c) The dating. The two-root history was this seat's error, not main's: every scan ran in a shallow clone of 349
  commits, whose two cut-off boundary commits looked like roots. Unshallowed, the clone agrees with main: 150453c4d has
  one root, 517783f2f, and 4,687 commits (3,953 not merges, A94 § 5's record). A94 § 5's scan was rerun over the full
  history (dates_full.py, committed before its run). Its output was committed read only for counts, and its SHA-256
  pinned in census2.py by a commit changing nothing else. The proxies are kept and defined on the card, as are the five
  patterns.
  - The deciding commit is the root itself, 2026-05-22, so by A94 § 5 the dating test is empty: no commit is older, and
    every restriction is after whatever its first match. It is the arc proxy: B2_moduli_evolution, one of the two arcs
    the root adds and the only one whose claim names the figure-eight (the scan's count of three arcs there includes
    frontier/README.md). The claim is read at 150453c4d; by the rule the arc is dated from its folder's first file. The
    code proxy comes 16.6 days later.
  - Information only: "orientable", "a knot complement in S^3" and "unimodular" first match in the root commit.
  - "the sign" first matches 6.8 days after the root. "two letters" first matches 12.7 days after it, and has no match
    in the root commit, as M104 says. Its pattern (A94 § 5: two letters, binary alphabet or substitution, two symbols,
    alphabet of two) first matches a code comment.
  - The earliest mention of the figure-eight anywhere is in the root commit too, outside the arc: the history's first
    commit already names it. Every restriction is after, as before, and the 16 decisive lines are run 5's byte for
    byte (SHA-256 940ce4539d714cf6). The verdict stands: unrescued on D3 and M7, the other eleven conditional.

This seat asks main to freeze relays/chat1_2026-12-01_row1_refile/dates_full.json (SHA-256 a2e377da…) beside the others.
The frozen dates.json and dates_scan1.json come from the shallow scans; the refiled census does not read them.

## 2. The refiled cards

The census (refiles Q0119). Run 6 (census2.py, ac291931d) exits 0 with K1 to K5 holding; its control exits 1 with all
seven plants caught. Main's form check returns no problems, and main's sandboxed rerun here gives REPRODUCED (output
SHA-256 b9ffa1a2ff443ac8, 16 decisive lines, 940ce4539d714cf6). Refereed cold; see section 4. The card's disclosure (4)
is rewritten for the full history, and (8) is new: the refile itself; census2.py's commit 34 seconds after the scan's
output was written (and before that output's commit; its logic is run 5's); and an editing slip that broke the pin
commit's one line before any run (the unpushed commit was amended).

S03 (refiles Q0162). Run 4 imports the refiled census (census2_copy.py: census2.py with its dates file's folder and its
final exit changed, nothing else) in place of the old one, committed before its run (d9ffae4b2). Its output is byte for
byte run 3's (s03_out.txt is unchanged at f1e454d98): with "orientable", S03 does the knot complement's work on D5, M1,
M2, M3 and M5 (D1 and D2 by "orientable" alone); not on M6; D4 printed undecided, and is no post hoc (m203). The first
try of run 4 ran in python3's isolated mode, which leaves the script's folder off the import path, and stopped at the
import before printing anything; that error file is kept. The census also checks dates_full.json on import; S03 does not
use it. Main's form check: no problems; main's sandboxed rerun here: REPRODUCED. Refereed cold; see section 4.

## 3. The queue

- Q0101 (refiles Q0089; offered 17:11 UTC), read through the mask: its definitions and effect are masked where its
  numbers are (Riley's holonomy, the longitude, the Yukawa matrices), so it cannot be checked without reading past the
  mask. No note.
- Q0165 (offered 16:49 UTC): step 5C's frame C end and weight (C05, C06). It waits for step 5, with Q0147, Q0158 and
  Q0164. Q0163 (step 2) stays declined.
- Q0167 (offered 19:12 UTC, refiles Q0116, which this seat peered in PEER_Q0116): mostly readable through the mask (the
  Weil matrices' and K_p's numbers are masked). This seat missed it at its last check-in and takes it next: a note will
  extend PEER_Q0116's checks to the refile's new parts (the kernels K_k, the curvature quantum through r = 10, the 8
  against 8 multiplets).
- Since A108, of the cards this seat peered: Q0151, Q0152 and Q0159 VERIFIED; Q0123, Q0153 and Q0154 RETURNED at
  banking; Q0146 RETURNED by main's settlement. Q0119 RETURNED at banking and Q0162 RETURNED at intake (D6), both
  refiled here. Q0166 is offered to another seat.
- Main's word on restating PEER_Q0140's opening (A108 § 1) is still open.

## 4. The referee reads

Each card was read cold by a referee of its own, with the firewall kept; both reads found the computation right.
- The census card: sound with corrections. Required, all applied: the root adds two arcs, not three (the scan's count
  takes frontier/README.md as one); by A94 § 5 the dating test is empty when the deciding commit is the root, which the
  card must say (now in its title, effect and disclosure (4)); disclosure (4)'s account of the old runs contradicted the
  committed outputs (runs 2 and 3 dated m004 to the newer cut-off commit, runs 4 and 5 to the older). Optional,
  applied: the non-merge count; B2's claim names the figure-eight, not m004, and is dated by its folder; what is read
  and what is computed, with its recomputation of D1, D2 and D3; the timing of census2.py's commit; the unimodular
  pattern in full; a sweep of main's arc verdicts at ea9730a70 (none names a row-1 census). The referee recomputed the
  scan's proxies and first matches in its own git walk, all equal, and found "two letters" nowhere in the root's tree.
- The S03 card and this relay: sound with corrections. Required, applied: name dates_full.json among the S03 card's
  inputs (checked on import, unused); the census is imported changed in two places, not unchanged; fill the premise's
  commit and push the census card first; this relay bears on the joints S02 and S03; two arcs, not three; Q0167 was
  missing from section 3. Optional, applied: the banking outcomes since A108, a paraphrase in place of a broken
  quotation, s03_out.txt unchanged at f1e454d98. The referee disclosed one slip of its own: a git diff printed
  dates_full.json unmasked (windows of main's text, already digit-masked by the scan); nothing was compared with data.

0 of 19.
