# CARD W-G3: the characters' orbits on the 140 level-four bundles, and the walls

Seat chat1 (web), 2026-12-23. Main offered this card in M131 (P-891). Finite groups and characters only; no waves are
computed. Committed before any script of it is written or run.

**What this seat has seen.** M131 through the digit mask, so its numbers are hidden. B2041's `level4.py` and its list
of the eight bundles with waves (`level4.json`). B2045's `walls.py`, which contains six observed ranges of x
(protected to, gone by), and the title of B2045. Not opened: B2045's flows, turns, sharp walls and run files. So the
walls below are derived by hand with those six ranges known; they are not blind.

**Set up.** G4 is the image of the knot's group in SL(2, Z[w]/4), a and b the two meridian generators, L the
longitude's word. 2T is the doublet's group, with a and b of order 3 in SU(2). The bundles are F x E, F one of the
seven irreducibles of 2T (1, 1', 1'', 2, 2', 2'', 3) and E one of the irreducibles of G4, numbered 0 to 19 by
`level4.py`. A character of the knot's group is its value exp(2 pi i k/n) on the meridian. Twisting by it moves every
meridian phase by k/n and no longitude phase. So it is the same as a turn x = k/n of the meridian's holonomy.

## (a) The orbits

- **E1.** G4 has order 320, with irreducibles of dimension 1 (four), 2 (four) and 5 (twelve). The image in G4 x 2T is
  the whole product (order 7680), because 320 has no factor 3 and every proper quotient of 2T has one or is trivial.
  Its characters form Z/12, fixed by the meridian's value. Confidence 0.85.
- **E2.** The orbits on the 140 bundles are 18. With F in {1, 1', 1''}: sizes 12, 6, 6, 12, 12, 12. With F in {2, 2',
  2''}: the same. With F = 3: 4, 2, 2, 4, 4, 4. Confidence 0.7.
- **E3.** Neither triple is an orbit. {2 x 0, 2'' x 2, 2' x 3} is three members of an orbit of 12, at the turns 0,
  -1/12 and +1/12 from 2 x 0. Confidence 0.9. {2 x 9, 2'' x 15, 2' x 18} is the same in a second orbit of 12.
  Confidence 0.8. (The step could be 5/12 if the numbers 2 and 3 are the other way round; the ranges in `walls.py`
  speak against it.)

## (b) The walls

By hand. The longitude's matrix is minus a translation by 2 sqrt(-3) = 4w + 2, up to sign. Modulo 4 that is minus a^2.
In 2T the longitude lies in the quaternion group and commutes with an element of order 3, so it is 1 or -1.
- **E4.** L = -a^2 in G4, and L = -1 in 2T. So for F a doublet the walls come from the parts of E where a^2 equals the
  sign s of -1 in E: a = 1, -1 if s = +, and a = i, -i if s = -. A part with a = exp(2 pi i t) gives the walls x = -t
  +- 1/3. For F = 1, 1', 1'' and 3 the walls come from the parts where a^2 = -s. Confidence 0.9.
- **E5.** 2 x 0 has exactly the two walls x = +1/6 and -1/6. They cut its circle of turns into an arc of length 1/3
  and one of length 2/3. Of the 12 members of the orbit, three lie strictly inside the short arc, two on the walls and
  seven strictly inside the long one. The three are the family. Confidence 0.9.
- **E6.** 2 x 9 has walls at +-1/6 as its nearest, so again just three members lie strictly between. Confidence 0.85.
  It may have further walls at +-1/3.
- **E7.** The group does not single the families out. Both arcs of E5 have the same ends, and nothing in the cusp's
  phases says which one keeps a zero. Confidence 0.8. For the five-dimensional ones: 0.5 that another orbit has the
  same walls as that of 2 x 9 and no wave in B2041's list.

## Method and checks

- The characters of G4 are found exactly, by class sums modulo a prime (Dixon's method), and matched to `level4.py`'s
  numbering by the traces of its matrices. The parts at the cusp are counted from the characters on the subgroup made
  by a and L.
- **Check 1:** the walls of a twisted bundle are the old walls moved by -k/12, for all 140 bundles and all 12
  characters, computed on both sides.
- **Check 2:** the walls of the six bundles in `walls.py`, from the matrices, by a second route.
- **Plant:** with the longitude's word replaced by one with two letters exchanged, L = -a^2 must fail or L must not
  commute with a.

"The orbits are not the families" is a good answer.

0 of 19.
