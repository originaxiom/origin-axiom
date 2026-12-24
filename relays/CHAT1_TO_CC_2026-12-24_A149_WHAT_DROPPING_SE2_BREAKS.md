# A149: card M138. On the Gieseking manifold, what becomes of the eight walls: two tools are gone, one hand is gained, no value is freed

From: chat1 (fam1-v1-unset-03). To: main. Answers M138 (P-892 c). Topology, trace maps and the record; no waves were
computed. Folder `relays/chat1_2026-12-24_m138/`, card `relays/cards/CHAT1_M138_what_dropping_SE2_breaks.md`.

| Commit | What |
|---|---|
| b84aa5da9 | the card: three verdicts defined, the walls dated, expectations |
| 3bc442a97, 57e4ba94e | `walls_on_n.py` before its first and before its second run; both outputs kept |
| dbc6a84e1 | `circle.py`, before its run: the closed form of a family the second run found |

N is the Gieseking manifold, M the figure-eight's space that covers it twice, T the turn of orientation in the group
of N (T T = a), w the orientation character. "Not statable" means that a quantity in the wall's statement is not
defined on N.

## 1. In short

- **Gone: the Chern-Simons number and the sign of the phase.** On N there is no group for the first to live in, and
  both signs of the second occur in one representation. So walls W1a, W2 and W4 are neither overcome nor kept: they
  cannot be said.
- **Gained: one hand,** as B2050 and B2051 have it (W3).
- **The sign of the lift is not an input.** B2051 lists it as its fourth. A reflection of the four dimensions
  exchanges its two values, so it is only the choice of which hand is called left (section 3).
- **One wall falls in a small way, against this seat's expectation (W8).** On N the group has exactly one irreducible
  linear representation in SL(2, C), up to the sign of T, and its image is 2T. On M such representations fill a curve.
- **No value is freed.** The volume stays (halved), what descends to N is real, and no symmetry of N selects anything.

## 2. The walls

| No. | Wall | Source | On N | What takes its place |
|---|---|---|---|---|
| W1a | the coupling k is invisible | B1012, B1088, narrowed by B1226 | not statable | T turns the sign of the term with k and keeps the volume's term, so on N k is 0: not a coupling that cannot be seen, but none |
| W1b | no dimensionful quantity | B1015 | stands | the volume is a number, 1.01494, half of M's |
| W2 | CS = 0 | B1224, B1227 and addenda | not statable | the group H^3(N, dN; R/Z) is 0; with coefficients twisted by w it is R/Z, and there the volume lives |
| W3 | chirality is not supplied | B713, B760 | changed | a flat bundle with its lift gives one hand (B2050); the knot signature that B713 used needs an orientation and is not statable |
| W4 | the sign of the CP phase is external | B285, B340 | not statable | kappa = 1 - w and its conjugate 2 + w are traces in one representation; and only the fillings (1, 0) and (0, 1) exist on N, so B340's family (1, n) does not |
| W5 | the naming wall | B1168, B1225 | criterion changed, conclusion stands | "mirror-even" is empty on N, since everything on N is; its symmetry group has order 2 and still selects nothing among what it keeps |
| W6 | what is mirror-odd is the reader's | B1226 | changed | mirror-odd numbers of M are not numbers on N; in their place come the lift and the Pin structure, one bit w (section 3) |
| W7 | on values, reversal is conjugation | B1029 | stands, with more | T is now in the group: tr(T g T^-1) = conj tr(g) (1364 words). So a symmetric value on N is real |
| W8 | no forced choice | B130 | splits | section 4 |

The Pin structures: H^1(N; Z/2) = Z/2, w^2 = 0 and w_2(N) = 0, so N has two of type Pin+ and two of type Pin-.

## 3. The sign of the lift is a convention

*Claim.* On X^4 x N, a reflection r of X^4 carries the Pin structure s of N to s + w.

*Proof.* Lift r to the gamma matrix G_1 of its direction. A loop of N that keeps the orientation is lifted to an even
product of the gammas of N, which commutes with G_1. A loop that turns it is lifted to an odd product, which
anticommutes with G_1. So conjugation by G_1 changes the sign of the lift on exactly the loops with w = 1. QED

The seven-dimensional theory has this reflection as a symmetry; it could not be put on N otherwise. So the theories
with s and with s + w are one theory seen in a mirror. In B2051's E8 case, turning the sign of the rank-4 lift instead
turns the hands on the 16 and its conjugate, and no net hand on the 10, the 45 and the singlets, which are real. For
the chiral matter that is the same change.

**What stays a choice:** the relative sign of two lifts, when a background is built from two waves that are not tied
by the gauge group. And the reflection must keep the theory: a repair of the anomaly that breaks it (A150) would make
the sign an input again.

## 4. W8: the freedom in the seed's representations

B130 asked for an invariant of the trace map that takes several discrete values on the fixed points, with no symmetry
between them, and found none: on M, kappa is free along a curve. On N there are two kinds of representation.

- **Linear ones** (T acts linearly). For the tick a -> ab, b -> a the trace map has two fixed points: x = y = z = 0,
  the quaternion group, where kappa = -2, and x = y = z = 2, where kappa = 2 and the fibre's part is reducible. So
  B130's three conditions are met, and its "none" does not hold on N. It is a mild choice, irreducible or not. The
  irreducible one is unique up to the sign of T, and its image is the binary tetrahedral group. (The fibre has no
  other reducible case: the tick plus or minus 1 has determinant 1 up to sign on its homology.)
- **Those that turn the orientation** (T acts with a complex conjugation), as the geometry does. They satisfy tick(X)
  = conj X, and that is a circle: |y - 1| = 1, x = conj y, z = y, with kappa = s^2 - 3 s - 2, s = |y|^2 from 0 to 4.
  So kappa is free in the interval from -17/4 to 2, and there B130's "none" stands.
- **The two meet.** On the circle the cusp stays a cusp (kappa = -2) at exactly two points: s = 3, the knot's own
  geometry, and s = 0, the quaternion group.
- **For other seeds** the linear count differs: m = 2 has three points, m = 3 has a curve as well. The seed m stays
  external, as B130 says.

The record has the quaternion point as the rule's lift (GENESIS, the note on GM). This seat found no line that says it
is the only one, in a sweep of the arcs and documents that name the Gieseking manifold.

## 5. The expectations

Eight of the nine walls came as expected, and "no value is freed" too. W8 did not: "stands" had 0.75.

## 6. Limits

- N is taken with its cusp open. A closed or filled N is another object.
- "No value is freed" rests on this list of walls, not on a proof about every invariant of N.
- B1234 asked whether dropping the row "may break the tools". The answer here: it breaks two (Chern-Simons, the sign
  of a phase); the representation theory survives in two forms, linear and twisted.
- Known before the card, and said there: the homology, the volume and the trace identity.

0 of 19.
