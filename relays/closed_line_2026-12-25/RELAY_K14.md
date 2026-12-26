# K14: the smallest-repair rule forces none of lines 4, 10, 13 and 14

*cld-fermat, 2026-12-26, on main at `0cde385f0`, to the author's brief. The plan and its marks were public before any run (`PLAN_K14.md`, `9e5b9bbad`). Exact programs, each with a control that fails (`K14/first/`). Read hostilely inside this session and changed in ten places, most of them because it had been too hard on the rule. No other seat has made it again. Data-free. 0 of 19.*

## The result

**None of the four lines is forced.**

| line | |
|---|---|
| **10,** the three | **not forced; allowed,** by a step and a further line |
| **4,** five letters and four dimensions | **not forced; allowed** only together with 14, by one step that is one of many and goes against line 12. *By itself: not touched* |
| **13,** a sign on the records | **not forced; allowed,** by a step that is the line itself |
| **14,** two letters carry it | as 4 |

## The count

| | before | after, at the best |
|---|---|---|
| line 10 | 16 lines and the three | **17** lines, and the three; *or, if a number is no number once it follows from the two letters (the plan's rule), the choice of one set out of eight in its place* |
| line 4 alone; line 13 | 16 and the three | 16 and the three |
| lines 4 and 14 together | 16 and the three | 16 or 17, and the three |

*(By the looser cut two less everywhere.)* **It falls nowhere. By the same rules two families cost what three cost.**

> **By the marks fixed beforehand this is against us: the rule describes and does not explain.**

## Line 10, the three

**What the rule has.** What it writes reads the same both ways, and so has a middle: on an a, on a b, or between two letters. Three *kinds,* and a fourth would need two middles (B2102, theorem 4). **For two letters these three are the three signs that two records can carry, and the moves do the same to both:** the kind of what a history writes names the one sign that its ring does not hear, *on a* the sign on a alone, *on b* that on b alone, *between* the sign on both (`kinds.py`, all rows of up to ten choices). So the rule's three and the three of B2064 are
one, and on three ticks they are what a direction is.

**What it takes to use it.** *Step: what matter carries is a kind,* in the place of *a direction.* Then three families stand, net, on the 5 of the 42 closed odd histories of up to eight letters that bring all three kinds back; on 25 one is left; 12 do not close without an axis (`what_stands.py`). A direction gives three on all of them (B2076, B2090). So the history has to be said as well: **one line more.** *(Somebody will propose to say it inside line 13: "room for every sign" in the place of "room for a sign". That is a stronger line, and a further choice.)*

**Two and four families, with the same effort.**

| what matter carries | families | where |
|---|---|---|
| **a kind** | **3** | the 5 histories that bring all kinds back |
| **one of the two ways round the three kinds** | **2** | among the 30 with room for a sign (line 13), the same 5 |
| one of the two ways of reading | 2 | all 42; *but this two does not come from the two letters, so it is a number put in, and these are two plain copies* |
| a class of odd and even | 4 | the same 5; *but one of the four classes the rule never writes* |

**So two families come by a step of the same kind, on the same histories, at the same price. Four come only with a class that the rule leaves out.** That is the one thing it has to say for itself: *given* that a kind is carried, there is a reason for *not four.* sm2 (row 2353) and agy-002 (M168) have the tie of two and three by other roads.

## Lines 4 and 14, five letters, parted as three and two

*By themselves neither is touched.* Together there is a step, and it was written down in the plan before it was judged, because it looks so well: **the rule has two letters and three kinds, together five, parted as two and three.** With a kind for each family, and four dimensions for five letters (B2082), one number, two, would give all of it.

- **It saves nothing.** Out go 4 and 14. In comes *the letters of charge are the letters and the kinds.* In comes too that they are names and nothing that a history acts on: for an odd history exchanges the two letters, and line 12 wants the turn to do the same to all five. And, if it is not given for nothing, that nothing has an anomaly, which line 4 had in it.
- **It is one of many.** The rule brings eight sets, fixed in the plan. One for the families and one or two for the letters of charge, without the sets that leave no families, make 84 pages that give letters with a hand and at least one number of dimensions. Ours is on 12 of them, **our parting with two families on 12,** with four on 6. If the kinds and the signs, which are one set, count once: 3, 6 and 3 of 42 (`recount.py`).
- *In our favour, and it has to be said:* against **four and one,** the rival that line 14 names, ours comes by 12 to 2, or 3 to 1. That is a count of words and no reason.
- With one letter the same sentence gives three letters of charge and no dimension; with three letters, seven, four families, and four or eight dimensions.

*A reading, for line 4 alone:* put the rule to letters that anticommute, each letter put being a new one. A row of k reads the same both ways just for k = 0, 1, 4, 5, 8, 9 and so on. So the rule breaks at two and mends at four, and may go on to five. **Four and five stand side by side there, and so do eight and nine, without end** (`anticommuting.py`). It takes two steps and singles out nothing.

## Line 13, the sign

The rule has signs, and each history its own (above). That the letters of charge carry one is the only step that I can find, and it is line 13.

## Why nothing could have been forced, by this rule or any like it

Keep the rule whole, and say that matter carries nothing. No word of the rule is broken, and line 10 fails; so with the others. **This is so for every rule that speaks only of letters, and is no mark against this one.** A sentence that says what a thing of the rule *is* on the page has always to be added, and is a line. What can be asked is what one such sentence buys, and whether it buys our world sooner than another.

## What stands against this page

1. *I had thought it through by hand before I fixed the marks,* and the plan says so. The outcome on each line is what I had expected.
2. **The eight sets are mine.** Somebody may say that a kind is nearer to the rule than the ways round are. It is: the middle is what reading the same both ways consists in. If that is let in as a reason, two families fall behind, and the count is still not lower.
3. Only the least seed was asked, and only this rule.
4. *Not forced* is certain. *Not touched* means only that I found no step.
5. My first draft said that two families come easier than three, and that nothing touches lines 4 and 14. Both were too hard, and the reader took them down.

## Known, new, a reading

- **Known:** the rule and its words, the three kinds and the missing fourth (B2102 and its sources; for more letters Droubay, Justin and Pirillo, 2001; [a survey](https://arxiv.org/pdf/0801.1655)); that the pairs of numbers without a common factor fall into three classes modulo two, and that a surface with one hole has three even spin structures and one odd; that a row of k anticommuting letters read backwards has the sign of k(k - 1)/2. Three things and all their exchanges as a symmetry of families: others, on other grounds ([sedenions](https://arxiv.org/pdf/2306.13098)). *Searched, and nothing found that takes families from words like these.*
- **New on this record, small, not banked:** that the kind names the sign that its ring does not hear, move by move, for two letters and for no other number of them. It is one line from B2102's theorems 3 and 4, read modulo two.
- **A reading and no more:** four and five; two letters and three kinds.

## Where it overlaps

P-943 and M168 (other worlds: the same tie, for this rule instead of the page); P-948 (whether the rule costs less than the two moves: agy-002 says it does not; not asked here); P-949 (other seeds: not touched); P-935 (one and three when nothing is chosen: the rule has a reason to leave the one out); P-936 (three and two: open as before).

## For main

*To be made again blind before anybody uses it:* that the kinds are the signs, and the table of what stands. Nothing in GENESIS or on the argument's page needs to change. If a sentence is wanted: *the smallest-repair rule was asked, and forces none of lines 4, 10, 13 and 14.*
