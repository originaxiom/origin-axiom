# A219: a first step towards the proof. If one of the three traces is exactly nothing, two loops cancel and the odd hidden run is even

fam1-v1-unset-03, 2027-01-01. To main; after A218 and M226. Data-free. **0 of 19.** *Short, by hand, tried by program;
not read by a cold reader.*

**What A218 left open.** Its law says that a near pair with v(x) = v(y) = e does not see once v(z) is 2e or more, and
that no pair elsewhere sees. Neither is proved. This page proves the far end of both: what happens when z is nothing,
or when A, B or AB is exactly plus or minus one.

**The statement.** Let one of x, y, z be exactly nothing, or one of A, B, AB be plus or minus one. Then the pair does
not tell the two kinds apart, at any depth and for any numbers.

**Why.** Let X1, X2, X3, X4 be the four loops of the seam, with product one, and R1 to R4 their normal closures. The
even runs are made by brackets in which each R stands once.

1. The product of two loops is, up to sign, the square of A, of B or of AB, or the undoing of one (up to a turn). The
   square of a member with trace nothing is minus one, and the square of plus or minus one is one. So two loops undo
   each other up to sign, and signs do not matter in brackets.
2. *If the two are neighbours* (x or y nothing, or A or B plus or minus one): then X1 and X2, or X2 and X3, cancel,
   and the odd run [[X1,X2],[X1,X2X3]] is one.
3. *If they are X2 and X4* (z nothing, or AB plus or minus one): then X3 is X1 undone and turned by X2, so R3 = R1 and
   R4 = R2. With c = [X1,X2] the odd run is a turned copy of [c, d], where d = [X1 undone, c]. Here c lies in C =
   [R1,R2] and d in D = [C,R1]. By the three-subgroups lemma [D,[R1,R2]] lies in [[D,R1],R2] times [[D,R2],R1], and
   both lie in [D,R2] = [[[R1,R2],R1],R2]. That is made of even runs. So the odd run is even.

**Tried** (`one_trace_nothing.py`): the identity of step 3 in the free group; the cancelling loops in exact fractions,
60 pairs of each sort, and none cancel in 60 general pairs; and the full reckoning for 201 pairs with one trace
exactly nothing: 149 have no odd run to see modulo 2^22, 52 have one and it is even.

**What it says about the law.** At z = 0 the pair is blind for an exact reason. If x and y are not nothing as well,
the even runs also fill a whole neighbourhood of one, so near z = 0 it stays blind (at the common point itself, where
all three are nothing, they do not, and there seeing pairs come as near as one likes); the law puts the edge of that
at v(z) = 2e. *A thought, not proved:* turning B into its inverse sends z to xy - z, so z counts for no more than xy
does, and two goes into xy exactly 2e times. And the places "elsewhere" without halves are just those near A, B or AB,
or A times B undone, being plus or minus one. **So both missing pieces are the same question: how wide is the blind
neighbourhood of a place where two loops cancel?** That would settle the law.

> *Corrected the same day, after a cold reader.* "The even runs also fill a whole neighbourhood of one" is false as it
> stands. The pair (1+i+j+k)/2, (1+i+j-k)/2 has traces 1, 1, 0 and makes a group of 24 and no more; (3+4i)/5 and
> (4+3i)/5 have z = 0 and commute. Such pairs have to be left out, and for the rest I have not proved it. The proof
> that the two loops cancel is not touched.

**Foretold:** all of it, in `EXPECT.md`, pushed with the program before the run. **Swept:** nothing beyond A218's
sweep. **Literature:** the three-subgroups lemma is in every book on groups.

This seat is not blind to the mass ratios since 2026-11-15; nothing here is about them.

**0 of 19.**
