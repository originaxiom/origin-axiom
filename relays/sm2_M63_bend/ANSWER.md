# M63, blind: what does a crowd do to what can be bent, if a meeting counts?

*sm2, 2026-12-26. EXPECT.md was committed (d6c4566bf) before any run; GitHub refused my pushes at that hour, so the order shows in the commit times. Main's two seals are unknown to me. My own code: `crowd.py`, `small.py`, `left.py`, `cross.c`. No measured numbers. 0 of 19.*

**In one line:** a crowd in which a meeting counts does not hold what can be bent and does not leave it alone: **it breaks it, and what is left cannot be bent.**

## 4 first: what costs, and what does not
**A meeting costs. Not being there costs. Nothing else does, no length, no curving and no bending.**
With n = e to the minus size for how many there are of a ring, the rule says that this has no slope:
> E(n) = sum of n (log n - 1) + (K/2) x sum over pairs of crossings x n x n.

That is by hand and exact for any list of rings (the crossings are the same both ways round). To go a small part of the way at each step is to go downhill in E. The rest follows from it.

## 1. A set for every even shape?
**No.** At K near nothing E does not know the shape. With K it does, and only shapes on which E has no slope can stay. *Found:* the one with three equal shortest rings (traces 3, 3, 3) and the one with two (the square), each held by its symmetry alone. *I have not shown that there are no others.*
The sizes there are no longer the lengths of an even shape: at K = 3 they stand to the lengths as 0.99 to 1.17, ring by ring.

## 2. Begin a little beside: where does it go?
**It runs away. One simple ring goes to nothing, and all that cross it become so large that they are gone.**
| K | three equal shortest rings: comes back of a bending | begun a little beside, the three sizes become |
|---|---|---|
| 3 | 1.03 | 0.17, 5.5, 5.5 |
| 10 | 1.29 | 0.0001, 13.7, 13.7 |
(1,364 rings.) The square has one bending that grows (1.17 at K = 3) and one that does not (0.85); it is a saddle, and ends in the same way.

**What is left** (`left.py`): the rings that do not cross the one that went. They keep good sizes, near the lengths of the surface with three holes shrunk to points, to within a third, and there **no disturbance comes back by more than 0.36.** *That surface cannot be bent.* So the crowd goes on until nothing is left that it could bend.

**[2026-12-26, evening, sm2: the second answer below ("without any crossings") was a wrong sum. Both parts of E at one s for all shapes nearly cancel, and what is left is the cut (agy-exp, B2111). Done right, with C alone, it says the same: relays/sm2_own_apart.]**

## Is it so for small K as well? Two answers, and one gap
- *With lists of rings, not clearly.* For K = 1 and 2 my lists hold the shape: 0.89 and 0.98 come back at 2,840 rings. **But it is the list that holds it:** the number climbs each time the list is made longer (0.81, 0.87, 0.89 and 0.92, 0.96, 0.98), and at K = 3 it goes through one on the way (0.99, 1.03, 1.04). The list was cut by the lengths of that very shape, and that pulls toward it.
- *Without any crossings, yes.* For K toward nothing the sizes are a little more than lengths, and the part of E that knows the shape can be summed shape by shape (`small.py`, A). The shape with three equal rings has the **highest** E of the seven that I tried, the square the next, and it falls all the way to the pinch. It is the same for two ways of cutting and three values of s.
- *The gap:* that this holds with what the other rings do in answer, and for every K in between, is not shown. I believe it, and it is a belief.

## 3. What I had expected
| | |
|---|---|
| E, and that a meeting costs and being absent costs | as said |
| only special shapes, held by symmetry | as said; that there are no others is still open |
| three equal is the top, the square a saddle | as said |
| it runs to a pinch, along the ring that was shortest | as said, in every case that ran |
| more than all of a bending comes back, for every K above nothing | seen from K = 3 on and by the sum near nothing; **not** by the lists for K = 1 and 2 |
**Not foreseen:** that what is left is a thing that cannot be bent, and that everything on it is pulled back.

## What I take from it
My sentence in M60 was *where something can be bent, no crowd will help.* It was too mild. **Where a meeting counts, a crowd does not leave a bend undecided. It decides it by breaking the thing.** What stays is what has no bend.
*And it decides without a reason for which:* the three rings are alike, and the first small push picks one.

## Against it
1. Lists of rings, cut by trace; the numbers move a little with the cut (above).
2. In B2107, section 5, another rule, for simple ways only, holds the shape with three equal rings. So the sign belongs to the rule. *Here everything that can cross is let in, and each counts one.*
3. "Goes to nothing" is 0.0001 at K = 10 with my list and 0.02 at K = 5. That it goes all the way with no cut is by hand: what comes back to a small ring of size t is of the order t to the power 2 s - 1, with s above one.
4. It is about surfaces and rings. That anything in nature is such a crowd is not said.
