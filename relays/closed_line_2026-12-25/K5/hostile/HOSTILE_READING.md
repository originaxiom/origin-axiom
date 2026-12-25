# K5, the hostile reading

*Package K5 of `relays/closed_line_2026-12-25/PLAN.md`: which covers of a closed run have six special points (P-904).
The reader's role: to try to break the one exploration in `K5/first/`. Exact; data-free; nothing is compared with a
measured value. 0 of 19, and nothing here changes it.*

**Outcome.** The exploration stands with corrections. Its answer, that no subgroup of finite index of
either flat group has six special points (the numbers are 0, 2, 4, 8), was reached here beforehand by hand and then
by code that shares nothing with it, and every number of its tables came out the same. What does not stand is one
side statement: that a rule without a number reaches only 2 and 8 special points. Over the tick it reaches 4 as well.

## 0. Expectations, written before `K5/first/` was opened

This section was written from the task and from B2064 as it stands on main, by hand, before any file of `K5/first/`
was read and before any of this folder's scripts existed. It is kept as written, with one edit, named in the next
paragraph. Section 2 says where it was wrong.

**The sweep** (the rule of 2026-10-02), its last line. The names and counts of the six lanes are left out of it: one
of the names holds a word this folder may not carry. That is the one edit made to this section after it was written.

`VERDICT topic-sweep /special points?.{0,80}(six|cover|subgroup)|six special|inversion cent(re|er)|P ?b ?c ?a|Hantzsche|P ?a ?-?3|P-904/ (full text): 4 of 1805 arcs on main match (PROVED 4); 1 register rows match (DONE 1); 6 other lanes match (...)`

The four arcs are B1414 and B1415 (they name the manifold of Hantzsche and Wendt on another point), B2063 and B2064.
No arc on main counts special points of a cover. The lanes were not opened.

**What I expect, and why.**

E1. *What a special point is, on these two.* The point group of the tick's crystal is m-3, of order 24; that of
three ticks is mmm, of order 8. An element that reverses orientation and has an isolated fixed point is -1 times a
rotation that is not a half turn. In m-3 these are -1 and the eight elements of order 6, whose cubes are -1; in mmm
only -1. So on every subgroup H of finite index of either group the special points of R^3 / H are the H-classes of
the centres of the inversions of H, and there are none unless -1 lies in the point group of H.

E2. *The count.* Let H have the point group Q, the rotations Q+ in it, and the lattice M. If -1 is in Q, the centres
of the inversions of H are 8 classes modulo M, and Q+ acts on these 8. The lemma that is not Burnside's gives

    number of special points of R^3 / H  =  ( 8 + 2 * (elements of order 3 in Q+) + sum over half turns g of fix(g) ) / |Q+| .

A turn by a third fixes exactly 2 of the 8 (it acts on them as an affine map of order 3 over the field of two
elements, and 8 = 2 modulo 3). A half turn g fixes a class only if some element of H with that linear part fixes a
point. **In both groups every element whose linear part is a half turn is a screw:** A = (x,y,z) -> (-x, -y-1/2,
z-1/2) moves along its own axis by half a cell, the lattice is all whole vectors, and T carries A to the other two
axes. So fix(g) = 0, and the count is

| point group of H | -1 | 2/m | mmm | -3 | m-3 | without -1 |
|---|---|---|---|---|---|---|
| special points | 8 | 4 | 2 | 4 (two with a group of order 6, two of order 2) | 2 | 0 |

**So I expect no subgroup of finite index of either group, at any index, to have exactly six special points:** the
values are 0, 2, 4, 8. The list asked for in (b) is empty, and (c) has nothing to answer.

E3. *Against PLAN.md.* The plan expects "Covers that triple the count exist over the closing of three ticks". By E2
that expectation fails: a cover of order 3 of the closing of three ticks has point group mmm again and two special
points; one of each special point's three preimages keeps its group and the other two are one ordinary point. The
plan's second expectation, that a cover of order 3 of the tick's crystal keeps the count at two, holds (it is three
ticks). "No rule without a number singles one out" holds only because there is nothing to single out. The page must
say that the first expectation failed. A page that reports six-point covers has miscounted, and I would look for:
centres counted in a cell and not as classes; points on a mirror counted; a group that is not a subgroup of either.

E4. *Half the special points against the constant forms.* For a flat space the constant forms kept by H are counted
by the point group alone: even less odd is (1/|Q|) times the sum of det(1 - g), and det(1 - g) is 8 for -1, 2 for
an element of order 6, and 0 otherwise. That gives 4, 2, 1, 2, 1 for the five point groups above: half of 8, 4, 2,
4, 2. So I expect agreement on every cover of both, and I expect it to be a consequence of "every half turn is a
screw" and not a general fact (a flat group with a true half turn through an inversion centre, C 2/m, has six
classes of centres and Euler number 2; that group is my control that a counter can return six).

E5. *The groups.* Three ticks closed with no axis is the subgroup of index 3 of the tick's crystal generated by A, B
and T T T; it is the group number 61, P b c a (from memory, not read here; to be computed). The normaliser in the
affine group: for the tick's crystal the group with the shift (1/2, 1/2, 1/2) added, index 2, exchanging the two
special points; for three ticks the half shifts and the tick, index 8 * 3 = 24.

E6. *The three lines.* The three parity signs are the three diagonal entries of the linear part. They are three
different lines on H exactly if the point group of H tells the three axes apart: 222, mm2 or mmm. Among covers that
have special points that is mmm alone, with two special points. With -1 alone the three are one line; with 2/m
they are two. The tick turns the three in a ring. On no cover do six special points and three lines meet, since
there are no six.

E7. *Where I expect the exploration to be weak:* the bound stated as if it were all indices, or a statement at all
indices resting on the enumeration alone; the normaliser of three ticks taken to be the tick alone (order 3 and not
24); counts of classes of subgroups not made a second way; a kept output that depends on the machine; a decisive
script that needs a program outside the allowed list; the failed expectation passed over.

## 1. What was done to look

There is one exploration in this package and no second computation. So the comparison asked for is made between the
exploration and this folder's own count. Before section 0 was written only the name of the folder `first` had been
seen, in a listing.

**Made before `K5/first/` was opened.** `hostile_count.py` in its first form, run to index 12 for both groups; and a
GAP run from the three relators of each run alone to index 12, with the special points counted from fixed cosets.
Both gave 19 and 223 classes of subgroups, the same numbers of special points for each index, and no cover with six.

**Then read:** `THOUGHT.md`, `decisive.py`, `control.py`, `tables.py`, `compare_with_gap.py`, `any_flat_space.py`,
`gap_second_program.g`, and all six outputs.

**Then run,** with no bytecode written and every output sent outside the repository and compared with the kept file:

| what | exit | time here | kept output |
|---|---|---|---|
| `python3 decisive.py` | 0 | 66 seconds | the same, byte for byte |
| `python3 control.py` | 1, as it must | 7 seconds | the same |
| `python3 tables.py` | 0 | about a minute | the same |
| `python3 any_flat_space.py` | 0 | seconds | the same |
| `python3 compare_with_gap.py` | 0 | seconds | the same |
| `gap -q` on a copy of `gap_second_program.g` | 0 | 3 minutes 43 seconds | the same |

The two hashes that `THOUGHT.md` gives (`06329f0757df4eca` for `decisive.py`, `4e7aa99a56daced5` for its output) are
the ones computed here. Both sweeps that `THOUGHT.md` quotes were run again: the same last lines (1 of 1805 arcs;
7 of 1805, NEGATIVE 1 and PROVED 6) and the same seven arcs.

**Own computations after reading,** all in this folder (section 3 gives what each showed):

1. `hostile_count.py` raised to the exploration's bounds, 48 and 32, and then beyond them, 72 and 48.
2. `hostile_compare.py`: the exploration's kept outputs against this folder's count, number by number.
3. `hostile_gap.g` (GAP, a second program, not decisive): the three relators alone, with the kernel of the map to the
   point group worked out by the method of Reidemeister and Schreier, and the subgroups to index 16 and 14.
4. `hostile_side_look.py`: the exploration's section 4, counted again by other code.

## 2. Where section 0 was right, and where it was wrong

- E1, E2, E3, E4 and E6 came out as written: the table of E2 is the exploration's table of section 1 (its formula
  (16 + 4 t) / |P| is E2's (8 + 2 t) / |Q+|), and `hostile_count_out.txt` finds no cover on which the formula
  differs from the count made from the definition (0 of 172, 0 of 1411).
- E5: the two normalisers have index 2 and 24, as written. The name was only half right: in the axes used here
  three ticks' group has, across the planes x, y, z, glides along z, x, y (`hostile_count_out.txt`), which is the
  symbol P c a b, the other setting of P b c a. The number 61 stays from memory.
- E7 was wrong on every point. The exploration keeps the bound and the argument apart ("Reach", (i) and (ii)); its
  statement at all indices rests on an argument, not on the list; it finds 24 symmetries for three ticks; its
  table by index was made a second way, with GAP, to index 36 and 24; its outputs are whole numbers and fractions;
  its decisive script uses the standard library only; and the failed expectation is in the page's opening section,
  "In two lines". What I did not foresee is finding 1 below.

## 3. The exploration against this folder's own count, item by item

How the two differ in method: the exploration lists subgroups from relators by a coset table (thirteen relators; the
three of the run alone to index 12) and reads lattice and point group off the table. This folder builds each
subgroup from its point group, its lattice and one shift for each element of the point group, with no relator and
no coset table, and counts special points from the definition on that description. `hostile_gap.g` is a third
enumeration, GAP's, from the three relators alone, with special points counted from fixed cosets.

| item | the exploration | this folder | the same? |
|---|---|---|---|
| (a) the tick to index 48: classes, reversing, with 0, 2, 4, 8, six special points | 172, 140, 40, 13, 67, 20, 0 | 172, 140, 40, 13, 67, 20, 0 | yes, in each of the 26 rows by index |
| (a) three ticks to index 32 | 1411, 1189, 375, 71, 477, 266, 0 | 1411, 1189, 375, 71, 477, 266, 0 | yes, in each of the 32 rows |
| (a) reversing covers by point group, with the orders of the points' groups and the constant forms | 7 and 5 point groups | 7 and 5 | yes |
| (a) the groups of the special points | orders 2 and 6 | orders 2 and 6, and each group cyclic | yes; "cyclic" is added here |
| (b) covers with exactly six | none to 48 and 32; none at any index by its section 1 | none to 72 and 48; none at any index by E2 | yes |
| (c) symmetries of the group | 2 and 24 (16 with a turn of order three) | 2 and 24 (16) | yes |
| (c) reversing covers, normal and kept by every symmetry | index 1, 3, 12 over the tick; 1, 4 over three ticks | the same | yes |
| (c) reversing covers kept up to conjugacy | 108 of 140 (0: 40, 2: 13, 4: 41, 8: 14); 9 of 1189 (2: 2, 8: 7) | the same; the nine at the same indices, with the same shifts | yes |
| (d) half the special points against the constant forms | agree on all 140 and 1189 | agree on all 140 and 1189 (and on 295 and 2750 to the further bounds) | yes |
| (d) what a rule without a number reaches | 2 and 8 special points | 2, 4 and 8 over the tick; 2 and 8 over three ticks | **no: finding 1** |
| (e) reversing covers by the number of different lines | 0: 29, 1: 20, 2: 58, 3: 33; and 0: 0, 1: 266, 2: 663, 3: 260 | the same | yes |
| (e) three different lines with special points | 11 and 71, point group mmm, two special points, shifts odd multiples of the unit shifts | the same | yes |
| GAP from the three relators alone | not made (its GAP file uses thirteen relators; its own Python search uses three to index 12) | to index 16 and 14: 24 and 256 classes, rows as above | agrees with both |

`hostile_compare_out.txt` holds the comparison; its last line is "every number compared is the same in the two
computations: True".

Small differences that are not disagreements:

- The shifts of two of the nine covers kept up to conjugacy are printed differently. The exploration prints
  `[1 0 9 | 0 1 3 | 0 0 7]` and `[1 0 11 | 0 1 5 | 0 0 7]`; this folder prints `[1 0 2 | 0 1 3 | 0 0 7]` and
  `[1 0 3 | 0 1 2 | 0 0 7]`. The first pair is one lattice (9 = 2 modulo 7). The second pair are two conjugate
  subgroups of one class (change the signs of x and y). See finding 8.
- Beyond the exploration's bounds, by this folder's code alone (`hostile_count_further_out.txt`): the tick to index
  72 has 363 classes, 295 reversing, with 82, 19, 145, 49 at 0, 2, 4, 8 special points; three ticks to index 48 has
  3247 classes, 2750 reversing, with 750, 128, 1059, 813. No six. These further numbers were not made a second way.

## 4. Findings

Each as: where; the words; what is wrong; how it is known. In order of weight. None touches the answer on six.

**Finding 1 (overstated; its own outputs do not support it).**
Where: `THOUGHT.md`, section 3, the table of (c), third row; (d); and "What this says about the three".
The words: "| the tick | 4 | 4 | the motions whose linear part keeps one of the four axes of the thirds of a turn |
no, 4 conjugates | up to conjugacy | yes | a direction |"; "What such a rule does single out, to the indices reached,
is: over the tick, its own space and three ticks' space, with two special points each, and the three-torus over -1
with eight; over three ticks, its own space with two and the three-torus over -1 with eight. So the numbers a rule
without a number reaches are 2 and 8, and half of them 1 and 4."; "the cover that a rule without a number reaches
beyond the run itself is the three-torus over -1, with 4 = 1 + 3".
What is wrong: the page defines a cover as a subgroup up to conjugacy. By that definition the cover of index 4 over
the tick is one cover, the only one of its index, and the tick's symmetry keeps it. It is the subgroup that T and the
shifts of the group generate. That definition names no number, and the only direction in it is the axis of the
run's own turn, which is the direction of the loop l (B2064, section 5); the four conjugate subgroups are the four
places that axis takes. It has four special points: two with a group of order 6, two of order 2. So over the tick a
rule without a number and without a chosen direction reaches 4 as well, and the halves are 1, 2 and 4. The same
rule over three ticks gives the three-torus over -1. The list in (d) for the tick is in fact the list of normal
subgroups; for three ticks the page uses "kept at least up to conjugacy" and then sets seven covers aside by
judgement. The page does not say that the test changes between the two groups.
How it is known: the exploration's own outputs: `decisive_out.txt`, "the tick: reversing covers kept up to conjugacy
by every symmetry: 108 of 140; by number of special points: 0: 40, 2: 13, 4: 41, 8: 14"; `tables_out.txt`, TABLE 3,
`4 special points: least index 4, covers of that index: 1` and under it `normal False kept False / True  conjugates  4`;
and the note under TABLE 4. And this folder: `hostile_count_out.txt`, "the subgroup generated by T and the unit
shifts: index 4, point group -3, special points 4 with groups of order [2, 2, 6, 6], 4 conjugates, the only cover of
its index: True, kept up to conjugacy by every symmetry: True"; for three ticks the same line gives index 4 and
eight special points.

**Finding 2 (unsupported; a judgement written as a result).**
Where: `THOUGHT.md`, section 3, under the table of (c).
The words: "Each of the seven beyond the table names a number: 3, 3, 2, 5, 7, 7, 7."
What is wrong: no script computes what a definition names, and for the entry "2" there is a definition without a
number. That cover (index 16, shifts `[1 1 1 | 0 2 0 | 0 0 2]`, eight special points) is: the shifts that the
conjugates of the loop l = a b a^-1 b^-1 span, with one x -> -x; every x -> -x of the group gives the same cover.
The numbers that (d) reports are not changed by this, since the cover has eight special points.
How it is known: `hostile_count_out.txt`, "the loop l = a b a^-1 b^-1 is the shift (-1, 1, 1)" and "the conjugates of
the loop l span the shifts [1 1 1 | 0 2 0 | 0 0 2], of index 4 in the whole vectors; covers that are these shifts and
one x -> -x: 1 (index 16, 8 special points, 4 conjugates, kept up to conjugacy by every symmetry: True)". Over the
tick the same definition gives the cover of index 48.

**Finding 3 (minor; a source that does not say it).**
Where: `THOUGHT.md`, "Scope" and "The decisive script, the control, the hashes"; `control.py`, first line.
The words: "The plan asked for index 12 or more."; "The plan asked for no control in this package."; "(The plan asks
for none in this package; it is short, so it is here.)"
What is wrong: PLAN.md says neither. Its section K5 names no index, and its only word on controls is the general
one, that each result carries "a control that fails". Both statements come from the task as it was handed out, which
is not a file of the repository. A reader of the record cannot find the source.
How it is known: PLAN.md read, and searched for "index 12", "12 or more" and "control".

**Finding 4 (minor; a sentence a little too strong).**
Where: `THOUGHT.md`, section 2, first bullet.
The words: "counted twice, by code paths that share the coset table and nothing else".
What is wrong: the two counts in `decisive.py` (function `analyse`) also share the group's own data: the word for
each element of the point group and its shift (`G.word`, `G.shift`), the words for the unit shifts (`G.unit`), and
the test of what a turned-over element with one fixed point is. A fault there would enter both counts.
How it is known: the code. It did not matter: this folder's count shares none of it and gives the same numbers.

**Finding 5 (minor; an answer left thin).**
Where: `THOUGHT.md`, section 3 (e), the last sentence, on the tick.
The words: "The tick's group has two symmetries: the identity and the shift by half a cell in all three directions,
which exchanges its two special points."
What is wrong: the question (e) asks how the symmetry of order three acts on the three lines. For three ticks the
page answers. For the tick it gives the counts and stops. There the turn of order three is T itself and lies in the
group: it carries each cover to a conjugate subgroup, that is to the same cover, and turns its three lines in a
ring. So on a cover of the tick the three lines are a ring of three and not three lines that can be told apart.
How it is known: `tables_out.txt`, TABLE 5 for the tick: each of the 11 covers is "carried into 1 cover", and the 11
are the classes of the triples (m1, m2, m3) under turning.

**Finding 6 (minor; a definition changed without a word).**
Where: `THOUGHT.md`, section 3, the heading of the table of (c).
The words: "alone of its kind at that index".
What is wrong: the question was "is it the only one of its index". "Of its kind" is not defined; the entries fit
"the only cover of that index with that number of special points". Over three ticks the three-torus over -1 is
marked "yes" at index 4, where there are 19 covers, 16 of them reversing.
How it is known: `tables_out.txt`, TABLE 1, three ticks, the row of index 4.

**Finding 7 (minor; one value left out).**
Where: `THOUGHT.md`, "What this says about the three".
The words: "On the covers of the two flat closed runs the count is 1 + (directions kept by all turns), that is 1, 2
or 4".
What is wrong: that holds for the covers that hold an x -> -x. The reversing covers that hold none (40 over the
tick, 375 over three ticks) count 0, as the page says elsewhere.

**Finding 8 (minor; printing).**
Where: `tables_out.txt`, TABLE 4, three ticks; `decisive.py`, function `lattice_basis`.
The words: "shifts [1 0 9 | 0 1 3 | 0 0 7]", "shifts [1 0 11 | 0 1 5 | 0 0 7]".
What is wrong: the function's last loop reduces the rows from the last to the first, and the reduction of the
second column undoes that of the third. The rows printed are a basis, but not one fixed form: the same lattice can
be printed with different rows (given as (1,0,2), (0,1,3), (0,0,7) it prints `[1 0 2 | ...]`; given as (1,3,4),
(0,1,3), (0,0,7) it prints `[1 0 -5 | ...]`). No count uses the printed form, so no number is touched.
How it is known: the function was called on these two sets of rows.

**Looked for and not found.**

- A number in `THOUGHT.md` that differs from its output: every count on the page was compared with the outputs
  (172, 140, 1411, 1189; the two rows of four; 71, 189, 477, 186, 266; 11, 22, 40, 18, 20, 29; 9 of 1189; 25 in the
  control; 41 lines; 109 and 834 in the GAP comparison). None differs.
- A check that cannot fail: the tests "the two counts agree", "the formula gives the count", "half the points is the
  forms' count" and "no six" all compare things computed apart. The control fails as it says, and by the comparison
  it names. One test, "six is not among the values", repeats the arithmetic of the argument and cannot fail unless
  the code is changed; it is not what the result rests on.
- A definition changed after the answer was seen: none in the count. The special point is the task's.
- A claim wider than the computation, on the main line: the page says that the statement at all indices is an
  argument by hand and that only its finite parts are computed. I had the same argument before reading. Its steps
  were read again here: the special points are the centres of the x -> -x of H; these are 8 classes modulo the
  shifts; a half turn or a mirror that kept a class would be a motion with a fixed point, and there is none; a
  third of a turn keeps 8 less a multiple of 3, and none or two, so two. No gap was found.
- Mathematics from memory that the result rests on: the names and numbers of the crystal groups and the theorem
  that every automorphism is an affine conjugation are marked as recalled, and the answer does not use them. That
  the abstract group of the tick is the group of the motions is taken from B2064; `hostile_gap_out.txt` reaches it
  again from the three relators (three generators and their three commutators are left in the kernel), for both
  groups.
- The plan's failed expectation passed over: it is not. It is in the page's opening section and has its own section.

## 5. The hard rules, in every file of `K5/first/`

- The five words, in any case: none in the thirteen files.
- Absolute paths: none. The scripts find their folder with `pathlib`.
- Measured values, numbers of the Standard Model: none. The page carries "0 of 19".
- Kept outputs: six files named `*_out.txt`; whole numbers, fractions and words only; no float; each reproduced
  here byte for byte. No log file.
- What the page says of its own standing: "counted twice", "a second program", and under "Not done" that no second
  computation by unshared code exists. It claims no more than that.
- The decisive script: standard library only, 66 seconds here, exit 0.
- Literature: marked "Recalled from memory, not read here".

## 6. What stands

1. **No subgroup of finite index of either flat group has six special points.** The number is 0 when the subgroup
   holds no x -> -x, and otherwise 8, 4, 2, 4, 2 by its point group (-1; 2/m; mmm; -3; m-3). By an argument at every
   index; and by count on every class of subgroups to index 48 and 32, made by two programs that share no code and,
   to index 36 and 24 and to 16 and 14, by GAP in two ways.
2. **The plan's first expectation failed,** and the page says so: covers of three ticks do not triple the count.
3. **Half the special points is the number of constant forms of even less odd degree on every reversing cover of
   both groups,** and that number is 1 + the number of directions every turn of the cover keeps. It is so because
   in neither group does a half turn or a mirror fix a point; the groups C 2/m and P -6, where a mirror passes
   through special points, have six special points and count two.
4. The symmetries: 2 for the tick's group, 24 for three ticks' group. The covers that are normal and kept by every
   symmetry. The counts of covers kept up to conjugacy. The counts by lines.
5. The side look (its section 4): on no flat closed space of three dimensions is the number of constant forms of
   even less odd degree three. The argument by hand was read and is sound; the count over 68 and 38 point groups
   was made again here by other code (`hostile_side_look_out.txt`), with the same numbers.
6. The control: one planted error, caught by a named test, exit 1.

## 7. The statement of the package as it should read

*Thought with exact counts; no claim. The two flat closed runs only: the tick closed with an axis of order 3 (the
crystal group P a -3) and three ticks closed with no axis (its subgroup of index 3 generated by a, b and T T T). A
cover is a subgroup of finite index, up to conjugacy.*

1. Every cover of either has 0, 2, 4 or 8 special points: none if it holds no x -> -x; otherwise 8 if it holds no
   turn, 4 if its turns are one half turn or the thirds of a turn about one axis, 2 if it holds three half turns.
   Six does not occur at any finite index. Reason: a special point is the centre of an x -> -x of the cover; these
   centres are 8 classes modulo the cover's shifts; no half turn of either group fixes a point; a third of a turn
   keeps two of the 8. Counted as well on all 172 and 1411 covers to index 48 and 32.
2. So the plan's expectation that covers of three ticks triple the count failed. A cover of order 3 of three ticks
   has two special points again.
3. Half the special points equals the count of constant forms of even less odd degree on every reversing cover: 4,
   2, 1, or 0. Three does not occur, and by that count it occurs on no flat closed space of three dimensions.
4. There is no cover with six to single out. Covers that a rule without a number and without a chosen direction
   does reach: over the tick, its own space (2 special points), three ticks' space (2), the subgroup of T and the
   shifts (4; the only cover of index 4; four conjugate subgroups), the three-torus over -1 (8); over three ticks,
   its own space (2) and the three-torus over -1 (8). Halves: 1, 2, 4. Which definitions "name a number" is a
   judgement and not a computed fact.
5. The three parities are three different lines on a cover exactly if its point group tells the three axes apart.
   With special points that is the covers with three half turns and -1: two special points; 71 over three ticks to
   index 32, with shifts m1, m2, m3 times the unit shifts, all odd; 11 over the tick to index 48. With -1 alone the
   three are one line (8 special points); with one half turn they are two (4). The tick sends the lines of x, y, z
   to those of y, z, x: both records together to the second alone, the second to the first, the first to both. For
   three ticks it is a symmetry outside the group, one of 24, and keeps a cover with three lines only if
   m1 = m2 = m3. For the tick it is in the group: each cover's three lines are a ring.
6. Not done: closed runs that are not flat; covers of infinite index; spaces that a closed run covers; the other
   road of P-904, matter that carries a direction.

## 8. Not done here

- The lanes that the sweep counted were not opened.
- The enumeration beyond index 48 and 32 (to 72 and 48) was made by this folder's code alone.
- The argument at all indices was read and written out twice, by hand; no machine went through it beyond its finite
  parts.
- Covers of infinite index and closed runs that are not flat were not looked at.
- The names and numbers of the crystal groups are from memory, not read here. The glides of three ticks' group were
  computed.
- Nothing outside this folder was written. No arc number, no register row.

## Files

| file | what it is |
|---|---|
| `hostile_count.py`, `hostile_count_out.txt` | this folder's decisive count, to index 48 and 32: standard library only, about 35 seconds, exit 0. First 16 hex digits of SHA-256: `c9fe4318b8c0fd0c` and `efa879a28ce895ed` |
| `hostile_count_further_out.txt` | the same script with the bounds 72 and 48 (about three minutes) |
| `hostile_compare.py`, `hostile_compare_out.txt` | the exploration's outputs against this folder's, number by number; exit 0 if all the same |
| `hostile_gap.g`, `hostile_gap_out.txt` | GAP, a second program and not decisive: the kernels from the three relators; subgroups to index 16 and 14 |
| `hostile_side_look.py`, `hostile_side_look_out.txt` | the exploration's section 4 counted again |

In `hostile_count_out.txt` the two controls at the end are what shows that the counter can return six: on C 2/m and
on P -6 it does.
