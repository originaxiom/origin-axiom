# K2, first computation: which spaces the closed runs are, and what in their shape is free

*Package K2 of the plan in this relay's `PLAN.md`, the "first" computation. Made inside one session; the "second"
computation of the same package is in another folder, which this one did not open. Data-free: nothing is compared
with a measured value. 0 of 19, and nothing here changes it.*

## The claim

Of the 42 classes of odd runs of up to eight adds, 28 have a hand. Closed along T T with the least axis, **23 of
the 28 are hyperbolic and 5 are not**: F (axis 3) and F F F (no axis) are flat, L F (axis 2) is a Sol orbifold,
L L L L F F F (no axis) is Seifert with geometry H2 x R, and L L L L L F (axis 2) has no geometric structure: its
cyclic cover is two Seifert pieces glued along a torus. **The five are exactly the closings whose curve T T has length times
axis at most 6** (largest 4.310755; least among the hyperbolic ones 6.066659).

Free numbers of the shape, the unit apart: 0 for each hyperbolic closing (Mostow's rigidity theorem, cited, not
proved here); 0 for F; 2 for F F F; 1 for L F; 2 for L L L L F F F; not defined for L L L L L F.

## Scope

- **Object:** the closed space of a run, the orbifold with group Gamma(run, n), n the least axis; computed on its
  two-sided cover, and for the five exceptions on the group itself.
- **Reach:** a stated list, the 42 classes of cyclic words in L and F with an odd number of F and at most 8
  letters L in all, one for each class under rotation, primitive or not. Nothing is claimed for longer runs or
  for larger axes. Two families are derived by hand for every length and traced only at their members in the
  list; they are remarks, not part of the claim.
- **Assumed:** that SnapPy's bundle `b++` + w is the two-sided cover (compared below, not proved by a
  triangulation-free argument); the cited theorems named under "How each statement was reached".

## Definitions

- F2 = < a, b >, l = a b a^-1 b^-1. L: a -> a, b -> b a. P: a <-> b. F = L P. A run is a cyclic word in L and F
  with an odd number of F; "adds" is its number of L, counting the one in each F; "swaps" its number of F.
- psi: start from x, y = a, b and apply each letter's substitution in order to the current x, y; psi(a) = x,
  psi(b) = y. For F: psi(a) = b, psi(b) = a b. psi(l) = l^-1 as words on every run (computed on all 42).
- Gamma(run, n) = < a, b, T | T a T^-1 = psi(a), T b T^-1 = psi(b), T^(2n) = 1 >.
- The common point: a -> i, b -> j. Lifts u_L = (1 - i)/sqrt2, u_P = (i + j)/sqrt2. The run's lift U is the
  product of its letters' lifts **with the last letter leftmost**; then U rho(x) U^-1 = rho(psi(x)) for x = a, b
  (computed exactly on all 42). |tr U| = 2, sqrt2, 1, 0: the cube is turned by nothing, a quarter, a third, a
  half. A run has a hand unless it is a half turn. Least axis n = 1, 2, 3 (B2064, theorem 1).
- The two-sided cover: the bundle `b++` + w in SnapPy, w the word in L and R of the run done twice with the
  letters exchanged after each P. The longitude is the slope whose filling has first Betti number 1. The slope
  of T T is the primitive slope that meets the longitude once and whose translation is perpendicular to the
  longitude's. The two-sided closing is the filling by (n p, n q). Its cyclic cover of degree n is the manifold
  `b++` + w^n filled along its own perpendicular slope; its group is < a, b | x = psi^(2n)(x) >.
- "Length of T T": on the maximal cusp of the two-sided cover. "Closed volume" and "first homology" in the
  table are those of the two-sided closing; the run's own closed space has half the volume, and its own first
  homology is a further column.

## Seen first

- **Swept** (with `--refs --full`): `VERDICT topic-sweep /(odd run|closed run|run).{0,80}(clos(ed|ing|es)).{0,80}(hyperbolic|Seifert|flat|Hantzsche|volume|rigid)|Mostow.{0,80}(clos|run|fill)|(length of T T|turn done twice).{0,80}(fill|clos|six)|punctured.torus bundle.{0,60}(fill|clos|exceptional)/ (full text): 8 of 1805 arcs on main match (NEGATIVE 2, PROVED 6); 1 register rows match (DONE 1); 6 other lanes match`
  and then the six lanes with their counts of files: agy-002/verify 21, agy/qhc-listening-2026-12 22,
  chat1/web-seat 19, the assistant session of 2026-12-20 22, this session's branch 27, sm/cards 22 (shared pages
  of the record; no lane was read for content).
- **What the record has.** B2064: the two closings; the least axis; the tick closes into the crystal P a -3;
  three ticks close into the manifold of Hantzsche and Wendt; its script on the flat motions counts the same 42
  classes with the same split 2, 14, 12, 14; its script on the six unturned runs of up to nine
  adds gives the volumes of F F F and L L L L F F F as 0 and the other four as hyperbolic, with the same length
  3.0000 and 3.5627 as here. B286, B287, B288 and B740 are about manifold fillings of the figure-eight's
  complement (the tick's two-sided cover) along other slopes; none asks for the closings along T T. Register row
  P-902 is the question B2064 answers. No arc has this census.
- **This relay's plan** (before this run, unsealed): zero volume for the tick, for L L P and for three ticks
  among the runs of up to five adds; Regina's names for the closings of three ticks and of L L L L F F F.
- **Literature, from memory, not read here.** Mostow (1968; the book of 1973 for lattices with torsion): a
  closed hyperbolic orbifold of dimension 3 is fixed by its group. Agol, and Lackenby (2000): a filling of a
  manifold along a slope longer than 6 on an embedded cusp is hyperbolic, with Perelman's geometrisation.
  Thurston's notes, chapter 13: the space of shapes of a hyperbolic 2-orbifold has dimension
  -3 chi(surface) + 2 (cone points) + (corners); the figure-eight with cone angle 2 pi / 3 is flat. Scott (1983):
  the eight geometries; a Seifert space over a hyperbolic base with Euler number 0 has geometry H2 x R; a union
  of two twisted bundles over the Klein bottle is flat, Nil or Sol. Kulkarni, Lee and Raymond (1985), Ohshika
  (1987): deformation spaces of Seifert spaces. Boileau, Leeb and Porti (2005), Dinkelbach and Leeb (2009): a
  finite group acting on a closed hyperbolic 3-manifold acts by isometries after conjugation. Todd and Coxeter
  (1936). The International Tables' numbers 205 and 61.

## The result

**The census** (`closings_table.tsv`, one row for each of the 42 runs; `closings_snappy_out.txt`).

| turn | runs | least axis | not hyperbolic | hyperbolic |
|---|---|---|---|---|
| none | 2 | 1 | 2: F F F, L L L L F F F | 0 |
| a quarter | 14 | 2 | 2: L F, L L L L L F | 12 |
| a third | 12 | 3 | 1: F | 11 |
| a half | 14 | no hand | not closed | |

**The five that are not hyperbolic.**

| run | adds, swaps | axis n | length of T T | n x length | what it is | first homology, two-sided closing; run's own group | free, the unit apart |
|---|---|---|---|---|---|---|---|
| F | 1, 1 | 3 | 1.000000 | 3.000000 | flat: motions of space with point group of order 24, P a -3 | Z/3; Z/6 | 0 |
| L F | 2, 1 | 2 | 1.681793 | 3.363586 | Sol: Z^2 extended by a group whose element a T acts with eigenvalues -1 +- sqrt2 | Z/2 + Z/2 + Z/2; Z/2 + Z/4 | 1 |
| F F F | 3, 3 | 1 | 3.000000 | 3.000000 | flat: point group of order 8, P b c a | Z/4 + Z/4; Z/2 + Z/2 + Z/2 | 2 |
| L L L L L F | 6, 1 | 2 | 2.155377 | 4.310755 | no geometry: the cyclic cover is two Seifert pieces over the disc with two cone points of order 6, glued along a torus | Z/2 + Z/6 + Z/6; Z/2 + Z/12 | not defined |
| L L L L F F F | 7, 3 | 1 | 3.562707 | 3.562707 | Seifert, H2 x R: fibre < a^6 >, base the disc with a mirror boundary and cone points 2 and 6 | Z/12 + Z/12; Z/2 + Z/2 + Z/6 | 2 |

**The 23 hyperbolic closings.** Volume of the two-sided closing from 3.034536 (L L F, axis 3, n x length
6.066659) to 14.502760 (L F F F F F F F). The axis (the core of the filling) has a real length on every one, no
twist, from 1.006533 (seven ticks) to 4.634656 (L L L L L L F). First homology is finite on every one. SnapPy's
first solution has all tetrahedra positively oriented on 12 and some negatively oriented on 11; for each of the
23 a solution with all tetrahedra positively oriented is found on the closing or on its cyclic cover, after
retriangulation or after drilling a curve and filling it back, with the same volume and homology. SnapPy builds
a Dirichlet domain of the same volume for 15 of the 23; for the other 8 its construction failed in double
precision and was not pursued.

**The bound.** n x (length of T T) is the length of the perpendicular slope of the cyclic cover `b++` + w^n
(SnapPy, to 1e-9, on all 28), and that cover's filling is a manifold. So the six-theorem applies to the cover
as it stands; it is not claimed here for the orbifold closings. Within the census: not hyperbolic exactly where
n x length is at most 6.

**What is free, with the reason.**

- Hyperbolic: nothing but the unit. Mostow's rigidity theorem, cited.
- F, axis 3: the quadratic forms kept by the point group form a space of dimension 1. One length, no shape.
- F F F: dimension 3: three lengths, that is a unit and two shapes. If the tick's turn of the cube is asked to be
  a symmetry as well, dimension 1.
- L F, axis 2: 1. A Sol structure on a given group is fixed up to the automorphisms of Sol; those that are
  neither inner nor motions scale the plane of the torus. The area of the torus, in the unit of the transverse
  direction, is free. From memory and by hand, not computed.
- L L L L F F F: 2. The base, the disc with a mirror boundary and cone points of orders 2 and 6, has one number:
  the distance of the two cone points (by hand; the cited formula gives -3 + 4 + 0 = 1). The fibre adds its
  length and nothing else: H^1 of the group with the fibre's sign has dimension 1, of the base 0 (computed).
- L L L L L F, axis 2: the space carries no single geometry, so the count is not defined.

**Two families, by hand; remarks.** For L^(m-1) F with an axis of order 2 the cover of degree 4 has the group
< a_0, a_1 | (a_0 a_1^m)^m = a_0^-m, (a_1 a_0^-m)^m = a_1^-m >, two copies of < p, r | p^m r^m > glued along Z^2;
m = 2 is L F, m = 6 is L L L L L F. For L^(m-2) F F F with no axis the two-sided closing is the Seifert space
over the projective plane with cone points (m, 1), (m, -1); m = 2 is F F F, m = 6 is L L L L F F F. SnapPy finds
no hyperbolic structure on the next two members of each family (m = 10, 14), outside the census.

## How each statement was reached

- **Count, turns, axes, cover words, the matrix of psi psi:** exact integer arithmetic (`runs.py`).
- **Volumes, lengths, solution types, first homology of the closings:** SnapPy 3.3.2, numbers at its high
  precision, rounded to 6 places (`closings_snappy.py`). No interval arithmetic was used.
- **That SnapPy's filled bundle is the two-sided closing:** its group and < a, b, T T > of Gamma(run, n) have
  the same subgroups of index up to 4 with the same abelian invariants, in GAP, on 28 of 28; with the slope
  moved by one longitude the lists differ (`match_groups.py`). This is a comparison, not a proof.
- **Names of the five:** Regina 7.4 on the cyclic cover: `SFS [RP2/n2: (2,1) (2,-1)]` for F and F F F,
  `SFS [D: (2,1) (2,1)] U/m SFS [D: (2,1) (2,1)], m = [ 0,-1 | 1,0 ]` for L F (and two torus bundles
  `T x I / [ 5,2 | 2,1 ]`, `T x I / [ -5,-2 | -2,-1 ]` among the covers of degree 4),
  `SFS [RP2/n2: (6,1) (6,-1)]` for L L L L F F F. For L L L L L F Regina does not name the cyclic cover; it
  names a cover of degree 2 as `SFS [M/n2: (3,1)] U/m SFS [M/n2: (3,1)], m = [ 0,-1 | 1,0 ]` and finds a normal
  torus that cuts the cyclic cover into two pieces, each with first homology Z + Z/6 and group
  < g0, g1 | g0^6 g1^6 > (`name_closings_regina.py`).
- **Exact structure of the five groups:** identities traced through coset tables over the trivial subgroup,
  exact affine models, indices by coset enumeration (`certificates.py`, `shapes_exact.py`). Flat models of F
  and F F F are faithful (index 24 and 8 = size of the image modulo the lattice). The model of L F is faithful by
  a short argument by hand. The rank 2 of < a^6, b^6 > in the group of L L L L L F is by hand (normal forms in
  an amalgam).
- **GAP 4.12.1** (`groups_gap.py`): the abelian invariants of the run's group, of the two-sided closing and of
  the cyclic cover agree with the table on 28 of 28; the indices 24, 8, 8; the quotients of order 24 (small
  group 24, 13) and 8 (small group 8, 5).
- **Cited, not proved here:** Mostow's theorem; the six-theorem; the dimension formula for 2-orbifolds; the
  names of the space groups; that a group with a free abelian subgroup of rank 2 or an infinite cyclic normal
  subgroup is not the group of a closed hyperbolic orbifold.

## The expectation of PLAN.md, and how it came out

- *"All but a short list are hyperbolic."* Holds: 23 of 28.
- *"The exceptions lie among the runs whose curve T T is short (its length times the axis's order at most 6)."*
  Holds, and more: the exceptions are all of those runs.
- *"The tick's crystal has one free length and no free shape."* Holds.
- *"The closing of three ticks is flat with three free lengths, two shapes and a unit, unless the tick is asked
  to be a symmetry, which leaves the unit."* Holds: 3, and 1.
- *"The closing of L L L L F F F has a Seifert structure over a hyperbolic base and some free shape, to be
  counted."* Holds; counted: 2.
- *"The closing of add, add, tick with an axis of order 2 is not yet named."* The run with an axis of order 2
  and no hyperbolic structure is L F, in letters L L P: add, add, swap. It is a Sol orbifold. The run
  L L F has a third turn, the axis 3 and a hyperbolic closing of volume 3.034536.
- **Not in the plan:** a fifth exception, L L L L L F with an axis of order 2, at six adds. It lies in the short
  list, so the expectation does not fail on it; but it has no geometric structure, so for it the question "what
  in its shape is free" has no answer of the kind the plan expected.
- *Fails if a closing outside the short list has zero volume:* none has. *Fails if the two programs disagree on
  a member of the list:* they do not; on L L L L L F Regina names a cover of degree 2 and the two pieces, not the
  cyclic cover itself.

## The decisive script

`decisive.py`, SHA-256 `ece5d683c059cffc`; its output `decisive_out.txt`, SHA-256 `73b4541ce7a077b8`. Standard
library only (with `runs.py`, `20ce87b579be4950`, and `certificates.py`, `a826cc6c62bfe175`); a few seconds;
exit 0. It reads the kept table and recomputes: the count 42; turn and least axis of each run; the cover words;
two columns of first homology; the table's own reading of the bound; and for all five exceptions a certificate
that the group is not that of a closed hyperbolic orbifold: a free abelian subgroup of rank 3 in a faithful flat
model (F, F F F), of rank 2 in an exact affine model (L F), an infinite cyclic normal subgroup (L L L L F F F),
and the commuting pair a^6, b^6 (L L L L L F; its rank 2 is by hand).

## The control

`control.py` puts one planted error into the same checks: the tick is closed with an axis of order 2 in place of
3. The flat model no longer exists, two checks fail, exit status 1, no traceback. `python3 control.py row`
plants another: the run L L F is given a quarter turn in the table that is read; one check fails, exit 1.

## What would make the result fail

- A run of the list whose turn or least axis is other than computed (exact; the lift's order was checked on
  each run, not assumed).
- SnapPy's bundle not being the two-sided cover, or the perpendicular slope not being T T: the comparison of
  subgroups would then have differed; a difference at index above 4 is not excluded by it.
- One of the 23 not being hyperbolic: the numbers are floating point; a solution with all tetrahedra positively
  oriented was found for each, and no interval arithmetic was run.
- An error in the hand arguments: the faithfulness of the Sol model, the rank 2 in L L L L L F, the two counts
  for Sol and for the base of the Seifert closing.
- The cited theorems being misremembered.

## Not done

- No interval-arithmetic certificate of hyperbolicity; Sage is not installed here.
- The six-theorem is not claimed for orbifold fillings; only the remark on the cyclic cover is made.
- Regina did not name the cyclic cover of the closing of L L L L L F; the incompressibility of the torus it
  finds was not tested in Regina.
- The space groups' numbers 205 and 61 are read from memory against computed properties (lattice, point group,
  no half turn about an axis, no mirror); no table was opened.
- Axes of larger order (the odd multiples of the least) and runs of more than eight adds are not in the census;
  the 14 runs without a hand are listed with their cover only and are not closed.
- The figure owed (volumes against the length of T T) is not drawn; `closings_table.tsv` is its data.
- The outputs of `closings_snappy.py`, `name_closings_regina.py` and `match_groups.py` need SnapPy, Regina and
  GAP, and were made with the versions named; they came out the same on repeated runs on this machine.
- Nothing was compared with the second computation by this one.
- No physics is claimed. 0 of 19.
