# B2073 — On a closed history there is no dial left: 23 of the 28 shortest close into spaces whose shape cannot be changed, the five others are named, and on every one of them the state, the still field and the split on the fibre cannot be moved

**Verdict: PROVED** for its statements (section 1 for its list; section 2 for every odd run whose undisturbed state has a hand; exact, and by enclosures; data-free). **The work of a session that the author started on 2026-12-25** (branch `cld/intelligent-fermat-4en5k8`, packages K2 and K3 of its relay, harvest rows 2229 and 2230): expectations first, each computed twice by code that shares none and read hostilely, all inside that session.
Main has computed both again by its own set-up (`verification/`). **sm3 has read it hostilely (M35, harvest row 2238; its expectations first, by code of its own and without any census program): the theorem stands, and so does the list of 23 and five.** Six things are mended where they stood. The largest is in section 3, where this page said that no number is left free: the size of a history is one, as soon as anything else has a length. **0 of 19.**

![The closed histories by the length of their closing curve against their volume](figures/no-dial-left.svg)

## The question

Every size that the record ever reached for was a function of one number that nothing fixed: the height of the modulus, a depth in the cusp, a weight over histories. B2064 closes the odd histories, and B2065 and B2071 say what can stand on them. **Which numbers are still free there?**

## What is put in

Rows 1 to 3 of B2064's table: an odd run is closed along the turn done twice, with the least axis on which the undisturbed state closes (none, two or three, as the run turns the cube by nothing, a quarter or a third). The fields are flat. *F = L P is the tick.* The list of section 1 is every such run of up to eight adds with a hand: 28 of the 42 odd ones.

## Seen first

- **Swept** (2026-12-25): `VERDICT topic-sweep /Mostow|no free (shape|number|length)|cannot be bent/: 14 of 1813 arcs on main match (NEGATIVE 1, OPEN 4, PROVED 9); 8 register rows match (DONE 4, QUEUED 4)` (on the open spaces and their fillings, none on a closed odd history); `VERDICT topic-sweep /closed (run|history|histories).{0,60}(volume|hyperbolic)|volumes? of the clos/: 0 of 1813 arcs on main match (none); 0 register rows match (none)`; `VERDICT topic-sweep /(state|field|split) cannot be moved|first cohomology.{0,60}(state|closed)/: 0 of 1813 arcs on main match (none); 0 register rows match (none)`.
- **B2064** (how a run closes; the tick's crystal and its one free length; "a longer run has only a shadow in flat space"). **B2068** (exactly two closed odd histories are flat). **B2071,** theorem 1, which has part of section 2 in other words. **B1438 and B1600** (first cohomology on the figure-eight, on another question).
- **Literature** (from memory): a closed hyperbolic space is told by its loops (Mostow); a filling along a curve longer than six is hyperbolic (Agol; Lackenby); a flat field whose first cohomology vanishes cannot be moved (Weil).

## 1. The spaces

**23 of the 28 are hyperbolic,** so nothing in their shape is free but the unit of length. For each a solution of the gluing equations is enclosed in ball arithmetic (the session's hostile reader). The volumes of their two-sided doubles go from 3.03 (L L L P) to 14.50, and their own are half of that *(this page had not said which it gives; sm3)*. Main finds each again by its own way to the closing curve (`verification/closings.py`), and sm3 finds the same 23, and the same five without a volume, by closing the end up by degrees, with no census program. *They are 23 runs with 20 volumes: three pairs are one run read forwards and backwards, and the two spaces of a pair are different (sm3, M37).*

**Five are not,** and they are the five whose closing curve, times the order of the axis, is not longer than six:

| run | axis | the space | free lengths beside the unit | shown by |
|---|---|---|---|---|
| **F, the tick** | 3 | flat (B2064's crystal) | 0 | B2064, B2068: proved |
| **F F F, three ticks** | none | flat (B2068) | 2 | B2068: proved |
| L F | 2 | of the kind called Sol | 1 | the session |
| L L L L F F F | none | a curved surface times a line | 2 | the session |
| L L L L L F | 2 | two pieces of different kinds, no single geometry | not defined | the session |

The names and counts of the last three are the session's, by two computations and its reader. Main has only that none of the five has a volume: its solutions run together and leave 0.0002 at most, and 0.04 on L L L L F F F, where a closed hyperbolic space with two sides and no axis has at least 0.94 (a known theorem; these are the doubles). *sm3: on four of the five the volume goes to 0 as the closing completes; on L L L L L F the matrices run away while it shrinks, which fits two pieces and does not prove them.* In this list the converse of the known theorem holds as well; it is not a rule with room, says the session, since L L L P stands at 6.07.

## 2. The fields

**Theorem (the session's; for every odd run with a hand, of any length). On its closed space, to first order and so altogether, the undisturbed state cannot be moved, the still field on the five cannot be moved, and a sign of the type 3 + 2 on the fibre, where there is room for one, cannot be moved.** *Proof.* A flat field can be moved in as many ways as the first cohomology with its own algebra as coefficients has dimensions. Take that algebra apart into what a and b leave alone and what they do not. *Where they leave everything alone* T acts by a sign s, and a class has to solve
(H - s) v = 0 on the two records; H has determinant -1 and trace not 0, so neither 1 nor -1 is a number of it and v = 0, and the closing takes the class along T away. *Where they leave nothing alone* they act by signs p and q, a class z is told by its value on l, the loop round both records, z(l) = (1 - q) z(a) + (p - 1) z(b), which is 0 just on the changes of frame, and T takes l to 1/l: so the classes are the vectors that T turns into their opposites.
For the still field there is only the first part: 0. For the state T acts on the three directions as the run's turn of the cube, and a turn by nothing, a quarter or a third turns no vector into its opposite: 0. For the sign on the fibre T acts there as 1: 0. QED

*What sm3 adds, each checked by hand.* A run that turns the cube by a third leaves no parity alone, so it has no such sign: 12 of the 28, the tick among them. The closing is used in the first part only; where a and b leave nothing alone, the classes are 0 on the open run already. So what closing takes away is one number for the state's phase, which falls under the first part and which the proof had not named, and one for each direction of a field on the five along T. The line for z(l) holds for any phases in the place of signs, so a split by a phase of order three (B2067) cannot be moved either. And "altogether" is said of flat fields: no path of them leads away, which is not to say that no other stands there.

`verification/still.py` has it in numbers on the 11 runs of up to six adds, by another method than the session's two. *With a sign on T as well the split does move, in 12 directions, which come down to two numbers once changes of frame are taken out *(sm3 has moved it by a finite amount on F F F, L F and L F F F, so they are motions indeed)*; but then the matter is not free of anomalies (B2065).* On runs that turn the cube by a half the state can be moved, and they are the runs on which it has no hand.

**What stays free is the space's own.** The three directions with T turned over have as many classes as the turn keeps axes: three on every run that leaves the cube unturned, and one on the others that have a hand *(this page had said three on three ticks alone; sm3; on runs that turn the cube by a half, which have no hand, it is none or one, Review 100)*. These are not ways to move a field. They are the shadows of B2064, section 5; on the flat closings they are the edges of the cell.

## 3. What it says (a reading; the first two sentences are the session's)

**The question of the sizes changes its kind.** It is no longer where on a line we stand but which run, "a choice from a list that can be written down, with every number of each member computable and none adjustable". Among flat fields nothing on a closed history can be turned.

*This page went on: "beside B2071's fourteen choices and two whole numbers this road has no continuous number left, except a length or two on three of the short ones". That is taken back, for three reasons, all sm3's:*

- **The size is left.** This road puts in four further dimensions and a gauged group as well. As soon as anything else has a length, the size of the history measured in it is a number, and it is free, on the hyperbolic ones too.
- **Flat is put in.** B2064 lets the state's connection go over into the space's own along a path on which it is not flat.
- **A list without end can imitate a line.** The runs with a hand are 5 up to four adds, 28 up to eight, 233 up to twelve, 2604 up to sixteen (`verification/how_many_runs.py`, main's own count), and no volume reaches 1.015 times the number of adds (sm3). So their values crowd. Whoever may choose freely among all runs of up to sixteen adds has put in not one choice but eleven, and can fit a number about that well.

**What remains is the size, and which history; and the second is worth as many choices as it takes to name it.**

*And the two histories used most are among the exceptions.* The tick has only its unit. Three ticks has three edges, and the tick is a symmetry of it only when they are equal. So on the smallest space on which a three is seen, sizes are free, and the act that would fix them makes them equal (the session's thought).

## 4. What it does not say

- No size, mass, angle or coupling follows. A dynamics would bring its own constants, and this road has none (GM5c and the end of B2066).
- Which run is a choice, and nothing makes it (P-893). To have no dial is not to have an answer.
- The list stops at eight adds. The least axis is put in; a longer one makes the closing curve longer and so hyperbolic sooner.
- Mostow's theorem is cited and not proved. The triangulations are one program's, in both computations and in main's.

## What it opens

**P-916** (the session's own next question, its package K7): on the hyperbolic closings of longer runs that leave the cube unturned no length is free. Do the three directions still come with three numbers, now fixed, and are they equal?

## Not claimed

- That a history's space is closed, or which history. Any number of nature.
