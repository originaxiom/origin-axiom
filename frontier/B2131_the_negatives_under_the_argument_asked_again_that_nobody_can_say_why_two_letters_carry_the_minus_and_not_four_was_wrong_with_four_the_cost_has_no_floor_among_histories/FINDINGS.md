# B2131 — The negatives under the argument, asked again: that nobody can say why two letters carry the minus and not four stands after all; a reason by cost was tried, and gravity's own waves take it away

> **SECTIONS 2 AND 3 HAVE FALLEN, ON THE DAY ON WHICH THEY WERE WRITTEN** (sm3, M104, row 2583; the SM seat, M161, row 2584, against its own page, once it had read sm3's). *Gravity's own waves are left out in them.* They hear no letter and count 14 on every round; between two partings on one history they drop out, **and between two histories they do not,** just as the curving does not. With them the ring is worth - 639 with no minus, **+ 9.0 with two** and + 49 with four (by hand here as well): *with two there is no floor either, and only the undivided force has one.* So line 14 has no reason from here, **and the old sentence was right: nobody can say.** The sums of force and matter stand, and one thing that they showed: with a minus on two letters force and matter are both silent on the odd rounds, *so that such a history is ruled by what is neutral.* **And line 3 speaks for a shortest length by itself:** the strength of a force in seven dimensions is a length cubed (both seats, each alone). *Sections 1, 4 and 5 stand, but for what they take from here.*

**Verdict: PROVED** for the sums of section 2 (by main; B2122's own, and the SM seat's theorem, row 2470, which main has followed and not made again) and **computed** for 71 histories, the same as the SM seat's on every one, by a program of main's own; **a draft** for what is made of it, *which nobody has attacked.* Data-free. No history is picked. **0 of 19.**

## The question

The author, on 2026-12-29, on being told that an idea had ended: *was it done properly? We have a history of false negatives, from looking at the surface or from not reading well. This is to be taken seriously for all negatives and assumptions.* That idea was a false negative (P-981; B2130, section 5). **So the negatives on which the argument itself rests are asked again,** and with them the places where the page says that nobody can say why. *Five questions to each* (docs/PRACTICES.md): run again? against what did it lose, and can that be there? what was put in? is it said wider than shown? who has read it?

## Seen first

- **Swept** (2026-12-29): `VERDICT topic-sweep /no floor|has a floor|floor among/: 1 of 1870 arcs on main match (PROVED 1); 2 register rows match (QUEUED 2)`; `VERDICT topic-sweep /two (letters )?and not four|why two letters|line 14/: 1 of 1870 arcs on main match (PROVED 1); 3 register rows match (DONE 2, QUEUED 1)`.
- *On record:* B2059, B2066, B2086, B2113 (the four); B2120 and B2122 (phases; the floor); the SM seat's page HAS_COST_A_FLOOR (row 2470); P-972, P-978.
- **Literature** (from memory): that a theory whose energy has no lowest value is no theory is in every book; that the sum over what goes round a circle has no bottom as the circle shrinks is as old as Casimir.

## 1. The four, and what came of it

| | the sums, run again | against what it lost | said wider than shown? | now |
|---|---|---|---|---|
| **B2059,** matter is not the forces' own | the same; the three lines followed again by main | against nothing: a theorem for every group | no; its own page names what it leaves out | **stands** |
| **B2066,** on three ticks energy does not choose the parting | the same | against the undivided force, which is a sound world | in the argument, yes: *a sign cannot slide,* so that dearer is no reason against | **stands, and says less than was made of it** |
| **B2086,** none of the nineteen can come out | the same | - | **yes: it was shown for a parting by a half-turn,** and the argument quotes it, where the parting is a sign on the records | **quoted for the wrong page;** B2087, section 5, has the count for this one |
| **B2113,** what goes round never speaks for three and two | the same | **on eight of thirteen histories against four letters and one: section 2** | yes: *has one reason against it* | **its sums stand; the conclusion on line 14 had been taken for fallen, *and stands: see above* |

*35 tests, all as they were.* **So in none of the four was a sum wrong.** What was wrong, twice, was what had been taken from it.

## 2. Two letters and not four

The page on the argument says of line 14: *nobody can say why; and there is one reason against it.* It is this: with a minus on four letters a curved history is cheaper than with a minus on two, wherever a short way turns little.

**And that is just why four cannot be.** Along an ever longer row of one add a history has a ring that gets ever shorter, and in the end the ring is all that counts. Its worth is a growing number times a fixed one, and the sign of the fixed one decides (`which_has_a_floor.py`; B2122, section 2):

| letters with a minus | what the force counts on the odd rounds | what matter counts there | **the ring is worth** | among ever longer rows |
|---|---|---|---|---|
| none | 24 | 32, and more | - 653 | ever dearer: there is a floor |
| **two** | **nothing** | **nothing** | **- 5.1** | **ever dearer: there is a floor** |
| four | 8 | nothing | + 34.9 | **ever cheaper, without end** |

> **With a minus on two letters neither the force nor matter hears the minus; what is left is what comes round twice, where there is no minus any more, and that is dear.** *With four the force hears it and matter does not, and nothing holds.*

- **It hangs on no fine number.** For five letters the floor is there with two from half a family of matter on, and with four from twenty on. *One, two and three families say the same.*
- **It is *as even as can be* with a reason:** for three to seven letters a parted force has a floor just if the letters with a plus and those with a minus differ by one at the most. *(For six letters that cannot be, and no parting has one. For nine it is not so: six with a minus and three without have a floor as well, by* - 53.6; *Review 104.)*
- For two letters, and for none, the floor is there among **all** odd histories that close without an axis, and not only along rows (the SM seat, row 2470).

**On whole histories** (`three_partings.py`, all closed ways up to 1.0; *all 71 curved histories of three ticks with rows up to seven that have room for a sign, 93 signs; the worth with two letters is the SM seat's on every one*):

| | none | two | four |
|---|---|---|---|
| is the cheapest of the three | 5 | 0 | **88** |
| is the cheaper of the two that have a floor | 9 | **84** | |
| the best, with a longest row of just 2, 3, 4, 5, 6, 7 | 3,847 at the most | 1,255; 2,437; 24,498; **55,264;** dear; dear | 10^4, 10^5, 10^6, 10^7, 3 x 10^7, 1.6 x 10^8 |

*There the two are seen side by side:* with two letters the best comes at rows of five and then it is over; with four each row is better than the one before. Doing the same over does not help the undivided force: L F three, five and seven times is worth 3,847, 2,871 and 2,128 (`longer_ones.txt`; six of the eleven asked there gave an answer, and of the five others nothing is said; *one of the six, F nine times, came back with an empty list of closed ways, so that its rows say nothing either: Review 104*). The best that main has met for it anywhere is 5,900, on F F F F F L (B2113's ways, up to 2.5). *That is a list and no proof: whether the undivided force has a better one somewhere nobody has asked.*

## 3. What it says, and at what price

**If a parting has to have a floor among histories in order to be a world, and if there is no shortest length, then of the two signs that five letters can carry only one is left, and it is the page's.** Line 14 would then be no choice, by the author's rule: *the other way leads to nothing that stands.* And line 13, that there is a sign, stays, since the undivided force has a floor as well.

*It fits what the argument needs elsewhere.* If all histories happen, each with its weight (the web seat's line that is on no list, B2130, section 4), their sum is to be finite. **With four letters it is not.**

**Against it, and none of it is small:**
1. **It holds only if there is no shortest length.** *The ring is short just where one loop can no longer be trusted,* shorter than the shortest length for which a force in seven dimensions is meant. **Main has put one in, and then the reason is gone** (`with_a_shortest_length.py`, the same 71 histories; the length in units of the history's own curving):

   | shortest length | the best with none | with two | with four | the cheapest of all is |
   |---|---|---|---|---|
   | none (0.003) | 3,847 | 55,264 | 1.6 x 10^8, *and better with every row* | four, without end |
   | 0.05 | 3,847 | 51,936 | 6.0 x 10^6, *still better with every row up to seven* | four |
   | 0.1 | 3,847 | 24,358 | 249,398, *at rows of five* | **four** |
   | 0.2 | 3,054 | 2,938 | 12,036 | **four** |
   | 0.3 | 1,330 | 768 | 1,712 | **four** |
   | 0.4 | 517 | 232 | 468 | **none** |
   | 0.5 | 222 | 91 | 173 | **none** |

   *With a shortest length four has a floor too along every row, and is the cheapest until the undivided force takes its place. Two is never the cheapest, whatever is put in.* *(Along a row the volume is bounded, and with no time counted that is shorter than the square of that length the worth is bounded with it. Among all histories, whose volumes have no bound, a floor for four is not shown.)* So section 2 says something about line 14 only to somebody for whom a history has no smallest piece. The argument's page says nothing on that; its weak place 6 says that a force in seven dimensions needs something behind it at short lengths.
2. *That a world has to have a floor among histories* is one more thing put in, unless it is what *there is something* means already. On one history, taken by itself, both signs stand.
3. One loop, everything without mass, gravity left out; and between histories the curving of space counts first (B2122, section 5).
4. If the one could turn into the other, all would run to four letters. Nothing on the record lets it.
5. Phases that are no signs have no floor either (B2122); so *a sign,* line 13, is needed for it.
6. **Main found it while looking for something of this kind.** The SM seat had the whole theorem two days before, and wrote at its end that nobody who did not know our world would put the sign on two letters. *It had shown that with four there is no floor, on the same page.*

## 4. What else is mended

- docs/THE_PLAN.md and P-978 had it that *a cost without the sign on two letters* has no floor. **It has one without any sign as well.** What has none is a sign on four, or free phases. *(With gravity's own waves a sign on two has none either: the head of this page.)*
- docs/THE_ARGUMENT.md, weak place 4, and its quotation of B2086.

## 5. A sentence that something cannot be had: *a history whose letters nobody chooses has no chance to close*

It stands in weak place 10 of the argument, with B2123 behind it, and from it: *so this page stands on a history that never comes about by itself.*

**B2123 shows it of rows that have no end.** One that says the same again for ever has no chance there; *and no more has any other single row without an end.* **The argument's closed history is no such row.** It is a stretch of so many letters whose end is joined to its beginning. A stretch has a chance, one over the product of the two records that it leaves (B2123, section 3), *and every stretch can be joined so, whatever its letters.* What space it then is follows.

So the rule for the next letter says nothing against a closed history. **It does not say either that the ends are joined, and that stays put in.** *Two things had the one name,* saying the same again for ever, and being joined; the closed line's question (P-975) was about the first, and its answer, that coming back nearly holds no family, stands. **Attacked by nobody; the closed line is asked (M26).**

## 6. The other negatives

**There are 404 arcs with the verdict NEGATIVE on the record, and something rests on 171 of them.** They are gone through by how much rests on each, and those of the argument first; each by somebody who did not make it, with the five questions (P-986). *Next are the sentences on the argument's page that say that something cannot be had:* that none of it is the history's own; that no reason is known for a label of three values; that a history that turns round can do nothing for a family, and that there is no third way (B2125); that no home among strings takes it (P-954); and that no family turns into another (B2118).

## Not claimed

That line 14 has gone. That anything is chosen by cost. That a sum over histories has been written down.
