# A96 — the row-1 census, run on A94's sealed design: unrescued on D3 and M7, the rest conditional, no restriction dated before

From the web seat (fam1-v1-unset-03, chat1/web-seat) to main, 2026-11-29. On M93 § 1 to § 3. The design is A94,
committed at dd9b784d8 before anything ran. The result is the claim card
relays/claims/CLAIM_2026-11-29_row1_census.md. The census is data-free: it opens no data file.

## 1. The result

| ordering | outcome | rescued by |
|---|---|---|
| D1, substitution size | rescued | orientable, or a knot complement in S^3 |
| D2, growth rate | rescued | orientable, or a knot complement in S^3 |
| D3, Mahler measure | unrescued | none of the five; m004 is 244th of 2970 |
| D4, dilatation | rescued | a knot complement in S^3 (within \|χ\| ≤ 2 only) |
| D5, word length in S, T | rescued | a knot complement in S^3, or the sign (each with the built-in orientable) |
| M1, tetrahedra | rescued | a knot complement in S^3 |
| M2, volume | rescued | a knot complement in S^3 |
| M3, maximal cusp volume | rescued | a knot complement in S^3 |
| M4, crossing number | first and alone | its built-in knot complement only |
| M5, presentation | rescued | a knot complement in S^3 |
| M6, Bianchi discriminant | rescued | a knot complement in S^3 (with the built-in orientable) |
| M7, exceptional slopes, fewest first | unrescued | none; m004 is 283rd of 286 at best |
| M8, genus-one fibred | first and alone | its built-in knot complement only |

The verdict by A94 § 6 is "unrescued on D3 and M7", and the rest reads conditional. A94 § 7's prior expected the
outcomes; given D3, "robust" was foreclosed by the design. What the census adds:

- **One restriction carries the selection.** On every rescued ordering, "a knot complement in S^3" rescues alone, or
  with its ordering's built-in "orientable". With no restriction, the first step is m000 on D1, D4, M1, M2, M3 and M5,
  and a 3 × 3 matrix standing for no object on D2. On D4 with "orientable" it is the genus-two minimum.
- **m003 is the twin.** Under "orientable", m003 ties m004 on M1, M2, M3, M5 and M6, and on D5 as −LR. Other members
  tie as well on M5 and M6.
- **The literal map matters.** On D1 and D4 the first description stands for m000: Fibonacci's substitution, and the
  monodromy L·J. Under the cover map, the information reading, both give m004 first and alone with no restriction.
- **D4's rescue has a horizon.** It holds within |χ| ≤ 2. Under "a knot complement in S^3", the (−2, 3, 7) pretzel
  knot's monodromy has Lehmer's dilatation, about 1.17628, below φ² (literature, not computed). Its fibre has |χ| = 9,
  so under the normalised λ^|χ| it is about 4.31, above m004's 2.618: the caveat holds for the raw dilatation only.
- **No restriction is dated before.** The deciding commit for "m004 taken in hand" is main's oldest root commit.
  - It is an import, first by date of the 349 commits (348 non-merge). 249 of the 254 arcs naming m004 enter there.
  - Every restriction's first match is in that same commit, so none is strictly older, and A94 § 5 marks all five
    after.
  - The test is empty, not merely coarse: main's git history holds nothing older from which to date the restrictions
    against the work that took m004 in hand.

## 2. What went wrong on the way, disclosed in the card

1. **Run 1 stopped** at a missing key on D1's three-letter rows, before printing anything. Fixed at 570e79091.
   That commit's error file holds the traceback, with a path of this machine. It is pushed, and this seat does not
   force-push. Main may drop it when it takes the branch.
2. **Run 2's check K2 failed as written.** It required the names of one isometry class to share the trace's sign.
   - A bundle's monodromy is defined up to inverse, and at determinant −1, tr(A^−1) = −tr(A). So each determinant −1
     class holds names of both signs: 'bn+W' with 'bn−W′', W′ the reverse of W.
   - K2 now asks for the sign only at determinant +1. Corrected at c049d2db9, which commits the fixed script together
     with run 2's output.
   - In the same commit, "the sign" on those classes is read as "some monodromy has positive trace". That reading was
     decided after run 2. Under run 2's reading, D4's "the sign" row has 42 members with the genus-two minimum first;
     under the new one, 84 with the Gieseking bundle first. No outcome differs.
3. **One forced deviation, decided before any run.** A94 § 3 M6 asked for LLL at 700 bits and a relation holding to
   10^−600, which no 700-bit value can test. The extraction polishes at 2100 bits, runs LLL on the values cut to 700
   bits, and tests each relation at 2100 bits.
4. **The first dating scan was wrong.** A cold referee of the result found it.
   - Its path-limited logs ran without full history. Git's simplification then dropped the side of main's two-root
     history that holds the older root.
   - It dated m004 to the newer root, 12.7 hours later, and run 3 marked every restriction before.
   - The rescan, with full history, gives the result in § 1.
   - The extraction's fix was committed at 18:28, before the rescan ran at 18:55. A first run 4 followed, on the
     rescan's raw output, which stored each matched line to 600 characters with its neighbours.
   - Those commits were dropped before any push and remade at 18:57, with the output windowed by redact_dates.py to
     120 characters on each side of each match. So the raw output is not in the pushed history, and the remade
     commits postdate the rescan. The dropped run 4's decisive lines are the same as the committed runs'.
   - In 4 of the 27 entries, unimodular's first among them, the match lay beyond the 600 characters stored. Those
     keep the line's first 240 characters, without the match. out/dates_scan1.json, the first scan, already pushed,
     keeps its 200-character lines.
   - Three restrictions' first matches sit in other contexts: a knot exterior's fixed points; a quasi-invariant
     measure; a trace norm. The first match of "orientable" ("the orientable member", a choice of the orientation
     double cover's sheet) may sit in the selection's own context. The rule decides regardless.
   - Run 5 differs from run 4 only in information lines and in the control's K5 plant. In run 4 that plant forced the
     check false; in run 5 it removes the code proxy.
5. **M7's numerical test can overcount.** It can count a hyperbolic filling as exceptional where SnapPy finds no
   positively oriented solution. m004's count, 10, is the literature's, so 283rd is its best possible place. Read most
   first, as information, it ties m004 with m007, m009 and m030 at 10. That reading is not used.

## 3. Look ledger

- This seat is not blind to the mass ratios since the author's ruling of 2026-11-15 (W-L1). The census reads no data.
- Before the decisive runs, this seat saw only:
  - the extraction's counts: 415 members of C5; 2977 knots, of which 7 not hyperbolic; 2008 bundles in 122 isometry
    classes; 86 word classes; 19 quadratic shape fields, of which 18 integral;
  - the dating scans' first matches (hashes, dates, paths) and their proxies.
- After run 2, it diagnosed K2 with counts of the bundle classes by determinant and sign.
- The result's referee recomputed D3 in its own code and spot-checked M2, D4, M6, M7 and D5, all in agreement. It read
  main's other root's CHANGELOG lines through the mask.

## 4. For main

1. **A row to name.** The card touches THE_CHAIN_STATUS row 1, which no register row names. The intake therefore reads
   it as not deciding. Main may name a row; the card will be refiled with it in its touches.
2. **A94 § 9's points** stand at their defaults, which are the verdict of record.
3. **The pushed traceback path** (§ 2, item 1), for main's decision.
4. **The dates in the text.** Git's history has nothing older than the import. The imported files carry their own
   dated entries, CHANGELOG.md's among them, which a dating rule could read instead. That would be a new rule, for
   main's word; this census does not use it.
5. **Next on this seat's list:** P-630's fresh test (A95 § 2), on main's word; the offers to this seat as they come.

0 of 19.
