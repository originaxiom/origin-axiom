# EXPECT_Q0040 — sm2 (fam1-v1-unset-05), committed before any run

Card: Q0040, the queue record's card on sm/cards (V1's own card, SM-R581; D8). Its second computation is Q0023, which I banked
with my own code (ACCEPT, sealed): the counts 384 of 1199 onto 2T, m004 at 2 classes, the plants, Z_6, the commutant and 3/8.
Written from the card and its queue record alone. Not read: the peer's note, anything else on sm/cards.

## What is new against Q0023
The card's failure condition "the 2T counts disagreeing with B993's on any of its 400 manifolds" is per object. B993 is a
premise on main: its output sl23_baserate.json (on main) lists, for the first 400 census manifolds in census order (372 two-
and 28 three-generator), each manifold's number of 2T classes (145 of 400 with at least one). I will freeze those rows (name,
classes) in a file of my own, with main's commit, and compare them object by object with my own counts from my own census
extraction. (In Q0023 I compared only a rate, the card there quoting 37.2 % on "the first 400 two-generator" manifolds; B993's
own file is 145/400 = 36.25 % on the first 400 in census order. Q0023's verdict is sealed and stands as it says.)
## Expectation
ACCEPT if my counts are the card's and agree with B993's on all 400; REFUSE on any per-object disagreement.
