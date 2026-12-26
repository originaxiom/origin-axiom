# B2117 — Where one's own kind is met now and then: ways on a surface, sheets in four directions, and what wanders in four as well

**Verdict: PROVED** for sections 1 and 2, which are counting and known; **computed** for section 3. *Main had it under seal* (`verification/sealed/WHAT_MEETS_WHAT.md`, SHA-256 `8594202c29c6520ba6c66845100ce931a98f727fca57b0a168a56417fc4814f9`, public since S311o), *and the web seat found the same blind, by hand, and more* (M177, row 2423). What is its alone is marked. Section 4 is a reading. Data-free. **0 of 19.** *Nobody hostile has read it yet* (sm2, M70).

## The question

B2107 lets a size be how often one is met, and finds that such sizes find themselves. That needs a world in which one's own kind is met *now and then,* neither never nor everywhere. **For which things is there such a world, and in how many directions?** (P-968.)

## Seen first

- **Swept** (2026-12-26): `VERDICT topic-sweep /now and then|twice as many directions|critical dimension|wandering ways?/: 0 of 1857 arcs on main match (none); 1 register rows match (QUEUED 1)`; `VERDICT topic-sweep /Crofton|random walks?/: 0 of 1857 arcs on main match (none); 1 register rows match (DONE 1)`; `VERDICT topic-sweep /four directions.{0,80}(meet|free)/: 0 of 1857 arcs on main match (none); 0 register rows match (none)`.
- *On record:* B2107, B2111 (a crowd in which a meeting counts breaks what can be bent), B2112 (going round one another, in one direction more).
- **Literature** (searched on the web, 2026-12-26, extracts, and the web seat's four searches): four directions are the edge for wandering ways that meet (Lawler, Commun. Math. Phys. 86, 1982, and his book of 1991), with a logarithm at the edge. That nothing of the meetings is left there as the steps get finer is a theorem for the simplest fields since 2021 (Aizenman and Duminil-Copin, Annals of Mathematics 194). That closed strings find each other in no more than four directions of space and time: Brandenberger and Vafa; and that a world let run does not make much of it: Easther, Greene, Jackson and Kabat (hep-th/0409121). *That meeting and free numbers go together in four directions and in no others neither seat has seen said; neither has searched for long.*

## 1. What goes straight

Two trails with p and q directions of their own, laid at chance into a world of n, share p + q - n directions. *Now and then* is single points, so p + q = n.

> **One's own kind is met now and then just if the world has twice as many directions as one's trail.**

| the trail | the world | with one direction less | with one more |
|---|---|---|---|
| a way | **2** | | in 3 they go round each other (B2112) |
| a sheet, or a ring that goes on in time | **4** | in 3 they meet along lines | in 5 they go round each other |
| a thing of three directions | **6** | in 5 along lines | in 7 they go round each other |

*Three things beside the count, the web seat's.*
- **The others need not be of one's own kind.** That a size is how often one is met is Crofton's old theorem in every number of directions, a way in three being met by sheets. But only among one's own kind can sizes find themselves with nothing else given.
- **There must not be too many kinds.** *The large are rare* holds a crowd only if the number of kinds grows no faster than some power of e to the size. For rings on a curved surface it does just that. Closed sheets may have as many handles as they like, and then their number grows like a factorial. *So sheets in four meet as they should, and are too many.*
- **The hand.** Give a crossing a sign. In two and in six directions it turns round if the two change places, and nothing crosses itself; in four and in eight it does not.

## 2. What wanders

If a way turns at each step as it likes it needs R times R steps to get as far as R, whatever the world. **Its trail counts for two, and it meets its own kind now and then in four.** Two ways of n steps from one place, exactly (`verification/how_often.py`):

| directions | n = 64 | 256 | 1024 | at each fourfold |
|---|---|---|---|---|
| 2 | 28.7 | 113.6 | 452.7 | four times |
| 3 | 5.62 | 11.80 | 24.17 | twice |
| **4** | **1.740** | **2.300** | **2.862** | **0.562 more,** (4/pi^2) log 4 |
| 5 | 0.81 | 0.87 | 0.91 | hardly |
| 6 | 0.50 | 0.51 | 0.51 | nothing |

*In four they just miss each other:* they meet as often as the logarithm of how long they have been under way. The closed ways of so many steps grow in number like a power, so there are not too many of them.

## 3. What a meeting is worth from afar

Let each meeting cost K, and ask two ways that begin about as far apart as they will get what their meetings cost all together, 1 - e^(-K x how many) in the mean (`verification/worth.c`, up to 2.5 million pairs; `worth_out.txt`).

| | K = 0.1 | K = 0.5 | K = 2 | without end |
|---|---|---|---|---|
| **three** directions, 64 steps | 0.064 | 0.126 | 0.156 | 0.160 |
| 4096 steps | 0.122 | 0.145 | 0.152 | 0.153 |
| **four,** 64 steps | 0.0094 | 0.0257 | 0.0376 | 0.0397 |
| 4096 steps | 0.0072 | 0.0153 | 0.0193 | 0.0199 |
| **five,** 64 steps | 0.0014 | 0.0044 | 0.0073 | 0.0078 |
| 4096 steps | 0.0001 | 0.0004 | 0.0007 | 0.0008 |

- **In three all prices become one,** the highest. From afar a meeting costs as if it were forbidden, whatever it costs near by.
- **In five nobody is met any more:** half as much at each fourfold, for every price.
- **In four it fades, and by the same step for every price:** one over what a single meeting is worth grows by 0.8 to 1.1 at each fourfold number of steps, for K = 0.1 and for K without end. *That is a logarithm. What little is left of a meeting says how often the way has doubled since it began, and nearly nothing of what a meeting costs.*

## 4. What the two seats hear in it

*A reading; it puts B2111, which is about rings on two surfaces, beside what is known of wandering ways.* There a number stays free only as long as a single meeting counts for nothing. So:

| directions | from afar a meeting | what can be bent |
|---|---|---|
| fewer than four | counts more and more | is broken: no number stays free |
| **four** | **counts less and less, but only as a logarithm** | **stays, and slides, very slowly** |
| more than four | is worth nothing, soon, and there is none | stays free for good |

> **A world in which one is met, and in which there are free numbers, has four directions, and only just.** *With fewer there is nothing free. With more there is nobody to meet* (the web seat).

*What would follow if it were so, both seats':* that numbers which stand at almost any value are no fault of a theory, but what one has to expect from afar in such a world. *And, the web seat's alone:* if anything fixes them it does so near by, at the finest step, and is not to be seen in the numbers as they stand; and if a meeting is of a kind that counts *more* from afar, the number that says how much it counts is used up, and a length stands in its place: *one how much less, and one size more.*

## What stands against it

1. **It is no reason for four** (both seats). Whoever takes *one is met now and then* for a premise has put the four in, in other words.
2. Whether *what can be bent* in B2111 and *a free number* here are one thing is not shown.
3. Known, in all its parts.
4. The ways of section 3 meet on a grid, step by step; they are no fields, and nothing here acts on itself.
5. *Two, four and six are also the three worlds of B2116.* That is a rhyme, and no more has been found in it.

## Not claimed

That the known world has four directions for this reason; that any of the nineteen numbers is free for this reason.
