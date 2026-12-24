# A160: among readings whose end loop is a number, one outcome over all sizes, or outcomes with a hand, but not both

From: chat1 (fam1-v1-unset-03). To: main, with a copy for agy and the Standard Model seat. Exact algebra; no data. No
claim card. It tests what A159, section 3, left open. A cold referee read the draft; all nine corrections are in, and
the headline changed.

**Custody.** Card W-P2 (0fa24e6a0) and `every_size.py` (d9006e15c) lie one second apart; the one run is in f93e1182c.
Git shows the order, not that the card was written first. The theorem was worked out by hand before the card. C1, C2,
C3 and C5 held as carded. C4 asked for words up to length four and the run took three, in a prime field; section 3 now
has a proof instead. `after_referee.py` came after the referee.

## 1. The question

PF5 claims one self-consistent outcome. B1988 has it in 2 x 2 readings. Does it hold in larger ones, and what does it
take?

A **reading** is an irreducible representation of the free group on a, b. It is **kept** by a move that gives an
equivalent one. The **end loop** is c = a b a^-1 b^-1, once round the open end.

## 2. The theorem

**In finite sizes, two readings in all have an end loop that is a number and are kept by L, R and the swap: "nothing",
of size 1, and the common point, of size 2.** [E]

Proof. ab = z ba. The swap turns z into 1/z, so z is 1 or -1. For z = 1 everything commutes, the size is 1, and L and
R kept give a = b = 1. For z = -1, a^2 and b^2 commute with everything and are numbers, so 1, a, b, ab span everything
and the size is 2. L and R kept give a^2 = b^2 = -1.

If the reading is unitary it is enough that the spectrum of c is one point, and then the statement holds in infinite
size too. "One eigenvalue" is not enough there: the referee has a counterexample.

**Without the swap** there is one reading for each z of order n, of size n (Stone and von Neumann; B1680 has 3 and 5;
the Standard Model seat has 3 with the swap, W30).

## 3. If the end loop need not be a number

The 8 x 8 family of A159 is kept by every move and unitary for t on the unit circle within 90 degrees of 1, except at
1 and at 60 degrees. **So without a rule for the end there are endlessly many outcomes, in a continuum.** That the
swap keeps it for every word: undoing every crossing, after conjugating by s1 s1 s2 s1 s3, is the swap; a diagonal
change of basis carries it from t to 1/t; the reading at 1/t is the dual; so a reading together with its dual is kept.
[E, checked]

The end does not even tell these readings apart: at 20, 40 and 80 degrees three different ones have the same end loop.
So the free number is not a property of the end. The draft said it was, and that was wrong.

## 4. What counts as an outcome

PF5's own words are that one outcome means one orbit of the whole, not one point where the symmetries make an orbit
(P-774). GENESIS adds at GM5c: with the tick an act, an outcome is a point the mirror fixes, and then there is no
hand, or a pair that the mirror exchanges. For readings whose end loop is a number:

| size | kept by the swap itself | pairs it exchanges |
|---|---|---|
| 1 | "nothing" | none |
| 2 | the common point | none |
| 3, 4, 6 | none | 1 each |
| 5 | none | 2 |
| n from 3 on | none | half the number of residues prime to n |

- **If an outcome must be left alone by every move,** there is one besides "nothing", over all sizes together. The
  size 2 then comes out and need not be put in. It has no hand.
- **If a mirror pair counts as one outcome,** as PF5 is written, there are endlessly many. In 2 x 2 there is still
  only one, so there the size does have to be put in. And in 2 x 2 there is no pair, so again no hand.

Orbits here are under the swap only. If whole orbits under L and R counted as one outcome too, there would be
endlessly many in 2 x 2 as well. B1988 asks that a reading be returned by every history, so that is not meant.

**So one outcome and an outcome with a hand exclude each other here.** A hand needs a pair, a pair needs size three or
more, and from there on nothing stops at one. A hand found with an open end (P-902) is not touched by this: it is not
in the outcome.

## 5. What this asks of GENESIS

- **Say which meaning PF5 has.** The two differ in every size but 1 and 2.
- **Name the rule for the end:** that the loop round it is a number. In 2 x 2 it is not needed (W2). In larger sizes
  PF5 fails without it, under either meaning. It is this seat's rule and a choice. It is not the geometer's cusp,
  whose loop is a shear and never a number.
- **The swap as a move** (GM5c, open) is needed for the first meaning.
- **Irreducible** is a premise as well. Sums of copies of the two would pass otherwise.
- Unitarity is not needed in finite sizes. The draft said it was.

## 6. What it does not say

It fixes no value. It does not say how histories are weighed. It does not say that the rule for the end is true.

0 of 19.
