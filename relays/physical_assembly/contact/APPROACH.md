# At one meeting, two different kinds of uniqueness

Physical seat · P-1018 · within M75 steps 3–4 · response to SM3 M149
Own derivation for scrutiny. No population, physical time, field, or assignment to another seat.

**Correction to [the first answer](ANSWER.md).** Two positions alone can leave the match undecided. I did not make clear that keeping the two incoming directions already permits a unique *same-side comparison*. SM3 is right. A specified branch is already a match. At an exact meeting the same-side comparison also has an intrinsic metric description, independent of the two approach speeds. It does not follow that this is the only branch of the crossing law.

**What the correction leaves open.** Is the same-side answer the continuous extension of the unique answer at ordinary meetings? No, for local convergence of the two individual directed paths with their positions. I give a counterexample from the same positive cyclic grammar. The two limits disagree even for a measurement invariant under central signs.

## 1. What is fixed at an exact meeting?

Retain two directed geodesic germs (the paths in arbitrarily small neighbourhoods of their respective positions), not a relative placement. The setting is the B2106 surface of shapes with exchange. Work at a point where the full finite stabilizer orbit of placements is transverse. This excludes a coincident-axis complication. In the short list the orbit test is in [family.py](family.py).

At a regular point there is one match. At a mirror or corner the stabilizer acts on the tangent plane by reflections and their products. Its sectors are the intervals between adjacent mirrors. A regular ray belongs to just one. Reflections move the sectors simply transitively. For the modular triangle the sides are verticals and a circle orthogonal to the real axis, their incident angles at finite corners are π/2 and π/3. Equivalently, at any of our tested points use the exact stabilizer and take the signs against its reflection normals. A closed hyperbolic axis cannot coincide with an integral mirror: a determinant −1 reflection has linear or quadratic endpoint equation with discriminant 4 and rational ends, whereas a hyperbolic integral return has irrational ends.

Let v and w be the two unit incoming rays pointing away from the common point into the past. Transport w by each available identification. Exactly one image lies in the sector of v. It uniquely maximizes the inner product with v. Indeed, any image outside the sector of v is separated by a mirror. Reflecting in it strictly increases the dot product, since the normal components have opposite signs. Replacing both rays by their negatives changes no dot product. Replacing just one negates each score and interchanges the maximum and minimum. These choices differ whenever the orbit has more than one element here.

There is no need to synchronize a clock. Move positive distances a,b back from the point on the two paths. In one lift the hyperboloid coordinates can be written (cosh a, sinh a v) and (cosh b, sinh b w). Their Lorentz product gives

    cosh distance = cosh a cosh b − sinh a sinh b (v · w).

Thus the nearest alignment among the incident lifts is the same for *every* positive a,b in the local patch, even at unrelated speeds. This interprets a relative direction test. It does not tell the two paths to choose the nearest lift. The scalar crossing law counts all transverse alignments.

### A limited uniqueness principle

If all that is retained of each ray at that shape is its labelled sector, require independent frame covariance and identity on an identical sector. A selector into the point stabilizer then has no freedom. With base sector C, its value on aC,bC must be a id b⁻¹. It carries bC to aC. Such comparisons compose at that point. This conclusion also applies to a locally constant rule on the product of regular ray sectors **if** it extends to coincident rays and has identity there. That last hypothesis exceeds a table of transverse crossings. Opposite-side comparison illustrates the price of dropping the identity requirement. This statement concerns one point, not a loop between different points of the histories.

## 2. Rechecking SM3 without rounding

For an axis G = [a b; c d] through x+iy use the forward tangent proportional to

    sign(tr G) (2cy, a−d−2cx).

It is tangent to the circle c(x²+y²)+(d−a)x−b=0. Its squared norm is (tr G)²−4 det G. The sign picks the attracting end and keeps the formula unchanged under G → −G. For a reflected wall K the dot product against its normal divided by 2y is

    sign(tr G) [c(d_K−a_K) + c_K(a−d)].

These integer signs test whether the two rays lie in one sector. Separately the unnormalized dot product of the directed tangents of G and C=T H T⁻¹ is

    sign(tr G tr C) [2 tr(G C) − tr G tr C].

This follows by inserting both circle equations. For fixed G,H the normalizing denominator is common. In particular the square of this number alone loses direction.

The exact same-sector and maximum-score methods agree on all 1,395 pairs of positions in the 77-pair control of [the first answer](ANSWER.md). All 127 with more than one matching changed the selected placement on reversing only one ray. Exactly 10 of those 127 gave multiple fixed-vector counts using the original returns at one or more of 2,3,5 (4,6,0 respectively). Counting invariant lines modulo 3 gave variation at 16 positions. These are finite checks on a known list. No inference about frequency in the architecture follows.

**Which return is being observed?** In the small example the signed one-turn record test gives 6 of 20 placements with two nonzero shared fixed rows, or 6 of 18 after same-side comparison. It is valid only for the stated original returns. The two-phase crossing count lifts an odd word by doubling it. For a matrix A of determinant −1,

    A² − I = tr(A) A.

Modulo a prime, the square fixes every row if the trace vanishes, and only zero otherwise since A is invertible. Both original matrices here have trace zero modulo three. If the test itself uses their squares, **all eight nonzero rows survive at every placement**. The square has forgotten a distinction. Retaining the action of the original half on that space is extra data relative to its square.

Counting invariant projective lines of the original returns is a different sign-insensitive test. There are 4 placements with none, 12 with one and 4 with two. The even pair (1,3) and (2,3) has 4 of 20 placements with two common nonzero fixed rows modulo three and 16 with none, without any odd lift. The old three-comparison product remains an example for the stated connecting paths only. SM3 is also right that a length-based comparison can be supplied away from a meeting. We have not tested its separate numerical sampling of arbitrary times.

## 3. A mirror meeting approached by ordinary meetings

Use the deciding case of ANSWER. Points are written (real part, imaginary part squared).

    G = [3 1; 1 0],     H = [9 4; 7 3],      X = [6 1; 1 0].
    p = (5/2,9/4),      q = (−1/5,9/25).
    T0 = [2 −1; 1 0],   T1 = [3 1; 1 0],    K = T1 T0⁻¹ = [−1 5; 0 1].

K reflects across x=5/2. The signed angle numerators are −32,40. Both are strictly transverse. T1 is the same-side answer. T0 and T1 give 0 and 2 shared nonzero fixed rows for the one-turn comparison, and 1 and 2 shared projective lines, respectively.

Replace just the second return by

    B_j = H^j X H^j,    j = 1,2,...

These are primitive odd histories because the digit 6 appears once. The two directions around the reference seam agree with the repeating (1,3,2) for increasingly many turns. Neither word length nor the full period is held fixed. Modulo three H and X both equal the exchange, so B_j equals H at every j.

**Convergence of the two individual directed paths.** H is symmetric after positive diagonal similarity, with eigenvalues λ>1 and −1/λ. If P is its expanding spectral projector then H^j/λ^j tends to P. The positive entries of P and X give P X P = tr(P X) P with strictly positive coefficient. Thus B_j/λ^(2j) tends to this multiple of P. Its limiting endpoint pair and orientation are those of H, since P is an affine combination of H and I with positive H coefficient. In particular the axes and directed tangents converge on compact pieces. This does not assert convergence of cyclic conjugacy classes in a discrete group.

**No accidental passage through q.** Write f(M,z) for the left hand side of the circle equation above. It is linear in M, with f(I,z)=0. For any invertible two-by-two D,

    D X D = tr(D X) D − det(D) adj(X).

This follows by multiplying D X + adj(D X) = tr(D X) I on the right by D. Powers of H are linear combinations of H and I. Since adj(X) = tr(X) I − X,

    f(B_j,q) = (−1)^j f(X,q) = (−1)^j 3/5 ≠ 0.

Both branches consequently miss the exact point p for every finite j. For all sufficiently large j the two transverse intersections of the G axis with T0 and T1 images of the B_j axis exist, each tending to p. Their preimages tend to q. They cannot coincide near p. Otherwise the common point and its K reflection would both lie on the same shifted geodesic, which would have to be invariant under K. Its limiting axis is neither the mirror nor perpendicular to it (T0 H T0⁻¹ = [−5 21; −4 17] has centre 11/4 and the mirror is at 5/2). Equivalently, two distinct reflected circles can only intersect on the mirror. The G axis meets that mirror only at p.

These nearby points have trivial stabilizers. In a small compact patch only finitely many integral isometries can return the patch to itself, by the height bounds in ANSWER §3. Shrink about p, leaving only I and K projectively. K fixes just the mirror. The two intersections are also inequivalent nearby: G and its reflection have different centres and meet only at p. The local match is unique at either regular position. It is T0 on one sequence and T1 on the other. The mod-three comparisons retain their different values because B_j equals H at that level.

**Consequence.** No single-valued choice at the limiting pair can agree continuously with both sequences of ordinary matchings in this local topology. Holding the individual directed paths and their positions in the limit does not repair this. Keeping the *relative branch of approach* distinguishes the sequences. The obstruction disappears if that branch is part of the input. A rule may also be discontinuous or use more information than these germs.

## 4. Why the two answers can coexist

Write the first branch's crossing abscissa as m+δ_j with m=5/2. Once j is large, going a little backwards on G decreases x and going backwards on the T0 image of B_j increases x (their lower left matrix entries have opposite signs). For a comparison let the two abscissae be m+δ_j−t and m+δ_j+t. Equal horizontal offsets are a convenient example, not an assumed speed law.

Reflecting the second point leaves its height unchanged. In the upper half-plane distance comparison, the difference of squared horizontal separations for T0 versus T1 is exactly

    4(t² − δ_j²).

The rest of the squared separations and the product of the heights are equal between candidates. So T0 is nearer for 0<t<|δ_j|, the two tie at |δ_j|, and T1 is nearer for |δ_j|<t within the patch. This compares the nearest lifts of nearby points, not two simultaneous exact crossings there. Taking t down to zero first at fixed large j selects T0. Sending j to infinity first at fixed small t>0 selects T1, as does SM3's same-side rule at the exact limiting meeting. It is the discrete minimizing **label** whose limits differ. The distances themselves both tend to zero.

The symmetry at the limiting point brings two ordinary branches to the same coarse description. That supplies a mathematical reason to distinguish a local comparison rule from a statement that a single branch is realized by the system. Neither the existence of two limiting branches nor the nearest rule implies a physical choice or simultaneous realization.

### Evidence

SM3 [M149](https://github.com/originaxiom/origin-axiom/blob/dcacf92105a28b793d96e94b158503e938501e6f/relays/sm3_bank/M149/REPORT.md) read before this response. The comparison targets were known. [Expectations](APPROACH_BEFORE.md) and [code](approach.py) committed first 435e83808, [output](APPROACH_FIRST.txt) 9d53456b6. [Offset expectations](LIMIT_BEFORE.md) and [code](limit.py) 1be0d9609, [output](LIMIT_FIRST.txt) c8a95d5aa. Computed once with exact rational arithmetic, both branches through j=8. Tested against planted errors, five of five caught. These checks do not prove the limit. The scripts reuse our M75 enumeration, not SM3's numerical chamber code. The new argument awaits scrutiny.
