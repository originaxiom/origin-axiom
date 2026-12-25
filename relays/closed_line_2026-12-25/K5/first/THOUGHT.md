# K5, first computation. No cover of the two flat closed runs has six special points: the numbers are 0, 2, 4 and 8

*Thought with exact counts, written under section 10 of the seats' page; not a claim card. A relay for main to
harvest or reject. Data-free: nothing is compared with a measured value. 0 of 19, and nothing here changes it.*

## In two lines

Every subgroup of finite index of the tick's closed group, and so of three ticks' closed group, has 0, 2, 4 or 8
special points: 0 if it holds no x -> -x, and otherwise 8, 4, 2, 4, 2 by its point group. Six does not occur, at any
index; so there is no cover to single out, and the plan's expectation that covers of three ticks triple the count
failed.

## Scope

- **Objects.** The two flat closed runs as groups of motions of R^3: the tick closed with an axis of order 3,
  G1 = < a, b, T | T a T^-1 = b, T b T^-1 = a b, T^6 = 1 > (crystal group 205, P a -3), and three ticks closed with no
  axis, G3 = < a, b, T | T a T^-1 = b a b, T b T^-1 = a b b a b, T^2 = 1 > (crystal group 61, P b c a).
- **Reach.** Two statements of different reach.
  (i) *Every case:* for every subgroup of finite index of G1 (G3 is one of them, of index 3) the number of special
  points is given by the point group. This is an argument by hand; its finite ingredients are computed (the lines
  of `decisive_out.txt` on half turns and mirrors, and on the point groups that hold -1).
  (ii) *A stated list:* every subgroup up to conjugacy of index at most 48 in G1 (172 of them, 140 with an element that
  reverses orientation) and of index at most 32 in G3 (1411, 1189 reversing), each with its special points counted in
  two ways. The plan asked for index 12 or more.
- **Assumed.** That G1 is the group of the motions below (B2064, `crystal_group.py`, PROVED on main). It is used for
  the name "the tick's closed group" only: the enumeration is made for the group of motions itself (see "The
  presentation"). To index 12 the search from the three relators of the run alone gives the same subgroups.
- **Not a claim** about closed runs that are not flat, and not a statement about what nature does.

## Definitions

- **The motions** (B2064's, with a = its B and b = its A): a = (x,y,z) -> (-x-1/2, y+1/2, -z),
  b = (x,y,z) -> (-x, -y-1/2, z-1/2), T = (x,y,z) -> (z, x, -y) for the tick, and T = (x,y,z) -> (-x,-y,-z) for
  three ticks, which is the tick's T done three times. The shifts of both groups are the whole vectors Z^3. The point
  group (the linear parts) has order 24 for the tick and 8 for three ticks.
- **A cover** is a subgroup H of finite index, up to conjugacy in the group; its space is R^3 / H. It is *reversing*
  if H holds an element that reverses orientation.
- **A special point** of H is a point of R^3 that is the only fixed point of an element of H that reverses
  orientation. The special points of the cover are the H-orbits of such points; the group of a special point is the
  subgroup of H that fixes it.
- **The constant forms** of a cover are the forms with constant coefficients that H keeps; their number in each
  degree depends on the point group of H alone. "Even less odd" is the number in degrees 0 and 2 less the number in
  degrees 1 and 3 (B2064, theorem 4 and `euler_number.py`).
- **A symmetry** of a group G of motions is an affine motion n with n G n^-1 = G, taken modulo G. It carries the
  cover of H to the cover of n H n^-1.
- **The three parities** of the two records are the three signs that the linear part of an element gives the axes
  x, y, z (a gives -, +, -; b gives -, -, +): y is the parity of the second record alone, z of the first alone, x of
  both together.

## Seen first

- **Swept** (read-only, `scripts/checks/topic_sweep.py`, with `--refs --full`), last lines:
  `VERDICT topic-sweep /six special points|special points?.{0,80}(cover|subgroup|index)|(cover|subgroup).{0,80}special points?|inversion cent(re|er)s?|P a -3|Pbca|crystal group|space group|flat manifold/ (full text): 1 of 1805 arcs on main match (PROVED 1); 0 register rows match (none); 6 other lanes match (...)`
  and
  `VERDICT topic-sweep /(cover|covering|sheet)s?.{0,60}(three ticks|closed run|closed space|crystal)|(three ticks|closed run|crystal).{0,60}(cover|covering|sheets)|low.?index subgroup|subgroups? of (finite|small|low) index|normali[sz]er.{0,40}(crystal|affine)|three.?torus over/ (full text): 7 of 1805 arcs on main match (NEGATIVE 1, PROVED 6); 0 register rows match (none); 6 other lanes match (...)`.
  (The names and counts of the six lanes are left out of both lines: one of the names holds a word that this folder
  may not carry. The lanes were counted by the sweep and not read.)
- **What the arcs are.** The first sweep returns B2064 alone, the source of the question (its section 4 and its last
  section). The second returns B2064 and six more: B2061 is the ring of three copies on the space of three ticks;
  B349 is a census of the covers of the open figure-eight space to index 6, another object; B1497 is on covers of a
  word state; B1401, B160 and B534 are on other points. A sweep that adds the usual name of three ticks' flat
  manifold returns B1414, a harvest page, and B1415, which uses that manifold's group in an orbifold of seven
  dimensions. No arc counts the special points of a cover of a closed run.
- **Recalled from memory, not read here.** The numbers and names of the crystal groups (205, 61, 174, 12, and 14 for
  the covers with four special points and a half turn). That every automorphism of a crystal group is conjugation by
  an affine motion, so that the symmetries computed here are all its outer automorphisms. That the affine
  normalisers of groups 61 and 205 are tabulated (group 200 with the cell halved, and group 206); the computation
  here agrees with that recollection. The procedure that lists subgroups of low index from a coset table. The lemma
  that counts orbits by the average number of places kept. That every finite group of whole 3 x 3 matrices lies, up to
  a change of basis, in one of two largest ones.

## The result

### 1. The count for every finite index (by hand; its finite ingredients are computed)

Let H be a subgroup of finite index of G1, P its point group, L its shifts.

1. An element that reverses orientation and has one fixed point has linear part -1, or a third of a turn turned over
   (as the tick's T has); the cube of the second is an x -> -x about the same point. So the special points of H are the points where an
   x -> -x of H sits. If -1 is not in P there are none.
2. If -1 is in P, the points where an x -> -x of H sits are one coset of L/2, so they are 8 classes modulo L, and the
   special points of the cover are the orbits of H/L = P on these 8.
3. The identity and -1 keep all 8 classes. A half turn or a mirror keeps none: it would be a motion of G1 with such a
   linear part and a fixed point, and there is none (computed: 6 such linear parts, each with a half shift along an
   axis it keeps). A third of a turn, turned over or not, keeps exactly 2: it acts on the 8 classes as an affine
   map of order 3 of (Z/2)^3; such a map keeps 8 less a multiple of 3 points, and it keeps none or as many as its
   linear part keeps vectors, which is 2 because x^3 - 1 has the root 1 once modulo 2.
4. So the number of special points is (16 + 4 t) / |P|, t the number of thirds of a turn in P:

| point group P (it holds -1) | order | how many in the tick's | special points | their groups | constant forms, degree 0, 1, 2, 3 | even less odd |
|---|---|---|---|---|---|---|
| -1 and no turn | 2 | 1 | 8 | eight of order 2 | 1, 0, 3, 0 | 4 |
| -1 and one half turn | 4 | 3 | 4 | four of order 2 | 1, 0, 1, 0 | 2 |
| -1 and the thirds of a turn about one axis | 6 | 4 | 4 | two of order 6, two of order 2 | 1, 0, 1, 0 | 2 |
| -1 and three half turns | 8 | 1 | 2 | two of order 2 | 1, 0, 0, 0 | 1 |
| -1 and the twelve turns of the tetrahedron | 24 | 1 | 2 | two of order 6 | 1, 0, 0, 0 | 1 |

**Half the special points is the number of constant forms of even less odd degree, in every row, and it is
1 + (the number of independent directions that every turn of P keeps): 1 + 3, 1 + 1 or 1 + 0.** Turns that keep
two directions keep the third, so 1 + 2 does not occur. That is why six does not.

The orders of the points' groups in the table are from the enumeration below, where each pattern occurs; the
argument by hand gives the numbers of points.

### 2. The enumeration (`decisive.py`, `tables.py`, `tables_out.txt`)

| | index up to | subgroups up to conjugacy | reversing | 0 special points | 2 | 4 | 8 | six |
|---|---|---|---|---|---|---|---|---|
| the tick | 48 | 172 | 140 | 40 | 13 | 67 | 20 | **0** |
| three ticks | 32 | 1411 | 1189 | 375 | 71 | 477 | 266 | **0** |

- The special points of each cover were counted twice, by code paths that share the coset table and nothing else:
  from the cycles on the cosets of the groups of the two special points of the whole group (a cycle is one orbit of
  H on the points above; the point is special for H if what keeps the coset reverses orientation); and in space, from
  the shifts and the point group of H read off the table, the fixed points of its turned-over elements modulo its
  shifts, and their orbits. The two counts agree on all 172 and all 1411 covers, the orders of the points' groups
  included.
- On every cover the number is the one the table of section 1 gives for its point group.
- Half the special points is the number of constant forms of even less odd degree on every reversing cover (140 and
  1189 of them), counted directly from the point group as in `euler_number.py`.
- By index, by point group, and the covers of least index for each number: TABLES 1 to 3 of `tables_out.txt`.
- A second program (GAP, `gap_second_program.g`; it shares the relators and the two words for the special points'
  groups, and has its own enumeration and its own permutation actions) gives the same seven numbers in every row of
  TABLE 1 to index 36 for the tick and 24 for three ticks (`compare_with_gap_out.txt`).

### 3. The questions of the package

**(b) Covers with exactly six special points.** None: 0 of 140 and 0 of 1189 to the indices reached, and none at any
finite index by section 1.

**(c) For each such cover: normal, kept, alone, named by a number or a direction.** There is no such cover. For the
covers that do exist, the same questions (TABLES 3 and 4):

| over | index | special points | what it is | normal | kept by every symmetry | alone of its kind at that index | what its definition names |
|---|---|---|---|---|---|---|---|
| the tick | 1 | 2 | the tick's space | yes | yes | yes | nothing |
| the tick | 3 | 2 | three ticks' space: the motions whose linear part keeps each of the three axes | yes | yes | yes | nothing |
| the tick | 4 | 4 | the motions whose linear part keeps one of the four axes of the thirds of a turn | no, 4 conjugates | up to conjugacy | yes | a direction |
| the tick | 12 | 8 | the motions whose linear part is 1 or -1: the three-torus over -1 | yes | yes | yes | nothing |
| three ticks | 1 | 2 | three ticks' space | yes | yes | yes | nothing |
| three ticks | 2 | 4 | the motions whose linear part keeps the axis x; and the same for y, for z | yes | no: the symmetry of order three turns the three into each other | no, three | a direction |
| three ticks | 4 | 8 | the motions whose linear part is 1 or -1: the three-torus over -1 | yes | yes | yes | nothing |

Over three ticks, 9 of the 1189 reversing covers are kept by every symmetry at least up to conjugacy: the two in the
table; the space's own copy with the cell three times as long each way (index 27, two special points); and six more
with eight special points, at the indices 12, 16, 20, 28, 28, 28, each the three-torus over -1 with thinner shifts
that the turn of order three keeps (TABLE 4 gives the shifts). Each of the seven beyond the table names a number:
3, 3, 2, 5, 7, 7, 7.

**(d) Is a cover with six special points singled out by a rule that names no number and no direction?** No: there is
no cover with six special points. What such a rule does single out, to the indices reached, is: over the tick, its
own space and three ticks' space, with two special points each, and the three-torus over -1 with eight; over three
ticks, its own space with two and the three-torus over -1 with eight. So the numbers a rule without a number
reaches are 2 and 8, and half of them 1 and 4.
"Half the special points" agrees with the direct count of the constant forms on every reversing cover listed.

**(e) The three parities as flat lines, and the symmetry of order three.** The parities are flat lines on a cover
when its point group is diagonal, and they are as many different lines as the point group tells apart:

| point group of the cover | different lines | special points | covers over three ticks (to 32) | covers over the tick (to 48) |
|---|---|---|---|---|
| -1 and three half turns | 3 | 2 | 71 | 11 |
| glides, no -1, and one half turn | 3 (one of them the trivial line) | 0 | 189 | 22 |
| -1 and one half turn | 2 (the line along the half turn's axis, and the other two as one) | 4 | 477 | 40 |
| glides, no -1, and no turn | 2 | 0 | 186 | 18 |
| -1 and no turn | 1 (all three are the line of orientation) | 8 | 266 | 20 |
| a point group with thirds of a turn | not lines: going round the cover turns the three into each other | 4 or 2 | 0 | 29 |

So with special points there are three different lines exactly on the covers with two special points and no third
of a turn. Over three ticks these are the covers whose shifts are m1, m2, m3 times the unit shifts, all three odd,
one cover for each such triple (71 triples with product at most 32, and 71 covers).
The symmetries of three ticks' group are 24: the 8 shifts by half a cell, each with a turn of the three axes into
each other by 0, 1 or 2 steps (TABLE 6); there is no symmetry that exchanges two axes and keeps the third. The tick
itself is one of them. A half shift keeps each line. The tick sends the lines x, y, z to y, z, x: both together to
the second alone, the second to the first, the first to both; a ring. It carries the cover with shifts m1, m2, m3 to
the one with m3, m1, m2, so it keeps a cover with three different lines only when m1 = m2 = m3: three ticks' space
itself, and at index 27 its copy three times as long each way; the other 69 go round in threes. The symmetry of
order three is an isometry only when the cell is a cube; as a symmetry of the group it is there for every cell.
The tick's group has two symmetries: the identity and the shift by half a cell in all three directions, which
exchanges its two special points.

### 4. A side look beyond the two runs (`any_flat_space.py`; not part of the question as asked)

- The constant forms depend on the point group alone. For every point group that reverses orientation, even less odd
  is 1 + p - q, with p the number of directions v that every element g sends to det(g) v, and q the number that every
  element keeps. It is 3 only if p - q = 2. If p = 3 the group is 1 and -1, and q = 0. If p = 2 the turns keep two
  directions, so the only turn is the identity, and the group is 1 and one element of order 2 that is -1 on two
  directions and reverses orientation; that element is -1, and p = 3 after all. So **on no flat closed space of three
  dimensions whose group reverses orientation is the number of constant forms of even less odd degree three.**
  Computed as well over the 68 + 38 reversing subgroups of the two largest groups of whole matrices: the values are
  0, 1, 2 and 4.
- Six special points in the plain sense do occur on flat closed spaces that cover neither run: on the crystal group
  174 (six points with groups of order 6) and on the crystal group 12 (four with groups of order 4, two of order 2).
  There a mirror passes through special points, such a point counts for less than a half, and the forms count two,
  not three. In both the sum over the special points of the share of the point's group that reverses orientation
  without being a mirror is the forms' count.
- The forms' count is the average over the point group of det(1 - g), and for g without the eigenvalue 1 that is
  the number of fixed points of the lifts of g modulo the shifts. So, by the count of orbits used in section 1, the
  forms' count is the sum of those shares on every flat closed space, and where no mirror passes through a special
  point, as on every cover of the two runs, the number of special points is twice the forms' count: 0, 2, 4 or 8.
  This last step is an argument; it was computed on the covers of the two runs and on these two groups only.

### The presentation

The search for subgroups uses the three relators of the run and ten more that the motions obey: the unit shifts
u_x = b a b a, u_y = a a, u_z = b^-1 b^-1 commute; each of a, b, T carries each of them to the shift its linear part
says; and a b a b is the shift it is. The group E so presented is the group of motions: the motions obey every
relator, so E maps onto them; the u's generate a normal subgroup N of E that is a quotient of Z^3; in E/N the images
of a and b have square 1 and commute, T carries them to words in them and has order at most 6 or 2, so E/N has at
most 24 or 8 elements; the motions have Z^3 as shifts and 24 or 8 as point group, so nothing is lost. With these
relators the search to index 48 and 32 takes about a minute. From the three relators of the run alone the search was
made to index 12 for both groups and gives the same 19 and 223 subgroups. That three ticks' closed group is the
subgroup of the tick's generated by a, b and T T T follows from the definitions: in the open group the conjugates of
T^6 by all elements are its conjugates by words in a and b, so closing the tick with T^6 = 1 and closing three ticks
with (T T T)^2 = 1 divide out the same subgroup.

## The plan's expectation, and how it came out

PLAN.md, K5: *"Covers that triple the count exist over the closing of three ticks (its special points have groups of
order 2) and not over the tick's crystal by a cover of order 3 (there the groups of order 6 become groups of order 2
and the count stays two). No rule without a number is expected to single one out."*

- **"Covers that triple the count exist over the closing of three ticks": failed.** No cover of three ticks has six
  special points, to index 32 by enumeration and at any finite index by section 1. Above a special point whose group
  has order 2 a cover has one special point for each sheet that the group's element keeps and an ordinary point for
  each pair of sheets it exchanges; the total over the two kinds is fixed by the cover's point group and is 0, 2, 4
  or 8. The control plants the expectation itself, every point above a special point counted as special, and then
  covers with six do appear.
- **"Not over the tick's crystal by a cover of order 3": held.** The tick's group has one subgroup of index 3 up to
  conjugacy, three ticks' group; its two special points have groups of order 2.
- **"No rule without a number is expected to single one out": held, but emptily:** there is none to single out.
- **"Fails as a negative if one cover with six special points is invariant under everything the run's own symmetry
  group does and no other is":** not the case; there is no cover with six.

## What this says about the three (P-904), as thought

B2064 says: three would ask for six special points. On the covers of the two flat closed runs the count is
1 + (directions kept by all turns), that is 1, 2 or 4; the cover that a rule without a number reaches beyond the run
itself is the three-torus over -1, with 4 = 1 + 3: one constant and three constant forms of degree two. The three is
there, beside the one, as B2064 already says of the parity cover; the count as B2064 makes it is four, and nothing
found here sets the one apart. A flat space does not give three by this count at all (section 4). This is thought and
no claim.

## The decisive script, the control, the hashes

- `decisive.py` (standard library only; about a minute and a half; exit 0). SHA-256, first 16 hex digits:
  `06329f0757df4eca`. Its output `decisive_out.txt` (41 lines, each starting `DECISIVE:`): `4e7aa99a56daced5`.
- `control.py` exits with status 1. The one planted error: `decisive.PLANT = True`, by which every point of a cover
  that lies above a special point of the group is counted as special in the first of the two counts. Caught by the
  comparison with the count in space; with it 25 covers "with six special points" appear to the indices 12 and 8
  (`control_out.txt`). The plan asked for no control in this package.

## What would make it fail

- A subgroup of finite index of either group with a number of special points other than 0, 2, 4, 8. The enumeration
  excludes it to index 48 and 32; beyond, it would contradict section 1.
- A fault in the enumeration that both programs share: they share the relators and the two words for the special
  points' groups. The relators are tested against the motions; the search from the three relators alone agrees to
  index 12; the 71 covers with three different lines over three ticks are the 71 triples counted by hand.
- If the tick's closed group were not the group of these motions (B2064's statement), the covers of the abstract
  group beyond index 12 could differ from those listed here.
- Another meaning of "special point": if every point above a special point is counted, or if points on mirrors are
  admitted on other flat spaces, six occurs (the control; section 4).

## Not done

- Covers of closed runs that are not flat. The count there is not touched.
- Spaces that a closed run covers (its quotients by its symmetries), covers of infinite index, and branched covers.
- The other road of P-904, matter that carries a direction.
- No second computation by code that shares nothing with the first: that is the other role of this package. The GAP
  program here is a second program for one table, and it shares the relators and two words with the first.
- Section 1 was not checked by a machine beyond its finite ingredients; its orders of the points' groups are
  read from the enumeration.
- The classical facts recalled under "Seen first" were not read anywhere.
- No arc number is taken, no register row written, nothing outside this folder changed.

## Files

| file | what it is |
|---|---|
| `decisive.py`, `decisive_out.txt` | the lines the result rests on |
| `tables.py`, `tables_out.txt` | TABLES 1 to 6 for both groups |
| `control.py`, `control_out.txt` | the failing control (exit 1) |
| `gap_second_program.g`, `gap_second_program_out.txt` | the second program, TABLE 1 to index 36 and 24 (about five minutes) |
| `compare_with_gap.py`, `compare_with_gap_out.txt` | the rows of TABLE 1 in both outputs, compared |
| `any_flat_space.py`, `any_flat_space_out.txt` | the side look of section 4 |
