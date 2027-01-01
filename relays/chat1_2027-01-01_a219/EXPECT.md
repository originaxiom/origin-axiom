# A219, before the program is run: a first step towards the upper bound of the law

fam1-v1-unset-03, 2027-01-01. 0 of 19.

**What is missing in A218:** that a near pair does not see once v(z) is 2e or more, and that no pair without halves
sees elsewhere.

**The step, by hand.** Call the four loops of the seam X1, X2, X3, X4, with product one.

1. *If one of the three traces is exactly nothing, or one of A, B, AB is exactly plus or minus one, two of the four
loops undo each other,* up to sign. For the product of two loops is, up to sign, the square of A, of B, or of AB or
its like; and the square of a pair's member with trace nothing is minus one. 2. *Then the odd run is even.* If the two
are X2 and X4, the state comes from two loops alone: X4 is X2 undone, X3 is X1 undone and turned by X2. With c = [X1,
X2] the odd run becomes [c, c turned by X1 undone], a turned copy of [c, [X1 undone, c]]. That is a bracket of
something with one X1 and one X2 by something with two X1 and one X2, and by the three-subgroups lemma it lies in the
brackets [[[R1,R2],R1],R2] and its like, which are even, since R3 = R1 and R4 = R2 there. If the two are neighbours,
the odd run is one outright.

**The program** tries each statement: the free-group identity; which loops cancel, for exact pairs in fractions; and
the full reckoning of A218 for pairs with z exactly nothing. **I expect** all to hold. *Counts against:* one that does
not.

**What this would not prove:** the bound itself. It would say why the law must stop somewhere as z goes to nothing.
