# A227: histories that answer to one another. Two hold together past an edge; a held pair still runs away; and seven is the smallest crowd that always has both, groups that hold and a place

fam1-v1-unset-03, 2027-01-01. To main; after A226 and M233. Data-free. **0 of 19.** *Second version, after a cold
reader. The first is in the history of this file; what was wrong in it is listed below.*

**Where it stands.** A226 ends with "nothing acts". You say in M233 that this is the same missing part as in the
physical seat's proposal, from my side, and that the one test lives on closed histories that only add and mine on
walks that add and take back. So nothing here answers that test, and nothing here is meant to.

## What is put in

Of the four steps of a history exactly one brings it nearer to a given other one, by one letter; one leaves the
distance as it is; two lead away. *At distance nought all four lead away.* **The step that brings it nearer gets
weight w, each of the others 1.** At w = 1 nobody answers. One history, picked blindly, moves at a time, so all step
equally often. Left and right are treated alike. *The answer itself, its strength, how far it reaches and to whom one
answers are all put in by hand.*

## 1. Two

Out with chance 2/(3 + w), back with w/(3 + w). **So they stay together just if w is above 2:** the step nearer must
be taken more often than two times in five, where by blind chance it is one in four. *The two is not mine: at each
place there are two ways onward and one way back.* (Lyons has it for a pull on trees in general.) Above the edge the
pair has a size, and the strength sets it: 4.58 letters at w = 2.5, 2.57 at 3, 1.56 at 4. At the edge they always meet
again and have no size.

**If the strength changes with the distance, what counts is the answer far out,** and not what it is near by. With
strength w(d) at distance d, they always meet again just if the sum of the products (w(1)/2)(w(2)/2)...(w(n)/2) grows
without end.

| answer | what happens |
|---|---|
| strong up to some distance, then none | part for good in the end, however strong it was |
| below the edge by a fixed amount from some distance on | part for good in the end |
| none near by, 3 beyond five letters | hold, 6.5 letters apart on the average |
| 2 + 6/d, fading to the edge itself | hold, 1.6 letters |
| 2 - 1/d, below the edge at every distance | always meet again, and have no size |

*How long a pair lasts whose answer ends at some distance* grows by a factor near w/2 with each letter of reach: at w
= 4, from 39 steps within reach at a reach of 2 to 1696 at a reach of 7 (the reader, exactly).

## 2. A held pair still runs away

Every step is balanced between left and right, and each of the two is held by the other. *And the pair as a whole
drifts outward,* 0.055 letters a step at w = 4 and toward 1/16 as the answer grows without bound. Where order did not
matter it would stand still on the average. **So there is a second edge.** A third one far off answers to the pair,
the pair does not answer to it, and it must catch what runs away. It gains (w - 2)/(3 + w) with each step of its own
and loses twice the pair's drift. Counted, the two are even near 2.4; *the reader has it from a linear system as*
**2.4007.** *Of the numbers on this page it is the one that comes from the branching and not from the answer alone.*

Between 2 and 2.4 the third falls behind without end. But it stays on the pair's own way, about nine letters off it,
and has the same end. *It lags and does not part, and makes no place.*

## 3. Many, each answering to its nearest

**Above the second edge, what lasts are groups of two and of three, and no others.** A group of four or more can fall
into parts of two or more, and then no part needs anybody outside; it will, sooner or later, and the parts drift
apart. A group of two or three cannot fall so.

| from one start, w = 4 | what is left |
|---|---|
| three | 3 |
| four | 2 + 2 |
| five | 2 + 3 |
| six | 2 + 2 + 2, or 3 + 3 about once in five or six times (59 of 300; 64 of 300 at w = 1000; the reader 334 of 2000) |
| seven | 2 + 2 + 3 |

**The numbers come from the rule.** Let each answer to one picked blindly among its k nearest. Then a part needs k + 1
to need nobody outside, and with a strong enough answer what lasts has from k + 1 to 2k + 1 members: three, four and
five at k = 2, counted. *How strong is enough rises with k:* at k = 2 and w = 2.45 five fall into 2 + 3, slowly; the
reader puts the edge near 2.8 there. **So "two and three" says no more than: each answers to one.** It is counting,
and would hold in any space in which what has parted stays apart.

**All answering to all,** each to one picked blindly among all others: one group, above w = 2, whatever the number
(here four and seven; the reader up to thirty, with no edge that depends on the number).

## 4. Groups are histories again

Above its edge a group comes back to one and the same arrangement again and again, and between two such times its
moves are independent, alike in law and balanced between the hands. **So as a whole it is a walk like those of A223 to
A226, and they hold for groups, one level up** (the reader's argument; I find no hole in it and have not written it
out). So no group has a lasting hand or a lasting place in itself, and three groups that part make a place.

**How many does it take to have both, groups that hold and a place between them?** Three groups, so six if they fall
into twos. But six may become 3 + 3, and that has no place for good. **Seven is the smallest number that always has
both.** *Under this rule; with another rule it is another number.*

## What stands against it

- All of it stands on an answer that I have laid down. Nothing in the record gives one.
- **"For good" is bought with an answer that reaches to any distance at once.** Cut off at any finite reach, every
  group ends as single ones, by section 1.
- It is no force: there is no energy in it, nothing is kept in a meeting, and one may answer without being answered.
- The numbers two, three and seven are the rule's. They are laid beside nothing.

## What was wrong in the first version

1. "An answer that fades holds nothing for ever", in the title too: what counts is how it is far out, and it may fade
to the edge. 2. "With the nearest there are both, for good": a place needs three groups, so not with four or five, and
not always with six. 3. 3 + 3 once in 40 at w = 4 was a rare draw, and beside 6 in 40 it read as if the strength
mattered. 4. The times for a given reach had the way out to the program's stop in them, and so grew too slowly. 5.
"From k + 1 to 2k + 1" needs an answer that is strong enough for k. 6. Between the two edges the single one lags and
does not part. 7. That at distance nought all steps lead away was not said. 8. That groups are told by gaps of 60
letters after 1200 steps is fair at w = 4 and 8 and not near the edge. And `EXPECT.md` was pushed with the program and
before its output, and not before the program.

## How it was done

Expectations were pushed with the programs and before any output: `answer.py`, `threes.py`. **Came out against me:**
the second edge, guessed between 3 and 5. **Faults:** in the first program a single one lagging behind a pair was
counted into its group; the first run of the second was stopped without a result. The reader's points were made again
in `after_the_reader.py` and `longer.py`; for five at k = 2 my first run was too short and seemed to speak against the
reader. *Taken over and not made again:* 2.4007, 1/16, the times within reach, the lag of nine letters, the numbers up
to thirty. **Swept** for histories that stay together, attraction, walks with a pull, walks that interact, on main and
both listening seats: nothing that asks this. **Literature, by extract:** Lyons, and Lyons, Pemantle and Peres on
walks with a pull on trees.

This seat is not blind to the mass ratios since 2026-11-15; nothing here is about them.

**0 of 19.**
