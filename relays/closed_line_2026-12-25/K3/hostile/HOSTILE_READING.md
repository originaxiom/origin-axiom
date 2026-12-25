# K3, the hostile reading

*Package K3 of `relays/closed_line_2026-12-25/PLAN.md`: whether the fields on a closed run have anything free. Two
computations were made blind to each other, in `../first/` and `../second/`. This page is the third reader's. It is
data-free: nothing is compared with a measured value. 0 of 19, and nothing here changes it.*

## 0. Expectations, written before the two folders were opened

Read before this section was written: the plan (its section K3), the page of B2064 and its script
`flat_motions.py` with its kept output, the verdict lines of B1438, B1440, B1600 and B1926, and the sweep below.
Neither `../first/` nor `../second/` had been opened, and nothing had been computed.

The sweep (rule 7), last line:

`VERDICT topic-sweep /closed run|closes up|closed along|punctured.torus bundle.*(cohomology|H\^1|deform)|rigid(ity)? of the (state|closed)|H\^1 ?\(Gamma/ (full text): 18 of 1805 arcs on main match (NEGATIVE 3, PROVED 15); 2 register rows match (QUEUED 2)`

*(Added when the page was finished: the line is cut after the register rows. It goes on "; 6 other lanes match" with
the lanes' names and counts, and one of those names holds a word that rule 2 keeps out of this folder. The lanes
were counted by the sweep and not read. A wider sweep was run first, for first cohomology, deformations and Fox
calculus in general: 71 of 1805 arcs, 1 register row; read by their verdict lines.)*

Of what it returned, three arcs bear on the question. B2064, section 5 and `flat_motions.py`: on the OPEN run the
motions of flat space with T = -C and a shift, the origin apart, have dimension 3, 1, 1, 1 for a run that turns the
cube by nothing, a quarter, a third, a half (42 runs of up to 8 adds). That number is dim H^1 of the open run's group
with coefficients V. B2064's section "Seen first": one class to each parity, told by its value on l. B1926: on a
non-orientable bundle a cocycle over a character trivial on the turn has value 0 on l, and over a character twisted
by the orientation every class is free on l.

### 0.1 What I expect, by reasoning from the task alone

Notation as in the task. F2 = <a, b>, l = [a, b], psi(l) = l^-1 exactly on every odd run (L sends l to l, P sends l
to l^-1, and the number of P is odd). C is the turn of the cube, tr C = 3, 1, 0, -1 for nothing, a quarter, a third,
a half.

**E1. The runs.** Cyclic words in L and F with an odd number of F and at most 6 letters: 1, 1, 2, 2, 4, 6 of length
1 to 6, so 16. As a permutation of the cube's four diagonals L is a 4-cycle and P a transposition, so a run of N adds
with an odd number of P has the sign (-1)^(N+1). A run of odd N turns the cube by nothing, a third, or a half about a
coordinate axis; a run of even N by a quarter or by a half about an edge. How many of the 16 are half turns I do not
predict; I count it below with my own code.

**E2. Which parities a run keeps.** The turn permutes the three coordinate axes as psi permutes the three non-zero
parities. A third turn keeps none; a quarter turn keeps one, the parity of its own axis; no turn keeps all three.

**E3. All the listed W are representations.** The sign lines because the exponent 2n is even. V and S because
(-C)^(2n) = C^(2n) and C has order 1, 4, 3 for n = 1, 2, 3. I expect nothing to be dropped. A computation that drops
V or S on a run with a hand has made a mistake in the order of the lifts.

**E4. The dimensions, as a theorem and not as a table.** Split W into the part where F2 fixes every vector and the
part where it fixes none (T respects the splitting).

- On the part F2 fixes, T acts by a sign tau. The relations give (tau - psi_ab) on (f(a), f(b)), and psi_ab has
  determinant -1 and trace at least 1, so its eigenvalues are not 1 or -1: f(a) = f(b) = 0. The open run has one
  class if tau = +1 and none if tau = -1. The closed run has none in both cases (for tau = +1 the relation
  T^(2n) = 1 gives 2n f(T) = 0; for tau = -1 the value f(T) is a coboundary).
- On the part F2 fixes nothing of, every a, b acts by signs, so f -> f(l) is an isomorphism of H^1(F2; W) onto W,
  and T acts on it by -rho(T), because T^-1 l T = l^-1. By the inflation and restriction sequence the open run has
  H^1 = ker(rho(T) + 1). The relation T^(2n) = 1 asks only that the part of f(T) fixed by rho(T) be zero, and on a
  run with a hand no W of the list has both an eigenvalue 1 and an eigenvalue -1 of rho(T) on this part. So the
  closed run has the same H^1 as the open run on this part.

This gives, for every odd run with a hand, of any length:

| W | no turn (n = 1) | a quarter (n = 2) | a third (n = 3) | open run differs? |
|---|---|---|---|---|
| W0 | 0 | 0 | 0 | yes: open 1 |
| We | 0 | 0 | 0 | no |
| chi^+, each kept parity | 0 (three) | 0 (one) | none kept | no |
| chi^-, each kept parity | 1 (three) | 1 (one) | none kept | no |
| V | 3 | 1 | 1 | no |
| S | 0 | 0 | 0 | no |
| V tensor chi, each kept parity | 2 (three) | 0 (one) | none kept | no |
| S tensor chi, each kept parity | 0 (three) | 0 (one) | none kept | yes: open 1 |

dim H^0: 1 for W0; 1 for S tensor chi at every kept parity (the vector along the parity's own axis is fixed by a, b
and by C); 0 for all the others.

**E5. The first homology.** Gamma^ab is the cokernel of psi_ab - 1, of order tr psi_ab, plus a cyclic group of order
2n. It is finite on every run.

**E6. The flat fields.** (i) dim H^1(S) = 0 on every run with a hand. (ii) 24 times 0 = 0. (iii) with T -> 1:
12 times 0 + 12 times 0 = 0. With T -> the sign as well: 12 for each kept parity, so 12 on a quarter turn, 12 for
each of three parities on an unturned run, and no instance on a third turn. So "every one of (i), (ii), (iii) is
zero" depends on whether the second form of (iii) is counted: without it, on every run; with it, only on the third
turns, where there is no parity to place the sign on.

**E7. The plan's test.** The plan says the statement "nothing free" fails on any run where one of the line's own
bundles has a non-zero dimension. V is one of them and I expect dim H^1(V) of 1 or 3 on every run. So I expect
"nothing free" to fail on EVERY run, by V, and a result that reports it as holding anywhere to be wrong or to have
left V out of the sentence.

**E8. What is not new.** The V row is the open run's number, which B2064's `flat_motions.py` already prints
(3, 1, 1). The chi^- row is B1926's statement (every class twisted by the orientation is free on l). I expect a
careful result to say that the closing changes only W0 and S tensor chi, and that every non-zero dimension is
inherited from the open run.

**E9. A consistency rule I will test the tables against.** Counting cells of the closed space with their groups
(two special points with the group T generates, an axis between them with the group T T generates when n > 1, the
rest free), and using duality with the orientation sign, the alternating sum for W is 2 dim W^T - dim W^(TT) when
n > 1 and tr rho(T) when n = 1. For S that reads h^1(V) - h^1(S) = 3, 1, 1; for chi^-: h^1(chi^-) - h^1(chi^+) = 1.
(Derived here, from memory of the standard cell count; not read anywhere.)

### 0.2 Where I expect a mistake, if there is one

1. The order of the lifts: C must be the product of the letters' lifts in the order that carries psi, not any matrix
   that conjugates the signs correctly (those differ by a half turn about a coordinate axis, which changes the class
   of the turn and the closed group).
2. dim H^0 of S tensor chi forgotten (it is 1), which would shift that column by one.
3. A sentence that reads the V number as a way to move a gauge field. V is not the adjoint bundle of any of (i),
   (ii), (iii): the adjoint of V as a flat O(3) bundle is S. dim H^1(V) counts motions of flat space with linear
   part V (B2064's "shadow"), and by duality it is the dimension of H^2 of S.
4. A sentence wider than "infinitesimal": for chi^- a non-zero class is a map of the group onto the infinite
   dihedral group, so there the deformation exists to all orders, and the 12 is a tangent space at a point with a
   stabiliser, not 12 inequivalent fields. I will check both.
5. The control: an open-run comparison that only looks at the trivial line cannot fail for the other bundles.
6. Kept outputs with floats, since the lifts contain a square root of two.

### 0.3 How section 0 came out (added at the end)

- E1 to E9 came out as written, on every run: 16 words, 11 with a hand (the 5 half turns were not predicted, only
  counted); the parities kept; nothing dropped; every cell of the table of E4, open and closed; dim H^0; the first
  homology; (i), (ii), (iii); the plan's test failing through V on every run; the closing changing only W0 and
  S x chi; the count at the special points on 76 of 76 bundles.
- Of the mistakes looked for in 0.2: the order of the lifts is right in both (tested by both, 16 of 16); dim H^0 of
  S x chi is 1 in both; both say that V is not an adjoint bundle of the list; neither keeps a decimal point. Two
  were found in another shape: the 12 (finding 2) and a control (finding 4).
- Not expected: that both computations would carry the argument of E4 and the infinite dihedral group themselves;
  and that bundles which are not on the list have room on most of the closed runs (finding 1). Section 0 has
  nothing on bundles off the list.

## 1. What was done to look

In this order. Nothing in the repository was written outside this folder; the hashes of every file of `../first/`
and `../second/` were taken before and after, and are the same.

1. Section 0 was written. Then `own_affine.py` was written and run, still before the two folders were opened: the
   whole table by this reader's own code (each relator multiplied out in the affine group of W with unknown shifts,
   ranks with fractions). It gave the table of section 0.1 on every run, 0 comparisons failed.
2. Both folders were opened and read whole: the two RESULT pages, every script, every kept output, both tables.
3. Every script of both folders was run on a copy outside the repository: the two decisive scripts, the two controls,
   and the ten other python scripts and the first's GAP program. Each printed its kept output byte for byte. The
   decisive scripts and the controls were run again in place by `own_controls.py`, with python's -B.
4. The two tables and this folder's were compared cell by cell (`compare_tables.py`).
5. Checks by routes neither computation used: `own_count.py`, `own_first_order.py`, `own_lowindex.py` (GAP),
   `own_outside_list.py`, `own_snappy_tie.py` (SnapPy). Section 4 says what each is and what it gave.
6. The sources the two pages cite were opened where a number rests on them: B2064's `flat_motions_out.txt`,
   `larger_runs_out.txt`, `crystal_group_out.txt`, `euler_number_out.txt`; the verdict line of B1260; register row
   P-635. Each number cited is the number at the source.
7. The hard rules were looked for in every file of both folders (section 5).

`own_affine.py` turned out to be the route of `../first/crosscheck.py` (relators multiplied out in the affine group).
It was written without sight of it and is a third code for the table; it is not counted below as a new route.

## 2. The two results, item by item

| item | first | second | own | the same? |
|---|---|---|---|---|
| the runs: 16 cyclic words, 11 with a hand, 5 half turns left out (LLLF, LLFFF, LLFLFF, LLFFLF, LFFFFF) | yes | yes | yes | yes |
| the order of the lifts: later letters on the left on 16 of 16, the other order on 6 | yes | yes | yes | yes |
| the matrix C of each of the 16 runs | printed | printed | computed | the same matrix, 16 of 16 |
| the class of the turn and n of each of the 11 | yes | yes | yes | yes |
| the group made abelian, each of the 11 | invariant factors | as Z/k + ... | invariant factors | the same groups |
| bundles tested on the three relators; dropped | 76; 0 | 76; 0 | 76; 0 | yes |
| dim H^1, 176 cells (100 of them "-") | `h1_table.tsv` | `h1_table.tsv` | `own_h1_table.tsv` | 176 of 176 |
| dim H^0, 176 cells | `h0_table.tsv` | `h0_table.tsv` | `own_h0_table.tsv` | 176 of 176 |
| (i), (ii), (iii) with T -> 1, (iii) with T -> the sign | 0, 0, 0, 12 on 8 pairs | the same | the same | yes |
| all of (i), (ii), (iii) zero | the five third turns | the five third turns | the same | yes |
| the open run on three runs | F, LLF, FFF | F, LF, FFF | all 11 | the same numbers where they overlap |
| what the closing changes | W0 and S x chi, by its argument (steps 5, 6); closed at most open on 76 of 76 | W0 and S x chi, 11 of 11 | W0 and S x chi, 11 of 11 | yes |

No cell, no axis and no group differs. The differences are these.

1. **The method.** The first computes by Fox calculus, as the task says. The second says "The method (no Fox
   calculus)" and computes free ranks of subgroups of the finite image and a character. The numbers are the same.
2. **The three open runs.** F, LLF, FFF in `../first/decisive.py` (no quarter turn among them; its
   `open_run_control.py` has all 16). F, LF, FFF in the second.
3. **The layout of the tables.** The first has a column "turn" between the run and n, writes the group as "2,4" and
   puts the three V x chi before the three S x chi. The second has no such column, writes "Z/2 + Z/4" and puts
   V x chi and S x chi side by side for each parity. The names of the columns differ (chi01+ and chi(0,1)+,
   V\*chi01 and Vxchi(0,1)).
4. **How far beyond the list.** The first: the 65 further runs with a hand of 7 to 10 adds and the axis 3 n, by Fox
   calculus. The second: all 124 odd runs of at most 10 adds, open, and the 76 with a hand closed, by its route 1
   (route 2 to 8 adds); no other axis. Both give the row of the turn everywhere. So does `own_affine.py`, with the
   axes 3 n and 5 n.
5. **The state on the two-sided cover.** The first says that (i) "uses T" and that on the two-sided cover the same
   algebra has dimension 1, or 3 on FFF. The second gives the cover's first homology only and does not say it. The
   first is right: `own_first_order.py`, part 1, finds 1, 1, 1, 3, 1, 1, 1, 1, 1, 1, 1 in the quaternions.
6. **The step past first order.** The first: one generator X = E_14 - E_41 in the 5 x 5 matrices at the angle of
   cosine 3/5. The second: the group of pairs (m, s) and the plane's turns and mirrors. The whole-number cocycles
   agree up to sign: (x, y) = (1,-1), (1,-1), (0,1), (1,0), (2,-3), (1,-1), (2,-5), (1,-1).
7. **Sentences only one of them has.** The second: the free rank of the kernel of Gamma -> G, and that the plan's
   explored note "is accounted for" (finding 1). The second: that V as a flat O(3) field cannot be moved, and the
   O(4) field V + W0. The first: three patterns counted over the 76 bundles (finding 8).
8. **The controls.** The first plants a wrong Fox rule. The second leaves the closing relation out (finding 4).
9. **What the decisive script asserts.** The first asserts its method and prints its results. The second compares
   with a table filed inside the script (finding 5).
10. **The plan's own slips.** The second names two (finding 9 and section 8). The first names none.

## 3. Findings

Each: where; the words; what is wrong; how it is known. None of them changes a number of the table.

**1. The plan's explored note is not "accounted for".** *Unsupported, and too wide.*
Where: `../second/RESULT.md`, "The expectation of PLAN.md, and how it came out", last item.
Words: "The plan's explored note, that small-index subgroups have infinite first homology, is accounted for: the
kernel of Gamma -> G has free rank 3 or 1, and all of it is the shifts of the shadow in flat space."
What is wrong: every bundle of the list factors through G. The kernel K of Gamma -> G accounts for the free rank
of a subgroup H only as far as the subgroup H K with the same image in G has it. On 7 of the 11 runs there are
subgroups of small index whose free rank is larger than that, and on the third turns LLF, LLLLF, LFLFF they begin at
a smaller index (3, 5, 3) than any subgroup with infinite first homology that contains K (6).
How known: `own_lowindex.py` (GAP, every subgroup of index at most 8 up to conjugacy). Of the subgroups with
infinite first homology, 446 do not contain K, and 378 of these have a larger free rank than H K: on LLF, LFFF,
LLLLF, LFLFF, LLLLLF, LFLFLF, LLLFFF. On LLF the subgroup of index 3 has free rank 1 and H K, which is the whole
group, has 0. On F, LF, FFF and FFFFF no subgroup of index at most 8 has such an excess, so there the sentence
holds as far as was looked. `own_outside_list.py` names one bundle behind the excess: where a character of F2 with
values in Z/m is turned into its negative by psi, a, b -> shifts of Z/m and T -> the mirror is a map onto a
dihedral group, and each plane of it has dim H^1 = 1 on the closed run as on the open one. Such planes exist on 8
of the 11 closed runs (LLF, LFFF, LLLLF, LFLFF, FFFFF, LLLLLF, LFLFLF, LLLFFF; m divides tr psi_ab; on FFFFF m = 11,
beyond the index GAP was asked for), and on LLF this is the subgroup of index 3.
So the plan's question, whether the bundle with room "is one the line uses", has the answer: V is, on every run, and
on 8 runs so are bundles that are not on the list.

**2. The 12 is a tangent space at a field that 12 dimensions of gauge still keep; the fields that differ have 2
parameters. And what both leave undecided is decided by their own formula.** *Overstated if read as 12 free numbers.*
Where: `../first/RESULT.md`, "(iii)" and "One step beyond first order"; `../second/RESULT.md`, "One step past the
infinitesimal".
Words, first: "With T -> the sign it has 12 first-order motions, one for each generator of SU(5) that the sign matrix
turns over." "So each of the 12 directions, taken alone, is the start of a family of flat fields. Whether the 12 can
be moved together is not decided."
Words, second: "So each single one of the 12 directions is the tangent of an actual family. Whether the 12 together
form a smooth piece of dimension 12 is not decided."
What is wrong: (a) each script multiplies out ONE direction (the first X = E_14 - E_41; the second one plane, and in
the group of pairs, not in 5 x 5 matrices); "each of the 12" is said, not computed. It is true. (b) The 12 can be
moved together: for ANY involution s' conjugate to s = diag(1,1,1,-1,-1), g -> (s' s)^z(g) s^[chi(g) = -1] is a flat
SU(5) field, and the s' form a space of 12 dimensions whose tangent at s' = s is all 12 directions. (c) The sign
field is kept by a group of dimension 12 (the unitary matrices that commute with s). It acts on the 12 directions,
and the orbit of a direction with no special form has dimension 10. Fields that differ by a gauge transformation
counted once, 2 parameters are left (the two angles between the old and the new plane of the sign), not 12.
How known: `own_first_order.py`. Part 2: the first-order equations in su(5) itself have 24 solutions, 12 of them
conjugations: 12 left, on 8 of 8 pairs (and 12 - 12 = 0 with T -> 1; 0 - 0 = 0 for the still field). Part 3: the
relators hold in exact fractions for two s' with no special form, on 8 of 8 pairs, and the two fields are not
conjugate (the traces of rho(l) differ). Part 4: the rank of K -> [K, X] is 10 at two X with no special form, and
two invariants of the field vary without tie on a family of two angles. Since the 24 solutions of part 2 are the
tangent of this family together with the conjugations, nothing else is tangent to the flat fields there (the last
step is the standard theorem on implicit functions, from memory).

**3. "Assumed: nothing beyond the definitions" is not so.** *Overstated.*
Where: `../second/RESULT.md`, Scope.
Words: "**Assumed:** nothing beyond the definitions. The dimensions are ranks of whole-number matrices."
What is wrong: the dimension the task defines (cocycles modulo coboundaries) is not computed anywhere in that
folder, except for the lines chi- in `dihedral_family.py`. Free ranks of subgroups are computed, and turned into
dim H^1 by three theorems that the same page lists under "from memory, not read here" (the lemma on induced
modules, the transfer, the theorem on induction from cyclic subgroups). The result rests on them.
How known: reading `../second/decisive.py`; its head says "b1(Gamma_H) = < theta, 1_H^G > (Shapiro's lemma),
dim H^1(Gamma; W) = < theta, chi_W > (transfer)". The numbers are right: they are those of the first's Fox calculus
and of two routes here that use none of the three theorems (`own_affine.py`, `own_count.py`).

**4. The second's control cannot fail on the cells that carry the finding.** *A check that cannot fail where it
matters.*
Where: `../second/RESULT.md`, "The control"; `../second/control.py`.
Words: "`control.py` runs `decisive.py --plant open`: **the closing relation T^(2n) = 1 is left out of every
group.** Then the trivial line has dimension 1, Gamma^ab is infinite, S x chi has dimension 1, and 16 of the 23
lines do not hold."
What is wrong: the planted error changes W0, S x chi and the group made abelian, and nothing else. Every cell that
is not zero in the table (V, chi-, V x chi) is the same with and without the closing relation. So the control
shows that the closing relation is used, and says nothing on a wrong coset table, a wrong character or a wrong C.
How known: `own_controls.py`, item 4. Under the planted error 7 of the 23 lines still hold, among them "V: dim H^1
= the number of directions the run's turn keeps ... on 11 of 11", "chi-: dim H^1 = 1 on 8 of the 8 kept parities"
and "(i) ... dimension 0 on 11 of 11 runs". The control exits 1, as it says. (The first's control plants a wrong
Fox rule, which moves V and S: "V = 0, S = -1" on the tick.)

**5. The first's decisive script cannot fail on its result.** *Minor; said on the page.*
Where: `../first/RESULT.md`, "The decisive script"; the head of `../first/decisive.py`.
Words: "The results are printed as they come and are not asserted."
What it means: the exit status 0 says that the method's own tests passed. It says nothing about the table.
How known: `own_controls.py`, item 3. With the names V and S exchanged in the bundles handed to the script (so that
"V" is computed with T -> +C), 0 tests of the method fail, 42 of the 60 lines differ, the tick's line reads
"V = 0 S = 1", and the exit status would be 0. The table is held by the hash of `decisive_out.txt`, which is the
hash the page gives (c0bd517b73d0ea48), and by nothing in the script. The second's script does compare with a filed
table and exits 1 on a difference.

**6. "Nothing free fails on all runs, through V" needs its other half in the same sentence.** *A label stronger
than what the number is.*
Where: `../first/RESULT.md` and `../second/RESULT.md`, "The expectation of PLAN.md, and how it came out"; and the
plan itself, K3, "That dimension counts the continuous ways the field can be moved while staying flat."
Words, first: "**"Nothing free" fails on all 11 runs,** through V". Words, second: "**It fails on all eleven
runs,** by V (1, or 3 on F F F)" and "one of the line's own bundles has room on every run. It is V".
What is wrong: by the letter of the plan's test (a non-zero dimension in one of the line's own bundles) this is
right. By its reason it is not: dim H^1(Gamma; V) does not count ways to move V, or any field of the list. V as a
flat field of three directions has S as its adjoint and cannot be moved to first order. dim H^1(Gamma; V) is the
space of shifts of the run's shadow in flat space (B2064, section 5), the number the OPEN run already has; on the
two flat closings it is the free lengths of the cell, which is package K2's "what in their shape is free". Both
pages say this, a page further on ("V is not the adjoint bundle of (i), (ii) or (iii)"; "V cannot be moved as a
flat O(3) field"). The plan's sentence is wrong for V and neither page says that of the plan.
How known: the second's own paragraph (i); `own_first_order.py`, part 1 (the state: 3 solutions, 3 conjugations);
`flat_motions_out.txt` of B2064 (3, 1, 1 on the open run).
What moves, of the fields on the list: only the sign 3 + 2 with T -> the sign, on the 6 runs that keep a parity.

**7. "(i) is zero" holds because T is kept; the second does not say so.** *Minor; an omission. The two differ here
and the first is right.*
Where: `../second/RESULT.md`, the claim and "(i)".
Words: "the state (SU(2)) cannot be moved on any of the eleven".
What is missing: on the two-sided cover of the same closed run (a, b and T T only) the state has 1 first-order
motion, 3 on FFF, and T turns each into its negative. The first says it ("This uses T. On the two-sided cover of
the closed run the same algebra has h1 = h1(S) + h1(V) = 1, or 3 on FFF").
How known: `own_first_order.py`, part 1, second half: 4 solutions and 3 conjugations (6 and 3 on FFF) in the
quaternions over Q(sqrt 2), on the cover's own presentation.

**8. Two of the first's three patterns are patterns of the list, not laws.** *Wider than what was counted, if read
as a law.*
Where: `../first/RESULT.md`, "Three patterns, counted by the decisive script and not put in".
Words: "Of each pair W, W\*We the smaller h1 is 0 (76 of 76)." "With the first pattern it fixes every row: the
classes that exist are the ones the two special points ask for, and no others."
What is wrong: both hold on the 76 bundles, as counted. Off the list they fail. The plane of finding 1 on LLF is
its own twist by We (minus a mirror is a mirror), the special points ask for 2 dim W^T - dim W^(TT) = 0, and its
dim H^1 is 1.
How known: `own_outside_list.py` (LLF, m = 3: open 1, closed 1). The identity itself (the second pattern's first
sentence) holds on the 76 bundles here too, in the form 2 dim W^T - dim W^(TT) (`own_affine.py`, section 0.1, E9).

**9. The claims stop at 6 adds; the plan's K3 asks for the runs of K2, up to 8.** *Minor.*
Where: `../first/RESULT.md`, Scope ("Reach of the computed claim: a stated list, the 11 runs"); `../second/RESULT.md`,
"For the session that reads this" ("PLAN.md's K3 says "each closed run of K2" (up to eight adds); this package was
set at 6").
What it is: the task set 6; the second says so, the first does not. Both computed to 10 adds and kept it outside
the claim. With `own_affine.py` the 65 further runs with a hand of 7 to 10 adds have been computed by three codes
(Fox calculus; free ranks of subgroups; relators in the affine group), 0 off the row of the turn. The statement can
be made for 10 adds as computed, three times inside one session.

**10. The sweeps' last lines are not all kept as printed.** *Minor, rule 7.*
Where: `../second/RESULT.md`, "Seen first": one VERDICT line cut after "6 other lanes match" (said), and "Two wider
sweeps" given as counts ("89 of 1805 arcs, 14 register rows"; "319 of 1805 arcs, 35 register rows"), not as their
last lines. `../first/RESULT.md` keeps two whole lines with one lane's name replaced (said). This page's own line
is cut as well (said in section 0). The cause is rule 2 in each case.

**11. A number of the first's second pattern is already on the record, and neither page names the place.** *Minor.*
B2064, "What it says about three": "fields on the three parities count 3 on an unturned run, the dimension of its
space, and 1 on the tick." That is the count at the special points for the three directions, the number
h1(V) - h1(S) of the first's pattern ("3 unturned, 1 otherwise"). Both pages cite B2064's section 5 for the open
run's V and not this sentence.

**12. The three open runs of `../first/decisive.py` have no quarter turn.** *Minor.* F, LLF, FFF. The quarter turns
are in `open_run_control.py` (16 of 16 runs). The second's three are one of each turn.

Apart from finding 1, no statement was found that the page's own outputs do not support. No number differs from its
source. No sign was found of a definition changed after the answer was seen: the definitions on both pages are the
task's. (The two folders are not yet under git, so there is no history to read; this rests on the pages as they
stand.) The second's change of method (finding 3) is declared in its title and changes no definition.

## 4. The checks made here, by routes neither computation used

1. **Counting, not ranks** (`own_count.py`, `own_count_out.txt`). For each of the 76 bundles every triple of shifts
   modulo p is tried (p = 3, 5, 7, 11, 13 for the lines; 3 and 5 for the bundles of dimension 3) and the three
   relators are multiplied out in the finite affine group for each. The number found is p^z and bounds dim H^1 from
   above; whole-number cocycles, tested by multiplication, with independent values on l bound it from below. The two
   bounds meet on 76 of 76 cells, at the table's numbers. Primes where the count is larger show torsion (3 for W0
   on F, 5 on LLLLF, 11 on FFFFF, as the first homology says).
2. **The gauge statements in the fields' own groups** (`own_first_order.py`, `own_first_order_out.txt`). No bundle
   W and no cocycle: the relators are multiplied out over the numbers a + e b, e e = 0, in the quaternions over
   Q(sqrt 2) and in the 5 x 5 matrices, and the conjugations are taken away. (i): 3 - 3 = 0 on 11 of 11. (ii):
   0 - 0 = 0 on 11 of 11. (iii): 12 - 12 = 0 with T -> 1 and 24 - 12 = 12 with T -> the sign, on 8 of 8 pairs. So
   the two formulas the task gave, (i) = dim H^1(S) and (iii) = 12 dim H^1(W0) + 12 dim H^1(chi), which both
   computations took as given, come out of the matrices. Also: with the quarter phase the doublet goes round T^(2n)
   as -1 on 11 of 11 (B2064, theorem 1), so the state is a representation of Gamma(run, n) through its adjoint only.
3. **The 12 moved together, and counted gauge apart** (`own_first_order.py`, parts 3 and 4): finding 2.
4. **Every subgroup of index at most 8** (`own_lowindex.py`, GAP, a second program): finding 1. 446 subgroups with
   infinite first homology do not contain the kernel of Gamma -> G; 378 have a free rank that bundles through G
   cannot give.
5. **Bundles off the list** (`own_outside_list.py`): finding 1. And in `own_affine.py`: on a quarter turn the plane
   of the two parities that the run exchanges (T T = 1 on it; the second lists it under "not done") has dim H^1 = 1
   on the open run and 0 on the closed run, on 5 of 5. So off the list the closing removes a third thing.
6. **A tie to the closed spaces themselves** (`own_snappy_tie.py`, SnapPy, a third program). Both pages take from
   the plan that Gamma(run, n) is the group of the closed run, and tie it to the record on two runs. Here SnapPy
   builds the two-sided cover of each of the 11 open runs, fills along n times the curve T T, and gives the first
   homology: the same as that of the kernel of the orientation sign in Gamma(run, n), on 11 of 11. This is first
   homology only. It does not show that the groups are the same.
7. **The lines of the list are all the lines** (`own_affine.py`): the sign characters of the 11 groups, counted
   from the first homology, number 27; We and the kept parities with both signs of T number 27.
8. **The argument for every run was read.** The first's seven steps and the second's "reason" are the argument of
   section 0.1, E4, of this page, which was written before either was opened. Each step of both holds as written.
   Step 4 of the first (tr M at least 1) is sound: a matrix without negative entries, of determinant -1 and trace 0,
   is the exchange, and an add raises the sum of the entries. It is an argument by hand read by one more reader
   inside the same session, and computed to 10 adds by three codes; it is not more than that.

## 5. The hard rules, in every file of both folders

Looked for with grep over all 18 files of `../first/` and all 18 of `../second/`.

- The five words of rule 2, in any case: none. Both pages write around one lane's name in the sweep's line, and say
  so.
- Paths that start at the machine's root: none. Each script finds its folder from its own file.
- The words of rule 2 for "checked by another": the first's two VERDICT lines carry a lane's name that begins with
  the first six letters of one of them, and the second names the folder in which B2064 keeps its scripts, whose
  name begins the same way; neither is a statement that something was so checked. The pages say "Computed three
  ways inside this folder (one session; not a check by another seat)" and "No other seat has read it".
- Measured values: none; no number of the Standard Model is computed. SU(5), 24 and 12 are a group and its
  dimensions.
- Kept outputs: 14 files `*_out.txt` and 4 tables `.tsv`; no `.log`. No decimal point in any of them; every number
  is a whole number or a fraction. Each was made again here, byte for byte.
- The decisive scripts use the standard library only, run in 11 and 3 seconds here, and exit 0. The controls
  exit 1.
- Names: of theorems and methods only (Fox, Shapiro, Artin, Weil with a year, Wang, Reidemeister and Schreier), as
  the record's own pages have them, each under "from memory, not read here".
- "0 of 19" is on both pages. Both say what was not done.

No breach was found.

## 6. What stands

- The table: 176 cells of dim H^1 and 176 of dim H^0, the axis and the first homology of each of the 11 groups. By
  Fox calculus (first), by free ranks of subgroups and a character (second, with GAP), by relators in the affine
  group (first's own second code, and here), and by counting triples modulo p (here).
- No bundle of the list fails a relator of Gamma(run, n). None is dropped.
- (i) = 0 and (ii) = 0 on 11 of 11; (iii) = 0 with T -> 1 and 12 with T -> the sign on 8 of 8 pairs; all of them
  zero on the five third turns, where no parity is kept. Also out of the quaternions and the 5 x 5 matrices
  themselves.
- The closing removes the class of W0 and that of S x chi and nothing else on the list.
- The row depends on the turn only, to 10 adds and at the axes 3 n and 5 n.
- The plan's expectation "zero for the trivial bundle on every closed run" held. No expectation of the plan failed
  and was passed over.
- That a class of a line chi- is a map onto the infinite dihedral group, and that the sign field with T -> the
  sign really moves.

## 7. The statement of the package, as it should stand

**K3.** Gamma(run, n) = < a, b, T | T a T^-1 = psi(a), T b T^-1 = psi(b), T^(2n) = 1 >, for the 11 odd runs of at
most 6 adds that have a hand, n the least axis: n = 1 for FFF; n = 2 for LF, LFFF, LLLLLF, LLLFFF, LFLFLF; n = 3
for F, LLF, LLLLF, LFLFF, FFFFF. That this is the group of the run closed along T T is taken from B2064 and not
shown; the first homology of its two-sided cover is that of the closed space as SnapPy fills it, on 11 of 11.

1. Every bundle of the list is a representation of Gamma(run, n): 76 in all, none dropped. The lines of the list
   are all the real lines of these groups.
2. dim H^1(Gamma(run, n); W) is 0 for the trivial line, the orientation sign, every kept parity with T -> +1, the
   state's algebra S, and S times a kept parity. It is 1 for every kept parity with T -> -1 (8 pairs of a run and
   a parity: LF, LFFF, LLLLLF, LLLFFF, LFLFLF once each, FFF three times). For V it is the number of directions the
   run's turn keeps: 3 on FFF, 1 on the ten others. For V times a kept parity it is 2 on FFF and 0 on the quarter
   turns. dim H^0 is 1 for the trivial line and for S times a kept parity, 0 for the others. The first homology is
   finite on all 11.
3. The same row, by the turn alone, on the 65 further runs with a hand of 7 to 10 adds and at the axes 3 n and
   5 n (computed; outside the list of 11). An argument by hand gives it for every odd run with a hand.
4. On the open run the numbers are the same except the trivial line (1) and S times a kept parity (1). Every
   non-zero number of the closed run is the open run's.
5. As flat fields, to first order, gauge apart:
   (i) the state: 0 on all 11, as long as the turn of orientation T is kept. On the two-sided cover it has 1
   first-order motion, 3 on FFF.
   (ii) the still SU(5) field: 0 on all 11.
   (iii) the sign of type 3 + 2 on a kept parity: 0 with T -> 1, on 8 of 8 pairs. With T -> the sign as well the
   tangent space has dimension 12, on 8 of 8 pairs; the field really moves, in a family of 12 parameters, of which
   2 are left when fields that differ by a gauge transformation are counted once.
   All of (i), (ii), (iii) are zero on the five third turns, which keep no parity to put the sign on. With (iii)
   taken with T -> 1 only, on all 11.
6. V. Its number is not a motion of a field of the list. V as a flat field of three directions has S as its
   adjoint and cannot be moved to first order. dim H^1(Gamma; V) is the space of shifts of the run's shadow in flat
   space, which the open run already has (B2064, section 5); on the tick's crystal and on the closing of FFF it is
   the 1 and the 3 free lengths of the cell.
7. The plan's test. By its letter, "nothing free" fails on all 11 runs, through V. By its reason, a field of the
   list can be moved only in (iii) with T -> the sign, on the 6 runs that keep a parity; the plan's sentence that
   the dimension counts the ways the field can be moved is not true of V.
8. The list is not all. On 8 of the 11 closed runs a plane on which a and b turn and T is a mirror (through a
   dihedral image) has dim H^1 = 1, and on 7 of the 11 GAP finds subgroups of index 3 to 8 with a free rank that the
   list's bundles cannot give. On F, LF and FFF none was found up to index 8 (nor on FFFFF, whose plane sits at
   index 11). Which finite bundles have room, all told, is not answered.

Infinitesimal throughout, except for the lines chi-. Computed more than once inside one session and read
hostilely inside the same session; no other seat has read it. 0 of 19.

## 8. Found on the way, outside the package

- PLAN.md, "Explored before this page" and K2: "add, add, tick (axis 2)". With the conventions fixed for these
  packages L L F turns the cube by a third and its least axis is 3 (all three computations); the run of two adds
  with the axis 2 is L F. One of the two is meant, and the page does not say which.
- PLAN.md, the same paragraph: "the eleven odd runs of up to five adds". There are 10 cyclic words of up to five
  adds, 8 with a hand; 11 is the number with a hand of up to six. (The second names this.)

## 9. Not done by this reading

- No proof was read by anyone outside the session. The argument for every run is by hand.
- That Gamma(run, n) is the group of the closed space was not shown; the tie of section 4, item 6, is first
  homology only.
- The bundles off the list were looked at in one family (the dihedral planes) and through GAP's subgroups of index
  at most 8. No list of all finite bundles with room was made.
- Nothing beyond first order for the state on the two-sided cover. No obstruction class was computed; for (iii)
  the family was shown instead. (A class of V, or of a dihedral plane, is itself a map of the group into the
  motions of a flat space; there is no further order to ask for.)
- The half turns, the closing along l, even multiples of the axis: not looked at.
- The scripts of the two folders were run on this machine only. That the kept outputs come out the same on another
  machine rests on their holding whole numbers and fractions only.
- `own_lowindex.py` takes four minutes and needs GAP; `own_snappy_tie.py` needs SnapPy, which chooses the curve T T
  with floating numbers. Neither is decisive. This folder's decisive check is `own_count.py` with `own_affine.py`
  (standard library and numpy, under a minute, exit 0).

## 10. Files of this folder

- `HOSTILE_READING.md`, this page.
- `own_affine.py`, `own_affine_out.txt`, `own_h1_table.tsv`, `own_h0_table.tsv`: the table by relators in the affine
  group, the closed formula of section 0.1, the count at the special points, 10 adds, the axes 3 n and 5 n, the
  plane of the exchanged parities.
- `own_count.py`, `own_count_out.txt`: the table by counting triples modulo p.
- `own_first_order.py`, `own_first_order_out.txt`: (i), (ii), (iii) in the quaternions and in the 5 x 5 matrices;
  the 12 together; 2 parameters gauge apart.
- `own_outside_list.py`, `own_outside_list_out.txt`: the dihedral planes.
- `own_lowindex.py`, `own_lowindex_out.txt`: GAP, every subgroup of index at most 8.
- `own_snappy_tie.py`, `own_snappy_tie_out.txt`: SnapPy, the two-sided covers.
- `compare_tables.py`, `compare_tables_out.txt`: the three tables and the 16 matrices C, cell by cell.
- `own_controls.py`, `own_controls_out.txt`: the two decisive scripts and the two controls run again; what each can
  catch.
