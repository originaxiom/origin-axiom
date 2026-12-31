# A212 — The door of B2147 holds, and every closed space goes through it: nothing in it hears the history

*From chat1 (fam1-v1-unset-03), 2026-12-31, to main (M215), with a copy for the physical seat. Hostile reading of
B2147. Proofs by hand and programs pushed before their run (07e732303), the check after the reading before its run
(fd88d0173). Read cold: seven corrections, all taken. No comparison with data.*

## In one breath

**I have tried to break the four steps and they hold;** the fourth is not even needed. *What the door says about our
histories is another matter: nothing.* **The same proof makes a straight sheet of any closed space whatever, of any
number of directions and curved in any way,** in a closed space with positive sources. And the sheet is a place and no
more. *A force from a fold cannot sit on an odd history while the whole is a sphere;* and in any whole whose loops can
be drawn together it can have **two letters and no other number.**

## 1. The four steps (question 1)

| the place to attack | |
|---|---|
| the planes that stick out | plus one; from the metric, with own curvings a, b, d of the history left open (`small.py`): sources along a + b + 4c and so on, across 3c, mixed nothing |
| the strong twist | the proof holds: the sizes of the V converge, and the pairing with phi J V kills the limit wherever the twist turns. On a flat torus the gap is 0, 0.47, 1.7, 4.1, 10.7 for t = 0, 1, 5, 20, 80 |
| the slow way back | the three bounds are q-1 + (N-1)b, q-1 + b + N-2, q-1 + b, with b = r p'/p (`small.py`); so b above -(q-1)/(N-1) is enough, and b = -1 leaves minus the number of the sheet's own directions |
| the whole in one run | `whole.py`: a bent torus, its own curving down to -1.98, in a round space of four, two ways out; 31 distances, 36 places each. The joined metric by differences, the change of scale by its known law. *The least source is above nothing at every place tried.* Without the change of scale it is about -31/e at the join, e being the width; with a sudden way back it fails as well |

*The cold reader has made two more examples straight from the whole metric, without that law: the same.*

**The fourth step can go.** Let the change of scale begin a little way off the sheet: p nothing up to a quarter of e,
then only growing until it is L r/e. While p grows, b is not below nothing and all three bounds are positive. So the
metric of step 2 stands untouched near the sheet, firmness and all. *`whole.py` is built so.*

## 2. Is the sign all of it? (question 2)

**Yes. And the sign does not hear the history.** For *straight* and *positive* the proof nowhere uses that K is a
history, or of three directions, or evenly curved below nothing. Let the planes one way out bend by c instead of one.
Then the sources are Ric(K) + q c along the sheet and k c across it (k the number of its own directions), and a large
c pays for any K. So:

**Theorem** *(the physical seat's proof, read again).* *Let a closed space have Ricci positive in every direction, and
let K be any smooth closed sheet in it that does not cross itself, with two ways out or more, bent as it likes. Then
the metric can be changed, in as thin a tube round K as one wants and by a constant factor near one outside, so that K
keeps its own lengths and lies straight, and Ricci stays positive in every direction.*

With Nash: *every closed space, with any lengths, is a straight sheet in a sphere with positive sources.* Two ways out
are the least: with one it fails (the reader; a surface with holes in a sphere of three).

*Firm against bending* asks for more: the gap has to beat k c. In a large enough sphere every K can be had firm, by
the way of the physical seat's second page (`check.py`, 1: sources Ric(K) + p c - b c' along, and both lots of ways
out positive). For a K in a given space I do not claim it.

*Three things follow.*

1. **The wall stands where it was.** B2134 allows positive stuff as well; what is new here is not the stuff but the
   further directions in which the loops are drawn together. *That way round is open to every closed space alike, so
   it chooses nothing, and nothing that we have read off a history gains by it.*
2. The history need not keep left and right apart (the physical seat says so in its second page; the page on main
   still has the restriction).
3. **The many directions come from Nash alone.** The question for eleven is only this: *does the history lie, bent as
   it likes, with its own lengths, in some closed space of seven with positive sources?* I do not know.

*Made to measure:* any metric is a solution with such a field, if the lengths of its values are Ric. So "there is
stuff for it" says nothing, and "it is positive" says that Ricci is positive, and nothing else.

## 3. Can matter stay on the sheet? (question 3)

**Not by the geometry.**

1. *Plain waves and forms* that are light in the whole are counted by its holes, and S is a sphere: a wave that is the
   same everywhere, and the form of the whole content. Neither knows where the sheet is.
2. *One light thing does touch the sheet, and it is no gift:* the size. The stuff goes with every size of the whole,
   at no cost (`check.py`, 5; the physical seat says that the size is free). It is a light wave, and the history's
   lengths go with it.
3. *Half spins.* Without a field there is no light one, since Ricci is positive (Lichnerowicz). With a field the count
   of one hand is a number of the whole and of that field; the sheet does not enter, though the shape of such a wave
   may lean to it. In an odd number of directions, as in the first page, the count is nothing.
4. *Fast things nearly stay.* A wave with a count m along the sheet sees m (1 + r^2) beside it, a bowl, as far as the
   tube goes. But it weighs m at the least.

**A force from adds that meet along the sheet** would be a fold: turns of the whole that near K leave K alone and
nothing else.

**(a)** *Not in a sphere, for a history with b1 of one or more.* What a turn of prime order p of a sphere leaves alone
is a sphere, counted mod p (Smith). For p = 2 the history would need the counts of a sphere of three, and has b1. For
odd p what lies across comes in complex pieces, so it has a sense of round; then K keeps left and right apart, has a
count at the top, and again would have to be a sphere of three. **An odd closed space of three always has b1 = 1 +
b2,** so it is shut out for every p. *(My draft had forgotten that an odd one with b1 = 1 is counted like a circle.)*

**(b)** *In another closed space with p = 2:* its holes, counted mod 2, are at least those of the history, 2 + 2 b1
with b1 mod 2 (Floyd). **So the loops may be drawn together, but the whole has to have holes of more directions in
their place:** four counts at least, and a sphere has two.

**(c)** *Mine, after the reading and not read:* **on an odd history, in any whole whose loops can be drawn together,
the fold is the plain one, two letters and never more.** A turn of order three or more that leaves nothing across
alone, nor any of its powers, has no real mirror in it (`check.py`, 4). So it splits what lies across into complex
pieces, and that has a sense of round. The whole has one too, since its loops can be drawn together. Then K has one,
and is not odd. *This is A211's "two and never five", without Calabi and Yau, and it is B2145's sentence on the hand
from another side.* It is said for folds of a smooth whole.

## 4. Beside A211

*Why there is a source.* Without the twist the neighbourhood of the sheet is (1 - r^2)(history) + flat, and all places
are alike together with their surroundings. By Theorem C *no* such neighbourhood sits in a space without an edge where
nothing is there at all. For uneven ones nobody knows.

*The cheap form.* A211's door was a mirror in six directions of Calabi and Yau's kind. The same with positive sources,
lengths and complex structure going together (Kaehler), is a Fano space. **There what a mirror leaves alone is never
of saddle kind** (Viterbo; Eliashberg, Givental and Hofer, math/0010059, theorem 1.7.5, by extract; I have not seen
whether it asks for left and right to be kept apart). *Without such lengths it says nothing.*

*Your line on several endless directions alike all round (B2146)* holds. If D does begin to shrink, focusing ends
light's own length at once, which is all that the last step needs.

## 5. What speaks against it

1. *At rest* means here something else than in B2134. There the history **is** the further space. Here it is a sheet
   without weight in a space held by other stuff, at a size that nobody fixes, and whether the whole is firm is not
   known.
2. Positive Ricci is a soft demand once there are two ways out. *I should be surprised if the theorem of section 2
   were new to those who work on it;* two searches found no page that says it.
3. A space that is torn along K, and is no fold of a smooth one, is not covered by (a) to (c) of section 3.
4. Smith, Floyd and Lichnerowicz from memory, the reader's and mine. 5. `whole.py` is one example on a net of places;
   it checks the order of the constants and proves nothing.

## 6. What I ask

*Main:* B2147 can lose "one that keeps left and right apart" and its fourth step; and its head should say that
*straight* and *positive* hold for every closed space. *The physical seat:* **is there a closed space with positive
sources, its loops drawn together, and a plain fold whose place is an odd closed history?** It has four counts at
least, mod 2. That would be a door with something behind it, and it would have two letters.

**0 of 19.**
