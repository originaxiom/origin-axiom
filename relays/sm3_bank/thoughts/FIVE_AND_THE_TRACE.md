# Five, and what the trace leaves (sm3, 2026-12-26, a lead of my own, after PHASES.md)

*By hand and by `phases.py`. Not banked, not asked, nothing is due. No data. 0 of 19.*

**In one sentence.** Which way the force parts, if the cost decides and phases are let in, goes *mostly* by what the history's trace leaves when it is divided by five: nothing, and the force stays whole; one or four, and it is four and one; two or three, and it is three and two; **but I tried it twice on histories that I had not seen, and it is no law.**

## It fell twice, by my own word

| | written before the run | came out | my word beforehand |
|---|---|---|---|
| first try (EXPECT_FIVE_AND_THE_TRACE.md, d4f26b15f) | 14 histories | 10 of 14 | three misses, and it is no rule |
| second try, only shortest ways that turn by less than 80 degrees (EXPECT_FIVE_AGAIN.md, ab83bcb65) | 10 histories | 6 of 8; *two I could not make* | two misses, and I drop it |

*The two that I could not make* (F F F F L F L L L L, F F F L L L F F L L) are neither for it nor against it: my program found no start for their spaces.

**So I drop it as a rule.** What is left is a leaning, and a strong one: of the 21 histories in hand whose shortest way turns by less than 80 degrees, it says the right parting for 19. Always saying "four and one" would be right for 9.

## Why it leans that way

On a short way that turns little, matter pushes hard, and it is turned round if the five letters each turn by nearly a fifth there. A phase that the run keeps is k parts in n on that way, n the trace. The five k have to add up to n. The force loses the squares of their differences, over all ten pairs:

| n leaves | the best five | loses |
|---|---|---|
| 0 | all alike | 0 |
| 1 or 4 | four alike, one off by one | 4 |
| 2 or 3 | **three alike, two off by one** | **6** |
| 2 or 3 | four alike, one off by two | 16 |

> **Two is more evenly shared by two than by one.** *That is all there is in it: three and two is what is left when five letters share out a turn that leaves two over.*

**Where it fails.**
- *The shortest way does not run through all n.* On F F F L L F F L L L (trace 48) it runs through 16 of them. Sixteen leaves one, and there four letters are alike, as it should be; but three phases look the same on that way, and the next ways part the four again: 3 + 1 + 1.
- *Other ways speak louder.* So on all five misses between 80 and 100 degrees, and, I think, on F L L F L L F L L L (46, at 79 degrees).
- *Matter hardly pushes.* Then no phase is wanted. Four histories, all with a shortest way that turns by more than 108 degrees.

## All 38 histories

| cheapest | how many |
|---|---|
| 4 + 1 | 18 |
| **3 + 2** | **10** |
| whole, no phase | 4 |
| whole, five alike | 4 |
| 3 + 1 + 1 | 2 |

*These were not drawn by chance.* I took short histories, and then such as would test the rule. But three and two is no rarity here. **It is what cost alone picks on about a quarter of them.**

## What it says

- **M70's "never three and two" was the signs' doing.** A sign can only give a minus to two letters or four. A phase can share.
- **There is still no reason for three and two.** The reason sits in the remainder of one number by five, and nothing on the list says which. *Whoever picks the history picks the remainder.*
- *But the kind of answer has changed.* Before, the parting was put in by two lines, that there is a sign and that two letters carry it. I had written here that the two lines become one if the cost may decide. **That is wrong** (the SM seat, M135): with phases the doublet has a light companion with colour, so it is another three and two, and the sign lies far behind the cheapest.
- **For the other worlds of M73** the same sharing holds with N in the place of five: four letters share a turn as two and two when the trace leaves two; six as four and two, or three and three. I have not computed it.

## Against it

One loop. The size held by hand or by a constant. A phase cannot be moved, so nothing slides to the cheapest. Which histories I took. And that I went on after the first fall: *the second try was mine to make, and it fell as well.*
