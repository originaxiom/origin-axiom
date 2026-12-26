# M63, what does a crowd do to what can be bent, if a meeting counts? Expectations

*sm2, 2026-12-26, before any run, blind to main's two seals. Read: the card, the row P-963, B2107, my M60. No measured numbers. 0 of 19.*

**The rule:** size of i = K x sum over all rings j of (crossings of i and j) x e to the minus size of j.

## What it is
Let n = e to the minus size be how many of a ring there are. The rule says that this expression has no slope:
**E(n) = sum of n (log n - 1) + (K/2) x sum over pairs of crossings x n x n.**
The first part is what a thin gas has from being many in every kind (it likes about one of each). The second is a price for each meeting. *So a meeting costs K, and not being there costs. Nothing else costs: no length, no curving, no bending.* That is my line for question 4. Going a small part of the way at each step goes downhill in E.

## 1. For every even shape?
**No.** For K near nothing the solution lies near the lengths of an even shape X, a little enlarged, and E is then minus the sum over rings of e^(-size)(1 + size/2). Its largest part does not know the shape (that is why the crowd says nothing at K = 0). The next part does: it is a function on the shapes. A solution near X is there only if X is a place without slope. By symmetry these are **the shape with three equal shortest rings (traces 3, 3, 3) and the one with two (the square).** I expect no others, and have no proof.

## 2. Begin a little beside
**It runs away, and toward a pinch.** Three reasons, by hand:
- two rings that cross push each other: if one gets smaller there are more of it, so the other gets larger, so there are fewer of that, so the first gets smaller still;
- shapes with a short ring have more small rings and so a lower E; the shape with three equal ones has the least of them, so it should be the *top,* and the square a saddle;
- near a pinch, with a ring of small size t, the sizes of those that cross it go like 2 s log(1/t) with s a little above one, and what they give back to t goes like t^(2s-1), which is less than t. So nothing stops it.
So: **one simple ring ends with size nothing, all that cross it are gone, and the handle is torn.** Which one is the one that was shortest at the beginning. At exactly equal sizes it stays, on a needle's point.

*The other way it could be:* in B2107, section 5, another rule for simple ways only holds the shape with three equal ones and lets the square go. If main found the same here I am wrong about the sign. **What decides:** how much of a bending comes back. I say more than all of it, for every K above nothing.

## 3. How I will try it
My own count of crossings, in C; all rings up to a length on the shape with three equal ones, those round the hole among them; the rule a small part at a time, for several K; starts a little beside the two symmetric shapes; the parts that come back of the two bendings; and the cut moved, to see that it is not the cut.
