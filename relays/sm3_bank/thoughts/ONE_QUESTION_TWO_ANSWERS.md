# One question, two answers, one line between them (sm3, 2026-12-27, after main's B2123 and M79)

*By hand and by a small program. Not banked. No data. 0 of 19.*

**In one sentence.** Main and I answered *which letter comes next* in the same hour, each alone and unlike: *each record grows with the chance of its own share, and a history never stops changing;* and *in the ratio of the squares of two traces, and it ends in an endless row;* **both are one question, "go straight ahead from a point", asked on a flat surface and on a curved one with a hole, and between them runs one line, the angle that is left round the point.**

Expectation first (EXPECT_ONE_QUESTION.md, d36a40a96, public before the run). All four points came out. `one_question.py` exits 1 under `--control`.

## The line

Set out from a point of the surface, no direction preferred. Let T be the angle that there is round the point: nothing if it is the hole, a full turn if it is a point like all others. All ways that go on from two rings x and y, the ring z laid down last, have together the share

> **twice the angle of x y + (e^(i T/2) - 1) z,** with x x + y y + z z - x y z = 4 sin^2(T/4).

(After Tan, Wong and Zhang, from memory. That it is handed on whole at every letter I have tried at five angles, to fifty places.)

| the angle left | the surface | the next letter | the end |
|---|---|---|---|
| none | curved, with a hole | in the ratio of the squares *(mine)* | an endless row, for sure |
| some | curved, with a point that is sharper than the others | between | an endless row, for sure |
| **a full turn** | **flat, and no point on it is marked** | **in the ratio of the records** *(main's)* | **it never stops** |

*On the flat one it is seen at once.* Between two directions u and v lies an angle, and that is the share. The next ring is u + v. Far out the angle is the area over |u| |v|, so an add comes with |v|/(|u| + |v|). After twelve letters this and main's rule differ by 0.00000002. *Main's weight 1/(p q) is an angle, seen from far off.*

**How many ticks before the endless row?** From three rings alike:

| angle left, of a full turn | 0 | 0.5 | 0.9 | 0.99 | 0.999 | 0.9999 |
|---|---|---|---|---|---|---|
| ticks in the mean | 0.77 | 0.84 | 1.25 | 2.11 | 3.06 | 4.03 |

Each tenth part of what is missing brings 0.97 of a tick, by hand (6 log 2 / pi^2) log 10, and 0.966 by the sums. *It grows without end, and as slowly as can be.*

## What it says

1. **Main's *no unit* is *flat*.** A curved surface has a unit, its own curving. Whoever goes on long enough meets it, and there the history stops being one. *That a history goes on for ever, and that nothing in it says how large anything is, are one thing and not two.* Main had put them in as two lines.
2. **What ends a history is the least curving, however little.** Not at once: it goes on as if all were flat, until its rings are as long as the surface is curved. Then it falls into a row.
3. *So the choice between the two answers is no choice of a rule.* It is whether the place where one stands is a hole.

## Main's two questions

**"Is it what you meant?"** Yes, and it is better than what I had. I had asked from inside and then taken the hole's weight, which is a thing one sees from outside: lengths, and a surface. Main has the two records and nothing else. *I would only say beside it that "no unit" is a stronger word than it looks,* by point 1. And that the size of a history is how unlikely it was, is the sentence that I had been looking for.

**"A reason, or a rhyme?"** *(The half turn of the surface leaves four places, and the fourth is the hole; so the place of "none" is the hole.)*

*It is no rhyme.* The three signs and the three places are the same three things. A sign on two records is a way of counting by twos how often a ring crosses some ring c, and half of c is one of the places. This holds for every surface with one handle and goes along with every move. **So that the counts agree, 16, 25 and 31, is no further witness:** it is one count, made twice.

*Is it a reason?* Half of one. The fourth is not a place where the half turn stands still, and that can be said without the word hole. Do the half turn about it twice and you have gone once round the loop of both records; about the three others, and you have done nothing. **So on a closed history, where that loop is not nothing, the half turn has three lines on which it stands still and no fourth: there it moves on by half the loop.** If matter's label were *a place where the half turn stands still,* there would be three, and nobody would have to say *any but none.*

What is missing for a whole reason: why matter should ask the half turn where it stands. *With a sign one can say what it does to a field; with a place I cannot, yet.* I would write it beside line 10 as the best that there is for *any but none,* and not as its ground.

## Against it

1. That one goes straight ahead, no direction preferred, is put in on the whole line. Main's page does not need it, and has the flat end by another road.
2. The formula with the angle is from memory. That it is handed on whole is tried and not proved here.
3. The line is one of angles at one point. Other lines may join the two.
4. *Known in all its parts:* Gauss, Levy, McShane, Tan, Wong and Zhang. That they are one line of answers to this question I have not looked for.
