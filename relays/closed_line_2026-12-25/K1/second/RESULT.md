# K1, second computation: how often must the tick be done to be nothing (P-908)

*Package K1 of `relays/closed_line_2026-12-25/PLAN.md`, the second of two computations made inside one session. It was
written without opening the folder of the first and shares no code and no number with it. Computed twice inside one
session is not a check by another seat. Data-free: nothing is compared with a measured value. 0 of 19, and nothing
here changes it.*

## The claim

For G_k = < A, B, T | T A T^-1 = B A, T B T^-1 = A, T^k = 1 >: the order is 1, 2, 24, 20, 55 at k = 1 to 5 and 203 at
k = 7; G_k is infinite at k = 6, 8, 10 and 12, each time by a subgroup of index 6, 10, 11, 6 that maps onto the
integers; at k = 9 and k = 11 no such subgroup was found and nothing is claimed. For every k, G_k is the Fibonacci
group F(2, k) extended by Z/k.

Of row P-908, "from seven on no end" does not stand at seven, and "they do not fit into one another" does not stand
for the pair six and three: G_6 maps onto G_3 with T going to T. The other sentences stand.

## Scope

- **The object:** the groups G_k for the stated list k = 1 to 12. Item (d) is for every k (a proof by hand). The
  statement on the conjugates of T in an infinite G_k is for every k at which G_k is infinite (a proof by hand).
- **Assumed for (a) to (e) and (h):** nothing beyond the definitions.
- **Assumed for (f):** at k = 6 nothing. That the closed space at k = 2 and 4 is the round three-sphere modulo the
  group, and that at k = 8 and above it is hyperbolic, rest on known theorems, named under "Seen first" and not
  proved here.
- **Not a reading.** No meaning is attached to any of the counts.

## Definitions

- F2 = < a, b >. The moves are substitutions: L sends a to a and b to b a; P exchanges a and b. The tick is the run
  L P: L, then P. Applied letter by letter to a and b it gives psi(a) = b, psi(b) = a b.
- G = < a, b, T | T a T^-1 = psi(a), T b T^-1 = psi(b) >. The record writes A = b, B = a, which gives
  T A T^-1 = B A, T B T^-1 = A. Since A = T B T^-1, G = < B, T | T T B = B T B T >: two generators and one relator.
- G_k = G / << T^k >>. For k = 2n this is the group of the tick closed along T T with an axis of order n (B2064).
- "Things" (the row's word): the cosets of the subgroup < T >. Their number is |G_k| / k when G_k is finite. The
  conjugates of T are counted apart; their number is |G_k| divided by the order of the centraliser of T.
- F(2, k) = < x_0 .. x_(k-1) | x_i x_(i+1) = x_(i+2), indices modulo k >, the Fibonacci group.
- M = [[1, 1], [1, 0]].
- The common point: a to i, b to j in the unit quaternions. u_L = (1 - i)/sqrt 2 carries L, u_P = (i + j)/sqrt 2
  carries P, and U = u_P u_L = (1 + i + j + k)/2 carries the tick: U i U^-1 = j, U j U^-1 = i j. Its trace is 1, a
  third of a turn; U^3 = -1.
- V: A to diag(-1, 1, -1), B to diag(1, -1, -1), T to -C, where C sends e1 to e2, e2 to e3, e3 to e1.
- A certificate that G_k is infinite, as used here: three permutations of N points for A, B, T such that every
  relator closes from every point and the action is transitive (so the stabiliser H of point 1 has index N), and
  whole numbers on the edges (point, generator) whose sum round every relator from every point is 0 (so they define
  a homomorphism from H to the integers), with a loop at point 1 on which the sum is not 0.

## Seen first

- **The sweep,** run before any computation, read-only:
  `python3 scripts/checks/topic_sweep.py "Fibonacci group|F\(2, ?[0-9k]+\)|T\^k = 1|P-908|tick's own group|how often must the tick" --refs --full`.
  Its last line: `VERDICT topic-sweep /Fibonacci group|F\(2, ?[0-9k]+\)|T\^k = 1|P-908|tick's own group|how often must the tick/ (full text): 2 of 1805 arcs on main match (PROVED 2); 1 register rows match (QUEUED 1); 6 other lanes match (agy-002/verify 46, agy/qhc-listening-2026-12 51, chat1/web-seat 15, [the assistant session's lane of 2026-12-20] 51, cld/intelligent-fermat-4en5k8 67, sm/cards 51)`.
  One lane's name is replaced by the words in square brackets: it contains a word that files in this folder may not
  carry. No lane other than main was read for content.
- **B2064** (main, section 5 and `verification/crystal_group.py`): G_6 is the group of motions of flat space number
  205, by Reidemeister-Schreier on the kernel of the map to the 24 linear parts and a Tietze reduction to three
  generators that commute. Here the same statement is reached by another route (below, (f)).
- **B1415** (main, the harvest of the SM seat's closing arcs) speaks of "24 surjections F(2,6) onto Q8" among 64
  homomorphisms. For the Fibonacci group F(2, 6) these two counts are recomputed in `decisive.py` (the line NOTE).
- **Row P-908** itself: the coset counts at 3, 4, 5 are main's own.
- **PLAN.md of this relay** ("Explored before this page"): the orders up to k = 7, and 203 at k = 7, were seen by this
  session before the plan was written, and shaped the expectation.
- **Literature, from memory, not read here.** The Fibonacci groups were asked about by Conway (1965). F(2, 1) and
  F(2, 2) are trivial, F(2, 3) is the quaternion group of order 8, F(2, 4) = Z/5, F(2, 5) = Z/11, F(2, 7) = Z/29
  (Havas; Chalk and Johnson; the attribution is from memory). F(2, 6) is infinite (Conway and others, 1967), F(2, 8)
  and F(2, 10) are infinite (Brunner, 1974), F(2, k) is infinite for k at least 11 (Lyndon, unpublished), and
  F(2, 9) is infinite (Newman, 1990, after a quotient of order 152 times a large power of 5 found by Havas,
  Richardson and Sterling, 1979). The split extension by the shift is in Johnson's book on presentations. F(2, 2n)
  is the group of the n-fold cyclic cover of the three-sphere branched over the figure-eight knot: the manifold of
  Hantzsche and Wendt at n = 3, hyperbolic for n at least 4 (Helling, Kim and Mennicke, 1998; Hilden, Lozano and
  Montesinos). The figure-eight knot with a cone of order n along it is spherical at n = 2, flat at n = 3 and
  hyperbolic from n = 4 on (Thurston's notes), and a closed three-dimensional space with special points and a
  finite group is a quotient of the round sphere (the orbifold theorem). The one-sided bundle of the tick is the
  Gieseking manifold. Schur's theorem: a group whose centre has finite index has a finite derived subgroup. The
  three space groups with 24 linear parts containing -1 on a primitive cubic cell are numbers 200, 201 and 205.

## The result

Unless another file is named, every number below is on a line of `decisive_out.txt`.

**(a) The order.**

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| order of G_k | 1 | 2 | 24 | 20 | 55 | infinite | 203 | infinite | not decided | infinite | not decided | infinite |
| certificate | e | e | e | e | e | index 6 | e | index 10 | none found | index 11 | none found | index 6 |

- "e": a complete coset enumeration (Todd-Coxeter, written out in `decisive.py`) over the trivial group and over
  < T >. Both tables are checked to be actions of G_k and are equal, entry by entry, to the tables GAP printed. At
  k = 7 the enumeration over the trivial group defines 1485781 cosets on the way to 203.
- "index N": GAP's low-index procedure gave a subgroup of index N whose abelian invariants contain a 0;
  `decisive.py` checks the stored table by the definition above. Abelian invariants of the four subgroups:
  [0, 2, 2], [0, 4], [0, 2, 5], [0, 2, 4]. Loops of value 1: A at k = 6 and 12, A B T^-1 at k = 8, B B B A at
  k = 10. So these elements have infinite order in G_k.
- At k = 6 there is a second certificate: the motions of (f) send B B to a shift. At k = 12: G_12 maps onto G_6.
- T has order exactly k in G_k, and the abelianisation of G_k is Z/k, for k = 1 to 12.
- **k = 9 and k = 11: not decided here.** Searched, and nothing found (`search_9_11_out.txt`, `tower9_out.txt`):
  every subgroup of index at most 18 (8 classes at k = 9, 2 at k = 11, all with finite abelianisation); every
  nonabelian finite simple group of order at most 200000 (39 groups) as a quotient of F(2, 9) or F(2, 11): none;
  at k = 9, 42 subgroups of index 5 in the second derived subgroup of F(2, 9): all with finite abelianisation.
  What is known from these: F(2, 9) has a quotient of order 152 x 5^18 = 579833984375000, so G_9 has order at
  least 5218505859375000; the derived subgroup of F(2, 11) has index 199 and is perfect, so a certificate of this
  kind at k = 11 would need a nonabelian finite simple quotient of that perfect group.

**(b) Things and conjugates.**

| k | 1 | 2 | 3 | 4 | 5 | 7 |
|---|---|---|---|---|---|---|
| cosets of < T > | 1 | 1 | 8 | 5 | 11 | 29 |
| conjugates of T | 1 | 1 | 4 | 5 | 11 | 29 |

They differ at k = 3 only: there the centraliser of T has order 6, since the centre has order 2. Where G_k is
infinite both numbers are infinite. For the cosets this is plain, < T > being finite. For the conjugates, by hand:
G_k / << T >> = G_1 is trivial, so the conjugates of T generate G_k. If they were finitely many, each would have a
centraliser of finite index, the centre, which is the intersection of these, would have finite index, the derived
subgroup would be finite by Schur's theorem, and G_k, whose abelianisation Z/k is finite, would be finite.

**(c) The finite groups.**

- G_1 is trivial. G_2 has order 2: T, with A = B = 1.
- G_3 is the group of the 24 unit quaternions with coordinates in the halves (the binary tetrahedral group,
  SL(2, 3); GAP's number [24, 3]), by B to i, A to j, T to -U: the representation at the common point itself.
- G_4 = Z/5 : Z/4, all maps x to u x + s of Z/5, with B: x to x + 1 and T: x to 3 x (GAP: [20, 3]).
- G_5 = Z/11 : Z/5, with T: x to 4 x ([55, 1]). G_7 = Z/29 : Z/7, with T: x to 24 x ([203, 1]).
- In the last three T acts as the root of x^2 = x + 1 of order k; they are Frobenius groups with trivial centre.
  Each identification is a map that satisfies the relators and whose image has the order found in (a).

**(d) G_k is F(2, k) extended by Z/k, for every k. By hand.** Let theta be the shift x_i to x_(i+1); it permutes
the relators of F(2, k), so it is an automorphism, of order dividing k. Let E_k = F(2, k) : < t >, t acting as theta:
E_k = < x_0 .. x_(k-1), t | x_i x_(i+1) = x_(i+2), t x_i t^-1 = x_(i+1), t^k >.

- alpha: G_k to E_k, A to x_1, B to x_0, T to t. The relators go to t x_1 t^-1 (x_0 x_1)^-1 = 1 (since
  t x_1 t^-1 = x_2 = x_0 x_1), to t x_0 t^-1 x_1^-1 = 1, and to t^k = 1.
- beta: E_k to G_k, x_i to T^i B T^-i, t to T; this depends on i modulo k only, because T^k = 1. Then
  beta(x_i) beta(x_(i+1)) = T^i (B . T B T^-1) T^-i = T^i (B A) T^-i = T^i (T A T^-1) T^-i = T^(i+2) B T^-(i+2)
  = beta(x_(i+2)), using T B T^-1 = A twice and T A T^-1 = B A once. The other relators are plain.
- beta alpha is the identity on A (T B T^-1 = A), B and T; alpha beta is the identity on x_i (t^i x_0 t^-i = x_i)
  and t. So alpha and beta are isomorphisms inverse to each other, and F(2, k) is the kernel of G_k to Z/k.

`decisive.py` checks each of these steps for k = 1 to 12 as an identity of words (each image of a relator is
written as a product of conjugates of relators and the two sides are reduced), and finds the orders of F(2, k) by
enumerating the Fibonacci presentation itself: 1, 1, 8, 5, 11, 29 at k = 1, 2, 3, 4, 5, 7.

**(e) The abelian shadow.** The abelianisation of F(2, k) is the cokernel of M^k - 1, of order |det(M^k - 1)|.

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| \|det(M^k - 1)\| | 1 | 1 | 4 | 5 | 11 | 16 | 29 | 45 | 76 | 121 | 199 | 320 |
| invariants | - | - | 2, 2 | 5 | 11 | 4, 4 | 29 | 3, 3, 5 | 2, 2, 19 | 11, 11 | 199 | 5, 8, 8 |
| order of F(2, k) | 1 | 1 | 8 | 5 | 11 | infinite | 29 | infinite | at least 152 x 5^18 | infinite | not decided | infinite |

The invariants come from the Smith form of the k by k relation matrix and from that of M^k - 1; the two agree, and
agree with GAP. The group is larger than its abelian shadow at k = 3 (8 against 4), at 6, 8, 10, 12 (infinite), and
at 9 (by the quotient above, an exploration with GAP and python-flint, not a line of `decisive.py`). It is equal to
it at k = 1, 2, 4, 5, 7. At k = 11 this is not decided here.

**(f) The space for even k = 2n.** G_(2n) is the group of the tick's bundle closed along T T with an axis of order
n. Its subgroup generated by A, B and T T has index 2 and is the group of the two-sided cover.

- *n = 1, k = 2:* order 2; one special point of each kind.
- *n = 2, k = 4:* G_4 has one faithful representation of dimension 4, the functions of sum 0 on its five things.
  There the 10 elements of order 4 turn the hand over and keep two points of the three-sphere each, the 5 of order 2
  keep a great circle, the 4 of order 5 keep nothing. The 5 conjugates of < T > give 5 + 5 special points.
- *n = 3, k = 6:* flat. With the linear parts of V and the origin at the point T keeps, the shifts that satisfy the
  relations form one line: v_B = s (1, 0, 1), v_A = -C v_B. One length is free. At s = 1/2, B B, A A and (B A)^2
  are the shifts (1, 0, 0), (0, -1, 0), (0, 0, 1). In G_6 the subgroup these three generate has index 24 (complete
  enumeration), and they commute (an enumeration over the trivial group, stopped after 1000 cosets: the three
  commutators lead back to the first coset, so they are 1). So that subgroup is the kernel of the map to the 24
  linear parts, it is free abelian of rank 3, and G_6 to motions is one to one. Of the 24 linear parts, 18 have a
  lift of finite order; every finite subgroup of G_6 is cyclic of order 1, 2, 3 or 6; the points kept by a lift of
  order 6 are 8 in a cell, 4 of each kind. A primitive cubic cell, 24 linear parts with -1 among them, and no
  finite subgroup above order 6: that is number 205 among the three listed above, as B2064 says.
- *The same by hand, another way.* Write s_i = x_i^2 in F(2, 6) and c = x_3 = x_1 x_2, so x_4 = x_2 c,
  x_5 = c x_2 c, x_6 = x_2 c c x_2 c. The relation x_6 x_1 = x_2 becomes x_2 c^2 x_2^-1 = c^-2, and then
  x_5 x_6 = x_1 becomes c x_2^2 c^-1 = x_2^-2. By the shift: x_i s_(i+1) x_i^-1 = s_(i+1)^-1 and
  x_(i+1) s_i x_(i+1)^-1 = s_i^-1 for all i. With x_(i+2) = x_i x_(i+1) it follows that every x_i sends every s_j
  to s_j or to its inverse, so the s_j commute and generate a normal subgroup; s_(i+3) = s_i^-1; and modulo the
  squares F(2, 6) has order at most 4. So F(2, 6) has an abelian normal subgroup on three generators of index at
  most 4, and the motions send it one to one onto the whole vectors.
- *n at least 4, k = 8, 10, 12, ...:* hyperbolic by the theorems named above; not proved here. With SnapPy
  (`space_snappy_out.txt`, numerical): the tick's group is SnapPy's group of the census manifold m000 by a to T^-1,
  b to B T (exact, on words), SnapPy's second curve on the end is (T T)^-1, m000 is one-sided with a two-sided
  cover isometric to the complement of the figure-eight knot, and the cone of order n along that knot has volume
  0.507471, 0.937207, 1.221287 at n = 4, 5, 6; the closing of the tick has half of it.

**(g) The sentences of row P-908.**

| sentence | stands? |
|---|---|
| "At three there are eight, and the group is the one whose doublet is the undisturbed state" | yes: 8 cosets; G_3 is the 24 unit quaternions generated at the common point |
| "at four there are five, and comparing twice is j -> -j, +1 on three functions and -1 on two" | yes: T T fixes one of the five and exchanges two pairs |
| "at five eleven" | yes |
| "at six it is the crystal of B2064" | yes, by another route |
| "from seven on no end" | **no at seven:** order 203, 29 things. Shown here at 8, 10, 12. Not decided here at 9 and 11; known from the literature |
| "In space: round with one and with five special points of each kind, then flat, then curved the other way" | the counts 1 and 5 and "flat" are computed here; "round" and "curved" rest on the theorems named |
| "they do not fit into one another" | **not for six and three:** G_6 maps onto G_3 with T to T. It stands for four against three and for four against six |
| "on the crystal the five cannot turn with the moves" | yes: G_6 has no transitive action on five points and no map onto G_4 |

**(h) What prevents the answers at 3, 4 and 6 from fitting into one another.**

- T has order exactly k in G_k. So a homomorphism G_j to G_k that sends T to T exists exactly when k divides j.
  Among 3, 4, 6 there is one pair: G_6 onto G_3. There are 4 such maps G_6 to G_3, three of them onto.
- Under G_6 onto G_3 a whole shift goes to 1 exactly if the sum of its entries is even, and the eight things at three
  are the special points of one kind of the crystal modulo the whole vectors of even sum (4 points in a cell, 8
  modulo those vectors).
- All homomorphisms, T going anywhere: G_6 to G_4: 6, with images of order 1 or 2. G_3 to G_4: the trivial one
  only. G_4 to G_3: 8, with images of order 1, 2, 4 (A and B go to 1). Into G_6 a finite group goes onto a cyclic
  group of order 1, 2, 3 or 6.
- Common quotients. As quotients of G, the largest common quotient of G_j and G_k is G_gcd(j, k): trivial for 3
  and 4, G_2 = Z/2 for 4 and 6, G_3 for 3 and 6. As abstract groups the same holds for these three pairs.
- A group over both. The image of G in G_3 x G_4 is all of it, of order 480, and T has order 12 there; its kernel
  has index 480 in G. Nothing finite lies over G_6. The image of G in G_4 x G_6 has index 2: the pairs with the same
  image in Z/2. All three are quotients of G_12, which is infinite.
- G_6 has no subgroup of index 5: of the 14400 pairs of permutations of five points none gives a transitive
  action of G_6. G_4 and G_12 have 120 each.
- As spaces: a closed space with group G_4 and one with group G_6 cannot cover one another, one group being finite
  and the other not. They are two closings of one open space.

## The expectation of PLAN.md, and how it came out

| expected | outcome |
|---|---|
| G_k is F(2, k) extended by Z/k | holds, for every k |
| finite exactly for k = 1, 2, 3, 4, 5, 7; orders 1, 2, 24, 20, 55, 203; cosets 1, 1, 8, 5, 11, 29 | the orders and the cosets hold; "exactly" holds up to 12 apart from 9 and 11, which are not decided here |
| at k = 6 the crystal of B2064 | holds |
| for k = 8, 9, 10 a subgroup of finite index with infinite first homology can be exhibited | holds at 8 (index 10) and at 10 (index 11); **not met at 9:** none was found |
| for larger k infinity is known mathematics, named and not claimed | at 12 it is computed (index 6, and through G_6); at 11 nothing was found, and it is named, not claimed |
| the row is wrong at seven and right elsewhere | wrong at seven: yes. One more sentence does not stand: the answers at six and three do fit |
| fails if another order appears up to 7, or no certificate at 8 | neither happened |

## The decisive script

- `decisive.py`, SHA-256 beginning `5b875444a3860a61`. Its output `decisive_out.txt`, SHA-256 beginning
  `3c155b9fa4909ffa`. It needs python3 and the standard library only, takes under a minute and at most half a
  gigabyte, and exits 0. It reads `gap_tables_out.txt` (SHA-256 beginning `4e6fa36f81612874`).
- `find_tables.g` writes `gap_tables_out.txt` with GAP 4.12.1 in about 12 seconds: `gap -q find_tables.g >
  gap_tables_out.txt`. A second run gave the same file. GAP is the engine that finds; `decisive.py` checks what
  was found and does not call GAP.
- Explorations, not decisive: `search_9_11.g` (GAP, about ten minutes), `tower9.py` (python-flint, about one
  minute), `space_snappy.py` (SnapPy). Each has its output beside it.

## The control

`python3 control.py` plants one error in memory, runs the same checks, and exits with status 1 without a traceback
when the check refuses the altered table (`control_out.txt`). The planted error: at k = 8, in the stored action on
10 points, the images of points 1 and 2 under T are exchanged; the check answers that a relator does not close.
Three more, by `python3 control.py 2`, `3`, `4`: two entries exchanged in the stored table of G_7 over < T >; the
homomorphism to the integers at k = 10 raised by 1 on one edge; the stored abelian invariants at k = 8 replaced by
those of a finite group. All four exit with status 1. Were an error not caught, the script would say so and exit 0.

## What would make the result fail

- A complete coset enumeration by other code that closes with another number of cosets at k = 1, 2, 3, 4, 5 or 7.
- A relator that does not close in one of the four stored actions, or a relator round which the stored
  homomorphism does not sum to 0.
- An error in the Todd-Coxeter code of `decisive.py`: the orders are also GAP's, but the statement that the three
  shifts commute in G_6 rests on that code and on the proof by hand above.
- For (g) and (h): a reading of "things" other than the cosets of < T >, or of "fit" other than a homomorphism
  that sends T to T.

## Not done

- k = 9 and k = 11 are not decided here, and no k above 12 was looked at. The bounds of the search are stated in
  (a); a certificate may exist beyond them.
- That G_8, G_10, G_12 are groups of hyperbolic spaces is not proved; SnapPy's volumes are numerical.
- That the closed spaces at k = 2 and 4 are quotients of the round sphere is not proved; the groups and their
  orthogonal actions are computed.
- The number 205 is taken from B2064 and from memory of the tables; no table was consulted.
- Nothing is said about what the answers at 3, 4 and 6 mean.
- No comparison was made with the first computation of this package.

## Files in this folder

| file | what it is | made by |
|---|---|---|
| `find_tables.g`, `gap_tables_out.txt` | the stored tables: for k = 1, 2, 3, 4, 5, 7 the coset tables over < T > and over the trivial group; for k = 6, 8, 10, 12 the action on the cosets of a subgroup of least index with a 0 among its abelian invariants; for k = 9, 11 the classes of index at most 14 | GAP |
| `decisive.py`, `decisive_out.txt` | the checks and the lines the result rests on | python3, standard library |
| `control.py`, `control_out.txt` | the control; exit status 1 | python3, standard library |
| `search_9_11.g`, `search_9_11_out.txt` | what was searched at k = 9 and 11 | GAP, exploration |
| `tower9.py`, `tower9_out.txt` | the second derived subgroup of F(2, 9) and a sample of its subgroups of index 5 | python-flint, exploration |
| `space_snappy.py`, `space_snappy_out.txt` | the tick's group against SnapPy's m000, and volumes for even k from 8 | SnapPy, exploration, numerical |
