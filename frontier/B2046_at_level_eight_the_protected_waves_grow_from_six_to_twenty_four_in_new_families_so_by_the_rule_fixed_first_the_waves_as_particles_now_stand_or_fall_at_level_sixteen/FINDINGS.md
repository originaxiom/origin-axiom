# B2046 — At level eight the protected waves grow from six to twenty-four, in new families; so, by the rule fixed first, the waves as particles now stand or fall at level sixteen

**Verdict: PROVED for its checks** (numerical, by the record's solver on bundles main tested by its own checks; data-free).
The rule is B2045's, sealed in S307k (`e8093c5b6`, SHA-256 `26726533…a0ea`) before any turn was computed: the reading of
the waves as the object's particles stands if the protected count at level 8 does not grow past level 4's, or grows and
stops by level 16, and falls if it keeps growing. **At level 8 it grows: six to at least twenty-three by main's own
recomputation, twenty-four by the builder's census.** So the reading has not fallen, and it no longer stands at level 8:
level 16 decides. How level 16 is to be read is fixed in `verification/window2_level16_reading.md`, committed with this
arc, before any bundle of level 16 is solved and before the card that asks for it. Main, 2026-12-23. **0 of 19.**

## Seen first

- **Swept:** `VERDICT topic-sweep /level (8|eight)\b.*(zero mode|wave|protected)|(zero modes?|waves?|protected).{0,60}level (8|eight)\b|SL\(2, *(O|Z\[w\])/\(?8/ (full text): 1 of 1786 arcs on main match (PROVED 1); 3 register rows match (QUEUED 3)`.
  The arc is B2045, which named level 8 as the test. The rows are P-891 (this test), P-889 (the other waves) and P-863
  (frame C's dictionary, whose Higgs direction sits at level 8 of the Weil representation: another construction, not a
  census of bundles). No arc computes Dirac zero modes at level 8.
- **What the record already holds:** B2041 (the census at level 4: 140 bundles, ten waves in eight); B2045 (the rule, the
  turn and the walls at level 4: six protected waves in two families of three); B2035 (the solver).
- **The seats:** the builder's census at level 8 (M141, harvest row 2121), with its expectations committed first
  (`f4ed87989`, before any new bundle was solved); the web seat's A141 (harvest row 2122), the walls and the size of a
  family from the group alone. The agy lane's blind census at level 8 (M49) has not reported.
- **Literature:** no online search was made. The question is the record's own.

## The question and the rule

Does the count of protected Dirac zero modes, over every irreducible flat bundle through the image of the figure-eight's
group in SL(2, Z[w]/N) crossed with 2T, stop growing as N goes 2, 4, 8? A zero mode counts if it stays an L2 eigenvalue at
lambda = 0, within the solver's floor, for every turn |x| <= 0.04 of the meridian's U(1) holonomy (B2045's rule).

## The result

**The builder's census** (M141; its tool's patch has tree `56416620dd7d…`, its outputs are copied in
`verification/builder_m141/` with their SHA-256; its README is cited at `5ae794211` on its branch, not copied, since it
names the tool's files, which are not on main):

| | level 4 | level 8 |
|---|---|---|
| bundles | 140 | 1148, of rank 1 to 60 |
| with no zero mode, one, two | 132, 6, 2 | 1078, 68, 2 |
| one, and it stays under the turn | 6 | **24** |
| families, by the turn | 2 | **8** |

**Main's check, of the part that decides.** Growth past level 4's six needs one protected wave in a bundle that is new at
level 8. Main took all 17 such bundles of rank 4 to 20 (the 18th, 3 x 163, is of rank 60) and two controls:

- **The bundles, by main's own tests** (`verification/make_reps.py`, `reps_check.json`): each is unitary to 6e-15;
  satisfies the knot group's relation AbaBa = bAbaB, found on the exact holonomy a = [[1,1],[0,1]], b = [[1,0],[-w,1]],
  to 2e-8; is irreducible (its commutant has dimension 1); has the character of the builder's numbered representation to
  3e-6; and is **new at level 8**: its character differs from its dimension on the 64 elements of the image that are 1 mod
  4 (`verification/level_check.py`), while the four level-4 representations the builder renumbers come out of level 4 to
  8e-7. The builder's families of 2T equal main's own (B2038's table) by character to 7e-15.
- **How the matrices were made:** with the builder's group code and its projection. Its rank test at 1e-9 refuses on
  main's machine (the character table carries about 1e-8 of rounding here), so main ran the same projection with the
  test at 1e-5 and let the checks above decide.
- **The turn, by the record's solver** (B2035's `dirac.smallest`, B2045's settings: height 0.74, 11 x 36 points, the cut
  by rank; `verification/turn_m141.py`, `turn_m141.json`), the smallest singular value at lambda = 0:

| bundles | rank | largest value at x = 0, +-0.02, +-0.04 |
|---|---|---|
| 1 x 19, 1' x 8, 1' x 14, 1'' x 13, 1'' x 14 | 4 | 1.3e-05 |
| 2 x 23, 2 x 24, 2' x 66, 2' x 70, 2'' x 59, 2'' x 63 | 10 | 7.4e-05 |
| 3 x 19 | 12 | 7.3e-05 |
| 1 x 163, 1' x 130, 1' x 146, 1'' x 143, 1'' x 146 | 20 | 7.1e-05 |

  Every one stays at the solver's floor under every turn. **The controls leave, as the census says:** the lone wave of
  1 x 47 (a flow of 0.2775) is at 8.7e-06 at x = 0 and 2.5e-02, 5.7e-02 at |x| = 0.02, 0.04, linearly; the one of
  2 x 98 (no flow) is at 6.3e-05 and 1.0e-02, 3.7e-02, as x^2 (the ratio 3.65; 4 for x^2, 2 for a line).

- **The lone waves with a flow pair off by conjugation** (`verification/conjugate_flows.py`): each of the census's 34 is
  cancelled by the opposite flow of its conjugate bundle, to 1.6e-13 (the conjugate found by the character table). This
  is the fact behind the level-16 reading's resolution of the rule's third line.

**So the count at level 8 is at least 6 + 17 = 23 by main's own recomputation, and 24 by the builder's census.** It grew.

## The families

The census's eight families: level 4's two, met in the same three bundles each and in no new one; two more of rank 10
with three members each; one of rank 4 and one of rank 20 with five each; one of rank 12 and one of rank 60 with one each.
No bundle of level 8 lies on a level-4 family's circle between the twelfths, so B2045's section on the rule's unit does
not happen: the growth is in new families, not in more members of the old. Twelve of the 24 are in 2T's doublets, ten in
its singlets, two in its triplet. The web seat's A141 derives the walls of the doublet bundles exactly from the group and
reads a doublet family's three as the twelfths strictly inside the arc between its two walls; the census's doublet
families at level 8 have three members each, as that says. The families of five and of one have not been read so.

## What it means

The protected count goes 1, 6, 24 at levels 2, 4, 8. By the rule fixed before the first turn, the reading of the waves as
the object's particles has not stood still at level 8, so it is now on its last test: if level 16 adds one protected wave
in a bundle new at level 16, it falls. The two readings of the rule's third line (a lone wave whose flow is cancelled by
its conjugate bundle's, 24; each bundle's own flow, 58) both grow, so the verdict at level 8 does not depend on which.

## Not claimed

- **Exactly 24.** Main recomputed 17 of the 18 new protected waves; the 18th (3 x 163, rank 60) and the census's other
  1130 bundles rest on the builder's census, one route. The agy lane's blind census is the second.
- **The mirror's sign rule** (the sum of signs is +-2 exactly where a wave is protected): observed at levels 4 and 8,
  proved at neither.
- **Anything at level 16.** Nothing from data.

## What it leaves

- **Level 16**, read as `verification/window2_level16_reading.md` fixes (card M142 to the builder).
- **Two faults in the builder's tool**, sent back with M142, so its patch is not landed: the representation's rank test
  at 1e-9 refuses on main's machine; and the census forks its workers after numpy has run, which deadlocks there (its
  own test of the command hung for two hours, its two workers idle). The census's numbers do not depend on either: main
  reproduced its deciding part by another solver.
- The families of five and one, read from their walls; the rank-60 bundle by main.
