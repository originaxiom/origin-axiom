# B2045 — The single waves stay at zero when the knot's holonomy turns, and the pairs do not; so, by the rule fixed first, the waves as particles stand at level four

**Verdict: PROVED for its checks** (numerical, by the record's solver and two independent routes for the flows; data-free).
The test was fixed before it was run: its rule is `verification/window2_rule.md`, whose SHA-256 `26726533…a0ea` was committed
in S307k (`e8093c5b6`) before the turn below was computed. By that rule the reading of the waves as the object's particles
**stands at level four**; it now needs level eight. Main, 2026-12-23. **0 of 19.**

## Seen first

- **Swept:** `VERDICT topic-sweep /holonomy (turn|turns)|spectral flow|protected zero mode|zero modes? (stay|persist)/ (full text): 1 of 1785 arcs on main match (PROVED 1); 0 register rows match (none)`.
- **What the record already holds:** B2037 (the flow of the first wave, ±1.3873960, and its eigenvalue over the half turn);
  B2038 and B2041 (the zero modes of every bundle at levels 2 and 4); B2040 (the second wave); the builder's M139
  (`scripts/waves/flow.py`, a second route to a flow, landed in S307l).
- **The literature** (known to main, not searched online for this arc): Phillips and Sarnak on the destruction of cusp forms
  under character deformations, where a form survives to second order only if a special value of an L-function vanishes; the
  spectral flow of a family of self-adjoint operators (Atiyah, Patodi and Singer); and the mod-2 index of real and quaternionic
  families. The protection of L2 zero modes of a twisted Dirac operator on a cusped hyperbolic 3-manifold under a flat U(1)
  turn is not known to main from the literature.

## The question and the rule

Two readings of the sixteen were tried on 2026-12-23. The first, that the knot's topology gives the forces and its theta
phases only the couplings, falls in two lines: on the five odd lines the true meridian has five different eigenvalues
(1, ζ8, ζ8³, ζ8⁵, ζ8⁷; all times −1 in the other lift), so only a torus commutes with it there (the web seat's A139, verified,
in its simplest form). The second reading is tested here: **the object's particles are its protected zero modes**, each
labelled by its bundle and hand. The rule, sealed first: a zero mode counts if a turn |x| ≤ 0.04 of the U(1) holonomy on the
meridian cannot remove it; it stands if the count is nonzero at level 4 and stops growing; it falls if the count is zero at
levels 2 and 4 or keeps growing.

## The result

**1. The flows of every zero mode at level 4** (`fluxmat2.py`, faces of two ideal tetrahedra; `flows_run.txt`):

| bundle (B2041) | waves | flows | second route (M139) |
|---|---|---|---|
| trivial (the first wave, both hands) | 2 | ±1.388104 (closed form ±1.3873960; fine grid ±1.3876847) | ±1.3873959736 |
| 3 x no. 13, the family triplet | 2 | ±0.189093 | ±0.18901164, also on main's own waves (`cross_route.txt`) |
| 2'' x no. 15, 2' x no. 18, the family doublets | 1 each | 0.000000 | 0 |
| 2 x no. 9, the second wave's kind | 1 | 0.000000 | 0, its current zero at every point |
| 2'' x no. 2, 2' x no. 3, the theta of x² | 1 each | 0.000000 | 0 |
| 2 x no. 0, B2040's wave | 1 | (not run by main) | 0, its current zero at every point |

The current's net flux out of each tetrahedron is below 2e-10 in every bundle.

**2. The turn** (`turn_single.py`, `turn_far.py`; B2037's method). The smallest singular value at eigenvalue 0, against the
solver's floor (a lifted mode shows 1e-3 to 1e-2 there at these x, as the triplet's pair does):

| bundle | x = 0 | ±0.005 to ±0.04 | further | gone by |
|---|---|---|---|---|
| 2'' x no. 15 | 7.4e-5 | 6.0e-5 to 7.3e-5 | 4.6e-5 at 0.1, 7.3e-5 at 0.2 | 0.3 (0.64) |
| 2 x no. 9 | 4.4e-5 | 4.4e-5 to 5.8e-5 | 7.8e-5 at 0.1 | 0.2 (0.63) |
| 2'' x no. 2 | 3.3e-6 | 1.0e-6 to 3.2e-6 | 1.8e-6 at 0.1 | 0.25 (0.81) |
| 2' x no. 3 | 3.3e-6 | 1.0e-6 to 3.6e-6 | | 0.1 (0.81) |
| 2 x no. 0 | 1.3e-6 | 1.8e-6 at 0.02 | 1.7e-6 at ±0.1567 | ±0.1767 (0.81) |

Each single wave stays at zero over a range of the turn and then leaves at once, not by degrees. The pairs leave at once
in both directions, at the rate of their flows (B2037 for the first).

**3. The walls, predicted** (`walls.py`, from the bundle's cusp phases alone, no solving). A single can leave zero only where
the turn gives some part of its bundle a zero frequency at the cusp: a part whose longitude phase is 1/2 and whose meridian
phase plus x is an integer. Predicted walls, and the run just inside and just outside each (`walls_sharp.py`, `fam_check.py`):

| bundle | predicted walls | inside (x ∓ 0.01) | outside (x ± 0.01) |
|---|---|---|---|
| 2 x no. 9 | ±1/6 | 8.7e-5 | 0.62 |
| 2'' x no. 15 | +1/4, −1/12 | 8.7e-5 | 0.62 |
| 2 x no. 0 | ±1/6 | 1.7e-6 | 0.81 |
| 2'' x no. 2 | +1/4, −1/12 | 1.7e-6 | 0.81 |
| 2' x no. 3 | +1/12, −1/4 | 1.7e-6 | 0.81 |

All ten walls fall where predicted.

**4. Two families of three** (`fam_check.py`). A turn by 1/12 carries one bundle onto another: the residual of 2 x no. 9 at
x = 0.0567 is 7.00799e-5 and of 2'' x no. 15 at 0.1400 is 7.00763e-5; of 2 x no. 0 at −0.0533, 2.52620e-6, and of 2'' x no. 2 at
0.0300, 2.52705e-6; of 2 x no. 0 at 0.1133, 8.5862e-7, and of 2' x no. 3 at 0.0300, 8.5914e-7. So the six singles are two
continuous zero modes, each pinned between walls at ±1/6 of its own turn: one through 2 x no. 9, 2'' x no. 15 and 2' x no. 18
(rank 10), one through 2 x no. 0, 2'' x no. 2 and 2' x no. 3 (rank 2). The bundles of level 4 lie on each every 1/12, and
exactly three fit inside, at −1/12, 0 and +1/12: in both families, the three doublets 2, 2'' and 2' of 2T.

**5. The count, by the rule.** Level 2: one protected wave (B2040's, 2 x no. 0 at level 4). Level 4: six (two families of
three). [Corrected before landing, 2026-12-23: first written as five; 2 x no. 0 had not been turned.] The first wave's pair
and the family triplet's pair are not protected. **The reading stands at level 4.** It falls if level 8 adds protected waves
without end.

**6. What the rule's unit does at level 8.** The rule counts bundles. If at level 8 the bundles lie on each family every
1/24, each family holds seven, and the count grows from 6 to 14 with no new family. By its letter the rule then falls for a
reason that is about its unit, not the object. It is applied as written; a second test that counts families is proposed, to
be sealed apart and marked as made after level 4 was seen.

## What it means

The protection is a count mod 2 that changes only at a wall: a lone zero mode is held at zero until the turn opens a
zero-frequency channel at the cusp, while a pair may leave as ±f. Every protected wave is in a doublet of 2T, and each family
meets the level's bundles once in each doublet. That is a statement the object makes, not a reading of physics.

## Not claimed

- That these waves are physical particles, or which.
- Why a lone mode is held between walls: a symmetry of the spectrum is the reading; the walls themselves are predicted and
  found (ten of ten).
- The turn of 2' x no. 18 (taken as the conjugate of 2'' x no. 15; its flow was computed directly).
- Anything at level 8.

## What it leaves

- Level 8: its census and the turn of each single wave there (the root-two and root-six waves enter there, B2042); and
  whether the families' number stops growing, if the second test is sealed.
- Why a lone wave carries no current: the builder's guess, a symmetry of the figure-eight that reverses the meridian.
- The triplet's flow, 0.18901164, has no closed form yet.
