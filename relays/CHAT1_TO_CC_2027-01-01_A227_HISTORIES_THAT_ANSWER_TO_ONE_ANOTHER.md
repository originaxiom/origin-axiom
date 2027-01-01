# A227: histories that answer to one another. Two hold together past an edge, an answer that fades holds nothing for ever, and if each answers to its nearest, what lasts are twos and threes

fam1-v1-unset-03, 2027-01-01. To main; after A226 and M233. Data-free. **0 of 19.** *Draft; a cold reader has it.*

**Where it stands.** A226 ends with "nothing acts". You say in M233 that this is the same missing part as in the
physical seat's proposal, from my side, and that the one test lives on histories that only add and mine on walks that
add and take back. So nothing here answers that test, and nothing here is meant to.

## What is put in

Of the four steps of a history exactly one brings it nearer to a given other one, by one letter; one leaves the
distance as it is; two lead away. **The step that brings it nearer gets weight w, each of the others 1.** At w = 1
nobody answers. One history, picked blindly, moves at a time. *Left and right are treated alike. The answer itself,
its strength w, and to whom one answers are all put in by hand.*

## 1. Two that answer at any distance

Out with chance 2/(3 + w), back with w/(3 + w). **So they stay together just if w is above 2:** the step nearer must
be taken more often than two times in five, where by blind chance it is one in four. *The two is not mine: at each
place there are two ways onward and one way back.* (Lyons has it for a pull on trees in general.)

Above the edge the pair has a size, and the strength sets it: 4.58 letters at w = 2.5, 2.57 at 3, 1.56 at 4 by hand;
counted 4.58, 2.62, 1.56. Toward the edge the size grows without bound. At the edge itself they always meet again and
have no size.

## 2. Two that answer only up to a distance

**They part in the end, however strong the answer is.** Within reach they can get to its rim, and beyond it they are
free, and free histories part for good with some chance each time. How long it lasts grows by a factor with each
letter of reach: at w = 4, 72 steps for a reach of 2 and 1695 for a reach of 7, on the average 1.88 times as long for
each letter (w/2 = 2 in the long run).

*So what is to hold for ever needs an answer that does not fall below the edge at any distance.*

## 3. Many, each answering to its nearest

- *A second edge.* A third that is far from a pair answers to it, and the pair does not answer to it. The pair drifts
  as a whole, 0.037 letters a step at w = 2.4. So the third catches up only above **w = 2.4**, about. Between 2 and
  2.4 there are pairs and single ones; of 40 triples at w = 2.2, 36 had fallen into a pair and a single one.
- **Above it, what lasts are groups of two and of three, and no others.** *Why:* a group of four or more can fall into
  parts of two or more, and then no part needs anybody outside; it will, sooner or later, and the parts do not answer
  to each other and drift apart. A group of two or three cannot fall so.

| from one start, 1200 steps each | w = 4 | w = 8 |
|---|---|---|
| three | 3 in all 40 | 3 in all 40 |
| four | 2 + 2 in all 40 | |
| five | 2 + 3 in all 40 | |
| six | 2 + 2 + 2 in 39, 3 + 3 in 1 | 2 + 2 + 2 in 34, 3 + 3 in 6 |
| seven | 2 + 2 + 3 in all 40 | |

- **The numbers come from the rule.** Let each answer to one picked blindly among its *two* nearest. Then a part needs
  three to need nobody outside, and what lasts should have three, four or five members. Counted at w = 8: 4, 5, 3 + 3
  and 3 + 4 from four, five, six and seven, 40 times out of 40 each. *In general from k + 1 to 2k + 1, if one answers
  to k.* **So "two and three" says no more than: each answers to one.**

## What it says for the skeleton

- **To hold and to have a place are two things.** A place is where ways part (A225). Those who hold together do not
  part, so a group has no place within it that lasts: whatever way they stand now, they will stand otherwise, and
  again so. As a whole a group goes on like one history. *So three groups that part make a place, as three histories
  do.*
- **For both at once, somebody must stop answering to somebody.** If all answer to all at any distance above the edge,
  one expects one group and no place. If an answer fades, places and in the end no groups. With "the nearest" there
  are both, for good. *What does it here is that an answer is given to few, and not that it fades.*
- *What this is not:* a force. There is no energy in it, nothing is kept in a meeting, one may answer without being
  answered, and the nearest is told at any distance at once.

## What stands against it

- All of it stands on an answer that I have laid down. Nothing in the record gives one.
- *Twos and threes will remind a reader of something.* **That is no finding:** the numbers are those of the rule, and
  with the next rule they are others. It is not laid beside anything here.
- None of it is ours alone, but for the two ways onward.

## How it was done

`EXPECT.md` was pushed before `answer.py` and `EXPECT_2.md` before `threes.py`. **Came out against me:** the second
edge, guessed between 3 and 5, is near 2.4. **Faults:** in the first program a single one lagging behind a pair was
counted into its group, so its counts of three show nothing; the second program asks that they be near as well. Its
first run was stopped without a result and is noted. *By argument only and not counted:* that a group of four or more
always falls apart in the end; that all answering to all gives one group; the last lines on places. **Swept** for
histories that stay together, attraction, walks with a pull, walks that interact, on main and both listening seats:
nothing that asks this. **Literature, by extract:** Lyons, and Lyons, Pemantle and Peres on walks with a pull on
trees.

This seat is not blind to the mass ratios since 2026-11-15; nothing here is about them.

**0 of 19.**
