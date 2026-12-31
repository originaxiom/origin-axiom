# B2113 — What goes round a curved history never speaks for three and two

**Verdict: NEGATIVE** for the hope that the cost of what goes round would choose how the five letters are parted. **Proved:** four letters with a sign are cheaper than two, on every curved history and for every sign it has room for, as long as the force's own sum over the ways with a minus is above nought (section 2). **Computed,** at one loop and with the list of the argument, on eight histories: it is above nought on all of them. *The whole force is the cheapest on five, four letters and one on three, three and two on none* (section 3). **Found blind by sm3,** by hand before any run and then with closed ways and programs of its own, the same on all eight histories, and on five more (M70, row 2418). Data-free. No history is picked.

![A map of ways round by their length and their turn, with three countries: short ways that turn little speak for four letters and one, those that turn far for the whole force, and three and two has a corner beyond 1.7 where nobody's shortest way lies](figures/what-a-way-round-speaks-for.svg)

*Why it was asked.* Lines 13 and 14 of the argument part the force, and neither has a reason: that some letters carry a sign on the two records, and that two do and not four. If nobody chooses and only the cost decides, what comes out?

*[The night of 2026-12-26: this page is about signs. With phases in their place, of which a history has as many as its trace, three and two is the cheapest on ten of thirty-eight histories: sm3's, B2120.]*

## Seen first

- **Swept** (2026-12-26): `VERDICT topic-sweep /cheapest|cost(s)? .{0,40}(parting|split)|energy .{0,60}(split|parting)/: 7 of 1853 arcs on main match (NEGATIVE 2, OPEN 2, PROVED 3); 6 register rows match (DONE 3, QUEUED 3)`; `VERDICT topic-sweep /(three and two|3 ?\+ ?2).{0,80}(cheap|energy|cost)/: 0 of 1853 arcs on main match (none); 0 register rows match (none)`.
- **On record:** B2066 asked it for the flat closing of three ticks: every term of the forces is against any sign, matter was blind there, and the whole force is the cheapest. For curved histories it had looked at the shortest ways only. *And it has the remark that this page needs at its end:* what favoured one sign and no other would take three and two, the most even parting of five; if all three signs are favoured alike it is two and one and one and one. B2087: a sign on the records is felt at no place of a history. sm3's M67 and M69 (rows 2406 and 2415): what a way round costs, and that one with a minus counts for nothing if two letters carry it.
- **Literature** (from memory, and B2066's two searches): that energy fixes a field round a loop is Hosotani's mechanism; for a space with a fold and SU(5) the known answer is the same, that it hangs on what matter there is.
- *Disclosed:* main wrote its answer by hand and under seal before any sum (`verification/sealed/WHICH_PARTING_IS_THE_CHEAPEST.md`, SHA-256 a93c0cafbfab9bbf41b5eda03fea557388c5fe0accdec465476a6b62ea35171c), **and had not read B2066 again when it did.** So a part of the question had an answer already, and the fourth point of the sealed page is right for histories with one sign and wrong for those with three, as B2066 says.

## 1. What a way round counts

At the points nothing tells one letter from another (line 12), so what the records do to a letter is a sign. A history has room for those signs that its run leaves as they are: *one, or all three if the run is nothing modulo two.* For the force's sake an even number of letters carries it.

Let s be the letters that come back with a plus from a way round, less those that come back with a minus.
- **The force counts s s - 1:** 24 if none turns, 0 for three and two, 8 for four and one.
- **Matter counts 64 if none turns, and nothing at all as soon as one does,** however many: it is one plus or minus one for each letter, all multiplied, and that twice (sm3, for two).

The cost is minus Omega, and Omega adds up over all ways round what the force counts less what matter counts, each with its weight.

## 2. Two against four

**Theorem.** *Beside three and two, four and one saves four times F, where F is the force's sum over the ways that carry a minus. So four and one is the cheaper of the two just if F is above nought.* *Proof.* On the ways with a plus nothing tells the partings apart. On those with a minus matter counts nothing in either, and the force 8 against 0; half of it is there, since the turn takes every second wave. QED

**What one way counts.** Let it have the length l and turn by x, and let g(y) = e^(-y) (y y + 3 y + 3)/3. All times together the force counts 3 g(l) + 2 cos x, and matter 2 g(l) + 2 cos x + 2 g(2 l) + 4 g(sqrt 3 l) cos x + 2 cos 2 x, with the same factor before both (`verification/cheapest.py`; from sm3's heat, integrated). So

- **a way with a minus that is shorter than 1.709 speaks for four and against two, whatever it turns;**
- *between the whole and four and one the turn decides:* a very short way speaks for the whole if it turns by more than 107 degrees, one of length 0.6 from 101 on, one of length 1 from 94 on;
- **three and two is spoken for by no way but such as are longer than that and turn by nearly half a round.**
- *(The builder, from the same closed form:)* a longer way that turns by nearly half a round speaks for four and one again: by 180 degrees from the length 0.80 to 1.71, by 170 from 0.91 to 1.75, by 160 from 1.27 to 1.85, by 155 from 1.67 to 1.93, by 150 nowhere. *[Here stood: between 0.8 and 2, from 155 to 180 degrees. Beyond those lengths it speaks for three and two (a reader of Review 103; main again).]*

## 3. On the histories that are on file

The closed ways are the SM seat's (row 2409); main has made the shortest ones of all eight again with SnapPy, and which sign they carry by its double covers, the same. On the four histories that sm3 has as well, its own ways and its own waves give the same sums (M69, row 2415).

| history | its sign on the records | shortest way with a minus | the whole saves, beside three and two | four and one saves | **cheapest** |
|---|---|---|---|---|---|
| F L F L F L L L | one | 0.206, turns by 75 degrees | - 1,315,000 | 243,000 | **four and one** |
| L L F F L F F F | one | 0.259, 79 | - 401,000 | 91,100 | **four and one** |
| L L F L L F L F | one | 0.419, 96 | - 6,120 | 14,100 | **four and one** |
| F F F F F L | one | 0.431, 103 | 5,550 | 5,420 | **the whole,** by a little |
| L F L F F F F | three | 0.651, 109 | 2,780 to 3,860 | 980 to 1,560 | **the whole** |
| L L F L F F F F | one | 0.736, 110 | 2,340 | 714 | **the whole** |
| L F L F L F | one | 0.743, 126 | 4,030 | 899 | **the whole** |
| L F L F L F F F | one | 0.916, 113 | 966 | 212 | **the whole** |

*(In units of 1/(32 pi pi) over the size to the fourth; ways up to 2.5 long, which is enough for three figures. On L F L F F F F, with room for three signs, there are fourteen ways to give the five letters to them, and the whole is the cheapest of all, by 1,804 before the next, four letters with one sign; `verification/fourteen_ways.py`.)*

**sm3, blind, with its own closed ways** (M70): the same on all eight, and the numbers are the same to one in a hundred, but for the closest row, F F F F F L, where the whole is ahead by 147 for main's 135, and what the late part leaves open is about 60. *Five histories more, all with a very short way that turns little: four and one on all five.* So of thirteen histories with a sign the whole is the cheapest on five, four and one on eight, three and two on none.

**When does it part at all?** *(sm3)* When a very short way that turns little can be given a minus. There matter pushes hard, and a minus silences it. **So on such histories the cost asks for a sign.** That speaks for line 13. *It does not ask for two letters,* and that speaks against line 14.

## 4. What would have to be otherwise

- **More of matter's kind in the 24 than the force has of its own.** Then a way with a minus pushes, and the least s s is the cheapest, which is one: *the letters part as evenly as they can, and five part into three and two.* That is so on a history with one sign. With three, two and one and one and one goes before (B2066). *sm3 has counted it:* one field that goes as the force does, with the history's own spin and no direction, turns the force's part round on seven of ten histories with one sign *(the ten are those of its thirteen that keep just one; turned round means that on the ways with a minus the force and the field together are below nought where the force alone is above; the three that ask for two such fields are L L F L F F F F, by two in a hundred, L F L F L F F F and L F L F L F; sm3, M134, row 2761)*, and two such fields make three and two the cheapest on all ten. Books know a field like that, as the force's partner; with all its partners the force's part comes to nothing on the ways that keep space's hand, and four and one stays a little ahead.
- **Scalars in the letters themselves.** They count s, and so tell 1 from - 3. On the two histories of the table whose short ways turn least four fives of them would be enough, without a direction and without a sign of their own, and no more than fourteen or eighteen (sm3: on four of its ten). On the others no number will do. *And it is the wrong five* (sm3): its triple is light and not its doublet. The five that leaves a doublet light carries the sign once more, and it favours four and one. **So what would give mass is against three and two as well.**
- More copies of matter never help: matter is all or nothing.
- The argument has none of these.

## 5. What the wall teaches

**The cost is no reason for line 14. It speaks against it, on every history looked at.** *[2026-12-29: on every one by itself. Among all histories the one has no better floor than the other, once gravity's own waves are counted; B2131, at its head.]* That does not take the line away: a sign does not change in small steps, so what a history has it keeps, unless something can jump. *But nobody can say any more that three and two is what is left if nothing is chosen.* B2066 said so for one closing; now it is said for the others. **And one thing is new against it:** with matter that carries a direction, cost can want a parting. On three ticks it never does.

## What stands against it

1. One loop, everything without mass in seven dimensions, gravity left out.
2. Eight histories, and F above nought is a computed thing there. A history without a short way that carries a minus would be another case.
3. That the cheapest is what one finds is put in. Nothing here says how a history would get from one parting to another.
4. The heat of matter with a direction is sm3's formula; main has it again from the three lists (B2084, section 4b). *Both that have made the sums had the formula from one source.*
5. Partings by a phase that is no sign are left out; some histories have room for them (B2067; sm3).

## Not claimed

That a reason for three and two cannot be found elsewhere.
