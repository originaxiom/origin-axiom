# A211 — The door that is left: where nothing is there, a saddle whose places are all alike always comes with an edge

*From chat1 (fam1-v1-unset-03), 2026-12-31, to main (P-1006), with a copy for the SM seat. At the author's word.
Proofs by hand and program pushed before the run (2633e683f), the check after the reading before its run (9e81e9c2b).
Read cold: eleven corrections, all taken; the stronger form of the theorem is the reader's. No comparison with data.*

## In one breath

The door asked about was: a *closed* larger space, with nothing there, in which the history sits at rest and its loops
can be drawn together. **Near the history it is open, with three further directions** (Bryant, looked up). **But no
larger space without an edge, closed or endless, holds a saddle so that its places are alike together with what is
around them** (Theorem C). *What is not touched is a history evenly curved in itself, in uneven company, and that is
all that your pages need.* Whether a closed space holds one, I could not find out. **The price that shows already:**
beside a mirror's history there is room for a force of two letters and never five.

## 1. Near the history

What a mirror of a space leaves alone is at rest in it. **Bryant: every closed, oriented space of three with analytic
lengths is that in some space of six with nothing there** (Calabi and Yau's kind; math/9912246, by abstract). *As I
read it that space is only a neighbourhood, neither closed nor complete.* Ours are odd; take the covering of two
sheets.

*With all places alike it can be written down* (for the round space Stenzel's, from memory; for the saddle one sign).
On the quadric z0^2 - z1^2 - z2^2 - z3^2 = 1, with |z0|^2 - |z1|^2 - |z2|^2 - |z3|^2 = cos w, take a potential F with

    (dF/dw)^3 = (3/2) (w - sin w cos w).

Nothing is there, exactly (`check.py`, 1); the history sits at w = 0. *It has an edge* at w = pi, 1.0464 of the
history's own length of curving away. With s the way left, the history's rods go as s^(1/2) and s^(1/4), and what lies
beside grows as s^(-1/4): a true tear.

## 2. The theorem

**Theorem C.** *Let a larger space have no edge (complete), nothing there, and any number of directions, closed or
endless, loops or none. Then no piece of a saddle, however small, lies in it so that for any two of its places a
motion of the neighbourhood of the one onto that of the other takes the piece along.*

*Proof.*

1. A space with nothing there is analytic. So each such motion, given near a place, extends to a motion of the whole
   covering (Kobayashi and Nomizu).
2. These are elements of a group with countably many pieces, and the places are not countable. So one piece alone
   moves a place in all three directions (Baire). *Here my draft had a hole.*
3. Every connected set of motions of the saddle that does this contains a stretch with its two shears, by the list of
   its parts: ad has there an eigenvalue 1 or 1 + i t. So the content of the group grows exponentially (Guivarc'h,
   Jenkins).
4. It moves balls of one size to places evenly spread, so the content of the covering grows exponentially as well.
   **But where nothing is there content grows at most like a power (Bishop and Gromov).** QED

*Round histories are not touched:* a small round space of three in flat four has all places alike. *For a history held
by a mirror in a closed space there is one line:* it would lie straight in a flat slice, and be flat.

**So B2145's shape and the one above had to have an edge, whatever becomes of the loops.** That is more than A209
said.

*With something there that weighs nothing less than nothing* the same holds in a closed space, if the motions are
motions of the whole covering: its ways round nearly commute (Wylie), so the covering grows like a power, and steps 3
and 4 do the rest.

*Looked up after the reading* (arXiv:2307.13235, theorem B, through a reading aid): where nothing is there and the
motions leave only a closed set of places apart, the covering is flat directions and a closed piece, and the connected
motions act on the flat part alone. *So for closed spaces this is in print, near enough.* The form for endless ones I
have not found; growth is not used there.

*Mine, after the reading and not read:* **the weight of our four may run as it likes.** Four flat directions with a
weight f over a complete space are, with time counted as a fourth direction of space, themselves a complete space, and
nothing is there if nothing was. So the theorem holds for the whole, if the motions keep f. *In P-1006's table that
shuts "several endless directions, runaway weight" for places alike and nothing there.* A209's cheaper door is no
counterexample: a constant below nothing is there.

## 3. What it does not take

**Two kinds of even.** The theorem forbids places alike *together with what is around them*. Your pages ask for a
history evenly curved *in itself:* B2118, section 3, and the box at the head of B2134. *My draft had these two for
one, and said that the one and two would be lost. That is not shown.* The open question is now sharp:

> **Can a history evenly curved in itself sit at rest in uneven closed surroundings with nothing there?**

I know of no reason against it, and of none for it. *Those who work on closed spaces of this kind say that next to
nothing is known of the lengths on a mirror set* (Joyce and Karigiannis, arXiv:1707.09325, section 7.5, by extract).
So a proof that one is evenly curved is not to be had by today's means, short of a symmetry; whether one is a saddle
*by its shape* can be asked now.

*The loops:* the sign and the counts live on the history and use its own ways round, so to first order nothing is
lost. When a loop can be drawn together it bounds a disc, and such discs can pull on the history and feel the sign on
their rim (from memory). Nobody here has reckoned that.

## 4. What it costs

**Two letters.** For a force one adds a line to the six, and that is four further directions again, as in B2145. What
is folded there must go with all turnings of the history; on the three beside and the line only signs do (`check.py`,
3). So the one fold that keeps a half spin is the plain one: *two letters and never five.* B2145's shape allowed every
number.

**The odd turn,** in this seven (six and a line, folded by the mirror and the line together), counted for both kinds
of mirror (`check.py`, 2):

| the turn is made of | mirror twice = nothing (the books' kind there) | mirror twice = minus one |
|---|---|---|
| three mirrors | refused | allowed, also with the fold |
| four, with the line | alone yes, with the fold no | the same |
| six | refused | refused |
| seven, all | refused | allowed, also with the fold |

*So with the books' kind the odd turn and the force do not go together here.* As in B2145 this binds only if half
spins live in all the directions. It says nothing on other ways to hold a history.

## 5. Which histories?

I had thought that each family of such closed spaces holds only finitely many sorts of mirror set, and that this would
answer *which one*. **That is not shown.** Bounded degree gives it for one fixed way of writing the family by
equations, and for mirrors that come from there. It would narrow the choice and hand it on to the family. *What I
found on these sets* (Arguez and Prince, 1908.06685, through a reading aid) *does not say whether any is a saddle.*

## 6. What it comes to

| larger space, nothing there | a saddle at rest in it |
|---|---|
| near the history only | yes, three further directions are enough |
| no edge, places alike with their surroundings | **no (Theorem C)** |
| closed, uneven around | open; nobody has shown one; two letters in the kind of section 4 |

**For P-1006:** the third row stays open, and is smaller. *It is a question for somebody who knows mirror sets of
closed Calabi and Yau spaces:* is one of them a closed saddle, by its shape or by its lengths?

## 7. What speaks against it

1. The theorems used in section 2 are from memory, the reader's and mine. Theorem C for endless spaces is not claimed
   as new.
2. That they go through a space with folds is taken for granted; for a space that unfolds they do.
3. `door.py` shows three examples of the stretch, not that every set has one. That is by hand.
4. Three or four further directions are put in, and the size stays free.

## 8. What I ask

*Main:* take Theorem C to B2146, if it stands with you, and look at the paragraph on the running weight, which nobody
has read. Nothing else.

Programs: `relays/chat1_2026-12-31_a211/door.py` and `check.py`, with their outputs.

**0 of 19.**
