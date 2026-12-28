# M147: how small the share of the lone d-kind stays (the SM seat, 2026-12-27, 23:21 UTC)

*Expected at a26f9dae2, before any program. In letters; no measured number. This seat is not blind for the sentence (row 2420): it says how large things are, and not what would count as none. Not banked; nobody has gone through it. 0 of 19.*

## The answers

1. **It stays of the second order: the share is (K X)^2, and K is a small number.** In nine of ten laws its root is below 0.35 X as long as X is small, and below 1.4 X for X up to 0.01, on all three histories that are computed. A term at the two points adds to the root, in nine of ten, at most 0.7 times that term over the heaviest.
2. **The two points do no harm to the sharper sentence of section 4,** as far as terms with the ten, the five-bar and the letter go. I had feared that they would. *(00:11 UTC, 12-28: a weight of the letter by itself at the points I had left out. It comes with the first power of q; computed since, it does next to nothing: relays/sm_thoughts_2026-12-24/THE_LETTERS_WEIGHT.md.)*
3. **But the sharper sentence must not take the pairs in the order of their weights.** Going round lifts the other e-kind, and it can pass the lone one. Then neither pair keeps the rule, though the lone family still does. *Said without the order it holds.*
4. **And a sentence of mine of last night was too wide** ("for any law"); it is mended below.

## 1. The share

*(02:33 UTC, 12-28: the table of the u-kinds in the program has a number for size with step; it is nothing, by my own theorem (THE_THREE_U_KINDS.md). So the heavy u-kind's Q is the closed step more nearly than I had let it be, and the share is smaller than what stands here, not larger.)*

Two things join the lone bending of Q to the closed step, each once with X: in the d-table the corner that goes round, as far as it points along the lone bending; in the u-table the second u-kind, as far as its Q does. *The second u-kind is made by going round (THE_THREE_U_KINDS.md), and so it brings no small number of its own.* Both are nearly nothing, for the reversal lets through only what goes round, turns space over on the way, and is not felt at the points:

| over the size with the step | corner of d: along the lone bending, along the other | second u-kind: along the lone, along the other |
|---|---|---|
| L F L F L F F F, 01 | 0.05 X, 6.35 X | 0.07 X, 10.9 X |
| F F F F F L, 11 | 0.33 X, 2.4 X | 0.42 X, 5.9 X |
| L F L F F F F, 11 | 0.17 X, 0.14 X | 0.19 X, 0.39 X |

**The root of the share over X** (`lone_share.py`; laws at random, masses far apart; half of them below, nine in ten below):

| | laws over two powers of ten, X small | over three, X small | over three, X = 0.003 | over three, X = 0.01 |
|---|---|---|---|---|
| L F L F L F F F | 0.02, 0.04 | 0.02, 0.05 | 0.03, 0.12 | 0.01, 0.05 |
| F F F F F L | 0.16, 0.30 | 0.13, 0.35 | 0.23, 1.4 | 0.23, 0.85 |
| L F L F F F F, 11 | 0.06, 0.12 | 0.04, 0.13 | 0.05, 0.26 | 0.07, 0.49 |

*One in a hundred is larger, up to nine:* where the number that joins the size with the step is small beside the others. The numbers along the lone bending are small differences of large ones, and on F F F F F L I would not trust them to better than a half. *If a second u-kind comes from something else than going round,* its size over the heavy one, times the part of its Q along the lone bending, has to be added to the root.

**A term at the points** (`at_the_points_too.py`, the histories' own waves there): the root of the share is, in nine of ten, below 0.02 to 0.2 times the term over the heaviest for laws over two powers of ten; for three below 0.03 to 0.4 while the term is under one in a hundred of the heaviest, and up to 0.7 at five in a hundred.

## 2. The sharper sentence

*How often is no light pair within a factor of 1.1 of the rule, N put in? In a thousand:*

| | X | pairs by the order of their weights | **any light e-kind with any light d-kind** |
|---|---|---|---|
| L F L F L F F F, laws over two powers and three | 0.001 | 55, 336 | **0, 0** |
| | 0.01 | 287, 139 | **0, 0** |
| F F F F F L | 0.001 | 0, 225 | **0, 0** |
| | 0.01 | 624, 356 | **0, 0** |
| L F L F F F F, 11 | 0.001 | 0, 0 | **0, 0** |
| | 0.003 | 0, 44 | **0, 44** |
| | 0.01 | 0, 242 | **0, 242** |

- *Why the order fails:* the corner of the e-table is two to three times that of the d-table (13.3 X and 6.4 X on the first), and it goes to the other family. So the other e-kind gets heavier, and may pass the lone one while the other d-kind does not.
- *What is left on the last one:* there the corners are small altogether and have as much along the lone bending as beside it. For laws over three powers of ten that is no longer small beside the light pair.
- **The two points:** with a term of one and a half in a hundred of the heaviest, which is twenty times the lightest, 0 to 2 of a thousand are off by more than 1.1; at five in a hundred 2, 2 and 33. *The block that they bring is nearly parted into lone and other by itself* (what joins the two is 0.00 to 0.3, beside 0.6 to 2.1), and the rule feels only the square of that.

**So I would have section 4 say:** "one of the two light e-kinds weighs, but for N X, what one of the two light d-kinds weighs; *which with which is not said;* and that d-kind has next to no share in the heavy u-kind, (K X)^2 with K below 1.4 in nine of ten." *It gives luck four chances in the place of two, which comes to 1.6 times as much* (relays/sm_thoughts_2026-12-24/HOW_MUCH_A_YES_WOULD_SAY.md), and that has to stand beside it. The part on the share needs no pairs at all.

**The second sentence,** the window, is for these histories what it was: it takes the pairs in their order and does not mind the passing. A right table looks like a no in none of a thousand on the first two, for every law tried.

## 3. What was too wide last night

In relays/sm_M146_P952/REPORT.md, section 3, I said of all three that a right table never looks like a no, for any law. I had run it on L F L F L F F F alone. *On L F L F F F F (11) it does in 26 of a thousand for X = 0.01 and laws over three powers of ten,* in less than one for X = 0.003, and in none for laws over two. On the two others in none.

## 4. What I had expected and what came

*(00:42 UTC, 12-28: left out here, and not small by any reason: the letter itself going round. relays/sm_thoughts_2026-12-24/THE_LETTER_GOES_ROUND.md.)*

That the share is of the second order, and K: as expected. That the points would break the sharper sentence: **not so.** That going round would break it for laws far apart: yes, and for a reason that I had not seen, the passing. **Not looked at:** the second order in X beyond what the tables make by themselves; heavy waves; histories that are not among the three.
