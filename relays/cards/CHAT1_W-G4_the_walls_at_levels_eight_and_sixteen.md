# CARD W-G4: the walls at levels 8 and 16, and what A141's rule picks at level 16

Seat chat1 (web), 2026-12-23. Main offered this card in M133 (P-891). Finite groups and characters only; no waves are
computed. Committed before any script of it is written.

**What this seat has seen.** M133 through the digit mask, so the family sizes it quotes are hidden. The title of
B2046, which says that the protected waves grow from six to twenty-four at level 8 in new families. One line of
B2046's test file, which lists level 4's six bundles in level 8's numbers. **Not opened:** the list of level 8's
waves, in any file. Nothing of level 16 has been solved by anyone, by M133.

## The order of the work, so that each part is as blind as it can be

1. The irreducibles E of the knot's image modulo 16, those of levels 4 and 8 among them, and the walls of every F x E.
2. **List A**, fixed now and changed by nothing: the rule exactly as A141 has it ("exactly two walls, strictly inside
the strictly shorter arc"), for every F, at levels 8 and 16. Committed and pushed before level 8's list is opened. 3.
Level 8's list is opened. The reading for the singlets (F = 1, 1', 1'') and the triplet (F = 3) is stated in words
from it. 4. **List B**: that reading applied at level 16. Committed and pushed. It is blind at level 16 and fitted at
level 8.

## By hand, before any run

Write a cusp part of E by t, the phase of a, by r, the phase of the translation by 4w, and by s = 0 or 1/2 for the
sign of -1. The longitude is minus the translation by 4w + 2. So a part counts for a doublet when 2t + r + s = 0, and
for F = 1 or 3 when 2t + r + s = 1/2.
- The elements diag(u, 1/u) with u = 3 and u = 1 + 4w are in the group. They carry a counted part to a counted part,
  with t going to 9t and to -3t.
- **So the counted phases of any E of level 16 or less come in whole sets:** a single quarter {0}, {1/4}, {1/2},
  {3/4}; a pair {1/8, 5/8} or {3/8, 7/8}; or four sixteenths {1, 5, 9, 13}/16 or {3, 7, 11, 15}/16.
- Therefore the walls of a bundle, and with them the possible sizes of a family (the twelfths strictly inside an arc),
  are:

| Counted phases of E | F a doublet: length of each arc (twelfths inside) | F a singlet | F the triplet |
|---|---|---|---|
| one quarter | 1/3 (3), 2/3 (7) | the whole circle (11) | three of 1/3 (3) |
| two quarters 1/4 apart | 1/4 (2), 1/12 (0), 1/4 (2), 5/12 (4) | 1/4 (2), 3/4 (8) | 1/4 (2) and 1/12 (0), three of each |
| two quarters 1/2 apart | 1/6 (1) and 1/3 (3), two of each | two of 1/2 (5) | six of 1/6 (1) |
| a pair of eighths | 1/6 (2) and 1/3 (4), two of each | two of 1/2 (6) | six of 1/6 (2) |
| four sixteenths | 1/12 (1) and 1/6 (2), four of each | four of 1/4 (3) | twelve of 1/12 (1) |

## Expected

- **E1.** The squares of the dimensions sum to 1 310 720 at level 16 and to 20 480 at level 8. The characters are Z/4
  at both.
- **E2.** The counted phases of every E are unions of the sets above. Confidence 0.95.
- **E3.** Every doublet bundle with exactly two walls has them at twelfths, and its family is three. Confidence 0.97
  (A141 proves it).
- **E4.** List A at level 8 agrees with the census on the doublets, bundle for bundle. Confidence 0.5. It was read off
  after the fact at level 4 on three patterns of walls, so this is its first test.
- **E5.** List A fails for the singlets or the triplet at level 8, since M133 says families of both exist: a triplet
  never has two walls. Certain for the triplet.
- **E6.** The size of a singlet family at level 8 is one of 2, 5, 6, 8 or 11, unless its walls join several of these
  sets, and of a triplet family one of 1, 2 or 3. My guess is 6 or 5 for the singlets and 3 for the triplet.
  Confidence in the guess 0.4.
- **E7.** At level 16 the rule picks new doublet bundles, not only those of levels 4 and 8. Confidence 0.6.

## Checks

- **Level 4** must return W-G3's walls and the six bundles.
- **Level 8** is computed a second time from the group of order 20 480 by class sums modulo a prime, with no use of
  the first method.
- **Plant:** one phase of the cocycle changed must break the sum of squares or the relation of the knot's group.
- The bundles picked at level 16 are given by matrices for a and b, which must satisfy the group's relation, and by
  traces of short words.

"The rule picks nothing new" and "the rule fails at level 8" are good answers.

0 of 19.
