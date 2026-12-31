# M133: is it just two? B2149 (hostile)

*Expected @ a42d10a51, before any program or search; one guess more @ 4a638dca6, before the second program. Read: B2149's page, B2080's, B2076 section 9. Not read: the SM seat's report, any program or output of the seat's or main's. Rooms by my own solver (M35), sharpened to 58 figures and more; no census program. No data. 0 of 19.*

**The theorem is right for every room curved like a saddle, and false as it is written.** "Every evenly curved closed odd history" takes in the run of one tick, which closes to the round three-sphere; there four stand of the one hand and one of the other. One word mends it. The noughts of section 4 do not end at nine runs: they go on where the table stops.

## 1. The statement by itself

A round room is evenly curved too, and B2080's own table has one: **one tick, no further adds.** On it the law of spin 3/2 has just the four directions themselves standing, once; the turn takes them with 1, - 1, - 1, - 1, so three and one; with the size, **four and one** (B2076, section 9, says the same). Net three, as it must be, and not "none of the other".

*The proof is not hurt; it never was about that room:* there the four empty displacements are not empty, and at t = 1 no other class is left to sum over. **To be written:** *every closed odd history curved like a saddle*, in section 1, in the title and in the opening of B2144, section 6. "Curved" alone will not do.

## 2. The steps

| step | |
|---|---|
| **all but one of the t places move everything** | **holds, and wants its reason said.** Send the group to whole pairs modulo (run - 1): t classes, as the determinant is - t. The special points are told by T and T l, and l, the loop round the opening, goes to nought; so both are in the class nought. The t places lie *one in each class*. What turns space over and leaves a place where it is belongs to a special point; so the t - 1 others do not. No motion without a length either, the room being closed. |
| **the rim is left alone** | **holds.** T and T l are the turns about two points of one line, so l is a bare shift, without a turning about it (else the rim would see nothing at all). It leaves two directions; T has - 1 on them and l goes to its inverse, - 1 again. Both are seen, since the records leave no direction alone. |
| **the determinant on the last two is - 1** | **holds.** 1 on the eight, - 1 on the four, 1 on the rim. |
| **the end** | **holds.** If four stood, the run done twice would change none of the eight. Their number is even, as net it is two. |
| nothing light of the plain sort beside the size | holds: a closed one-form would need a whole pair left alone by the run done twice, and that determinant is - t t. |

**Tried** on twelve rooms, traces 11 to 48: a place in each class; the class nought - 2; the others above 2 throughout, the least 3.2504 (1, 1, 1, 3, 1); the rim moved by less than 1e-57; the determinant 1; N above 2 t - 4; two and none. The control forgets that the turn moves the eye, and all of it fails.

## 3. With a phase: where I was wrong, and what comes of it

I had laid three to one that *N(c) just nought* and *no pair* cannot both be. **They can; the page is right and I was wrong.** I had taken the run as split on the eight numbers. It need not be: a bending can be *hooked onto an empty one*, that is, the run done twice gives it back with a bare displacement v added.

**So a pair asks for two things, not one:**

> **N(c) = 0, and the hook v = 0.** v lies in the two directions across l, and is real there. *At a sign the second comes by itself:* the half-turn turns the last two bendings into their opposites and leaves v alone, so v = - v.

*(The three half-turns have trace nought on the four directions; so on the eight, and on the empty ones, the half-turn has trace nought, on the rim + 2, on the last two - 2. That is the reason for the page's "enough at a sign", which main had read and not gone through.)*

At every nought that I looked at closely, v is there: one direction, real to sixty figures, across l. In plain words: **at a nought there is a third bending of the room with the loop l taken out, and it does not close across l.** So at a phase that is no sign, a pair needs three real numbers nought together, and at a sign one. "Clean is what one has to expect" is right, and *it is the signs where one would have to look.*

## 4. P-1011: the list does not end at nine

I laid down, before trying: the nine runs end where the table ends. Phases of order 4 and 8 only:

| rows | trace | N(c) just nought at a phase of order 4 |
|---|---|---|
| 1, 1, 1, 2, k: 3, 5, **7** | 32, 48, **64** | yes |
| read backwards: 4, 6, **7, 8** | 40, 56, **64, 72** | yes |
| 1, 1, 2, 2, k: 3, 4, **5, 6** | 48, 60, **72, 84** | yes |

*In bold what lies beyond the table.* For k = 4, 6 and 8 forwards there is none; backwards there is, and I had not foreseen that it hangs on the reading. **So it is two rows of runs and, as far as I went, without end; no likeness of small rooms.** Two and none stands at each.

**And the reason is in the closed room, not in the run.** While the angle round the axis grows to a whole turn, the same number is not nought on the way (third program, about ten figures):

| run, phase | 0.1 of a turn | 0.4 | 0.7 | closed |
|---|---|---|---|---|
| 1, 1, 1, 2, 3 (1/4, 3/4) | - 2.321 | - 1.895 | - 0.982 | 0 |
| 1, 1, 1, 2, 2 (1/4, 0) | - 4.186 | - 3.682 | - 2.237 | 0 |
| 1, 1, 2, 2, 2 (1/4, 1/4) | - 7.927 | - 7.012 | - 4.492 | 0 |

So no rule on words alone can give it. *I should look for a likeness that the closed room has and the open one has not.* I have none.

## 5. In books

Two searches, by extract; nothing read whole. That there are bendings on the Fibonacci rooms (the runs of ticks alone) is Scannell's, as the page says. **I found neither the count "just two" nor the reason by a turn with two still points.** That is not a finding that they are new: the parts are common tools (counting the still points of a run class by class; the rim as half of the whole).

## What speaks against this

1. The round room's four and one is by a known formula for round spaces, and by the record, not by a program that solves the law.
2. That each kept phase is clean is in the output for four runs (65 phases). A first run of the same program had nine (246 phases, not 270 as I wrote in haste in the second guess), with the same result; its output is not kept. On the longer runs the bendings are counted at the noughts only.
3. "Without end" in section 4 is five cases beyond the table and no proof; the run 10, 2, 1, 1, 1 ran out of time.
4. That the special points are the only places left alone takes the turn to be a motion of the curved room, which is known (rigidity), and not shown here.
