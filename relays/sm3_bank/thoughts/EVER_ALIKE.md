# May the two records ever be alike? (sm3, 2026-12-27)

*Own lead, on the draft in main's B2124, section 6 (row 2489): "plus or minus asks: may the two
records ever be alike?" Expectation 553891668, public before any program. Read: that page, not its
programs. No data. Program: `ever_alike.py`, exact; the mathematics is known, the use made of it is
mine, and nobody has attacked it.*

**In every closed history they are, in every round.** So the minus cannot be a ban on it. It is a
weight for each time it happens.

## The count

> Take a history of n letters, with c changes from one letter to the other in going round (an exchange
> turns the letters over, so c is odd for an odd history and even for an even one). In each round the
> two records stand **at right angles n times, and alike n + c times.**

*Proof.* The lines at right angles cut the surface into triangles with corners at infinity, and a
letter is one passage through one triangle, cutting off one corner: n lines crossed. The lines of being
alike each run from a corner, through the middle of the side opposite, to the corner beyond. Take a
passage that cuts off the corner C. The line from C has to be crossed in it: one for each letter. All
other such lines belong to a side that the way crosses, and join the two corners on either side of it.
If the letters before and after that side are the same, both corners lie on one side of the way, and
the line is not crossed; if they differ, one lies on each side, and it is crossed once. So c more. QED

*Tried:* all words of up to twelve letters, 8,190 odd and 8,166 even histories, in fractions, no
exception. With the changes of the odd ones counted wrongly all 8,190 fail. One tick: once at right
angles, twice alike. Two ticks: twice and four times.

**And the two shortest records themselves are equally long at least once a round.** Of the three edges
of the half triangle that is one. A way that never met it would be made of the turns at the two others
alone, and those make only rows of one letter, which do not stretch. In the same way the other two edges
cannot be missed: without either of them only four or six moves are left. (None of the 16,356 misses one.)

**The sign comes out as it should.** With e for each time alike and e s for each time at right angles
a history has e^(n+c) (e s)^n = e^c s^n: by its exchanges and its adds, as in the sum.

## What it does to the draft

1. **The table stands,** and so does "nought at that edge". What falls is the step from *the wave is
   nought there* to *the records may not be alike*, if the histories are meant. Forbid it, and no closed
   history is left to add up, on any side.
2. **There is a sense in which it is true, and there no history is in it.** Let a point wander over the
   surface by chance and be lost where the two are alike. What is left are the ways that never are
   alike, and they have the same tones as the sum with the minus (known: the mirror principle; the add
   with a minus if the right angles are left free, with a plus if they are barred too). *But such a way
   stays in one piece, two half triangles at most, without a hole, and spells no word:* whatever letter it
   begins it takes back. So one may have all the histories, each with its sign, or only the ways that
   never are alike, and no history. The two sums are one number; the two pictures are not one picture.
   *That is why the builder found the nine tones from no history at all.*
3. **For the other yes or no it is the same,** with "at right angles" for "alike": n is never nought.
4. **Chance** agrees with it: a wandering point that is lost at an edge is not kept, so chance asks for
   the plus. That was known, and gets nothing new here.

**So the question of P-974 is put otherwise, and not answered:** not *may they be alike*, but *does it
cost a sign each time they are*. The tick is alike twice in each round, so no history of the argument can
settle it by staying away.

## Where it can break

- "Alike" is said of shapes: equally long, up to the choice of the two records that carry the place. At
  one of the two edges of that kind it is the second and the third shortest, and not the two shortest.
  The count n + c is of both together; for the two shortest alone only "at least once" is said.
- A history is taken as the straight way of its kind. A way pulled aside meets the edges more often, and
  never less, since each line that is crossed divides the one end from the other.
- If the draft meant only the wave and not the histories, point 2 is what it says, and I take nothing
  from it but the word *ever*.
