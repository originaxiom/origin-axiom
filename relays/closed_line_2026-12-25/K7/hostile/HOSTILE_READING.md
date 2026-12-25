# K7, the hostile reading: the three parities on the closed space of an unturned run, and the shortest closed curve in each

*Package K7 of `relays/closed_line_2026-12-25/PLAN_K7.md`. The reader of the two computations in `../first/` and
`../second/`, made inside the same session as they were: this is a third hand in one session, not a check by another
seat. Data-free: nothing is compared with a measured value, and no length, twist or ratio is given a reading. 0 of 19,
and nothing here changes it.*

**Outcome: the result stands, with corrections.** Every length, every twist, every class name, every coincidence and
every symmetry of the two computations was reached again by this reader, by its own code. No number of the result is
wrong, and the two computations do not contradict each other anywhere once the names are carried from one spelling of
a run to another. The corrections are of four kinds: one count in the first computation holds four closed geodesics
that lie beyond its cutoff (finding 1); the first calls "the record's spelling" a spelling the record does not use for
the runs of 11 adds, and a sentence about the two mirror runs is easy to misread because of it (finding 2); both pages
say less about the symmetries than their own numbers give (finding 4); and the two pages mean different things by
"the next length" (finding 3). The rest is small.

## 1. What was done to look

- `EXPECTATIONS_BEFORE.md` was written before either folder was opened, from the task, the plan and the pages named
  in it (kept unchanged; its SHA-256 begins `7bf5b770bcbf9181`). That the two folders existed had been seen in a
  listing; nothing in them had been read.
- The record was swept, read only:
  `VERDICT topic-sweep /length spectrum|shortest (closed )?geodesic|systole|closed geodesic.{0,80}(class|homology|parit)|three parities.{0,80}(length|geodesic)|mod(ulo)? 2 (homology|class).{0,80}(length|geodesic)/ (full text, aliases: the lowest geodesic): 38 of 1805 arcs on main match (NEGATIVE 13, OPEN 2, PROVED 23); 3 register rows match (DONE 2, QUEUED 1); 0 other lanes match (none)`.
  Opened on main: B2064 (its page and `larger_runs.py`). B335 and B460 were read by their verdict lines: an isometry
  that permutes three things makes every length equal on the three (the mechanism of expectation 2), and a table of
  SnapPy's length spectrum on another space. None of the 38 is about a closed run.
- Before the folders were opened this reader computed the exact part (`own_runs.py`) and the three lengths of all
  nine hyperbolic closings (`own_holonomy.py`, in its first form: the pair of matrices, the polyhedron with its faces
  paired and its volume, the search). The table it wrote then, `own_three_lengths.tsv`, is the one kept now, byte for
  byte (SHA-256 begins `beb1b0df453213b1`, taken then and now).
- Then both pages, every script and every kept output of both folders were read. Both `decisive.py` and both
  `control.py` were run in a copy outside the repository, and then every other script of both folders but three
  searches that keep nothing (`first/find_triangulations.py`, `first/name_classes.py search`,
  `second/positive_search.py`), with its kept outputs moved aside first; each output made again was compared with the
  kept one byte for byte. The SHA-256 of all 47 files of the two folders was taken before and after: unchanged.
- After the reading: the larger search (`own_spectrum.py`), the symmetries both pages claim, by this reader's own
  free reduction (`own_claims.py`), the two tables laid beside each other and beside this reader's
  (`own_compare.py`), SnapPy's symmetry groups (`own_symmetry_groups.py`), and Poincare's test of the angle sums
  added to `own_holonomy.py`.
- The hard rules were searched for in every file of both folders (section 7).

## 2. Expectations, as written before the two folders were opened

The file `EXPECTATIONS_BEFORE.md` is beside this page, unchanged. Its table of predictions, word for word:

```text
| run | reverse is the run rotated by | first k letters modulo 2 | predicted |
|---|---|---|---|
| L L F L L F L L F | a power of L L F | L L F turns a -> b -> a b -> a | all three equal |
| F F F F F F F F F | a power of F | F turns a -> b -> a b -> a | all three equal |
| L L F F L F L F F | 3 letters (L L L) | exchanges b, a b | b = a b; a is the odd one |
| L F F L F F F F F | 7 letters (L L P L P L L) | exchanges a, a b | a = a b; b is the odd one |
| F F F F L L L F L L L | 9 letters (L P L P L P L P L) | exchanges a, a b | a = a b; b is the odd one |
| F F L L F L F L F L L | 5 letters (L P L P L) | exchanges a, b | a = b; a b is the odd one |
| F F F F L F L F L F L | 9 letters (L P L P L P L P L) | exchanges a, a b | a = a b; b is the odd one |
| F F F L F L L L F L L and F F F L L F L L L F L | each is the other's reverse, rotated by 7 letters (L P L P L P L) | exchanges b, a b | all three differ; the same three numbers; **the lengths of b and of a b change places between the two runs, a keeps its length** |
```

## 3. Against those expectations

| expectation | came out |
|---|---|
| a run and its reverse have the same N; a rotation moves the names | **held**; both pages say it and give the rule |
| a reversible run has one exchange of two classes, by a symmetry that goes over to N | **held** on all five, exactly (`own_runs_out.txt`) |
| which class is the odd one can be said in advance | **held**: all five rows of the table above came out as predicted, in this reader's numbers and in both computations. Expectation 5 of `PLAN_K7.md` fails as worded; both pages say so |
| powers: all three equal, the root turns the classes | **held** |
| the mirror runs: one triple, b and a b change places, a keeps its length | **held**: 0.503958 on a in both; 0.344569 on b of the first run and on a b of the second; 1.400303 on a b of the first and on b of the second |
| the twist is 0 or pi, or the least geodesics come in mirror pairs | **held**, the second case on all 27 classes; no twist is 0 or pi |
| 13 classes; nine hyperbolic; F F F L^8 a Seifert space over the projective plane with cone points 10, 10 | **held** (the name is Regina's, in both) |
| the plan's explored lengths may come down | **not so**: none came down. Those of F F F L F L L L F L L were wrong in the fourth place, two of them too small (finding 8) |
| a mistake in the names (a map right up to an automorphism) | **not found.** The first's map onto the group is tested relator by relator; the second's names are read off words. One trap of spelling (finding 2) |
| the names compared across different rotations | **held as a difference, not as an error**: one run is spelled differently by the two (section 4) |
| "least" resting on a search over words of bounded length | **failed**: both use a complete listing (SnapPy's tiling; a polyhedron with Poincare's test). Both are in floating numbers and say so |
| the symmetry shown only in 2 x 2 matrices | **failed**: both give s psi psi s^-1 = (psi psi)^-1 as an identity of maps of the free group |
| the twist given with one sign | **failed**: both give both signs |
| "hyperbolic" resting on a floating solution | **failed**: both enclose a solution in complex balls. On what triangulation: finding 5 |
| "not hyperbolic" from a volume of zero | **failed**: both name the space with Regina. Nothing beside Regina: finding 6 |
| kept outputs that are the end of a search | **held in part** (finding 9) |
| a reading attached to a length or a ratio | **not found** |

One thing this reader assumed is the second computation's whole route: T as the reflection in a point, the pair of
matrices with word_psi(x) = +-(x*)^-1, a polyhedron round that point, a listing by displacement. It was meant as a
route neither had used. The second had used it. What this reader's version shares with the second's is the idea and
no code; what differs is said in section 8. The first's route (SnapPy's own lists on triangulations, with an exact
map onto the group for the names) is the other one, and the larger search of section 6 lays this reader's list beside
SnapPy's.

## 4. The two computations, item by item

Both decisive scripts exit 0 (first 64 s, 27 lines; second 25 s on two processes, 38 lines) and both
`decisive_out.txt` were made again byte for byte. The controls exit 1 with no traceback: the first's three (`names`,
`filling`, `image`), the second's one. All other kept outputs were made again byte for byte on this machine (first:
`list_runs`, `symmetries`, `hyperbolic`, `not_hyperbolic`, `name_classes`, `three_lengths` with its table,
`double_covers`, `second_domain` 299 s, `second_algorithm` 471 s; second: `runs`, `find_holonomy` 281 s with
`holonomy.tsv`, `three_lengths` with its table, `symmetries`, `closings`). The hashes printed on both pages are those
of the files (2 on the first's page, 18 on the second's). The first's sweep line and both of the second's were made
again and are as quoted; the first's wider sweep was not made again.

| item | first | second | the same? | decided by |
|---|---|---|---|---|
| the list | 13 classes of up to 12 adds: 3, 7, 9 x 4, 11 x 7 | the same | yes | `own_runs.py` |
| powers; own reverse; neither | FFF, F^9, (FLL)^3; 11 of 13; the two mirror runs | the same | yes | `own_runs.py` |
| first homology of N, 13 runs | Z/4, 12, 76, 60, 44, 36, 140, 68, 84, 84, 20, 92, 36 (twice each) | the same | yes | `own_runs.py`, Smith form of psi psi - 1 |
| psi | the task's rule | the task's rule | yes | relator lengths of the first's list from this reader's psi: 13 of 13 (`own_compare_out.txt`) |
| the spelling of each run | the rotation that comes first with F before L; a second column "the record's spelling" with L before F | as the plan and B2064 write them | **differ on two runs**: F L L F L L F L L against L L F L L F L L F (all three equal, nothing to see) and **F F F F F L F F L against L F F L F F F F F** | section below the table |
| volume, 9 runs | 9.103608 ... 17.178330 | the same | yes, 6 places | `own_holonomy.py` (the polyhedron's volume) |
| the three lengths with their names, 27 | table of the claim | table of the claim | **2 cells differ as printed, 0 once the names are carried over** | `own_compare.py`: the first's table in both its spellings (99 cells) and the second's (72 cells) against this reader's: 0 differ |
| the odd class on L F F L F F F F F | "a b" (spelled F F F F F L F F L) | "b" | the same class | the rotation by the four letters L F F L sends a -> b, b -> a b, a b -> a |
| the twists, 27 | absolute values | "up to sign" | yes, 6 places | `own_holonomy.py` |
| both signs of the twist in every class | yes | yes, 27 of 27 | yes | `own_spectrum.py` |
| number of closed geodesics of the least length | 2, but 6 on nine ticks and 4 on the odd class of L F F L F F F F F and of F F L L F L F L F L L | the same | yes | `own_holonomy.py`, 27 of 27 |
| **the next length in a class** | among geodesics not run more than once | a geodesic run three times counts | **5 cells print different numbers** (2.112900 / 0.792342; 1.990501 / 0.777368 twice; 1.117718 / 1.033708 twice) | both right, each in its sense (finding 3); `own_spectrum.py` gives both columns |
| **closed geodesics up to 3 on L F F L F F F F F** | 37; 12, 12, 12 and 1 | not counted | the first only | **33; 10, 12, 10 and 1** (finding 1) |
| closed geodesics up to 3, the other eight runs | 36, 30, 37, 35, 35, 30, 33, 41 | not counted | the first only | the same here, class by class (`own_spectrum_out.txt`) |
| how "least" is known | SnapPy's tiling from a Dirichlet domain at about 63 digits; two triangulations, a second centre, SnapPy's other algorithm | a polyhedron round the fixed point of T, Poincare's test, a listing by displacement | two methods, one answer | section 6 |
| the names | an exact map of SnapPy's group onto the group of N, 201 relators by free reduction; one-to-one not shown | read off words in a, b; that the polyhedron's group is the group of N by first homology and volume | two methods, one answer | this reader's are read off words, as the second's |
| the symmetry of a reversible run | sigma = pi tau, pi the first k letters of the reversed word; k = 1, 5, 7, 11, 9 | theta = t^-1 d, t the run's first j letters; j = 13, 7, 9, 5, 9 | **different automorphisms, the same action on the classes** | `own_claims.py`: both satisfy s psi psi = (psi psi)^-1 s exactly; both tables of what is exchanged and kept are right |
| does it keep the orientation of N | not said | by the determinant: -1 keeps, +1 reverses | the second only | `own_claims.py`: the traces of s(a), s(b), s(a) s(b) are those of a, b, a b or their conjugates, as the second's rule says, 12 of 12 |
| the mirror runs' map | kappa, rotation by 9 letters; a -> a, b -> a b, a b -> b | theta, the first 7 letters of the second run; the same | yes | `own_runs.py`, `own_claims.py` |
| tau psi psi tau = the reverse's (psi psi)^-1 | tested on 390 classes; "not proved here" | proved from four identities of the letters | the second says more | `own_claims.py`: the four identities hold (finding 7) |
| hyperbolic, 9 | Krawczyk in balls of 400 bits, half side 1e-40; kept triangulations of 18, 18, 14, 13, 26, 19, 20, 20, 21 tetrahedra | Krawczyk, radius 1e-20; triangulations of 13, 14, 18, 18, 21, 21, 18, 21, 26 | the same nine; the same triangulation on five runs, another on four | finding 5 |
| not hyperbolic, 4 | Regina: Seifert over the projective plane with cone points 2, 2; 6, 6; 10, 10; two Seifert pieces over the disc with cone points 6, 6 | the same four names, Regina's own words kept | yes | not made again here but by running both scripts (finding 6) |
| the class of zero | least lengths listed (2.055885 to 2.752785 on seven runs; none below 3 on two) | only that the least geodesic of N is not in it | the first says more | `own_spectrum_out.txt`: as the first has it |
| SnapPy's symmetry group | one line, "seen ... and not kept" | not looked at | the first only | `own_symmetry_groups.py` (finding 4) |
| the plan's explored numbers | F F F L F L L L F L L differs in the fourth place | the same remark, 0.000864 | yes | finding 8 |
| expectation 5 | "Fails as worded"; the rule given | "Not as expected: it does follow one" | yes | section 3 |

**The spelling.** Both pages say that a name belongs to a spelling, and both give the rule. This reader's rule
(`own_runs.py`): if the other spelling is the run with its first k letters moved to the end, the class c of the run
is the class pi(c) of the other spelling, pi the automorphism of those k letters; L exchanges b and a b, F sends
a -> b -> a b -> a. With it the first's table agrees with the second's and with this reader's in every cell. A
merged table must use one spelling. The one below uses the spellings of B2064 and of the plan.

## 5. Findings

Each: where; the words; what is wrong; how it is known. In order of weight.

**1. A count that reaches past its cutoff.**
- Where: `first/three_lengths_out.txt`, the lines of FFFFFLFFL; `first/RESULT.md`, (d) 2.
- Words: "closed geodesics up to the cutoff: 37 on the bundle's own triangulation, 37 on the kept one"; "in the class
  up to the cutoff: 12" (for the class of a and for the class of b); "30 to 41 closed geodesics up to 3".
- What is wrong: four of the 37 have length 3.000151. The cutoff is 3.0. Up to 3 that closing has 33 closed
  geodesics: 10 and 10 in the two classes of least length 0.550048, 12 in the third, 1 in the class of zero. SnapPy's
  list runs a little past the cutoff it is asked for, and the count took the list as it came.
- How it is known: `own_spectrum_out.txt`. This reader's own listing up to 3 gives 33; SnapPy's list, asked for 3.0
  at four times double precision on the bundle's own triangulation, has those 33 and four more, all of length
  3.000151. On the other eight runs the counts are the first's, class by class. No least length is touched. The range
  "30 to 41" still holds (30, 30, 33, 33, 35, 35, 36, 37, 41).

**2. "The record's spelling" is not the record's for 11 adds, and one sentence leans on it.**
- Where: `first/RESULT.md`, Definitions; (f); expectation 5; the last three columns of `first/three_lengths.tsv`.
- Words: "the record's tables put L before F (LLFFLFLFF). Both are given."; "In the record's spelling the two runs
  carry the same names: a 0.344569, b 0.503958, a b 1.400303."; "in the record's spelling the odd classes are a, b,
  a b, b, a b".
- What is wrong: the record writes the runs of 9 adds as L L F L L F L L F, L L F F L F L F F, L F F L F F F F F
  (B2064) and also F F L F L F F L L (the plan). The runs of 11 adds it writes in one place, `PLAN_K7.md`, with F
  first: the first computation's own first column. The spellings LLLFLLLFFFF, LLFLFLFLLFF, LFLFLFLFFFF, LLLFLLFFFLF
  and LLLFLFFFLLF occur nowhere in the repository outside the K7 folders. So for five runs the column gives names in a
  spelling made by the first's rule and calls it the record's. The numbers in it are right. But the sentence of (f)
  reads as a fact about the pair of mirror runs, and it is a fact about two rotations picked by that rule: among the
  eleven rotations of each run there are some in which the names of the two runs agree and some in which two change
  places. In the spellings the plan writes, **b and a b change places** (the first's own claim table, the second, this
  reader).
- How it is known: a search of the repository for the five strings; `own_compare_out.txt` (the first's second
  spelling against this reader's table through the rule: 0 cells differ); `second/symmetries_out.txt`, section 5,
  gives the same triples for LLLFLLFFFLF and LLLFLFFFLLF.

**3. "The next length" means two things.**
- Where: `first/three_lengths_out.txt` ("the next length"); `second/RESULT.md`, table of (c), last column.
- Words: first, for the class of a on FFLFLFFLL: "the next length 2.112900"; second, the same class: "0.792342".
- What is wrong: nothing is false. SnapPy lists each closed geodesic once, not run again; the first's column is the
  next such geodesic and the page does not say so. The second says "A closed geodesic run k times counts as a closed
  geodesic", and a geodesic run three times is in its own class again; three of its entries are three times the
  least length. The two columns print different numbers in 5 of 27 cells.
- How it is known: `own_spectrum_out.txt` gives both columns, and each page's column is reproduced in its own sense,
  27 of 27 (`own_compare_out.txt`). In 11 cells the two senses differ; in six of them the second prints a bound
  ("above ...") that both satisfy.

**4. Both pages say less about the symmetries than their numbers give; and the first leans on something not kept.**
- Where: `first/RESULT.md`, (e), last item, and Not done; `second/RESULT.md`, (e), last item.
- Words: first: "**no symmetry that moves a class was found**"; "SnapPy's own symmetry group of the closing of
  FFFLLFLLLFL has order 4 and is marked by it as the full group (floating numbers; seen on this machine and not
  kept)"; "For the two runs that are neither, "no symmetry moves a class" rests on the automorphisms found and on
  SnapPy's floating symmetry group." Second: "**No symmetry was looked for beyond these**".
- What is wrong: (i) a sentence of the first's result rests on an output nobody can read. (ii) Neither page draws the
  conclusion its lengths allow. A symmetry of N permutes the three classes and keeps lengths, so it can only exchange
  classes whose least lengths are equal (and whose whole lists agree). Hence, from the lengths alone and Mostow's
  theorem (cited): **on the two mirror runs no symmetry of N moves a class** (the three differ by 0.159389 at least);
  **on the five reversible runs every symmetry keeps the odd class**, so the symmetries act on the classes by exactly
  the one exchange the reversal gives; on the two powers all six permutations occur. The action of the full symmetry
  group on the three classes is therefore known on all nine, without knowing the group. This is as strong as the
  lengths: floating numbers, with differences of 0.159 and more.
- How it is known: the argument above. For (i), `own_symmetry_groups_out.txt` makes the first's line again on its
  kept triangulations: order 4 and marked full on FFFLLFLLLFL, as the page says; order 4 and not marked full on
  FFFLFLLLFLL, which is the same space. For all nine SnapPy finds groups of order 24, 8, 8, 72, 4, 4, 8, 8, 8 (in
  the order of the table below) and marks three as full. The orders are what the turn, minus one, the reversal and
  the root would give (4, 8, 24, 72) if they generate nothing more; that was not computed here. One program's
  floating routine; nothing in the statement of section 10 rests on it.

**5. "Hyperbolic, with an enclosure" is an enclosure on a triangulation that SnapPy made.**
- Where: `first/RESULT.md`, The claim and (b); `second/RESULT.md`, The claim and (b).
- Words: first: "the two-sided space N is **hyperbolic for 9 of them and not for 4**"; second: "**Nine N are
  hyperbolic and four are not**"; "**Nine are hyperbolic, with an enclosure.**"
- What is wrong: nothing is hidden; both pages say it further down ("What is not enclosed is that the kept
  triangulation is N"; "that each of the seven is N is supported here by volume and homology only"). The claim
  sentences are plain, and what stands behind them is: a solution with every tetrahedron positively oriented,
  enclosed in complex balls, on the bundle's own triangulation for two runs, and for seven runs on a triangulation
  that SnapPy made from N by drilling a curve and filling it back. That such a triangulation is N is SnapPy's
  drilling and filling, and SnapPy's floating tests (first homology, volume, and in the first its test of isometry).
- How it is known, and what this reader adds: both scripts were run and give their outputs again. The two
  computations kept different triangulations on four runs (the two mirror runs, F F F F L L L F L L L and
  F F L L F L F L F L L) and the same on five, and enclose the same volumes to 6 places. For the closing of
  L L F three times both kept triangulations have the signature that K2's hostile reader enclosed, by other code,
  as the manifold cover of degree 3 of the closing of L L F with axis 3 (`K2/hostile/own_hyperbolic_balls.py`; the
  second's string is that one, the first's differs in the marking of the curves). And for the group < a, b | psi psi (a) = a, psi psi (b) = b >
  itself, with no triangulation: a pair of matrices that obeys both relators to 1e-30, with a compact polyhedron that
  passes Poincare's test in this reader's code (as in the second's), of the volume of N to 6 places. That is a
  discrete group onto which the group of N maps, in floating numbers; it is not an enclosure. This reader made no
  enclosure of its own.

**6. The two closings of 11 adds that are not hyperbolic rest on Regina alone.**
- Where: `first/RESULT.md`, (b) and Not done; `second/RESULT.md`, (b).
- Words: first: "No certificate free of a program is given for these two."; second: "*What this rests on:* Regina's
  recognition of a blocked structure, and Regina's moves keeping the manifold."
- What is wrong: nothing is overstated; both say it. It is recorded here because K2 gave, for its five, a
  certificate in the group (a free abelian subgroup of rank 2, or an infinite cyclic normal subgroup, shown exactly),
  and K7 gives none for F F F L L L L L L L L and F F L L L L F L L L L. The two computations agree on the names, and
  both kept outputs were made again; both use the one program. For F F L L L L F L L L L the second's table says "two
  Seifert pieces glued along a torus" and no more; the first adds "no single geometry", which is what Regina's
  matrix gives if, as this reader remembers its convention, it says that the fibres of the two pieces do not
  match (the argument K2 used for L L L L L F; from memory, not read here). The length of T T is 3.513403 and 4.333050 on these two, below 6, so known mathematics does not force
  a hyperbolic structure.
- Not made again by another route here.

**7. A general fact left "not proved" in the first is proved in the second.**
- Where: `first/RESULT.md`, Seen on the way.
- Words: "it looks like a general fact about the two letters and is not proved here."
- What is wrong: it is a general fact, and the second's page has the proof: with d = tau and h = "minus one",
  d d = 1, d L d = L^-1, d P d = P h, h L = L h, P h P h = 1, so d psi d is the reversed word's inverse times h for
  an odd number of swaps, and h drops out of the square. `own_claims_out.txt`: the identities hold under this
  reader's free reduction, and the consequence on all 13 runs.

**8. The plan's explored numbers for one run were not lengths.**
- Where: `PLAN_K7.md`, Explored before this page; both pages, expectation 1.
- Words (the plan): "F F F L F L L L F L L 0.344619, 0.503094, 1.400180, and its reverse the same to three places".
- What is wrong: the lengths are 0.344569, 0.503958, 1.400303. Two of the plan's three are below the least length
  of their class, which no closed geodesic of the class can be. The plan called them upper bounds; they were numbers
  from a solution that was not accurate in the fourth place. Also 0.948819 for 0.948822 and 1.620543 for 1.620544.
  Both pages say this; neither is at fault. The plan is left as committed.
- How it is known: three computations agree (section 6): to 1e-25 between this reader's 40 digits and SnapPy's
  high precision, and in all 15 places kept between this reader and the second.

**9. Rule 4: kept outputs that are the end of a search.**
- Where: `first/not_hyperbolic_out.txt`; `second/holonomy.tsv`, `second/holonomy_out.txt`.
- Words: first: "`not_hyperbolic.py` is itself a search and could end with "not recognised""; second: "The search
  is a search: it is not claimed to find every solution", "`find_holonomy.py` included, whose seeds are fixed".
- What is wrong: a kept output must be the same on every machine. These three record how a search with fixed seeds
  ended. They were the same here on rerun, byte for byte. On another build nothing fixes them: Regina's search could
  end on a triangulation it does not name, and the random starts of `find_holonomy.py` could converge elsewhere (if
  they converge to the holonomy at all, the 30 places kept are the same, because the traces are fixed by the group
  up to the lift and the mirror image, which the script fixes). Both pages say so. The constants both folders keep
  (`positive_triangulations.tsv`, `markings.tsv`, the signatures in `second/closings.py`) are the right way round:
  found once, then tested.

**10. Small.**
- `first/second_algorithm_out.txt`: "least length in each of the three classes: 0.731285, 0.731285, 0.948822" on
  FFFFLFLFLFL, where the named triple is 0.731285, 0.948822, 0.731285. The three are given by size, the classes
  there having no names (the docstring says so; the line does not). The same on three more runs.
- `second/RESULT.md`, (e): "the third being kept because a permutation of three things that exchanges two fixes the
  last". True and empty. The reason with content is in the first: the letters up to the mirror point are odd in
  number and each exchanges two classes, so their product is an odd permutation of three things, which is an
  exchange.
- `second/RESULT.md`, Disclosed, says rule 5 was broken once (four processes for a few minutes). So was it here:
  for about half a minute the second's `decisive.py`, which starts two processes, ran beside one of the first's
  controls.
- The second's point 7 of (d) names its own gap (six agreeing places of two volumes are not equality). It stands as
  named.

**Looked for and not found:** a length, twist, volume or ratio that differs between the two tables or from this
reader's (0 of 171 cells); a class name that differs once carried over; a symmetry that is not an automorphism or
does not act as said; a twist given with one sign; a length that is only the least found (section 6); a statement of
a wider reach than the list computed; a number in a page that differs from its kept output; a reading of a length or
a ratio; a comparison with a measured value; a definition changed after the answer was seen.

## 6. The attempts to break it

- **Is each length the least in its class?** A larger search, by this reader's own listing, up to length 3 (the
  largest of the 27 is 1.620544): every closed geodesic of each N up to 3, sorted into geodesics and split by
  class (`own_spectrum.py`). On all nine runs the list is SnapPy's list, entry by entry, lengths and twists to 1e-9
  (the first's route, on the bundle's own triangulation at four times double precision), and the counts by class
  are the first's but for finding 1. No class has a closed geodesic below its entry in the table. Then the same
  group seen from a centre moved by 0.694: other polyhedra (56 to 72 faces against 48 to 74, radii 1.96 to 2.37
  against 1.51 to 1.76), and the same lists up to 0.05 above the largest of the three, class by class. The second's
  listing is complete up to half a unit above the largest of the three, and its least and next lengths are this
  reader's, 54 of 54 cells. All of it in floating numbers: a statement about three listings (SnapPy's, the second's,
  this reader's) that agree as far as each reaches, not an enclosure.
- **Are the names right?** Three tests. (i) On each reversible run the odd class was predicted before any length
  was computed, and by exact arithmetic (`own_runs.py`): a, b, b, a b, b. All three computations find the odd length
  in that class. Of the five wrong ways to name three classes, four move the odd class on a reversible run; the
  fifth exchanges the two equal classes and shows on the mirror runs. (ii) The mirror runs: all three lengths
  differ, so any wrong name shows; the exact map between the two groups sends a, b, a b to a, a b, b, and the
  lengths follow it in all three computations. (iii) Two routes to the names that share nothing: the first's map from SnapPy's
  generators, tested on every relator by free reduction, and words in a pair of matrices that obeys the relators of
  the presentation with a as a and b as b (the second's and this reader's; here also with psi(a) and psi(b) written
  out as words by the task's rule and multiplied out, to 1e-30). They give the same names on all 27.
  Both controls plant a wrong name and exit 1; so does this reader's (`own_holonomy.py control`: the pair of one
  mirror run on the other's equations, and with a and b exchanged).
- **Is "all three differ" safe against numerical error?** The least difference is 0.159389. The two routes agree
  to 1e-25 on the 27 least lengths and their twists (SnapPy's numbers against words in this reader's matrices at 40
  digits, `own_spectrum_out.txt`); this reader's and the second's lengths and twists agree in all 15 places kept,
  54 of 54, and the traces of a, b, a b in all 30 places, 54 of 54; the two mirror runs, solved separately from
  different polyhedra (66 and 74 faces), agree in all 15 places. On the reversible runs and the powers the equal
  lengths are equal by a symmetry, exactly; in this reader's double precision they agree to 1e-11.
- **Is each symmetry an automorphism of the group that acts as said?** `own_claims.py`, by this reader's free
  reduction: the first's sigma (five runs) and kappa, the second's theta (five runs, and the two formulas it writes
  out) and its map of the mirror runs each satisfy s psi psi = (psi psi)^-1 s as maps of the free group; the roots
  commute with psi; the classes go where the pages say. From that identity s carries the relators' normal subgroup
  to itself (the second's argument, which is sound). `own_runs.py` reaches the same by another form: s with
  iota' psi s psi = s and iota' psi iota' = psi, iota' the conjugation by b a after a -> a^-1, b -> b^-1.
- **Are the closings hyperbolic?** Finding 5.
- **Is anything claimed wider than computed?** Not found. Both pages give the list as their reach and name what is
  floating.
- **Is a reading attached?** No. The plan's motive is not repeated in either result.

## 7. The hard rules, in every file of both folders

- The five words: none, in any letter case (47 files).
- Absolute paths: none. Scripts find their folder with `pathlib.Path(__file__).resolve().parent`.
- The two phrases rule 2 forbids for a result: not written in either folder. The stem of the first occurs once, in
  `second/RESULT.md`, inside a lane's name in a quoted sweep line; the lane whose name holds one of the five words
  is replaced there by the bracketed phrase.
- Measured values, Standard-Model numbers, a reading of a length or ratio: none. "measured" occurs only in "nothing
  is compared with a measured value"; "physical" only in "no physical reading".
- `-0.0` in a kept output: none. No `*.log`, no cache folder. Kept outputs are named `*_out.txt` and `*.tsv`.
- Kept outputs the same on every machine: finding 9.
- Names: only authors of cited mathematics.
- "0 of 19" is on both pages and unchanged. Both pages have a section on what was not done.

## 8. This reader's own checks

All by code written here. Nothing is imported from the two computations. Their kept tables are read, read only, by
`own_compare.py`; `own_symmetry_groups.py` reads the first's kept triangulations.

| script | needs | route | outcome |
|---|---|---|---|
| `own_runs.py` | standard library | quaternion test in whole numbers; free reduction; for each reversible run and for the mirror pair an automorphism s with iota' psi_2 s psi_1 = s exactly, found among theta followed by the inverse of a prefix, made to keep the loop, times a power of the loop's conjugation and iota' or not | 13 classes; the two powers' roots; an exact s on 11 runs and between the mirror runs; kept and exchanged classes as predicted |
| `own_holonomy.py` | numpy, scipy, mpmath, sympy; SnapPy for the start and for one volume | T as the reflection in a point; start from SnapPy's matrices of two fibre generators and a search through changes of generators; refinement at 40 digits; polyhedron in the Klein model; Poincare's test; listing by displacement; conjugacy by axes through the polyhedron | relators to 1e-30; 48 to 74 faces, radius 1.512581 to 1.760909, the second's polyhedra to the last count; volume = SnapPy's to 1e-6, 9 of 9; the 27 lengths, twists and numbers of least geodesics |
| `own_spectrum.py` | the same | every closed geodesic up to 3; SnapPy's list beside it; a second centre | section 6 |
| `own_claims.py` | standard library; mpmath | the two pages' formulas, copied as text, under this reader's free reduction; then what each does to the traces | all hold |
| `own_compare.py` | standard library | the kept tables of both folders against this reader's, names carried over by the exact rule | 171 + 27 + 54 + 54 + 45 + 27 + 27 + 81 cells; 2 differ (finding 1) |
| `own_symmetry_groups.py` | SnapPy | SnapPy's symmetry group on the first's kept triangulations | finding 4 |

What this reader's route shares with the second's, and what not. Shared: the equation word_psi(x) = +-(x*)^-1 at the
fixed point of T, the Dirichlet polyhedron round that point, the bound cosh D = cosh^2 R cosh m + sinh^2 R, the walk
over tiles. Both were written from the task alone. Not shared: the start (the second searches from random starts and
curves of characters; this reader reads two fibre generators off SnapPy's matrices and walks through the changes of
generators until psi sends the traces to their conjugates), the polyhedron's code (scipy's half-space intersection
here), the way geodesics are told apart (axes that pass through the polyhedron, joined by face pairings), and all
code. Because the centre is given by the run, the two polyhedra must be the same, and they are: faces, edges,
vertices, edge cycles and radius agree on 9 of 9.

Attempts that did not work, not kept: least squares from 600 random starts on the equation at the fixed point found
351 solutions on L L F three times, all with real or purely imaginary traces, and not the holonomy; a search for a
and b among short words of SnapPy's bundle group found them on one run and not on another. The start now used
replaced both.

Each script is run as `python3 <script>` from any folder and exits 0; `python3 own_holonomy.py control` exits 1.
`own_compare.py` needs the outputs of the first four. Times here: `own_spectrum.py` about 4 minutes,
`own_holonomy.py` and `own_claims.py` about half a minute each, the others seconds. Every kept output was made twice
on this machine and came out the same, byte for byte. SHA-256, first 16 hex digits:

| script | | kept output | |
|---|---|---|---|
| `own_runs.py` | `6ca4701ce0b677d2` | `own_runs_out.txt` | `3429bdb29eb3e8ed` |
| `own_holonomy.py` | `637bc081b31d17c5` | `own_holonomy_out.txt`, `own_three_lengths.tsv`, `own_holonomy.tsv` | `84366e8b9baa1541`, `beb1b0df453213b1`, `67dc4274e4fc9375` |
| `own_spectrum.py` | `cc42a7b1e78519e6` | `own_spectrum_out.txt` | `4473ae1ff6587ae3` |
| `own_claims.py` | `6314662e0cb56bf0` | `own_claims_out.txt` | `17005135e0ab2f96` |
| `own_compare.py` | `27929164f207d404` | `own_compare_out.txt`, `three_lengths_final.tsv` | `194a3482fda38305`, `b07a2f0bfb8ee5fa` |
| `own_symmetry_groups.py` | `d7e465b5670379ba` | `own_symmetry_groups_out.txt` | `54942967af6111ee` |

Said of this reader's own files, as finding 9 says it of the others: `own_holonomy.py` starts from SnapPy's
matrices and a search through changes of generators; the search has no random part, but on another build of SnapPy
the two fibre generators could be other words. The kept numbers do not depend on that: the traces are fixed by the
group up to the lift and the mirror image, which are fixed in the script, and the polyhedron by the reflection
point. `own_symmetry_groups_out.txt` is one program's floating routine and could read otherwise on another build.

## 9. What stands

- **The list.** 13 classes of unturned runs of up to 12 adds, of 3, 7, 9, 9, 9, 9 and seven times 11 adds; two
  powers of a third-turn run among those with a hyperbolic closing; two runs that are neither a power nor their own
  reverse, each the other's reverse. Exact; three hands.
- **Nine hyperbolic closings**, each with a solution of the gluing equations enclosed in complex balls on a
  triangulation of SnapPy's (two computations, different triangulations on four runs), and each with a discrete
  group with a compact polyhedron for the presented group itself (two computations, floating numbers). **Four that
  are not**, named by Regina in both.
- **The 27 lengths, their twists and their names**, in three computations by two routes, to all the places kept.
- **Each is the least in its class**, by listings that are complete in floating numbers: two up to length 3
  (SnapPy's and this reader's, the same list), a third up to half a unit above the largest of the three (the
  second's).
- **The coincidences**, each with a symmetry given as an automorphism of the free group that carries the relators'
  normal subgroup to itself, exactly; and the action of all symmetries of N on the three classes (finding 4).
- **The rule for the odd class**, said before the lengths were computed, by this reader and by both computations.

## 10. The statement of the package, as it should read

For the 13 classes of runs of up to 11 adds (there are none of 12) that leave the cube unturned, closed along T T
with no axis, with N the two-sided cover of the closed space and < a, b | psi psi (a) = a, psi psi (b) = b > its
group:

- **Nine N are hyperbolic.** For each a solution of the gluing equations with every tetrahedron positively oriented
  is enclosed in complex balls, on SnapPy's triangulation of the filled bundle (two runs) or on a triangulation that
  SnapPy made from it by drilling a curve and filling it back (seven runs). **Four are not:** F F F is flat and
  L L L L F F F has the geometry H2 x R (K2); F F F L L L L L L L L is, by Regina, the Seifert space over the
  projective plane with two cone points of order 10, and F F L L L L F L L L L two Seifert pieces over the disc with
  cone points 6, 6 glued along a torus (the fibres of the two pieces do not match, by Regina's matrix as this
  reader remembers its convention; then no single geometry). For the last two there is no certificate beside
  Regina's name.
- **On each of the nine, each of the three non-zero classes of H_1(N; Z/2) has a least length**, given in the table
  with the class named for the run as spelled there. A name belongs to a spelling: read from its next letter, a run
  has its names moved, past L by a -> a, b -> a b, a b -> b and past F by a -> b, b -> a b, a b -> a.
- **Each least length comes with both signs of one twist**, on two closed geodesics, or on four or six: the turn T
  reverses orientation and keeps each class. No twist is 0 or pi.
- **Least, not least found:** every closed geodesic of each N up to length 3 was listed twice (SnapPy's tiling
  from a Dirichlet domain; a polyhedron round the fixed point of T with Poincare's test), and up to half a unit
  above the largest of the three a third time (such a polyhedron again, by separate code); the lists agree. This
  is in floating numbers (to 1e-25 between the two routes on the 27 entries); no length is enclosed.
- **All three are equal** on L L F three times and on nine ticks: the automorphism of L L F, of F, commutes with psi
  and turns the three classes in a ring.
- **Two are equal and one differs** on the five runs that are their own reverse and not a power. The reversal is an
  automorphism s of the free group with s psi psi s^-1 = (psi psi)^-1, so a symmetry of N; modulo 2 it is the
  product of an odd number of letters, each an exchange of two classes, so it exchanges two classes and keeps the
  third. **The class that differs is the class it keeps, and it is read off the word before any length is
  computed:** a, b, b, a b, b in the order of the table. Expectation 5 of `PLAN_K7.md` fails as worded. Whether the
  odd one is the longer follows no rule seen: it is the shorter on the first of the five and the longer on the
  other four.
- **All three differ** on F F F L F L L L F L L and F F F L L F L L L F L, by 0.159389 at least. The two have one
  space: an automorphism of the free group carries the relators of the one to those of the other, and sends a, b,
  a b to a, a b, b. The lengths follow: a has 0.503958 on both; b of the first and a b of the second 0.344569; a b
  of the first and b of the second 1.400303.
- **The symmetries of N act on the three classes** by all six permutations on the two powers, by the one exchange
  on the five reversible runs, and not at all on the two mirror runs: lengths are kept by every symmetry (Mostow's
  theorem, cited), and the least lengths differ wherever the run's shape gives no exchange.
- The plan's explored triple for F F F L F L L L F L L (0.344619, 0.503094, 1.400180) was not accurate in the fourth
  place; the lengths are those of the table.

| run | adds | power of | own reverse | volume, or what N is | class of a | class of b | class of a b | equal | largest ratio |
|---|---|---|---|---|---|---|---|---|---|
| F F F | 3 | F three times | yes | flat | - | - | - | - | - |
| L L L L F F F | 7 | - | yes | H2 x R | - | - | - | - | - |
| L L F L L F L L F | 9 | L L F three times | yes | 9.103608 | 0.533736, +-1.741743 | 0.533736, +-1.741743 | 0.533736, +-1.741743 | all three | 1.000000 |
| L L F F L F L F F | 9 | - | yes | 9.867177 | 0.264114, +-1.295424 | 0.621884, +-1.800258 | 0.621884, +-1.800258 | b, a b; a kept | 2.354604 |
| L F F L F F F F F | 9 | - | yes | 12.745984 | 0.550048, +-1.599735 | 1.386878, +-2.158842 | 0.550048, +-1.599735 | a, a b; b kept | 2.521376 |
| F F F F F F F F F | 9 | F nine times | yes | 14.747406 | 1.096966, +-1.980600 | 1.096966, +-1.980600 | 1.096966, +-1.980600 | all three | 1.000000 |
| F F F L F L L L F L L | 11 | - | no | 13.371995 | 0.503958, +-1.522480 | 0.344569, +-1.306957 | 1.400303, +-2.159787 | none | 4.063922 |
| F F F L L F L L L F L | 11 | - | no | 13.371995 | 0.503958, +-1.522480 | 1.400303, +-2.159787 | 0.344569, +-1.306957 | none | 4.063922 |
| F F F F L L L F L L L | 11 | - | yes | 10.911459 | 0.259123, +-1.244105 | 0.748978, +-1.888080 | 0.259123, +-1.244105 | a, a b; b kept | 2.890437 |
| F F L L F L F L F L L | 11 | - | yes | 13.728123 | 0.383811, +-1.358881 | 0.383811, +-1.358881 | 1.620544, +-2.244899 | a, b; a b kept | 4.222250 |
| F F F F L F L F L F L | 11 | - | yes | 17.178330 | 0.731285, +-1.680172 | 0.948822, +-1.829429 | 0.731285, +-1.680172 | a, a b; b kept | 1.297472 |
| F F F L L L L L L L L | 11 | - | yes | Seifert (Regina) | - | - | - | - | - |
| F F L L L L F L L L L | 11 | - | yes | two Seifert pieces (Regina) | - | - | - | - | - |

Each cell: least length, twist. L L F F L F L F F is also written F F L F L F F L L in the plan; the names are the
same in the two spellings. The same table, with the symmetry of each row, is `three_lengths_final.tsv`.

Nothing here is compared with a measured value, and no length, twist or ratio is given a reading. 0 of 19.

## 11. Not done by this reader

- No enclosure of anything: not of a length, not of the completeness of a list, not of a hyperbolic structure. The
  enclosures are the two computations'; this reader ran them again.
- The two closings of 11 adds that are not hyperbolic were not named again by another program or certified in the
  group.
- No argument free of SnapPy that its bundle is the bundle of psi psi, its filled slope T T, and its drilled and
  refilled triangulations N. The first's exact map sends the filled curve to S or its inverse and the other curve
  to the loop or its inverse; this reader did not make that map again.
- That the polyhedron's group is the group of N and not a quotient: as in the second, by the volume to six places;
  the first homology of the polyhedron's presentation was not computed here.
- The order of the group that the turn, minus one, the reversal and the root generate in the symmetries of N was
  not computed; SnapPy's orders are given beside what they would be.
- Why the odd class is the longer on four of the five reversible runs, and why the signs e are (+, +) on all nine:
  not looked into.
- No run of 13 adds or more, no closing with an axis, no run that turns the cube.
- The three searches that keep nothing in the two folders were not run, and the first's wider sweep was not made
  again.
