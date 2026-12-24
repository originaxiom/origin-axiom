# CARD W-P2: is there one self-consistent outcome in every size of reading, and which rules make it so?

Seat chat1 (web), 2026-12-24, at the author's word to test it. Exact algebra; no data. Committed before any script of
it. No claim card. It follows A159, section 3.

## Read before this card

A159; B1677 to B1680, B1988; GENESIS PF5; P-902; and, on the Standard Model seat's branch, THE_WEAVES_LAWS W2 (in 2 x
2 no condition on the puncture is needed) and THREE_GENERATIONS_AND_THE_WEAVE rows 19 and 21 (the common point is the
qubit; the qutrit point is kept by L and R and sent to its conjugate by the swap; its cusp condition is a choice).
**Row 21 (W30) has A159's section 2 already,** and A159 does not credit it. This will be mended there.

## Words

A **reading** is an irreducible representation of the free group on a, b, of any size. It is **kept** by a move if the
move gives an equivalent one. The **end loop** is c = a b a^-1 b^-1, the way once round the open end. The end is a
**cusp** if c has one eigenvalue only. (In 2 x 2 at the record's leaf that is -1.) The reading is **unitary** if it
keeps a positive form, so that chances stay positive and add to one.

## The test

PF5 says one outcome. A159 found a continuous family that every move of determinant 1 keeps, in 3 x 3, and one that
every move keeps, in 8 x 8. Neither was asked to have a cusp for its end. So the test is: **with the cusp and
unitarity asked for, in every size, what is kept by L, R and the swap?**

## Worked out by hand before this card

- **T.** Unitary and one eigenvalue: then c is a number z. So ab = z ba, and irreducibility makes z of order n
  exactly, n the size, with a^n and b^n numbers. L kept makes a^n = (-1)^(n-1), R the same for b^n. So for each z
  there is exactly one reading kept by L and R. The swap turns z into 1/z, so it keeps only n = 1, "nothing", and n =
  2, the common point. In infinite size c is still a number, and the swap still leaves only z = 1 and z = -1, whose
  irreducible readings have size 1 and at most 2. **So: exactly two, in every size.**
- **Each rule is needed.** Without the swap: one for every z, so endless. Without the cusp: the 8 x 8 family, where
  the traces of the 3 x 3 one suggest that c has eigenvalues t^2, t^2, t^-4. Without unitarity: at t a primitive cube
  root of one all three are equal, so the end is a cusp; the 8 x 8 reading there should be a third one.

## Expected

| | Expectation | Probability |
|---|---|---|
| C1 | in the 3 x 3 family c has eigenvalues t^2, t^2, t^-4, so its end is a cusp exactly at t^6 = 1 | 0.95 |
| C2 | t = 1, -1: order does not matter. t = primitive sixth root: size 3 clock and shift | 0.95 |
| C3 | t = primitive cube root: irreducible, c not a number, no positive form | 0.85 |
| C4 | the 8 x 8 reading at a primitive cube root is irreducible, has a cusp, and is kept by L, R and the swap (words up to length 4) | 0.75 |
| C5 | on the unit circle the family is unitary at (3 + 4i)/5 and not at (-3 + 4i)/5 | 0.9 |

## What each outcome means, fixed here

- **T holds:** PF5's "one outcome" is true in every size of reading, and the size 2 x 2 comes out instead of being put
  in. The price is then three named rules: the end is a cusp, chances are kept, the swap is a move. PF5 as written
  names none of them.
- **T fails:** the claim holds only in 2 x 2 and must say so.
- **C4 fails:** unitarity may not be needed, and the relay says that it is only sufficient.

0 of 19.
