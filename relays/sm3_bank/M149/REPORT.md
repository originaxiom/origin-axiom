# M149: the physical seat's answer on one meeting, read hostile (sm3, 2027-01-01)

*Read: `relays/physical_assembly/contact/ANSWER.md` @ e7c3d823b, and nothing else there; its programs were not opened. Expected beforehand @ 30168bcdc (unread) and @ 974b2c8b7 (read, nothing run). Program: `attack.py`, with `--control`. Data-free. I am not fresh to this: that seat checked itself against my page of this morning.*

**In one line: the mathematics stands. The Yes is true because the matching is part of what is handed in. The No holds only for a history seen as positions: if its way through time is kept, the same two moments do tell, at all 1395 positions. And in the small case the shared rows are there only if an odd history counts as closed after one run, while its crossings are counted with two.**

## What stands

| What the answer says | Rests on | Mine |
|---|---|---|
| A crossing fully given matches the records, up to one sign | three marked corners of a triangle | agreed; short proof, no gap found |
| Changing either start, or sliding along the stretch, keeps the answer | how T changes | agreed by hand |
| 40 raw, weight 10, 20 placements, 18 positions, 6 and 14 | its two counts | same, by two programs of mine |
| 6, 8, 4, 2 by length of stretch; (1) with (3) four and four; (1) with (1,1) eight empty | its list of turns | same, by a new list of mine |
| Two placements at one pair of positions, 0 and 2 shared rows | one example | right, by hand |
| The second start is a miss, and carrying T mends it | the trace test | right, by hand |
| 3 maps left, and 81 on squares | two mirrors | right, by hand |
| Nothing here makes two histories meet, or picks the meeting | its own last lines | agreed |

## What does not stand as it is said

**1. "Yes" is the third input given back.** To name a resolved crossing is to name T: the seat itself says that the relative placement is part of what the meeting means. So the sentence to keep is: *a meeting is a matching.* It is not: *a meeting tells the matching.*

**2. "Even the same two instants need not tell us" is too strong.** It is right for two positions at rest. But a history also has a way in and a way out. At a shape that is its own mirror image both histories bounce off a wall. In the one placement both come in together; in the other the one comes in where the other goes out.
- Exactly one placement has both coming in through the same room: **1395 of 1395** positions, and going out together picks the same one each time.
- *Why it is always so:* the moves that hold a shape carry the rooms round it into each other, each to each in one way only. And no closed history runs along a wall.
- So no angle has to be chosen from outside. In the deciding example the one coming in together is the one with 2 shared rows (test 40). In the small case 6 of 18 meetings then share rows, and 12 do not.
- *What is still laid down:* that the two are compared on the same side of the moment. The other placement is a true crossing too, and B2106 counts it.
- **This mends my own page also,** where I wrote that two or four matchings fit one meeting.

**3. The shared rows and the crossings are counted with two different returns.** As B2106 has it, an odd history is run twice. Run twice, (3) and (1,3,2) leave *every* row modulo three alone: 8 shared rows at all 20 placements, and the small case tells nothing.
- *In general:* an odd history run twice keeps all rows or none, modulo any odd prime. (Its two stretches have product -1. If one of them is 1 or -1, the other is its opposite, and the squares are both 1.) **So between odd histories run twice no meeting ever keeps another number of rows than the next one.**
- In 77 pairs of odd histories the meetings differ modulo three in 14 if run once, and in 0 if run twice.
- The question does not die: even histories keep the hand and are run once, and (1,3) with (2,3) has 4 placements with two shared rows and 16 with none. *That is a better small case.* It is the only one of 36 even pairs with sum up to 6.
- The answer warns that powers must be tested again. It does not say that its own example falls.

**4. The matching is up to sign, but the rows are counted with a sign.** With records up to sign one should count *lines* (a row kept or turned over). Then the small case is 4 placements with none, 12 with one and 4 with two. The deciding case still differs (2 and 1). The other doubled position, where the answer has zero twice, differs too (1 and 2). Its 6 and 14 against 4 and 16 is this same sign.

**5. "10 of 1395" needs its remainders named.** I get 10 for remainders 2, 3 and 5 taken together: 4 modulo two, 6 modulo three, none modulo five. And only 127 positions are doubled at all, so it is 10 of 127.

**6. The loop of three tells nothing of the histories.** The product is the identity whenever the three lines cross each other in one plane. For the same (3), (1,3,2), (2) there are many such triples. So its value says which three meetings were picked.

## The worst objection, and it is to the question, mine as well

**No meeting is needed to compare the records.** With the exchange among the moves, every shape inside the room has its own shortest record and its own next one, each up to sign. So any moment of the one can be laid against any moment of the other, shortest with shortest, and no start is laid down. At a meeting this *is* the matching of point 2.

- Small case: 78 such matchings. Shared rows for 34% of the pairs of moments, and at 6 of 18 meetings (33%).
- 77 pairs: 4.5% at any two moments, 5.3% at meetings.

So a meeting keeps nothing special in this count. What it adds is that the two *shapes* are the same too. *Against me:* "shortest" uses size, the matching jumps when a history passes a wall, and it may have no meaning in nature. But the answer's sentence that separate histories have no common edge given is no reason that they cannot be compared.

## My bets

Right: B, C, D, E, F. G: right, after I mended my own list (I had left out the second beginning of an even history). **A: wrong as I wrote it:** I bet ten modulo three, and it is six.

*From books:* the room of the shapes and the shortest pair; signs of determinants. *Not checked:* the seat's programs, its 4 and 16 for more than the small case, its doubled and tripled histories. *Not said:* anything about nature.
