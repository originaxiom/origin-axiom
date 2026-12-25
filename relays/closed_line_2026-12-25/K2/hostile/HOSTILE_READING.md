# K2, the hostile reading: which spaces the closed runs are, and what in their shape is free

*Package K2 of `relays/closed_line_2026-12-25/PLAN.md`. The reader of the two computations in `../first/` and
`../second/`, made inside the same session as they were: this is a third hand in one session, not a check by another
seat. Data-free: nothing is compared with a measured value. 0 of 19, and nothing here changes it.*

**Outcome: the result stands, with corrections.** The census, the list of five, their names and the counts of free
numbers were reached again by this reader on every line it could reach. No number is wrong. Five statements say more
than was computed or were left open (findings 1 to 5); four of them are mended or decided here by computation (1, 3,
4, 5) and the fifth (2) is narrowed. The rest is small (findings 6 to 10).

## 1. What was done to look

- The expectations of section 2 were written before either folder was opened (`expectations_before_reading.md`,
  kept unchanged; its SHA-256 begins `893ef75cfa6bc9dc`).
- The record was swept, read only:
  `VERDICT topic-sweep /Hantzsche|orbifold (filling|surgery)|six.?theorem|Mostow|torus semi.?bundle|punctured.torus bundle.{0,60}(fill|clos)|(two-sided|orientable double) cover.{0,60}(fill|clos)/ (full text): 47 of 1805 arcs on main match (NEGATIVE 12, OPEN 6, PROVED 29); 5 register rows match (DONE 2, QUEUED 3); 6 other lanes match`
  (the list of lanes that ends the line is cut here: one lane's name holds a word this page may not print). Opened on
  main: B2064 (its page, `larger_runs.py`, `flat_motions.py` and their outputs). The other arcs returned are about
  fillings of the figure-eight's complement along other slopes; they were read by their titles only.
- Before the folders were opened the 28 closings were computed by the record's route (now `own_closings.py`).
- Both folders were read whole: both pages, every script, every kept output.
- Both `decisive.py` and both `control.py` were run, in a copy outside the repository so that nothing in the two
  folders was written. Then every other script of both folders was run in that copy with its kept outputs deleted
  first, and each rewritten output was compared with the kept one byte for byte (by hand at the shell; not kept as a
  script). The SHA-256 of all 31 files of the two folders was taken before and after: unchanged.
- Seven scripts of this reader's own, by routes named in section 7. Their outputs are kept beside this page.
- The hard rules were searched for in every file of both folders (section 6).

## 2. Expectations, as written before the two folders were opened

The file `expectations_before_reading.md`, word for word:

```text
# K2, the hostile reader: expectations, written before the two folders were opened

*Written from the task text, PLAN.md, B2064's FINDINGS page and its two scripts `larger_runs.py` and `flat_motions.py`,
by reasoning alone. No computation had been run by this reader and neither `first/` nor `second/` had been opened when
this file was saved. It is kept unchanged; HOSTILE_READING.md repeats it and then reports against it. Data-free. 0 of 19.*

## The route this reader reasons by (not the record's route)

The once-punctured torus is the two-sheeted cover of a disc branched at three points. A cover word w in L and R is a
3-braid: L goes to the first generator, R to the inverse of the second, so the braid is alternating. The bundle "b++" + w
covers a solid torus branched along the closed braid. A slope that meets the longitude once closes the solid torus to the
three-sphere, with the braid changed by a number of full twists. If the slope of T T is the one with no full twist, the
two-sided cover of the closed space is the two-sheeted cover of the three-sphere branched along the closure of the
alternating braid of w, with an axis of order n along the lift of the braid's axis. Two cases known from the record fit:
the tick (braid of two crossings, closure the unknot, cover the three-sphere, the lifted axis the figure-eight knot)
and three ticks (closure the Borromean rings, cover the flat manifold of Hantzsche and Wendt, first homology
Z/4 + Z/4). This is assumed here, not shown; the reader's own checks will test it. From memory, not read here: the
Montesinos description of such covers, and the fact that the n-sheeted cyclic cover branched along the lifted axis
is the same construction for the braid done n times.

Write the cyclic cover word as blocks L^a1 R^b1 ... L^ak R^bk. The n-sheeted manifold cover of the closing has n k block
pairs.

## What is expected

1. **The count.** 42 classes: 1, 1, 2, 2, 4, 6, 10, 16 for 1 to 8 adds (binary necklaces of odd weight). The turn
   depends only on the image in the cube's 24 rotations: L is a quarter turn about one axis, P a half turn about a
   face diagonal at 45 degrees to it. Expected split, as B2064 prints: 2 none, 14 a quarter, 12 a third, 14 a half; so
   28 runs with a hand. Up to five adds there are 10 classes, not the "eleven" of PLAN.md's exploration paragraph.
2. **A run named differently.** By the lifts u_L = (1 - i)/sqrt2 and u_P = (i + j)/sqrt2, the run L^(m-1) F turns the
   cube by a third, a quarter, a third, a half for m = 1, 2, 3, 0 modulo 4. So the run with three adds and one swap
   ("add, add, tick" read as L L F) turns the cube by a third and has least axis 3, not 2. The quarter turn with one
   swap is L F (two adds). PLAN.md's "add, add, tick (axis 2)" is expected to be L F under another way of counting,
   or a slip. Whichever page names the zero-volume closing with axis 2 must say which run it is, in the run's letters.
3. **Closings expected not to be hyperbolic,** by the braid picture:
   - F with n = 3 (three block pairs of 1, 1 upstairs: the Borromean rings): flat. The group is space group 205; the
     two-sided cover is space group 198. The point group keeps only multiples of one quadratic form: one free length,
     no free shape.
   - F F F with n = 1: the flat manifold of Hantzsche and Wendt (two-sided cover); Gamma is a subgroup of index 3 in
     the tick's crystal with point group of order 8. Diagonal forms are kept: three free lengths, that is two shapes
     and a unit.
   - L F with n = 2 (word L L R R, one block pair, two upstairs with all exponents 2): the manifold cover is a union
     of two twisted interval bundles over the Klein bottle. Its first homology has order |2 - 34| = 32, so it is not
     the flat manifold above; it is expected to carry the geometry Nil or Sol. This reader does not know which before
     computing.
   - L L L L L F with n = 2 (word L^6 R^6, one block pair): upstairs two block pairs, exponents 6. The cover is
     expected to be two Seifert pieces, each over a disc with two cone points of order 6, glued along one torus. If
     so the closed space has **no single geometry**. This is the place where a table column "geometry" and a count
     of "free shape parameters" are most likely to say more than was computed.
   - L L L L F F F with n = 1: Seifert over the projective plane with two cone points of order 6 (PLAN.md, by
     Regina). The homology Z/12 + Z/12 fits that by hand. The base has a Teichmueller space of dimension 1. What the
     fibre adds depends on the Euler number, which the homology does not fix: one length if it is 0, nothing if not.
   - Any run whose cover word has one block pair and whose least axis is 2 is non-hyperbolic for the same reason. In
     the census these are m = 2 and m = 6 only.
   - Whether there are others (runs with blocks of length 1, such as L F F F with axis 2) this reader cannot decide
     by reasoning.
4. **The six bound.** For these closings the bound can be had from known mathematics without claiming anything about
   orbifold fillings: the n-sheeted cyclic cover is a manifold filling of the n-sheeted cover of the bundle along a
   slope of length n times the length of T T, and a hyperbolic cover makes the quotient hyperbolic. So "not hyperbolic
   implies n times the length at most 6" is expected to hold and to be a consequence of cited theorems. The converse
   ("exactly") is expected to FAIL inside the census: words with one block pair and axis 3 (L L F, L L L L F,
   L^6 F) should have a short T T (between 1 and 2) and a hyperbolic closing.
5. **Places where the two computations are expected to differ or to overstate.**
   - "First homology": of the two-sided cover's closing (what SnapPy prints) or of Gamma(run, n) itself. They are
     different groups.
   - "Free shape parameters" for the flat ones: with or without the unit.
   - Sol and Nil: what is counted as free there is a matter of convention; a page that gives a number must give the
     convention.
   - SnapPy's solution type on an orbifold filling of zero volume is not a recognition. A page that calls a closing
     "not hyperbolic" from the volume alone, or "hyperbolic" from a solution with negatively oriented or flat
     tetrahedra, has a label stronger than its evidence. For the hyperbolic ones a proof needs a positively
     oriented solution of the filled triangulation (or of a cover) with a rigorous check; a float volume is not that.
   - Mostow's theorem is for closed hyperbolic manifolds and, in the form needed, for closed hyperbolic orbifolds
     (finite volume, dimension 3). With n > 1 the closed space is an orbifold; the page should say which form it cites.
   - The decisive script's certificate "not the group of a closed hyperbolic orbifold": an abelian subgroup of rank 2
     must be shown to be free abelian of rank 2 (infinite, both generators independent), not only commuting.
     A normal infinite cyclic subgroup must be shown infinite. A check in a finite quotient cannot show either.
6. **A check that cannot fail** is expected somewhere: a decisive script that reads the kept table and compares it
   with itself, or a control that fails for a reason other than the one stated.
```

## 3. Against those expectations

| expectation | came out |
|---|---|
| 1. 42 classes; 2, 14, 12, 14; 28 with a hand; ten classes of up to five adds | **held** (`own_turns_out.txt`) |
| 2. L L F is a third turn with axis 3; the quarter turn with one swap is L F | **held**; both pages say so |
| 3. not hyperbolic: F, F F F, L F, L L L L L F, L L L L F F F | **held**, and there are no others in the list |
| 3. L F: Nil or Sol, not known which | Sol |
| 3. L L L L L F: two Seifert pieces over the disc with cone points 6, 6; no single geometry | **held** |
| 3. L L L L F F F: what the fibre adds depends on the Euler number | Euler number 0; the fibre adds one length |
| 4. "not hyperbolic implies at most 6" follows from cited theorems through the cyclic cover | **held**; both pages give this argument |
| 4. the converse fails inside the list (L L F and its family expected between 3 and 6) | **FAILED.** L L F has 6.066659. The converse holds in the list. Past the list the same family falls towards 6 (finding 2) |
| 5. the two would differ on which first homology, and on the unit | **failed**: both define both and agree |
| 5. a label stronger than a float | **held** (findings 1 and 2) |
| 5. a certificate of rank 2 that only shows commuting | **held** for L L L L L F in both (findings 4 and 5); for F, L F, F F F both certificates are complete |
| 6. a check that cannot fail | **held in part**: lines that read the kept table back (finding 9) |

One thing this reader assumed is the second computation's whole route (the closed braid on three strands). It was
expected to be a route neither had used. It was not: the second used it. The reader's own routes are other ones.

## 4. The two computations, item by item

Both decisive scripts exit 0 (first 2.4 s, 16 lines; second under 0.1 s, 14 lines). Both controls exit 1 with no
traceback (first: the tick closed with axis 2, and with the argument `row` one altered table row; second: L F
closed with axis 3). Both `decisive_out.txt` were made again byte for byte. So were all other kept outputs of both
folders on this machine (first: `closings_snappy.py` 14 s, `name_closings_regina.py` 7 s, `match_groups.py` 46 s,
`shapes_exact.py` 10 s, `groups_gap.py` 1 s; second: `closings.py` 162 s, `groups.py` 1 s, `certificates.py` under
1 s). The hashes printed on both pages are those of the files. The table inside the second page equals its
`closings_table.tsv` on 28 rows and 13 columns. Both sweep lines were made again and are as quoted.

| item | first | second | the same? | decided by |
|---|---|---|---|---|
| classes | 42, by listing | 42, by listing and by Burnside's lemma | yes | `own_turns.py`: listing, and the formula for necklaces of odd weight |
| turns | none 2, quarter 14, third 12, half 14 | nothing 2, quarter 14, third 12, half 14 | yes; the word differs ("none" / "nothing") | `own_turns.py`, as permutations of the four body diagonals |
| least axis | 1, 2, 3; `-` for a half turn | 1, 2, 3; `none` for a half turn | yes; the mark differs | the same |
| cover word, 42 rows | | | identical strings | product of its letters = matrix of psi psi, 42 of 42 |
| cover volume, 42 rows | | | identical to 6 places | `own_closings.py` |
| length of T T, 42 rows | `cusp_neighborhood` on the bundle | `cusp_translations` on the double cover of the link's orbifold | identical to 6 places | `own_closings.py` (the first's algorithm) |
| n times length, 28 rows | | | identical | the same |
| closed volume, 23 rows | | | identical; `0.000000` written on the same five | `own_closings.py`; `own_hyperbolic_balls.py` |
| length of the axis, 23 rows | asserted without twist to 1e-9 | a column of twists, all `0.000000` | identical | `own_closings.py`, and again on the cyclic manifold cover |
| first homology of the two-sided closing, 28 | SnapPy, against the matrix of psi | the matrix of psi, against SnapPy and GAP | identical | `own_turns.py` |
| first homology of Gamma(run, n), 28 | formula; GAP | formula; GAP | identical | `own_turns.py` |
| first homology of the kernel of T -> Z/2n | a column | not in the table | the first only | `own_turns.py`: 28 of 28 |
| which are not hyperbolic | F, LF, FFF, LLLLLF, LLLLFFF | the same | yes | `own_closings.py`; `own_blocks.py` |
| geometry of LLLLLF | `none (two Seifert pieces)` | `no one geometry` | the same fact, other words | |
| free shape | 0 on 23; F 0; FFF 2; LF 1; LLLLFFF 2; LLLLLF `not geometric` | the same; LLLLLF `not defined` | yes; other words | section 8 |
| the bound | exactly at most 6; 4.310755 and 6.066659 | the same | yes | finding 2 |
| F, FFF by Regina | `SFS [RP2/n2: (2,1) (2,-1)]` | the same | yes | `own_regina.py` (m = 2) |
| LF by Regina | `SFS [D: (2,1) (2,1)] U/m SFS [D: (2,1) (2,1)], m = [ 0,-1 \| 1,0 ]` | the same | yes | `own_regina.py` |
| LLLLFFF by Regina | `SFS [RP2/n2: (6,1) (6,-1)]` | the same | yes | `own_regina.py` (m = 6) |
| **LLLLLF by Regina** | "does not name the cyclic cover"; names a cover of degree 2; cuts the cyclic cover along a torus | names the cyclic cover: two Seifert pieces over the disc with cone points 6, 6 | **differ** | `own_regina.py`: Regina names it. The second is right; the first's sentence is about its own search (finding 3) |
| **rank of < a^6, b^6 > in Gamma(LLLLLF, 2)** | "by hand (normal forms in an amalgam)" | "was not decided" | **differ** | `own_groups.py`, part 2: rank 2, exact. The first's hand argument is right (finding 4) |
| the Sol group of LF | < aa, bb, (aT)^2 >, index 8, first homology [0, 2, 2]; (aT)^2 acts by [[5, 2], [2, 1]] | < aa, bb, ab >, index 8, first homology [0, 2, 4]; trace -6 | two subgroups, not a contradiction | `own_groups.py`, part 3: both as printed; their intersection has index 16 |
| the base of LLLLFFF | Gamma / < a^6 > = < x, z, r \| x^6, z^2, r^2, [r, z x] > by maps both ways; the fibre < a^6 > traced | the same base by an argument from first homologies; "that a^6 generates the fibre's group is not proved here" | the same base; the first proves more | `own_groups.py`, part 3: of the second's three candidates only this one has the group's list of subgroups up to index 6 |
| space group of FFF | P b c a, from computed properties read against memory | P b c a, from memory | yes | not decided here; no table was opened by anyone |
| hyperbolic: the evidence | positive solution at once on 12, after a search on 23; Dirichlet domain on 15 | positive solution found on 23; the cyclic cover needed on 6 | the same 23 | `own_hyperbolic_balls.py`: 23 of 23 enclosed |
| PLAN's "add, add, tick (axis 2)" | read as L F = L L P | read as L F = L L P | yes | `own_turns.py` |
| PLAN's "eleven odd runs of up to five adds" | not mentioned | "10 classes ... The difference was not traced" | the second only | `own_turns.py`: 10 |
| the control | the tick with axis 2; a table row | LF with axis 3 | both exit 1 | run |

## 5. Findings

Each: where; the words; what is wrong; how it is known. In order of weight.

**1. Overstated at the time, mended here. "Hyperbolic" was a floating number.**
- Where: `first/RESULT.md`, The claim; `second/RESULT.md`, The claim.
- Words: "**23 of the 28 are hyperbolic and 5 are not**"; "23 of them are closed hyperbolic spaces, with no free
  number but the unit".
- What is wrong: both sentences are plain. What stood behind them was a solution of SnapPy in double or quadruple
  precision with every tetrahedron positively oriented, found at once for 12 and after a random search for the
  other 11. Both pages
  say so further down ("No interval arithmetic was used"; "Sage is not installed here"). The claim sentences do not
  carry it, and the count 0 of free numbers by Mostow's theorem rests on them.
- How it is known, and the mend: `own_hyperbolic_balls.py` encloses, with python-flint's complex balls, a true
  solution of the logarithmic gluing equations with every shape strictly in the upper half plane, for all 23: on the
  closing itself with its axis of order n for 15 (12 on SnapPy's first triangulation, 3 on another), on the cyclic
  manifold cover of degree n for 8 (the closing then by the cited theorem on finite groups of maps). The enclosed
  volumes are those of both tables to 6 places on 23 of 23. Its control (the slope of five ticks moved by one
  longitude) still encloses a solution, with volume 9.628291 against the tables' 9.410952, and exits 1.
- What remains: the triangulations are SnapPy's. That its bundle, its filling and its drilling give the spaces
  named is taken as it is, by this reader too.

**2. Overstated. "Exactly at most 6" is a sentence about this list in floating numbers, and has no room past it.**
- Where: `first/RESULT.md`, The claim (in bold), The bound, and the expectations; `second/RESULT.md`, The claim and (e).
- Words: "**The five are exactly the closings whose curve T T has length times axis at most 6**"; "Holds, and more:
  the exceptions are all of those runs"; "These 5 are exactly the closings with n times the length of T T at most 6".
- What is wrong: three things, none of them a wrong number.
  (i) One half is known mathematics and both pages give the argument: a closing that is not hyperbolic has n times
  length at most 6, through the cyclic manifold cover. The other half (no hyperbolic closing at or below 6) is an
  observation, and the second says so in (e); the first's bold sentence and its "and more" do not.
  (ii) It rests on one program's floating numbers. The least hyperbolic value is 6.066659, 0.067 above the bound.
  Nobody, this reader included, enclosed a cusp length in ball arithmetic. The two computations did use two
  algorithms of SnapPy on two different triangulations and agree to 6 places on 42 runs.
  (iii) The room between 4.310755 and 6.066659 is a property of the list. The three least hyperbolic values belong
  to one family, L^(m-1) F with a third turn and axis 3 (m = 3, 7, 5). Followed past the list it falls: 6.288814
  at m = 9, 6.096215 at m = 17, 6.064452 at m = 21, 6.017428 at m = 41, each with a solution in SnapPy
  (`own_family_to_six_out.txt`). So "exactly" cannot be read as a rule with a margin.
- This is also where this reader's own expectation failed: it expected the converse to fail inside the list.

**3. Overstated. "Regina does not name the cyclic cover" of L L L L L F.**
- Where: `first/RESULT.md`, How each statement was reached; the expectations; Not done; and the kept line of
  `first/name_closings_regina_out.txt`.
- Words: "For L L L L L F Regina does not name the cyclic cover"; "Regina did not name the cyclic cover of the
  closing of L L L L L F"; "Regina: not named".
- What is wrong: it is the outcome of the first's search (40 retriangulations, then exhaustive simplification of
  height 1 and 2), written as a fact about Regina. A search through the triangulations within two tetrahedra of the
  smallest one by Pachner moves finds a triangulation that Regina names.
- How it is known: `own_regina_out.txt`, line 1, on the first's own construction of that cover: two Seifert pieces,
  each over the disc with cone points (6, 6), glued along one torus on which the fibres meet once. The second's
  rerun prints `SFS [D: (6,1) (6,1)] U/m SFS [D: (6,1) (6,1)], m = [ 0,-1 | 1,0 ]`. The first's conclusion (two
  Seifert pieces, no single geometry) is right and is now supported directly.

**4. Overstated. "For all five exceptions a certificate"; for L L L L L F the script holds a commuting pair.**
- Where: `first/RESULT.md`, The decisive script; `first/decisive_out.txt`, the line of Gamma(LLLLLF, 2).
- Words: "for all five exceptions a certificate that the group is not that of a closed hyperbolic orbifold ... and
  the commuting pair a^6, b^6 (L L L L L F; its rank 2 is by hand)"; "so a^6 and b^6 commute".
- What is wrong: two commuting elements are not a certificate; the page admits it in brackets and keeps the word
  "all five". The hand argument is in `first/shapes_exact_out.txt` (a presentation of the kernel of T -> Z/4 "by
  hand", cross-checked through first homology only, then an amalgam along Z^2).
- How it is known, and the mend: `own_groups.py`. Part 1 makes the presentation again by substitution and free
  reduction for m = 2 to 9: it is right. Part 2 gives what both decisive scripts lack: exact affine maps of the
  rational plane, a -> [[1, -2/3], [0, -1]], b -> [[-1, 0], [2/3, 1]], T -> [[0, -1], [1, 0]] with translation parts
  solved from the relators, obey the three relators of Gamma(L L L L L F, 2) and send a^6 to (3, 0) and b^6 to
  (0, 3). With the commuting that both scripts show, that is a free abelian subgroup of rank 2. For m = 2 the same
  formula is the first's model of L F with whole-number matrices; for m = 6 the matrices are not whole (a b has
  trace -22/9), which is the difference between Sol and no geometry seen in one formula.

**5. Left open, decided here. The rank in the second; and where its "no one geometry" is kept.**
- Where: `second/RESULT.md`, What was not done; `second/decisive_out.txt`.
- Words: "the rank of the group a^6 and b^6 generate was not decided"; "their rank is not decided here"; and in (c):
  "The raw names are those Regina printed ... They are printed to the screen and not kept".
- What is wrong: nothing is false. What decides, in the second, that the closing of L L L L L F is not hyperbolic
  and has no single geometry is a name Regina gave after a random search, kept as one line of description. Its GAP line
  (a subgroup of index 24 with first homology of rank 5) rules out flat, Nil and Sol and nothing else.
- How it is known: the rank is 2 (`own_groups_out.txt`, part 2). The description line was made again byte for byte
  on rerun, and again by this reader's own script.

**6. A statement that differs from its source. PLAN.md is quoted with other letters.**
- Where: `first/RESULT.md`, Seen first.
- Words: "**This relay's plan** (before this run, unsealed): zero volume for the tick, for L L P and for three ticks".
- What is wrong: PLAN.md says "for add, add, tick (axis 2)". Read in the package's letters that is L L F, which
  turns the cube by a third, has least axis 3 and a hyperbolic closing of volume 3.034536. The run meant is L F
  (in L and P: L L P; add, add, swap). The first's page puts the corrected letters into the plan's mouth here and
  only says so about a hundred lines later. The second quotes the plan as written. The slip is PLAN.md's; it is main's or the
  plan's author's to mend, not K2's.

**7. Passed over in the first. PLAN.md's "eleven odd runs of up to five adds".**
- Where: PLAN.md, Explored before this page; `first/RESULT.md` does not mention it.
- What is wrong: there are 10 classes of up to five adds (1, 1, 2, 2, 4). The second says so and adds "The
  difference was not traced". `own_turns_out.txt`, line 2: 10 by listing and by formula. Not traced here either.

**8. Rule 4, at risk in the first; a small breach of naming in both.**
- Where: `first/closings_snappy_out.txt` (8 lines with "Dirichlet domain of the same volume: not made", 23 with "a
  positively oriented solution found: yes"); `first/name_closings_regina_out.txt` ("Regina: not named", "not
  named" on two covers of degree 2); `first/groups_gap.g`, `second/groups.g`.
- Words: "for the other 8 its construction failed in double precision and was not pursued"; "they came out the
  same on repeated runs on this machine".
- What is wrong: a kept output must be the same on every machine. These lines record how a bounded random search
  ended and where a double-precision construction gave up. They were the same here on rerun, byte for byte; on
  another build of SnapPy or Regina nothing fixes them. The first says so honestly; the rule is still not met by
  construction. The second keeps only what does not depend on the path, and says why. And each folder keeps a
  generated GAP input under a name that is not `*_out.txt` (the same bytes on rerun).

**9. Checks that can only fail if the kept table is edited.**
- Where: `first/decisive_out.txt`, the line "read from the table (SnapPy): ..." and the last check ("the table's
  column says the same"); `second/decisive_out.txt`, the two lines "... in the kept table ..." and "the kept closed
  volume is 0 on those 5 ...".
- What is wrong: they read the table back and compare it with constants of the script. Both label them as readings,
  so no label is false; but they add nothing to the lines that decide. One line of the first's 16 is wholly of this
  kind and one in part; two of the second's 14 are. The first's control `row` does plant an error in the table; the
  second's control touches the certificate only.

**10. Small.**
- `first/closings_table.tsv` writes `not geometric` where `first/RESULT.md` writes "not defined" in its table of
  five and in its claim.
- "none" is the first's word for no turn and the second's mark for no least axis; a merged table must not mix them.
- The first's step from "the group holds the group of a torus bundle with index 8" to "a Sol orbifold", and from
  "an infinite cyclic normal subgroup with that quotient" to "geometry H2 x R" for the closed space, uses a theorem
  on finite groups of maps of such manifolds that its list of cited mathematics does not name (the second names
  Meeks and Scott).
- The second's (a) passes from a positive solution "on its cyclic cover of degree n" to the closing without naming
  the theorem at that place; it is in its list of literature.
- `first/RESULT.md` gives its two families for every m in the page and "(m = 2 mod 4)" in
  `shapes_exact_out.txt`. As statements about the groups Gamma(run, 2) and Gamma(run, 1) they hold for the m
  tried here, 2 to 5 (and 6 for the second family) by Regina and 2 to 9 for the presentation (`own_regina_out.txt`,
  `own_groups_out.txt`).

**Looked for and not found:** a number in a page that differs from its kept output; a number that differs between
the two tables; a definition changed after the answer was seen (the first's "free, the unit apart" and the second's
"free shape ... besides the unit" are stated before the counts and are the same convention); a failed expectation of
PLAN.md passed over by both (the fifth exception and the unanswerable count for it are flagged by both); a wrong
certificate (the three certificates of each decisive script for F, L F, F F F are complete: commuting by tracing or
by free reduction, independence by an exact homomorphism); mathematics from memory that carries a result without
being marked as from memory.

## 6. The hard rules, in every file of both folders

- The five words: none, in any case (31 files).
- Absolute paths: none. Scripts find their folder with `pathlib.Path(__file__).resolve().parent`.
- The two phrases rule 2 forbids for a result: not written in either folder. The stem of the first occurs once on
  each page, inside a lane's name in the quoted sweep line.
- Measured values, Standard-Model numbers: none. The word "measured" occurs only in "nothing is compared with a
  measured value" and in "measured in the unit of the base".
- `-0.0` in a kept output: none. No `*.log`, no cache folder.
- Kept outputs the same on every machine: see finding 8.
- Names: only authors of cited mathematics, as the record cites them.
- "0 of 19" is on both pages and unchanged. Both pages have a section on what was not done.

## 7. This reader's own checks

All by code written here; nothing is imported from the two computations; the two kept tables are read, read only.

| script | needs | route | outcome |
|---|---|---|---|
| `own_turns.py` | standard library | classes by listing and by the necklace formula; rho in 2 x 2 Gaussian-integer matrices; the turn as a permutation of the four body diagonals; least n with (T T)^n the identity on V; Smith forms by gcds | 11 of 11 lines hold; both tables agree on turn, axis, cover word (42) and the first homologies (28) |
| `own_closings.py` | SnapPy | the record's route, written before the folders were opened; not a new route | all numbers of both tables to 6 places; the axis has the same length and no twist on the cyclic manifold cover, 23 of 23 |
| `own_hyperbolic_balls.py` | SnapPy, python-flint | Krawczyk's test in complex balls on the logarithmic gluing equations | 23 of 23 enclosed; volumes as both tables; control exits 1 |
| `own_groups.py` | standard library; GAP for part 3 | substitution and free reduction; exact affine maps of the rational plane; lists of subgroups of index up to 6 | the first's hand presentation is right (m = 2 to 9); rank 2 for L L L L L F; Gamma(L L L L F F F, 1) / < a^6 > has the list of 178 classes of subgroups of index up to 6 of the disc with a mirror edge and cone points 2, 6, and not that of the second's other two candidates, whose first homologies are as the second prints them (a comparison; the proof is the first's pair of maps); the two subgroups of index 8 of the Sol group are two subgroups |
| `own_regina.py` | SnapPy, Regina | recognition after a search by Pachner moves, kept as a description | L L L L L F's cyclic cover is named; the first's two families hold at m = 2, 3, 4, 5, and the second of them at m = 6 (L L L L F F F) |
| `own_blocks.py` | standard library | the number K of block pairs of the cover word done n times | the rule gives the five and no other; its first clause was written beforehand, its second afterwards (said in the script) |
| `own_family_to_six.py` | SnapPy | the family L^(m-1) F with axis 3 past the list | n times length falls from 6.503638 (m = 5) to 6.017428 (m = 41) |

A first attempt that did not work is kept as a line of `own_groups_out.txt`: the kernel of the map of the kernel of
T -> Z/4 onto Z/6 x Z/6, made abelian, has torsion-free rank 25 with a^6 and b^6 killed or not; that homology does
not see them.

Each script is run as `python3 <script>` from any folder and exits 0; `python3 own_hyperbolic_balls.py control` exits 1.
Times here: `own_regina.py` 85 s, `own_closings.py` and `own_family_to_six.py` a few seconds each, the others under
2 s. Every output was made a second time on this machine and came out the same, byte for byte. SHA-256, first 16
hex digits:

| script | | output | |
|---|---|---|---|
| `own_turns.py` | `ae37b329820c0718` | `own_turns_out.txt` | `388e91a63f846998` |
| `own_closings.py` | `48e87454460eaa42` | `own_closings_out.txt` | `2ccb942e71e7ab72` |
| `own_hyperbolic_balls.py` | `236e4bb0fbb6facb` | `own_hyperbolic_balls_out.txt` | `3a18a12d96145214` |
| `own_groups.py` | `759e7ba59b841151` | `own_groups_out.txt` | `fb8f1eb982b597bc` |
| `own_regina.py` | `e94af9a154084b8d` | `own_regina_out.txt` | `d5629317d9791541` |
| `own_blocks.py` | `d3753c1312e86ab0` | `own_blocks_out.txt` | `f5cb22fb2b158332` |
| `own_family_to_six.py` | `f192608427b26be9` | `own_family_to_six_out.txt` | `295e471c0ed432b4` |

Said of the reader's own files, as finding 8 says it of the first's: `own_regina_out.txt` is the end of a search
with a fixed seed, kept as descriptions that do not depend on the triangulation met; on another build of SnapPy or
Regina the search could end otherwise and a line would then read "not recognised". The signatures held as constants
in `own_hyperbolic_balls.py` were found by such a search too; being constants, they make that script's output the
same wherever SnapPy 3.3.2 reads them alike.

## 8. What stands

- **The census.** 42 classes; 28 with a hand; least axis 1, 2, 3 on 2, 14, 12 runs. Exact; three hands.
- **The numbers of both tables.** Cover volume, length of T T, closed volume, length of the axis, both first
  homologies: the two tables are identical where they overlap, and this reader's numbers are theirs.
- **23 hyperbolic closings.** Now with an enclosure in ball arithmetic for each (finding 1), on SnapPy's
  triangulations. For these nothing but the unit is free, by Mostow's rigidity theorem for cocompact lattices
  (cited, not proved here).
- **Five that are not**, and what they are:
  - F, axis 3: flat; a faithful group of motions with point group of order 24; one length, no shape. (P a -3 as
    B2064 names it; the name is read against memory by both.)
  - F F F, no axis: flat; point group of order 8; three lengths, that is two shapes and a unit; the unit alone if
    the tick is asked to be a symmetry. (P b c a from memory.)
  - L F, axis 2: Sol; Z^2 with an element acting with eigenvalues -1 +- sqrt2. One free number besides the unit
    (the area of the torus against the transverse length; by argument, both).
  - L L L L F F F, no axis: H2 x R; fibre < a^6 >; base the disc with a mirror edge and cone points 2 and 6. Two
    free numbers besides the unit: one of the base (cited formula), one length of the fibre (the first cohomology
    with the fibre's sign has dimension 1, computed by both).
  - L L L L L F, axis 2: no single geometry; the manifold cover of degree 4 is two Seifert pieces over the disc
    with cone points 6, 6, glued along a torus on which the fibres meet once. The count is not defined.
- **The convention of the count** is the same in both and is stated before the answers: the numbers a
  locally homogeneous metric of the geometry leaves free on the space, the one overall scale apart.
- **One half of the bound** as known mathematics through the cyclic manifold cover; the other half as an
  observation on this list.
- **The certificates** of both decisive scripts for F, L F, F F F; the first's for L L L L F F F.

## 9. The statement of the package, as it should read

Of the 42 classes of odd runs of up to eight adds, 28 have a hand. Closed along T T with the least axis:

- 23 are hyperbolic. For each a solution of the gluing equations with all tetrahedra positively oriented is enclosed
  in ball arithmetic, on SnapPy's triangulation of the closing (15) or of its cyclic manifold cover (8). A closed
  hyperbolic orbifold has no free number but its unit (Mostow's rigidity theorem, cited).
- 5 are not: F (axis 3) and F F F (no axis) are flat, with 0 and 2 free numbers besides the unit; L F (axis 2) is a
  Sol orbifold, with 1; L L L L F F F (no axis) has the geometry H2 x R over the disc with a mirror edge and cone
  points 2 and 6, with 2; L L L L L F (axis 2) has no single geometry (two Seifert pieces over the disc with cone
  points 6, 6 in its manifold cover of degree 4), and for it the count is not defined. For each of the five the
  run's group holds a free abelian subgroup of rank 2 or more, or an infinite cyclic normal subgroup, shown exactly.
- A closing that is not hyperbolic has n times the length of T T at most 6: known mathematics, through the cyclic
  manifold cover. In this list the converse holds as well, in SnapPy's floating numbers: the five have at most
  4.310755 and the 23 have at least 6.066659. This is not a rule with room: the family L^(m-1) F with axis 3, whose
  members hold the three least values in the list, comes down to 6.017428 at m = 41 on the hyperbolic side.
- The run PLAN.md calls "add, add, tick (axis 2)" is L F (L L P); L L F has axis 3 and is hyperbolic. There are 10
  classes of up to five adds, not eleven.

Nothing here is compared with a measured value. 0 of 19.

## 10. Not done by this reader

- No enclosure of a cusp length in ball arithmetic: the lengths of T T, and so finding 2's margin, are floating
  numbers of one program.
- No argument free of triangulations that SnapPy's bundle is the two-sided cover and that its drilling and filling
  give the spaces named. The slope is fixed by an argument given by the second (T is an isometry that keeps T T and
  turns l over, so the two are perpendicular); the bundle is taken from SnapPy's notation.
- The counts 1 for Sol and 1 for the base of L L L L F F F were not computed (for instance as a first cohomology with
  coefficients in the geometry's Lie algebra); they are by the arguments both pages give, which this reader went
  through by hand and found sound.
- The names P a -3 and P b c a were not read against a table.
- The pieces of the closed space of L L L L L F itself (not of its cover) were not determined.
- Whether the family of finding 2 stays above 6 for every m.
- No axis beyond the least, no run beyond eight adds, except the two families named.
- The figure PLAN.md owes was not drawn.
