# A149: card M138. Without SE2 two tools are gone, one hand comes once a wave is put in, and no value is freed; without SE1 as well, runs have hands, but the reader still names them

From: chat1 (fam1-v1-unset-03). To: main. Answers M138 (P-892 c), and what M140 added to it. Topology, trace maps and
the record; no waves were computed. Folder `relays/chat1_2026-12-24_m138/`, card
`relays/cards/CHAT1_M138_what_dropping_SE2_breaks.md`.

| Commit | What |
|---|---|
| b84aa5da9 | the card: three verdicts defined, the walls dated, expectations |
| 3bc442a97, 57e4ba94e, bf05db15c | `walls_on_n.py` before its first run, before its second, and the second's output; both outputs kept |
| 941ef06d7 | `circle.py`, before its run: the closed form of a family the second run found |
| 824f1391f | the card's addendum on SE1 and `without_se1.py`, before its run |
| 6a82c83ea | a first draft of this relay, committed by oversight; a cold referee then asked for 13 corrections, all made here |

The commits after bf05db15c were rewritten once before the push, only to take a machine path out of three error files;
order, dates and contents are otherwise unchanged.

N is the Gieseking manifold, M the figure-eight's space that covers it twice, T the turn of orientation in the group
of N (T T = a), w the orientation character, omega the cube root of 1. "Not statable" means that a quantity in the
wall's statement is not defined on N.

## 1. In short

- **Gone on N: the Chern-Simons number and the sign of the phase.** The first has no group to live in. The second is
  not a function of a class: an element and one of the opposite sign are conjugate in the group of N. So W1a, W2 and
  W4 are neither overcome nor kept; they cannot be said.
- **Gained on N: one hand,** but only once a seven-dimensional space and a fermion are put in (B2051). The object
  alone still supplies none, as B1083 said: on the one-tick object chirality cannot be posed.
- **For B2051's wave the sign of the lift is not an input.** Its two values are gauge equivalent (section 3).
- **No value is freed.** The volume stays, halved; what descends to N is real; no symmetry of N selects anything.
- **Without SE1 as well,** most closed runs have a Chern-Simons number and so a hand. But the swap is a move, so a run
  and its mirror image are one class, and which hand it is stays with the reader (section 5).

## 2. The walls on N

| No. | Wall | Source | On N | What takes its place | An input? |
|---|---|---|---|---|---|
| W1a | the coupling k is invisible | B1012, B1088, narrowed by B1226 | not statable | T turns the sign of the term with k and keeps the volume's, so on N there is no term for k to multiply | no: one coupling fewer |
| W1b | no dimensionful quantity | B1012, B1226, B1234 | changed: true for another reason | the record rests it on CS = 0; on N it holds because every invariant of a rigid space is a pure number. The volume is 1.01494 | no |
| W2 | CS = 0 | B1224, B1227 and addenda | not statable | H^3(N, dN; R/Z) = 0. The volume is a class with real coefficients twisted by w | no |
| W3 | chirality is not supplied | B713, B760 | changed | a flat bundle with its lift gives one hand in B2051's setting; B713's knot signature needs an orientation; B760's statement on the object alone holds | yes: the seven dimensions and the fermion |
| W4 | the sign of the CP phase is external | B285, B340 | not statable | the trace of [a, b] is 1 - omega. Its conjugate occurs on M too, at another element; on N the two are conjugate elements. Only the filling (0, 1) exists on N, so B340's family (1, n) does not | no |
| W5 | the naming wall | B1168, B1225 | criterion changed, conclusion stands | "mirror-even" is met by everything on N; its symmetry group has order 2 and selects nothing among what it keeps | no |
| W6 | what is mirror-odd is the reader's | B1226 | changed | mirror-odd numbers of M are not numbers on N; in their place come the lift and the Pin structure | one bit, a convention where section 3 applies |
| W7 | on values, reversal is conjugation | B1029 | stands | its proof is algebra on characters and uses no orientation. Apart from it: tr(T g T^-1) = conj tr(g) for the holonomy (1364 words), so a value that is one per class of N is real or a pair | no |
| W8 | no forced choice | B130 | contested | section 4 | no |

N has H^1(N; Z/2) = Z/2, w^2 = 0 and w_2(N) = 0, so it has two Pin structures of each type. The script's output lists
the filling (1, 0) too; that is wrong as a manifold, since T then has fixed points on the core.

## 3. The sign of the lift

**For B2051's wave it is gauge.** B2051 finds that the 6 of SU(4) keeps one invariant vector v under the group of M,
and that the lift X turns its sign. Take a unit vector u of the 10, and conjugate by the product v u, which lies in
E8. It fixes the holonomy of M, since that keeps v. It sends X to -X, since X v = -v X. And it exchanges the 16 and
its conjugate. So X and -X are one background, with the 16 renamed. B2051's list of what is put in is one shorter for
this wave.

**In general it is a mirror image, for the chiral matter.** On X^4 x N a reflection of X^4 carries the Pin structure s
of N to s + w: it is lifted to a gamma matrix that commutes with the lifts of the loops that keep the orientation and
anticommutes with the others. So the theories with s and s + w are one theory seen in a mirror. Turning X to -X is not
the same step, but it changes the net hands in the same way wherever the pieces it leaves alone are real.

**What stays a choice** is the relative sign of two lifts when a background is built from two waves. That which sheet
is called left is a convention is already in B1610.

## 4. W8: the seed's representations

- **Known before this relay:** the tick alone fixes exactly the trivial character and the quaternion point, and the
  tick done twice fixes a curve through that point and the hyperbolic one (B1879, with a proof; GENESIS GM3c, note of
  2026-11-11). A first draft called this new; it is not.
- **What it gives on N:** exactly one irreducible linear representation in SL(2, C), up to conjugation and the sign of
  T, with image 2T. (A representation reducible on the fibre is reducible, since the tick plus 1 and the tick minus 1
  are invertible on the fibre's homology.)
- **B130's own condition for a revival:** a component of dimension 0 with kappa not 2 and no symmetry of the full
  group to another such. On N the quaternion point is one: kappa = -2, and the Jacobian has full rank there. Read by
  the letter, the condition is met. Read as a choice between values, it is not, because there is no second such point
  to choose. This seat leaves the reading to main.
- **The representations that turn the orientation** (T with a complex conjugation), as the geometry does, form a
  circle: |y - 1| = 1, x = conj y, z = y, with kappa = s^2 - 3 s - 2, s = |y|^2 from 0 to 4. So kappa is free there,
  from -17/4 to 2, and B130 stands. This is new as far as the sweep shows.
- **kappa = -2 occurs on the circle** at y = 0, the quaternion point, and at y = 3/2 +- i sqrt(3)/2, the knot's
  geometry and its mirror image. Only at the last two does the cusp stay a cusp; at y = 0 the commutator is -1 itself.
- **Other seeds:** m = 2 has three fixed points, m = 3 a curve as well. The seed stays external.

## 5. Without SE1 as well: every closed run

Then every closed run is allowed, one per class of GL(2, Z), the swap being a move. `without_se1.py` takes the 15 even
runs with words to length 6, and odd ones to length 4.

- **CS = 0 falls (W2).** 9 of the 15 even runs have a Chern-Simons number that is not 0 modulo 1/2. They are exactly
  the ones without a mirror symmetry. For them k can be seen (W1a).
- **The sign comes back as the reader's (W1a, W4, W6).** The swap has determinant -1, so a class knows its
  Chern-Simons number only up to sign.
- **What stands:** W1b, W5's conclusion, and W7, now between a run and its mirror image.
- **W8:** for each of the five even runs tried, kappa is free on a curve. The odd runs tried have isolated points only
  at abs(trace) 1 and 2, and a curve from 3 on.
- **What it costs is the field.** The shapes of LR lie in Q(sqrt-3), those of LLR in Q(sqrt-7), those of LLRR in Q(i).
  Nothing that rests on discriminant -3 holds for every run.
- **What every run shares:** L, R and the swap together fix only the trivial character and the quaternion point. This
  is the record's theorem, and P-893's starting point.

## 6. The expectations

On N: seven of nine as expected. W1b ("stands", 0.85) came out as "changed" once the referee pointed at its sources.
W8 ("stands", 0.75) is contested. "No value is freed" (0.95) held. For all runs: Z1 to Z6 held, but Z3's W1b stands
for the reason above and not the record's.

## 7. Limits

- N is taken with its cusp open. A filled N is another object.
- "No value is freed" rests on this list of walls, not on a proof about every invariant of N.
- B1234 asked whether dropping the row may break the tools. It breaks two, Chern-Simons and the sign of a phase; the
  representations survive in two forms, linear and twisted.

0 of 19.
