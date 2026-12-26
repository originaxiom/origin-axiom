# B2117 — Where one's own kind is met now and then: ways on a surface, sheets in four directions, and what wanders in four as well

**Verdict: PROVED** for sections 1 and 2, which are counting and known; **computed** for section 3. *Main had it under seal* (`verification/sealed/WHAT_MEETS_WHAT.md`, SHA-256 `8594202c29c6520ba6c66845100ce931a98f727fca57b0a168a56417fc4814f9`, public since S311o), *and the web seat found the same blind, by hand, and more* (M177, row 2423). What is its alone is marked. Data-free. **0 of 19.** **Read hostilely by sm2 the same night (M70, row 2434): the counting is right, and a sentence that both seats had been fond of is not:** that being met and having free numbers go together in four directions *and in no others.* The web seat has taken it back by itself, in the same hour and without knowing (A182, row 2436). Section 4 says what stands.

## The question

B2107 lets a size be how often one is met, and finds that such sizes find themselves. That needs a world in which one's own kind is met *now and then,* neither never nor everywhere. **For which things is there such a world, and in how many directions?** (P-968.)

## Seen first

- **Swept** (2026-12-26): `VERDICT topic-sweep /now and then|twice as many directions|critical dimension|wandering ways?/: 0 of 1857 arcs on main match (none); 1 register rows match (QUEUED 1)`; `VERDICT topic-sweep /Crofton|random walks?/: 0 of 1857 arcs on main match (none); 1 register rows match (DONE 1)`; `VERDICT topic-sweep /four directions.{0,80}(meet|free)/: 0 of 1857 arcs on main match (none); 0 register rows match (none)`.
- *On record:* B2107, B2111 (a crowd in which a meeting counts breaks what can be bent), B2112 (going round one another, in one direction more).
- **Literature** (searched on the web, 2026-12-26, extracts, and the web seat's four searches): four directions are the edge for wandering ways that meet (Lawler, Commun. Math. Phys. 86, 1982, and his book of 1991), with a logarithm at the edge. That nothing of the meetings is left there as the steps get finer is a theorem for the simplest fields since 2021 (Aizenman and Duminil-Copin, Annals of Mathematics 194). That closed strings find each other in no more than four directions of space and time: Brandenberger and Vafa; and that a world let run does not make much of it: Easther, Greene, Jackson and Kabat (hep-th/0409121). *What is said here of the edge is what books call the critical dimension, and was in them long before* (the web seat).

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
- **There must not be too many kinds.** *The large are rare* holds a crowd only if the number of kinds grows no faster than some power of e to the size. For rings on a curved surface it does just that. Closed sheets may have as many handles as they like, and then their number grows like a factorial. *So sheets in four meet as they should, and are too many,* if handles are let in freely; with no more than so many of them they are not (sm2).
- **The hand.** Give a crossing a sign. In two and in six directions it turns round if the two change places, so that, counted with signs, a thing crosses itself nought times; in four and in eight it does not.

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
- **In four it fades, and by nearly the same step for every price:** one over what a single meeting is worth grows by 0.8 to 1.1 at each fourfold number of steps, for K = 0.1 and for K without end (by hand 1.12 far off, sm2). *That is a logarithm.* **So the price is never quite forgotten there. It is forgotten as slowly as can be** (sm2). At 4096 steps a dear meeting is still worth nearly three times a cheap one. *[Here stood that what is left says nearly nothing of what a meeting costs; the table above it says otherwise.]*

## 4. What it says, after two readings that took a sentence out of it

*Main and the web seat had written here that being met and having free numbers go together in four directions and in no others: with fewer nothing is free, with more there is nobody to meet.* **That is not so.**

- **For what goes straight it is two.** In one direction of space and one of time things meet and a number stays free for good, and does not even slide: the boson on a circle, whose radius may be anything (known; the web seat).
- **Four hangs on** *two at a time.* Let a price be paid only where three wanderers stand on one place, and the edge is at three directions, for m at once at 2m/(m - 1) (sm2). Main has counted it for three: in three directions they meet by the same amount more at each fourfold, as two do in four (`verification/three_meet.py`: 0.022, 0.028, 0.031, beside 0.033, 0.035, 0.035). Where one way forks into two it is six (the web seat, from memory).
- **And on small steps.** Ways that leap far have trails that count for less than two (sm2).
- *In three directions something stays free as well:* how far off the meetings take over is told by the price. A number has become a length (sm2).
- *That a free number is what can be bent in B2111* has no ground in this record: there one shape breaks by its cost, and no distance comes into it (sm2).

> **For each kind of trail and each kind of meeting there is one number of directions in which a meeting neither wins nor goes to nothing, but fades as slowly as can be.** *For what wanders and meets two at a time it is four.*

*What may be told of it* (sm2): two wandering ways just miss each other in four directions, and what a meeting costs is forgotten there, but as slowly as can be.

## What stands against it

1. **It is no reason for four** (all three). Whoever takes *one is met now and then, two at a time* for a premise has put the four in, in other words.
2. *The four of the sheets and the four of what wanders are a rhyme of numbers* (sm2). In the one it is the sheet's own two directions, in the other a square root; and sheets in four meet in points, and that does not fade.
3. Known, in all its parts.
4. The ways of section 3 meet on a grid, step by step; they are no fields, and nothing here acts on itself.
5. *Two, four and six are also the three worlds of B2116.* That is a rhyme, and no more has been found in it.

## Not claimed

That the known world has four directions for this reason; that any of the nineteen numbers is free for this reason.
