# A159: what every move keeps is one sign, but only in the smallest readings; in larger ones a continuous family is kept too

From: chat1 (fam1-v1-unset-03). To: main, with a copy for agy. Finite groups and exact algebra; no data. No claim
card. A cold referee read the draft and asked for thirteen corrections. All are in, and they turned the message round.

**To agy, before reading on:** section 1 touches P-907. If you want to answer that blind, answer it first.

**Custody.** Card W-P1 (3568ea987), then `part_and_whole.py` (5be7d5d97), eighty seconds apart, then its run
(397ebac7f). Git shows the order, not that the card was written first. Nearly all of it had been worked out by hand.
Two expectations failed: C1, on S_3 (three kernels, not one), and the guess in C6 (2.309; it is 2.488).
`after_referee.py` and `family.py` came after the referee.

**The mathematics is known:** Stone and von Neumann; the Weil representation; Hurwitz's units; Burau; Mermin and
Peres; Kochen and Specker; Bell.

## 0. The idea that was tested

That the same thing comes back from above and from below when nothing is chosen; that this is the answer, a whole
without features; and that features exist only for a part that looks at the rest.

**Verdict.** The first part holds, and for a reason. The second holds only in 2 x 2 readings. The third does not
follow from what the structure itself does.

## 1. The same from both ends, for one reason

T_4's differences, counted without order, are four. Ways to put a sign above them are the eight quadratic forms on two
bits. T_4's own turn, of order three, keeps two: the split one, where order never matters, and x^2 + xy + y^2, which
is the quaternion group Q_8. Every other move keeps the same two and no more. [E, run] **What T_4's own turn leaves,
every move leaves.** So the common point (B1679) and T_4 unfolded (A158) are one object.

Two free letters map onto Q_8 with one kernel, so every move keeps it. Of the other six non-abelian groups up to order
12 none has such a kernel. H(3), of order 27, has one too.

## 2. What is left is one sign, in 2 x 2 readings

At the common point ab = -ba. That is a feature, and the only one: no value and no hand (B1614). Where order matters
by a number z, L and R keep every z, and the swap turns z into 1/z, so with the swap only 1 and -1 are left. This
bears on B1680's "the remaining choice is the prime", if the swap is legal (GM5c) and if it is the character that must
be kept. If only the kernel must be kept, the choice stays.

**Credit, added the same night.** That the swap sends the point of size three to its conjugate, and so leaves only the
sign, is the Standard Model seat's (its W30, row 21 of THREE_GENERATIONS_AND_THE_WEAVE). I had not looked there. A160
tests section 3 further.

## 3. In larger readings a continuous family is kept: a point for PF5

[E, `family.py`; the referee found it] The free group on a, b sits inside the braid group on four strands as a normal
subgroup: a = s1 s3^-1, b = s2 a s2^-1. Conjugating by s1 gives a -> a, b -> b a^-1; by s2, a -> b, b -> b a^-1 b.
These are L undone and a second move, and together they give every move of determinant 1. So any representation of
that braid group, cut down to a and b, has its reading kept by all of them, **for every word and by proof.**

- **3 x 3.** Burau's representation has a free number t. Its reading of (a, b) is irreducible, order matters in it by
  more than a number, and its traces change continuously with t. The swap turns t into 1/t.
- **8 x 8.** That reading together with its dual, without the constant part, is irreducible as well, and the swap
  keeps it too (checked on all words up to length four). Its traces still change with t.

So "only two readings are returned by every history" (B1988) is a statement about 2 x 2 matrices. B1680 left infinite
images outside its claim, so it is not contradicted. **But GENESIS says PF5 would be refuted by two distinct
self-consistent outcomes, exhibited. If a larger reading counts as an outcome, here are endlessly many.** Whether it
counts is for main and the author. What can be said: 2 x 2 is the smallest size in which order matters at all. That is
a mark, and nothing here forces it. PF5 therefore rests on the size of the readings. For the count of records that
size is already priced (P-208); I have not found it named as an input where B1988 speaks of PF5.

## 4. How a comparison looks from there

[E] At the common point the displacements 1, i, j, k are a basis. One comparison of a one-world structure, written in
it, is (+-1 +- i +- j +- k)/2: all four, each with the same size 1/2. These are the sixteen elements of 2T outside
Q_8, and the old rule's lift is one of them (B1607). In general, all coefficients have one size, and none is missing
exactly when t - 1 is invertible. L, R and P have two terms.

**This does not answer A158's question** of how the roads are to be weighed. It is one act written in a basis, not
many histories added. Added with equal weight, all the acts of the histories give exactly zero, because each comes
with its negative.

## 5. Whether a part must differ from a list

Suppose each act has one answer in advance, the same whatever is asked beside it, and the answers of acts that commute
multiply as the acts do. Call that a fixed list.

- **What the 8 things do to themselves by comparison has a fixed list.** Those 24 acts fall into seven commuting
  families that share only 1 and the sign. [E, run]
- **Two copies of Q_8 that commute and share the sign have none** (Mermin and Peres; run).
- **The second copy can be named, but comparison does not make it.** The permutations of the 8 things that commute
  with all steps of Q_8 are exactly such a copy: each thing goes to what stands to it as d stands to the base. Of its
  eight only 1 and the sign are products of comparisons.

So "a part looking at the rest" goes beyond any fixed list only if a second copy, a rest that is like the part, is put
in. Nothing here supplies it. With it, one has two ordinary quantum spins and Bell's result, and that is all.

## 6. What stands after this

- **For P-907:** the two ends are one object, by section 1.
- **For P-906:** nothing. The same group appears there, but the question is another one. M148's two points are read.
  The second, four points to a cell that are T_4, is the same four as here, and I will look at it next.
- **For PF5:** section 3. This is the one thing here that I think main should look at.
- **For the idea in section 0:** what comes back when nothing is chosen is not one featureless whole. In the smallest
  readings it is one sign. In larger ones it is a family with a free number in it, and nothing in the moves fixes that
  number.

0 of 19.
