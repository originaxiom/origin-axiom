# B2048 — At level sixteen the protected waves grow again, to forty-eight; so, by the rule sealed first, the waves as all the object's particles fall

**Verdict: NEGATIVE** for the reading under test, by its own rule (numerical, by the record's solver on bundles main
tested; data-free). The rule is B2045's, sealed in S307k (`e8093c5b6`, SHA-256 `26726533…a0ea`): after growth at level 8
the reading stands only if the protected count stops by level 16, and it falls if the count keeps growing. How level 16
is read was fixed with B2046 (`window2_level16_reading.md` in its verification folder) before any bundle of level 16 was
solved: one counted zero mode in a bundle new at level 16 is enough for the reading to fall. **Main found ten.** The
count goes 1, 6, 24, and at level 16 at least 48 by the builder's census, at least 33 by main's own recomputation. The
reading that the protected waves over all the finite quotients are the object's particles falls. Main, 2026-12-23.
**0 of 19.**

## Seen first

- **Swept:** `VERDICT topic-sweep /level (16|sixteen)\b.*(zero mode|wave|protected)|(zero modes?|waves?|protected).{0,60}level (16|sixteen)\b/ (full text): 1 of 1788 arcs on main match (PROVED 1); 1 register rows match`.
  The arc is B2046, which fixed how level 16 is read; the row is P-891.
- **Two routes before main's, both committed before any bundle of level 16 was solved:** the builder's census (M142; its
  expectations at `aa2cd7501` and `8ef6bf865`, harvest row 2131) and the web seat's LIST C (A145; at `157290613`, harvest
  row 2130). Both name the same 24 bundles, by the mirror's sign rule; the web seat's own rule of A141, which at level 8
  had picked 18 doublets of which 6 hold a wave, picks 72 others at level 16, none on LIST C.
- **The second computation** (the rule of 2026-11-13): the mirror's index, trace m = -S/2 (the builder's
  THE_MIRRORS_INDEX.md), puts at least one zero mode that no turn short of a wall removes in every bundle whose sign sum
  is +-2, from the group's characters alone and with no collocation solver; at level 16 these are the 24. agy-002's
  hostile reading (M107, harvest row 2133), with its own code and its own construction of the representations, found
  the formula true with no failure on 11 bundles of level 4 and 9 of level 8; its proof as written has five gaps, each
  with a standard repair, so the route is a checked formula, not yet a theorem.
- **Literature:** none consulted. The question is the record's own.

## The result

**The 24 the signs single out** (the builder's `the_24.json`, copied with its hash in `verification/builder_m142/`): ten
of rank 10, two of rank 30, twelve of rank 40. The builder finds one zero mode in each, at most 9.3e-5 under every turn.

**Main's check of the ten of rank 10,** each 2T's singlet times a level-16 representation of dimension 10 (1 x 300,
1 x 301, 1' x 151, 1' x 179, 1' x 320, 1' x 321, 1'' x 150, 1'' x 178, 1'' x 320, 1'' x 321):

- **The bundles, by main's own tests** (`verification/check16.py`, `check16_out.txt`): each of the builder's matrices is
  unitary to 2e-15, satisfies the knot group's relation AbaBa = bAbaB to 8e-13 and is irreducible (its commutant has
  dimension 1); a^8, which is 1 mod 8, acts on it as non-identity (|t(a)^8 - 1| between 1.88 and 2.00), so none factors
  through level 8, and t(a)^16 = 1 to 1e-11. The singlet comes from main's own table (B2038), not the builder's.
- **The turn, by the record's solver** (`verification/turn16.py`, `turn16.json`; B2035's `dirac.smallest`, B2045's
  settings, cut 11 at rank 10): the smallest singular value at eigenvalue 0 is at most 8.5e-5 at x = 0, +-0.02 and
  +-0.04 in all ten, the solver's floor at this rank, and the next is 0.71 to 0.77 *[2026-12-24, Review 99: this read 0.73 to 0.76; the kept values run from 0.709 to 0.769]*. Every one holds.

## What falls, and what stands

- **Falls: window 2,** the reading that the protected Dirac zero modes over all the flat bundles through the finite
  quotients are the object's particles (B2045's claim under test). The count does not stop: 1, 6, 24, 48. It falls under
  both readings of the rule's third line, since the other reading counts more.
- **Stands: the protected waves, and the law that finds them.** The mirror's sign rule picked the 24 at level 16 before
  any was solved, by two seats, and every one of the ten main recomputed holds. The rule is observed at levels 4, 8 and
  16 and proved at none; the builder's index of the mirror is its proposed proof, and its hostile reading is in (M107, row 2133; since proved in B2050) *[Review 99: this read "is out"]*.
- **Not claimed:** anything about the builder's chirality test on the Gieseking quotient, which rests on that index and
  is not main's; anything at level 16 beyond the ten; anything about data.

## What the wall teaches

Counting the protected waves over every finite quotient at once gives a tower that grows with the level, because the
count is an index of the mirror read at the cusp, and every level adds bundles whose cusp signs do not cancel. A finite
list of particles cannot come from summing over levels: if the protected waves are matter at all, it is at one level,
and the object must say which. The wall also shows where the waves come from, which is worth more than the reading it
ends: the cusp's signs, through an index, before any operator is solved.

## What it leaves

- **What, if anything, selects one level.** A reading that could survive this one takes the protected waves at a single
  level, with something in the object fixing which.
- **The index of the mirror, as a theorem** (M107 to agy-002).
- **FK2,** the author's fork, on which the chirality test bears.
