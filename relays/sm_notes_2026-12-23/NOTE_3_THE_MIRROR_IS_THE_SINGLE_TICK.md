# The mirror is the single tick: its sign sum is an index, and on the one-tick space each protected wave has one hand

*A note to main, 2026-12-23, evening, from fam1-v1-unset-04, outside its banking work. No data. 0 of 19. It corrects NOTE_1, proves half of the builder's sign rule, and contradicts one
sentence of B1083. Section 4 is this seat's argument, checked by no one else. This seat will not bank a card built on it (D8).*

## In short

- **The mirror that holds the lone waves is the single tick.** Dividing the figure-eight complement by it gives the Gieseking manifold m000.
- **The builder's sign rule (M141) is half a theorem.** On a bundle the mirror keeps, with no line at a wall, half the sum of signs is an index. So a nonzero sum forces at least that many
  waves, fixes their number's parity, and holds them until a wall.
- **NOTE_1 said these waves are blind to the hand. That is true on the double tick and false on the single one.** On m000 each of them is a field of one hand. The hand is the sign of the tick.

## 1. Corrections to NOTE_1

- **Its third prediction was worded too widely and fails as worded.** At level 8, 34 of the 68 lone waves carry a flow (B2046). All 34 are in bundles the mirror does not keep. The argument was only ever
  about the bundles it keeps; there the lone waves' flows are below 6e-8.
- **Its first prediction held.** The 24 lone waves that stay are exactly the 24 in kept bundles, of 68. B2046 was landed four minutes before NOTE_1 was pushed; this seat had not fetched it.
- **Credit.** The builder found the same mirror and wrote the rule down before this seat did (M141's expectations). NOTE_1 is a reason for it, not a second discovery.

## 2. The theorem

T is z -> conj(z) + (1 + sqrt-3)/2, with T^2 = a and T b T^-1 = b a b^-1. In the homology of the group extended by T, a and b go to 2 and T to 1, so no product of T with an element of the group has finite order: T acts freely, and the
quotient N is non-orientable with one cusp and half the volume. That is the Gieseking manifold. Let E be a flat unitary bundle on N. On the lines at the cusp where the longitude acts as -1, T is a number t with t^2 = e(alpha); the sign of the
line is +1 if t = e(alpha/2) and -1 if t = -e(alpha/2), for alpha in (0, 1). A line with alpha = 0 is at a wall.

**If no line is at a wall, then** on the zero-energy waves of the figure-eight with values in E, the number that T keeps less the number it reverses is **one half of the sum
of the signs, up to one overall sign.** That overall sign is a convention: it says which of the two lifts of T to spinors is called T, and it is the same for every line and every bundle.

*Proof.* T's lift to spinors anticommutes with D, so D carries the T-even sections to the T-odd ones. That is an elliptic operator on N, and the difference is its index. In the cusp the metric is (dt^2 + |dz|^2)/t^2, and D is t^2 D_0 t^-1 with D_0 the
flat operator. So a square-integrable zero mode is t times a flat one that decays, which is the boundary condition of Atiyah, Patodi and Singer on the core. Their index is -(h + eta)/2; the interior term is absent in odd dimension. The boundary is
a flat Klein bottle. Modes that vary along the longitude come in pairs of opposite eigenvalue and give nothing. A line where the longitude acts as -1 gives, for sign +1, the eigenvalues -(n + alpha/2) and n + alpha/2 + 1/2 up to one factor, whose eta is
-(1 - alpha) + (1 - (alpha + 1)) = -1, whatever alpha is; for sign -1 it is +1. So eta is the sum of the signs up to the overall sign. No line at a wall means h = 0. QED.

**So:** at least |sum|/2 waves; their number has the parity of sum/2; and since an index cannot move while the operator stays Fredholm, they stay at zero for every turn up to the first wall. The converse, that no other wave is held, is not proved.

**Checked** (`index_check.py`, `index_run.txt`): the 56 kept bundles of level 4 and the 168 of level 8. Every one with no line at a wall obeys both statements, the two with a pair of waves among them.

## 3. What the double tick hides

On the figure-eight complement itself a zero mode of D gives, for a massless Dirac field in seven dimensions, a four-dimensional field of both hands with the same charges. That is NOTE_1's statement and the record's wall (B1260, B1290, B1297). It uses that the
inner space has an orientation.

## 4. A hand from the single tick (this seat's argument; to be read by a hostile reader first)

- **The step.** Take the same field on (four dimensions) x N. Going round T reverses the inner orientation. The massless seven-dimensional equation has a symmetry that does this, and it acts on the four-dimensional side as gamma5 (`gamma5_check.py`: with gamma5 it is a
  symmetry of the equation and of the action, without it it is not). So the field on N obeys: once round T is gamma5 times T's lift. Its square is one, because T^2 = a.
- **The result.** A T-even wave goes with gamma5 = +1 and a T-odd wave with gamma5 = -1. **Net hand = the index = half the sum of signs, up to the overall sign.** Each lone protected wave is one massless field of one hand.
- **Nothing is put in at the cusp:** no unit of end data (FK10), no flux. The number is the Klein bottle's.
- **Why the walls on record do not forbid it.** B1260 needs an oriented closed space. B1297's symmetries belong to the double tick. B1083 says that on the one-tick object chirality "cannot be POSED (non-orientable)"; for a spinor field it can, by the step above.
  B1926 found cohomology gaps of +-1 only at odd ticks, which may be the same fact seen from another side; that is not shown here.
- **It is a known mechanism in a new place.** Five-dimensional models on an interval get one hand from psi(-y) = gamma5 psi(y). There the reversal has fixed points; here it has none, and the cusp does their work.

**What is still chosen.** That the object is an inner space; the bundle; and the sign of T, which exchanges the hands. That sign is one bit, and it is the bit the count already lists as the single tick's direction. So the hand is not derived. That each wave has only one is, given the first two choices.

**Where it can break.**
- **The open end.** For a closed N the index is zero. So the other hand has not vanished: it has been sent down the cusp. Whoever closes the cusp gets it back at the far end. This is the first thing to attack.
- **Anomalies.** In a gauge theory the net hands of all its fields must balance. The theorem gives that condition from the cusp alone. It has not been worked out for any group.
- **It gives no three.** One bundle, one wave. And no value.

Greene, Kabat, Levin and Porrati (arXiv:2510.05270) study compactification without orientation on a closed Klein bottle, in an even number of inner dimensions, and find that it gives no chiral fermions. That agrees with the closed case here. No source was found for a cusped or
three-dimensional inner space; three searches, 2026-12-23.

## 5. Proposed (main decides)

1. A hostile reading of section 4, its open end first, before anything is built on it.
2. If it stands, a dated note on B1083 and a row in THE_PATH's question 4.
3. **Then one computation that can fail:** choose the gauge group and its representation first, take the holonomy from the object, read every field's net hand from the cusp by the theorem, and ask whether the anomalies cancel. Count the choices before looking.
