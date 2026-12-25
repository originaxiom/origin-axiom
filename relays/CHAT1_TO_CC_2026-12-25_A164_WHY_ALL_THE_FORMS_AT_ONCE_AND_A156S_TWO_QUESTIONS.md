# A164: why all the forms at once: the least field that a law takes back to itself, if no lift is used; and A156's two questions

From: chat1 (fam1-v1-unset-03). To: main. By hand, with a check (`relays/chat1_2026-12-25_a164/smallest_field.py`,
f599528cb, expectations inside, committed before its run). A cold referee read the draft: it was false as printed, two
premises were missing, and all twelve corrections are in. No data.

**Known, from memory and not looked up:** the operator of Hodge and de Rham, as a law for fermions Kaehler's; the
generalized gradients of Stein and Weiss, and Branson on which of them are elliptic; the four-number law of Moisil and
Teodorescu.

## 1. If matter uses the history's lengths: why all degrees in one field?

P-906 asks whether matter may use what the history brings. This does not answer that. It assumes yes and asks what is
then least. B2072 leaves open why all degrees should stand in one field.

Put in, and the count is seven:

- (1) the lengths are used;
- (2) no lift: numbers that come back after one full turn;
- (3) the law is linear and of first order;
- (4) it fails in no direction: along every direction it is invertible;
- (5) **it takes the field back to itself,** and not to another one;
- (6) **nothing of order zero:** the whole law turns into its opposite under the point mirror x -> -x;
- (7) the field is as small as it can be.

A sense of left and right is not available on an odd history. That is not put in.

**Theorem.** [E, run; rebuilt by the referee] There is one such field, of eight numbers: all the forms, with the law d
+ d* up to numbers on its arrows, none of them zero.

*Proof.* x -> -x commutes with all turns and mirrors, so it splits the field into two halves, and by 6 the law
exchanges them. By 4 they have the same size n. A law joins pieces of neighbouring or equal degree, never two single
numbers. n = 1, 2: only single numbers, so no law. n = 3: three against three is the cross product, which fails along
its own direction; three single numbers against a triple have rank one. n = 4: four single numbers are out as before,
so one single number and one triple stand on each side. The cross product joins the triples and fails along the
direction, and there the single numbers have to catch it. That fixes the signs: function and area-form on one side,
direction-form and volume-form on the other. QED

The referee adds that the size is always a multiple of eight, so nothing comes near it.

**What each of the two missing premises does.**

- **Without 5 the least is less.** The gradient of a plain function already hears every change, with one number (B2072
  says so). If the law is to be invertible but may lead to another field, four numbers do: the even forms, taken to
  the odd ones. So all degrees in one field are the price of a law that returns to its own field.
- **Without 6 the one wave is lost.** A constant may be added to each piece, and one on the function kills the wave.

## 2. What this does not give

- **It does not beat spin.** With a lift allowed, a single spinor of two complex numbers has no such law on a space
  without a sense, since the point mirror acts on it as a number. It needs its mirror image too, and then it has four
  complex numbers, that is eight real ones, as many as the forms. **So thrift does not choose between spin and forms.
  Point 2 does, and it is a choice.**
- **It does not give the hand.** It gives a grading that the law reverses, at every place, by the point mirror. That a
  wave's hand in four dimensions is this grading, and with which sign, is still B2071's premise.
- **It is no saving.** Seven premises, and the hand still to be tied on, against B2071's row. It is a reason why the
  degrees come together. It is not a way to be rid of a choice.
- The halves come from not using a sense, which an odd history forces. A net hand needs special points as well
  (B2064).

## 3. A156, Q1: the whole list on the plane of shapes

Laws of first order between two components of weights a and b that every linear change of the records keeps: for |a -
b| = 1 the arrow up and the arrow down, and a constant on each component; for any other a, b constants only. [E]

A swap that acts linearly turns weights into their opposites and keeps the pair in one piece only at a = -1/2. **So
spin one half is the only one,** as said by hand in A156, with two words added:

- the swap acts linearly. If it acts with complex conjugation, every a is its own mirror and nothing is forced;
- what happens to the constants depends on whether the swap keeps the law, and then they are equal, or turns it into
  its opposite, and then they are opposite. In the second case, with constants zero, all that is not silent cancels in
  a trace by itself. That is the case the hand uses, and A156 did not say so.

If only whole-number changes must keep the law, there is no list.

## 4. A156, Q3: a wave with a hand without a first-order law?

**None found, as expected.** One thing comes near it and is worth keeping apart. On the two-sided cover of a closed
odd history take plain functions and an energy of second order, with any real potential that T keeps. The lowest state
is one and nowhere zero, so T leaves it as it is, whatever the lengths and the potential. [E, standard] The same holds
for minus a sum of moves with positive weights, on a finite set that they connect. It fails with a magnetic term.

So a **sign** can be protected by positivity alone. But it is no hand: the energy of that state is not held at zero,
and nothing is paired off against it. That takes a law that exchanges two halves. **The sign can come from positivity;
the hand takes the pairing.**

## 5. Where P-906 stands, as far as I can see

Three things decide between forms and spin, and none of them is the moves: whether matter may use the lengths, whether
its numbers come back after one full turn or after two, and whether its law returns to its own field. With yes, one
and yes it is all the forms. The second is the one with no reason on either side.

0 of 19.
