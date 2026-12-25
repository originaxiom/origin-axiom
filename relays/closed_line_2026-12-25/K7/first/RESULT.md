# K7, first computation: the three parities on the closed space of an unturned run, and the shortest closed curve in each

*Package K7 of this relay's `PLAN_K7.md`, the "first" computation. Made inside one session; the "second" computation
of the same package is in another folder, which this one did not open at any time. Data-free: nothing is compared
with a measured value, and no length and no ratio of lengths is given a reading. 0 of 19, and nothing here changes
it.*

## The claim

Thirteen classes of runs of up to twelve adds leave the cube unturned (of 3, 7, 9, 9, 9, 9 and seven times 11
adds; none of 12). Closed along T T with no axis, the two-sided space N is **hyperbolic for 9 of them and not for
4**. On each of the 9 the three non-zero classes of H_1(N; Z/2), named as the class of a, of b and of a b by an
explicit map of the group, each have a shortest closed geodesic, and the three lengths are:

| run | also written | volume | class of a | class of b | class of a b | which are equal |
|---|---|---|---|---|---|---|
| FLLFLLFLL | LLFLLFLLF | 9.103608 | 0.533736 | 0.533736 | 0.533736 | all three |
| FFFFFFFFF | FFFFFFFFF | 14.747406 | 1.096966 | 1.096966 | 1.096966 | all three |
| FFLFLFFLL | LLFFLFLFF | 9.867177 | 0.264114 | 0.621884 | 0.621884 | b and a b |
| FFFFFLFFL | LFFLFFFFF | 12.745984 | 0.550048 | 0.550048 | 1.386878 | a and b |
| FFFFLLLFLLL | LLLFLLLFFFF | 10.911459 | 0.259123 | 0.748978 | 0.259123 | a and a b |
| FFLLFLFLFLL | LLFLFLFLLFF | 13.728123 | 0.383811 | 0.383811 | 1.620544 | a and b |
| FFFFLFLFLFL | LFLFLFLFFFF | 17.178330 | 0.731285 | 0.948822 | 0.731285 | a and a b |
| FFFLFLLLFLL | LLLFLLFFFLF | 13.371995 | 0.503958 | 0.344569 | 1.400303 | none |
| FFFLLFLLLFL | LLLFLFFFLLF | 13.371995 | 0.503958 | 1.400303 | 0.344569 | none |

(The names are those of the spelling in the first column; see "Definitions" for what a name is and how it moves.)

- **All three are equal** on the two runs that are powers of a run turning the cube by a third (F L L three times,
  nine ticks). The shorter run's own automorphism is a symmetry of the group that turns the three classes in a
  ring.
- **Two are equal and one differs** on the five runs that are their own reverse and not a power. The two equal
  classes are exchanged by an automorphism sigma of the group, given by a formula, and **the class that differs is
  the class sigma keeps. Which class that is can be read off the word, before any length is computed.**
- **All three differ** on the two runs that are neither. Those two runs have one space: a map kappa, given by the
  same formula, carries the group of one onto the group of the other, and the three lengths agree class by class.

## Scope and reach

- **Object.** N, the two-sided cover of the closing of an unturned run with no axis: SnapPy's bundle `b++` + w
  filled along the slope of T T. Its group is G1 = < a, b | psi(psi(a)) = a, psi(psi(b)) = b >.
- **Reach.** A stated list: the 13 classes of cyclic words in L and F with an odd number of F, at most 12 letters
  and lift plus or minus one. Lengths are given for the 9 whose closing is hyperbolic. Nothing is claimed for
  longer runs, for closings with an axis, or for the closed space itself as distinct from its two-sided cover.
- **Kind.** Computation. Three grades, kept apart throughout:
  - *exact* (free reduction of words, whole numbers): the list of runs, the symmetries, the map that names the
    classes;
  - *enclosed* (ball arithmetic): a hyperbolic structure on a triangulation of each of the 9;
  - *numerical* (SnapPy's high precision, about 63 digits, no intervals): the lengths, the twists, and the
    statement that the list of closed geodesics is complete up to its cutoff.
- **Assumed.** That SnapPy's bundle is the bundle of psi psi and its filled slope the curve T T (the record's
  statement; here the exact map sends the filled curve to S or S^-1 and the other curve to l or l^-1, which is
  what that statement asks). That the kept triangulations are triangulations of N (SnapPy's drilling and
  filling, and its own test of isometry). The cited mathematics named below.

## Definitions

- F2 = < a, b >, l = a b a^-1 b^-1. L: a -> a, b -> b a. P: a <-> b. F = L P. A run is a cyclic word in L and F
  with an odd number of F; psi is built by applying each letter's substitution, from the first letter on, to the
  current images of a and b. A run is unturned when its lift in the unit quaternions (a -> i, b -> j) is plus or
  minus one.
- **The spelling.** A cyclic word has no first letter. Here each run is spelled from the rotation that comes
  first with F before L (FFLFLFFLL); the record's tables put L before F (LLFFLFLFF). Both are given.
- **The three classes** are the non-zero elements of H_1(N; Z/2) = Z/2 + Z/2: the images of a, of b and of a b.
  **A name belongs to a spelling.** Read from its next letter, the same cyclic word has its names moved: past a
  letter L by a -> a, b -> a b, a b -> b; past a letter F by a -> b, b -> a b, a b -> a (the map x -> s(x) carries
  the one group onto the other). The set of three lengths does not depend on the spelling; which of them is called
  a does. The last three columns of `three_lengths.tsv` give the names in the record's spelling, computed there
  from the start and not by this rule; the two agree on all 9.
- **The length of a class** is the least length of a closed geodesic of N in that class, curvature -1. **The
  twist** is the rotation part of that geodesic, the imaginary part of its complex length.
- **Power:** the run is a shorter word repeated. **Its own reverse:** the word read backwards is a rotation of it.

## Seen first

- **Swept** (read-only, before computing):
  `VERDICT topic-sweep /(three parities|unturned|closed run|closing).{0,160}(geodesic|systole|length spectrum)|(geodesic|systole|length spectrum).{0,160}(three parities|unturned|closed run|homology mod(ulo)? 2|Z/2)/ (full text, aliases: the lowest geodesic): 31 of 1805 arcs on main match (NEGATIVE 11, OPEN 1, PROVED 19); 3 register rows match (DONE 2, QUEUED 1); 0 other lanes match (none)`.
  A wider expression (`length spectrum|shortest (closed )?geodesic|closed geodesic|systole|three parities|Dirichlet domain`)
  gives 71 arcs, 13 register rows and 0 other lanes.
- **What the 31 are.** None is about a closed run. Opened: B335 (the three sheets of a cover are exchanged by an
  isometry, so every length is the same on the three, and the shortest geodesics come three at a time: the
  argument of expectation 2, on another space); B460 (a table of SnapPy's length spectrum for fillings of the
  figure-eight knot's space, with multiplicities read as symmetry); B850 (the density of a length spectrum); B92
  (the systole in the metallic family); B1803 (the symmetry group of fillings of the figure-eight knot's space).
  The other 26 were read by their verdict lines only (B105, B1165, B123, B125, B1346, B1405, B1422, B1423, B146,
  B1629, B1846, B1848, B1852, B1854, B1857, B1999, B233, B252, B291, B313, B470, B559, B743, B790, B96, B995):
  the figure-eight knot's space and its fillings, the modulus, the cusp. Register rows P-123, P-726, P-845: on
  other points. From the wider sweep: B2064 (read whole: the closing, the three parities as the space's three
  directions), B2058 and B2061 (unturned runs), and register row P-904, QUEUED, which this package follows.
- **K2 of this relay** settled which closings of up to eight adds are hyperbolic (F F F flat, L L L L F F F with
  the geometry H2 x R). **`PLAN_K7.md`** lists what was explored before it: the 13 classes, two triples from
  SnapPy and upper bounds for the others from words in holonomy matrices.
- **Literature, from memory, not read here.** A length spectrum from a Dirichlet domain is complete up to its
  cutoff once the tiling reaches far enough (the algorithm SnapPy uses). Mostow's rigidity theorem: an isomorphism
  of the groups of two closed hyperbolic manifolds comes from an isometry (so an automorphism of G1 is a symmetry
  of N, and lengths are kept). Krawczyk's test. A finitely generated group of matrices has no proper quotient
  isomorphic to itself. Which Seifert spaces carry which geometry.

## The result

**(a) The runs** (`list_runs_out.txt`; exact). Of 390 classes of odd runs of up to 12 adds, 13 are unturned:
1, 1, 4, 7 at 3, 7, 9, 11 adds. Powers: FFF = F^3, FFFFFFFFF = F^9, FLLFLLFLL = (FLL)^3; F and F L L turn the cube
by a third. Their own reverse: 11 of 13. Neither a power nor their own reverse: FFFLFLLLFLL and FFFLLFLLLFL, each
the other's reverse. On all 13, psi keeps each class modulo 2 and both factors of H_1(N) are even.

**(b) Hyperbolic or not** (`hyperbolic_out.txt`, `not_hyperbolic_out.txt`).

- *Nine are hyperbolic, each with an enclosure.* For each a triangulation of N is kept
  (`positive_triangulations.tsv`): the bundle's own for FFFFFFFFF and FFFFFLFFL; for the other seven the bundle's
  own has negatively oriented tetrahedra, and a curve dual to it was drilled out and filled back. On the kept
  triangulation Krawczyk's test in complex balls of 400 bits, on a box of half side 1e-40 about SnapPy's shapes,
  encloses one solution of the gluing equations in logarithmic form with the filling equation; Im z > 0 on the
  whole box. The volume is enclosed to within 1e-30. That holds for the four runs of 9 adds and the five of 11.
  What is not enclosed is that the kept triangulation is N: SnapPy gives the same first homology, the same volume
  to 40 places and "isometric" by its own test.
- *Four are not, each named by Regina* after a search with fixed seeds: FFF a Seifert space over the projective
  plane with cone points 2, 2 (flat; K2's result); FFFLLLL the same with cone points 6, 6 (H2 x R; K2's result);
  **FFFLLLLLLLL the same with cone points 10, 10 (H2 x R); FFLLLLFLLLL two Seifert pieces, each over the disc
  with cone points 6, 6, glued along a torus (no single geometry).** K2's first computation lists L^8 F F F as the
  next member of its family, with no hyperbolic structure in SnapPy; the two names are Regina's, made here. No
  certificate free of a program is given for these two.

**(c) The three lengths, with twists** (`three_lengths_out.txt`, `three_lengths.tsv`). Each length comes with
both signs of one twist, because the turn T reverses orientation and keeps each class; the absolute value is
given. "Number" is how many closed geodesics of the class have that length.

| run | a: length, twist, number | b: length, twist, number | a b: length, twist, number | largest ratio |
|---|---|---|---|---|
| FLLFLLFLL | 0.533736, 1.741743, 2 | 0.533736, 1.741743, 2 | 0.533736, 1.741743, 2 | 1.000000 |
| FFFFFFFFF | 1.096966, 1.980600, 6 | 1.096966, 1.980600, 6 | 1.096966, 1.980600, 6 | 1.000000 |
| FFLFLFFLL | 0.264114, 1.295424, 2 | 0.621884, 1.800258, 2 | 0.621884, 1.800258, 2 | 2.354604 |
| FFFFFLFFL | 0.550048, 1.599735, 2 | 0.550048, 1.599735, 2 | 1.386878, 2.158842, 4 | 2.521376 |
| FFFFLLLFLLL | 0.259123, 1.244105, 2 | 0.748978, 1.888080, 2 | 0.259123, 1.244105, 2 | 2.890437 |
| FFLLFLFLFLL | 0.383811, 1.358881, 2 | 0.383811, 1.358881, 2 | 1.620544, 2.244899, 4 | 4.222250 |
| FFFFLFLFLFL | 0.731285, 1.680172, 2 | 0.948822, 1.829429, 2 | 0.731285, 1.680172, 2 | 1.297472 |
| FFFLFLLLFLL | 0.503958, 1.522480, 2 | 0.344569, 1.306957, 2 | 1.400303, 2.159787, 2 | 4.063922 |
| FFFLLFLLLFL | 0.503958, 1.522480, 2 | 1.400303, 2.159787, 2 | 0.344569, 1.306957, 2 | 4.063922 |

*How the classes are named, and how far that is exact* (`name_classes_out.txt`). SnapPy's group of N on the
bundle's own triangulation has one generator for each face outside a tree. Each generator is given an image
S^j f S^k in E = < a, b, S | S x S^-1 = psi(psi(x)) >, f a word in a and b. Then, by free reduction and nothing
else: every relator of SnapPy's presentation of the bundle goes to the identity of E; the filled curve goes to S
or S^-1; the other curve goes to l or l^-1; two words go to a and to b. So SnapPy's group of N maps **onto** G1,
and the class of a geodesic is the class modulo 2 of the image of its word. This was done on 17 presentations (the
9 runs, 8 of them in two spellings; 201 relators). **Exact: the map exists and is onto. Not shown here: that it
is one-to-one;** that follows if SnapPy's N is the N of the definition (the two groups are then isomorphic, and
such a group has no proper quotient isomorphic to itself). The images were found with numbers (a search in
SnapPy's holonomy matrices); the test uses none. In `markings.tsv` one generator of one run is given by the
search and not by the relators; the test covers it like the others.

**(d) Why each length is the least in its class, and not only the least found.**

1. SnapPy's length spectrum is built from a Dirichlet domain and, with its default setting, holds every closed
   geodesic up to the cutoff. The cutoff is 3; the largest of the 27 lengths is 1.620544, and every class has a
   geodesic below 2. **This is a statement about an algorithm run in floating numbers (63 digits), not an
   enclosure.**
2. It was made on two triangulations of each N (the bundle's own, with the names; the kept positively oriented
   one, split by its own sign characters): 30 to 41 closed geodesics up to 3, the same lengths and twists to 6
   places class by class, on 9 of 9.
3. A second Dirichlet domain, centred at a displaced point, up to 2, on both triangulations: the same lists
   (`second_domain_out.txt`).
4. SnapPy's other algorithm, which builds no Dirichlet domain, at 100 bits, up to just above the largest of the
   three: the same lists, on 9 of 9 (`second_algorithm_out.txt`; on FFFFFLFFL it stops with an error of its own on
   the kept triangulation, and another positively oriented one was used, enclosed in the same way).
5. Each word SnapPy gives for a geodesic was put back through the group: it has that geodesic's complex length.

All of these are one program's. What would be stronger, and was not done: the lengths in interval arithmetic.

**(e) The coincidences and their symmetries** (`symmetries_out.txt`; exact). An automorphism s of F2 with
s o psi^2 = psi^2 o s or s o psi^2 = psi^-2 o s, as maps, is an automorphism of G1; by Mostow's theorem it is a
symmetry of N and keeps lengths. All identities below were tested by free reduction on all 13 runs.

- On every run: the turn psi and "minus one" (a -> b a^-1 b^-1, b -> b a b^-1 a^-1 b^-1) are such automorphisms,
  and both keep each class.
- *Powers.* For FLLFLLFLL the automorphism of F L L, for FFFFFFFFF that of F, commutes with psi^2 and sends
  a -> b, b -> a b, a b -> a. So the three lengths are equal, and so are the three whole lists up to the cutoff.
- *Runs that are their own reverse.* Let tau: a -> a^-1, b -> a b a^-1. For every run w, with u its word in L and
  P read backwards, **tau o psi_w^2 o tau = psi_u^-2** as maps. If u, rotated by k letters, is w again, and pi is
  the product of the substitutions of the first k letters of u, then **sigma = pi o tau satisfies
  sigma o psi^2 = psi^-2 o sigma.** Modulo 2, tau is the identity, and each letter exchanges two classes (L: b
  with a b; P: a with b). In each case k is odd, so sigma exchanges two classes and keeps the third:

| run | k | sigma exchanges | sigma keeps | the length that differs | it is |
|---|---|---|---|---|---|
| FFLFLFFLL | 1 | b and a b | a | a: 0.264114 | the shorter |
| FFFFFLFFL | 5 | a and b | a b | a b: 1.386878 | the longer |
| FFFFLLLFLLL | 7 | a and a b | b | b: 0.748978 | the longer |
| FFLLFLFLFLL | 11 | a and b | a b | a b: 1.620544 | the longer |
| FFFFLFLFLFL | 9 | a and a b | b | b: 0.948822 | the longer |

  On the powers sigma exists as well, for several k; with the root the classes are permuted in all six ways.
- *The two runs that are neither.* The automorphisms found (the turn, minus one) keep each class; **no symmetry
  that moves a class was found**, and the three lengths differ by at least 0.159389. SnapPy's own symmetry group
  of the closing of FFFLLFLLLFL has order 4 and is marked by it as the full group (floating numbers; seen on
  this machine and not kept): that is the turn and minus one and nothing else.

**(f) The two runs that are neither.** All three lengths differ on each. With pi the rotation that brings the
reversed word of FFFLFLLLFLL to FFFLLFLLLFL (9 letters), kappa = pi o tau satisfies
kappa o psi_w^2 = psi_w'^-2 o kappa: it carries G1 of the one onto G1 of the other, with a -> a, b -> a b,
a b -> b. The lengths agree accordingly: 0.503958 (a, a), 0.344569 (b, a b), 1.400303 (a b, b), and so do the
whole lists up to the cutoff. In the record's spelling the two runs carry the same names: a 0.344569,
b 0.503958, a b 1.400303.

**(g) The table:** `three_lengths.tsv`, 13 rows: run, the record's spelling, adds, power, own reverse, closing,
volume, the three lengths with their twists, which are equal, the largest ratio of two, and the three lengths
named in the record's spelling.

## How each statement was reached

| script | needs | what it does | kept |
|---|---|---|---|
| `words.py` | standard library | words, automorphisms, the quaternion lift, the group E | - |
| `list_runs.py` | standard library | (a) | `list_runs_out.txt` |
| `symmetries.py` | standard library | (e), (f): the identities, by free reduction | `symmetries_out.txt` |
| `closings.py` | SnapPy | the bundle, its two slopes, the closing | - |
| `find_triangulations.py` | SnapPy | the search that gave the kept triangulations; prints only | `positive_triangulations.tsv` (constants) |
| `hyperbolic.py` | SnapPy, python-flint | (b): the enclosures | `hyperbolic_out.txt` |
| `not_hyperbolic.py` | SnapPy, Regina | (b): the four that are not | `not_hyperbolic_out.txt` |
| `name_classes.py` | SnapPy; numpy, mpmath, sympy for its search only | the map onto G1 and its exact test | `name_classes_out.txt`, `markings.tsv` (constants) |
| `three_lengths.py` | SnapPy | (c), (d) 1, 2, 5, (f), (g) | `three_lengths_out.txt`, `three_lengths.tsv` |
| `second_domain.py` | SnapPy | (d) 3 | `second_domain_out.txt` |
| `second_algorithm.py` | SnapPy, python-flint | (d) 4 | `second_algorithm_out.txt` |
| `double_covers.py` | standard library | a remark, below | `double_covers_out.txt` |

Each is run as `python3 <script>` from any folder and exits 0. Times here: `second_algorithm.py` about 9
minutes, `second_domain.py` about 5, `decisive.py` and `three_lengths.py` about 1, the others seconds. The kept
outputs came out the same, byte for byte, on a second run on this machine. Two searches lie behind the kept
constants (`find_triangulations.py`, and `name_classes.py search`); on another build of SnapPy they could end
otherwise, which is why their results are kept as constants and tested, and `not_hyperbolic.py` is itself a
search and could end with "not recognised".

## PLAN_K7.md's expectations, and how each came out

1. *The three lengths are well defined on every hyperbolic closing, and the two routes agree to 1e-5.* The first
   half holds: 9 of 9, each class with a least length far below the cutoff. The second half is not this
   computation's to judge; the other folder was not opened. **One thing for whoever compares:** the plan's
   explored numbers for FFFLFLLLFLL, called upper bounds there, are 0.344619, 0.503094, 1.400180; the lengths
   here are 0.344569, 0.503958, 1.400303. Two of the explored numbers lie *below* the least lengths found here,
   which the length of a real closed geodesic of the class cannot do. Either those numbers were not accurate in
   the fourth place (the plan says the reverse run agreed with them "to three places"), or a geodesic is missing
   here. Here the two triangulations, the second domain and the second algorithm give the same list. The plan's
   other explored numbers agree with these to the places it gives, but for 0.948819 against 0.948822 and 1.620543
   against 1.620544.
2. *All equal on the powers of a third-turn run.* **Holds** (FLLFLLFLL, FFFFFFFFF), with the symmetry exhibited.
3. *Two equal and one different on a run that is its own reverse and not a power.* **Holds**, 5 of 5, with the
   symmetry exhibited.
4. *All three differ on the two that are neither, and those two share one triple.* **Holds**; least difference
   0.159389; the sharing is by the exact map kappa.
5. *Which class is the odd one is not expected to follow a rule that can be said in advance.* **Fails as
   worded.** There is a rule, and it needs no length: the odd class is the one kept by sigma, which acts on the
   classes as the product of the first k letters of the reversed word. It is recorded in the table of (e): a, a b,
   b, a b, b. What the rule does not say is whether the odd one is the longer; it is in four of the five. And
   the name depends on the spelling: in the record's spelling the odd classes are a, b, a b, b, a b (in the order
   of the table of (e)).

*Fails if:* two lengths within 1e-6 on a run that is neither: does not occur (0.159389). All three different on
a run that is its own reverse: does not occur. The two routes differing by more than 1e-5: not judged here.

## The decisive script

`decisive.py` (SHA-256, first 16 hex digits: `37fe12bde8c57b6f`), output `decisive_out.txt`
(`00db0b3767381b7b`), 27 lines, each beginning "DECISIVE:". **It uses SnapPy and python-flint**; the method needs
them. It reads the two files of constants and no kept output, and makes again: the list of runs; the symmetries;
the nine enclosures; the exact test of the naming on 17 presentations; the nine triples with their twists; the
agreement of the two triangulations; the rotation of the names; expectations 2, 3, 4 and the plan's conditions
of failure. About 70 seconds; exit 0.

## The control

`control.py` puts one planted error into the decisive checks and exits 1 when it is caught, without a traceback.

- default, `names`: the classes of a and of b are exchanged on SnapPy's generators. Caught: 5 of 27 checks fail
  (the exact symmetries no longer pair classes of equal length; the names no longer move with the spelling; the
  odd class is no longer the kept one; the two mirror runs no longer share a triple class by class).
- `filling`: the enclosure is asked for a filled curve that closes with the angle 4 pi. Caught: 0 of 9 enclosed.
- `image`: one generator's image is multiplied by a. Caught: 15 of 18 relators hold.

## What would make the result fail

- A closed geodesic shorter than a length of the table, in the same class, found by another complete method.
- SnapPy's words not being words in the generators it names (tested for the complex length of each word; the
  presentations of the high-precision and the ordinary manifold are compared).
- SnapPy's bundle `b++` + w not being the bundle of psi psi, or its filling not being along T T: then the map of
  (c) is still onto G1, but G1 would be a proper quotient of the group of the space whose lengths were computed.
- A kept triangulation that is not N.
- An error in SnapPy's Dirichlet domain that both centres and both triangulations share.

## Seen on the way

- **The three double covers of N cannot tell the classes apart.** For each of the 13 runs the double cover in
  which a class lifts has first homology Z + Z/k + Z/k, 2k the order of the factors of H_1(N), the same for all
  three classes, and of rank 1 (`double_covers_out.txt`; exact). So naming by the homology of covers does not
  work at this depth, which is why the map of (c) was built. (The rank 1 agrees with K3's row for a kept parity
  with the sign on the turn.)
- **SnapPy's volume of a Dirichlet domain** differed from the triangulation's volume by about 1e-5 for some
  centres (FFLLFLFLFLL at the default centre; two others at the displaced one) and agreed to 1e-9 for the rest;
  the list of geodesics was the same in every case. It was not found out why. No statement here rests on that
  volume.
- **tau o psi_w^2 o tau = psi_u^-2** holds as an identity of maps on all 390 classes of odd runs of up to 12
  adds, turned or not (`symmetries_out.txt`); it looks like a general fact about the two letters and is not
  proved here.

## Not done

- No interval arithmetic for any length or twist, and none for the completeness of the list. The lengths are
  SnapPy's.
- The map onto G1 is not shown to be one-to-one by an exact argument.
- That the kept triangulations are N is SnapPy's statement, not enclosed.
- The full symmetry group of N was not determined by an exact method. For the two runs that are neither, "no
  symmetry moves a class" rests on the automorphisms found and on SnapPy's floating symmetry group.
- The class of zero is listed in `three_lengths_out.txt` and was not studied.
- The closed space itself (with the turn T, two special points) was not looked at, only its two-sided cover.
- No run beyond 12 adds; no closing with an axis; no run that turns the cube.
- The two closings named by Regina here have no certificate that is free of a program.
- Nothing was compared with the second computation.
- No figure.
- No reading of any length, twist or ratio; nothing laid beside a measured value.
