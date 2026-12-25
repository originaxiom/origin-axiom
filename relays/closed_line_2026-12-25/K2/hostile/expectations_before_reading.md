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
