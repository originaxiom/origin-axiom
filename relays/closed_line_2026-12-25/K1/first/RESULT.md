# K1, first computation. How often must the tick be done to be nothing (P-908)

*One of two computations of package K1 of `relays/closed_line_2026-12-25/PLAN.md`, made inside one session. The other
is in a folder this one did not open. Written with a card's fields, for main to lift or to refuse. Exact; data-free:
nothing is compared with a measured value. 0 of 19, and nothing here changes it.*

## The claim

With T^k = 1 the tick's group G_k is the Fibonacci group F(2, k) extended by the cyclic group of order k, for every k.
It is finite at k = 1, 2, 3, 4, 5, 7, of order 1, 2, 24, 20, 55, 203, and infinite at k = 6, 8, 10, 12, each by a
certificate whose test is written out in `decisive.py` and uses no group-theory program. At k = 9 and k = 11 no certificate was found and
nothing is claimed. Of the sentences of register row P-908 one does not stand: "from seven on no end". At seven there
are 29 things and the group has 203 elements.

## Scope

- **The object:** G = < A, B, T | T A T^-1 = B A, T B T^-1 = A > and G_k = G / << T^k >>.
- **Reach:** the list k = 1 to 12. Orders, counts and structure at k = 1, 2, 3, 4, 5, 7: computed. Infinite at
  k = 6, 8, 10, 12: computed, and with one more line at every k that 6, 8 or 10 divides. Not decided: k = 9, 11, and
  every k above 12 that 6, 8 and 10 do not divide. The statement G_k = F(2, k) : Z/k is for every k (a proof by hand,
  and the same by rewriting for k = 1 to 12).
- **Assumed:** nothing, for the group theory. Which closed space G_k belongs to at even k rests in part on B2064 and on
  the literature; each place is marked.

## Definitions

- F2 = < a, b >. The tick is the substitution a -> b, b -> a b. The record writes a = B, b = A: T A T^-1 = B A,
  T B T^-1 = A. l = A B A^-1 B^-1.
- **Things:** the cosets of the subgroup < T > in G_k. Their number is the order of G_k over k, because T has order
  exactly k in G_k (A, B -> 0, T -> 1 is a homomorphism onto Z/k). The conjugates of T are counted beside them.
- F(2, k) = < x_1 .. x_k | x_i x_(i+1) = x_(i+2), indices modulo k >.
- M = [[1, 1], [1, 0]]. L_k is the trace of M^k (1, 3, 4, 7, 11, 18, 29, 47, 76, 123, 199, 322).
- **A certificate that G_k is infinite:** two permutations of N points, for B and for T (A is T B T^-1), with the
  relators of G_k closing at every point, and whole numbers on the edges of the coset graph that sum to 0 round every
  relator at every point and do not sum to 0 round one closed path at point 0. Then the stabiliser of point 0, a
  subgroup of index N, maps onto the integers, and the element the path spells has infinite order.
- The common point: a -> i, b -> j in the unit quaternions. U = (1 + i + j + k)/2 has U i U^-1 = j and
  U j U^-1 = i j, so it lifts the tick; twice its real part is 1 (a third of a turn).

## Seen first

- **Swept** (read-only, before computing): `VERDICT topic-sweep /Fibonacci group|T\^k ?= ?1|P-908|F\(2, ?[0-9k]+\)|how
  often must the tick/ (full text): 1 of 1805 arcs on main match (PROVED 1); 1 register rows match (QUEUED 1); 6 other
  lanes match`. The line goes on to name the six lanes with their file counts; the names are left out here. No lane
  was opened.
- The one arc is B1415, a harvest table with a row on "the 24 surjections" of F(2, 6) onto the quaternion group of 8
  elements (64 homomorphisms, 24 onto, recomputed on main in B1414). The row does not spell the name out; for the
  Fibonacci group F(2, 6) the count made here by other code is the same, 64 and 24 (`decisive_out.txt`, part 4).
- The register row is P-908 itself. B2064, section 5 and its script `crystal_group.py`: G_6 is the group of motions
  of flat space number 205. Its script `things_are_points.py`: the things at k = 6 are the special points of one
  kind, four to a cell.
- **Literature, from memory, not read here.** The orders of F(2, k) for k up to 5 and that F(2, 6) is infinite
  (Conway's problem of 1965 and its solutions); F(2, 7) cyclic of order 29 (Havas, 1976, by coset enumeration);
  F(2, 8) and F(2, 10) infinite (Brunner, 1974); F(2, k) infinite for k from 11 on (Lyndon, unpublished); F(2, 9)
  infinite (Newman, 1990, from a subgroup of index 152 whose abelianisation has rank 18 at the prime 5; Holt, 1995, by
  an automatic structure). F(2, 2n) is the group of the n-fold cyclic cover of the three-sphere branched over the
  figure-eight knot (Helling, Kim and Mennicke; Hilden, Lozano and Montesinos). The three-sphere with the
  figure-eight knot as an axis of order n is round for n = 2, flat for n = 3, hyperbolic from n = 4 on (Thurston's
  notes).

## The result

All numbers are in `decisive_out.txt` unless another file is named.

**(a) to (c). The groups.**

| k | G_k | order | cosets of < T > | conjugates of T | F(2, k) made abelian | how |
|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | enumeration |
| 2 | Z/2 | 2 | 1 | 1 | 1 | enumeration |
| 3 | SL(2, 3) | 24 | 8 | 4 | Z/2 x Z/2 | enumeration |
| 4 | Z/5 : Z/4, T B T^-1 = B^3 | 20 | 5 | 5 | Z/5 | enumeration |
| 5 | Z/11 : Z/5, T B T^-1 = B^4 | 55 | 11 | 11 | Z/11 | enumeration |
| 6 | infinite | | infinite | infinite | Z/4 x Z/4 | certificate, N = 6 |
| 7 | Z/29 : Z/7, T B T^-1 = B^24 | 203 | 29 | 29 | Z/29 | enumeration |
| 8 | infinite | | infinite | infinite | Z/3 x Z/15 | certificate, N = 10 |
| 9 | not decided here | | | | Z/2 x Z/38 | none found |
| 10 | infinite | | infinite | infinite | Z/11 x Z/11 | certificate, N = 11 |
| 11 | not decided here | | | | Z/199 | none found |
| 12 | infinite | | infinite | infinite | Z/8 x Z/40 | certificate, N = 6 (the one of k = 6) |

- *The finite ones.* A Todd-Coxeter enumeration written out in `decisive.py`, over the trivial subgroup and over
  < T >. Each finished table is read again by a routine that does not know the enumeration. GAP gives the same orders,
  the same cosets, the same conjugates and the same names (`explore_gap_out.txt`, part 1).
- *Their structure.* For each a model with the same number of elements in which the relators hold. G_3: the 24
  matrices of determinant 1 over Z/3 (33 homomorphisms, 24 onto). G_4, G_5, G_7: B is x -> x + 1 and T is
  multiplication on Z/p, p = 5, 11, 29, with T B T^-1 = B^r, r = 3, 4, 24; r^2 = r + 1 and r has order k modulo p.
  In G_3 the element l has order 2 and commutes with everything; the centraliser of T is < T, l >, of order 6: so 8
  cosets and 4 conjugates. In G_4, G_5, G_7 the element l is 1 and the two counts agree.
- *The certificates.* k = 6 and 12: B = [1, 0, 2, 5, 4, 3], T = [2, 4, 5, 0, 3, 1] on 6 points; the stabiliser of
  point 0 has abelianisation Z + Z/2 + Z/2 in G_6 and Z + Z/2 + Z/4 in G_12; the path A has weight 1.
  k = 8: B = [3, 5, 6, 2, 0, 8, 4, 1, 9, 7], T = [5, 8, 1, 9, 7, 2, 0, 6, 4, 3] on 10 points; Z + Z/4; the path
  A B T^-1 has weight 1. k = 10: B = [3, 6, 9, 10, 0, 8, 4, 1, 7, 5, 2], T = [0, 3, 4, 7, 9, 10, 1, 5, 6, 8, 2] on 11
  points; Z + Z/10; the path B B B A has weight 1. The actions were found with GAP (`explore_gap.g`); the check uses
  no GAP. G_k maps onto G_d when d divides k, so G_k is infinite whenever 6, 8 or 10 divides k.
  A second certificate for k = 6 and 12: in the three motions of B2064, which obey the relators, A A is the shift by
  (0, 0, -1).
- *The conjugates of T where G_k is infinite, by hand.* Let H have finite index and map onto the integers, and let K
  be a normal subgroup of finite index inside H. Then W = Hom(K, Q) is not 0. If T had finitely many conjugates, its
  centraliser C would have finite index; T fixes every element of K meet C, restriction from K to K meet C loses
  nothing, so T would act on W as the identity; so would every conjugate of T; the conjugates of T generate G_k
  (with T = 1 the relations give B = 1 and A = 1); so G_k would fix all of W, and what G_k fixes in W is
  Hom(G_k, Q) = 0, because G_k made abelian is Z/k. So T has infinitely many conjugates at k = 6, 8, 10, 12.

**(d) G_k is F(2, k) extended by Z/k. By hand.** The second relation gives A = T B T^-1; put it into the first:
G_k = < B, T | T^2 B T^-2 = B (T B T^-1), T^k >. Let E be F(2, k) extended by t of order k with t x_i t^-1 = x_(i+1);
the shift of the indices carries relators to relators, so this is a group, with the presentation
< x_1 .. x_k, t | x_i x_(i+1) = x_(i+2), t x_i t^-1 = x_(i+1), t^k >. Send B to x_k and T to t: then
T^2 B T^-2 goes to x_2 = x_k x_1, which is where B (T B T^-1) goes, and T^k to 1. Back: send x_i to T^i B T^-i and t
to T; conjugating T^2 B T^-2 = B (T B T^-1) by T^i gives x_(i+2) = x_i x_(i+1), and x_i is well defined modulo k
because T^k = 1. The two maps undo each other on the generators. QED. So F(2, k) is the kernel of G_k -> Z/k, the
normal subgroup that A and B generate; the cosets of < T > are in one-to-one correspondence with the elements of
F(2, k); and the conjugates of T with the cosets, in F(2, k), of the elements that T fixes.
*The same by rewriting:* `decisive.py`, part 4, reads the three relators at each coset of the transversal 1, T, ..,
T^(k-1) and finds exactly v_i v_(i+1) = v_(i+2), v_i = T^i B T^-i, for k = 1 to 12.

**(e) The abelian shadow.** Made abelian, F(2, k) is generated by e_1 and e_2 with (M^k - 1) (e_2, e_1) = 0: it is
Z^2 / (M^k - 1), of order |det(M^k - 1)| = |1 + (-1)^k - L_k|, which is L_k for odd k and L_k - 2 for even k:
1, 1, 4, 5, 11, 16, 29, 45, 76, 121, 199, 320 for k = 1 to 12; the invariant factors are in the table.
F(2, k) is its own abelian shadow at k = 1, 2, 4, 5, 7. It is larger at k = 3 (8 elements against 4: l is not 1) and
at k = 6, 8, 10, 12 (infinite against 16, 45, 121, 320). At k = 9 and 11 it is not decided here.

**(f) The space, for even k = 2n.** B2064 closes the tick's space along T T with an axis of order n. The piece put in
has the group < T, l | T l T^-1 = l^-1, T^(2n) = 1 >, which is the end's group with T^(2n) made trivial. So the closed
space has the group G / << T^(2n) >> = G_2n, as a space with special points (by van Kampen's theorem for such spaces;
an argument, not a computation). Its two-sided cover is the three-sphere with the figure-eight knot as an axis of
order n (B2064, section 5), with the group F(2, 2n) : Z/n; and F(2, 2n) is the group of the n-fold cyclic cover
branched over the knot. SnapPy gives for the finite part of the first homology of the n-fold cyclic cover of the
knot's complement Z/5, Z/4 + Z/4, Z/3 + Z/15, Z/11 + Z/11, Z/8 + Z/40 for n = 2 to 6 (`explore_snappy_out.txt`): the
invariant factors of (e) at k = 4, 6, 8, 10, 12.

- n = 1: G_2 = Z/2. T acts on the three-sphere fixing two points: one special point of each kind.
- n = 2: G_4 has 20 elements. It acts on the functions of sum 0 on the 5 cosets of < T >, a space of 4 dimensions,
  and on its unit sphere: 4 elements fix nothing, 5 are half turns about a circle, 10 turn the sphere over and fix
  two points each. That makes 10 special points in 2 kinds of 5. Computed. That the closed space is this quotient of
  the round sphere is from the literature (from memory: a two-bridge knot as an axis of order 2).
- n = 3: G_6 is the crystal of B2064, flat. Made here: its three motions obey the relators; T has order 6; T^3 is the
  point reflection in the origin; l is the shift by (1, -1, -1). That the map is one to one is B2064's and is not
  made again here.
- n = 4, 5, 6: G_8, G_10, G_12 are infinite (certificates). That the space is hyperbolic is from the literature (from
  memory). SnapPy's volumes of the two-sided cover, in floating point: 0.507471, 0.937207, 1.221287; at n = 2 and 3
  below 1e-9.
- For odd k no space is given here: T^k turns orientation over, and the closing of B2064 is along T T.

**(g) The sentences of row P-908.**

| sentence | |
|---|---|
| at three there are eight | stands (cosets of < T >; the conjugates of T are 4) |
| the group is the one whose doublet is the undisturbed state | stands: G_3 is the 24 unit quaternions generated by i, j and -U, and a -> i, b -> j is the common point |
| at four there are five | stands |
| comparing twice is j -> -j, +1 on three functions and -1 on two | stands: T T is x -> -x on Z/5, with cycles 1, 2, 2 |
| at five eleven | stands |
| at six it is the crystal of B2064 | stands (B2064's identification; see (f)) |
| from seven on no end | **does not stand:** at seven 29 things, 203 elements. From eight on: infinite at 8, 10, 12 by certificate; 9 and 11 not decided here |
| round with one and with five special points of each kind, then flat, then curved the other way | the counts 1 + 1 and 5 + 5 are computed; flat is B2064's; the rest is from the literature |
| on the crystal the five cannot turn with the moves | stands: every homomorphism G_6 -> G_4 has an image of order 1 or 2, and G_6 has no action on five things with one orbit (186 homomorphisms to the symmetric group on five things, none with one orbit; no subgroup of index 5 in GAP's list) |

The common point with T -> U or -U (U of order 6, -U of order 3) goes over to G_k exactly when 3 divides k.

**(h) What prevents the answers at 3, 4 and 6 from fitting into one another.**

1. T has order exactly k in G_k. So a homomorphism G_j -> G_k that sends T to T exists exactly when k divides j.
   Among 3, 4, 6 there is one such pair: G_6 -> G_3 (4 homomorphisms send T to T, 3 of them onto).
2. All homomorphisms, T respected or not. G_3 -> G_4: the trivial one only. G_4 -> G_3: 8, with images of order 1, 2,
   4 (B goes to 1). G_6 -> G_4: 6, with images of order 1 and 2. G_6 -> G_3: 66, of which 48 onto; T goes to elements
   of order 3 or 6 in those, so G_6 maps onto G_3 in two ways, one of them not through T^3 = 1. GAP gives the same
   counts (`explore_gap_out.txt`, part 3). From G_3 or G_4 into G_6: not enumerated; none sends T to T.
3. Common quotients. Among the quotients of G, the largest one under both G_j and G_k is G_d, d the greatest common
   divisor: 1 for (3, 4), Z/2 for (4, 6), G_3 for (3, 6). As bare groups G_3 and G_4 have no common quotient but 1
   (quotients of order 1, 3, 12, 24 against 1, 2, 4, 20), and G_6 and G_4 have Z/2 and no more. That Z/2 is
   A, B -> 0, T -> 1: on the crystal, whether a motion turns space over.
4. Common covers. Among the quotients of G, the least one over both G_j and G_k is G modulo the intersection of the
   two kernels; it is a quotient of G_m, m the least common multiple. For (3, 4) it is G_3 x G_4, with 480 elements,
   and T has order 12 in it: the intersection has index 480 in G. For (4, 6), and for all three, it is infinite,
   because it maps onto G_6. All three are quotients of G_12, which is infinite, and of no G_m with m below 12.
5. How 3 sits under 6. On the crystal the conjugates of T^3 are the point reflections in the special points of T's
   kind, the points whose coordinates in half cells are whole with even sum. Modulo those reflections the points fall
   into 8 classes: the 8 cosets of < T > in G_3. Modulo all whole shifts they fall into 4: the 4 conjugates of T in
   G_3, the four to a cell of B2064. (This uses B2064's identification.)

So what prevents it is the order of T: 3 does not divide 4, 4 does not divide 6, and 4 and 6 share only 2. No reading
is attached.

## The expectation of PLAN.md, and how it came out

- "The group is F(2, k) extended by the cyclic group of order k": **came out**, for every k.
- "Finite exactly for k = 1, 2, 3, 4, 5 and 7, with orders 1, 2, 24, 20, 55, 203 and 1, 1, 8, 5, 11, 29 cosets":
  the orders and the cosets **came out**. "Exactly" came out as far as k = 12 was decided: infinite at 6, 8, 10, 12;
  **9 and 11 are not decided here.**
- "At k = 6 it is the crystal of B2064": taken from B2064; what was made again is listed in (f).
- "For k = 8, 9, 10 a subgroup of finite index with infinite first homology can be exhibited": **came out at 8 and
  10, did not come out at 9.** What was searched at 9 and 11 (`search_odd.g`, `search_odd_out.txt`): every subgroup
  of index at most 22; the derived series of F(2, k): at k = 9 the first two derived subgroups have index 684 and
  1368 in G_9 and abelianisations Z/2 and (Z/5)^18, at k = 11 the derived subgroup has index 2189 and is perfect, so
  no subgroup that contains them has an infinite abelianisation; and pairs (B, T) in the projective semilinear groups
  of the line over the fields of 8, 27, 64 elements (k = 9) and 11, 23, 32 elements (k = 11): no image that is not
  solvable. That G_9 and G_11 are infinite is known mathematics (from memory, above) and is not claimed as computed.
- "So the row is wrong at seven and right elsewhere": **came out** at seven. Elsewhere the row's sentences stand as
  far as they were decided here; "no end" at 9 and 11 is not decided here.
- The plan's "fails if": another order at some k up to 7, or no certificate at k = 8. Neither happened.
- Not expected to settle, and not settled: what the three answers at 3, 4 and 6 mean.

## The decisive script

`decisive.py`, standard library only, about 15 seconds, exit 0. SHA-256, first 16 hex digits: `464f6262873f4c00`.
Its output `decisive_out.txt`: `4dfbb99ac1f1c6ef`. The lines the result rests on begin with "DECISIVE:".

## The control

`python3 control.py` runs `decisive.py`'s run() once as it is and once with one planted error: in the action of G_8
on 10 points, the images of the points 0 and 1 under B are exchanged. B is still a permutation; the relators no
longer close. The certificate is refused, the line "DECISIVE: G_8 is infinite" does not come out, and the control
exits with status 1 and no traceback (`control_out.txt`). `python3 control.py table` plants another error instead: in
the finished table of G_7 the images of the cosets 0 and 1 under T are exchanged; the reading of the table refuses
it, the line with the order 203 does not come out, exit 1.

## What would make the result fail

- An enumeration by other code that closes at another number for k = 1, 2, 3, 4, 5 or 7. The reading of a finished
  table shows that G_k acts on that many points, so the order is at least that; that it is no more rests on the
  enumeration itself, written here, and on GAP giving the same.
- A relator that does not close on the points of a certificate, or a weight that does not sum to 0 round a relator.
- A flaw in the proof of (d), or in the three-line argument for the conjugates.
- If "things" in the row is not the cosets of < T >: with the conjugates of T the count at three is 4 and not 8; at
  seven it is 29 either way.
- If B2064's identification of G_6 failed, (f) at n = 3 and (h) 5 would fall. That G_6 is infinite would stand.

## Not done

- k = 9 and k = 11 are not decided. No bound is given on where a certificate would have to lie.
- Nothing above k = 12 but the multiples of 6, 8 and 10.
- That the motions of B2064 give G_6 one to one was not made again. That the closed spaces at k = 2 and 4 are the
  quotients of the round sphere described, and that the space is hyperbolic from k = 8 on, were not computed.
- The homomorphisms from G_3 and G_4 into G_6 were not enumerated.
- The web seat's card and its table of ties were not read at source; "things" is taken as the row and the task say.
- GAP (4.12.1) and SnapPy (3.3.2) were used for finding and as second programs; no line marked DECISIVE rests on
  them. Their kept outputs are as these versions print them; `search_odd.g` takes about four minutes.
- What the three answers mean. No reading is offered.
- No register row, arc number or generated view is touched.
